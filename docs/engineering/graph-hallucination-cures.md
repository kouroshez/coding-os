<!-- domain:ALL | layer:engineering | ssot:true | updated:2026-12-03 -->
# Graph-OS — Hallucination Cures & Token Economics

> P: Catalogue every category of agent hallucination / blind-spot the
>    knowledge graph subsystem eliminates, mapped to the exact `cos_graph_*`
>    tool that prevents it, with token-economics rationale.
> R: Routing decisions, post-mortem analysis, deciding when graph_os is
>    cheaper than read+grep.
> S: Designing new graph extractors. See `docs/engineering/graph_os-queries.md`.
> N: [graph_os-queries.md](graph_os-queries.md), [graph-use-cases.md](graph-use-cases.md), [src/core/skills/graph-explorer/SKILL.md](../../src/core/skills/graph-explorer/SKILL.md)

> Nav: [Section Index](./00-index.md) | [Docs Index](../00-index.md)

The four cures called out in agent guidance (`references`, `rename_plan`,
`contracts`, `impact`) are a small slice of the surface. The full list
below is the source of truth for **why** an agent should reach for the
graph instead of grep + Read + guess.

## Decision principle

> **Read the graph before reading the file.**
> A graph query (200–500 tokens of structured output) is up to **10×
> cheaper** than reading 5–10 candidate files (5–50K tokens of raw
> source) when the question is *structural* ("who, where, what
> connects, what breaks").

Use file Read **only** for the 1–3 files the graph tells you matter.

## Hallucination → Cure matrix (22 tools)

> **Rule #0 — resolve before querying.** All `cos_graph_*` tools that accept a `uid` parameter
> require a fully-qualified UID (`code:file:<path>`, `code:function:<path>::<name>`, etc.).
> `cos_graph_context` also accepts raw paths and fuzzy labels; most others do not.
> **Always call `cos_graph_resolve(q)` first** when you don't have an exact uid.
> Raw repo paths passed directly to `cos_graph_impact` / `cos_graph_references` /
> `cos_graph_rename_plan` silently return empty results — the single highest-confidence
> hallucination pattern in this repo (agent belief score 0.93).
>
> **W7.2 transparency**: when a bare identifier (no path / no uid prefix) is
> passed and the tool's FTS5 fallback picks a label match, the response sets
> `meta.resolved_from: "fuzzy_fts5"` so the agent can detect the silent
> hijack and re-issue with an explicit uid if the match is wrong. The pre-W7.2
> behavior returned a plausible-but-wrong symbol with no signal — agents
> mistakenly acted on the wrong blast radius. See `docs/engineering/mcp-error-envelope.md`.

| # | Hallucination / blind-spot | Why it happens | Cure | Token win |
|---|---|---|---|---|
| 0 | "I'll pass a raw path to cos_graph_impact and expect results." | Tool accepts a `uid` parameter; raw paths like `src/core/foo.py` are NOT auto-resolved in most graph tools. | `cos_graph_resolve(q)` → get canonical uid → call target tool | One resolve (~100 tok) vs. repeated empty-result retries |
| 1 | "I'll grep for callers and hope the variants match." | Identifier appears as `foo`, `foo()`, `"foo"`, `foo_bar`, … | `cos_graph_references(uid)` | One call vs. 4 grep variants × Read of each hit |
| 2 | "Renaming this will only affect this file." | Doc refs, test fixtures, string literals, error messages stay invisible to grep | `cos_graph_rename_plan(uid, new_name)` | Pre-classified rename targets vs. iterative grep cycles |
| 3 | "I think this function is unused." | False — used reflectively, via decorator, or via dynamic dispatch | `cos_graph_references(uid)` returning `count=0` is the **only** authoritative dead-code signal | Avoids deleting load-bearing code (catastrophic miss) |
| 4 | "Where is this endpoint registered?" | Routes split across decorator + router + middleware | `cos_graph_contracts(kinds=["http"])` | One call vs. multi-file Read of router + apps |
| 5 | "What MCP tools exist?" | Tools registered via decorators in 12+ files | `cos_graph_contracts(kinds=["mcp"])` | Authoritative list vs. brittle grep `@mcp.tool` |
| 6 | "Which files will my change break?" | Transitive dependents invisible to grep | `cos_graph_impact(uid, depth=3)` | Risk-tiered groups vs. unbounded BFS by hand |
| 7 | "Is this similar to another helper?" | Code dedup misses near-duplicates | `cos_graph_similar(uid, top_k=5)` — copies of the body (`clone_type` `exact` / `renamed`; for a file, files sharing its symbols or `identical`) rank first, then semantic neighbours | Surfaces refactor candidates with similarity score |
| 8 | "How does data flow from entry X to result Y?" | Multi-hop call chain is hard to trace by reading | `cos_graph_trace(entry_uid)` or `cos_graph_path(src, tgt)` | Single ordered walk vs. recursive Read-and-grep |
| 9 | "Did anything I just changed affect graph nodes I care about?" | Diff-vs-graph mapping by hand is error-prone | `cos_graph_detect_changes(files=[...])` | Pre-commit, regen-aware blast radius |
| 10 | "Which functions are entry points (HTTP, CLI, MCP, jobs)?" | Entry points scattered across patterns | `cos_graph_entrypoints()` returns scored candidates (test functions excluded by default — pass `kind="test"` to include them) | Prevents "no main found" planning waste |
| 11 | "What are the natural subsystems / clusters in this codebase?" | New repos look monolithic until you map them | `cos_graph_communities()` (Louvain) | Onboarding map without manual archaeology |
| 12 | "Which symbols are hubs — high blast-radius?" | High-degree nodes feel ordinary in source | `cos_graph_centrality(metric="degree"|"betweenness")` — degree counts behavioural edges (calls/imports/constructs/…) by default so code chokepoints surface, not containment hubs; pass `include_structural=True` for raw all-edge degree | Prioritises review on actual chokepoints |
| 13 | "Which symbol matters most for this query?" | Naive top-k by name match is noisy | `cos_graph_ranking(query=...)` (PageRank, personalised) | Better than fuzzy filename match |
| 14 | "Find me anything that mentions X." | Plain grep buries you in test fixtures + docs | `cos_graph_query(q)` (label + docstring search, kind-filtered) | Filtered to structural matches |
| 15 | "Show me the surrounding context before I edit." | Read 1 file at a time, lose the connections | `cos_graph_context(uid, depth=1)` | One subgraph vs. Read of N neighbours |
| 16 | "Sketch this subsystem." | Mermaid by hand drifts from reality | `cos_graph_export(format="mermaid", root_uid=...)` | Always-fresh diagram, copy-pasteable |
| 17 | "Is the graph itself healthy / why are answers stale?" | Backend selection / extractor breakage hides | `cos_graph_doctor()` — orphans split into `orphaned_inrepo` (real bugs) vs `orphaned_external_unresolved` (info-only stdlib stubs), `malformed_uid_path` (extractor over-capture: `../`, backtick, whitespace), `stale_paths` (deleted files), dangling edges, duplicates. The `orphaned_external_unresolved` issue carries a per-prefix `breakdown` (`external_unresolved` / `external_other` / `identifier_stub`) so the count isn't misread as all-unresolved. `fix=True` deletes stale + malformed + dangling. | One health snapshot vs. SQL spelunking |
| 18 | "Where does this npm/pypi/crates dep come from?" | Config files (package.json / pyproject.toml / Cargo.toml / tsconfig.json / mcp.json / settings.json) were invisible to the graph before 9bee865 — agents had to read each file by hand | `cos_graph_query` now finds `npm:package:<n>`, `pypi:package:<n>`, `crates:package:<n>`, `mcp:server:<n>` directly; `cos_graph_references(uid)` traces back to the declaring config file | One graph hop vs. multi-file Read + manual JSON/TOML parse |
| 19 | "I *think* this symbol is unused — safe to delete." | Eyeballing imports misses reflective / decorator / dynamic callers; grep can't tell test-only from prod use | `cos_graph_dead_code()` — in-repo symbols with zero *non-test* inbound refs; the only authoritative dead-code list | One ranked list vs. per-symbol grep + judgement call |
| 20 | "Is there a circular import lurking?" | Cycles span ≥3 modules; no single file shows the loop | `cos_graph_cycles(scope="imports")` — strongly-connected components ≥2 (design smell); `scope="calls"` for recursion clusters | One SCC pass vs. manual import-trace across modules |
| 22 | "The graph answered completely, so the answer is current." | A truncation flag works because the harness knows it truncated. Staleness has no equivalent: the graph is complete against its own model and the model is behind the tree, so nothing is flagged | `cos_graph_stale_files()` — indexed files committed since the index read them whose content no longer matches what it read, plus the index age | One list vs. no signal at all |
| 21 | "What's untested before I refactor?" | Coverage tools need a run; grep can't map test→subject edges | `cos_graph_test_gap()` — prod fn/method/class with zero inbound edge from any test source | One list vs. cross-referencing tests by hand |
| 22 | "What does this PR/commit-range actually touch?" | `git diff` shows lines, not the blast radius of the changed symbols | `cos_graph_diff(base, head)` — changed files → affected symbols → downstream consumers + risk level | One envelope vs. diff-read + manual impact tracing |
| 23 | "`references` returned 0, so nothing points at this." | With no `kinds`, the tool picks defaults **per node kind**. A kind with no entry in that map falls back to the *code* edge types (`calls`/`accesses_field`/`imports`/`references_doc`) — a complete query of the wrong edges. `result_truncated` is `false`, so the zero looks authoritative. Eight kinds (`rule`, `skill`, `task`, `route`, `tool`, `event`, `dependency`, `contract`) answered 0 while holding 1,538 inbound edges. | The map now covers those kinds. **Read `meta.zero_from_kind_filter`**: when `true`, `meta.edge_types_present` names the edge types that do point at the node — re-query with those. Absent on a genuine orphan, which is the only zero you may act on (row 3). | Prevents deleting or mis-scoping a node the graph does know about |
| 24 | "This shared module is the only copy." | A file copied into a second app or package keeps working, so nothing flags it; the copies then drift apart one fix at a time | `cos_graph_duplicates(scope=...)` — clone groups from per-declaration body fingerprints (exact, or with names and constants renamed — a variable or enum must keep its values, so same-shaped data tables are no clone; bodies under 50 tokens are ignored), files sharing most of their symbols, byte-identical files, and with `fragments=true` a block copied inside otherwise different code (50 tokens or more) | One list vs. no signal at all |
| 25 | "I added the call, so the import is there." | A missing import raises nothing until that line runs, and an agent edits faster than it runs code | `cos_graph_undefined(scope=...)` — names used but never defined or imported, per file and line, and a Go module imported without a `require` (or required and never imported); `cos_graph_detect_changes` lists them for the files just edited | One check vs. a crash at runtime |

## Tool by intent

| Intent | First-call tool |
|---|---|
| **Resolve a name/path to a uid** | **`cos_graph_resolve`** ← start here when uid unknown |
| Find by name / label | `cos_graph_query` |
| Surrounding subgraph | `cos_graph_context` |
| Who references this | `cos_graph_references` |
| Blast radius (downstream) | `cos_graph_impact direction=downstream` |
| Blast radius (upstream) | `cos_graph_impact direction=upstream` |
| Plan a rename | `cos_graph_rename_plan` |
| Pre-commit diff impact | `cos_graph_detect_changes` |
| Forward execution walk | `cos_graph_trace` |
| Shortest connecting path | `cos_graph_path` |
| Find similar code (node→node) | `cos_graph_similar` |
| Find copy-pasted code (repo-wide) | `cos_graph_duplicates` |
| Find forgotten imports / undefined names | `cos_graph_undefined` |
| Find code by free-text description | `cos_graph_search` (hybrid: semantic + FTS5 + centrality) |
| API/contract surface | `cos_graph_contracts` |
| Entry-point discovery | `cos_graph_entrypoints` |
| Subsystem clusters | `cos_graph_communities` |
| Hub / chokepoint nodes | `cos_graph_centrality` |
| Importance ranking | `cos_graph_ranking` |
| Diagram export | `cos_graph_export` |
| Health snapshot | `cos_graph_doctor` |

## Token economics (concrete numbers)

Savings are measured against three named baselines on public repos, and both the
tables and the cases where the graph *loses* live in one place:
[third-party-token-bench.md](third-party-token-bench.md). The short version:

- `references` and `rename_plan` run **75–82% cheaper** than a competent
  grep-then-read across four repos from 36 to 3,317 files.
- `impact(depth=3)` is size-dependent and can cost more than reading on a
  mid-size repo (**−6.8%** on fastapi).
- Against bare `grep` output on a small repo, the graph loses outright.

Per-call absolute costs, for budgeting a turn, are in
[graph-use-cases.md § K](graph-use-cases.md). What the tokens buy that grep
cannot sell you is the subject of this document: a `total_count` and typed
edges, so the agent knows whether it has the whole answer.

## Anti-patterns (do not)

- **Skip the graph because "I already know the codebase."** Memory drifts; the
  graph is HEAD-of-tree truth. Use `cos_graph_doctor` if unsure of freshness.
- **Run grep first, graph second.** Grep is a fallback for **string literals
  not in the graph** (comments, error messages). For symbols, graph is canonical.
- **Use only one tool family.** Graph for "what connects?", `cos_doc_search`
  for "what's the spec?", `.agents/memory/MEMORY.md` for "have I solved this?".
- **`meta.backend_fallback` is informational only.** SQLite is the sole
  backend (Kùzu retired 2026-05-18, ADR-0002); the flag is reserved for a
  future graph-native store and is currently always false — treat it as a no-op.

## Hook-level enforcement

| Trigger | Hook | Behavior |
|---|---|---|
| Edit on file in `rag-config.yaml::graph.enforce_context_on` glob | `enforce-graph-context.sh` | Warn (or block in strict) until `.graph-context-<uid>` marker exists |
| Identifier-rename-shaped Edit | `enforce-rename-plan.sh` | Warn (or block) without a prior `cos_graph_rename_plan` marker |
| Empty graph at SessionStart | `warn-graph-empty.sh` | One-shot SessionStart warning |
| Bulk shell ops (mv/rm/git checkout) | `auto-reindex-shell-ops.sh` | Schedule background re-index |
| UserPromptSubmit with structural keywords | `nudge-graph-os.sh` | One-line discovery nudge with the right tool name |

## Roles that mandate graph use

The Compose-Chain dispatcher loads these roles for COMPLICATED+ tasks; each
role's allowed tool list pins specific graph tools:

| Role | Pinned graph tools |
|---|---|
| analyst | `cos_graph_query`, `cos_graph_context` |
| architect | `cos_graph_query`, `cos_graph_impact`, `cos_graph_contracts` |
| debugger | `cos_graph_trace`, `cos_graph_references`, `cos_graph_impact` |
| deployer | `cos_graph_contracts` |
| implementer | `cos_graph_references`, `cos_graph_context` |
| observer | `cos_graph_contracts` |
| refactorer | `cos_graph_similar`, `cos_graph_impact`, `cos_graph_context` |
| researcher | `cos_graph_query` |
| reviewer | `cos_graph_references`, `cos_graph_trace` |
| security_auditor | `cos_graph_contracts`, `cos_graph_references` |

Source of truth: `src/core/thinking_os/roles/*.yaml`.
