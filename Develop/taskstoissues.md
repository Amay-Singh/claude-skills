---
description: Convert existing tasks into actionable, dependency-ordered GitHub issues for the feature based on available design artifacts.
tools: ['github/github-mcp-server/issue_write']
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Model
Use model: **sonnet** (issue creation is structured work)

## Outline

1. Read `runs/feature.json` to get `feature_directory`. Read `runs/IMPLEMENTATION_PLAN.md` for the task list. If missing, instruct user to run `/tasks` first.
1. Get the Git remote by running:

```bash
git config --get remote.origin.url
```

> [!CAUTION]
> ONLY PROCEED TO NEXT STEPS IF THE REMOTE IS A GITHUB URL

1. For each task in the list, use the GitHub MCP server to create a new issue in the repository that is representative of the Git remote.

> [!CAUTION]
> UNDER NO CIRCUMSTANCES EVER CREATE ISSUES IN REPOSITORIES THAT DO NOT MATCH THE REMOTE URL

## Pipeline Context

Run this after `/tasks` and before or alongside `/sde-pipeline`. Issues provide external team tracking; the RALPH loop drives internal execution via `runs/IMPLEMENTATION_PLAN.md`.
