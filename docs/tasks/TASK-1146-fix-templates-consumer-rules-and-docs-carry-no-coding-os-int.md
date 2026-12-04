---
id: TASK-1146
title: "fix(templates): consumer rules and docs carry no coding-os internals"
swimlane: templates
kind: bug
epic: null
labels: [ready, template-update]
status: complete
priority: P2
appetite: 1d
created: 2026-12-03
started: 2026-12-03
completed: 2026-12-03
agent_session: ses-claude-20261125-165238-7b8d
depends_on: []
blocked_by: []
references: []
---
# TASK-1146: fix(templates): consumer rules and docs carry no coding-os internals

**Outcome (one sentence):** The rules and docs a consumer project gets name only commands, paths and numbers that exist in that project: no coding-os test counts or incidents, no src/core or src/scripts paths, no cos work-log, and the scaffold boundary page describes the project's own boundary file.

## Read First
- src/core/rules/test-discipline.md
- src/core/rules/git-workflow.md
- src/templates/_base/scaffold/docs/governance/scaffold-boundary-contract.md

## Repro Steps
A fresh nextjs render loads .claude/rules/test-discipline.md, which says "~8,510 tests / ~28 min" and shows `uv run pytest tests/`; git-workflow.md tells the user to run bash src/scripts/install-git-hooks.sh; docs/governance/task-lifecycle.md cites src/core/board_os/db.py and `cos work-log`, which does not exist; docs/governance/scaffold-boundary-contract.md is coding-os's authoring spec for src/templates/<stack>/.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a fresh render of any stack, **When** its rules and docs are searched, **Then** none names src/core/, src/scripts/, src/templates/<stack>/, cos work-log or the coding-os test counts.
- **Given** the consumer scaffold-boundary page, **When** it is read, **Then** it describes .coding-os/scaffold-boundary.yaml, how it is rebuilt and what the hook blocks.

## Work Log
- 2026-12-03 [claude]: commit 610090d29d — fix(templates): consumer rules and docs carry no coding-os internals
- 2026-12-03 [claude]: commit 3ed0f423b7 — fix(hooks): scaffold-boundary hook runs with cos's python; rules and docs drop coding-os paths
- 2026-12-03 [claude]: commit 9a73e96b43 — fix(templates): boundary docs state what the hook does today; interpreter change gets its own task
- 2026-12-04 [claude]: commit e7adae45d6 — chore(tasks): close TASK-1148
- 2026-12-04 [claude]: Status transitioned to complete via cos task-done.
