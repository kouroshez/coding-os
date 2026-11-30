---
id: TASK-1136
title: "fix(scaffold): replace the .coding-os/src/templates mirror with a sha baseline in managed-files.json"
swimlane: infra
kind: bug
epic: null
labels: [ready]
status: complete
priority: P2
appetite: 1d
created: 2026-11-26
started: 2026-11-26
completed: 2026-11-29
agent_session: ses-claude-20261125-165238-7b8d
depends_on: []
blocked_by: []
references: []
---
# TASK-1136: fix(scaffold): replace the .coding-os/src/templates mirror with a sha baseline in managed-files.json

**Outcome (one sentence):** Consumers carry no template mirror; refresh_stack_rules decides from recorded hashes; finding D1 of the [audit § Duplication](../engineering/harness-loading-audit-2026-11.md#duplication-single-source) is closed.

## Read First
- docs/engineering/harness-loading-audit-2026-11.md
- src/cli/_init_scaffold.py

## Repro Steps
`cos init -t fastapi` writes .coding-os/src/templates/fastapi/ with 4 files byte-identical to src/templates/fastapi (audit D1).

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a fresh scaffold, **When** it is listed, **Then** .coding-os/src/templates does not exist.
- **Given** an installed stack rule, **When** `cos update` runs, **Then** an untouched rule is refreshed and a user-edited one is kept.

## Work Log
- 2026-11-26 [claude]: commit c1deae9195 — fix(scaffold): stack rules are linked and managed like core rules; no template mirror
- 2026-11-26 [claude]: Stack rules now linked like core rules (_apply_template links <stack>-<rule>.md; localize makes it a managed copy…
- 2026-11-26 [claude]: commit f710240b98 — fix(scaffold): overlay stack rules stay copies; tests pin managed scan, remove-stack, restore
- 2026-11-26 [claude]: commit 3f5fe96dc2 — test(scaffold): a template copied outside the install gets its rules copied, never mirrored
- 2026-11-26 [claude]: Round 1 fixes: overlay stack rules (outside the bundled templates dir) are copied, not linked (no dangling link,…
- 2026-11-26 [claude]: commit b2a6da494a — fix(update): a legacy overlay stack rule stays a copy; end-to-end update test
- 2026-11-26 [claude]: commit 622ac7507e — test(update): the legacy-mirror fixture's install is the bundled templates root
- 2026-11-26 [claude]: Round 2 fixes: _retire_template_mirror skips sources outside the bundled templates dir (a legacy overlay rule stays a…
- 2026-11-30 [claude]: Status transitioned to complete via cos task-done.
