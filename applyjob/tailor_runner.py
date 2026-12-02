#!/usr/bin/env python3
"""Run Opus tailoring workers (claude -p) for tailor_queue.csv, N in parallel. Updates apply_queue.csv resume column.
Usage: python3 tailor_runner.py [--parallel 4] [--limit N]"""
import csv, json, os, re, subprocess, sys, threading, time, argparse
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
QUEUE = os.environ.get("APPLY_QUEUE", os.path.join(HERE, "apply_queue.csv"))
TAILORED = os.environ["TAILORED_DIR"]  # where tailored .tex/.pdf files are written (outside the repo)
DATE = time.strftime("%Y-%m-%d")
ap = argparse.ArgumentParser(); ap.add_argument("--parallel", type=int, default=4); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--model", default="claude-opus-5-5")
args = ap.parse_args()
tmpl = open(os.path.join(HERE, "tailor-prompt.md")).read()
jobs = list(csv.DictReader(open(os.path.join(HERE, "tailor_queue.csv"))))
lock = threading.Lock()

def slug(s): return re.sub(r"[^A-Za-z0-9]+", "", s)[:28]

def set_resume(jid, pdf, note):
    with lock:
        rows = list(csv.DictReader(open(QUEUE)))
        for r in rows:
            if r["id"] == jid:
                r["resume"] = pdf; r["notes"] = (r["notes"] + " | " + note)[:400]
        with open(QUEUE, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

def run(j):
    out_tex = os.path.join(TAILORED, f"Resume_{slug(j['company'])}_{slug(j['title'])}_{j['id']}_{DATE}.tex")
    out_pdf = out_tex[:-4] + ".pdf"
    if os.path.exists(out_pdf):
        set_resume(j["id"], out_pdf, "tailored (cached)"); return j["id"], "cached"
    prompt = tmpl.replace("{{BASE_TEX}}", j["base_tex"]).replace("{{JD_PATH}}", j["jd_path"]).replace("{{COMPANY}}", j["company"]).replace("{{TITLE}}", j["title"]).replace("{{MISSING}}", j["missing"]).replace("{{OUT_TEX}}", out_tex).replace("{{OUT_PDF}}", out_pdf)
    log = os.path.join(HERE, "logs", f"tailor_{j['id']}.log")
    try:
        p = subprocess.run(["claude", "-p", "--model", args.model, "--dangerously-skip-permissions", "--output-format", "text"], input=prompt, capture_output=True, text=True, timeout=900, cwd=TAILORED)
        out = p.stdout
    except subprocess.TimeoutExpired:
        out = '{"status":"failed","notes":"timeout"}'
    open(log, "w").write(out[-20000:])
    m = re.findall(r"\{[^{}]*\"status\"[^{}]*\}", out)
    res = json.loads(m[-1]) if m else {"status": "failed", "notes": "no json"}
    if res.get("status") == "ok" and os.path.exists(out_pdf):
        import shutil
        dest = os.path.join(HERE, "resumes", os.path.basename(out_pdf)); shutil.copy(out_pdf, dest)  # Playwright MCP can only upload from under the driver folder
        set_resume(j["id"], dest, "tailored: " + res.get("changes", "")[:120]); return j["id"], "ok"
    set_resume(j["id"], j["base_tex"].replace(".tex", ".pdf"), "tailor failed, base used: " + str(res.get("notes", ""))[:100]); return j["id"], "failed"

todo = jobs[: args.limit] if args.limit else jobs
print(f"tailoring {len(todo)} jobs with {args.parallel} parallel {args.model} workers", flush=True)
with ThreadPoolExecutor(args.parallel) as ex:
    for jid, st in ex.map(run, todo):
        print(f"job {jid}: {st}", flush=True)
print("TAILOR_DONE", flush=True)
