---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
handoffs: 
  - label: Create Tasks
    agent: tasks
    prompt: Break the plan into tasks
    send: true
  - label: Create Checklist
    agent: checklist
    prompt: Create a checklist for the following domain...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Model
Use model: **opus** (architecture decisions require deep reasoning)

## Locate Feature

1. Read `runs/feature.json` to get `feature_directory`
2. Set `FEATURE_DIR` to that path, `FEATURE_SPEC` to `FEATURE_DIR/spec.md`
3. If `runs/feature.json` doesn't exist, scan `specs/` for the most recently created directory
4. If no spec exists, instruct user to run `/specify` first

## Outline

1. **Setup**: Read `runs/feature.json` and derive absolute paths for FEATURE_SPEC (`FEATURE_DIR/spec.md`) and FEATURE_DIR.

2. **Load context**: Read FEATURE_SPEC and `runs/constitution.md` (if exists). The constitution provides non-negotiable principles that the plan MUST respect — AutoGuardian will enforce these during implementation.

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

5. **Suggest next command**: `/tasks` to generate dependency-ordered tasks and seed `runs/IMPLEMENTATION_PLAN.md` for the RALPH loop.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Define interface contracts** (if project has external interfaces) → `/contracts/`:
   - Identify what interfaces the project exposes to users or other systems
   - Document the contract format appropriate for the project type
   - Examples: public APIs for libraries, command schemas for CLI tools, endpoints for web services, grammars for parsers, UI contracts for applications
   - Skip if project is purely internal (build scripts, one-off tools, etc.)

3. **Generate `quickstart.md`** — integration test scenarios derived from spec acceptance criteria. These become the basis for SmokeRunner's behavioral verification during the RALPH loop.

**Output**: data-model.md, /contracts/*, quickstart.md — all written to FEATURE_DIR

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications
