"""cos_graph_stale_files: which indexed files no longer match what the index read."""

from __future__ import annotations

import json
import subprocess

import pytest

from graph_os.tools import graph


def _ok(env) -> dict:
    if isinstance(env, str):
        env = json.loads(env)
    assert env["ok"] is True, f"expected ok, got {env}"
    return env["data"]


def _wire(migrated_conn, monkeypatch) -> None:
    from graph_os.backends.sqlite_backend import SqliteBackend

    sqlite = SqliteBackend(conn=migrated_conn)
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: sqlite)


def _repo(tmp_path):
    repo = tmp_path / "repo"
    (repo / "src").mkdir(parents=True)
    for args in (["init", "-q"], ["config", "user.email", "t@t"], ["config", "user.name", "t"]):
        subprocess.run(["git", *args], cwd=repo, check=True)
    return repo


def _commit(repo) -> None:
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    subprocess.run(["git", "commit", "-qm", "seed"], cwd=repo, check=True)


class TestStaleFiles:
    """Staleness has no truncation flag — the graph is complete against a model
    that is behind the tree, so every envelope looks clean. The only signal is
    comparing indexed files against files committed after the index read them.
    """

    @staticmethod
    def _index(conn, rows, hashes=None):
        # The migrated schema already owns this table and marks content_hash
        # NOT NULL, so supply it rather than re-declaring a looser shape.
        hashes = hashes or {}
        conn.executemany(
            "INSERT OR REPLACE INTO file_index_state "
            "(file_path, content_hash, extractor_chain, nodes_written, edges_written, "
            "last_indexed_at) VALUES (?,?,?,?,?,?)",
            [(path, hashes.get(path, f"hash-{path}"), "test", 0, 0, ts) for path, ts in rows],
        )
        conn.commit()

    def test_lists_files_committed_after_their_index_pass(
        self, migrated_conn, monkeypatch, tmp_path
    ) -> None:
        repo = _repo(tmp_path)
        (repo / "src" / "moved.py").write_text("x = 1\n")
        (repo / "src" / "quiet.py").write_text("y = 1\n")
        _commit(repo)

        # Index read both a long time ago; only moved.py has been committed since.
        self._index(migrated_conn, [("src/moved.py", 1), ("src/quiet.py", 1)])
        _wire(migrated_conn, monkeypatch)
        monkeypatch.setattr(graph, "_repo_root_for_paths", lambda: repo)

        data = _ok(graph.cos_graph_stale_files())
        assert "src/moved.py" in data["stale"]
        assert data["indexed_files"] == 2
        assert data["index_age_seconds"] is not None

    def test_a_file_committed_unchanged_after_its_index_pass_is_current(
        self, migrated_conn, monkeypatch, tmp_path
    ) -> None:
        from graph_os.tools._reindex_routing import text_content_hash

        repo = _repo(tmp_path)
        (repo / "src" / "saved.py").write_text("x = 1\n")
        (repo / "src" / "edited.py").write_text("y = 1\n")
        _commit(repo)
        # saved.py was indexed on save before its commit; edited.py's latest
        # index pass ran after the commit yet recorded older content (a failed
        # extraction keeps the old hash), so only the hash can tell.
        self._index(
            migrated_conn,
            [("src/saved.py", 1), ("src/edited.py", 4_000_000_000)],
            {
                "src/saved.py": text_content_hash("x = 1\n"),
                "src/edited.py": text_content_hash("y = 0\n"),
            },
        )
        _wire(migrated_conn, monkeypatch)
        monkeypatch.setattr(graph, "_repo_root_for_paths", lambda: repo)

        assert _ok(graph.cos_graph_stale_files())["stale"] == ["src/edited.py"]

    def test_a_file_turned_into_a_link_is_stale_and_never_read(
        self, migrated_conn, monkeypatch, tmp_path
    ) -> None:
        repo = _repo(tmp_path)
        (repo / "src" / "endless.py").symlink_to("/dev/zero")
        _commit(repo)
        self._index(migrated_conn, [("src/endless.py", 1)])
        _wire(migrated_conn, monkeypatch)
        monkeypatch.setattr(graph, "_repo_root_for_paths", lambda: repo)

        assert _ok(graph.cos_graph_stale_files())["stale"] == ["src/endless.py"]

    @pytest.mark.parametrize(("cap", "stale"), [("1", ["src/big.py"]), ("0", [])])
    def test_the_walkers_size_cap_decides_what_is_read(
        self, migrated_conn, monkeypatch, tmp_path, cap, stale
    ) -> None:
        from graph_os.tools._reindex_routing import text_content_hash

        repo = _repo(tmp_path)
        (repo / "src" / "big.py").write_text("x = 1\n")
        _commit(repo)
        self._index(
            migrated_conn, [("src/big.py", 1)], {"src/big.py": text_content_hash("x = 1\n")}
        )
        _wire(migrated_conn, monkeypatch)
        monkeypatch.setattr(graph, "_repo_root_for_paths", lambda: repo)
        monkeypatch.setenv("COS_GRAPH_MAX_FILE_BYTES", cap)

        assert _ok(graph.cos_graph_stale_files())["stale"] == stale

    def test_cannot_answer_without_git_history(self, migrated_conn, monkeypatch, tmp_path) -> None:
        """An empty list is the shape of "nothing is stale" — never return it
        when the question could not be asked."""
        plain = tmp_path / "nogit"
        plain.mkdir()
        self._index(migrated_conn, [("src/a.py", 1)])
        _wire(migrated_conn, monkeypatch)
        monkeypatch.setattr(graph, "_repo_root_for_paths", lambda: plain)

        env = graph.cos_graph_stale_files()
        payload = json.loads(env) if isinstance(env, str) else env
        assert payload["ok"] is False
        assert "cannot answer" in payload["error"]["message"]
