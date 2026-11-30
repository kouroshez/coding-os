<!-- domain:CORE | layer:engineering | ssot:true | updated:2026-05-13 -->
# Hub Architecture

Purpose: Canonical contract for the singleton hub daemon (FastAPI + React SPA on :9188), per-project routing via `/api/p/<slug>/*`, and the propagation matrix for live symlinks (hooks/rules/skills/commands).
Read when: editing `src/core/web/`, `src/cli/hub_*.py`, or any code that registers a project with the hub.

> Nav: [docs/](../) · [engineering/](./)

One uvicorn process, one browser tab, every coding-os project. This doc
explains where state lives, how changes propagate, and which port serves
what.

## Three address spaces

| Location | Holds | Mutated by |
|---|---|---|
| **Meta repo** `/Users/<you>/.../coding-os/` | `src/core/` + `src/adapters/` + `src/templates/` + `src/cli/` (source of truth) | humans + agents edit directly |
| **Hub state** `~/.coding-os/` | `registry.json`, `hub.pid`, `hub.log`, `groups/` | `cos registry`, `cos hub`, `cos graph-groups`, first-run bootstrap |
| **Project state** `<repo>/.coding-os/` | `coding-os.db`, legacy `.agent` fallback, `<agent>/session-id`, `<agent>/sessions/*.json`, `.hooks.log`, `installed-manifest.json` | hooks, MCP server, `install.sh`, CLI commands run inside the project |

Two overrides move hub state for tests and sandboxes: `COS_REGISTRY_PATH` for
`registry.json` and `COS_HUB_DIR` for `hub.pid` / `hub.log`. The test suite's
autouse fixture sets both to temp paths. Without `COS_HUB_DIR`, a `cos update`
run inside a test found the operator's live `hub.pid`, judged that hub stale and
restarted it with the test checkout's code.

**`~/.coding-os/` does NOT hold code.** The hub loads every byte of
`src/core/` and `src/adapters/` directly from the meta repo — `uv tool install
--editable .` links the `cos` bin to the repo source. Moving or deleting
the repo breaks the hub; `~/.coding-os/` by itself is useless.

## Scrumban board API — live agents (`/api/board/list`)

Successful board list payloads include:

| Field | Meaning |
|---|---|
| `agent_states` | Per adapter id: `active` / `present` / `offline` (from `.coding-os/<agent>/sessions/*.json` written by `agent-presence.sh`, with DB fallback). |
| `agent_manifest` | Rows built from `src/adapters/*/adapter.yaml` (id, label, `hub_glyph`, `hub_color`, session prefix) plus a synthetic **`human`** row — no hardcoded adapter tuple in Python or React. |
| `presence_scope` | Today always `per_project`: presence files are read only under the **currently scoped project root** (the slug passed to `/api/p/<slug>/…` or `COS_PROJECT_ROOT`). |

**Not implemented:** aggregating “this adapter is active in *any* registered repo” under `~/.coding-os/`. That would need a separate global store or a registry walk; the field `presence_scope` leaves room to extend the contract later.

## Dashboard live agents (`/api/sessions/active`)

`DashboardPage` derives its "agents live" count from `/api/sessions/active` — one row per `.coding-os/<agent>/sessions/<sid>.json`. Each row carries:

| Field | Meaning |
|---|---|
| `state` | `active` (tool/prompt ≤30s) · `present` (≤300s TTL) · `idle` (pid alive, activity stale) · `offline` (pid dead) · `ended`. |
| `is_current` | `true` when the row's `session_id` equals the agent's `session-id` marker — i.e. this is the agent's live session, not a recycled-PID leftover. |

The dashboard counts `active`/`present` rows **plus** any `is_current` row whose pid is alive. Without the `is_current` clause a read-only session (verify/git/pytest, no `Write`/`Edit`) aged past the 300s TTL would classify `idle` and be silently dropped — the agent shows as working while the HUD reads "no agent running". `agent-presence.sh` also fires on `PostToolUse Bash` so such sessions refresh `last_tool_at` and mostly never reach `idle` in the first place; `is_current` is the defense-in-depth backstop.

Agent labels are not inferred from `model`. The source directory and presence payload must already carry the adapter identity established by the calling runtime. Board events and work logs use the `ses-<agent>-*` task attribution. If a `gpt-*` session is rendered as Claude, the fault is upstream identity propagation; relabeling it in the UI would leave task history, traces, and state directories corrupt.

### Live-agent context window (`context_pct`)

`/api/presence/agents` reports each Claude agent's context-window fill as
`context_pct`. The token counts come from the Stop path: `agent-presence.sh`
passes the runtime's `transcript_path` to `_helpers/presence_write.py`, which on
the `stop` event tails the **live** transcript for the last assistant `usage`
block, sums `input_tokens + cache_read_input_tokens + cache_creation_input_tokens`,
and stamps `used_tokens` (+ `context_updated_at`) into `sessions/<sid>.json`.
`presence.py` divides `used_tokens` by the model's window (1M for a `[1m]` model
id, else 200K) to derive the percent. This is privacy-safe — only the aggregate
token count is stored, never transcript content — so it works without the opt-in
`COS_SNAPSHOT_TRANSCRIPT` snapshot. The snapshot tail remains a fallback, and the
value is **honest-null** (not fabricated) when no usage signal exists, e.g. for
non-Claude adapters.

Consumed by the dashboard's Live-agents card (TASK-324): each session row
renders a `ctx N%` badge (`DashboardPage.tsx::ContextPctBadge`, green/amber/red
at 60/85%), with an explicit `ctx ?` state when the value is honest-null —
never a fabricated 0%.

**Per-session contract (TASK-871).** The badge's producer is the session row
itself: `/api/sessions/active` stamps `context_pct` / `used_tokens` /
`context_window` on **every** row (the panel lists multiple concurrent
sessions per agent; `/api/presence/agents` only covers each agent's
current-marker session, so an agent-level lookup misses sibling rows — the
"ctx ? everywhere" bug). Per-adapter sources:

- **claude** — the stamped `used_tokens` (above) over the model window
  (1M for `[1m]`-marked and `fable` model ids, else 200K).
- **codex** — the session's `sdk_uuid` resolves its rollout file
  (`~/.codex/sessions/<y>/<m>/<d>/rollout-*<uuid>.jsonl`); the tail's last
  `token_count` event provides `last_token_usage.total_tokens` over the
  self-reported `model_context_window`. Read-side only — codex (Bash-only
  hook surface) has no Stop event to stamp on.
- Anything else — honest-null.

### Live-agent owning project (`slug`) — home-level click-through (TASK-435)

`/api/presence/agents` stamps each agent with `slug`: the owning project's
registry slug, derived from the resolved `current_project_root()` via
`cli.registry` (`_derive_slug`, matched against `load_registry()`). Home-level
surfaces render at the **unscoped** `/` route, where `useScopedLink` has no
`/p/<slug>/` segment to read; they therefore build the chat link
**explicitly** from `agent.slug` → `/p/<slug>/workspace/chat/<sdk_uuid>`
(`chatHref` in `lib/presence.ts`), NOT via `useScopedLink` (which is for
already-scoped contexts and silently degrades to an unscoped path →
`NeedProjectPage`, the project picker, never the transcript — the TASK-435 bug
that violated TASK-194's click-through DoD). `slug` is honest-null when no registry slug resolves; the
Live-agents panel then falls back to the in-place `AgentDetailModal` rather than
emitting a picker-bound link.

Presence stays `per_project`-scoped (§ Scrumban board API): the home panel shows
the Hub launch-cwd project's agents, each carrying that project's slug. A true
cross-project roster (registry walk + per-project DB scoping) remains the
documented extension the `presence_scope` field leaves room for — filed as a
follow-up, not folded into TASK-435.

## Per-project backend keying (graph + DB)

One uvicorn process serves every registered project. To prevent the first project's SQLite handle from leaking into another project's response, every layer that opens a database now keys its singleton by the **resolved DB path**, not by a process-global slot.

| Layer | Cache key | Rebuild trigger |
|---|---|---|
| `src/core/thinking_os/database.py::_active_project_root` (ContextVar) | per-request | `ProjectScopeMiddleware.dispatch` sets/resets via `set_active_project_root` / `reset_active_project_root` |
| `src/core/graph_os/tools/graph.py::_BACKEND_SINGLETONS: dict[str, GraphBackend]` | resolved DB path (via `_current_db_key()`) | first miss for a given path opens a fresh backend |
| `src/core/graph_os/backend.py::_BACKEND_CACHE` | `(choice, resolved_db_path)` tuple | same — different project → different cache key |
| `src/core/thinking_os/database.py::resolve_db_path(project_root=None)` | bound `_active_project_root` ContextVar wins first | else `$COS_DB_PATH` → explicit arg → cwd-walk |

Resolution precedence (SSOT — `resolve_db_path`): **bound scope → `$COS_DB_PATH` → explicit arg → cwd-walk.** The bound per-request scope is checked *before* the ambient `$COS_DB_PATH` because the Hub inherits a `$COS_DB_PATH` from whichever project directory it was launched in; if the env won, every `/api/p/<slug>/*` request would leak onto that one project's DB regardless of the slug.

Contract:
- `/api/p/<slug>/*` requests resolve via the registry, set both ContextVars (web-side `_current_project` + DB-side `_active_project_root`), then reset on `finally`. The bound `_active_project_root` overrides any ambient `$COS_DB_PATH` for the life of that request.
- MCP server and CLI callers never set the DB-side CV → the bound branch is skipped → `resolve_db_path()` honors `$COS_DB_PATH` (or the explicit arg / cwd-walk) exactly as before → behavior unchanged.
- The final `cwd-walk` step never anchors on `$HOME` as a project: `~/.coding-os/` is the **global hub state dir** (§ Three address spaces), never a project root. `_find_project_root_from_cwd` returns `None` at the bare-`$HOME` boundary, and **`resolve_db_path()` RAISES there** — every DB-open path funnels through this resolver (incl. the graph `SqliteBackend` and cognition route that `sqlite3.connect` **directly**, bypassing `init_db`), so raising is the **one complete guard** against minting a phantom `~/.coding-os/coding-os.db`; failing loud at a bare-`$HOME` misconfiguration beats a silent phantom. `init_db` keeps a second `_refuse_global_hub_db` check for the `DEFAULT_DB_PATH` / explicit-path route that skips the resolver. A real subdirectory under `$HOME` still resolves to cwd.
- Tests that monkey-patch `graph_os.tools.graph._BACKEND_SINGLETON` (legacy slot) still work — when non-None it short-circuits the per-project lookup.

`reset_backend()` (test-only) clears **both** the legacy slot and every entry in `_BACKEND_SINGLETONS`.

## SPA pages — primary nav

The SPA is organized into two nested hubs, each served at a global path and a
`/p/:slug/` project-scoped path. Legacy flat routes (`/dashboard`, `/board`,
`/search`, `/doctor`, `/logs`, `/observability`, `/sessions`,
`/settings`) redirect into the hubs (see `App.tsx`).

| Route | Component | Backend endpoints |
|---|---|---|
| `/` | `HubHome` | `/api/hub/*` |
| `/workspace` · `/p/:slug/workspace` → `overview` / `chat` / `board` / `memory` | `WorkspacePage` → `DashboardPage` (Overview) / `ChatLanding` / `CosBoardPage` / `MemoryPage` | presence+board · `/api/sessions/*` · `/api/cognition/chat*` · `/api/board/*` · `/api/memory` |
| `/diagnostics` · `/p/:slug/diagnostics` → `doctor` / `logs` / `observability` / `sessions` | `DiagnosticsPage` → `DoctorPage` / `LogsPage` / `ObservabilityPage` / `SessionsPage` | `/api/health` + `/api/health/db` · `/api/logs/*` · `/api/hooks/*` + `/api/observability/*` · `/api/sessions/*` |
| `/p/:slug/config` → `stacks` / `skills` / `mcp` / `adapters` / `hooks` / `modules` / `git` / `settings` | `ConfigPage` (Settings tab embeds the hub-level settings form) | `/api/config/*` · `/api/settings` |
| `/p/:slug/graph[/:rootUid]` | `GraphPage` | `/api/graph/*` |

The chat-first landing stays the Workspace default (`index` → `chat`); the
Mission-Control dashboard (`DashboardPage`) is the Workspace **Overview** tab
(operator decision, TASK-868 — it had been parked under Diagnostics by
TASK-250). Legacy `…/dashboard` and `/diagnostics/overview` deep-links
redirect to Workspace › Overview; a bare `/p/:slug` redirects to the chat
landing; Diagnostics lands on Doctor.

Both hubs render at a global (unscoped) path and a `/p/:slug/` project-scoped
path; **Graph** is project-scoped only. The Doctor page reads
`/api/health` + `/api/health/db` (per-uvicorn) and parses Prometheus client-side.

### Memory tab — the `.agents/memory` files, read-only (`/api/memory`)

Agent memory is plain markdown in the project's `.agents/memory/`
([memory.md](../../src/core/rules/memory.md)); there is no table behind it, so
the tab reads the files and nothing else. `GET /api/memory` (project-scoped like
every route) returns:

- `present` — false when the project has no `.agents/memory/MEMORY.md`; the tab
  then shows an empty state naming the folder instead of an error.
- `budget` — `MEMORY.md` `lines`/`bytes` against the load limits Claude Code
  applies (`max_lines` 200, `max_bytes` 25 000), the numbers the lint enforces.
- `indexes` — the root index first, then each `index-<domain>.md`, each with its
  `title`, `entries` (index `line`, linked `slug`, the entry's `title` and `rule`
  text) and, for a sub-index, the root line that points at it.
- `memories` — every memory file by `slug`: frontmatter `name`, `description`,
  `type`, `verified`, the `[[wikilinks]]` it makes, and the `body` with the
  frontmatter stripped.
- `lint` — `errors`, `warnings` and `summary` from `memory_lint.lint()`, run on
  an empty staged set, so the staged-only warnings `make memory-lint` gives
  before a commit stay out of the panel.

The parse and lint are the ones `make memory-lint` runs, imported from
`src/core/scripts/memory_lint.py`, so the panel and the gate cannot disagree
about what is indexed or broken. The route never writes: memories are edited
by agents in the files and committed with the repo.

### Config › MCP Servers, Skills and Diagnostics › Sessions

Skills and MCP Servers each carry a **Project / Global** switch, with each
label showing its count. *Project* is what this repo ships or configures.
*Global* is machine-wide, so every project on this machine gets it. For MCP, the
scope is the row's `scope`. For skills, `/api/config/skills` adds `global_skills`:
the `*/SKILL.md` folders under `~/<skills_dir>` for every adapter whose
`adapter.yaml` declares a `skills_dir`, merged by name with the adapters that
load each. The paths come from the adapter descriptors and are never hardcoded.

`/api/config/mcp` returns one row per adapter install, so a server configured
for claude and codex arrives twice. The MCP tab groups rows by `name` and lists
each server once, with one `adapter · scope` chip per install. Removing is per
install: the chip's remove control sends `DELETE /api/config/mcp/{name}` with
that row's `adapter` and `scope`. Without them the route falls back to
`claude` + `project` and misses every global or codex server. A `global` removal
asks for confirmation, since it changes every project on the machine.

Sessions shows the live rows from `/api/sessions/active` with model, state and
context fill, then a History of sessions that left a presence record. Rows of
`/api/observability/sessions` with `source: "trace-only"` are trace files with no
session behind them (test and dispatch artefacts), and History drops them.

### Pre-release IA consolidation (TASK-864)

One fact, one surface — the release audit collapsed every duplicated or
misplaced tab:

- **Settings lives in Config** (`?tab=settings`), not Diagnostics: hub-level
  knobs (budget cap, trace rotation, model routing, auth) are configuration,
  not telemetry. `/diagnostics/settings` and legacy `/settings` redirect there.
- **Memory lives in Workspace** (`/workspace/memory`): lessons the agent
  learned are project knowledge the operator acts on — a sibling of Board, not
  a diagnostic. `/diagnostics/memory` redirects there.
- **The Hub shows results, not internals (TASK-1079).** Operator decision: the
  panel exists to see what agents did — chat, tasks, memory, sessions, the
  installed stacks/skills/MCP/adapters/roles. So the Cognition page (Live,
  Traces, provider quota, dispatch cost), the Workspace Search tab (agents
  search docs and the graph through their own tools) and the Design and
  Marketplace coming-soon pages are deleted, with their `/api/cognition/trace*`,
  `/cost*`, `/dispatchers*`, `/analyze`, `/quota` and `/api/search/*` routes.
  Old `/p/:slug/cognition[/:id]` links
  redirect to the session's Workspace chat; the trace *sink*
  (`thinking_os.tracing`) and `cos cognition trace` are untouched.
- **No Roles view (TASK-1081).** It listed the 11 role formulas from the repo's
  YAML (identical in every project), the current chain (already in the
  transparency banner and on each live-agent card) and per-role outputs that are
  only ever `planned` rows with no body. Nothing on it answered an operator
  question, so the view and its `/api/roles*` routes are gone. The live-agent
  cards still read the chain through `web/routes/_role_chain.py::resolve_chain`.

### Graph view modes + budget (what the toolbar means)

The Graph toolbar's mode tabs map 1:1 to `/api/graph/export?mode=…`:

| Tab | Wire value | Meaning |
|---|---|---|
| Auto | `auto` | balanced blend of containment + dependency edges (server `_AUTO_BLEND_BUCKETS`) |
| Containment | `containment` | folder → file → class → method spine, dagre tree layout |
| Dependencies | `dependencies` | imports / calls / inherits / handles_* edges, force layout |
| Communities | `processes` | Louvain community detection — one synthetic header node per subsystem plus its top member hubs. Requires `networkx` (a base dependency); an empty result renders an explicit "no communities computed" state, never a silent blank canvas. |

The overview **budget** control maps to `max_nodes`: low = 200, med = 800,
high = 3000, max = 20 000. The badge under the canvas reports
`shown / fetched` plus a truncation warning sourced from the server's
`meta.result_truncated` — at `max` the full noise-filtered blend fits the
budget, so the absence of the badge genuinely means "complete view", while
the raw graph (including doc-heading / frontmatter / import noise nodes that
the blend deliberately excludes) is far larger.

### First screen — `HubHome` with zero projects

The hub's front door has to work for someone who has never run the CLI, so the
zero-project state is a **create** surface, not a register surface: the empty
state leads with **New project** (the Composer) and offers *Import existing* /
*Scan folder* beside it. That ordering is the doc-level contract — an empty
state that only offered import would send a first-time user back to a terminal,
contradicting the GUI-first install path of
[ADR-0007](../architecture/adr/0007-gui-first-install-path.md).

Two supporting behaviours belong to the same first-run promise:

- **`GET /api/hub/suggest-roots`** returns `suggestions` (every sensible root)
  plus `scaffoldable` — the subset `_validate_init_inputs` would accept, i.e.
  excluding the meta-repo checkout and anything already inside a registered
  project. Import/Scan use `suggestions`; the Composer uses `scaffoldable`, so
  it never opens pre-filled with a folder that immediately errors.
- **A temp slug is renameable from the panel.** `proj-<6hex>` is only a fair
  default if `PATCH /api/hub/registry/{slug}` is reachable from the project
  card's actions menu; otherwise "you can rename it later" is false.

Chart primitives (`Sparkline`, `BarList`, `Gauge`, `StatTile`) live in [src/core/web/ui/src/lib/charts.tsx](../../src/core/web/ui/src/lib/charts.tsx) — hand-rolled inline SVG, no chart library dependency. Prometheus text parser at [src/core/web/ui/src/lib/prometheus-parse.ts](../../src/core/web/ui/src/lib/prometheus-parse.ts).

## SPA ↔ API type contract — `ApiPath` + drift gate

**The path is typechecked; the response body is not.** `api-client.ts` derives

```ts
export type ApiPath = ConcretePath<Extract<keyof paths, string>>;
```

from the generated [api-types.ts](../../src/core/web/ui/src/lib/api-types.ts) (`{param}` slots opened to any interpolation), and `apiGet`/`apiPost`/`apiPatch`/`apiDelete`/`resolveApiUrl`/`useApiGet`/`consumeSse` all take `ApiPath` instead of `string`. Renaming or deleting a route therefore fails `tsc` at every call site rather than 404-ing into an empty panel with no console error — the drift class from [api-contract-discipline.md](../../src/core/rules/api-contract-discipline.md).

- **A path in a variable needs the annotation** — a template literal assigned to a `const` widens to `string`: `const path: ApiPath = \`/api/scheduled/config/${slug}\``.
- **`invalidateApiQueries(qc, key)` stays `string`** — its argument is a react-query key (e.g. `'settings-git'`), not a URL.
- **Query params go in the params argument**, never inside the path literal (`apiGet('/api/board/pick', { max_candidates: 5 })`).

**Why bodies aren't derived:** only 2 of 122 operations declare a response schema — the rest are FastAPI routes returning a bare `dict`, so `paths[...]['responses']['200']` resolves to an opaque object. Deriving those would yield `unknown` and force casts, strictly worse than the current hand-written payload interfaces. Until a route declares a `response_model`, its body shape is still verified by **reading the producer** (that rule is unchanged); typed bodies land per-endpoint as `response_model`s are added.

**Freshness is enforced, not remembered.** `ApiPath` is only as true as the generated file, so [tests/test_api_types_drift.py](../../tests/test_api_types_drift.py) asserts the served route set and the generated key set match **in both directions** — a missing route means `ApiPath` rejects a valid path, an extra one means it still accepts a dead path. Regenerate after any route change:

```bash
cos hub start                       # generator reads the live /openapi.json
cd src/core/web/ui && npm run gen-api
```

## Graph community-map home (focus+context, TASK-407)

> **Status — needs a human visual review.** The layout below is the InfraNodus/Bloom-style default for the no-root Graph home; the blind switch in TASK-406 was visually rejected (only 2 community nodes surfaced at a 500-node budget). This pass fixes the budget allocation and the de-emphasis styling but the on-canvas result has not yet been signed off by the user.

The no-root Graph home renders `cos_graph_export(mode="processes")` as a community map: each Louvain community is a labelled colored group with its top hubs, and non-focus member nodes are de-emphasised so the canvas reads as a subsystem map, not a flat blend sample.

**Per-community budget reservation** (`_export_processes` in [src/core/graph_os/tools/graph.py](../../src/core/graph_os/tools/graph.py)): two passes instead of the old greedy walk. Pass 1 reserves one synthetic `community` header node per community (budget-capped). Pass 2 spreads the remaining budget as an **equal per-community member quota** (`member_budget // headed_count`, floor 1) so a single 400-member cluster can no longer starve the rest. At `max_nodes=500` every community above `min_size` surfaces at least its header — the TASK-406 regression guard (`test_at_least_six_community_nodes_surface`, `test_budget_reserved_across_communities`).

**De-emphasis styling** (`buildGraph` in [src/core/web/ui/src/features/graph/graph-adapter.ts](../../src/core/web/ui/src/features/graph/graph-adapter.ts), wired by [GraphCanvas.tsx](../../src/core/web/ui/src/features/graph/GraphCanvas.tsx) passing `mode`): in `processes` mode community headers are the **focus** tier — forced label (`forceLabel`), full group color from [node-colors.ts](../../src/core/web/ui/src/lib/node-colors.ts), hub size — and member nodes are **context** — a small uniform dot, alpha-muted color (`#RRGGBBAA`), no forced label and no icon. Other modes (`auto`/`containment`/`dependencies`) are untouched.

## Project settings contract (`/api/settings` ↔ `hub-settings.json`)

`hub-settings.json` is project state despite its historical filename. Its
storage, locking, atomic-write, and corruption contract lives in the kernel so
Hub is optional. `GET/PATCH /api/settings`, `cos supervision`, and
`cos_supervision_config` are peer surfaces over the same file; no Hub process
is needed for CLI or MCP configuration. Unknown keys survive every round-trip.
Hub-specific section defaults live in `routes/settings.py::_DEFAULTS`, while
the complete nested `model_routing` policy is normalized by the shared
supervision service. Sections:

| Section | Keys | Consumers |
|---|---|---|
| `budget_cap` | `enabled`, `cap_usd` | dispatch budget gate |
| `trace_rotation` | `gzip_age_days`, `delete_age_days` | `auto-trace-rotate` hook |
| `task_closure` | `mode` | board closure enforcement |
| `model_routing` | `enabled` (default **false**), mode, threshold, fallback, parallel limit, orchestrator, roles, cooldown | supervised dispatch · chat Auto picker · agent-side routing hook · CLI/MCP policy controls |
| `auto_spawn` | `enabled` (default **false**) | board drag auto-spawn: a **human** panel drag icebox→in_progress fires a fire-and-forget `implementer` dispatch on that task (`/api/board/reposition` — the panel drag path — and `/api/board/move`, both → `_auto_spawn_safe`; one in-flight spawn per task); the outcome lands in `formula_dispatches`, so the stream's `dispatch-completed` row is the visible success/failure signal. Agent-initiated moves never trigger it. |
| `git_settings` | `enabled` (default **false**), `integration_branch` (`main`), `protected_branches` (`["production"]`) | pr-mode enablement — surfaced in **Config → Git** (per-project), not Settings (TASK-518) |

`git_settings.enabled=true` is the ONLY switch that turns pr-mode on: `cos-env.sh`
reads it from this project's `hub-settings.json` and exports `COS_GIT_WORKFLOW=pr`
(+ `COS_GIT_INTEGRATION_BRANCH` / `COS_GIT_PROTECTED_BRANCHES`) into every hook's
process env — the only place `branch-guard` / `block-shared-tree-edit` / the
`cos pr` executor can read the mode (an inline per-command override is broken).
Default-off = byte-identical to trunk. It lives under the **Config** tab (not the
hub-level **Settings** page) because it is per-project structure config; the
read-only git-state row comes from `GET /api/settings/git-state`. Full flow:
[docs/playbooks/pr-workflow.md § 1](../playbooks/pr-workflow.md) · [ADR-0013](../architecture/adr/0013-pr-mode-multi-agent-git-workflow-consumer-only.md).

`model_routing.enabled=false` keeps the auto-routing feature fully inert
everywhere — only its disabled state and enable control remain visible; there is
no injected context or dispatch change. The
`orchestrator_model` value MUST be one of the ids the adapter→models SSOT
exposes (`/api/config/adapters`, sourced from `src/adapters/*/adapter.yaml::models`
— Rule 11: no model id literal lives in code). Kernel-side consumers read the
JSON file directly per call, so a settings change needs no server restart.

## Ports

| Port | Service | Lifetime |
|---|---|---|
| **9188** | Hub FastAPI (uvicorn) — serves `/api/*` + SPA from `src/core/web/ui/dist/` | always, singleton per user |
| **5173** | Vite dev server (HMR) — edit-save-see-in-browser loop | only when `make ui-dev` is running |

5173 **proxies** `/api` and `/health` to 9188, so the backend stays
single-homed. No conflict between the two — they serve different
purposes and you rarely run both at once.

## `hub.log` retention — the access log is off on purpose

`cos hub start` redirects the daemon's stdout+stderr into
`~/.coding-os/hub.log` (`open(log, "ab")`), and the hub is a singleton that
runs for weeks. That combination makes any per-request logging an unbounded
disk sink, so **`run_server` passes `access_log=False` to uvicorn.**

This is not lost signal. The Hub UI polls presence on a ~2.6 s tick, so the
access log was ~99% `GET /api/presence/now 200 OK` — a 65 MB file whose top
three lines by frequency were all health/presence polls, with no diagnostic
value in any of them. What an operator actually reads `hub.log` for — the
startup banner, bind failures, import errors, and handler tracebacks — comes
from uvicorn's *error* logger and Python's unhandled-exception path, both of
which are untouched by `access_log`. Per-request timing belongs in
`logging_os` (structured, queryable, already line-capped), not in a raw
append-only text file nobody rotates.

**A cap backstops it.** A crash-looping handler can still spew tracebacks
between restarts, so `cos hub start` truncates `hub.log` to its tail when it
exceeds `HUB_LOG_MAX_BYTES` before handing the file to the child, and tells
the operator how much it reclaimed. Truncation keeps the *tail*: the newest
lines are the ones that explain why the hub is unhappy right now.

Sibling policies — every other coding-os sink is already bounded, and this
section exists because `hub.log` was the last one that was not:
`.graph-telemetry.jsonl` rotates at 2 MB, `logging_os` truncates by line cap,
`traces/` and `panels/` are GC'd by `auto-brain-decay.sh`, and the SQLite WAL
is capped by `journal_size_limit` plus the SessionStart WAL guard
([state-files.md](state-files.md)).

## Concurrency model — never block the loop, never exhaust the pool

The hub is ONE uvicorn process with ONE asyncio event loop, serving every
project and every browser tab, while agent sessions concurrently write to
`coding-os.db` and the presence/log files the hub reads. Two hard rules keep
the panel responsive under that load (TASK-337 — multi-agent lockup):

**Server rule — `async def` only for truly-async work.** A handler that does
synchronous work (sqlite3, file reads, `subprocess.run` git calls, board_os /
graph_os tool calls) MUST be a plain `def` — Starlette runs it on the
threadpool, so a 5s locked-DB wait or an 8s git timeout stalls one worker
thread, not the event loop. `async def` is reserved for handlers that
genuinely await (Claude SDK chat streams, SSE generators). Inside SSE
generators, each poll tick's blocking work (DB watermark queries, task-file
glob/stat, presence snapshots, log tailing) runs via `asyncio.to_thread(...)`
— the async generator only sleeps, formats, and yields.

**Client rule — one shared `EventSource` per stream URL per tab.** Browsers
cap HTTP/1.1 at ~6 connections per origin, shared across ALL tabs; every SSE
connection holds one for its lifetime. UI consumers therefore never construct
`new EventSource(...)` directly — they acquire the ref-counted shared
connection from `src/lib/shared-event-source.ts` (keyed by resolved URL, so
per-project scopes and per-filter log streams get their own). Consumers
attach with `addEventListener` only (never `source.onopen = ...` — assignment
clobbers sibling consumers) and must handle attaching to an already-OPEN
source by checking `readyState`. A board tab holds 2 SSE connections
(`/api/stream/events` + `/api/hooks/stream`), not 4.

**A hidden tab holds none.** Two tabs at 2 streams each still leave a third
tab two sockets, and one slow fetch then stalls its `index.html` — reproduced
with Brave holding exactly 6 ESTABLISHED sockets to `:9188` while `curl`
answered in 2 ms. So the pool closes every connection once the tab has been
`hidden` for a 10 s grace (a quick tab switch does not churn) and reopens them
on `visible`. What a consumer holds is a pooled stream, not the raw
`EventSource`: it keeps the consumers' listeners and re-attaches them to each
new connection, reporting `CONNECTING` while suspended, so the reopened
connection's `open` event reaches every consumer as it would after a network
drop. A stream whose browser connection reached `CLOSED` reconnects in place
on the next acquire instead of being replaced under its existing holders.

**Live dispatch observability (TASK-667).** A role-dispatch run (`sdk_dispatcher`)
tees each turn — `dispatch_started` / `dispatch_turn` / `dispatch_completed` — to
the append-only cognition trace sink (`thinking_os.tracing.emit`, keyed on the
dispatch's `sub_session_id`), partial-message text off by default
(`COS_DISPATCH_EVENT_CONTENT=1` to include it), fail-open so it never touches the
returned EvidenceBundle; `cos cognition trace <session_id>` reads it (the Hub
trace views were removed in TASK-1079). The dead `sdk_uuid` chat modal is resolved by a fallback in
`GET /api/cognition/chat/{session_id}`: when the live SDK session is gone, it serves
the dispatched sub-session's persisted `formula_dispatches.raw_transcript` instead of
404ing.

**Board stream event contract — a `task-updated` event means the status changed.**
`/api/stream/events` emits a `task-updated` row from two producers: the
authoritative DB watermark (`task_status_history`, `source: "db"`) and a
file-watch fallback for human edits not backed by a DB row (`source: "file"`,
`old_status: null`). The file-watch branch is **status-triggered, not
mtime-triggered**: a task `.md` is rewritten for many reasons that do not move
it (a `capture-work-log.sh` append per code Edit, a body edit), so `_poll_tick`
keeps a per-file status watermark (`_StreamState.last_status`) and emits only
when the parsed `status:` actually differs from the last seen value — an mtime
bump alone is silently absorbed. Without this guard the AGENT STREAM panel
stacks one phantom `? -> <status>` row per work-log append (TASK-411). The UI
(`useBoardStream.ts`) additionally collapses an incoming live event that is
identical to the newest row (same `taskId` + `newStatus` + `kind`) as
defence-in-depth; history-bootstrap rows already dedupe on their stable
`hist-…` id.

**Actor attribution contract — three actor kinds, resolved from `agent_session`.**
Every stream/history row is attributed by scanning its `agent_session` against
the `agent_manifest` ids from `/api/board/list` (`agentForSession`, longest
match wins). Three kinds exist:

- **agent** — session embeds an adapter id (`ses-claude-…`, `ses-codex-…`).
- **system** — session starts with `ses-system-` (unattended kernel
  maintenance: zombie reclaim). The manifest
  carries a synthetic `system` row (gray `Sy` pip) so resolution stays
  data-driven; `system` is excluded from the live-presence pill row and the
  legend because it has no presence files. The locally-pushed SSE-online
  banner is also `system` — a connection event is not a human action.
- **human** — a `null` session (raw file edit with no DB row) or a session
  matching no manifest id. Human is the *fallback*, so any hub-initiated
  mutation MUST pass an explicit `ses-system-*` session — `agent_session=None`
  on a daemon write silently misattributes the row to the human operator.

**Task history panel — commits-first, details on demand.** `cos_task_history`
returns one merged stream (`created`/`status`/`edit`/`worklog`/`commit`), and
for an agent-driven task the worklog events dominate it: `capture-work-log.sh`
appends a bullet per file Edit, so a real task shows dozens of `Edit foo.py`
rows drowning the handful of commits a human actually scans for.
`TaskHistoryPanel` therefore renders **commit rows only** by default (each
expandable to its per-task file list and line diffs via `/api/board/commit` +
`/api/board/diff`) with a `show details (N)` toggle that reveals the full
chronological stream. In the detailed view, presentation-layer de-noising
applies: a worklog bullet that merely echoes a commit already shown as a
commit row (`commit <sha> — …` / `committed <sha> …`) is dropped, and
consecutive bullets with identical type + text + actor collapse into one row
with a `×N` counter. This is UI-only policy — the `cos_task_history` envelope
is unchanged, and MCP consumers still receive every event.

## Command palette (Cmd/Ctrl+K)

`CommandPalette` (mounted in `AppShell`, built on the shared `Modal`) reserves
Cmd/Ctrl+K to open a fuzzy jump-to over **projects** (`/api/hub/projects`),
**tasks** (`/api/board/list` cards) and **chat sessions** (`/api/cognition/chats`)
in the current project. Sources are fetched on open; the input filters them
(case-insensitive substring, pure `filterCommandItems`); ↑/↓ move the active row
and Enter navigates (project → its chat landing, task → the board, chat → that
session). The signature Linear/Vercel/Claude-desktop affordance; traces/full
search are a fast-follow.

## Attention model (tab badge + Notification API)

An autonomous agent runs long and then finishes or stalls — the human must not
have to stare at the tab. `AttentionBell` (mounted in `AppShell`) subscribes via
`useEventStream` to `dispatch-completed` / `agent-blocked` / `needs-input` and,
when the tab is **unfocused** (`document.hidden`), raises an unread count that
drives a tab-title badge (`(N) Coding OS Hub`), a favicon dot, and — once the
user has opted in — a `Notification`. A bell dropdown keeps an in-app activity
feed. The count clears on refocus (`focus` / `visibilitychange`). Only
`dispatch-completed` has a producer today; `agent-blocked` / `needs-input` are
subscribed forward-compatibly (dormant until the Stop/PreToolUse path emits
them — a fast-follow backend producer), so no event name is invented client-side.

## RTL readiness (app-level dir seam)

The Hub is LTR by default but RTL-ready (the owner authors Persian). A single
app-level seam — `applyHubDirection()` in
[src/core/web/ui/src/lib/direction.ts](../../src/core/web/ui/src/lib/direction.ts),
called once from `main.tsx` — sets `<html dir>` from `VITE_HUB_DIR` (default
`ltr`). Flipping the whole UI to RTL is therefore **config, not a rewrite**:
set `VITE_HUB_DIR=rtl` and rebuild. The visual layer is already direction-safe —
`index.css` ships `[dir="rtl"]` + the Vazirmatn font, and the primitives
(`Modal`, `SubNav`) use logical Tailwind utilities (`inset-*`, `justify-*`,
`*-inline-*`) that mirror automatically. User/agent-authored prose containers
use `dir="auto"` so a Persian message renders RTL even while the chrome stays
LTR.

## Onboarding readiness (chat-landing hero)

`GET /api/cognition/onboarding-status` tells the chat landing whether the
project still needs onboarding. It is **placeholder-scan first**: the scaffold
PRD (`docs/prd/01-snapshot-vision.md`) ships with `_TODO:` markers, so any
remaining `_TODO:` in `docs/prd/**` means onboarding is incomplete. An explicit
`.coding-os/onboarding.json` with `{"completed": true}` is an optional override
that short-circuits the scan. When `docs/prd/` has no scaffold at all the project
is treated as complete (nothing to onboard).

**One signal, by construction.** `cos init --summary` seeds the PRD from a
one-line intake, which would erase the very `_TODO:` markers the scan counts —
so the intake seeder *emits its own* `_TODO:` block for what a sentence cannot
answer (`setup.py::_INTAKE_TODOS`). A brand-new project therefore reads as
unauthored through the same mechanism as every other project, with no second
completion flag to keep in sync. Resist adding one: a parallel marker has to be
written by every future PRD-seeding path and expired by some heuristic, and a
timestamp heuristic in particular cannot work — init writes state files several
scaffold steps before it copies `docs/prd/`. `ChatLanding` renders a dismissible
`OnboardingCard` hero when `complete === false`; its CTA starts the docs-scoped
onboarder session (`/api/cognition/onboard`, TASK-246) so authoring is confined
to `docs/`. Dismissing it `POST`s `/api/cognition/onboarding-status/dismiss`,
which writes `{"completed": true, "source": "dismissed"}` — with the scan
already at zero placeholders, a render-only dismiss would return on every
reload, so the "no thanks" has to persist somewhere.

## Per-project hook/skill overrides (Config toggles)

Hooks are **live symlinks** shared by every project, so a per-project enable/
disable cannot live in the global `registry.yaml` (editing it de-armours every
consumer). Instead each project carries `.coding-os/hook-overrides.json`
(`{"disabled": ["<hook-id>", …]}`). Skill opt-outs live in the project's
`.coding-os.yaml::disabled_skills` list (one store, written by `cos skill
disable`) — there is no separate `skill-overrides.json`.

The SSOT is [src/cli/project_overrides.py](../../src/cli/project_overrides.py):
it reads the override, drops any **safety-category** hook (safety hooks are
NON-disableable — the Config UI greys them and the primitive refuses them), maps
the remaining ids → script basenames, and writes the derived runtime allowlist
`.coding-os/disabled-hook-scripts` (one safe-to-skip basename per line).

Enforcement is at **runtime** — the architecturally correct point for a shared
symlink (the same physical script serves all projects, so only a runtime check
can vary per project): `cos-env.sh`, sourced at the top of every hook, sees the
calling hook's basename in `disabled-hook-scripts` and `exit 0`s the hook before
its body runs. The check is a single `stat` when no override file exists (the
common case), and a safety hook can never appear in the derived list, so it can
never be skipped. Toggling a hook is instant — no re-render, no re-install.

**Skill overrides apply inline + at link time**: `cos skill disable <name>`
([src/cli/skill_commands.py](../../src/cli/skill_commands.py)) records the opt-out
in `.coding-os.yaml::disabled_skills` AND unlinks the skill's `SKILL.md` symlink
from every installed adapter immediately (no re-install needed). On a fresh
install / `cos update`, `install-adapter.sh` (step 6) re-reads the list via
`extract_disabled_skills.py` and skips + unlinks each disabled core/stack skill,
so the agent runtime stops loading its frontmatter description into every
session's system prompt (~150 tok per skill per session, paid again by every
subagent). Core and stack skills can both be disabled this way; re-enable with
`cos skill enable <name>`.

## Create a project from the UI (init route + wizard)

A user can scaffold a brand-new project from the Hub without the CLI. Two
hub-global endpoints back the **New Project** wizard on `HubHome`:

- `GET /api/hub/stacks` — the installable stack grid, data-driven from
  `src/templates/*/stack.yaml` via `load_stack_registry` (Rule 11 — no
  hardcoded stack list). Returns `{id, label, category, language}` per stack.
- `GET /api/hub/presets` / `GET /api/hub/adapters` /
  `GET /api/hub/skills` / `GET /api/hub/stacks/{id}/skills` — the wizard's
  read-only data sources (TASK-352/356/358): preset catalog, agent adapters,
  global skill catalog with provenance, and per-stack
  required/recommended/optional skill groups.
- `GET /api/hub/modules` — the subsystem catalog for the Composer's module
  chips, data-driven from `subsystems.yaml`. `hidden` modules are **excluded**
  (a toggle on a module that owns no hooks/tools is a no-op footgun), and the
  envelope carries `default_profile` + `default_disabled` — the disabled set of
  the registry's default profile — so the Composer can seed its chips to the
  profile a hand-typed `cos init` would produce. Without that seed the chips
  would render all-on while init silently applied the profile underneath.
- `POST /api/hub/registry/validate-init` — dry-run validation + merged-config
  preview (swimlane union + reported conflicts). Shares
  `_validate_init_inputs` with the real init route (SSOT) and writes nothing.
- `POST /api/hub/registry/init` — runs `cos init --name … --project-dir …
  [--preset … | --template …×N] --agent <a[,b,…]> --yes --no-index
  --graph-index --format json` in a subprocess with a timeout. `--no-index`
  skips the heavy doc-RAG embedding (model load ~15s); `--graph-index`
  **overrides** the fact that `--no-index` would otherwise also skip the
  graph, so a Composer-created project still gets a built knowledge graph
  (AST walk, no embedding model) and its Graph tab is populated from the
  first session — never an empty canvas (unless the graph module is
  disabled at create time via `--disable-module graph`, which skips the
  build and leaves the Graph tab empty until `cos graph-reindex`). The
  graph build is bounded by
  `COS_INIT_GRAPH_TIMEOUT` (default 180s); on a very large repo it degrades
  to a gracefully-empty graph plus a `cos graph-reindex` HINT rather than
  hard-failing init, and the create subprocess timeout has headroom over
  that cap so a slow build never truncates a half-created project. Both
  init and validate-init accept
  `agents: list[str]` (a project may host several adapters, e.g.
  `.claude/` + `.codex/`) with a single `agent: str` kept for back-compat;
  `_resolve_agents` merges + de-dupes them and the preview echoes the resolved
  list. It is the **highest-severity new
  surface** (writes the filesystem), so it sits behind the localhost security
  gate below, and validates via the same `_validate_init_inputs` before
  spawning. An empty name auto-generates a temp slug (`proj-<6hex>`,
  "don't know yet"); the wizard's description seeds
  `docs/_meta/project-description.md` (TASK-364 intake) and `extra_skills`
  land in `.coding-os.yaml`. `cos init` registers the project itself on a
  clean exit; a failed init leaves nothing (the partial target dir is removed).
  The JSON summary carries `slug` (the registered hub slug, empty under
  `--no-register`) — the field the create job returns and the SPA navigates
  by. The summary is pretty-printed, so any consumer parsing it must read the
  **whole trailing JSON object**, not the last single line of stdout.
- `PATCH /api/hub/registry/{slug}` — slug rename (temp slug → real name; path
  untouched), backed by `cli.registry.rename_project`.
- **Job-based create (TASK-362):** `POST /registry/init` with
  `background: true` returns `{job_id}` immediately; the job
  (`src/core/web/init_jobs.py`, in-process + thread-safe) streams ordered
  phases (`validate → scaffold → adapters → docs-seed → register`) and a
  bounded log over `GET /api/hub/init-jobs/{id}/events` (SSE — replay then
  follow, so a browser refresh reattaches), with
  `GET /api/hub/init-jobs/{id}` snapshots and
  `POST /api/hub/init-jobs/{id}/cancel` (terminates the subprocess and
  removes the partial scaffold, reported as `cleanup.removed_dir`). Funnel
  counters (`cos_init_jobs_total{status=…}`) render into `/metrics`. The
  sync (non-background) form stays for programmatic callers. The job id is
  server-side state, so the Composer parks it in `sessionStorage` and
  re-attaches through the snapshot endpoint on mount — a reload mid-scaffold
  rejoins the progress view instead of orphaning a running create.

**Composer (`OnboardingWizard.tsx`, TASK-419)** — a single screen replaces the
8-step wizard (TASK-358). Left column = choices (template preset/custom, name +
folder + a first-class description, and an *Advanced* disclosure for
multi-select agents + skills with tier/domain/description depth); right column =
a live "what you'll get" preview driven by `validate-init` (resolved stacks,
agents, board lanes as chips — not raw JSON, target path). The dominant path
(pick a preset → Create) is ~3 interactions. Stack-recommended *core* skills are
pre-selected into `extra_skills` (the scaffold only auto-links a stack's own
skill dirs, so curated core companions must ride `--skills`); unshipped
(`validated:false`) skills are filtered out of the selectable set. Built on the
shared `Modal` + `ActionPill` primitives and `--cos-*` tokens. The job-progress
view + cancel (TASK-362) are unchanged. **Module toggles at create (TASK-421):**
the Advanced section lists subsystem modules from `GET /api/hub/modules`
(`subsystems.yaml`); turning one off feeds `disabled_modules` →
`cos init --disable-module <id>` (kernel locked; the `tasks → docs` dependency
cascades in the UI and is re-checked by `set_module_enabled` at scaffold).
Modules stay adjustable post-create in Config.

**The chips are the whole truth (enable-module escape).** `cos init`
resolves `--profile` (default `standard`) and **unions** its disabled set with
every explicit `--disable-module`, so a route that omits `--profile` can only
ever *add* to what the user turned off — leaving a chip on would not turn that
module on. `--enable-module` is the authoritative escape from that union: it
force-enables a module (pulling its `depends_on` chain in with it) after the
profile merge, and contradicting an explicit `--disable-module` of the same id
is rejected. When the caller sends `disabled_modules`, the init route keeps the
registry default profile and emits `--enable-module` for each module the chips
kept on that the default profile would disable — `disabled_modules` stays the
single authority while the recorded provenance keeps the real profile name; the
Composer seeds its chips from `default_disabled` so the default result still
matches a hand-typed `cos init`. A caller that sends no `disabled_modules` gets
no module flags at all, so a bare API create and a bare `cos init` land on the
same registry default. Net effect: what the chips show is what the project
gets, in both directions.

The disabled set is **closed over dependents before it leaves the route**
(`subsystems.close_over_dependents`, shared with the CLI) — `set_module_enabled`
refuses rather than cascades, so an unclosed set would return `ok` for a project
that contradicts the request. CLI and panel therefore produce identical projects
from identical input.

**Project list never surfaces the global state dir.** `_derive_runtime_entry`
auto-lists the cwd as a project when it has `.coding-os/`, but `$HOME` and any
`.coding-os/` carrying the hub registry/pid (`registry.json` / `hub.pid` — the
global state dir, see § Three address spaces) are rejected, so the home dir
never appears as a phantom "live cwd" project.

## Localhost security gate (Origin/Host allowlist + CSRF)

> Full threat → control matrix (incl. the optional `COS_HUB_TOKEN` bearer
> mode and the init-argv allowlist): [hub-threat-model.md](hub-threat-model.md).

The hub binds `127.0.0.1` but is **unauthenticated** — any page the user's
browser visits can issue requests at `127.0.0.1:9188`. Once mutation routes
exist (registry add/scan/gc, and the filesystem-scaffolding `init` route),
two browser-mediated threats apply: **DNS rebinding** (a page on `evil.com`
rebinds its hostname to 127.0.0.1) and **CSRF** (a drive-by page POSTs using
the user's browser). `SecurityGateMiddleware` ([src/core/web/security.py](../../src/core/web/security.py)) closes both.

**Engagement rule — browser-evidence-gated.** The gate only engages for
requests that carry browser-origin evidence (an `Origin` or `Referer`
header). Non-browser clients (curl, server-to-server, MCP, the test client)
never present those headers and are *not* the CSRF/rebinding vector, so they
pass through untouched. This is why adding the gate breaks no existing
server-side test.

| Check | Applies to | Rule |
|---|---|---|
| **Origin allowlist** | state-changing methods (POST/PUT/PATCH/DELETE) on `/api/*` | if `Origin` is present, its hostname must be in the localhost allowlist (`localhost` / `127.0.0.1` / `::1` + `COS_WEB_ALLOWED_HOSTS`) → else `403` |
| **Referer fallback** | same | if `Origin` is absent but `Referer` present, the `Referer` hostname must be allowlisted → else `403` |
| **Host allowlist** | any request carrying Origin/Referer | the `Host` header hostname must be allowlisted (DNS-rebinding defense — a rebound page sends `Host: evil.com`) → else `403` |
| **CSRF double-submit** | state-changing methods | the gate issues a readable `cos_csrf` cookie (SameSite=Lax) on responses; when that cookie is present on a request, the `X-CSRF-Token` header must echo it → else `403`. The SPA's `api-client.ts` reads the cookie and sends the header automatically. |
| **Bearer on reads (non-loopback)** | `GET /api/*` when `COS_HUB_TOKEN` is set AND the resolved `Host` is non-loopback | `Authorization: Bearer <token>` required → else `401` (constant-time compare). A remotely-reachable hub otherwise serves the whole code graph unauthenticated. Loopback reads stay open + byte-unchanged; mutations require the bearer regardless of host (TASK-487). |

The Origin allowlist is the cross-origin *guarantee*; the CSRF token is
same-origin defense-in-depth (it engages once the cookie exists, i.e. in the
same-origin production build — in cross-origin dev `:5173→:9188` the cookie
is not sent, and the Origin allowlist already vouches for `:5173`).

Escape hatch: `COS_WEB_CORS_ALLOW_ALL=1` (the existing wide-open opt-in) also
disables the security gate, for the rare non-localhost deploy where the
operator has accepted the risk.

## Propagation matrix — edit X, how does it reach consumer projects?

| Change | Propagates to the meta repo itself | Propagates to consumer projects |
|---|---|---|
| `src/core/hooks/*.sh`, `src/core/rules/**`, `src/core/skills/**`, `src/core/commands/**` | instantly (symlinked by `install.sh`) | instantly (same symlinks in every project) |
| `src/core/hooks/registry.yaml` | `make sync` (re-renders `src/adapters/*/[settings\|hooks].template.json`) | `cos sync-all` (calls each adapter's `install.sh` per project) |
| `src/adapters/<agent>/adapter.yaml` field | `make sync` | `cos sync-all` |
| `src/core/thinking_os/database.py` schema (new migration) | next `cos`/`hub` invocation runs `init_db` | `cos sync-all` forces `init_db` on every project's DB |
| `src/core/web/ui/src/**` (SPA source) | `make ui-build` → `dist/` → hub serves new bundle on next request (hard-refresh browser) | same — all projects share one SPA bundle served by the hub |
| `src/core/web/routes/**`, `src/core/graph_os/**`, `src/core/thinking_os/**`, `src/core/board_os/**` (any code the hub imports **in-process**) | hub auto-reloads only with `--reload`; otherwise `cos hub restart` — staleness is detected by `cos hub status` / `cos doctor` (`hub.code_fresh`) and auto-bounced by `cos update` | same |
| `src/cli/**` | `uv tool install --editable .` pointed at this repo, so next `cos` invocation picks it up | same |

## "I edited the UI, why don't I see it?"

Three things must line up:

1. **Build** — `src/core/web/ui/src/` is TypeScript source. The browser sees
   `src/core/web/ui/dist/`. Run `make ui-build` (≈3s) OR keep `make ui-dev`
   running in a separate terminal (HMR on 5173).
2. **Hub is up** — `cos hub status` must show `running`. The hub looks for
   `dist/` on every request, so a build is served on the next request without
   a restart. While `dist/` is missing (never built, or `node_modules/` + `dist/`
   wiped by a cleanup), every non-`/api` path answers `503` with the
   `make ui-build` instruction rather than a JSON `404`.
3. **Browser cache** — hard-refresh (Cmd/Ctrl-Shift-R). Bundle names are
   content-hashed (`index-<hash>.js`) so regular reloads pick up new
   bundles automatically, but service-worker-like caches warrant a
   hard-refresh during iteration.

`~/.coding-os/` never enters this loop. It is state, not code.

## Hub serves in-process core — staleness detection

The hub is one long-running process that imports `graph_os`, `web`,
`thinking_os`, and `board_os` **in-process** and serves the Graph tab +
`cos_*` endpoints for *every* registered project from those imports.
Python loads each module once at process start and never reloads a live
module, so a fix to core code (e.g. a `graph_os` edge-type validation
bug) only reaches consumers **after the hub restarts** — until then the
hub keeps serving the pre-fix code to all projects. This is the most
common "I fixed it but it's still broken" trap.

Three mechanisms close the gap so a consumer (a regular user, not the
meta-developer) never has to hunt for it:

- **`cos hub status`** prints a stale-code warning when the newest core
  `*.py` mtime is newer than the hub's start time (the `hub.pid` mtime,
  rewritten on every start/restart), naming `cos hub restart`.
- **`cos doctor`** surfaces the same signal as the `hub.code_fresh`
  check — WARN when stale, PASS when fresh or when no hub is running
  (never a false positive). The staleness predicate is the single SSOT
  helper `cli/hub_commands.py::_hub_code_is_stale()`, reused by status,
  doctor, and update.
- **`cos update`** auto-restarts a running, now-stale hub at the end of
  a non-dry-run, so the act of updating a project also makes the fresh
  core live for the Graph tab + tools.

Scope: only `*.py` the hub imports in-process counts (the helper walks
`cli/_resources.core_dir()`, skipping `tests/` and `__pycache__`). Hook
`.sh` files are live symlinks read per-invocation, not in-process, so
they are never part of this signal.

**Dev auto-reload** — `cos hub start --reload` runs uvicorn with
`reload=True` and `reload_dirs` scoped to `core_dir()` (not the whole
repo, which would storm on doc/test edits), so a meta-developer's core
edits go live with no manual restart. Reload mode drops a `hub.reload`
marker next to `hub.pid`; while it is present `_hub_code_is_stale()`
short-circuits to *fresh*, so `cos hub status` / `cos doctor` /
`cos update` never false-positive on a hub that already auto-reloads.
`cos hub restart` and the `cos update` auto-restart return the hub to
normal (non-reload) mode — reload is an explicit per-start dev opt-in,
not for a production/service hub.

## Symlink health

Every consumer project's `.claude/hooks/*.sh` /
`.codex/hooks/*.sh` is a symlink to `src/core/hooks/*.sh` in this meta repo.
Edits here reach every project **instantly** — no `cos update` needed.

**Stack rules are linked like core rules.** `src/templates/<stack>/rules/*.md`
lands in the agent's rules dir as `<stack>-<file>.md`, a link to its template
(`_apply_template`). A clone-ready project turns that link into a managed copy
recorded in `managed-files.json` with its sha256, the same path every other
asset takes, so no second copy of the template is kept anywhere. (A community
overlay stack under `~/.coding-os/templates` is outside the install, where no
clone can follow a link, so its rules are copied once and stay the project's.)

- **untouched** — `cos update` runs on plain links (`delocalize`), so the copy
  becomes a link again and is re-copied from the current template;
- **edited** — its digest no longer matches, it is recorded `owned` and stays,
  and `cos doctor`'s `stack.rules_fresh` reports it;
- **deleted** — its record is dropped and nothing re-creates it. `cos update`
  never adds a stack rule (its diff skips links into `src/templates/`), because
  a missing one is indistinguishable from one the project removed on purpose.

`cos update --dry-run` lists no stack-rule work: the refresh is the link round
trip, which a dry run skips. `cos remove-stack` deletes the stack's rules,
edited or not; copy an edited rule elsewhere first.

Installs from before this kept a byte-exact mirror under
`.coding-os/src/templates/<stack>/`. `cos update` uses it one last time: a copy
equal to its mirror (or to the template) becomes a link, any other is the
project's own and stays, and the mirror is deleted. An install whose mirror is already gone has no baseline, so its plain copies stay the project's own; an overlay stack's rule is never linked.

If the meta repo is moved, those symlinks become dangling. Detect and
repair:

```bash
cos hub status                # summary line will say "Symlink health: broken in [...]"
cos sync-doctor               # per-project JSON report
cos sync-doctor --repair      # re-run install.sh on each broken project
```

Three resilience layers back this contract (TASK-346):

- **Passive nudge** — every `cos` invocation inside a consumer project
  probes the agent dirs for dangling symlinks (fail-open, one stderr
  line) and prints the `cos sync-doctor --repair` command when found.
- **`cos update` self-heal** — after re-linking, update prunes symlinks
  still dangling (obsolete targets from a moved/removed source) and
  warns on core-version drift (stamped `core-version.json` vs the
  installed core, same signal as `cos doctor`).
- **Install-mode-safe roots** — `cli/update.py` and `cli/sync_all.py`
  resolve the bundled core/adapters/templates trees via
  `cli/_resources.py` (importlib), not `Path(__file__)` hops, so they
  work under editable installs, wheels, and post-move reinstalls alike.

## Commands cheat-sheet

| Task | Command |
|---|---|
| Start the hub (first time) | `cos hub start` |
| Start with dev auto-reload (watches `core_dir`) | `cos hub start --reload` |
| Stop / restart | `cos hub stop` then `cos hub start` (or `cos hub restart`) |
| Status + meta repo + symlink health + code-staleness | `cos hub status` |
| Tail hub log | `cos hub logs -n 100` |
| Run as background service | `cos service install` (launchd / systemd user) |
| List registered projects | `cos registry list` |
| Add an existing project | `cos registry add <path>` |
| Discover projects on disk | `cos registry scan <root>` |
| Prune dead entries | `cos registry gc` |
| Remove a project | `cos registry remove <slug>` |
| Push edits to every registered project | `cos sync-all` |
| Fix broken symlinks | `cos sync-doctor --repair` |
| SPA iteration (HMR) | `make ui-dev` (→ http://127.0.0.1:5173) |
| SPA production build | `make ui-build` |

## Why this split makes sense

- **Code lives with the repo** so git history is the single source of truth
  and `uv tool install --editable .` gives you zero-copy development.
- **Hub state** is a per-user singleton — one registry, one daemon, one
  browser tab — but the registry is just a list of pointers, no data.
- **Project state** stays in each project because agents mutate it
  constantly (sessions, task history, hook log) and those mutations
  must not escape the project boundary.

The result: you edit `src/core/**`, every registered project sees it via
symlink or `cos sync-all`; you edit `src/core/web/ui/**`, one SPA build
updates every project's panel. No fanned-out `.coding-os/` copies to
keep in sync.

## Docker deployment (Hub layer)

Moved from the README (kept there in summary form). The Hub container
reads the host's projects via a read-only bind mount plus the host's
registry file, so absolute paths stay valid inside the container.

### Auto-discovery

```bash
# (a) On the host, register projects via the native CLI:
cos registry scan ~              # walks $HOME, prints every .coding-os/
cos registry scan ~ --register   # register everything it finds
cos registry add ~/projects/my-shop

# (b) Or from the Hub UI: 'Add project' → paste a host path → the Hub
#     validates via /api/hub/registry/add.
```

No container restart needed after registry changes — the registry file
is re-read on every `/api/hub/projects` request.

### Narrowing the mount

`$HOME` is the convenient default but broader than production wants;
mount only a projects directory: `SCAN_ROOT=$HOME/projects docker compose up`.

### Manual `docker run` (no compose)

```bash
docker build -t coding-os-hub .
docker run --rm -p 9188:9188 \
  -e COS_REGISTRY_PATH=/host/.config/coding-os/registry.json \
  -v "$HOME:$HOME:ro" \
  -v "$HOME:/host:ro" \
  -v cos-state:/app/.coding-os \
  coding-os-hub
```

Hub state (SQLite, traces) lives in the `cos-state` named volume and
survives `down` / `up`.
