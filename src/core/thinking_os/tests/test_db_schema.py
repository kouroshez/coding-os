"""
Tests for db.py — migration, WAL mode, table creation, FTS5 detection.

TASK-141: Unit tests for the database module.
"""

from __future__ import annotations

import sqlite3

# Adjust path so we can import from parent
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database import (
    MIGRATIONS,
    get_connection,
    get_db_stats,
    get_schema_version,
    has_fts5,
    init_db,
    run_migrations,
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def tmp_db_path(tmp_path: Path) -> Path:
    """Return a temporary database path."""
    return tmp_path / "test.db"


@pytest.fixture
def fresh_conn(tmp_db_path: Path) -> sqlite3.Connection:
    """Return a fresh connection with pragmas applied but no migrations."""
    conn = get_connection(tmp_db_path)
    yield conn
    conn.close()


@pytest.fixture
def migrated_conn(tmp_db_path: Path) -> sqlite3.Connection:
    """Return a connection with all migrations applied."""
    conn = init_db(tmp_db_path)
    yield conn
    conn.close()


# ---------------------------------------------------------------------------
# WAL mode and PRAGMAs
# ---------------------------------------------------------------------------


class TestPragmas:
    def test_wal_mode_enabled(self, fresh_conn: sqlite3.Connection) -> None:
        mode = fresh_conn.execute("PRAGMA journal_mode").fetchone()[0]
        assert mode == "wal"

    def test_foreign_keys_enabled(self, fresh_conn: sqlite3.Connection) -> None:
        fk = fresh_conn.execute("PRAGMA foreign_keys").fetchone()[0]
        assert fk == 1

    def test_synchronous_normal(self, fresh_conn: sqlite3.Connection) -> None:
        sync = fresh_conn.execute("PRAGMA synchronous").fetchone()[0]
        assert sync == 1  # NORMAL = 1

    def test_temp_store_memory(self, fresh_conn: sqlite3.Connection) -> None:
        ts = fresh_conn.execute("PRAGMA temp_store").fetchone()[0]
        assert ts == 2  # MEMORY = 2


class TestSchemaVersioning:
    def test_fresh_db_version_is_zero(self, fresh_conn: sqlite3.Connection) -> None:
        version = get_schema_version(fresh_conn)
        assert version == 0

    def test_after_migration_version_is_latest(self, fresh_conn: sqlite3.Connection) -> None:
        run_migrations(fresh_conn)
        version = get_schema_version(fresh_conn)
        assert version == len(MIGRATIONS)

    def test_migrations_are_idempotent(self, fresh_conn: sqlite3.Connection) -> None:
        applied_1 = run_migrations(fresh_conn)
        applied_2 = run_migrations(fresh_conn)
        assert len(applied_1) == len(MIGRATIONS)
        assert len(applied_2) == 0
        assert get_schema_version(fresh_conn) == len(MIGRATIONS)

    def test_v49_backfills_times_seen_from_times_validated(self) -> None:
        from _db_migrations import _migrate_v49_add_times_seen

        conn = sqlite3.connect(":memory:")
        conn.execute(
            "CREATE TABLE learned_patterns (id INTEGER PRIMARY KEY, times_validated INTEGER DEFAULT 0)"
        )
        conn.execute("INSERT INTO learned_patterns (times_validated) VALUES (7)")
        conn.commit()
        _migrate_v49_add_times_seen(conn)
        seen = conn.execute("SELECT times_seen FROM learned_patterns").fetchone()[0]
        conn.close()
        assert seen == 7

    def test_v50_rebuilds_times_validated_from_ledger(self) -> None:
        from _db_migrations import _migrate_v50_reset_times_validated_from_ledger

        conn = sqlite3.connect(":memory:")
        conn.execute(
            "CREATE TABLE learned_patterns (id INTEGER PRIMARY KEY, times_validated INTEGER DEFAULT 0)"
        )
        conn.execute(
            "CREATE TABLE pattern_validations (id INTEGER PRIMARY KEY, pattern_id INTEGER, "
            "was_helpful INTEGER, was_throttled INTEGER DEFAULT 0)"
        )
        # p1: inflated pre-split counter, no real validations → honest zero.
        # p2: inflated counter, ledger has 2 helpful + 1 throttled + 1 unhelpful → 2.
        conn.executemany(
            "INSERT INTO learned_patterns (id, times_validated) VALUES (?, ?)", [(1, 500), (2, 500)]
        )
        conn.executemany(
            "INSERT INTO pattern_validations (pattern_id, was_helpful, was_throttled) VALUES (?, ?, ?)",
            [(2, 1, 0), (2, 1, 0), (2, 1, 1), (2, 0, 0)],
        )
        conn.commit()
        _migrate_v50_reset_times_validated_from_ledger(conn)
        rows = dict(conn.execute("SELECT id, times_validated FROM learned_patterns").fetchall())
        conn.close()
        assert rows[1] == 0  # no ledger rows → inflated value retired to honest zero
        assert rows[2] == 2  # only helpful, non-throttled validations count

    def test_v56_sweeps_orphan_vectors_and_keeps_them_from_returning(self) -> None:
        from _db_migrations_sweeps import _migrate_v56_sweep_orphan_embeddings

        conn = sqlite3.connect(":memory:")
        conn.executescript(
            """
            CREATE TABLE graph_nodes (id INTEGER PRIMARY KEY AUTOINCREMENT, uid TEXT);
            CREATE TABLE tasks (task_id TEXT PRIMARY KEY, title TEXT);
            CREATE TABLE document_chunks (id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT);
            INSERT INTO document_chunks (id, content) VALUES (7, 'c');
            CREATE TABLE embeddings (id INTEGER PRIMARY KEY, source_table TEXT,
                source_id INTEGER, embedding BLOB, UNIQUE(source_table, source_id));
            CREATE TABLE embedding_outbox (id INTEGER PRIMARY KEY, source_table TEXT,
                source_id INTEGER, UNIQUE(source_table, source_id));
            INSERT INTO graph_nodes (id, uid) VALUES (1, 'a'), (2, 'b');
            INSERT INTO tasks (task_id, title) VALUES ('TASK-1', 't');
            INSERT INTO embeddings (source_table, source_id, embedding) VALUES
                ('graph_nodes', 1, x'00'), ('graph_nodes', 2, x'00'),
                ('graph_nodes', 99, x'00'), ('tasks', 1, x'00'), ('tasks', 5, x'00'),
                ('document_chunks', 7, x'00'), ('document_chunks', 8, x'00'),
                ('observations', 3, x'00');
            INSERT INTO embedding_outbox (source_table, source_id) VALUES
                ('observations', 3), ('tasks', 1);
            """
        )
        _migrate_v56_sweep_orphan_embeddings(conn)

        def vectors() -> set[tuple[str, int]]:
            return set(conn.execute("SELECT source_table, source_id FROM embeddings"))

        assert vectors() == {
            ("graph_nodes", 1),
            ("graph_nodes", 2),
            ("tasks", 1),
            ("document_chunks", 7),
        }
        assert set(conn.execute("SELECT source_table, source_id FROM embedding_outbox")) == {
            ("tasks", 1)
        }
        conn.execute("DELETE FROM graph_nodes WHERE id = 2")
        conn.execute("DELETE FROM tasks")
        conn.execute("DELETE FROM document_chunks")
        assert vectors() == {("graph_nodes", 1)}
        conn.close()

    def test_a_migrated_database_deletes_vectors_with_their_rows(
        self, migrated_conn: sqlite3.Connection
    ) -> None:
        triggers = {
            row[0]
            for row in migrated_conn.execute("SELECT name FROM sqlite_master WHERE type='trigger'")
        }
        assert {
            "graph_nodes_embedding_ad",
            "tasks_embedding_ad",
            "document_chunks_embedding_ad",
        } <= triggers

    def test_version_table_records_description(self, migrated_conn: sqlite3.Connection) -> None:
        row = migrated_conn.execute(
            "SELECT description FROM schema_version WHERE version = 1"
        ).fetchone()
        assert row is not None
        assert "TASK-141" in row[0]


EXPECTED_TABLES = [
    "task_outcomes",
    "session_summaries",
    "schema_version",
    "log_events",
    "log_fingerprints",
    "task_dependencies",
    "adapter_health",
]


class TestTableCreation:
    def test_all_tables_exist(self, migrated_conn: sqlite3.Connection) -> None:
        tables = [
            row[0]
            for row in migrated_conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
            ).fetchall()
        ]
        for expected in EXPECTED_TABLES:
            assert expected in tables, f"Table '{expected}' not found. Got: {tables}"

    def test_task_outcomes_columns(self, migrated_conn: sqlite3.Connection) -> None:
        cols = [
            row[1] for row in migrated_conn.execute("PRAGMA table_info(task_outcomes)").fetchall()
        ]
        assert "task_id" in cols
        assert "outcome" in cols
        assert "complexity" in cols
        assert "skills_used" in cols

    def test_formula_dispatches_has_error_column(self, migrated_conn: sqlite3.Connection) -> None:
        # B5 (v34): failed dispatches must be diagnosable, not logged-only.
        cols = [
            row[1]
            for row in migrated_conn.execute("PRAGMA table_info(formula_dispatches)").fetchall()
        ]
        assert "error" in cols
        assert "status" in cols
        assert "cost_usd" in cols

    def test_formula_dispatches_has_supervised_identity_columns(
        self, migrated_conn: sqlite3.Connection
    ) -> None:
        cols = {
            row[1]
            for row in migrated_conn.execute("PRAGMA table_info(formula_dispatches)").fetchall()
        }
        assert {
            "adapter",
            "effort",
            "error_category",
            "retry_after_s",
            "health_state",
            "health_probe",
        } <= cols


class TestDataOperations:
    def test_insert_task_outcome(self, migrated_conn: sqlite3.Connection) -> None:
        migrated_conn.execute(
            "INSERT INTO task_outcomes (task_id, type, domain, complexity, outcome) "
            "VALUES (?, ?, ?, ?, ?)",
            ("TASK-100", "feat", "BACKEND", "CLEAR", "success"),
        )
        migrated_conn.commit()
        row = migrated_conn.execute(
            "SELECT * FROM task_outcomes WHERE task_id = ?", ("TASK-100",)
        ).fetchone()
        assert row is not None
        assert row["outcome"] == "success"


class TestFTS5Detection:
    def test_fts5_returns_bool(self, migrated_conn: sqlite3.Connection) -> None:
        result = has_fts5(migrated_conn)
        assert isinstance(result, bool)

    def test_fts5_probe_table_cleaned_up(self, migrated_conn: sqlite3.Connection) -> None:
        has_fts5(migrated_conn)
        tables = [
            row[0]
            for row in migrated_conn.execute(
                "SELECT name FROM sqlite_master WHERE name = '_fts5_probe'"
            ).fetchall()
        ]
        assert len(tables) == 0


class TestDbStats:
    def test_stats_returns_all_tables(self, migrated_conn: sqlite3.Connection) -> None:
        stats = get_db_stats(migrated_conn)
        assert "tables" in stats
        for table in [
            "task_outcomes",
        ]:
            assert table in stats["tables"]
            assert stats["tables"][table] == 0  # fresh DB

    def test_stats_includes_version(self, migrated_conn: sqlite3.Connection) -> None:
        stats = get_db_stats(migrated_conn)
        assert stats["schema_version"] == len(MIGRATIONS)

    def test_stats_includes_fts5(self, migrated_conn: sqlite3.Connection) -> None:
        stats = get_db_stats(migrated_conn)
        assert "fts5_available" in stats
        assert isinstance(stats["fts5_available"], bool)

    def test_stats_includes_db_size(self, migrated_conn: sqlite3.Connection) -> None:
        stats = get_db_stats(migrated_conn)
        assert "db_size_bytes" in stats
        assert stats["db_size_bytes"] >= 0

    def test_stats_after_insert(self, migrated_conn: sqlite3.Connection) -> None:
        migrated_conn.execute(
            "INSERT INTO task_outcomes (task_id, type, domain, complexity, outcome) "
            "VALUES (?, ?, ?, ?, ?)",
            ("TASK-200", "fix", "FRONTEND", "COMPLICATED", "success"),
        )
        migrated_conn.commit()
        stats = get_db_stats(migrated_conn)
        assert stats["tables"]["task_outcomes"] == 1


class TestInitDb:
    def test_init_db_creates_file(self, tmp_db_path: Path) -> None:
        conn = init_db(tmp_db_path)
        try:
            assert tmp_db_path.exists()
        finally:
            conn.close()

    def test_init_db_returns_migrated_connection(self, tmp_db_path: Path) -> None:
        conn = init_db(tmp_db_path)
        try:
            version = get_schema_version(conn)
            assert version == len(MIGRATIONS)
        finally:
            conn.close()
