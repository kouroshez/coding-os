"""A stack rule the project edited, and that differs from its template, is reported.

An untouched managed copy and a link follow their template on `cos update`, so
they are skipped; only a rule the project owns can drift unseen.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from cli._doctor_shared import SEV_PASS, SEV_WARN, DoctorReport
from cli._doctor_stacks import _check_stack_rules_fresh
from cli._managed_manifest import _digest

STACK = "meta"
RULE_SOURCE = Path(__file__).resolve().parents[1] / "src" / "templates" / STACK / "rules"


def _report(project: Path, *, agent: str | None = "claude", templates: list[str] | None = None):
    return DoctorReport(
        project_dir=str(project),
        agent=agent,
        templates=[STACK] if templates is None else templates,
    )


def _install(project: Path, source: Path, *, body: str | None = None) -> Path:
    rules_dir = project / ".claude" / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)
    installed = rules_dir / f"{STACK}-{source.name}"
    installed.write_text(
        source.read_text(encoding="utf-8") if body is None else body, encoding="utf-8"
    )
    return installed


@pytest.fixture
def rule_source() -> Path:
    sources = sorted(RULE_SOURCE.glob("*.md"))
    if not sources:
        pytest.skip(f"no stack rules under {RULE_SOURCE}")
    return sources[0]


def test_faithful_copy_passes(tmp_path: Path, rule_source: Path) -> None:
    _install(tmp_path, rule_source)
    report = _report(tmp_path)
    _check_stack_rules_fresh(tmp_path, report)
    assert report.checks[-1].severity == SEV_PASS


def test_drifted_copy_warns_and_names_the_file(tmp_path: Path, rule_source: Path) -> None:
    installed = _install(
        tmp_path, rule_source, body=rule_source.read_text(encoding="utf-8") + "\ndrift\n"
    )
    report = _report(tmp_path)
    _check_stack_rules_fresh(tmp_path, report)

    check = report.checks[-1]
    assert check.severity == SEV_WARN, "drift must not pass silently"
    assert installed.name in check.message
    assert check.details["drifted"] == [installed.name]


def test_drift_warns_rather_than_fails(tmp_path: Path, rule_source: Path) -> None:
    """Ownership stays with the user — the check surfaces, it does not veto."""
    _install(tmp_path, rule_source, body="deliberately customised\n")
    report = _report(tmp_path)
    _check_stack_rules_fresh(tmp_path, report)
    assert report.exit_code(strict=False) == 0


def test_no_stacks_is_a_stated_skip(tmp_path: Path) -> None:
    report = _report(tmp_path, templates=[])
    _check_stack_rules_fresh(tmp_path, report)
    assert report.checks[-1].severity == SEV_PASS
    assert "skipped" in report.checks[-1].message


def test_no_agent_is_a_stated_skip(tmp_path: Path) -> None:
    report = _report(tmp_path, agent=None)
    _check_stack_rules_fresh(tmp_path, report)
    assert report.checks[-1].severity == SEV_PASS
    assert "skipped" in report.checks[-1].message


def test_uninstalled_rule_is_not_drift(tmp_path: Path) -> None:
    """A stack rule the project never installed is absent, not divergent."""
    (tmp_path / ".claude" / "rules").mkdir(parents=True)
    report = _report(tmp_path)
    _check_stack_rules_fresh(tmp_path, report)
    assert report.checks[-1].severity == SEV_PASS


def test_an_untouched_managed_copy_is_left_to_cos_update(tmp_path: Path, rule_source: Path) -> None:
    installed = _install(tmp_path, rule_source, body="an older template text\n")
    rel = installed.relative_to(tmp_path).as_posix()
    entry = {"kind": "copy", "source": f"templates/{STACK}/rules/{rule_source.name}"}
    (tmp_path / ".coding-os").mkdir()
    (tmp_path / ".coding-os" / "managed-files.json").write_text(
        json.dumps({"version": 1, "entries": {rel: {**entry, "sha256": _digest(installed)}}}),
        encoding="utf-8",
    )
    report = _report(tmp_path)
    _check_stack_rules_fresh(tmp_path, report)
    assert report.checks[-1].severity == SEV_PASS


def test_a_linked_rule_is_not_drift(tmp_path: Path, rule_source: Path) -> None:
    rules_dir = tmp_path / ".claude" / "rules"
    rules_dir.mkdir(parents=True)
    (rules_dir / f"{STACK}-{rule_source.name}").symlink_to(rule_source)
    report = _report(tmp_path)
    _check_stack_rules_fresh(tmp_path, report)
    assert report.checks[-1].severity == SEV_PASS
