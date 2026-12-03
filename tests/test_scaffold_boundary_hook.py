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
        [
            sys.executable,
            *python_flags,
            str(DELEGATE),
            str(boundary),
            rel_path,
            str(boundary.parent.parent),
        ],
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
    (("typescript-plain",), "src/mobile/App.ts", 2),
    (("typescript-plain", "django"), "src/frontend/x.ts", 2),
    # Two backends: each service keeps the other's language out.
    (("fastapi", "go-fiber"), "src/services/go-fiber/go.mod", 0),
    (("fastapi", "go-fiber"), "src/services/fastapi/pyproject.toml", 0),
    (("fastapi", "go-fiber"), "src/services/fastapi/rogue.go", 2),
    (("fastapi", "go-fiber"), "src/services/go-fiber/handler.py", 2),
    # JS and TS are one language, so a TS service keeps its own JS config.
    (("typescript-plain", "nextjs"), "src/services/typescript-plain/eslint.config.js", 0),
]


@pytest.mark.parametrize(("stacks", "rel_path", "expected"), CASES)
def test_ownership(tmp_path: Path, stacks: tuple[str, ...], rel_path: str, expected: int) -> None:
    result = _verdict(_boundary(tmp_path, *stacks), rel_path)
    assert result.returncode == expected, result.stdout
    assert "not enforced" not in result.stdout  # allowed, not merely unchecked


def test_a_python_without_pyyaml_skips_with_a_reason(tmp_path: Path) -> None:
    result = _verdict(_boundary(tmp_path, "django", "nextjs"), "src/mobile/x.go", "-S")
    assert result.returncode == 0 and "(no_pyyaml)" in result.stdout


def _run_hook(
    project: Path,
    file_path: str,
    stub_dir: Path,
    *,
    cwd: Path | None = None,
    python: Path | None = None,
    hook: Path = HOOKS / "enforce-scaffold-boundary.sh",
) -> subprocess.CompletedProcess[str]:
    payload = {"tool_name": "Write", "tool_input": {"file_path": file_path}}
    env = {
        **os.environ,
        "PATH": f"{stub_dir}{os.pathsep}{os.environ['PATH']}",
        "COS_STATE_DIR": str(project / ".coding-os"),
        "COS_HOOK_LOG": str(project / ".coding-os" / ".hooks.log"),
    }
    env.pop("COS_PROJECT_ROOT", None)
    env.pop("COS_PYTHON", None)
    if python is not None:
        env["COS_PYTHON"] = str(python)
    return subprocess.run(
        ["bash", str(hook)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        cwd=cwd or project,
        timeout=30,
    )


def _hooks_log(project: Path) -> str:
    return (project / ".coding-os" / ".hooks.log").read_text()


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
    result = _run_hook(project, f"{project}/src/mobile/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_an_unreadable_boundary_reaches_the_hooks_log(tmp_path: Path, bare_python3: Path) -> None:
    project = tmp_path / "project"
    (project / ".coding-os").mkdir(parents=True)
    (project / ".coding-os" / "scaffold-boundary.yaml").write_text("stacks: [unclosed\n")
    result = _run_hook(project, f"{project}/src/backend/x.go", bare_python3)
    assert result.returncode == 0 and "not enforced" in result.stderr
    log = _hooks_log(project)
    assert "enforce-scaffold-boundary" in log and "reason=parse_error" in log


def _case_insensitive(path: Path) -> bool:
    swapped = Path(str(path.resolve()).swapcase())
    return swapped.exists() and swapped.samefile(path)


@pytest.mark.parametrize(
    "spelling",
    [
        "{project}//src/mobile/x.go",
        "{project}/../project/src/mobile/x.go",
        "{project}/src/Mobile/x.go",
        "{project}/SRC/mobile/x.go",
    ],
)
def test_another_spelling_of_the_path_is_still_checked(
    tmp_path: Path, bare_python3: Path, spelling: str
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    if spelling.lower() != spelling and not _case_insensitive(project):
        pytest.skip("another letter case is another folder on this volume")
    result = _run_hook(project, spelling.format(project=project), bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_a_folder_differing_only_in_case_opens_no_door(tmp_path: Path, bare_python3: Path) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    (project / "src" / "MOBILE").mkdir(parents=True)
    result = _run_hook(project, f"{project}/src/mobile/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_a_shell_inside_a_service_checks_against_the_project(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "fastapi", "go-fiber").parent.parent
    service = project / "src" / "services" / "fastapi"
    service.mkdir(parents=True)
    for rel_path in ("src/services/fastapi/rogue.go", "src/mobile/x.go"):
        result = _run_hook(project, f"{project}/{rel_path}", bare_python3, cwd=service)
        assert result.returncode == 2, rel_path + result.stdout + result.stderr


def test_a_relative_path_is_relative_to_the_agents_folder(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "fastapi", "go-fiber").parent.parent
    service = project / "src" / "services" / "fastapi"
    service.mkdir(parents=True)
    result = _run_hook(project, "rogue.go", bare_python3, cwd=service)
    assert result.returncode == 2, result.stdout + result.stderr


def test_a_project_that_links_the_hook_still_runs_its_check(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    linked = tmp_path / "agent-hooks"
    linked.mkdir()
    for name in ("enforce-scaffold-boundary.sh", "cos-env.sh"):
        (linked / name).symlink_to(HOOKS / name)
    hook = linked / "enforce-scaffold-boundary.sh"
    result = _run_hook(project, f"{project}/src/mobile/x.go", bare_python3, hook=hook)
    assert result.returncode == 2, result.stdout + result.stderr


def test_a_forbidden_folder_linked_elsewhere_is_still_checked(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    elsewhere = tmp_path / "mobile-app"
    elsewhere.mkdir()
    (project / "src").mkdir()
    (project / "src" / "mobile").symlink_to(elsewhere)
    result = _run_hook(project, f"{project}/src/mobile/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_an_owned_folder_linked_into_a_forbidden_one_is_checked(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    (project / "src" / "mobile").mkdir(parents=True)
    (project / "src" / "frontend").mkdir()
    (project / "src" / "frontend" / "native").symlink_to(project / "src" / "mobile")
    result = _run_hook(project, f"{project}/src/frontend/native/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_a_pr_worktree_of_the_project_is_checked(tmp_path: Path, bare_python3: Path) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    (project / ".git" / "worktrees" / "task").mkdir(parents=True)
    worktree = tmp_path / "worktrees" / "task"
    worktree.mkdir(parents=True)
    (worktree / ".git").write_text(f"gitdir: {project}/.git/worktrees/task\n")
    result = _run_hook(project, f"{worktree}/src/mobile/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr
    assert _run_hook(project, f"{worktree}/src/backend/x.py", bare_python3).returncode == 0


def test_a_worktree_folder_linked_elsewhere_is_still_checked(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    (project / ".git" / "worktrees" / "task").mkdir(parents=True)
    worktree = tmp_path / "worktrees" / "task"
    (worktree / "src").mkdir(parents=True)
    (worktree / ".git").write_text(f"gitdir: {project}/.git/worktrees/task\n")
    elsewhere = tmp_path / "mobile-app"
    elsewhere.mkdir()
    (worktree / "src" / "mobile").symlink_to(elsewhere)
    result = _run_hook(project, f"{worktree}/src/mobile/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_an_unreadable_git_file_does_not_open_the_folder(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    (project / "src" / "mobile").mkdir(parents=True)
    (project / "src" / "mobile" / ".git").write_bytes(b"\xff\x00")
    result = _run_hook(project, f"{project}/src/mobile/x.go", bare_python3)
    assert result.returncode == 2, result.stdout + result.stderr


def test_case_folding_reaches_paths_and_boundaries() -> None:
    delegate = _load_delegate()
    stacks = delegate._folded([{"stack": "x", "forbids_writing_in": ["src/Mobile/"]}])
    assert stacks[0]["forbids_writing_in"] == ["src/mobile/"]
    forms = delegate._project_forms("/P/Project/SRC/a.go", "/P/Project", True)
    assert "src/a.go" in forms


def test_a_write_outside_the_project_reaches_the_hooks_log(
    tmp_path: Path, bare_python3: Path
) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    result = _run_hook(project, f"{tmp_path}/notes.md", bare_python3)
    assert result.returncode == 0
    assert "reason=outside_project" in _hooks_log(project)


def test_every_claimed_extension_is_a_language_or_a_data_format() -> None:
    import yaml

    from_delegate = _load_delegate()
    data_formats = {
        ".csproj",
        ".css",
        ".html",
        ".json",
        ".properties",
        ".xml",
        ".yaml",
        ".yml",
    }
    templates = Path(__file__).resolve().parents[1] / "src" / "templates"
    unknown = (
        {
            Path(pattern).suffix
            for boundary in templates.glob("*/scaffold-boundary.yaml")
            if boundary.parent.name != "meta"
            for pattern in yaml.safe_load(boundary.read_text()).get("file_patterns") or []
            if "*." in pattern
        }
        - set(from_delegate.LANGUAGES)
        - data_formats
    )
    assert not unknown, f"classify these as a language or a data format: {sorted(unknown)}"


def _load_delegate():
    import importlib.util

    spec = importlib.util.spec_from_file_location("_boundary_delegate", DELEGATE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_a_python_without_pyyaml_reaches_the_hooks_log(tmp_path: Path, bare_python3: Path) -> None:
    project = _boundary(tmp_path, "django", "nextjs").parent.parent
    no_site = tmp_path / "python-no-site"
    no_site.write_text(f'#!/bin/sh\nexec "{sys.executable}" -S "$@"\n')
    no_site.chmod(0o755)
    result = _run_hook(project, f"{project}/src/mobile/x.go", bare_python3, python=no_site)
    assert result.returncode == 0
    assert "reason=no_pyyaml" in _hooks_log(project)


def test_the_delegate_names_the_folder_services_are_moved_to(tmp_path: Path) -> None:
    import yaml

    boundary = yaml.safe_load(_boundary(tmp_path, "fastapi", "go-fiber").read_text())
    roots = [root for stack in boundary["stacks"] for root in stack.get("roots") or []]
    assert roots and all(root.startswith(_load_delegate()._SERVICES) for root in roots)
