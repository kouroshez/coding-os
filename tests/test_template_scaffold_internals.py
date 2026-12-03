"""A rendered project names nothing that exists only in coding-os.

The goldens are real renders of each adapter and stack, so they are what a
project gets. Rules, docs and commands are read as instructions about the
project itself, so a coding-os path there points the agent at nothing.
"""

from __future__ import annotations

import re
from pathlib import Path

GOLDEN = Path(__file__).resolve().parent / "golden"
TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "templates"
COS_ONLY = re.compile(r"src/core/|src/scripts/|src/templates/|cos work-log|8,510 tests")
PERSONAL_PATH = re.compile(r"/(?:Users|home)/(?!alice/)[\w.-]+/")
BOUNDARY_PAGE = "docs/governance/scaffold-boundary-contract.md"


def _instruction_pages() -> list[Path]:
    # Every render, plus each stack's rules at the source: not every stack has a golden.
    rendered = [
        page
        for page in GOLDEN.rglob("*.md")
        if {"rules", "core-rules", "commands"} & set(page.relative_to(GOLDEN).parts)
        or "docs" in page.relative_to(GOLDEN).parts[1:2]
    ]
    stack_rules = [
        rule for rule in TEMPLATES.glob("*/rules/*.md") if rule.parent.parent.name != "meta"
    ]
    return rendered + stack_rules


def test_no_rule_doc_or_command_names_a_coding_os_path() -> None:
    pages = _instruction_pages()
    assert pages, "no golden renders found"
    hits = [
        f"{page}: {match.group(0)}"
        for page in pages
        for match in COS_ONLY.finditer(page.read_text(encoding="utf-8"))
    ]
    assert not hits, "\n".join(hits)


def test_no_rendered_file_holds_a_personal_path() -> None:
    hits = [
        str(page.relative_to(GOLDEN))
        for page in GOLDEN.rglob("*")
        if page.is_file()
        and PERSONAL_PATH.search(page.read_text(encoding="utf-8", errors="ignore"))
    ]
    assert not hits, "\n".join(hits)


def test_the_boundary_page_describes_the_project_file() -> None:
    pages = list(GOLDEN.glob(f"*/{BOUNDARY_PAGE}"))
    assert pages
    for page in pages:
        text = page.read_text(encoding="utf-8")
        assert ".coding-os/scaffold-boundary.yaml" in text
        assert all(
            command in text
            for command in ("cos init", "cos add-stack", "cos remove-stack", "cos update")
        )
        assert "enforce-scaffold-boundary" in text
