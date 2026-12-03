"""The scaffold-boundary hook blocks whatever python3 comes first on PATH.

Spec: docs/governance/scaffold-boundary-contract.md § Hook integration. A bare
python3 without PyYAML made the delegate return 0, so the hook blocked nothing.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

HOOK = (
    Path(__file__).resolve().parents[1] / "src" / "core" / "hooks" / "enforce-scaffold-boundary.sh"
)
BOUNDARY = """version: 1
stacks:
  - stack: nextjs
    roots: [src/frontend/]
    file_patterns: [src/frontend/**/*.ts]
    imports_from: [src/shared/]
    forbids_writing_in: [src/backend/]
"""


def test_an_unowned_forbidden_write_is_blocked_with_a_bare_python3_first(tmp_path: Path) -> None:
    project = tmp_path / "project"
    (project / ".coding-os").mkdir(parents=True)
    (project / ".coding-os" / "scaffold-boundary.yaml").write_text(BOUNDARY)
    stub_dir = tmp_path / "stub"
    stub_dir.mkdir()
    stub = stub_dir / "python3"
    stub.write_text("#!/bin/sh\nexit 0\n")
    stub.chmod(0o755)
    payload = {"tool_name": "Write", "tool_input": {"file_path": f"{project}/src/backend/x.go"}}
    env = {
        **os.environ,
        "PATH": f"{stub_dir}{os.pathsep}{os.environ['PATH']}",
        "COS_PROJECT_ROOT": str(project),
        "COS_STATE_DIR": str(project / ".coding-os"),
    }
    result = subprocess.run(
        ["bash", str(HOOK)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        cwd=project,
        timeout=30,
    )
    assert result.returncode == 2, result.stdout + result.stderr
