#!/usr/bin/env python3
"""Sequential apply driver: one Sonnet worker (claude -p + Playwright MCP over CDP to the bot Chrome) per job.
Usage: python3 driver.py [--parallel 1] [--only-ats google,apple] [--ids 1,2,3] [--limit N] [--dry-run]
Create a file named PAUSE in this folder to stop after the current job."""
import csv, json, os, re, subprocess, sys, time, argparse, threading
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
QUEUE = os.environ.get("APPLY_QUEUE", os.path.join(HERE, "apply_queue.csv"))  # see README for columns
LOG = os.path.join(HERE, "apply_log.csv")
ap = argparse.ArgumentParser(); ap.add_argument("--parallel", type=int, default=1); ap.add_argument("--only-ats", default=""); ap.add_argument("--ids", default=""); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--model", default="claude-sonnet-5-5"); ap.add_argument("--retry-status", default=""); ap.add_argument("--exclude-ats", default=""); ap.add_argument("--exclude-ids", default="")
args = ap.parse_args()
# apply-prompt.local.md (gitignored) holds the filled-in candidate profile; apply-prompt.md is the template
_pp = os.path.join(HERE, "apply-prompt.local.md")
tmpl = open(_pp if os.path.exists(_pp) else os.path.join(HERE, "apply-prompt.md")).read()
pw = dict(l.strip().split("=", 1) for l in open(os.path.join(HERE, "ats_credentials.txt")) if "=" in l)["password"]  # gitignored, chmod 600, one line: password=...
lock = threading.Lock()
# Level band agreed with the candidate during setup (see applyjob.md). Both optional.
SKIP_RE = re.compile(os.environ["SKIP_TITLE_REGEX"], re.I) if os.environ.get("SKIP_TITLE_REGEX") else None
STRETCH_RE = re.compile(os.environ["STRETCH_TITLE_REGEX"], re.I) if os.environ.get("STRETCH_TITLE_REGEX") else None
LOC_RE = re.compile(os.environ["LOCATION_REGEX"], re.I) if os.environ.get("LOCATION_REGEX") else None
MIN_PAY = float(os.environ["MIN_PAY"]) if os.environ.get("MIN_PAY") else None

def load(): return list(csv.DictReader(open(QUEUE)))
def save(rows):
    with open(QUEUE, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
def update(jid, **kv):
    with lock:
        rows = load()
        for r in rows:
            if r["id"] == jid: r.update(kv)
        save(rows)
def log(row):
    with lock:
        new = not os.path.exists(LOG)
        with open(LOG, "a", newline="") as f:
            w = csv.writer(f)
            if new: w.writerow(["ts", "id", "company", "title", "ats", "status", "notes", "resume", "url"])
            w.writerow(row)

def jd_keywords(jid):
    p = os.path.join(HERE, "jd", f"{jid}.txt")
    if not os.path.exists(p): return "(no description saved; read it on the page)"
    t = open(p).read().lower()
    hits = [k for k in ["typescript","python","node.js","react","angular",".net","c#","postgresql","aws","azure","kubernetes","docker","microservices","distributed systems","llm","generative ai","agents","rag","full-stack","backend","frontend","api","performance","reliability","security","healthcare","payments","data pipeline","machine learning"] if k in t]
    return ", ".join(hits) or "(generic software engineering)"

def kill_orphan_mcp():
    """workers that time out leave their Playwright MCP server running; those orphans hold CDP connections and wedge Chrome"""
    try:
        out = subprocess.run(["pgrep", "-f", "@playwright/mcp"], capture_output=True, text=True).stdout.split()
        for pid in out:
            ppid = subprocess.run(["ps", "-o", "ppid=", "-p", pid], capture_output=True, text=True).stdout.strip()
            if ppid == "1":
                subprocess.run(["kill", pid])
    except Exception as e:
        print("kill_orphan_mcp failed:", str(e)[:100], flush=True)

def tidy_chrome():
    """keep the shared Chrome responsive: one permanent Outlook tab stays open (so the window never closes), everything else is closed"""
    kill_orphan_mcp()
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.connect_over_cdp("http://127.0.0.1:9222", timeout=20000); ctx = b.contexts[0]
            keep = [pg for pg in ctx.pages if "outlook.live.com" in pg.url][:1]
            if not keep:
                pg = ctx.new_page(); pg.goto("https://outlook.live.com/mail/0/", wait_until="domcontentloaded", timeout=30000); keep = [pg]
            for pg in ctx.pages:
                if pg not in keep:
                    try: pg.close()
                    except Exception: pass
    except Exception as e:
        print("tidy_chrome failed:", str(e)[:100], flush=True)

def run(r):
    jid = r["id"]
    if os.path.exists(os.path.join(HERE, "PAUSE")): return jid, "paused"
    if args.dry_run:
        print(f"[dry] {jid} {r['company']} | {r['title'][:50]} | {r['ats']} | {os.path.basename(r['resume'])}"); return jid, "dry"
    with lock: tidy_chrome()
    prompt = (tmpl.replace("{{COMPANY}}", r["company"]).replace("{{TITLE}}", r["title"]).replace("{{JOB_URL}}", r["url"])
              .replace("{{RESUME_PATH}}", r["resume"]).replace("{{JD_KEYWORDS}}", jd_keywords(jid)).replace("{{ATS_PASSWORD}}", pw))
    update(jid, status="in_progress")
    logf = os.path.join(HERE, "logs", f"apply_{jid}.log")
    t0 = time.time()
    try:
        p = subprocess.run(["claude", "-p", "--model", args.model, "--mcp-config", os.path.join(HERE, "mcp-config.json"), "--dangerously-skip-permissions", "--output-format", "text"],
                           input=prompt, capture_output=True, text=True, timeout=900, cwd=HERE)
        out = p.stdout + ("\n[stderr]\n" + p.stderr[-3000:] if p.returncode else "")
    except subprocess.TimeoutExpired:
        out = '{"status":"broken","notes":"worker timeout 15 min"}'
    kill_orphan_mcp()
    open(logf, "w").write(out[-30000:])
    m = re.findall(r"\{[^{}]*\"status\"[^{}]*\}", out)
    try: res = json.loads(m[-1]) if m else {"status": "broken", "notes": "no json from worker"}
    except Exception: res = {"status": "broken", "notes": "bad json from worker"}
    st = res.get("status", "broken"); notes = str(res.get("notes", ""))[:300]
    if res.get("stopped_at_url"): notes += " | " + res["stopped_at_url"]
    update(jid, status=st, notes=(r["notes"] + " | " + notes)[:600])
    log([time.strftime("%Y-%m-%d %H:%M"), jid, r["company"], r["title"], r["ats"], st, notes, r["resume"], r["url"]])
    print(f"{jid} {r['company']} | {r['title'][:45]} -> {st} ({int(time.time()-t0)}s) {notes[:90]}", flush=True)
    return jid, st

rows = load()
def out_of_band(r):
    """reason a row falls outside the band agreed with the candidate during setup, or None"""
    if SKIP_RE and SKIP_RE.search(r["title"]): return "title outside the candidate's level band (SKIP_TITLE_REGEX)"
    if LOC_RE and r.get("location") and not LOC_RE.search(r["location"]): return "location outside the candidate's area (LOCATION_REGEX)"
    try: pay = float(r.get("pay_max") or 0)
    except Exception: pay = 0
    if MIN_PAY and pay and pay < MIN_PAY: return f"pay_max {int(pay)} below the candidate's floor (MIN_PAY)"
    return None
skipped_now = 0
for r in rows:
    if r["status"] in {"queued", "needs_user", "broken"}:
        why = out_of_band(r)
        if why: r["status"] = "skipped"; r["notes"] = (r["notes"] + " | " + why)[:600]; skipped_now += 1
if skipped_now: save(rows); print(f"{skipped_now} rows marked skipped by the setup filters", flush=True)
want = {"queued"} | (set(args.retry_status.split(",")) if args.retry_status else set())
todo = [r for r in rows if r["status"] in want and r["resume"]]
if args.only_ats: todo = [r for r in todo if r["ats"] in args.only_ats.split(",")]
if args.exclude_ats: todo = [r for r in todo if r["ats"] not in args.exclude_ats.split(",")]
# never retry rows blocked by Google's 3-per-30-days limit or a captcha, or skipped on honest fit grounds
todo = [r for r in todo if not re.search(r"limit of 3 applications|captcha", r["notes"], re.I) and r["status"] != "skipped"]
if args.ids: todo = [r for r in todo if r["id"] in args.ids.split(",")]
if args.exclude_ids: todo = [r for r in todo if r["id"] not in args.exclude_ids.split(",")]
todo = [r for r in todo if os.path.exists(r["resume"])] or todo  # skip rows whose resume file is not there yet
# order: strongest fit first, in-band titles before stretch titles, higher pay first (columns fit, pay_max optional)
def prio(r):
    staff = 1 if (STRETCH_RE and STRETCH_RE.search(r["title"])) else 0
    try: pay = float(r.get("pay_max") or 0)
    except Exception: pay = 0
    return (-int(r.get("fit") or 0), staff, -pay)
todo.sort(key=prio)
if args.limit: todo = todo[: args.limit]
print(f"{len(todo)} jobs to apply, parallel={args.parallel}, model={args.model}", flush=True)
with ThreadPoolExecutor(args.parallel) as ex:
    for jid, st in ex.map(run, todo):
        if st == "paused": print("PAUSE file present, stopping"); break
from collections import Counter
print("DRIVER_DONE", Counter(r["status"] for r in load()), flush=True)
