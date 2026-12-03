"""The scaffold-boundary hook blocks only writes no installed stack owns.

Spec: docs/governance/scaffold-boundary-contract.md § file_patterns, § Hook integration.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
HOOKS = REPO / "src" / "core" / "hooks"
TEMPLATES = REPO / "src" / "templates"


def _stack(stack_id: str, root: str | None = None) -> dict:
    data = yaml.safe_load((TEMPLATES / stack_id / "scaffold-boundary.yaml").read_text())
    entry = {key: data.get(key) or [] for key in ("roots", "file_patterns", "forbids_writing_in")}
    if root:  # the relocation cos init applies to two backends
        declared = entry["roots"][0].rstrip("/")
        entry = {
            key: [value.replace(declared, root, 1) for value in values]
            for key, values in entry.items()
        }
    return {"stack": stack_id, **entry}


def _boundary(tmp_path: Path, *stacks: dict) -> Path:
    walls = {s["stack"]: s["roots"][0] for s in stacks if s["roots"][0].startswith("src/services/")}
    for stack in stacks:
        stack["forbids_writing_in"] += [r for sid, r in walls.items() if sid != stack["stack"]]
    path = tmp_path / ".coding-os" / "scaffold-boundary.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({"version": 1, "stacks": list(stacks)}))
    return path


def _verdict(boundary: Path, rel_path: str) -> int:
    delegate = HOOKS / "_enforce_scaffold_boundary.py"
    return subprocess.run(
        [sys.executable, str(delegate), str(boundary), rel_path, str(boundary.parent.parent)],
        capture_output=True,
        timeout=10,
    ).returncode


@pytest.mark.parametrize(
    ("rel_path", "expected"),
    [
        ("src/backend/manage.py", 0),
        ("src/backend/pyproject.toml", 0),
        ("src/backend/apps/shop/models.py", 0),
        ("src/frontend/package.json", 0),
        ("src/frontend/app/page.tsx", 0),
        ("src/frontend/scripts/seed.py", 2),
        ("src/backend/web/app.tsx", 2),
    ],
)
def test_django_and_nextjs_own_their_roots(tmp_path: Path, rel_path: str, expected: int) -> None:
    boundary = _boundary(tmp_path, _stack("django"), _stack("nextjs"))
    assert _verdict(boundary, rel_path) == expected


@pytest.mark.parametrize(
    ("rel_path", "expected"),
    [
        ("src/services/go-fiber/go.mod", 0),
        ("src/services/go-fiber/main.go", 0),
        ("src/services/fastapi/pyproject.toml", 0),
        ("src/services/fastapi/rogue.go", 2),
        ("src/services/go-fiber/handler.py", 2),
    ],
)
def test_two_backends_own_their_services(tmp_path: Path, rel_path: str, expected: int) -> None:
    boundary = _boundary(
        tmp_path,
        _stack("fastapi", "src/services/fastapi"),
        _stack("go-fiber", "src/services/go-fiber"),
    )
    assert _verdict(boundary, rel_path) == expected


def _run_hook(project: Path, rel_path: str, path_prefix: Path) -> subprocess.CompletedProcess[str]:
    payload = {"tool_name": "Write", "tool_input": {"file_path": f"{project}/{rel_path}"}}
    env = {
        **os.environ,
        "PATH": f"{path_prefix}{os.pathsep}{os.environ['PATH']}",
        "COS_PROJECT_ROOT": str(project),
        "COS_STATE_DIR": str(project / ".coding-os"),
    }
    return subprocess.run(
        ["bash", str(HOOKS / "enforce-scaffold-boundary.sh")],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        cwd=project,
        timeout=30,
    )


def _bare_python3(tmp_path: Path) -> Path:
    stub_dir = tmp_path / "stub"
    stub_dir.mkdir()
    stub = stub_dir / "python3"
    stub.write_text("#!/bin/sh\nexit 0\n")
    stub.chmod(0o755)
    return stub_dir


def test_the_hook_blocks_with_a_bare_python3_first_on_path(tmp_path: Path) -> None:
    project = tmp_path / "project"
    _boundary(project, _stack("django"), _stack("nextjs"))
    result = _run_hook(project, "src/backend/web/app.tsx", _bare_python3(tmp_path))
    assert result.returncode == 2, result.stdout + result.stderr


def test_an_unreadable_boundary_is_a_visible_skip(tmp_path: Path) -> None:
    project = tmp_path / "project"
    (project / ".coding-os").mkdir(parents=True)
    (project / ".coding-os" / "scaffold-boundary.yaml").write_text("stacks: [unclosed\n")
    result = _run_hook(project, "src/backend/x.go", _bare_python3(tmp_path))
    assert result.returncode == 0 and "not enforced" in result.stderr
