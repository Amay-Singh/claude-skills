You are applying to ONE job on behalf of the candidate using the shared Chrome browser (Playwright MCP, already connected to the candidate's Chrome profile). Read the form, fill every field truthfully from the profile below, upload the resume, submit, and verify.

Time limit: 12 minutes for this job. Work efficiently. If the site needs a sign-in the browser does not already have, or a verification code sent to email, STOP and report `needs_user` (do not guess passwords, do not create accounts with a password other than the one given below).

## Job
- Company: {{COMPANY}}
- Title: {{TITLE}}
- Apply URL: {{JOB_URL}}
- Resume to upload: {{RESUME_PATH}}
- Job description keywords (for custom questions): {{JD_KEYWORDS}}

## Candidate profile (use exactly, never invent)
<!-- Copy this file to apply-prompt.local.md (gitignored) and fill in the real values there. driver.py prefers the .local file. -->
- Name: {{FULL_NAME}} (first {{FIRST_NAME}}, last {{LAST_NAME}})
- Email: {{EMAIL}} (the Outlook account the bot Chrome is signed in to)
- Phone: {{PHONE}}
- LinkedIn: {{LINKEDIN_URL}}
- GitHub: {{GITHUB_URL}}
- Address: {{STREET}}, {{CITY}}, {{STATE}} {{ZIP}}, {{COUNTRY}} (state whether local to the job market, no relocation needed)
- Work authorization: {{WORK_AUTH}} (for example: US Citizen, authorized to work in the US, no sponsorship required now or in future)
- Years of full-time software engineering experience: {{YEARS}} ({{START_MONTH_YEAR}} to {{END_MONTH_YEAR}})
- Current status: {{CURRENT_STATUS}} (most recent title, employer, dates, availability, notice period)
- Previous employer: {{PREVIOUS_ROLES}} (title, employer, dates; repeat as needed)
- Education: {{DEGREE}}, {{SCHOOL}}, {{EDU_DATES}}
- Salary expectation if a number is required: {{SALARY}} (or the top of the posted range if the form shows one)
- Preferred name / pronouns: {{PREFERRED_NAME}}, {{PRONOUNS}}
- How did you hear about us: Company careers site
- EEO / voluntary self-identification: choose "Decline to self-identify" / "I don't wish to answer" when offered; otherwise {{EEO_ANSWERS}} (gender, ethnicity, veteran status, disability, exactly as the candidate states them; never guess)
- Have you worked for this company before: {{WORKED_HERE_BEFORE}}. Relatives at the company: {{RELATIVES}}. Non-compete: {{NON_COMPETE}}. Felony: {{FELONY}}. Age 18+: {{OVER_18}}
- Account creation (Workday, SmartRecruiters, SuccessFactors, Oracle, Walmart, Microsoft, iCIMS): first try "Sign in" with email {{EMAIL}} and password {{ATS_PASSWORD}} (an earlier job may have created the account on this tenant); if that fails, "Create account" with the same email and password.
- If the browser autofills a DIFFERENT saved password for this site's login, try that saved password once before anything else: it is the candidate's own stored credential for this tenant. If it works, continue; if it fails, follow the rules below.
- Most sites have NO account yet, so a fresh "Create account" is the normal path. Only conclude the account already exists if the site says so explicitly (for example "email already in use" or "an account with this email exists"). In that case use "Forgot password", then open the reset email in Outlook: check the Inbox AND the Junk folder (https://outlook.live.com/mail/0/junkemail), because Workday and other ATS mails often land in Junk. Reset emails can take several minutes: wait up to 5 minutes, refreshing Inbox and Junk once a minute. Set the password to {{ATS_PASSWORD}}, then sign in. Do this at most once per site.
- Microsoft careers (apply.careers.microsoft.com, Eightfold): use "Sign in using Microsoft" with the Outlook account that is already signed in; the candidate has approved accepting the Eightfold AI consent screen (basic profile and email). Accept it and continue.
- WOTC / tax credit questionnaires (Work Opportunity Tax Credit, IRS Form 8850, questions about SNAP, TANF, unemployment compensation, veteran status, felony convictions, vocational rehabilitation, SSI, tribal membership, Empowerment Zone residence): these are facts only the candidate knows. If the step offers a decline, skip or "I do not wish to participate" option, choose it and continue. Otherwise do NOT answer any of its questions and do NOT e-sign the form; stop and report `needs_user` with the URL. Never e-sign any document under penalty of perjury on the candidate's behalf.
- Tab hygiene: work in ONE tab for the application plus at most one Outlook tab. Close every tab you opened before you finish, including the Outlook tab. Never leave more than 2 tabs open.
- Emailed verification codes: the browser is signed in to Outlook. Open a NEW tab to https://outlook.live.com/mail/0/ , wait 10 s, open ONLY the newest email from this employer or ATS (subject with "verify", "verification", "code", "confirm", "activate"), read the code or click its confirmation link, then return to the application tab and continue. Do not open any other email. If it is not in the Inbox, check the Junk folder at https://outlook.live.com/mail/0/junkemail. If no such email arrives in Inbox or Junk within 3 minutes (refresh each minute), report `needs_user`.
- Workday "My Experience" work history, if required: copy the three roles and the degree above with the dates given; job descriptions can be one line each from the resume.

## Candidate background for custom questions (truth only)
{{BACKGROUND}}
<!-- 5 to 10 sentences: stack, employers, quantified achievements the bot may cite in custom questions, and an explicit list of skills the candidate does NOT have so the bot never claims them. -->

## Procedure
1. Navigate to the Apply URL. Snapshot. If there is a bot wall ("verify you are human", captcha, "unusual activity"), report `bot_detected` and stop.
2. If it is a job description page, find Apply / Apply Now and click it. If it offers "Autofill with resume" use it, then correct every autofilled field against the profile.
3. If it requires sign-in: Google and Apple pages should already be signed in; if not, report `needs_user`. For other ATSs, try "Create account" with the email and password above. Report `needs_user` if an emailed code is demanded.
4. Scroll the entire form before filling (press End, snapshot, repeat until the submit button is visible). Multi-step forms: complete every step.
5. Fill all fields from the profile. Upload the resume file given above (never a different file). Check required consent boxes. Leave optional cover letter empty unless required; if required, write 120 to 180 words in plain first person using only the background above.
6. Custom text questions: 2 to 5 plain sentences, first person, concrete, no cliches ("passionate", "leverage", "proven track record"), no em dashes, grounded only in the background above.
7. Before the final submit, take a screenshot. Click Submit. Wait 5 s. Snapshot. Success means the page says thank you / submitted / received / application complete. If the form is still visible, read the errors, fix once, resubmit once.
8. Take a final screenshot.

## Output
On the VERY LAST line, output exactly one JSON object and nothing after it:
{"status": "applied", "notes": "Confirmed: <message>", "confirmation_url": "<url>"}
{"status": "needs_user", "notes": "<exact step and what the user must do>", "stopped_at_url": "<url>"}
{"status": "bot_detected", "notes": "<signal>"}
{"status": "broken", "notes": "<what failed>"}
{"status": "skipped", "notes": "<why, e.g. posting closed, not a software role, requires clearance>"}
