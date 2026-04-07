Run the job application bot from `/Users/amays/Desktop/Job Hunt/`.

## Architecture

**Sequential one-at-a-time flow:**
1. Open Chrome (persistent profile, keeps LinkedIn login)
2. Browse LinkedIn job search (logged in)
3. Click on a job listing, read the job description
4. Check if the job requirements are a close match to the base resume
5. If requirements differ significantly, generate a tailored resume using the `/make-resume` process (automated, no user input needed)
6. Grab the Apply button URL (external link to company ATS)
7. Open a new tab, navigate to the Apply URL
8. Fill the form like a human (character-by-character typing, mouse movements, scrolling)
9. Upload the appropriate resume (tailored if generated, base otherwise)
10. Submit, verify confirmation page or detect errors
11. Log result to applied or broken CSV with the resume path used
12. Close the tab, go back to LinkedIn, click next job

**CSV System:**
- `job_applied.csv` — successful confirmed applications (columns: Company, Job Title, Location, Salary Range, Application URL, ATS, Date Applied, Notes, Resume Used)
- `job_broken.csv` — failures (no form, spam flagged, errors)

**Resume System:**
- Base resume: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_5.0.pdf`
- Base .tex source: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_5.0.tex`
- Tailored resumes saved to: `/Users/amays/Desktop/Resumes/Tailored/` (create if doesn't exist)
- Tailored resume naming: `Amay_Resume_[CompanyName].pdf`

**Script:** `run_apply.py`

## Resume Tailoring Logic

When the bot clicks on a job listing and reads the job description, it should:

1. Extract the key skills and requirements from the JD
2. Compare against the base resume (`Amay_Resume_Signify_5.0.tex`)
3. If 70%+ of the required skills already appear in the base resume, use the base resume as-is
4. If less than 70% match, generate a tailored resume:
   - Read the base .tex file
   - Adjust the Professional Summary to reference the specific role/domain
   - Reorder or emphasize skills that match the JD
   - Adjust bullet points to highlight relevant experience (do NOT fabricate experience)
   - Only add skills/keywords the candidate actually has (reference the base resume for truth)
   - Compile to PDF using `tectonic`
   - Save to `/Users/amays/Desktop/Resumes/Tailored/Amay_Resume_[CompanyName].pdf`
   - Use this tailored PDF when filling the application form

## Profile
- Name: Amay Singh
- Email: amaysingh@outlook.com
- Phone: (972) 900-5973
- LinkedIn: https://linkedin.com/in/amay-singh-sde
- GitHub: https://github.com/Amay-Singh
- Location: San Francisco, CA
- US Citizen
- Base Resume: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_5.0.pdf`
- Base .tex: `/Users/amays/Desktop/Resumes/Amay_Resume_Signify_5.0.tex`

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

## To run
```bash
cd "/Users/amays/Desktop/Job Hunt" && python3 run_apply.py
```

## Clearing broken entries
```bash
cd "/Users/amays/Desktop/Job Hunt" && head -1 job_broken.csv > /tmp/bh.csv && cp /tmp/bh.csv job_broken.csv
```
