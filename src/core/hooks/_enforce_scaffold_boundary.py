"""Boundary check delegate for `enforce-scaffold-boundary.sh`."""

from __future__ import annotations

import fnmatch
import posixpath
import sys
from pathlib import Path

# Programming-language files: the only kind a sibling service can claim. Config
# and data formats (json, yaml, toml, xml, html, css, lock) belong to any stack.
_SOURCE_SUFFIXES = frozenset(
    {".py", ".go", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".rb", ".php", ".java"}
    | {".kt", ".kts", ".scala", ".cs", ".rs", ".dart", ".swift", ".vue", ".svelte", ".astro"}
)
_SERVICES = "src/services/"


def _under(rel_path: str, root: str) -> bool:
    root = root.rstrip("/")
    return rel_path == root or rel_path.startswith(root + "/")


def _matches(rel_path: str, pattern: str) -> bool:
    # fnmatch's `**/` needs one more folder; a glob's `**/` also means none.
    candidates = {pattern, pattern.replace("/**/", "/")}
    if pattern.startswith("**/"):
        candidates.add(pattern[3:])
    return any(fnmatch.fnmatch(rel_path, candidate) for candidate in candidates)


def _claims(stack: dict, suffix: str) -> bool:
    return any(pattern.endswith("*" + suffix) for pattern in stack.get("file_patterns") or [])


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
    # stack whose root holds it, unless a forbid covers it more precisely than
    # that root: `src/` never owns `src/mobile/`.
    covering = [
        len(forbid.rstrip("/"))
        for stack in stacks
        for forbid in stack.get("forbids_writing_in") or []
        if _under(rel_path, forbid)
    ]
    holders = [
        (len(root.rstrip("/")), root, stack)
        for stack in stacks
        for root in stack.get("roots") or []
        if _under(rel_path, root) and all(length <= len(root.rstrip("/")) for length in covering)
    ]
    if not holders:
        return None
    _, root, owner = max(holders, key=lambda holder: holder[0])
    suffix = Path(rel_path).suffix
    if root.startswith(_SERVICES) and suffix in _SOURCE_SUFFIXES and not _claims(owner, suffix):
        # A service keeps a sibling service's language out: rogue.go in fastapi.
        siblings = [
            stack
            for stack in stacks
            if stack is not owner
            and any(sibling_root.startswith(_SERVICES) for sibling_root in stack.get("roots") or [])
        ]
        if any(_claims(sibling, suffix) for sibling in siblings):
            return None
    return owner


def _skip(reason: str, detail: str) -> int:
    print(f"WARN: scaffold-boundary not enforced ({reason}): {detail}")
    return 0


def main() -> int:
    if len(sys.argv) < 3:
        return 0
    boundary_path = Path(sys.argv[1])
    rel_path = posixpath.normpath(sys.argv[2])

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

    owning_stack = _resolve_owner(stacks, rel_path)

    violator = None
    for stack in stacks:
        if owning_stack and stack.get("stack") == owning_stack.get("stack"):
            continue
        if any(_under(rel_path, forbid) for forbid in stack.get("forbids_writing_in") or []):
            violator = stack
            break

    # A write is blocked only when no installed stack owns it and another
    # stack forbids its subtree.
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
