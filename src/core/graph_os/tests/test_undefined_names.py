"""A name the code uses but never defines or imports is reported per file and line, in every language."""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

import pytest

from graph_os.extractors._undefined_names import script_undefined
from graph_os.extractors._undefined_python import python_undefined
from graph_os.tree_sitter_overlay import parse

PYTHON = """from __future__ import annotations

import json

COUNTER = 0


def bump(path: Path) -> int:
    global COUNTER
    COUNTER += 1
    helper = json.dumps
    return len(helper(slugify(str(path))))


def configure():
    global SETTINGS
    SETTINGS = {}
"""

SCRIPT = """import { useMemo } from "react";
import type { Props } from "./types";

export function Card({ title, onPress }: Props) {
  const [open, setOpen] = useState(false);
  const label = useMemo(() => formatTitle(title), [title]);
  const timer = setTimeout(() => setOpen(true), 10);
  return (
    <View>
      <Header.Title text={label} />
      <div onClick={onPress} />
    </View>
  );
}

function formatTitle(value: string) {
  return new Intl.NumberFormat().format(Number(value)) + new Formatter().run();
}
"""


def _names(found: list[list]) -> set[str]:
    return {name for name, _ in found}


def test_python_reports_unbound_reads_and_annotation_only_names():
    found = python_undefined(PYTHON, ast.parse(PYTHON))

    assert _names(found) == {"Path", "slugify"}
    assert dict(map(tuple, found))["slugify"] == 12


def test_python_knows_the_names_3_14_binds_implicitly():
    from graph_os.extractors._undefined_python import _PYTHON_KNOWN

    assert "__conditional_annotations__" in _PYTHON_KNOWN


@pytest.mark.skipif(
    sys.version_info < (3, 14), reason="3.14 binds the name; older symtables do not"
)
def test_python_does_not_report_its_own_implicit_names():
    source = "import sys\n\nif sys.platform:\n    flag: int = 1\n\nclass C:\n    if True:\n        size: int = 2\n"
    assert python_undefined(source, ast.parse(source)) == []


def test_python_skips_a_file_with_a_star_import():
    source = "from os.path import *\n\nprint(join('a', 'b'))\n"
    assert python_undefined(source, ast.parse(source)) == []


def test_scripts_report_calls_constructors_and_components_never_bound():
    pytest.importorskip("tree_sitter_typescript")
    found = script_undefined(parse("tsx", SCRIPT).root)

    assert _names(found) == {"useState", "View", "Header", "Formatter"}


FILES = {
    "go.mod": "module example.com/shop\n\ngo 1.22\n",
    "app/tasks.py": "def run():\n    return schedule(1)\n",
    "web/Card.tsx": SCRIPT,
    "svc/util.go": "package svc\n\nfunc Format(v int) int { return v }\n",
    "svc/use.go": ("package svc\n\nfunc Use() int {\n\treturn Format(1) + Missing(2)\n}\n"),
}


@pytest.fixture()
def call(tmp_path: Path, monkeypatch):
    pytest.importorskip("tree_sitter_go")
    from database import init_db  # type: ignore

    from graph_os.backends.sqlite_backend import SqliteBackend
    from graph_os.tools import graph
    from graph_os.tools.reindex_dispatch import dispatch

    (tmp_path / ".coding-os").mkdir()
    for relative, text in FILES.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    db = str(tmp_path / "graph.db")
    for relative in FILES:
        dispatch(tmp_path / relative, project_root=tmp_path, db_path=db, include_docs=False)
    test_backend = SqliteBackend(conn=init_db(db))
    test_backend.link_cross_file()
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: test_backend)

    def invoke(name: str, **kwargs):
        envelope = getattr(graph, name)(**kwargs)
        return json.loads(envelope) if isinstance(envelope, str) else envelope

    return invoke


def test_the_tool_lists_every_language_and_detect_changes_names_the_edited_file(call):
    listed = {
        (item["file"], item["name"], item["lang"])
        for item in call("cos_graph_undefined")["data"]["undefined"]
    }
    changed = call("cos_graph_detect_changes", files=["svc/use.go"])["data"]["undefined_names"]

    assert {
        ("app/tasks.py", "schedule", "py"),
        ("web/Card.tsx", "useState", "tsx"),
        ("svc/use.go", "Missing", "go"),
    } <= listed
    assert not any(
        item["name"] == "Format" for item in call("cos_graph_undefined")["data"]["undefined"]
    )
    assert [(item["name"], item["line"]) for item in changed] == [("Missing", 4)]


def test_a_python_import_of_a_name_its_module_does_not_define_is_reported(tmp_path, monkeypatch):
    from database import init_db  # type: ignore

    from graph_os.backends.sqlite_backend import SqliteBackend
    from graph_os.tools import graph
    from graph_os.tools.reindex_dispatch import dispatch

    files = {
        "app/__init__.py": "",
        "app/deps.py": "from .base import shared\n\n\ndef get_db():\n    return 1\n",
        "app/base.py": "def shared():\n    return 1\n",
        "app/dynamic.py": "def __getattr__(name):\n    return name\n",
        "app/starred.py": "from .base import *\n",
        "app/api.py": (
            "from app.deps import get_db, removed_fn, shared\n"
            "from app import deps\n"
            "from app.dynamic import anything\n"
            "from app.starred import whatever\n"
            "from requests import get\n"
        ),
    }
    (tmp_path / ".coding-os").mkdir()
    for relative, text in files.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    db = str(tmp_path / "graph.db")
    for relative in files:
        dispatch(tmp_path / relative, project_root=tmp_path, db_path=db, include_docs=False)
    test_backend = SqliteBackend(conn=init_db(db))
    test_backend.link_cross_file()
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: test_backend)

    envelope = graph.cos_graph_undefined()
    found = json.loads(envelope)["data"]["undefined"] if isinstance(envelope, str) else envelope
    broken = {(item["name"], item["reason"]) for item in found if item["file"] == "app/api.py"}

    assert broken == {("removed_fn", "not_exported")}


def test_a_go_call_into_a_package_never_imported_is_reported(tmp_path, monkeypatch):
    pytest.importorskip("tree_sitter_go")
    from database import init_db  # type: ignore

    from graph_os.backends.sqlite_backend import SqliteBackend
    from graph_os.tools import graph
    from graph_os.tools.reindex_dispatch import dispatch

    files = {
        "go.mod": "module example.com/shop\n\ngo 1.22\n",
        "svc/db.go": 'package svc\n\nimport "database/sql"\n\nvar db *sql.DB\n',
        "svc/use.go": (
            "package svc\n\n"
            'import "fmt"\n\n'
            "func Use(name string) error {\n"
            "\tfmt.Println(name)\n"
            "\tdb.Ping()\n"
            "\treturn errors.New(strings.ToUpper(name))\n"
            "}\n"
        ),
    }
    (tmp_path / ".coding-os").mkdir()
    for relative, text in files.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    db = str(tmp_path / "graph.db")
    for relative in files:
        dispatch(tmp_path / relative, project_root=tmp_path, db_path=db, include_docs=False)
    test_backend = SqliteBackend(conn=init_db(db))
    test_backend.link_cross_file()
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: test_backend)

    envelope = graph.cos_graph_undefined()
    found = json.loads(envelope)["data"]["undefined"] if isinstance(envelope, str) else envelope
    missing = {
        (item["name"], item["line"], item["reason"])
        for item in found
        if item["file"] == "svc/use.go"
    }

    assert missing == {("errors", 8, "not_imported"), ("strings", 8, "not_imported")}


def test_ts_checks_names_through_barrels_and_trusts_commonjs_and_ambient_declarations(
    tmp_path, monkeypatch
):
    pytest.importorskip("tree_sitter_typescript")
    from database import init_db  # type: ignore

    from graph_os.backends.sqlite_backend import SqliteBackend
    from graph_os.tools import graph
    from graph_os.tools.reindex_dispatch import dispatch

    files = {
        "package.json": '{"name": "web"}',
        "ui/Button.ts": "export const Button = 1;\n",
        "ui/index.ts": "export * from './Button';\n",
        "lib/single.js": "exports.bar = () => 2;\n",
        "types/env.d.ts": "declare function track(name: string): void;\n",
        "app/use.ts": (
            "import { Button, Missing } from '../ui';\n"
            "import { bar } from '../lib/single';\n"
            "export const x = [Button, Missing, bar];\n"
            "track('x');\n"
        ),
    }
    (tmp_path / ".coding-os").mkdir()
    for relative, text in files.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    db = str(tmp_path / "graph.db")
    for relative in files:
        dispatch(tmp_path / relative, project_root=tmp_path, db_path=db, include_docs=False)
    test_backend = SqliteBackend(conn=init_db(db))
    test_backend.link_cross_file()
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: test_backend)

    envelope = graph.cos_graph_undefined()
    found = json.loads(envelope)["data"]["undefined"] if isinstance(envelope, str) else envelope
    reported = {(item["name"], item["reason"]) for item in found if item["file"] == "app/use.ts"}

    assert reported == {("Missing", "not_exported")}


def test_undeclared_and_unused_npm_and_python_dependencies_are_reported(tmp_path, monkeypatch):
    pytest.importorskip("tree_sitter_typescript")
    from database import init_db  # type: ignore

    from graph_os.backends.sqlite_backend import SqliteBackend
    from graph_os.tools import graph
    from graph_os.tools.reindex_dispatch import dispatch

    files = {
        "package.json": '{"name": "root", "workspaces": ["packages/*"], "devDependencies": {"vitest": "1"}}',
        "packages/ui/package.json": '{"name": "@ws/ui"}',
        "packages/ui/index.ts": "export const Button = 1;\n",
        "apps/web/package.json": (
            '{"name": "web", "dependencies": {"react": "18", "zod": "3", "@ws/ui": "*"}}'
        ),
        "apps/web/main.ts": (
            "import React from 'react';\nimport fs from 'node:fs';\nimport path from 'path';\n"
            "import { Button } from '../../packages/ui';\nimport dayjs from 'dayjs';\n"
            "import { test } from 'vitest';\nexport const x = [React, fs, path, Button, dayjs, test];\n"
        ),
        "pyproject.toml": '[project]\nname = "svc"\ndependencies = ["python-dotenv", "PyYAML"]\n',
        "svc/app.py": "import dotenv\nimport yaml\nimport os\nimport requests\n",
    }
    (tmp_path / ".coding-os").mkdir()
    for relative, text in files.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    db = str(tmp_path / "graph.db")
    for relative in files:
        dispatch(tmp_path / relative, project_root=tmp_path, db_path=db, include_docs=False)
    test_backend = SqliteBackend(conn=init_db(db))
    test_backend.link_cross_file()
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: test_backend)

    envelope = graph.cos_graph_undefined()
    found = json.loads(envelope)["data"]["undefined"] if isinstance(envelope, str) else envelope
    gaps = {
        (item["file"], item["name"], item["reason"])
        for item in found
        if item["reason"].endswith("_dependency")
    }

    assert gaps == {
        ("apps/web/main.ts", "dayjs", "undeclared_dependency"),
        ("apps/web/package.json", "zod", "unused_dependency"),
        ("svc/app.py", "requests", "undeclared_dependency"),
    }


def test_a_shell_call_to_a_function_its_libraries_lost_is_reported(tmp_path, monkeypatch):
    pytest.importorskip("tree_sitter_bash")
    from database import init_db  # type: ignore

    from graph_os.backends.sqlite_backend import SqliteBackend
    from graph_os.tools import graph
    from graph_os.tools.reindex_dispatch import dispatch

    files = {
        "lib/log.sh": 'log_event() {\n  echo "$@"\n}\n',
        "bin/run.sh": (
            "#!/usr/bin/env bash\n"
            'source "$(dirname "$0")/../lib/log.sh"\n'
            "log_event start\n"
            "log_evnt typo\n"
            "jq -r . config.json\n"
            "made_up_tool --flag\n"
            'while [ -n "$x" ]; do x=; done\n'
        ),
    }
    (tmp_path / ".coding-os").mkdir()
    for relative, text in files.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    db = str(tmp_path / "graph.db")
    for relative in files:
        dispatch(tmp_path / relative, project_root=tmp_path, db_path=db, include_docs=False)
    test_backend = SqliteBackend(conn=init_db(db))
    test_backend.link_cross_file()
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: test_backend)

    envelope = graph.cos_graph_undefined()
    found = json.loads(envelope)["data"]["undefined"] if isinstance(envelope, str) else envelope

    assert [(i["file"], i["name"], i["line"], i["lang"]) for i in found] == [
        ("bin/run.sh", "log_evnt", 4, "sh")
    ]


def test_a_shell_function_two_libraries_define_is_ambiguous_not_missing(tmp_path, monkeypatch):
    pytest.importorskip("tree_sitter_bash")
    from database import init_db  # type: ignore

    from graph_os.backends.sqlite_backend import SqliteBackend
    from graph_os.tools import graph
    from graph_os.tools.reindex_dispatch import dispatch

    files = {
        "lib/log.sh": 'log_event() {\n  echo "$@"\n}\n',
        "lib/log_compat.sh": "log_event() {\n  printf '%s\\n' \"$@\"\n}\n",
        "bin/run.sh": '#!/usr/bin/env bash\nsource "$(dirname "$0")/../lib/log.sh"\nlog_event start\n',
    }
    (tmp_path / ".coding-os").mkdir()
    for relative, text in files.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    db = str(tmp_path / "graph.db")
    for relative in files:
        dispatch(tmp_path / relative, project_root=tmp_path, db_path=db, include_docs=False)
    test_backend = SqliteBackend(conn=init_db(db))
    test_backend.link_cross_file()
    monkeypatch.setattr(graph, "_backend", lambda *, backend=None: test_backend)

    envelope = graph.cos_graph_undefined()
    found = json.loads(envelope)["data"]["undefined"] if isinstance(envelope, str) else envelope

    assert not [item for item in found if item["lang"] == "sh"]
