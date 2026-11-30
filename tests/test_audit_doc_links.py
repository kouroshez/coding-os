"""Tests for src/core/scripts/audit_doc_links.py.

The doc-link auditor is a CI hard gate (a broken link or symlinked
docs/ subdir fails the build). Its slug logic already regressed once
— the original implementation collapsed consecutive hyphens, which
GitHub does not. These tests pin the GitHub-fidelity behavior so the
gate cannot silently drift again.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parent.parent
_AUDITOR = _REPO / "src" / "core" / "scripts" / "audit_doc_links.py"


def _load_auditor():
    spec = importlib.util.spec_from_file_location("audit_doc_links", _AUDITOR)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["audit_doc_links"] = mod
    spec.loader.exec_module(mod)
    return mod


audit = _load_auditor()


# ---------------------------------------------------------------------------
# _slugify — must match GitHub's github-slugger, NOT collapse hyphens
# ---------------------------------------------------------------------------


class TestSlugify:
    def test_keeps_double_hyphen_from_em_dash(self):
        # `## Rule 0 — Docs-first` → GitHub: rule-0--docs-first (em-dash
        # dropped, the two spaces around it become two hyphens).
        assert audit._slugify("Rule 0 — Docs-first") == "rule-0--docs-first"

    def test_does_not_collapse_consecutive_hyphens(self):
        assert audit._slugify("A — B — C") == "a--b--c"

    def test_lowercases(self):
        assert audit._slugify("UPPER Case") == "upper-case"

    def test_drops_punctuation_keeps_word_chars(self):
        # backticks, slashes, asterisks, dots dropped; words survive.
        assert audit._slugify("hardcoded in `src/cli/*.py`") == "hardcoded-in-srcclipy"

    def test_empty_falls_back_to_section(self):
        assert audit._slugify("!!!") == "section"


# ---------------------------------------------------------------------------
# _strip_for_links — fences, inline code, HTML comments blanked
# ---------------------------------------------------------------------------


class TestStripForLinks:
    def test_blanks_inline_code(self):
        out = audit._strip_for_links("see `[x](y)` here")
        assert "[x](y)" not in out

    @pytest.mark.parametrize("fence", ["```", "~~~"])
    def test_blanks_fenced_block(self, fence):
        out = audit._strip_for_links(f"{fence}\n[x](y)\n{fence}")
        assert "[x](y)" not in out

    def test_blanks_html_comment(self):
        out = audit._strip_for_links("<!-- [x](y) -->")
        assert "[x](y)" not in out

    def test_preserves_real_links(self):
        out = audit._strip_for_links("a real [text](path.md) link")
        assert "[text](path.md)" in out

    def test_preserves_newline_count(self):
        src = "line1\n```\nfenced\n```\nline5"
        assert audit._strip_for_links(src).count("\n") == src.count("\n")


# ---------------------------------------------------------------------------
# _strip_for_headings — KEEPS inline code (heading slugs include it)
# ---------------------------------------------------------------------------


class TestStripForHeadings:
    def test_keeps_inline_code(self):
        # A heading's code-span text is part of the GitHub anchor.
        out = audit._strip_for_headings("## Rule 1 — hardcode `core/`")
        assert "core/" in out

    def test_blanks_fenced_block(self):
        out = audit._strip_for_headings("```\n## Not A Heading\n```")
        assert "## Not A Heading" not in out


# ---------------------------------------------------------------------------
# _is_external
# ---------------------------------------------------------------------------


class TestIsExternal:
    @pytest.mark.parametrize(
        "url,expected",
        [
            ("https://example.com", True),
            ("http://example.com", True),
            ("docs/governance/x.md", False),
            ("../adr/0000-index.md", False),
            ("#anchor", False),
        ],
    )
    def test_classification(self, url, expected):
        assert audit._is_external(url) is expected


# ---------------------------------------------------------------------------
# _gather_anchors — heading → anchor set, dup headings get -N suffix
# ---------------------------------------------------------------------------


class TestGatherAnchors:
    def test_collects_heading_slugs(self):
        anchors = audit._gather_anchors("# Title\n## Section One\n## Section Two\n")
        assert "section-one" in anchors
        assert "section-two" in anchors

    def test_duplicate_heading_gets_numeric_suffix(self):
        anchors = audit._gather_anchors("## Dup\n## Dup\n")
        assert "dup" in anchors
        assert "dup-1" in anchors


# ---------------------------------------------------------------------------
# _check_symlink_dirs — the GitHub-404 guard
# ---------------------------------------------------------------------------


class TestCheckSymlinkDirs:
    def test_real_docs_tree_has_no_symlink_dirs(self, monkeypatch):
        for name in ("REPO", "DOCS", "ROOT_DOCS"):
            monkeypatch.setattr(audit, name, getattr(audit, name))
        audit._set_root(_REPO)
        # Regression guard: docs/governance + docs/workflow were once
        # symlinks; this must stay empty.
        findings = audit._check_symlink_dirs()
        assert findings == [], f"symlinked docs/ dirs found: {findings}"


class TestProjectRoot:
    @pytest.fixture(autouse=True)
    def _restore_root(self, monkeypatch):
        for name in ("REPO", "DOCS", "ROOT_DOCS"):
            monkeypatch.setattr(audit, name, getattr(audit, name))

    @pytest.fixture
    def project(self, tmp_path):
        header = "<!-- domain:DOCS | layer:policy | ssot:true | updated:2026-11-25 -->\n"
        (tmp_path / "docs").mkdir()
        (tmp_path / "docs" / "a.md").write_text(header + "# A\n\n[B](b.md)\n")
        (tmp_path / "docs" / "b.md").write_text(header + "# B\n")
        return tmp_path

    def test_linked_file_present_passes(self, project):
        assert audit.main(["--root", str(project)]) == 0

    def test_deleted_link_target_fails_and_names_the_link(self, project, capsys):
        (project / "docs" / "b.md").unlink()
        assert audit.main(["--root", str(project)]) == 1
        assert "docs/a.md -> b.md" in capsys.readouterr().out

    def test_link_outside_the_root_is_broken_and_never_read(
        self, project, tmp_path_factory, capsys
    ):
        outside = tmp_path_factory.mktemp("outside") / "secret.md"
        outside.write_text("# Secret\n")
        (project / "docs" / "a.md").write_text(
            "<!-- domain:DOCS | layer:policy | ssot:true | updated:2026-11-25 -->\n"
            f"# A\n\n[x]({outside}#nope)\n"
        )
        assert audit.main(["--root", str(project)]) == 1
        out = capsys.readouterr().out
        assert "== BROKEN-FILE (1) ==" in out and "== BROKEN-ANCHOR" not in out

    def test_coding_os_tree_passes_the_hard_gate(self):
        assert audit.main(["--root", str(_REPO)]) == 0

    def test_symlinked_doc_outside_the_root_is_never_read(self, project, tmp_path_factory, capsys):
        secret = tmp_path_factory.mktemp("outside") / "secret.txt"
        secret.write_text("SECRET-MARKER-123\n")
        (project / "docs" / "leak.md").symlink_to(secret)
        audit.main(["--root", str(project)])
        assert "SECRET-MARKER-123" not in capsys.readouterr().out

    def test_docs_dir_resolving_outside_the_root_is_refused(self, tmp_path, tmp_path_factory):
        elsewhere = tmp_path_factory.mktemp("elsewhere")
        (tmp_path / "docs").symlink_to(elsewhere, target_is_directory=True)
        assert audit.main(["--root", str(tmp_path)]) == 2

    def test_symlinked_index_outside_the_root_is_never_read(
        self, project, tmp_path_factory, monkeypatch
    ):
        secret = tmp_path_factory.mktemp("outside") / "00-index.md"
        secret.write_text("# Secret\n")
        (project / "docs" / "sub").mkdir()
        (project / "docs" / "sub" / "00-index.md").symlink_to(secret)
        opened = []
        real_read = Path.read_text
        monkeypatch.setattr(
            Path,
            "read_text",
            lambda self, *a, **k: opened.append(self.resolve()) or real_read(self, *a, **k),
        )
        audit.main(["--root", str(project)])
        assert secret.resolve() not in opened

    def test_anchor_on_a_directory_named_md_is_broken_not_a_crash(self, project, capsys):
        (project / "docs" / "dir.md").mkdir()
        (project / "docs" / "a.md").write_text(
            "<!-- domain:DOCS | layer:policy | ssot:true | updated:2026-11-25 -->\n# A\n\n[d](dir.md#x)\n"
        )
        assert audit.main(["--root", str(project)]) == 1
        assert "docs/a.md -> dir.md#x" in capsys.readouterr().out


class TestAgentPages:
    """A clone-ready project's skill and rule pages are linted too; this repo's are not."""

    @pytest.fixture(autouse=True)
    def _restore_root(self, monkeypatch):
        for name in ("REPO", "DOCS", "ROOT_DOCS"):
            monkeypatch.setattr(audit, name, getattr(audit, name))

    def _project(self, tmp_path: Path, *, managed: bool) -> Path:
        (tmp_path / "docs").mkdir()
        page = tmp_path / ".agents" / "skills" / "demo" / "SKILL.md"
        page.parent.mkdir(parents=True)
        page.write_text("# Demo\n\nSee [the spec](../../../missing.yaml).\n", encoding="utf-8")
        if managed:
            (tmp_path / ".coding-os").mkdir()
            (tmp_path / ".coding-os" / "managed-files.json").write_text("{}")
        audit._set_root(tmp_path)
        return page

    def test_a_consumer_skill_page_is_linted(self, tmp_path: Path) -> None:
        page = self._project(tmp_path, managed=True)
        assert page.resolve() in audit._gather_md_files()

    def test_an_install_tree_is_not_linted(self, tmp_path: Path) -> None:
        page = self._project(tmp_path, managed=False)
        assert page.resolve() not in audit._gather_md_files()


def test_a_localized_page_lints_clean_and_a_written_one_does_not(tmp_path: Path) -> None:
    from cli._localize_links import _unlink_missing

    shipped = tmp_path / "shipped.md"
    shipped.write_text("![logo](missing.png)\n![](gone.png)\n~~~\n[c](gone.md)\n~~~\n")
    written = tmp_path / "written.md"
    written.write_text("![logo](missing.png)\n")
    _unlink_missing(shipped, tmp_path)
    audit._set_root(tmp_path)
    try:
        shipped_findings = audit._check_links(shipped, {})
        written_findings = audit._check_links(written, {})
    finally:
        audit._set_root(_REPO)
    assert not [f for f in shipped_findings if f[0].startswith("BROKEN")]
    assert ("BROKEN-FILE", "written.md -> missing.png") in written_findings
