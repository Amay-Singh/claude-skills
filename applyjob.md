Run the job application bot from `/Users/amays/Desktop/Job Hunt/`.

## Architecture

**Sequential one-at-a-time flow:**
1. Open Chrome (persistent profile, keeps LinkedIn login)
2. Browse LinkedIn job search (logged in)
3. Click on a job listing, read the job description
4. **Evaluate the job** (score 1-5, archetype detection, gap analysis)
5. If score < 3.5, skip and move to next job. If 3.5-3.9, log as "Evaluated - Low Fit". If 4.0+, proceed to apply.
6. Check if the job requirements are a close match to the base resume
7. If requirements differ significantly, generate a tailored resume using the `/make-resume` process (automated, no user input needed)
8. **Generate draft answers** for common application questions using the JD + CV context
9. Grab the Apply button URL (external link to company ATS)
10. Open a new tab, navigate to the Apply URL
11. Fill the form like a human (character-by-character typing, mouse movements, scrolling)
12. **Fill text-area questions** (cover letter, "why this role", etc.) using the pre-drafted answers
13. **Generate and upload cover letter** if the form has a cover letter field
14. Upload the appropriate resume (tailored if generated, base otherwise)
15. Submit, verify confirmation page or detect errors
16. Log result to applied or broken CSV with the resume path used, score, and archetype
17. **Log interview prep notes** (STAR stories, company research) to `interview_prep/` folder
18. Close the tab, go back to LinkedIn, click next job

## Job Evaluation (NEW — runs before applying)

When the bot reads a JD, evaluate it across these dimensions before deciding to apply:

### Archetype Detection
Classify the role into one or more types:
| Archetype | Key signals in JD |
|-----------|-------------------|
| Full Stack / SWE | "full stack", "frontend + backend", "React", "Node", "system design" |
| Backend / Infrastructure | "distributed systems", "APIs", "microservices", "scalability" |
| AI / ML Engineer | "LLM", "RAG", "fine-tuning", "ML pipelines", "model deployment" |
| AI Platform / LLMOps | "observability", "evals", "pipelines", "monitoring", "reliability" |
| Agentic / Automation | "agent", "HITL", "orchestration", "workflow", "multi-agent" |
| Solutions Engineer | "client-facing", "integration", "demo", "technical sales", "field" |

### Scoring (1-5 scale)
| Dimension | What it measures |
|-----------|-----------------|
| CV Match | Skills, experience, proof points alignment with JD |
| Role Alignment | How well it fits target roles (SWE, Full Stack, AI Engineer) |
| Comp Signal | Salary range vs $180K+ target (5=top quartile, 1=well below) |
| Culture Signals | Remote policy, team size, growth stage, tech stack |
| Red Flags | Blockers or warnings (negative adjustments) |
| **Global Score** | Weighted average of above |

**Score thresholds:**
- 4.5+ — Strong match, apply immediately
- 4.0-4.4 — Good match, apply
- 3.5-3.9 — Decent but not ideal, log as "Evaluated - Low Fit" and skip
- Below 3.5 — Skip entirely, do not apply

### Gap Analysis
For each JD requirement, map to specific lines in the resume:
1. Is it a hard blocker or nice-to-have?
2. Can adjacent experience cover the gap?
3. Mitigation strategy (reword resume bullet, highlight related project)

**NEVER fabricate experience. Only reframe real experience using JD vocabulary.**

### Comp Research (quick)
Use WebSearch to check:
- Glassdoor/Levels.fyi salary data for the role + company
- Company reputation for comp
- If comp data found, factor into score. If not, skip this dimension.

## Draft Application Answers (NEW — generated before form filling)

For jobs scoring 4.0+, pre-generate answers for common form questions:

### Tone: "I'm choosing you"
The candidate has options and is choosing this company for concrete reasons.

**Rules:**
- Confident without arrogance: "I've spent the past year building production AI systems — your role is where I want to apply that experience next"
- Specific and concrete: Always reference something REAL from the JD and something REAL from experience
- Direct, no fluff: 2-4 sentences per answer. No "I'm passionate about..." or "I would love the opportunity to..."
- The hook is the proof, not the claim: Instead of "I'm great at X", say "I built X that does Y"

**Avoid these cliche phrases in ALL generated text:**
- "passionate about" / "results-oriented" / "proven track record"
- "leveraged" (use "used" or name the tool)
- "spearheaded" (use "led" or "ran")
- "facilitated" (use "ran" or "set up")
- "synergies" / "robust" / "seamless" / "cutting-edge" / "innovative"
- "demonstrated ability to" / "best practices" (name the practice)

**Framework per question:**
- **Why this role?** → "Your [specific thing from JD] maps directly to [specific thing I built]."
- **Why this company?** → Mention something concrete about the company. "I've been using [product] for [time/purpose]."
- **Relevant experience?** → One quantified proof point. "Built [X] that [metric]."
- **Good fit?** → "I sit at the intersection of [A] and [B], which is exactly where this role lives."
- **Additional info?** → Brief mention of notable projects (Bookit Travel AI, Signify work)

### Cover Letter Generation
If the application form has a cover letter upload or text field:
1. Generate a 1-page cover letter
2. Map JD requirements to specific proof points from resume
3. Use the same "I'm choosing you" tone
4. Keep it to 3-4 paragraphs: hook, proof, fit, close
5. Save to `/Users/amays/Desktop/Resumes/Tailored/CoverLetter_[CompanyName].pdf`

## Interview Prep (NEW — logged after each application)

After each successful application, generate and save interview prep notes:

### STAR+R Stories
For the top 3-5 JD requirements, prepare STAR+Reflection stories:

| # | JD Requirement | S (Situation) | T (Task) | A (Action) | R (Result) | Reflection |
|---|---------------|---------------|----------|------------|------------|------------|

The **Reflection** column captures what was learned or what would be done differently — this signals seniority.

### Story Bank
Save stories to `/Users/amays/Desktop/Job Hunt/interview_prep/story_bank.md`. Over time this builds a reusable bank of 5-10 master stories that can answer any behavioral question. Check if a story already exists before adding duplicates.

### Company Research Notes
For each application, save a quick research brief to `/Users/amays/Desktop/Job Hunt/interview_prep/[CompanyName].md`:
1. **AI/Tech Strategy** — What AI/ML products do they have? What's their stack?
2. **Recent Moves** — Funding, acquisitions, product launches, leadership changes (last 6 months)
3. **Engineering Culture** — How they ship, tech stack, remote policy, Glassdoor highlights
4. **Likely Challenges** — Scaling pain points, migrations, reliability issues
5. **My Angle** — What unique value I bring, which projects to highlight, what story to tell

## LinkedIn Outreach (NEW — post-apply power move)

After applying to a high-score job (4.5+), generate a LinkedIn outreach message:

1. **Identify targets** via WebSearch:
   - Hiring manager of the team
   - Recruiter assigned to the role
   - 2-3 peers on the team

2. **Generate connection request** (max 300 characters):
   - **Sentence 1 (Hook):** Something specific about their company or challenge (NOT generic)
   - **Sentence 2 (Proof):** Biggest quantifiable achievement relevant to THAT role
   - **Sentence 3 (Ask):** Quick chat, no pressure ("Would love to chat about [specific topic] for 15 min")

3. **Rules:**
   - NO corporate-speak
   - NO "I'm passionate about..."
   - NEVER share phone number
   - Make them want to respond

4. Save the outreach draft to the `job_applied.csv` Notes column

## Portal Scanning (NEW — discover jobs beyond LinkedIn)

Before or alongside LinkedIn browsing, scan additional portals:

### Scan Strategy (3 levels)
1. **Playwright direct** — Navigate to career pages of target companies, read all job listings
2. **Greenhouse API** — For companies on Greenhouse, hit `boards-api.greenhouse.io/v1/boards/{slug}/jobs` for structured JSON
3. **WebSearch queries** — Search across Ashby, Lever, Wellfound with role keywords

### Pre-configured portals to scan
Add career page URLs for companies of interest to `/Users/amays/Desktop/Job Hunt/portals.yml`:
- **AI Labs:** Anthropic, OpenAI, Mistral, Cohere, LangChain, Pinecone
- **AI Platforms:** Retool, Vercel, Temporal, Glean
- **Enterprise:** Salesforce, Twilio, Gong, Dialpad
- **Automation:** n8n, Zapier

### Scan dedup
Track all URLs seen in `/Users/amays/Desktop/Job Hunt/scan_history.tsv` to avoid re-evaluating the same listing.

## CSV System
- `job_applied.csv` — successful confirmed applications (columns: Company, Job Title, Location, Salary Range, Application URL, ATS, Date Applied, Score, Archetype, Notes, Resume Used)
- `job_broken.csv` — failures (no form, spam flagged, errors)
- `job_evaluated.csv` — jobs that were evaluated but not applied to (columns: Company, Job Title, Score, Archetype, Reason Skipped, URL, Date)

**Resume System:**
- Base resume: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_6.0.pdf`
- Base .tex source: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_6.0.tex`
- Tailored resumes saved to: `/Users/amays/Desktop/Resumes/Tailored/` (create if doesn't exist)
- Tailored resume naming: `Amay_Resume_[CompanyName]_[JobTitle]_[YYYY-MM-DD].pdf` (e.g., `Amay_Resume_Stripe_SeniorSWE_2026-04-07.pdf`)
- Cover letters saved to: `/Users/amays/Desktop/Resumes/Tailored/CoverLetter_[CompanyName]_[JobTitle]_[YYYY-MM-DD].pdf`
- **Resume tracking:** Maintain `/Users/amays/Desktop/Job Hunt/resume_log.csv` mapping each job to its resume:
  - Columns: Company, Job Title, Date, Resume Path, Cover Letter Path, Score, Archetype, JD Keywords Used
  - This lets you find exactly which resume was sent to which company for interview prep

**Script:** `run_apply.py`

## Pre-Flight: Base Resume Check
Before starting the bot, verify the base resume is up to date:
1. Check if `Amay_Resume_Signify_6.0.tex` exists and when it was last modified
2. If the base resume is older than 30 days, suggest running `/make-resume` first to refresh it with current LinkedIn market data
3. `/make-resume` will scrape live job postings, run a skills gap analysis, and rebuild the base resume with ATS-optimized keywords — this makes every tailored resume downstream stronger
4. Once the base resume is current, the bot's per-job tailoring (below) handles the fine-tuning

## Resume Tailoring Logic

When the bot clicks on a job listing and reads the job description, it should:

1. Extract 15-20 keywords from the JD
2. Compare against the base resume (`Amay_Resume_Signify_6.0.tex`)
3. If 70%+ of the required skills already appear in the base resume, use the base resume as-is
4. If 50-70% match, generate a quick tailored resume (inline):
   - Read the base .tex file
   - Adjust the Professional Summary to reference the specific role/domain, injecting JD keywords
   - Reorder or emphasize skills that match the JD
   - Adjust bullet points to highlight relevant experience (do NOT fabricate experience)
   - Reframe existing experience using JD vocabulary (e.g., "LLM workflows with retrieval" becomes "RAG pipeline design" if that's what the JD says)
   - Only add skills/keywords the candidate actually has (reference the base resume for truth)
   - Compile to PDF using `tectonic`
   - Save to `/Users/amays/Desktop/Resumes/Tailored/Amay_Resume_[CompanyName].pdf`
   - Use this tailored PDF when filling the application form
5. If less than 50% match BUT score is still 4.0+ (strong role fit despite different keywords), run `/make-resume` in automated mode:
   - Pass the JD text, base resume path, target role, and location as context
   - Skip the interactive questions (use defaults from Profile section)
   - This does a deeper rewrite: scrapes similar LinkedIn postings for that role type, rebuilds bullets with market-aligned keywords
   - Save output to `/Users/amays/Desktop/Resumes/Tailored/Amay_Resume_[CompanyName].pdf`

### Keyword Injection Strategy (ethical, truth-based)
Examples of legitimate reformulation:
- JD says "RAG pipelines" and CV says "LLM workflows with retrieval" → change to "RAG pipeline design and LLM orchestration workflows"
- JD says "MLOps" and CV says "observability, evals, error handling" → change to "MLOps and observability: evals, error handling, cost monitoring"
- JD says "stakeholder management" and CV says "collaborated with team" → change to "stakeholder management across engineering, operations, and business"

**NEVER add skills the candidate does not have. Only reformulate real experience with the exact vocabulary of the JD.**

## Profile
- Name: Amay Singh
- Email: amaysingh@outlook.com
- Phone: (972) 900-5973
- LinkedIn: https://linkedin.com/in/amay-singh-sde
- GitHub: https://github.com/Amay-Singh
- Location: San Francisco, CA
- US Citizen
- Base Resume: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_6.0.pdf`
- Base .tex: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_6.0.tex`

## Search Criteria
- Roles: Senior SWE, SWE, Full Stack, Senior Backend, Staff SWE, Application Engineer, Senior Full Stack, Backend, AI Engineer, Prompt Engineer
- Location: SF + surrounding cities (San Bruno, South SF, San Mateo, Palo Alto, Mountain View, Sunnyvale, Santa Clara, San Jose, etc.)
- Salary: $180K+, Mid-Senior + Associate, Full-time, Last month
- Filters out: QA, test, SDET, quality assurance, platform engineering

## Anti-Bot Measures
- Use Chrome (not Brave) with persistent profile for cookies
- playwright-stealth for navigator overrides
- Character-by-character typing with random delays (30-150ms per keystroke)
- Random mouse movements before clicking elements
- Natural scrolling between form fields
- Random pauses mid-typing to simulate thinking
- One job at a time, no parallel workers
- Human-like delays between actions (2-5 seconds between pages)

## Form Filling
- Detect ATS type (Greenhouse iframe, Ashby, Lever, Workday, generic)
- Fill all text fields using human_fill (character by character)
- Handle dropdowns (country, authorization, sponsorship, EEO)
- **Fill text-area questions** (why this role, cover letter, etc.) using the pre-drafted answers
- **Upload cover letter** if form has a cover letter field
- Upload the correct resume (base or tailored)
- Check all consent checkboxes
- Take screenshot before submit
- Click submit
- Wait 3-5 seconds, read page text
- Check for success signals: "thank you", "application submitted", "received"
- Check for error signals: "spam", "required field", "error", "captcha"
- Take screenshot after submit
- Only mark as Applied if confirmed. Otherwise mark as Broken.

## Post-Submit Verification (CRITICAL)
After clicking submit, the bot MUST:
1. Wait 3-5 seconds for the page to update
2. Take a screenshot of the result page
3. Read the page body text
4. Look for confirmation messages ("thank you", "submitted", "received")
5. Look for error messages ("spam", "error", "required", "flagged", "captcha")
6. Check if the form is still visible (means validation failed)
7. Only log to `job_applied.csv` if a genuine confirmation message is found
8. Log to `job_broken.csv` if any error detected or no confirmation found
9. Never mark "unconfirmed" submissions as applied

## Post-Apply Actions
After each successful application:
1. Log to `resume_log.csv` — Company, Job Title, Date, Resume Path, Cover Letter Path, Score, Archetype, JD Keywords Used
2. Generate STAR+R interview prep notes → save to `interview_prep/[CompanyName]_[JobTitle].md`
3. Include at the top of the interview prep file: `Resume used: [full path to the tailored or base resume]` so you know exactly what they're reading
4. Generate company research brief → append to same file
5. If score was 4.5+, generate LinkedIn outreach draft → save to Notes column in CSV
6. Update story bank if new stories were generated

## To run

**Dashboard (recommended):**
```bash
cd "/Users/amays/Desktop/Job Hunt/dashboard" && ./start.sh
```
Opens at http://localhost:8420. Launches your real Chrome with CDP for bot-proof form filling. Select jobs and bulk apply from the UI.

**CLI (legacy):**
```bash
cd "/Users/amays/Desktop/Job Hunt" && python3 run_apply.py
```

## Clearing broken entries
```bash
cd "/Users/amays/Desktop/Job Hunt" && head -1 job_broken.csv > /tmp/bh.csv && cp /tmp/bh.csv job_broken.csv
```
