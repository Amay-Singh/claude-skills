Run the career-site application pipeline in `applyjob/`: one Claude worker per job, driving a dedicated Chrome over CDP with Playwright MCP, from a CSV queue of postings scraped from company career sites.

This replaced the March 2026 LinkedIn bot (`run_apply.py`, dashboard). Everything below is the November 2026 design.

## Architecture

```
scrape (xlsx of postings)  ->  apply_queue.csv  ->  fit_check.py  ->  tailor_runner.py (Opus, only low-overlap rows)
                                                                  ->  driver.py (one Sonnet worker per row, Playwright MCP over CDP)
                                                                  ->  apply_log.csv + logs/apply_<id>.log
```

| File | Purpose |
|---|---|
| `apply_queue.csv` | Source of truth, one row per job. Columns: `id, fit, company, title, ats, url, pay_max, status, resume, notes`. Statuses: `queued, in_progress, applied, needs_user, broken, bot_detected, skipped`. Gitignored. |
| `apply_log.csv` | Append-only result log (ts, id, company, title, ats, status, notes, resume, url). |
| `driver.py` | Runs one `claude -p` worker per job with Playwright MCP attached to the bot Chrome over CDP (`mcp-config.json`, 127.0.0.1:9222). Kills orphaned MCP processes and closes stray tabs between jobs. |
| `apply-prompt.md` | Worker instructions template. Copy to `apply-prompt.local.md` (gitignored) and fill the candidate profile placeholders; the driver prefers the `.local` file. |
| `ats_credentials.txt` | One line `password=...`, the generated password used for every ATS account the bot creates. chmod 600, gitignored. |
| `fit_check.py` | Compares each JD against the base resume `.tex` (term overlap, threshold 0.70), writes `jd/<id>.txt`, sets the `resume` column, and writes `tailor_queue.csv` for low-overlap rows. |
| `tailor_runner.py`, `tailor-prompt.md` | Opus workers that produce a one-page tailored `.tex`/`.pdf` from the base resume without adding any new claim. |
| `resumes/` | The only folder the browser tool may upload from. Gitignored. |
| `logs/` | Per-job worker transcripts and `driver_run*.txt` run logs. Gitignored. |

Environment variables: `APPLY_QUEUE`, `SCRAPE_DIR`, `RESUME_GENERAL_TEX`, `RESUME_HEALTH_TEX`, `CANDIDATE_NOT_HAVE`, `TAILORED_DIR`.

## Driver flags

```
python3 -I driver.py [--retry-status needs_user,broken] [--only-ats google,apple] [--exclude-ats workday]
                     [--ids 1,2,3] [--exclude-ids 4,5] [--limit N] [--model claude-sonnet-5-5] [--dry-run]
```

- Always launch with `nohup python3 -I driver.py ... > logs/driver_runN.txt 2>&1 &`; a foreground run of 20+ jobs exceeds any tool timeout.
- Create a file named `PAUSE` in the folder to stop after the current job. Delete it before relaunching.
- The driver loads the prompt once at startup; after editing the prompt, pause and relaunch.
- Rows whose notes contain `limit of 3 applications` or `captcha`, and rows with status `skipped`, are never retried automatically. Use `--ids` to force one.
- Order: highest `fit` first, non-stretch titles before Staff/Lead/Principal, higher `pay_max` first.
- `DRIVER_DONE` on the last line of the run log carries the final status counter.

## Bot Chrome

- A separate Chrome profile launched with `--remote-debugging-port=9222 --remote-debugging-address=127.0.0.1`. The window is for the workers only; never browse in it by hand while a run is going.
- Must be signed in to: Google (Google careers), Apple (jobs.apple.com, session expires within about a day), Outlook web (verification codes and password resets), LinkedIn if any ATS offers LinkedIn autofill.
- Keep one Outlook tab open so the window never closes; the driver's `tidy_chrome` enforces this and closes everything else between jobs.
- Check sign-in state before a run: connect over CDP, open myaccount.google.com, jobs.apple.com/en-us/profile/info and outlook.live.com/mail/0/, and see whether they redirect to a login page.

## Worker rules (in `apply-prompt.md`)

These came from real failures and must stay in the prompt:

1. **Truth only.** Fill every field from the profile; never invent. Custom answers are 2 to 5 plain first-person sentences grounded only in the background section, no cliches, no em dashes.
2. **Accounts.** Most sites have no account yet, so a fresh Create Account is the normal path. Only conclude an account exists if the site says so explicitly. Then use Forgot Password and read the reset mail from Outlook.
3. **Junk folder.** ATS mail (Workday especially) often lands in Junk. Check Inbox and `outlook.live.com/mail/0/junkemail`, waiting up to 5 minutes for reset mail and 3 minutes for codes, refreshing once a minute.
4. **Saved passwords.** If the browser autofills a different saved password for a tenant, try it once before anything else; it is the candidate's own earlier credential.
5. **WOTC and IRS Form 8850.** Tax credit questionnaires (SNAP, TANF, unemployment, veteran status, felony, vocational rehab, SSI, Empowerment Zone) are facts only the candidate knows. Choose decline or skip if offered; otherwise do not answer, do not e-sign, report `needs_user`. Never e-sign anything under penalty of perjury.
6. **EEO.** Choose "Decline to self-identify" when offered; otherwise use exactly what the candidate wrote in the profile.
7. **Bot walls.** Captcha or "verify you are human" means report `bot_detected` and stop; the human does those rows.
8. **Tab hygiene.** One application tab plus at most one Outlook tab; close everything the worker opened.
9. **Verification.** Screenshot before submit. Success only if the page says thank you, submitted, received or application complete. If the form is still visible, fix once and resubmit once. Never log an unconfirmed submission as applied.
10. **Output.** Exactly one JSON object on the last line: `{"status": ..., "notes": ..., "confirmation_url" | "stopped_at_url": ...}`.

## Queue hygiene

- **Level filter.** Set the candidate's ceiling and skip titles above it before applying (for a senior candidate: Lead, Staff, Senior Staff, Principal, Distinguished, Technical Leader, Meta "(Technical Leadership)", Salesforce LMTS/PMTS). Mark them `skipped` with a note so they are never retried.
- **Honest skips.** Postings whose hard requirements the candidate lacks (language, degree, clearance) are `skipped`, not applied to.
- **Google** allows 3 applications per 30 days per account. The driver filters those rows out; retry after the window with `--ids`.
- **Workday** tenants lock accounts after a few failed autofill attempts; reset by hand through Forgot Password, then rerun with `--ids`.
- Walmart, Palo Alto Networks, Supermicro and AmEx re-date postings; dedupe by URL, not by date.

## Resume rules

- Never ship a PDF without an extraction check: run pypdf and pdfminer on it and confirm every keyword survives (a Latin Modern build extracted "T echnical" and "A WS" and drew rejections). Arial via fontspec with kerning and ligatures off, standard section names, visible URLs.
- Tailoring (`tailor-prompt.md`) may reorder, reword with the JD's vocabulary and change the headline; it may never add a skill, employer, metric, date or certification. Output must compile with `tectonic` and be exactly one page.
- Resumes, queues, logs and credentials stay out of the repo; see `.gitignore`.

## Monitoring (optional)

- A heartbeat (TinMan or a launchd job every 20 minutes) that reads the newest `driver_run*.txt`, `apply_queue.csv` and the mail log, and reports `RUN <state> | results n | applied a needs_user b broken c skipped d`.
- A mail watcher that reads Outlook Inbox and Junk over CDP every 15 minutes, dedupes by conversation id, and tags JOB vs OTHER with a tightened keyword regex plus an exclusion list (promos, bank alerts, utilities). It must skip while the driver is running so the two never share the Chrome window.
- On a laptop, launchd jobs stop when the machine sleeps on battery; use `caffeinate -i -s` while on AC.

## Hand items the bot cannot do

Captchas, Workday account resets that never send mail, unverified Workday accounts, WOTC forms, assessments, and any site whose session the candidate must sign in to (Apple). The queue notes name the exact step and URL for each.
