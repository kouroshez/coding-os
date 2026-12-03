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
    from cli._init_helpers import is_coding_os_source_tree

    if is_coding_os_source_tree(project):
        return False
    changed = False
    for rel, fence, key in _STACK_BLOCKS:
        page = project / rel
        if page.is_file() and f"<!-- BEGIN {fence} -->" not in page.read_text(encoding="utf-8"):
            import click

            click.echo(
                f"  WARN: {rel} predates the {fence} fence, so it does not follow the stacks."
                f" Wrap that block in <!-- BEGIN {fence} --> / <!-- END {fence} -->.",
                err=True,
            )
        changed |= _replace_fence(page, fence, world.substitutions.get(key, ""))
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

    # n = pages under docs/: each fenced index reads the frontmatter of its own
    # subtree once, so a run costs O(n × index depth) reads.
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

    # Only the domains the stacks provide (backend, frontend, mobile, docs) follow
    # them; a domain the project added itself stays as written.
    derived_domains = {
        key.removeprefix("VERIFY_").lower()
        for key in world.substitutions
        if key.startswith("VERIFY_") and not key.endswith(("_GLOB", "_SUITES"))
    }
    current = _load_config(project).get("verify") or {}
    verify = {k: v for k, v in current.items() if k not in derived_domains}
    verify.update(_derive_verify_from_world(world))
    if verify == current:
        return False
    _write_config_block(project, "verify", verify)
    return True
