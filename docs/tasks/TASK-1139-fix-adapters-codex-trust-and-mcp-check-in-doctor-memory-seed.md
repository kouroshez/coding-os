---
id: TASK-1139
title: "fix(adapters): Codex trust and MCP check in doctor, memory seeded in consumers, prime-memory marker after emit"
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
# TASK-1139: fix(adapters): Codex trust and MCP check in doctor, memory seeded in consumers, prime-memory marker after emit

**Outcome (one sentence):** Findings C3 and C4 of the [audit § Codex loading](../engineering/harness-loading-audit-2026-11.md#codex-loading), L4 of [§ Claude loading](../engineering/harness-loading-audit-2026-11.md#claude-loading), and M1 plus the M2 slug check of [§ Memory](../engineering/harness-loading-audit-2026-11.md#memory) are closed.

## Read First
- docs/engineering/harness-loading-audit-2026-11.md

## Repro Steps
`codex mcp list` in coding-os shows no coding-os server, and a fresh scaffold has no .agents/memory (audit C3, M1).

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a fresh scaffold, **When** it is listed, **Then** .agents/memory/MEMORY.md exists and `cos memory-lint` passes.
- **Given** an untrusted Codex project, **When** `cos doctor` runs, **Then** it reports that Codex ignores the project config and MCP, with the one step to fix it.
- **Given** prime-memory-codex with a failing python, **When** the next prompt arrives, **Then** it retries the index.
- **Given** a fresh scaffold's .claude/settings.local.json, **When** each allow rule's script path is checked, **Then** every path exists (audit L4).
- **Given** a project path containing `_` or a space, **When** ensure-agent-memory-link runs, **Then** it links the same directory Claude Code uses for that project (audit M2, tested against a real session dir).

## Work Log
- 2026-11-26 [claude]: commit c0d7140e43 — fix(adapters): doctor checks Codex trust; init seeds the memory index; Claude memory slug
- 2026-11-26 [claude]: C3: doctor codex.project_trusted reads $CODEX_HOME/config.toml for a trusted entry on the project or an ancestor and…
- 2026-11-26 [claude]: commit 366e77effb — fix(hooks): write-state stays inside the state dir; trust check reads py3.10; memory notes announced
- 2026-11-26 [claude]: commit 3b9b4f2934 — test(hooks): write-state refuses a path outside the state dir
- 2026-11-26 [claude]: commit fc827c7663 — fix(scaffold): no shipped page links a missing file; doc-lint checks consumer agent pages
- 2026-11-26 [claude]: Round 1 fixes: write-state.sh refuses a '..' path or one resolving outside $COS_STATE_DIR (exit 2; tests), so the…
- 2026-11-26 [claude]: Scope correction: commit fc827c76 listed above belongs to TASK-1137, not this task; this task's commits are c0d7140e,…
- 2026-11-26 [claude]: Round 2 fixes (commit 'fix(hooks): write-state writes one-line dot markers under the agent dir only'): write-state…
- 2026-11-26 [claude]: commit e407ad58ea — fix(hooks): write-state refuses audit logs and an agent dir outside the state dir
- 2026-11-26 [claude]: commit 2abd6b610e — fix(hooks): write-state keeps multi-line values; the docs-first anchor needs them
- 2026-11-26 [claude]: commit 69ed263a98 — docs(templates): anatomy contract and react-native pages name the project's merged boundary file
- 2026-11-30 [claude]: scope fix: commit d005160955 — confine; commit dc21b070ce — refuse -log; commit 2a002e1f27 — tmp cleanup; commit…
- 2026-11-30 [claude]: scope fix: commit f68d6a8dd7 — marker allow list; commit 80b60e42e0 — literal slug test
- 2026-11-30 [claude]: Status transitioned to complete via cos task-done.
