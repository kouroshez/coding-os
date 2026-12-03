#!/usr/bin/env bash
# PreToolUse Write|Edit — block edits that violate scaffold-boundary.yaml.
#
# Reads the aggregated boundary file at $COS_STATE_DIR/scaffold-boundary.yaml
# (rebuilt by init, add-stack, remove-stack and update). When the file is absent
# or no boundary applies, the hook exits 0 — no policy means no enforcement.
#
# Boundary semantics (see docs/governance/scaffold-boundary-contract.md):
#   - Each stack declares roots / file_patterns / forbids_writing_in.
#   - The hook blocks a Write/Edit when the target path lives inside another
#     stack's `forbids_writing_in` and is not owned by any installed stack.
#
# Real Python lives in _enforce_scaffold_boundary.py — Rule 8 forbids
# heredoc inside `$(...)` with python3 (bash 5.3 deadlock surface).
# Fail-open by design: a skipped check (no PyYAML, unreadable or unparsable
# file, a path outside the project) prints a WARN that lands in cos hooks-log
# with its reason; never blocks.
set -euo pipefail

source "$(dirname "$0")/cos-env.sh" 2>/dev/null || true
if ! command -v cos_log_hook >/dev/null 2>&1; then cos_log_hook() { :; }; fi


INPUT="$(cos_read_stdin_bounded 2)"
TOOL=$(printf '%s' "$INPUT" | cos_json_field tool_name)
if [[ "$TOOL" != "Write" && "$TOOL" != "Edit" ]]; then
  exit 0
fi

FILE_PATH=$(printf '%s' "$INPUT" | cos_json_field tool_input.file_path)
if [[ -z "$FILE_PATH" ]]; then
  exit 0
fi
# An agent's relative path (Codex apply_patch) is relative to its own cwd.
[[ "$FILE_PATH" == /* ]] || FILE_PATH="$PWD/$FILE_PATH"

# The project that owns the state dir, never $PWD: a `cd src/backend` would
# otherwise relativise every path against the wrong root.
PROJECT_ROOT="${COS_PROJECT_ROOT:-$(dirname "${COS_STATE_DIR:-$PWD/.coding-os}")}"
BOUNDARY_FILE="${COS_STATE_DIR:-$PROJECT_ROOT/.coding-os}/scaffold-boundary.yaml"

if [[ ! -f "$BOUNDARY_FILE" ]]; then
  exit 0
fi

# Normalise to project-relative.
case "$FILE_PATH" in
  "${PROJECT_ROOT}/"*) REL_PATH="${FILE_PATH#${PROJECT_ROOT}/}" ;;
  /*)                  REL_PATH="$FILE_PATH" ;;
  *)                   REL_PATH="$FILE_PATH" ;;
esac

cos_log_hook enforce-scaffold-boundary fire "file=${REL_PATH}"

# The real hooks folder: a project links this script, not its delegate.
PY_DELEGATE="$(dirname "$(_cos_helpers_dir 2>/dev/null || printf '%s/_helpers' "$(dirname "$0")")")/_enforce_scaffold_boundary.py"
if [[ ! -f "$PY_DELEGATE" ]]; then
  cos_log_hook enforce-scaffold-boundary warn "file=${REL_PATH} reason=no_delegate"
  exit 0
fi

OUTPUT="$("${COS_PYTHON:-$(cos_resolve_python)}" "$PY_DELEGATE" "$BOUNDARY_FILE" "$FILE_PATH" "$PROJECT_ROOT" 2>&1)" || RC=$?
RC=${RC:-0}

if [[ $RC -eq 2 ]]; then
  echo "$OUTPUT" >&2
  cos_log_hook enforce-scaffold-boundary block "file=${REL_PATH}"
  exit 2
fi

if [[ -n "$OUTPUT" ]]; then
  echo "$OUTPUT" >&2
  REASON="$(printf '%s' "$OUTPUT" | sed -n 's/.*not enforced (\([a-z_]*\)).*/\1/p' | head -1)"
  cos_log_hook enforce-scaffold-boundary warn "file=${REL_PATH} reason=${REASON:-delegate_rc_${RC}}"
fi

exit 0
