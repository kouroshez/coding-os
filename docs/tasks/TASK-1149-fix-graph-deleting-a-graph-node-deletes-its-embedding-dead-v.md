---
id: TASK-1149
title: "fix(graph): deleting a graph node deletes its embedding; dead vectors are swept"
swimlane: infra
kind: bug
epic: null
labels: [graph, schema, ready]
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
# TASK-1149: fix(graph): deleting a graph node deletes its embedding; dead vectors are swept

**Outcome (one sentence):** No embedding outlives its source row: a migration sweeps the 29,634 graph-node vectors whose node is gone (about 116 MB here) plus vectors and queue entries of tables v55 dropped, and a trigger deletes a graph node's vector with the node so they never pile up again.

## Read First
- src/core/thinking_os/_db_migrations.py
- src/core/thinking_os/embeddings.py
- src/core/graph_os/backends/_sqlite_write.py
- src/core/graph_os/vec_index.py

## Repro Steps
sqlite3 .coding-os/coding-os.db "select count(*) from embeddings e where source_table='graph_nodes' and not exists (select 1 from graph_nodes n where n.id=e.source_id)" returns 29634 of 29664; embeddings for observations (92) and learned_patterns (84) and 470 embedding_outbox rows point at tables migration v55 dropped.

## Acceptance (G/W/T) — *this IS the Definition of Done*
- **Given** a graph node with a stored embedding, **When** the node is deleted by any path, **Then** its embedding row is gone too.
- **Given** embeddings whose graph node, task or document chunk no longer exists, or whose source table was dropped, **When** the database migrates, **Then** those rows and their embedding_outbox entries are deleted and every other embedding is kept.
- **Given** this repo's database, **When** it migrates, **Then** no embedding row points at a missing source row.

## Work Log
- 2026-12-03 [claude]: commit c65e294108 — fix(hooks): linked hooks find their delegates; relative paths follow the agent's folder
- 2026-12-03 [claude]: commit a3874ff7f4 — fix(graph): stale-files reads only what the walker would; qualified lookup is case-sensitive
- 2026-12-03 [claude]: v56 in new _db_migrations_sweeps.py with v55 moved out (_db_migrations.py 2357→2349, under its 2360 ratchet). Generic…
- 2026-12-03 [claude]: commit 0590a53082 — fix(db): v56 sweeps vectors whose source is gone; graph nodes and tasks take theirs on delete
- 2026-12-03 [claude]: commit 7df56d094a — fix(graph): keep ingest/base.py within its 500-line budget
- 2026-12-03 [claude]: Correction: c65e2941 and a3874ff7, 7df56d09 above were logged here while this task held the marker; they belong to…
- 2026-12-04 [claude]: commit 9eaeac8ecd — fix(graph): vector indexes rebuild on a swapped vector; chunks lose theirs on delete
- 2026-12-04 [claude]: AC3 on the live .coding-os/coding-os.db after re-running v56 (idempotent) for the chunk trigger: orphans 0 for…
- 2026-12-04 [claude]: Status transitioned to complete via cos task-done.
