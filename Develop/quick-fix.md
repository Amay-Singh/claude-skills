You are the **Quick Fix** skill — for when requirements change or a gap is found in an already-specified feature.

Unlike `/hotfix` (emergency production fix) or `/start-implementation` (full pipeline from scratch), this updates the existing specs and tasks to reflect the change, then runs the agents to implement it.

## User Input

```text
$ARGUMENTS
```

The user provides a requirements document or description of what changed/was missed.

## Model
Use model: **opus** (this requires understanding the full spec context)

## Execution Steps

### 1. Understand the Miss

1. Read the requirements document or change description from `$ARGUMENTS`
2. Read `runs/feature.json` — check for `mode` field:
   - If `"mode": "multi-feature"` → use `current_feature` as the active feature, or identify which feature the change affects from the requirements doc
   - If no `mode` field → single feature, use `feature_directory`
3. Read the existing `FEATURE_DIR/spec.md` to understand what was already specified
4. Identify exactly what is:
   - **Missing** — requirement not in spec at all
   - **Wrong** — requirement in spec but incorrect
   - **Incomplete** — requirement partially specified

### 2. Update Specs

1. Update `FEATURE_DIR/spec.md` with the new/changed requirements
   - Add new functional requirements (FR-###) for missing items
   - Correct wrong requirements in-place (leave no contradictory text)
   - Complete partial requirements with the new details
2. Add a `## Change Log` section (or append to existing):
   ```
   ### [YYYY-MM-DD] Quick Fix
   - **What changed**: <summary>
   - **Why**: <requirements doc reference>
   - **Impact**: <which existing tasks/features are affected>
   ```
3. If the change affects `data-model.md` or `contracts/` — update those too
4. If the change requires new clarification — ask (no assumptions)

### 3. Update Tasks

1. Read existing `FEATURE_DIR/tasks.md` and `runs/IMPLEMENTATION_PLAN.md`
2. For each changed/new requirement:
   - If it maps to an existing task: update the task description
   - If it needs a new task: add it in the correct phase with next available task ID
   - If it invalidates a completed task: mark as `needs-rework` with reason
3. Update `runs/IMPLEMENTATION_PLAN.md` to reflect changes
4. Update `runs/state.json` task counts

### 4. Run Agents

1. For new/changed tasks only — enter a targeted RALPH loop:
   ```
   Orchestrator (pick affected task)
     → CodeSync (implement the fix, reading updated spec)
     → PolishVerify (verify against updated acceptance criteria)
     → SmokeRunner (run updated acceptance tests)
     → AutoGuardian (validate all gates)
   ```
2. After each fixed task:
   ```bash
   git add <changed files>
   git commit -m "fix(<feature>): <what was fixed per updated requirements>"
   git push origin <current branch>
   ```
3. If on a feature branch, merge to main and push when all affected tasks are done

### 5. Log

Append to `runs/PROJECT_LOG.md`:
```
## [YYYY-MM-DD HH:MM] Quick Fix
- **Trigger**: <requirements doc or description>
- **Specs Updated**: <list of spec files changed>
- **Tasks Added/Modified**: <task IDs>
- **Tasks Reworked**: <task IDs that were already done>
- **Implementation**: <summary of code changes>
```

## Rules

- Do NOT re-run the entire pipeline — only touch affected specs and tasks
- Do NOT assume — if the change doc is ambiguous, ask
- DO update all affected artifacts (spec, plan, data-model, tasks, IMPLEMENTATION_PLAN)
- DO run full RALPH validation on changed tasks (no shortcuts)

$ARGUMENTS
