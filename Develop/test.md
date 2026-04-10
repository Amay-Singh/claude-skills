Run Playwright tests for the current project.

Find the project root by searching for `playwright.config.ts` in the current directory or subdirectories, then cd into that directory.

Run using the Playwright Test runner (NEVER use raw `npx tsx` scripts):

```bash
npx playwright test $ARGUMENTS
```

If no arguments provided, run all tests. Examples:
- `/test` — run all tests
- `/test tests/e2e/phase2-bugfixes.spec.ts` — run specific file
- `/test --grep "P2.1"` — run tests matching pattern
- `/test --headed` — run with browser visible

Report results clearly: passed/failed/skipped counts, and any failure details.
