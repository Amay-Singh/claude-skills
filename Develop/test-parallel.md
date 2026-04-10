Run Playwright tests in parallel for the current project.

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
