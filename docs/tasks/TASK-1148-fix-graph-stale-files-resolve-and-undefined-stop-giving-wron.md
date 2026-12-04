---
id: TASK-1148
title: "fix(graph): stale-files, resolve and undefined stop giving wrong answers"
swimlane: infra
kind: bug
epic: null
labels: [graph, ready, docs-update]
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
# TASK-1148: fix(graph): stale-files, resolve and undefined stop giving wrong answers

**Outcome (one sentence):** cos graph-stale-files lists only indexed files whose content differs from what the index read, cos graph-resolve finds a qualified name such as Class.method, and cos graph-undefined no longer reports Python's implicit __conditional_annotations__.

## Read First
- src/core/graph_os/tools/_graph_hygiene.py
- src/core/graph_os/tools/graph.py
- src/core/graph_os/extractors/_undefined_python.py
- src/core/graph_os/tools/reindex_dispatch.py

## Repro Steps
cos graph-resolve "_SqliteWriteMixin.delete_nodes_for_file" returns strategy=miss; cos graph-undefined --top 200 shows __conditional_annotations__ 114 times; stale-files compares against min(last_indexed_at), so every file committed since the oldest index pass is listed.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a file indexed and then committed unchanged, **When** cos_graph_stale_files runs, **Then** the file is not listed; a file whose content changed since its index pass is listed.
- **Given** the method code:method:src/core/graph_os/backends/_sqlite_write.py::_SqliteWriteMixin.delete_nodes_for_file, **When** cos graph-resolve "_SqliteWriteMixin.delete_nodes_for_file" runs, **Then** that node is returned.
- **Given** a module whose annotations sit under an if, **When** undefined names are computed on Python 3.14, **Then** __conditional_annotations__ is not reported.

## Work Log
- 2026-12-03 [claude]: stale-files: a commit after the index pass nominates, the stored content hash decides (shared text_content_hash with…
- 2026-12-03 [claude]: commit 2b2200d142 — fix(graph): stale-files checks content hashes; resolve takes qualified names
- 2026-12-03 [claude]: commit 53019df177 — fix(hooks): boundary checks both path forms, folds case only where the volume does
- 2026-12-03 [claude]: commit a3874ff7f4 — fix(graph): stale-files reads only what the walker would; qualified lookup is case-sensitive
- 2026-12-03 [claude]: commit 7df56d094a — fix(graph): keep ingest/base.py within its 500-line budget
- 2026-12-03 [claude]: Correction: 53019df1 above is TASK-1147's (scaffold-boundary hook) and is logged there; this task's commits are…
- 2026-12-03 [claude]: commit 958c5a6aac — fix(graph): the stored hash decides every nominated file; qualified lookup filters on label
- 2026-12-04 [claude]: commit b9992aea31 — chore(tasks): close TASK-1147
- 2026-12-04 [claude]: Status transitioned to complete via cos task-done.
