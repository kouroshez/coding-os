"""Boundary check delegate for `enforce-scaffold-boundary.sh`."""

from __future__ import annotations

import fnmatch
import os
import sys
from pathlib import Path

# The language of a source file. Only these can be a sibling service's own;
# config and data formats (json, yaml, xml, html, css, lock) belong to any stack.
LANGUAGES = {
    ".py": "python",
    ".go": "go",
    ".java": "java",
    ".cs": "csharp",
    ".rb": "ruby",
    ".ru": "ruby",
    ".php": "php",
    ".rs": "rust",
    ".dart": "dart",
    ".vue": "vue",
    ".svelte": "svelte",
    ".astro": "astro",
    **dict.fromkeys((".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx"), "javascript"),
}
_SERVICES = "src/services/"


def _under(rel_path: str, root: str) -> bool:
    root = root.rstrip("/")
    return rel_path == root or rel_path.startswith(root + "/")


def _matches(rel_path: str, pattern: str) -> bool:
    # fnmatch's `**/` needs one more folder; a glob's `**/` also means none.
    return fnmatch.fnmatch(rel_path, pattern) or fnmatch.fnmatch(
        rel_path, pattern.replace("/**/", "/")
    )


def _precise_enough(base: str, covering: list[int]) -> bool:
    # A stack's claim reaches no forbid more precise than its own base: `src/`
    # and `src/**/*.ts` never own `src/mobile/`.
    return all(length <= len(base.rstrip("/")) for length in covering)


def _claims(stack: dict, language: str) -> bool:
    return any(
        LANGUAGES.get(Path(pattern).suffix) == language
        for pattern in stack.get("file_patterns") or []
    )


def _resolve_owner(stacks: list, rel_path: str) -> dict | None:
    covering = [
        len(forbid.rstrip("/"))
        for stack in stacks
        for forbid in stack.get("forbids_writing_in") or []
        if _under(rel_path, forbid)
    ]
    # Longest matching pattern wins: when two stacks' roots nest (e.g. `src/**`
    # and `src/frontend/**/*.ts` both match), the more specific pattern is the
    # true owner, whatever the stacks' order in the boundary file.
    owner = None
    best_len = -1
    for stack in stacks:
        for pattern in stack.get("file_patterns") or []:
            if (
                _matches(rel_path, pattern)
                and _precise_enough(pattern.split("*", 1)[0], covering)
                and len(pattern) > best_len
            ):
                best_len = len(pattern)
                owner = stack
    return owner or _root_owner(stacks, rel_path, covering)


def _root_owner(stacks: list, rel_path: str, covering: list[int]) -> dict | None:
    # A file no pattern names (manage.py, go.mod, package.json) belongs to the
    # stack whose root holds it.
    holders = [
        (len(root.rstrip("/")), root, stack)
        for stack in stacks
        for root in stack.get("roots") or []
        if _under(rel_path, root) and _precise_enough(root, covering)
    ]
    if not holders:
        return None
    _, root, owner = max(holders, key=lambda holder: holder[0])
    language = LANGUAGES.get(Path(rel_path).suffix)
    if root.startswith(_SERVICES) and language and not _claims(owner, language):
        # A service keeps a sibling service's language out: rogue.go in fastapi.
        siblings = [
            stack
            for stack in stacks
            if stack is not owner
            and any(sibling_root.startswith(_SERVICES) for sibling_root in stack.get("roots") or [])
        ]
        if any(_claims(sibling, language) for sibling in siblings):
            return None
    return owner


def _project_forms(path: str, project_root: str, fold: bool) -> list[str]:
    # The name as written and the resolved file are both checked: a symlink
    # can lead either way across a forbid (Rule 5: /tmp vs /private/tmp).
    full = path if os.path.isabs(path) else os.path.join(project_root, path)
    pairs = [
        (os.path.normpath(project_root), os.path.normpath(full)),
        (os.path.realpath(project_root), os.path.realpath(full)),
    ]
    for target in (os.path.normpath(full), os.path.realpath(full)):
        checkout = _worktree_of(target, project_root, fold)
        if checkout:
            pairs.append((checkout, target))
    forms: list[str] = []
    for root, target in pairs:
        if fold:
            root, target = root.casefold(), target.casefold()
        relative = Path(os.path.relpath(target, root)).as_posix()
        if not _outside(relative) and relative not in forms:
            forms.append(relative)
    return forms


def _worktree_of(path: str, project_root: str, fold: bool) -> str | None:
    # A pr-mode worktree is the same project checked out elsewhere: its `.git`
    # file points into the main repository's `.git/worktrees/`.
    main_worktrees = os.path.join(os.path.realpath(project_root), ".git", "worktrees") + os.sep
    current = os.path.dirname(path)
    while True:
        marker = os.path.join(current, ".git")
        if os.path.isdir(marker):
            return None
        if os.path.isfile(marker):
            try:
                gitdir = Path(marker).read_text(encoding="utf-8").partition("gitdir:")[2].strip()
                gitdir = os.path.realpath(os.path.join(current, gitdir))
            except (OSError, ValueError):
                return None  # unreadable: the two base forms are still checked
            if fold:
                gitdir, main_worktrees = gitdir.casefold(), main_worktrees.casefold()
            return current if gitdir.startswith(main_worktrees) else None
        parent = os.path.dirname(current)
        if parent == current:
            return None
        current = parent


def _outside(rel_path: str) -> bool:
    return rel_path == ".." or rel_path.startswith("../")


def _case_insensitive(project_root: str) -> bool:
    root = os.path.realpath(project_root)
    try:
        return root.swapcase() != root and os.path.samefile(root, root.swapcase())
    except OSError:
        return False


def _folded(stacks: list) -> list:
    keys = ("roots", "file_patterns", "forbids_writing_in")
    return [
        {**stack, **{key: [str(item).casefold() for item in stack.get(key) or []] for key in keys}}
        for stack in stacks
    ]


def _violation(stacks: list, rel_path: str) -> dict | None:
    # A write is blocked only when no installed stack owns it and another
    # stack forbids its subtree.
    owning_stack = _resolve_owner(stacks, rel_path)
    if owning_stack is not None:
        return None
    return next(
        (
            stack
            for stack in stacks
            if any(_under(rel_path, forbid) for forbid in stack.get("forbids_writing_in") or [])
        ),
        None,
    )


def _skip(reason: str, detail: str) -> int:
    print(f"WARN: scaffold-boundary not enforced ({reason}): {detail}")
    return 0


def main() -> int:
    if len(sys.argv) < 4:
        return 0
    boundary_path = Path(sys.argv[1])
    fold = _case_insensitive(sys.argv[3])
    rel_paths = _project_forms(sys.argv[2], sys.argv[3], fold)
    if not rel_paths:
        return _skip("outside_project", f"{sys.argv[2]} is outside {sys.argv[3]}")

    try:
        import yaml
    except ImportError:
        return _skip("no_pyyaml", f"no PyYAML in {sys.executable}")

    try:
        data = yaml.safe_load(boundary_path.read_text(encoding="utf-8"))
    except OSError as exc:
        return _skip("unreadable", f"{boundary_path}: {exc}")
    except yaml.YAMLError as exc:
        return _skip("parse_error", f"{boundary_path} does not parse ({exc})")

    stacks = data.get("stacks") if isinstance(data, dict) else None
    if not stacks:
        return _skip("no_stacks", f"{boundary_path} lists no stacks")
    if fold:
        # A case-insensitive volume writes `src/Mobile/x.go` into `src/mobile/`.
        stacks = _folded(stacks)

    for rel_path in rel_paths:
        violator = _violation(stacks, rel_path)
        if violator is not None:
            print(
                f"BLOCKED: scaffold-boundary — '{rel_path}' is in a forbidden "
                f"subtree declared by stack '{violator.get('stack')}' "
                f"(forbids_writing_in: {violator.get('forbids_writing_in')}). "
                f"Edit allowed only by the stack that owns this root."
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
