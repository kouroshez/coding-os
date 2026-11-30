---
id: TASK-1143
title: "fix(docs): doc-lint reads links like the stripper; no dead CodeStyle.md links at the source"
swimlane: infra
kind: bug
epic: null
labels: [ready]
status: complete
priority: P2
appetite: 1d
created: 2026-11-30
started: 2026-11-29
completed: 2026-11-29
agent_session: ses-claude-20261125-165238-7b8d
depends_on: []
blocked_by: []
references: []
---
# TASK-1143: fix(docs): doc-lint reads links like the stripper; no dead CodeStyle.md links at the source

**Outcome (one sentence):** cos doc-lint and the scaffold link stripper agree on what is a link (images and ~~~ fences included), no template page links the missing CodeStyle.md, and state-files.md makes no unverified claim about the allow rule.

## Read First
- src/core/scripts/audit_doc_links.py
- src/cli/_localize_links.py
- docs/engineering/state-files.md

## Repro Steps
audit_doc_links.py flags ![alt](missing.png) and a link inside a ~~~ fence as BROKEN-FILE, while _unlink_missing keeps both as written; django and nextjs scaffold pages link ../../CodeStyle.md, which no template ships.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a shipped page with a missing image (alt text or none) and a link inside a ~~~ fence, **When** it is localized and then linted, **Then** doc-lint reports neither; a hand-written page's missing image is still reported.
- **Given** src/templates, **When** it is searched for CodeStyle.md links, **Then** none remain and the goldens change only by the dropped nav entries. (The anatomy contract test is also renamed to say what it checks.)
- **Given** state-files.md, **When** it describes the write-state allow rule, **Then** it states only what the rule matches.

## Work Log
- 2026-11-30 [claude]: commit 2ee49f7edb — fix(docs): doc-lint skips ~~~ fences; missing images keep alt text; no dead style-guide links
- 2026-11-30 [claude]: commit 5c01fece33 — fix(cli): a dangling image with empty alt text is stripped too; localized page lints clean
- 2026-11-30 [claude]: Status transitioned to complete via cos task-done.
