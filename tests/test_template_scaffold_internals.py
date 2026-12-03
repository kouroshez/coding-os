"""A rendered project names nothing that exists only in coding-os.

Spec: TASK-1146 — consumer rules and docs carry no coding-os internals. The
goldens are real renders of each adapter and stack, so they are what a project gets.
"""

from __future__ import annotations

from pathlib import Path

GOLDEN = Path(__file__).resolve().parent / "golden"
COS_ONLY = (
    "cos work-log",
    "8,510 tests",
    "nightly.py",
    "Files/Project/coding-os",
    "src/core/board_os/",
    "src/core/hooks/write-state.sh",
    "src/templates/<stack>/scaffold-boundary.yaml",
)


def test_no_rendered_page_names_a_coding_os_internal() -> None:
    pages = [page for page in GOLDEN.rglob("*.md") if page.is_file()]
    assert pages, "no golden renders found"
    hits = [
        f"{page.relative_to(GOLDEN)}: {marker}"
        for page in pages
        for marker in COS_ONLY
        if marker in page.read_text(encoding="utf-8", errors="ignore")
    ]
    assert not hits, "\n".join(hits)
