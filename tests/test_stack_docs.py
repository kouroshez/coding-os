"""Stack-derived doc blocks are rebuilt between their fences only.

Spec: docs/engineering/project-anatomy.md § As the project grows.
"""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from cli._init_registries import TEMPLATES_DIR
from cli._lang_config import remove_unused_lang_config
from cli._stack_docs import _refresh_section_indexes, _replace_fence

TS_CONFIG = TEMPLATES_DIR / "_base" / "lang" / "typescript" / "tsconfig.json"
STACKS = {
    "nextjs": SimpleNamespace(language="typescript"),
    "node-express": SimpleNamespace(language="typescript"),
    "fastapi": SimpleNamespace(language="python"),
}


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


def _remove_nextjs(project: Path, remaining: tuple[str, ...]) -> tuple[str, ...]:
    return remove_unused_lang_config(project, "nextjs", remaining, STACKS, lambda p, r: p)


def test_unedited_config_of_a_language_no_stack_uses_goes(tmp_path: Path) -> None:
    (tmp_path / "tsconfig.json").write_bytes(TS_CONFIG.read_bytes())
    assert "tsconfig.json" in _remove_nextjs(tmp_path, ("fastapi",))
    assert not (tmp_path / "tsconfig.json").exists()


def test_edited_config_stays(tmp_path: Path) -> None:
    (tmp_path / "tsconfig.json").write_text("{}\n")
    assert _remove_nextjs(tmp_path, ("fastapi",)) == ()
    assert (tmp_path / "tsconfig.json").exists()


def test_config_of_a_language_another_stack_uses_stays(tmp_path: Path) -> None:
    (tmp_path / "tsconfig.json").write_bytes(TS_CONFIG.read_bytes())
    assert _remove_nextjs(tmp_path, ("node-express",)) == ()
    assert (tmp_path / "tsconfig.json").exists()
