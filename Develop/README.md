# Develop: Unified SDE Pipeline for Claude Code

A complete software development pipeline as a suite of Claude Code skills. Drop your requirements in (PDF, free text, doc, image, URL), and Develop runs the full lifecycle from spec to shipped code: constitution, specification, clarification, planning, task decomposition, code generation, testing, security audit, documentation, and GitHub issue creation.

Build on the RALPH loop pattern with strict model routing (Opus for reasoning, Sonnet for execution) to keep cost predictable on real projects.

---

## What This Repo Contains

```
Develop/
├── start-implementation.md    Single entry point. Drives the whole pipeline.
├── sde-pipeline.md            Implementation-only entry point (skips spec phase).
│
├── constitution.md            Set non-negotiable project principles.
├── specify.md                 Turn raw requirements into spec.md.
├── clarify.md                 Find underspecified areas and resolve them.
├── checklist.md               Generate review checklists for the spec.
├── plan.md                    Produce technical plan, data model, contracts.
├── tasks.md                   Decompose plan into ordered, dependency-aware tasks.
├── analyze.md                 Cross-artifact consistency audit.
│
├── orchestrator.md            RALPH loop controller. Picks next task.
├── codesync.md                Single-task implementer.
├── polishverify.md            Lint, test, security, acceptance mapping.
├── smokerunner.md             Behavioral verification via real commands.
├── autoguardian.md            Gate validator and self-healer.
├── requirements-scribe.md     Gap analyst that updates specs mid-flight.
│
├── hotfix.md                  Emergency fix path for production breaks.
├── quick-fix.md               Fast lane for new gaps in an existing spec.
├── review.md                  Code review agent.
├── audit.md                   Dependency and security audit.
├── docs-generate.md           Post-implementation documentation.
├── setup-infra.md             External service setup (DBs, queues, auth).
├── taskstoissues.md           Convert tasks.md into GitHub issues.
│
├── test.md                    Test execution.
├── test-parallel.md           Parallel test execution.
│
└── standards/                 Rules enforced by every agent in the loop.
    ├── Coding_Standards.md
    ├── MVC_Standards.md
    ├── Security_Standards.md
    ├── CICD_Deployment_Standards.md
    ├── Analysis_Standards.md
    ├── MoSCoW_Standards.md
    └── Roadmap_Standards.md
```

---

## Quick Start

### Install

The skills are designed for Claude Code. Clone the repo into your Claude Code skills folder.

```bash
git clone https://github.com/Amay-Singh/claude-skills.git ~/.claude/skills/claude-skills
```

Verify Claude Code picks them up. Open Claude Code in any project, type `/`, and you should see entries like `/Develop:start-implementation`, `/Develop:specify`, `/Develop:plan`.

### Run the Full Pipeline

Open Claude Code in your project directory and invoke the entry point:

```
/Develop:start-implementation path/to/requirements.pdf
```

Or paste requirements directly:

```
/Develop:start-implementation Build a B2B invoicing tool with Stripe, Postgres, and email reminders. Multi-tenant. SSO.
```

`start-implementation` handles everything: it asks for the GitHub repo URL, verifies git is clean, runs the spec phase, then enters the RALPH implementation loop. It will commit, push, and run tests until the implementation plan is complete.

### Run Phases Individually

If you prefer manual control:

```
/Develop:constitution         # Set principles
/Develop:specify              # Generate spec.md
/Develop:clarify              # Resolve ambiguities
/Develop:checklist            # Review checklist
/Develop:plan                 # Technical plan
/Develop:tasks                # Task decomposition
/Develop:analyze              # Cross-artifact audit
/Develop:sde-pipeline         # RALPH implementation loop
```

---

## The Pipeline in Two Phases

### Phase A. Spec (One-shot, deterministic)

```
constitution → specify → clarify → checklist → plan → tasks → analyze
```

Produces these artifacts under your repo:

```
runs/constitution.md            Non-negotiable principles
specs/001-feature-name/
  ├── spec.md                   What we are building and why
  ├── plan.md                   Technical architecture, data model, contracts
  ├── data-model.md             Entities and relationships
  ├── contracts/                API and interface contracts
  ├── checklists/               Per-domain review checklists
  └── quickstart.md             Developer onboarding for this feature
runs/IMPLEMENTATION_PLAN.md     Source of truth for the RALPH loop
runs/feature.json               Pointer to current feature spec
```

### Phase B. Implementation (RALPH loop, iterative)

The RALPH loop runs one task per iteration until the implementation plan is complete:

```
Orchestrator   pick the next task from IMPLEMENTATION_PLAN.md
   ↓
CodeSync       implement that one task (reads spec artifacts)
   ↓
PolishVerify   lint, test, security, map tests to acceptance criteria
   ↓
SmokeRunner    behavioral verification via real commands
   ↓
AutoGuardian   gate validation + constitution compliance + self-healing
   ↓
back to Orchestrator
```

State across iterations lives in:

```
runs/state.json          Derived counters and current subtask
runs/checkpoint.md       Resume point across Claude sessions
runs/PROJECT_LOG.md      Audit trail of every transition
```

---

## How Each Skill Fits Together

### Entry points

| Skill | Use when |
|---|---|
| `start-implementation` | You have a requirements doc and want the whole pipeline from spec to deployed code |
| `sde-pipeline` | The spec phase is already done. Run only the RALPH implementation loop |
| `hotfix` | Production is broken. You need to fix and ship now, skipping the full spec dance |
| `quick-fix` | An existing spec missed something. Add it without redoing the whole spec phase |

### Spec phase skills

| Skill | Output | Reads |
|---|---|---|
| `constitution` | `runs/constitution.md` | User principles |
| `specify` | `specs/<NNN>-<feature>/spec.md` | Requirements doc, free text, or URL |
| `clarify` | Updates spec.md with answers | spec.md |
| `checklist` | `specs/<NNN>-<feature>/checklists/<domain>.md` | spec.md, user-requested domain |
| `plan` | plan.md, data-model.md, contracts/ | spec.md, constitution.md |
| `tasks` | `runs/IMPLEMENTATION_PLAN.md` | plan.md, data-model.md, contracts/ |
| `analyze` | Cross-artifact consistency report | All of the above |

### Implementation phase agents

| Agent | Role | Model |
|---|---|---|
| Orchestrator | State reconciliation, task picker | Opus |
| CodeSync | Single-task implementer | Sonnet |
| PolishVerify | Lint, test, security, acceptance map | Sonnet |
| SmokeRunner | Behavioral verification | Sonnet |
| AutoGuardian | Gate validation, self-healing | Opus |
| RequirementsScribe | Mid-flight spec gap analysis | Opus |

### Maintenance skills

| Skill | Use case |
|---|---|
| `review` | Independent code review of a PR or branch |
| `audit` | Dependency and security audit |
| `docs-generate` | Generate developer and user docs from completed features |
| `setup-infra` | Provision external services (Postgres, Redis, Stripe, auth) |
| `taskstoissues` | Convert `runs/IMPLEMENTATION_PLAN.md` into real GitHub issues |
| `test` / `test-parallel` | Run the test suite, optionally in parallel |

---

## Model Routing (cost discipline)

Every agent in this suite enforces explicit model routing. This is not optional.

| Model | Used by | Why |
|---|---|---|
| Opus | Orchestrator, AutoGuardian, RequirementsScribe, start-implementation, specify, clarify, plan, review, hotfix, quick-fix | Decisions, gaps, gates, architecture |
| Sonnet | CodeSync, PolishVerify, SmokeRunner, tasks, analyze, audit, docs-generate, setup-infra, checklist | Structured execution work |

Sonnet costs roughly 10x less than Opus for execution. If you swap a Sonnet agent for Opus, you will pay 10x more on the heaviest part of the pipeline (code generation). Keep the split.

---

## Tool Scoping (token discipline)

Every MCP server and skill loaded into an agent's context costs tokens even when unused. The orchestrator passes a minimal allowlist to each sub-agent. If an agent needs more tools, it asks back, and the orchestrator logs the escalation in `runs/PROJECT_LOG.md` so future runs include it.

Default allowlists per agent:

| Agent | Tools |
|---|---|
| CodeSync | Read, Write, Edit, Bash, Glob, Grep, Agent, plus `ui-ux-pro-max` if frontend |
| PolishVerify | Read, Bash, Glob, Grep |
| SmokeRunner | Read, Bash, Glob, Grep |
| AutoGuardian | Read, Glob, Grep, Bash |
| RequirementsScribe | Read, Write, Edit, Glob, Grep |
| Tasks | Read, Write, Edit, Glob, Grep |
| Analyze | Read, Glob, Grep |
| Audit | Read, Bash, Glob, Grep |
| Docs-generate | Read, Write, Edit, Glob, Grep, plus `obsidian-markdown` if markdown docs |
| Setup-infra | Read, Write, Edit, Bash, Glob, Grep, plus `mcp__n8n-mcp__*` if workflows |
| Review | Read, Glob, Grep, Bash |
| Checklist | Read, Write, Glob, Grep |

---

## Standards Enforcement

The `standards/` folder contains the rule sets every agent enforces.

| Standard | Enforced by |
|---|---|
| Coding_Standards.md | CodeSync writes to it, PolishVerify and AutoGuardian gate on it |
| MVC_Standards.md | CodeSync architecture, AutoGuardian gates layered separation |
| Security_Standards.md | CodeSync, PolishVerify, AutoGuardian, audit |
| CICD_Deployment_Standards.md | AutoGuardian gates pipeline config |
| Analysis_Standards.md | PolishVerify red flag scan |
| MoSCoW_Standards.md | RequirementsScribe priority classification |
| Roadmap_Standards.md | RequirementsScribe milestone shaping |

To customize, edit the standards files. Every agent reads them dynamically.

---

## State Files (where to look when things break)

| File | Owner | Purpose |
|---|---|---|
| `runs/constitution.md` | constitution | Project principles, gated by AutoGuardian |
| `runs/feature.json` | specify | Pointer to the current feature spec directory |
| `runs/IMPLEMENTATION_PLAN.md` | tasks | RALPH loop source of truth. Tasks, status, dependencies |
| `runs/state.json` | Orchestrator | Derived counters and current subtask |
| `runs/checkpoint.md` | every agent | Resume point across Claude Code sessions |
| `runs/PROJECT_LOG.md` | every agent | Append-only audit trail of every decision |
| `runs/AGENTS_RUNTIME.md` | every agent | Operational learnings, escalations |
| `runs/smoke_tests/` | SmokeRunner | Evidence of behavioral verification runs |
| `specs/<NNN>-<feature>/` | spec phase | spec.md, plan.md, data-model.md, contracts/, checklists/ |

When something looks wrong, open `runs/PROJECT_LOG.md` first. It is the audit trail.

---

## Common Workflows

### Workflow 1: Greenfield project from a PDF

```
/Develop:start-implementation path/to/requirements.pdf
```

start-implementation will ask you for the GitHub repo URL, walk through the spec phase, then run the RALPH loop autonomously until the implementation plan is complete.

### Workflow 2: Spec is already done, just implement

```
/Develop:sde-pipeline
```

Skips the spec phase. Reads `runs/IMPLEMENTATION_PLAN.md` and runs the RALPH loop.

### Workflow 3: Production is broken

```
/Develop:hotfix "Checkout returns 500 on Stripe webhook. Logs attached: [paste]"
```

Skips the spec dance. Diagnoses, fixes, tests, ships.

### Workflow 4: New requirement landed mid-implementation

```
/Develop:quick-fix "Add SOC2 audit logging to user.* endpoints. Tied to spec section 4.3."
```

Patches the existing spec, regenerates affected tasks, re-enters the RALPH loop.

### Workflow 5: Ship tasks as GitHub issues for a team

```
/Develop:tasks                # generate runs/IMPLEMENTATION_PLAN.md if not already
/Develop:taskstoissues        # convert each task into a real GitHub issue
```

Now your team can pick up tasks from the issues board while Claude works in parallel.

---

## Prerequisites

- Claude Code CLI installed.
- A git-backed project. The pipeline pushes commits and (in `taskstoissues`) creates GitHub issues, so a remote is required.
- `gh` CLI authenticated if you intend to use `taskstoissues`.
- Standards files in `standards/` reflect your team's actual rules. Edit them before first run.

---

## Customization

- **Standards**: Edit any file under `standards/`. Every agent reads them dynamically.
- **Model routing**: Edit the model table in `start-implementation.md` if you want a different split. Note: cost.
- **Tool allowlists**: Edit the per-agent allowlist in `start-implementation.md` and `orchestrator.md`. The orchestrator will respect your edits.
- **Constitution**: Run `/Develop:constitution` to set non-negotiable principles per project. AutoGuardian enforces them at every gate.

---

## Troubleshooting

| Symptom | Where to look |
|---|---|
| Pipeline halted mid-implementation | `runs/checkpoint.md` and `runs/PROJECT_LOG.md` |
| AutoGuardian keeps failing the same gate | Open the failing standard file in `standards/` and the relevant constitution principle |
| CodeSync keeps failing on the same task | Run `/gsd-debug` (external skill) or break the task down further in `runs/IMPLEMENTATION_PLAN.md` |
| Tests pass but acceptance criteria not met | Check PolishVerify output, then `runs/AGENTS_RUNTIME.md` for known acceptance mapping issues |
| Spec phase produced inconsistent artifacts | Run `/Develop:analyze` to diff spec, plan, tasks, and data model |
| GitHub issues from `taskstoissues` missing | Verify `gh auth status` is logged in and the repo has Issues enabled |

---

## License

Define before publishing. The skills as authored are reusable as-is for any project, but you should add an explicit license file (MIT, Apache 2.0, or your preference) at the repo root before sharing.

---

## Contributing

Pull requests welcome. When adding a new skill:

1. Add the skill file under `Develop/`.
2. Declare its model under `## Model` in the file.
3. Add it to the catalog table in this README.
4. If it enforces a standard, reference the standard file.
5. If it needs tools, declare the minimal set so the orchestrator can scope correctly.

---

## Credits

Built on the RALPH loop pattern. The spec phase commands (`specify`, `clarify`, `plan`, `tasks`, `analyze`) follow the spec-driven development convention popularized by GitHub Spec Kit and similar workflows. The model routing and tool scoping discipline is a cost-control adaptation for production Claude Code use.
