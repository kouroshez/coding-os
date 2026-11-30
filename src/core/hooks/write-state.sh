#!/usr/bin/env bash
# Write a session-scoped state file.
# Usage: write-state.sh <state-file> <value>
# Example: write-state.sh .coding-os/claude/.thinking_os-gate "COMPLICATED 4"
#
# Prepends the current session ID so hooks can verify ownership.
# Format: "<session-id> <value>"
#
# Path routing — when <state-file> resolves (by basename) to a per-panel
# file in $COS_PER_PANEL_FILES, the write is redirected to $COS_PANEL_DIR
# so two panels of the same agent don't trample each other. Files NOT in
# that routing list (e.g. .model, .swimlane) keep the legacy $COS_AGENT_DIR
# semantics. The routing helper cos_state_path is the SSOT for this
# decision — see src/core/hooks/cos-env.sh.
set -euo pipefail

source "$(dirname "$0")/cos-env.sh" 2>/dev/null || true

STATE_FILE_INPUT="${1:?Usage: write-state.sh <state-file> <value>}"
VALUE="${2:?Usage: write-state.sh <state-file> <value>}"
# There is no --get/--read mode: a flag here was once taken as the file name and
# left state files literally called "--get" and "--read" behind.
if [[ "$STATE_FILE_INPUT" == -* ]]; then
  echo "write-state.sh: '$STATE_FILE_INPUT' is not a state file. Usage: write-state.sh <state-file> <value>; read a marker with cat." >&2
  exit 2
fi

# Markers only: agents run this without a prompt, so it writes only the markers it
# exists for, under $COS_AGENT_DIR (panels included). Hook-owned files beside them
# (review requests, dispatch results, audit logs) and the state root stay out of reach.
_refuse() {
  echo "write-state.sh: refused '$STATE_FILE_INPUT': $1 (it writes markers under ${COS_AGENT_DIR:-the agent dir} only)." >&2
  exit 2
}
[[ "/$STATE_FILE_INPUT/" == */../* ]] && _refuse "a '..' path"
STATE_FILE="$(cos_state_path "$STATE_FILE_INPUT")"
_NAME="$(basename "$STATE_FILE")"
# Fixed here, not read from the environment: the markers agents are told to write.
case "$_NAME" in
  .thinking_os-gate|.doc-anchor|.task-current|.zoom-checkpoint|.humanizer-audit|.model|.swimlane) ;;
  *) _refuse "not a marker this script writes" ;;
esac
[[ "$_NAME" == .doc-anchor || "$VALUE" != *[$'\n\r']* ]] || _refuse "a multi-line value (only .doc-anchor lists lines)"
[[ -n "${COS_AGENT_DIR:-}" ]] || _refuse "no agent dir"
mkdir -p "$COS_AGENT_DIR" 2>/dev/null || true
[[ -z "${COS_PANEL_DIR:-}" ]] || mkdir -p "$COS_PANEL_DIR" 2>/dev/null || true
_AGENT_ROOT="$(cd -P "$COS_AGENT_DIR" 2>/dev/null && pwd)" || _refuse "no agent dir"
_STATE_ROOT="$(cd -P "${COS_STATE_DIR:-}" 2>/dev/null && pwd)" || _refuse "no state dir"
[[ "$_AGENT_ROOT" == "$_STATE_ROOT"/* ]] || _refuse "the agent dir is not inside the state dir"
_TARGET_DIR="$(cd -P "$(dirname "$STATE_FILE")" 2>/dev/null && pwd)" || _refuse "outside the agent dir"
[[ "$_TARGET_DIR" == "$_AGENT_ROOT" || "$_TARGET_DIR" == "$_AGENT_ROOT"/* ]] || _refuse "outside the agent dir"

SESSION_ID=""
if [[ -f "$COS_SESSION_FILE" ]]; then
  # tr strips trailing newline / CR so the prefix is exactly one whitespace-
  # separated token. Without this, the session-id contains an embedded \n
  # and the value lands on line 2, breaking head -1 readers.
  SESSION_ID=$(tr -d '\n\r' < "$COS_SESSION_FILE" 2>/dev/null || true)
fi
# Fall back to panel-id when no session-id file exists yet (panel created
# this turn, SessionStart not yet fired). Guarantees a non-empty prefix so
# the reader's session-id check has something to compare against.
if [[ -z "$SESSION_ID" ]] && [[ -n "${COS_PANEL_ID:-}" ]]; then
  SESSION_ID="$COS_PANEL_ID"
fi

# Atomic write via tmp+mv (same filesystem → rename is atomic on POSIX).
# Concurrent writers race on the final rename; whichever wins is intact
# (no partial-write corruption visible to a reader doing head -1).
_TMP="$(mktemp "${STATE_FILE}.tmp.XXXXXX")"
{ printf '%s %s\n' "$SESSION_ID" "$VALUE" > "$_TMP" && mv -f "$_TMP" "$STATE_FILE"; } || { rm -f "$_TMP"; exit 1; }

# CLEAR-1 self-bypass accountability: setting the gate to "CLEAR 1"
# self-exempts the agent from six enforcement hooks (doc-anchor, skill, task-start,
# memory-check, zoom, anti-ambiguity). Record each such write as an append-only,
# per-session line so the bypass is visible (banner bypasses=N) and auditable
# (retro) rather than a silent free pass. Fire-and-forget — never break the write.
# Parsed by whitespace fields, as check-state.sh reads the gate.
read -r _LEVEL _DIMS _JUSTIF <<< "$VALUE" || true
if [[ "$_NAME" == ".thinking_os-gate" && "$_LEVEL" == CLEAR && "$_DIMS" == 1 ]]; then
  _JUSTIF="${_JUSTIF//$'\t'/ }"
  _LOG="$(dirname "$STATE_FILE")/.clear1-bypass-log"
  # Absent, or a plain file with one link: never append through a link or a FIFO.
  if [[ ! -e "$_LOG" && ! -L "$_LOG" ]] \
    || [[ -f "$_LOG" && ! -L "$_LOG" && -z "$(find "$_LOG" -maxdepth 0 -links +1 2>/dev/null)" ]]; then
    printf '%s\t%s\n' "$SESSION_ID" "${_JUSTIF:-(no justification given)}" >> "$_LOG" 2>/dev/null || true
  fi
fi
