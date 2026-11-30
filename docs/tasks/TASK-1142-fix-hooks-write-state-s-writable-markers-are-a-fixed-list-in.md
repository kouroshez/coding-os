---
id: TASK-1142
title: "fix(hooks): write-state's writable markers are a fixed list inside the script"
swimlane: infra
kind: security
epic: null
labels: [ready]
status: complete
priority: P1
appetite: 1d
created: 2026-11-30
started: 2026-11-29
completed: 2026-11-29
agent_session: ses-claude-20261125-165238-7b8d
depends_on: []
blocked_by: []
references: []
---
# TASK-1142: fix(hooks): write-state's writable markers are a fixed list inside the script

**Outcome (one sentence):** write-state.sh writes only .thinking_os-gate, .doc-anchor, .task-current, .zoom-checkpoint, .humanizer-audit, .model and .swimlane, whatever the environment says, and never appends through a hard-linked bypass log.

## Read First
- docs/engineering/state-files.md
- src/core/hooks/write-state.sh

## Threat Model
Attacker: an agent running write-state.sh through the prompt-free allow rule. Asset: hook-owned markers gates read (.task-mode, .active-skill) and files outside the agent dir. Vector: an env-widened $COS_PER_PANEL_FILES, a hook-owned name on that list, or a hard-linked .clear1-bypass-log. Mitigation: a fixed name list in the script and a link-count check before the append.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** COS_PER_PANEL_FILES=.zshrc in the environment, **When** write-state.sh .zshrc runs, **Then** it exits 2.
- **Given** a hook-owned marker such as .task-mode or .active-skill, **When** write-state.sh targets it, **Then** it exits 2.
- **Given** .clear1-bypass-log is a hard link, **When** a CLEAR 1 gate is written, **Then** nothing is appended to it.

## Work Log
- 2026-11-30 [claude]: commit 308cacc78b — fix(hooks): write-state's writable markers are a fixed list; no append through a hard-linked log
- 2026-11-30 [claude]: commit 8a2bb4ebfb — fix(hooks): write-state appends its bypass log only to a plain one-link file
- 2026-11-30 [claude]: Status transitioned to complete via cos task-done.
- 2026-11-30 [claude]: commit 5a3cb54c5a — docs(tasks): close TASK-1136, 1137, 1139 and 1142 with their work logs
