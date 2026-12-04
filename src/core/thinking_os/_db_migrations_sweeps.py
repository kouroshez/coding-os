"""Migrations that delete data nothing reads any more."""

from __future__ import annotations

import logging
import sqlite3

logger = logging.getLogger("coding_os.db")

_V55_DROPPED_TABLES = (
    "observations_fts",
    "observations",
    "agent_metrics",
    "ambiguity_violations",
    "backtrack_events",
    "learned_patterns",
    "pattern_validations",
    "persona_selections",
    "project_trajectory",
    "routing_weights",
)


def _migrate_v55_drop_cognition_tables(conn: sqlite3.Connection) -> None:
    # The 2026-10-25 cognition cut removed every writer and reader of these
    # tables (role chain, learning, metrics, trajectory, backtrack, ambiguity).
    # Their triggers and indexes go with them; the FTS shadow goes first.
    for table in _V55_DROPPED_TABLES:
        conn.execute(f"DROP TABLE IF EXISTS {table}")
    conn.commit()
    logger.info("Migration v55 applied: dropped %d cognition tables", len(_V55_DROPPED_TABLES))


# A reindex deletes and re-creates graph nodes with new ids, so a vector keyed
# on the old id outlived its node: 29,634 of 29,664 in coding-os's own store.
_V56_VECTOR_LIFETIME = (
    ("graph_nodes", "id"),
    ("tasks", "rowid"),
    ("document_chunks", "id"),
)


def _migrate_v56_sweep_orphan_embeddings(conn: sqlite3.Connection) -> None:
    tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if "embeddings" not in tables:
        return
    swept = 0
    for store in ("embeddings", "embedding_outbox"):
        if store not in tables:
            continue
        for (source,) in conn.execute(f"SELECT DISTINCT source_table FROM {store}").fetchall():
            quoted = '"' + source.replace('"', '""') + '"'
            orphaned = f"source_id NOT IN (SELECT rowid FROM {quoted})" if source in tables else "1"
            try:
                cursor = conn.execute(
                    f"DELETE FROM {store} WHERE source_table = ? AND {orphaned}", (source,)
                )
            except sqlite3.OperationalError as exc:
                # A WITHOUT ROWID or unloadable virtual table: keep its rows.
                logger.debug("v56 skipped %s rows of %s: %s", store, source, exc)
                continue
            swept += cursor.rowcount or 0
    for source, key in _V56_VECTOR_LIFETIME:
        if source in tables:
            conn.execute(
                f"CREATE TRIGGER IF NOT EXISTS {source}_embedding_ad AFTER DELETE ON {source} "
                f"BEGIN DELETE FROM embeddings WHERE source_table = '{source}' "
                f"AND source_id = OLD.{key}; END"
            )
    conn.commit()
    logger.info("Migration v56 applied: swept %d orphan embedding row(s)", swept)
