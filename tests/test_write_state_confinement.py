"""write-state.sh writes markers under the agent dir only: agents run it without a prompt.

Spec: docs/engineering/state-files.md § State file format.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

HOOK = Path(__file__).resolve().parent.parent / "src" / "core" / "hooks" / "write-state.sh"


def _write(
    state: Path, target: str, value: str = "v", agent: str = "claude"
) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "COS_STATE_DIR": str(state), "COS_AGENT_DIR": str(state / agent)}
    env.pop("COS_PANEL_DIR", None)
    return subprocess.run(
        ["bash", str(HOOK), target, value], capture_output=True, text=True, env=env, timeout=20
    )


@pytest.fixture()
def state(tmp_path: Path) -> Path:
    root = tmp_path / "project" / ".coding-os"
    root.mkdir(parents=True)
    for name in ("coding-os.db", "hub-settings.json", "disabled-hook-scripts", ".last-verify.json"):
        (root / name).write_text("keep\n", encoding="utf-8")
    return root


@pytest.mark.parametrize(
    "target",
    [
        "{tmp}/outside.md",
        "../../x",
        "claude/../../x",
        "{state}/coding-os.db",
        "{state}/hub-settings.json",
        "{state}/disabled-hook-scripts",
        "{state}/.last-verify.json",
        "{state}/claude/.clear1-bypass-log",
        "{state}/claude/panels/p1/.native-reviews.jsonl",
        "{state}/claude/.dispatch-results",
        "{state}/claude/.board-cursor",
    ],
)
def test_anything_but_an_agent_marker_is_refused(state: Path, tmp_path: Path, target: str) -> None:
    (state / "claude" / "panels" / "p1").mkdir(parents=True)
    result = _write(state, target.format(tmp=tmp_path, state=state))

    assert result.returncode == 2, result.stderr
    assert not (tmp_path / "outside.md").exists()
    for name in ("coding-os.db", "hub-settings.json", "disabled-hook-scripts", ".last-verify.json"):
        assert (state / name).read_text(encoding="utf-8") == "keep\n"


@pytest.mark.parametrize("agent", [".", ".."])
def test_an_agent_dir_outside_the_state_root_is_refused(state: Path, agent: str) -> None:
    assert _write(state, f"{state}/.model", agent=agent).returncode == 2
    assert not (state / ".model").exists()


def test_a_multi_line_doc_anchor_is_written(state: Path) -> None:
    """docs-first-protocol writes one docs/ path per line."""
    assert _write(state, ".doc-anchor", "docs/a.md\ndocs/b.md").returncode == 0
    (anchor,) = (state / "claude").rglob(".doc-anchor")
    assert anchor.read_text().endswith("docs/a.md\ndocs/b.md\n")


def test_a_marker_is_written(state: Path) -> None:
    assert _write(state, ".model").returncode == 0
    assert (state / "claude" / ".model").read_text().endswith(" v\n")


def test_a_multi_line_value_on_any_other_marker_is_refused(state: Path) -> None:
    assert _write(state, ".model", "x\ny").returncode == 2
    assert not (state / "claude" / ".model").exists()


@pytest.mark.parametrize("gate", ["CLEAR 1 why", "CLEAR  1 why", "CLEAR\t1 why"])
def test_every_spelling_of_a_clear_1_gate_is_logged(state: Path, gate: str) -> None:
    assert _write(state, ".thinking_os-gate", gate).returncode == 0
    (log,) = (state / "claude").rglob(".clear1-bypass-log")
    assert log.read_text().endswith("\twhy\n")
