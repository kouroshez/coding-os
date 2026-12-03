---
id: TASK-1145
title: "fix(cli): a project's stack-derived docs and config follow add-stack, remove-stack and update"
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
# TASK-1145: fix(cli): a project's stack-derived docs and config follow add-stack, remove-stack and update

**Outcome (one sentence):** After add-stack, remove-stack or update, docs/00-index.md Quick Routing, the foundation-map REF codes, the engineering and playbooks indexes and .coding-os.yaml::verify list exactly what the installed stacks ship, cos doc-lint passes, and remove-stack leaves no empty stack doc dirs or unedited config of a language no stack uses.

## Read First
- docs/engineering/project-anatomy.md
- src/cli/_init_materialize.py
- src/cli/remove_stack.py
- src/scripts/regen_doc_index.py

## Repro Steps
cos init -t fastapi; cos add-stack nextjs; cos remove-stack nextjs -> cos doc-lint exits 1 on 3 BROKEN-FILE Quick Routing links, foundation-map keeps REF codes to deleted pages, docs/design/ and docs/pages-content-spec/ stay empty, eslint.config.js/tsconfig.json/vitest.config.ts stay, verify.frontend stays. A fresh fastapi render lists 0 of its engineering pages in engineering/00-index.md.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a fastapi project, **When** nextjs is added, **Then** Quick Routing, the REF codes, the engineering and playbooks indexes and verify.frontend include nextjs's pages.
- **Given** that project, **When** nextjs is removed, **Then** cos doc-lint exits 0, no nextjs page is listed, docs/design/ is gone, and the TypeScript config files are gone unless edited.
- **Given** a fresh render of any stack, **When** its section indexes are read, **Then** each lists every page in its directory.

## Work Log
- 2026-12-03 [claude]: commit 653a808bb3 — fix(cli): stack-derived docs, indexes and verify map follow add-stack, remove-stack and update
- 2026-12-03 [claude]: commit 822d3ab3f6 — fix(cli): verify map keeps domains the project added; index order is independent of the filesystem
- 2026-12-03 [claude]: commit 5f98aa72c8 — test(cli): pin the verify merge, the missing-fence warning and the index tie order
- 2026-12-03 [claude]: Status transitioned to complete via cos task-done.
