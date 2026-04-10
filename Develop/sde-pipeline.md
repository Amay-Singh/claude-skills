Run the full SDE v10 pipeline for the current project.

Read the System Orchestrator: `/Users/clawbot/Desktop/Project/SDE/starter_ai_prompt_structure_v10/prompts/System_Orchestrator.md`
Read the quickstart: `/Users/clawbot/Desktop/Project/SDE/starter_ai_prompt_structure_v10/quickstart.md`

**PROMPT_HOME**: `/Users/clawbot/Desktop/Project/SDE/starter_ai_prompt_structure_v10`

Detect the application path by searching the current working directory and its subdirectories for `runs/state.json` or `runs/IMPLEMENTATION_PLAN.md`.

## Pipeline execution:
1. Check for checkpoint at runs/checkpoint.md — if exists, resume from there
2. Run State Reconciliation (IMPLEMENTATION_PLAN.md is source of truth)
3. Enter RALPH loop: Orchestrator → CodeSync → PolishVerify → SmokeRunner → AutoGuardian
4. One task per iteration, depth-first phase completion
5. Use model: "opus" for Orchestrator/AutoGuardian/RequirementsScribe, model: "sonnet" for CodeSync/PolishVerify/SmokeRunner

Proceed autonomously through all pending tasks until IMPLEMENTATION_PLAN.md is complete.

$ARGUMENTS
