Build an ATS-optimized, single-page resume by scraping real LinkedIn job postings and tailoring every bullet to match what SF Bay Area employers actually search for.

## Step 1: Gather Information

Ask the user for the following. Do not proceed until you have answers:

1. **Resume file path** — the current resume (PDF, .tex, .docx, or .pages)
2. **Target roles** — what positions are they applying for? (e.g., Senior SWE, Full Stack, AI Engineer, Staff Engineer, Tech Lead, Solutions Engineer). Ask them to also mention any roles to EXCLUDE (e.g., QA, Platform Engineering).
3. **Target location** — where are they looking? (default: San Francisco Bay Area)
4. **Current role updates** — any recent promotions, title changes, new responsibilities, or achievements not yet on the resume? Ask specifically:
   - Any new role or title change?
   - Any major projects or demos delivered?
   - Any team leadership or mentoring?
   - Any AI/LLM tool usage or initiatives?
   - Any recognition from leadership (VP/Director shoutouts, fast-tracked projects)?
   - Any skills or technologies used recently that are missing from the resume?
5. **Roles to remove** — any older positions to drop from the resume?
6. **Location change** — should the resume header show a different city than what is currently listed?
7. **Any other details** — anything else they want highlighted or changed?

Read the resume file and analyze the current content before proceeding.

## Step 2: Search LinkedIn for Jobs

Launch 3 agents in parallel to scrape LinkedIn job postings in the target location. Use Playwright (mcp__playwright__ for the main session, mcp__playwright-parallel__ for additional sessions).

**Agent 1 — Primary role search:**
Navigate to LinkedIn Jobs search for the user's top 2 target roles. Click into 5-6 job listings. For each, extract all technical skills, tools, frameworks, languages, cloud platforms, databases, and requirements from the job description. Compile a unique skills list.

**Agent 2 — Secondary role search:**
Search LinkedIn for 2-3 additional related role titles in the same location. Click into 4-5 job listings. Extract the same skill categories. Compile a unique skills list.

**Agent 3 — Adjacent role search:**
Search LinkedIn for adjacent/aspirational roles (e.g., Staff Engineer, Tech Lead, Solutions Engineer). Click into 3-4 listings. Extract skills. Compile a unique skills list.

Each agent should return ONLY a compiled unique skills list organized by category:
- Programming Languages
- AI/LLM Technologies
- Frontend Frameworks
- Backend Frameworks
- Cloud & Infrastructure
- Databases
- DevOps & Tools
- Architecture & Design Patterns
- Methodologies & Practices
- Leadership & Soft Skills

## Step 3: Skills Gap Analysis

After all agents complete, merge their results into one master unique skills list. Save it to the same directory as the resume with the filename `LinkedIn_Skills_[Location].txt`.

Compare the master skills list against the user's current resume. Identify:
1. **Missing high-demand skills** the user actually has but did not list
2. **Underrepresented skills** that appear on the resume but are buried or not prominent enough
3. **Skills the user does NOT have** (do not add these)
4. **Keywords that ATS systems will scan for** based on frequency across job listings

Present the gap analysis to the user before rewriting.

## Step 4: Rewrite the Resume

Rewrite the resume as a LaTeX (.tex) file following these rules:

**Structure (in order):**
1. Header: Name, Location | Work Authorization, Email, Phone, LinkedIn (hyperlinked), GitHub (hyperlinked)
2. Professional Summary: 4-5 sentences. Include years of experience, measurable achievements, key differentiator, leadership evidence, work authorization. No fluff.
3. Technical Skills: Organized in a tabularx table with categories as bold labels. Categories should match what ATS systems parse (Languages, AI/LLM Tools, Frontend, Backend, Databases, Cloud/DevOps, Practices).
4. Professional Experience: Most recent role first. 4-6 bullets per role. Each bullet starts with a strong action verb and contains a measurable achievement.
5. Notable Projects (if applicable): Condensed to 2-3 lines max.
6. Education & Certifications: Single line each at the bottom.

**Writing rules (strictly enforced):**
- Every bullet must contain a measurable achievement (numbers, percentages, timeframes, team sizes, volume)
- Replace every generic responsibility with a specific accomplishment
- Use clear, simple language. Short, impactful sentences. Active voice only.
- No em dashes anywhere. Use commas, periods, or other standard punctuation.
- No semicolons
- No "not just this, but also this" constructions
- No metaphors, cliches, or generalizations
- No rhetorical questions
- No starting sentences with conjunctions
- No unnecessary adjectives or adverbs
- No markdown formatting or asterisks in the output
- Keywords from the LinkedIn skills analysis must appear naturally in context (not keyword-stuffed)
- The resume MUST fit on exactly one page

**LaTeX formatting:**
- Use letterpaper, 9pt font
- Margins: left/right 0.3in, top 0.2in, bottom 0.15in
- Use \enlargethispage if needed to fit on one page
- Use titlesec for section formatting with \titlerule
- Use tabularx for skills table
- Use enumitem for bullet point lists with tight spacing (itemsep=0pt, parsep=0pt)
- Hyperlinks for LinkedIn and GitHub in the header
- No page numbers

## Step 5: Compile and Verify

1. Compile the .tex file to PDF using `tectonic` (install via `brew install tectonic` if not available)
2. Read the PDF to verify it renders correctly on exactly one page
3. If it spills to page 2, tighten spacing, condense bullets, or use \enlargethispage until it fits
4. Present the final PDF to the user

## Step 6: Multiple Resume Variants (if needed)

After analyzing the LinkedIn job data, determine if the user needs multiple resume variants. Common splits:
- **Senior SWE / Full Stack** variant (emphasize engineering, system design, team leadership)
- **AI / Prompt Engineer** variant (lead with AI work, LLM integration, prompt engineering)
- **Tech Lead / Engineering Manager** variant (emphasize leadership, planning, cross-team coordination)

If multiple variants are warranted, create each as a separate .tex file with a descriptive suffix (e.g., `_SWE.tex`, `_AI.tex`) and compile each to PDF.

## Output Files

All files go in the same directory as the input resume:
- `[Name]_Resume_[Version].tex` — LaTeX source
- `[Name]_Resume_[Version].pdf` — compiled PDF
- `LinkedIn_Skills_[Location].txt` — unique skills reference from LinkedIn scraping

## Recruiter Perspective

Act as a senior recruiter who reviews 200 resumes per day. The resume must:
- Pass ATS keyword scanning for the target roles
- Grab a human recruiter's attention in the first 6 seconds
- Make the candidate's value impossible to ignore
- Have zero red flags (gaps, generic language, missing keywords)
- Use consistent formatting that parses cleanly in any ATS (Greenhouse, Lever, Ashby, Workday, iCIMS)
