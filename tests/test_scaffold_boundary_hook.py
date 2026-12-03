"""The scaffold-boundary hook blocks only writes no installed stack owns.

Spec: docs/governance/scaffold-boundary-contract.md § file_patterns, § Hook integration.
The boundary files come from the aggregator `cos init` runs, never built by hand.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from cli._init_boundaries import _aggregate_scaffold_boundaries

HOOKS = Path(__file__).resolve().parents[1] / "src" / "core" / "hooks"
DELEGATE = HOOKS / "_enforce_scaffold_boundary.py"


def _boundary(tmp_path: Path, *stacks: str) -> Path:
    project = tmp_path / "project"
    (project / ".coding-os").mkdir(parents=True, exist_ok=True)
    _aggregate_scaffold_boundaries(project, project / ".coding-os", list(stacks))
    return project / ".coding-os" / "scaffold-boundary.yaml"


def _verdict(boundary: Path, rel_path: str, *python_flags: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *python_flags, str(DELEGATE), str(boundary), rel_path],
        capture_output=True,
        text=True,
        timeout=10,
    )


CASES = [
    # A stack owns its root's files, its own source and its config alike.
    (("django", "nextjs"), "src/backend/manage.py", 0),
    (("django", "nextjs"), "src/backend/pyproject.toml", 0),
    (("django", "nextjs"), "src/backend/static/app.js", 0),
    (("django", "nextjs"), "src/frontend/package.json", 0),
    (("django", "nextjs"), "src/frontend/app/page.tsx", 0),
    (("nextjs", "node-express"), "src/frontend/package.json", 0),
    (("nextjs", "node-express"), "src/frontend/tsconfig.json", 0),
    (("nextjs", "flutter"), "src/frontend/pnpm-lock.yaml", 0),
    # A forbidden subtree no installed stack owns stays closed.
    (("django", "nextjs"), "src/mobile/App.swift", 2),
    (("django", "nextjs"), "src/frontend/../mobile/x.go", 2),
    (("typescript-plain",), "src/mobile/App.swift", 2),
    (("typescript-plain", "django"), "src/frontend/x.vue", 2),
    # Two backends: each service keeps the other's language out.
    (("fastapi", "go-fiber"), "src/services/go-fiber/go.mod", 0),
    (("fastapi", "go-fiber"), "src/services/fastapi/pyproject.toml", 0),
    (("fastapi", "go-fiber"), "src/services/fastapi/rogue.go", 2),
    (("fastapi", "go-fiber"), "src/services/go-fiber/handler.py", 2),
]


@pytest.mark.parametrize(("stacks", "rel_path", "expected"), CASES)
def test_ownership(tmp_path: Path, stacks: tuple[str, ...], rel_path: str, expected: int) -> None:
    result = _verdict(_boundary(tmp_path, *stacks), rel_path)
    assert result.returncode == expected, result.stdout


def test_a_python_without_pyyaml_skips_with_a_reason(tmp_path: Path) -> None:
    result = _verdict(_boundary(tmp_path, "django", "nextjs"), "src/mobile/x.go", "-S")
    assert result.returncode == 0 and "(no_pyyaml)" in result.stdout


def _run_hook(project: Path, rel_path: str, stub_dir: Path) -> subprocess.CompletedProcess[str]:
    payload = {"tool_name": "Write", "tool_input": {"file_path": f"{project}/{rel_path}"}}
    env = {
        **os.environ,
        "PATH": f"{stub_dir}{os.pathsep}{os.environ['PATH']}",
        "COS_PROJECT_ROOT": str(project),
        "COS_STATE_DIR": str(project / ".coding-os"),
        "COS_HOOK_LOG": str(project / ".coding-os" / ".hooks.log"),
    }
    env.pop("COS_PYTHON", None)
    return subprocess.run(
        ["bash", str(HOOKS / "enforce-scaffold-boundary.sh")],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        cwd=project,
        timeout=30,
    )


@pytest.fixture
def bare_python3(tmp_path: Path) -> Path:
    stub_dir = tmp_path / "stub"
    stub_dir.mkdir()
    stub = stub_dir / "python3"
    stub.write_text("#!/bin/sh\nexit 0\n")
    stub.chmod(0o755)
    return stub_dir


def test_the_hook_blocks_with_a_bare_python3_first_on_path(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    result = _run_hook(project, "src/mobile/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_an_unreadable_boundary_reaches_the_hooks_log(tmp_path: Path, bare_python3: Path) -> None:
    project = tmp_path / "project"
    (project / ".coding-os").mkdir(parents=True)
    (project / ".coding-os" / "scaffold-boundary.yaml").write_text("stacks: [unclosed\n")
    result = _run_hook(project, "src/backend/x.go", bare_python3)
    assert result.returncode == 0 and "not enforced" in result.stderr
    log = (project / ".coding-os" / ".hooks.log").read_text()
    assert "enforce-scaffold-boundary" in log and "reason=parse_error" in log
