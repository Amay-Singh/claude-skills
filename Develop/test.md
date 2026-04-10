## Model
Use model: **sonnet** (test execution is structured work)

Run Playwright tests for the current project. Used by PolishVerify to run the test suite, and can be invoked standalone.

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

Append results to `runs/PROJECT_LOG.md`:
```
## [YYYY-MM-DD HH:MM] Test
- Command: npx playwright test <args>
- Passed: X / Failed: Y / Skipped: Z
- Failures: <list if any>
```
