---
description: Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.
handoffs: 
  - label: Analyze For Consistency (recommended first)
    agent: analyze
    prompt: Run a project analysis for consistency before implementation
  - label: Start RALPH Loop (skip analysis)
    agent: sde-pipeline
    prompt: Start the RALPH loop to implement all tasks
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Model
Use model: **sonnet** (task decomposition is structured work)

## Locate Feature

1. Read `runs/feature.json` to get `feature_directory`
2. Set `FEATURE_DIR` to that path
3. If `runs/feature.json` doesn't exist, scan `specs/` for the most recently created directory
4. If no feature found, instruct user to run `/specify` and `/plan` first

## Outline

1. **Setup**: Read `runs/feature.json` and derive absolute paths for FEATURE_DIR and all design documents. All paths must be absolute.

2. **Load design documents**: Read from FEATURE_DIR:
   - **Required**: plan.md (tech stack, libraries, structure), spec.md (user stories with priorities)
   - **Optional**: data-model.md (entities), contracts/ (interface contracts), research.md (decisions), quickstart.md (test scenarios)
   - Note: Not all projects have all documents. Generate tasks based on what's available.

3. **Execute task generation workflow**:
   - Load plan.md and extract tech stack, libraries, project structure
   - Load spec.md and extract user stories with their priorities (P1, P2, P3, etc.)
   - If data-model.md exists: Extract entities and map to user stories
   - If contracts/ exists: Map interface contracts to user stories
   - If research.md exists: Extract decisions for setup tasks
   - Generate tasks organized by user story (see Task Generation Rules below)
   - Generate dependency graph showing user story completion order
   - Create parallel execution examples per user story
   - Validate task completeness (each user story has all needed tasks, independently testable)

4. **Generate `FEATURE_DIR/tasks.md`**: The detailed feature-level task breakdown, fill with:
   - Correct feature name from plan.md
   - Phase 1: Setup tasks (project initialization)
   - Phase 2: Foundational tasks (blocking prerequisites for all user stories)
   - Phase 3+: One phase per user story (in priority order from spec.md)
   - Each phase includes: story goal, independent test criteria, tests (if requested), implementation tasks
   - Final Phase: Polish & cross-cutting concerns
   - All tasks must follow the strict checklist format (see Task Generation Rules below)
   - Clear file paths for each task
   - Dependencies section showing story completion order
   - Parallel execution examples per story
   - Implementation strategy section (MVP first, incremental delivery)

5. **BRIDGE: Generate `runs/IMPLEMENTATION_PLAN.md`** — this is the file the RALPH loop agents (Orchestrator, CodeSync, PolishVerify, SmokeRunner, AutoGuardian) read as their source of truth. Convert the feature tasks into this format:

   ```markdown
   # Implementation Plan

   ## Feature: <feature name>
   Spec: <FEATURE_DIR>/spec.md
   Plan: <FEATURE_DIR>/plan.md

   ## Phase 1: Setup
   | # | Task | Spec Reference | Status | Done Evidence |
   |---|------|---------------|--------|---------------|
   | 1.1 | <task with file path> | <FR-001, US1> | pending | |

   ## Phase 2: Foundation
   ...

   ## Phase 3: <User Story 1> (P1)
   ...
   ```

   **Rules for IMPLEMENTATION_PLAN.md**:
   - Every task MUST have a `Spec Reference` linking to FR-### or US#
   - Status values: `pending`, `in-progress`, `done`, `blocked`
   - `Done Evidence` is filled by CodeSync — real business logic proof, NOT "scaffolded"
   - This file is the **single source of truth** for the RALPH loop

6. **Initialize `runs/state.json`**:
   ```json
   {
     "current_phase": 1,
     "current_subtask": "1.1",
     "total_tasks": <count>,
     "done_tasks": 0,
     "in_progress_tasks": 0,
     "pending_tasks": <count>,
     "blocked_tasks": 0,
     "next_agent": "Orchestrator",
     "feature_directory": "<FEATURE_DIR>",
     "last_updated": "<ISO timestamp>"
   }
   ```

7. **Report**: Output paths to `FEATURE_DIR/tasks.md`, `runs/IMPLEMENTATION_PLAN.md`, and `runs/state.json`. Summary:
   - Total task count
   - Task count per user story
   - Parallel opportunities identified
   - Independent test criteria for each story
   - Suggested MVP scope (typically just User Story 1)
   - Format validation: Confirm ALL tasks follow the checklist format (checkbox, ID, labels, file paths)

The tasks.md should be immediately executable - each task must be specific enough that CodeSync can complete it without additional context.

**Suggested next commands**: `/analyze` (consistency check) or `/sde-pipeline` (start the RALPH loop to implement).

## Task Generation Rules

**CRITICAL**: Tasks MUST be organized by user story to enable independent implementation and testing.

**Tests are MANDATORY**: Every user story phase MUST include test tasks. CodeSync writes tests with every implementation task. Generate test tasks BEFORE their corresponding implementation tasks (test-first). Each test task should reference the acceptance criteria from the spec.

### Checklist Format (REQUIRED)

Every task MUST strictly follow this format:

```text
- [ ] [TaskID] [P?] [Story?] Description with file path
```

**Format Components**:

1. **Checkbox**: ALWAYS start with `- [ ]` (markdown checkbox)
2. **Task ID**: Sequential number (T001, T002, T003...) in execution order
3. **[P] marker**: Include ONLY if task is parallelizable (different files, no dependencies on incomplete tasks)
4. **[Story] label**: REQUIRED for user story phase tasks only
   - Format: [US1], [US2], [US3], etc. (maps to user stories from spec.md)
   - Setup phase: NO story label
   - Foundational phase: NO story label  
   - User Story phases: MUST have story label
   - Polish phase: NO story label
5. **Description**: Clear action with exact file path

**Examples**:

- ✅ CORRECT: `- [ ] T001 Create project structure per implementation plan`
- ✅ CORRECT: `- [ ] T005 [P] Implement authentication middleware in src/middleware/auth.py`
- ✅ CORRECT: `- [ ] T012 [P] [US1] Create User model in src/models/user.py`
- ✅ CORRECT: `- [ ] T014 [US1] Implement UserService in src/services/user_service.py`
- ❌ WRONG: `- [ ] Create User model` (missing ID and Story label)
- ❌ WRONG: `T001 [US1] Create model` (missing checkbox)
- ❌ WRONG: `- [ ] [US1] Create User model` (missing Task ID)
- ❌ WRONG: `- [ ] T001 [US1] Create model` (missing file path)

### Task Organization

1. **From User Stories (spec.md)** - PRIMARY ORGANIZATION:
   - Each user story (P1, P2, P3...) gets its own phase
   - Map all related components to their story:
     - Models needed for that story
     - Services needed for that story
     - Interfaces/UI needed for that story
     - If tests requested: Tests specific to that story
   - Mark story dependencies (most stories should be independent)

2. **From Contracts**:
   - Map each interface contract → to the user story it serves
   - If tests requested: Each interface contract → contract test task [P] before implementation in that story's phase

3. **From Data Model**:
   - Map each entity to the user story(ies) that need it
   - If entity serves multiple stories: Put in earliest story or Setup phase
   - Relationships → service layer tasks in appropriate story phase

4. **From Setup/Infrastructure**:
   - Shared infrastructure → Setup phase (Phase 1)
   - Foundational/blocking tasks → Foundational phase (Phase 2)
   - Story-specific setup → within that story's phase

### Phase Structure

- **Phase 1**: Setup (project initialization)
- **Phase 2**: Foundational (blocking prerequisites - MUST complete before user stories)
- **Phase 3+**: User Stories in priority order (P1, P2, P3...)
  - Within each story: Tests (if requested) → Models → Services → Endpoints → Integration
  - Each phase should be a complete, independently testable increment
- **Final Phase**: Polish & Cross-Cutting Concerns
