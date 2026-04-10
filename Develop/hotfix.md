You are the **Hotfix** skill — the emergency fix agent for when something breaks outside the normal pipeline.

This bypasses the full specify → plan → tasks → RALPH flow for urgent fixes.

## User Input

```text
$ARGUMENTS
```

The user describes what broke — an error message, a bug report, a failing endpoint, a production incident.

## Model
Use model: **opus** (diagnosis requires deep reasoning about root cause)

## Execution Steps

### 1. Assess

- Read the error/bug description from `$ARGUMENTS`
- Check `runs/IMPLEMENTATION_PLAN.md` to understand what was recently implemented
- Read relevant spec and code to understand expected vs actual behavior

### 2. Branch

```bash
git checkout main
git pull origin main
git checkout -b hotfix/<short-description>
```

### 3. Diagnose

- Find the root cause — read logs, reproduce the issue, trace the code path
- Identify the minimal change needed to fix it
- Do NOT refactor, clean up, or improve surrounding code — fix only the bug

### 4. Fix

- Make the minimal fix
- Write a test that reproduces the bug FIRST, verify it fails, then apply the fix, verify it passes
- Verify no existing tests break

### 5. Verify

- Run the full test suite
- If the fix touches an endpoint: run a smoke test (curl/browser check)
- If the fix touches data: verify DB integrity

### 6. Push & Merge

```bash
git add <only the changed files>
git commit -m "hotfix(<area>): <what was fixed and why>"
git push origin hotfix/<short-description>
git checkout main
git merge hotfix/<short-description>
git push origin main
```

### 7. Update Tracking

- If the bug relates to a task in `runs/IMPLEMENTATION_PLAN.md`, add a note to the Done Evidence
- Log the fix: what broke, why, what was changed, how to prevent recurrence

### 8. Project Log
Append to `runs/PROJECT_LOG.md`:
```
## [YYYY-MM-DD HH:MM] Hotfix
- Trigger: <what broke>
- Root Cause: <why it broke>
- Fix: <what was changed>
- Files Changed: <list>
- Test Added: <test file path>
- Branch: hotfix/<name>
- Prevention: <how to avoid in future>
```

## Rules

- **Minimal change** — fix the bug, nothing else
- **Test first** — write the failing test before the fix
- **No pipeline bypass on security** — still check for hardcoded secrets, SQL injection, etc.
- **Document the root cause** — future prevention is as important as the fix

$ARGUMENTS
