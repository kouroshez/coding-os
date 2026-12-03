---
id: TASK-1147
title: "fix(hooks): scaffold-boundary hook runs with cos's python and owns files by root"
swimlane: infra
kind: security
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
# TASK-1147: fix(hooks): scaffold-boundary hook runs with cos's python and owns files by root

**Outcome (one sentence):** enforce-scaffold-boundary blocks an unowned write in every project, whatever python3 is first on PATH, and never blocks a stack's own files: a path under an installed stack's root is owned (manage.py, pyproject.toml, package.json, go.mod), a foreign-language file in a sibling service still is not, and a skipped check is logged.

## Read First
- docs/governance/scaffold-boundary-contract.md
- src/core/hooks/enforce-scaffold-boundary.sh
- src/core/hooks/_enforce_scaffold_boundary.py

## Threat Model
Attacker: an agent writing outside its stack's lane by Write/Edit. Asset: another stack's or service's subtree. Vector: today the hook runs on the first python3 on PATH; without PyYAML it returns 0, so nothing is enforced. Turning it on as is would over-block a stack's own root files, pushing agents to shell writes that skip every Write/Edit guard. Mitigation: run with cos's interpreter on the path resolved to the project; a pattern or root owns a path only if no more precise forbid covers it; inside src/services/ a sibling service's source language stays foreign (JS and TS one language, data formats never); log every skip with its reason.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** python3 on PATH without PyYAML, **When** an unowned forbidden write is checked, **Then** the hook exits 2.
- **Given** django + nextjs, **When** src/backend/manage.py, src/backend/pyproject.toml or src/frontend/package.json is written, **Then** the hook exits 0.
- **Given** fastapi + go-fiber, **When** src/services/fastapi/rogue.go is written, **Then** the hook exits 2; src/services/go-fiber/go.mod exits 0.
- **Given** the delegate cannot import yaml or parse the file, **When** the hook runs, **Then** a WARN reaches cos hooks-log.

## Work Log
- 2026-12-03 [claude]: commit 4a37e1dbac — fix(hooks): scaffold-boundary hook runs with cos's python and owns files by root
- 2026-12-03 [claude]: commit 13f2a043e3 — fix(hooks): boundary ownership respects nested forbids; only sibling services claim a language
- 2026-12-03 [claude]: commit 38a728f13d — fix(hooks): boundary patterns respect precise forbids; JS and TS are one language
- 2026-12-03 [claude]: commit c84e7714e3 — fix(hooks): boundary root is the state dir's project; case and symlink spellings stay checked
- 2026-12-03 [claude]: commit 53019df177 — fix(hooks): boundary checks both path forms, folds case only where the volume does
- 2026-12-03 [claude]: commit c65e294108 — fix(hooks): linked hooks find their delegates; relative paths follow the agent's folder
- 2026-12-03 [claude]: commit 5611abeb — fix(hooks): worktree lookup survives a bad .git file and checks the written path too
- 2026-12-03 [claude]: Status transitioned to complete via cos task-done.
