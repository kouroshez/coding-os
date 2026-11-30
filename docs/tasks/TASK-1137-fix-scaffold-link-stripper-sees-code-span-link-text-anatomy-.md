---
id: TASK-1137
title: "fix(scaffold): link stripper sees code-span link text; anatomy links the consumer boundary file; CI lints rendered stacks"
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
# TASK-1137: fix(scaffold): link stripper sees code-span link text; anatomy links the consumer boundary file; CI lints rendered stacks

**Outcome (one sentence):** No rendered stack ships a dangling link; findings K1 and K2 of the [audit § Links](../engineering/harness-loading-audit-2026-11.md#links) are closed.

## Read First
- docs/engineering/harness-loading-audit-2026-11.md
- src/cli/_localize_links.py

## Repro Steps
In a fresh fastapi scaffold, .agents/skills/python-fastapi/references/anatomy.md:15 links ../../../scaffold-boundary.yaml, which does not exist (audit K1).

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** every stack rendered into a temp dir, **When** `cos doc-lint` runs in each, **Then** it reports no broken link.
- **Given** a link whose text is a code span and whose target is missing, **When** localization runs, **Then** the link is unlinked.

## Work Log
- 2026-11-26 [claude]: commit 468d9ecde6 — docs(memory): plan from the graph and scope a fix to where the bug shows
- 2026-11-26 [claude]: Link stripper is one left-to-right pass (_SEGMENT: fence/HTML comment, link whose text may hold code spans, inline…
- 2026-11-26 [claude]: Scope correction: this task's change is commit fc827c76 (fix(scaffold): no shipped page links a missing file;…
- 2026-11-26 [claude]: commit 8b4929d97a — docs(memory): keep the rule, trim the incident narrative
- 2026-11-26 [claude]: commit f1926e69a5 — fix(templates): anatomy names the project's merged scaffold-boundary file
- 2026-11-26 [claude]: commit d005160955 — fix(hooks): write-state writes one-line dot markers under the agent dir only
- 2026-11-26 [claude]: commit 111516a5dc — style(cli): name the image check in the link stripper
- 2026-11-26 [claude]: Round 1 fixes: unlink pass scoped to pages the overlay just wrote (_overlay_scaffold collects them; init runs…
- 2026-11-26 [claude]: commit 2a002e1f27 — fix(hooks): write-state removes its temp file when the write fails
- 2026-11-26 [claude]: Round-2 rework, all 13 items: 1 multi-line values allowed again (2abd6b61); 2,3,4,6 anatomy-contract, its test,…
- 2026-11-30 [claude]: commit f68d6a8dd7 — fix(hooks): write-state writes only its own markers; one-line values except the doc anchor
- 2026-11-30 [claude]: commit 80b60e42e0 — test(adapters): memory-link slug checked against literal names Claude Code produces
- 2026-11-30 [claude]: scope fix: commit fc827c7663 — one-pass stripper; commit d9e2333da9 — strip only overlay pages; commit 69ed263a98 —…
- 2026-11-30 [claude]: Status transitioned to complete via cos task-done.
