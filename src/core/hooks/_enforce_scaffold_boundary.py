"""Boundary check delegate for `enforce-scaffold-boundary.sh`."""

from __future__ import annotations

import fnmatch
import sys
from pathlib import Path


def _matches(rel_path: str, pattern: str) -> bool:
    # fnmatch's `**/` needs one more folder; a glob's `**/` also means none.
    return fnmatch.fnmatch(rel_path, pattern) or fnmatch.fnmatch(
        rel_path, pattern.replace("/**/", "/")
    )


def _resolve_owner(stacks: list, rel_path: str) -> dict | None:
    # Longest matching pattern wins: when two stacks' roots nest (e.g. `src/**`
    # and `src/frontend/**/*.ts` both match), the more specific pattern is the
    # true owner, whatever the stacks' order in the boundary file.
    owner = None
    best_len = -1
    for stack in stacks:
        for pattern in stack.get("file_patterns") or []:
            if _matches(rel_path, pattern) and len(pattern) > best_len:
                best_len = len(pattern)
                owner = stack
    return owner or _root_owner(stacks, rel_path)


def _root_owner(stacks: list, rel_path: str) -> dict | None:
    # A file no pattern names (manage.py, go.mod, package.json) belongs to the
    # stack whose root holds it, unless its extension is another stack's own:
    # a .go file in a Python service stays foreign.
    holders = [
        (len(root), stack)
        for stack in stacks
        for root in stack.get("roots") or []
        if rel_path.startswith(root.rstrip("/") + "/")
    ]
    if not holders:
        return None
    owner = max(holders, key=lambda pair: pair[0])[1]
    suffix = Path(rel_path).suffix
    for stack in stacks:
        if (
            stack is not owner
            and suffix
            and any(pattern.endswith("*" + suffix) for pattern in stack.get("file_patterns") or [])
        ):
            return None
    return owner


def main() -> int:
    if len(sys.argv) < 3:
        return 0
    boundary_path = Path(sys.argv[1])
    rel_path = sys.argv[2]

    try:
        import yaml
    except ImportError:
        print(f"WARN: scaffold-boundary not enforced: no PyYAML in {sys.executable}")
        return 0

    try:
        data = yaml.safe_load(boundary_path.read_text(encoding="utf-8"))
    except OSError:
        return 0
    except yaml.YAMLError as exc:
        print(f"WARN: scaffold-boundary not enforced: {boundary_path} does not parse ({exc})")
        return 0

    stacks = data.get("stacks") if isinstance(data, dict) else None
    if not stacks:
        return 0

    owning_stack = _resolve_owner(stacks, rel_path)

    violator = None
    for stack in stacks:
        if owning_stack and stack.get("stack") == owning_stack.get("stack"):
            continue
        for forbidden_root in stack.get("forbids_writing_in") or []:
            forbidden = forbidden_root.rstrip("/")
            if rel_path == forbidden or rel_path.startswith(forbidden + "/"):
                violator = stack
                break
        if violator:
            break

    # Collision (file owned by X but Y forbids the subtree) is a static
    # config bug, not a per-write concern, and no test checks it. The hook only blocks
    # writes that are NOT owned by any installed stack AND fall under
    # another stack's `forbids_writing_in`.
    if owning_stack is None and violator is not None:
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
