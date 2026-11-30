---
id: TASK-1134
title: "fix(codex): META loads skills from .agents/skills so Codex sees them; drop stale .codex/skills and commands"
swimlane: infra
kind: bug
epic: null
labels: [ready]
status: complete
priority: P1
appetite: 1d
created: 2026-11-26
started: 2026-11-26
completed: 2026-11-26
agent_session: ses-claude-20261125-165238-7b8d
depends_on: []
blocked_by: []
references: []
---
# TASK-1134: fix(codex): META loads skills from .agents/skills so Codex sees them; drop stale .codex/skills and commands

**Outcome (one sentence):** Codex in coding-os lists every shipped skill; findings C1 and C5 of the [audit § Codex loading](../engineering/harness-loading-audit-2026-11.md#codex-loading) are closed.

## Read First
- docs/engineering/harness-loading-audit-2026-11.md

## Repro Steps
In coding-os run `codex debug prompt-input --disable hooks -c 'mcp_servers={}'`: zero coding-os skills are listed because each .codex/skills/*/SKILL.md is a file symlink, which Codex 0.171 skips (audit C1).

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** the coding-os checkout after install, **When** `codex debug prompt-input` runs there, **Then** every skill under src/core/skills and src/templates/meta/skills is listed.
- **Given** META after the fix, **When** .codex is listed, **Then** it has no skills/ or commands/ dir.

## Work Log
- 2026-11-26 [claude]: Plan: link each core/stack skill as a whole folder (Codex skips a linked SKILL.md file, follows a linked dir) through…
- 2026-11-26 [claude]: commit 86418df1e0 — fix(skills): link each skill as a whole folder so Codex lists it
- 2026-11-26 [claude]: 86418df1: skills linked as whole folders via link_skill_dir/unlink_skill_dir (_skill_project) and cos_link_skill_dir…
- 2026-11-26 [claude]: commit 4f993309a0 — fix(skills): folder links never write into the install; disabled stack skills unlink safely
- 2026-11-26 [claude]: commit 8c7fd02baa — refactor(cli): managed-files manifest IO and checks get their own module
- 2026-11-26 [claude]: Round 1 fixes (8bb… commits after 86418df1): link_form unfolds a folder link into the install above a parked edit…
- 2026-11-26 [claude]: commit f10f358126 — fix(skills): narrower link ownership, safe remove-stack and digest, kept edits on failed restore
- 2026-11-26 [claude]: Round 2 notes fixed: shell _cos_owned_link treats only dangling links or targets (dirs or files) under…
- 2026-11-26 [claude]: Status transitioned to complete via cos task-done.
