---
id: TASK-1144
title: "fix(cli): scaffold boundary and service relocation stay right as a project grows"
swimlane: cli
kind: bug
epic: null
labels: [ready]
status: complete
priority: P1
appetite: 1d
created: 2026-12-03
started: 2026-12-03
completed: 2026-12-03
agent_session: ses-claude-20261125-165238-7b8d
depends_on: []
blocked_by: []
references: []
---
# TASK-1144: fix(cli): scaffold boundary and service relocation stay right as a project grows

**Outcome (one sentence):** After add-stack, remove-stack or update, .coding-os/scaffold-boundary.yaml lists exactly the installed stacks and is committed; a relocated stack keeps its src/services root, commands, rules and Verification Matrix row; a colliding add-stack is refused instead of writing two owners into one root.

## Read First
- docs/engineering/project-anatomy.md
- src/cli/_stack_relocation.py
- src/cli/_init_boundaries.py
- src/cli/add_stack.py

## Repro Steps
cos init -t fastapi; cos add-stack nextjs -> scaffold-boundary.yaml has no nextjs, and the file is gitignored. cos init -t fastapi; cos add-stack go-fiber -> Go code lands in src/backend next to Python; cos update then points commands at a missing src/services/fastapi. cos init -t fastapi -t go-fiber -> AGENTS.md matrix row has 6 cells, verify.backend holds stray backticks, rules still say paths: src/backend.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a fastapi project, **When** nextjs is added and then removed, **Then** scaffold-boundary.yaml lists nextjs only in between, and .gitignore keeps the file tracked.
- **Given** a fastapi project, **When** go-fiber is added, **Then** add-stack refuses and names cos init with both stacks.
- **Given** fastapi + go-fiber, **When** go-fiber is removed, **Then** fastapi's commands and boundary still point at src/services/fastapi.
- **Given** fastapi + go-fiber, **When** AGENTS.md is rendered, **Then** every Verification Matrix row has 3 cells, verify.backend is a valid command, and each stack rule's paths cover src/services/<id>.
- **Given** any stack, **When** its scaffold-boundary.yaml is read, **Then** it forbids no root that no stack owns (src/ai-service).

## Work Log
- 2026-12-03 [claude]: commit 9636252a97 — fix(cli): scaffold boundary and service relocation stay right as a project grows
- 2026-12-03 [claude]: commit 0db6c2bea2 — fix(cli): relocated globs stay out of skill tables; no stack forbids a root no stack declares
- 2026-12-03 [claude]: Status transitioned to complete via cos task-done.
