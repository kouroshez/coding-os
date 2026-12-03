"""Stack-derived doc blocks are rebuilt between their fences only.

Spec: docs/engineering/project-anatomy.md § As the project grows.
"""

from __future__ import annotations

from pathlib import Path

from cli._stack_docs import _refresh_section_indexes, _replace_fence


def test_only_the_fenced_block_is_rebuilt(tmp_path: Path) -> None:
    page = tmp_path / "00-index.md"
    page.write_text(
        "mine\n<!-- BEGIN stack-routing -->\n- old\n<!-- END stack-routing -->\nmine too\n"
    )
    assert _replace_fence(page, "stack-routing", "- new")
    assert page.read_text() == (
        "mine\n<!-- BEGIN stack-routing -->\n- new\n<!-- END stack-routing -->\nmine too\n"
    )
    assert not _replace_fence(page, "stack-routing", "- new")


def test_an_index_whose_last_page_left_lists_nothing(tmp_path: Path) -> None:
    index = tmp_path / "docs" / "engineering" / "00-index.md"
    index.parent.mkdir(parents=True)
    index.write_text(
        "# Engineering\n<!-- BEGIN auto-index -->\n- [Gone](gone.md)\n<!-- END auto-index -->\n"
    )
    assert _refresh_section_indexes(tmp_path / "docs")
    assert "gone.md" not in index.read_text()
