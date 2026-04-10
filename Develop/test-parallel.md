## Model
Use model: **sonnet** (test execution is structured work)

Run Playwright tests in parallel for the current project. Used for faster test suite execution.

Find the project root by searching for `playwright.config.ts` in the current directory or subdirectories, then cd into that directory.

Run using the Playwright Test runner with parallel workers:

```bash
npx playwright test --workers=4 $ARGUMENTS
```

If no arguments provided, run all tests with 4 parallel workers. Examples:
- `/test-parallel` — run all tests, 4 workers
- `/test-parallel tests/e2e/` — run all e2e tests in parallel
- `/test-parallel --workers=8` — run with 8 workers

Report results clearly: passed/failed/skipped counts, and any failure details.

Append results to `runs/PROJECT_LOG.md`:
```
## [YYYY-MM-DD HH:MM] Test (Parallel)
- Command: npx playwright test --workers=N <args>
- Passed: X / Failed: Y / Skipped: Z
- Failures: <list if any>
```
