"""Doc blocks and config that follow the installed stacks.

Spec: docs/engineering/project-anatomy.md § As the project grows. Only the text
between a block's BEGIN/END fence is rebuilt; the rest of each page is the
project's own.
"""

from __future__ import annotations

import contextlib
import io
import re
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cli._data_types import AggregatedWorld

_STACK_BLOCKS = (
    ("docs/00-index.md", "stack-routing", "QUICK_ROUTING"),
    ("docs/_meta/foundation-map.md", "stack-ref-codes", "STACK_REF_CODES"),
)


def refresh_stack_docs(project: Path, world: AggregatedWorld) -> bool:
    """Rebuild the stack blocks, the fenced section indexes and the verify map; True on change."""
    changed = False
    for rel, fence, key in _STACK_BLOCKS:
        changed |= _replace_fence(project / rel, fence, world.substitutions.get(key, ""))
    changed |= _refresh_section_indexes(project / "docs")
    return _refresh_verify(project, world) or changed


def _replace_fence(page: Path, fence: str, body: str) -> bool:
    if not page.is_file():
        return False
    text = page.read_text(encoding="utf-8")
    pattern = re.compile(rf"(<!-- BEGIN {fence} -->\n).*?(<!-- END {fence} -->)", re.S)
    block = body.strip("\n") + "\n" if body.strip() else ""
    new = pattern.sub(lambda match: match.group(1) + block + match.group(2), text, count=1)
    if new == text:
        return False
    page.write_text(new, encoding="utf-8")
    return True


def _refresh_section_indexes(docs: Path) -> bool:
    if not docs.is_dir():
        return False
    from scripts.regen_doc_index import BEGIN_MARKER, regenerate

    changed = False
    for index in sorted(docs.rglob("00-index.md")):
        text = index.read_text(encoding="utf-8")
        if BEGIN_MARKER not in text:
            continue
        with contextlib.redirect_stdout(io.StringIO()):
            body = regenerate(index.parent, write=False)
        if body is None:
            # The last page left: the list empties instead of naming it still.
            changed |= _replace_fence(index, "auto-index", "")
        elif body != text:
            index.write_text(body, encoding="utf-8")
            changed = True
    return changed


def _refresh_verify(project: Path, world: AggregatedWorld) -> bool:
    from cli._init_materialize import _write_config_block
    from cli._init_world import _derive_verify_from_world, _load_config

    verify = _derive_verify_from_world(world)
    if not verify or (_load_config(project).get("verify") or {}) == verify:
        return False
    _write_config_block(project, "verify", verify)
    return True
