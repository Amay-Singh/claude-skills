#!/usr/bin/env python3
"""Per-job fit check: compare each queued job's description against the base resume (.tex) and decide base variant vs tailoring.
Writes jd/<id>.txt, updates apply_queue.csv columns resume/notes, and writes tailor_queue.csv."""
import csv, json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
# Paths come from the environment so nothing personal lives in the repo.
SCRAPE = os.environ.get("SCRAPE_DIR", HERE)                      # folder holding posting_text.json (url -> JD text) and apply_queue.csv
GENERAL = os.environ["RESUME_GENERAL_TEX"]                        # base resume LaTeX, general variant
HEALTH = os.environ.get("RESUME_HEALTH_TEX", GENERAL)             # optional domain variant (healthcare employers below)
HEALTH_COS = {"Intuitive Surgical", "Abbott Laboratories", "Labcorp Holdings", "Johnson & Johnson", "Gilead Sciences", "Thermo Fisher Scientific", "CVS Health", "UnitedHealth Group", "Elevance Health", "Centene", "Humana", "Cigna Group", "HCA Healthcare", "McKesson", "Cardinal Health", "Cencora", "Danaher", "Medtronic", "Stryker", "Becton Dickinson", "Baxter International", "Boston Scientific", "Edwards Lifesciences", "Zimmer Biomet", "Quest Diagnostics", "Walgreens Boots Alliance"}
THRESH = 0.70

TERMS = ["typescript","javascript","python","c#",".net","node","nestjs","react","next.js","angular","vue","react native","django","rest","graphql","grpc","microservice","event-driven","kafka","websocket","postgres","sql server","mongodb","redis","elasticsearch","mysql","dynamodb","aws","azure","gcp","google cloud","docker","kubernetes","terraform","ci/cd","github actions","jenkins","argo","observability","monitoring","new relic","datadog","latency","performance","reliability","scalab","distributed systems","system design","architecture","api design","security","oauth","rbac","owasp","hipaa","phi","gdpr","compliance","llm","generative ai","genai","agent","agentic","multi-agent","rag","retrieval","prompt","evaluation","evals","mcp","machine learning","deep learning","pytorch","tensorflow","inference","embedding","vector","langchain","openai","claude","gemini","full-stack","full stack","backend","frontend","mentor","technical leadership","code review","cross-functional","stakeholder","roadmap","ownership","agile","data model","etl","data pipeline","spark","linux","go ","golang","rust","c++","java","kotlin","swift","scala","ruby","php","salesforce","crm","healthcare","clinical","pharmacy","payments","fintech"]
DOMAIN = {"healthcare","clinical","pharmacy","payments","fintech","salesforce","crm"}
NOT_HAVE = set(filter(None, os.environ.get("CANDIDATE_NOT_HAVE", "").lower().split(",")))  # EDIT: skills the candidate lacks, comma separated, never "fixed" by tailoring

def terms_in(text):
    t = text.lower(); out = set()
    for k in TERMS:
        pat = r"(?<![a-z0-9])" + re.escape(k.strip()) + r"(?![a-z0-9])" if k.strip() == k else re.escape(k)
        if re.search(pat, t): out.add(k)
    return out

texts = json.load(open(os.path.join(SCRAPE, "posting_text.json")))
res_terms = {os.path.basename(GENERAL): terms_in(open(GENERAL).read().replace("\\#", "#")), os.path.basename(HEALTH): terms_in(open(HEALTH).read().replace("\\#", "#"))}
q = list(csv.DictReader(open(os.path.join(SCRAPE, "apply_queue.csv"))))
tailor = []
for r in q:
    base = HEALTH if r["company"] in HEALTH_COS else GENERAL
    rt = res_terms[os.path.basename(base)]
    jd = texts.get(r["url"], "")
    if len(jd) > 800:
        open(os.path.join(HERE, "jd", f"{r['id']}.txt"), "w").write(jd)
        jt = terms_in(jd)
        fixable = {k for k in jt if k not in NOT_HAVE and k not in DOMAIN}
        overlap = len(jt & rt) / len(jt) if jt else 1.0
        fix_overlap = len(fixable & rt) / len(fixable) if fixable else 1.0
        missing = sorted(fixable - rt)
        r["notes"] = f"overlap={overlap:.2f} fixable={fix_overlap:.2f} missing={','.join(missing)[:150]}"
        if fix_overlap < THRESH and missing:
            r["resume"] = ""  # to be produced by tailor
            tailor.append({"id": r["id"], "company": r["company"], "title": r["title"], "base_tex": base, "jd_path": os.path.join(HERE, "jd", f"{r['id']}.txt"), "overlap": f"{fix_overlap:.2f}", "missing": ",".join(missing), "url": r["url"]})
        else:
            r["resume"] = base.replace(".tex", ".pdf")
    else:
        r["resume"] = base.replace(".tex", ".pdf"); r["notes"] = "no JD text saved; base resume"
with open(os.path.join(SCRAPE, "apply_queue.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(q[0].keys())); w.writeheader(); w.writerows(q)
with open(os.path.join(HERE, "tailor_queue.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["id", "company", "title", "base_tex", "jd_path", "overlap", "missing", "url"]); w.writeheader(); w.writerows(tailor)
import collections
print(f"{len(q)} jobs; base resume as-is: {sum(1 for r in q if r['resume'])}; need tailoring: {len(tailor)}")
print("tailor by company:", collections.Counter(t["company"] for t in tailor).most_common(12))
print("most common missing fixable terms:", collections.Counter(m for t in tailor for m in t["missing"].split(",") if m).most_common(15))
