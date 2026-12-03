"""Language config a removed stack leaves behind.

Spec: docs/engineering/project-anatomy.md § As the project grows. `cos init`
copies `_base/lang/<language>/` once per language; when the last stack of that
language leaves, the copies go too, unless the project edited them.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from cli._init_registries import TEMPLATES_DIR
from cli._init_scaffold import TOOL_OUTPUT


def remove_unused_lang_config(
    project: Path,
    stack_id: str,
    remaining: tuple[str, ...],
    stacks: dict,
    backup: Callable[[Path, Path], Path],
) -> tuple[str, ...]:
    """Back up and delete unedited config of a language no remaining stack uses."""
    from cli._init_helpers import is_coding_os_source_tree

    if is_coding_os_source_tree(project):
        return ()
    language = stacks[stack_id].language if stack_id in stacks else ""
    if not language or any(
        stacks[other].language == language for other in remaining if other in stacks
    ):
        return ()
    lang_dir = TEMPLATES_DIR / "_base" / "lang" / language
    if not lang_dir.is_dir():
        return ()
    removed: list[str] = []
    for source in sorted(lang_dir.rglob("*")):
        rel = source.relative_to(lang_dir)
        if not source.is_file() or TOOL_OUTPUT.intersection(rel.parts):
            continue
        dest = project / rel
        if dest.is_file() and not dest.is_symlink() and dest.read_bytes() == source.read_bytes():
            backup(project, rel)
            dest.unlink()
            removed.append(str(rel))
    return tuple(removed)
