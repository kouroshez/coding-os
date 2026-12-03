<!-- domain:DOCS | layer:policy | ssot:true | updated:2026-05-13 -->
# Scaffold Boundary Contract

> P: Defines `src/templates/<stack>/scaffold-boundary.yaml` — machine-readable subtree isolation rules so multi-stack projects (`src/mobile/` + `src/backend/` + `src/frontend/`) can never write outside their lane.
> R: Adding a new stack, debugging a `boundary mismatch` block, or auditing cross-stack import discipline.
> S: Authoring code — read the per-stack `anatomy.md` instead.
> N: [anatomy-contract.md](anatomy-contract.md), [docs-system.md](docs-system.md)

> Nav: [Governance Index](./00-index.md)

---

## File location

```
src/templates/<stack>/scaffold-boundary.yaml
```

One file per stack. Ships alongside `stack.yaml`. The aggregator merges every installed stack's boundary into the consumer project's `.coding-os/scaffold-boundary.yaml` whenever the stack set changes.

## Schema

```yaml
version: 1
stack: <stack-id>            # MUST equal stack.yaml::id
roots:                       # Subtree(s) this stack owns. Relative to project root.
  - <path>/                  # Trailing slash required. Conventionally under src/.
file_patterns:               # Globs the stack OWNS (and only this stack may write).
  - "**/*.<ext>"
imports_from:                # Other-stack subtrees this stack MAY import from (read-only).
  - <path>/
forbids_writing_in:          # Other-stack subtrees this stack MUST NEVER write to.
  - <path>/
notes:                       # Optional free-text.
  - <one-line>
```

Every field is required EXCEPT `notes`. Empty arrays (`forbids_writing_in: []`) are accepted; missing keys are rejected by the parser.

## Field semantics

### `version`

Always `1` for now. Bump only if the schema changes incompatibly; old consumer projects pin their boundary file's version.

### `stack`

The stack id from `stack.yaml::id`. Validation: `re.fullmatch(r"[a-z0-9][a-z0-9-]{0,30}", stack)`. The aggregator rejects mismatches.

### `roots`

The directory (or directories) the stack writes into. A multi-stack project has each stack in its own root under `src/`:

```
project/
  src/mobile/        ← react-native root
  src/backend/       ← go-fiber root
  src/frontend/      ← nextjs root
  src/shared/        ← imports_from target (cross-stack types/contracts)
```

A stack may declare multiple roots only when it legitimately produces files in disjoint trees. Two stacks claiming the same root are each placed under `src/services/<id>/` at `cos init`; `cos add-stack` refuses one, because it never moves existing code.

### `file_patterns`

Globs whose match implies "this stack owns this file." `enforce-skill.sh` uses these to pick the matching skill on every Write/Edit. Typical:

| Stack | file_patterns |
|---|---|
| nextjs | `src/frontend/**/*.{ts,tsx,js,jsx}` |
| react-native | `src/mobile/**/*.{ts,tsx}` |
| django | `src/backend/**/*.py` |
| go-fiber | `src/backend/**/*.go` |
| fastapi (beside django) | `src/services/fastapi/**/*.py` |

When two stacks could match (e.g. fastapi + django both want `**/*.py`), disambiguate with a more specific root prefix.

### `imports_from`

Whitelist of subtrees this stack's source may IMPORT from. Empty list = no cross-stack imports allowed. Standard convention:

```yaml
imports_from:
  - src/shared/        # cross-stack types / contracts
  - src/shared/types/
```

Avoid listing other stack roots here. If your react-native code needs go types, add a contract layer in `src/shared/` instead.

### `forbids_writing_in`

Hard list of subtrees this stack must never write to. PreToolUse Write/Edit hook blocks. Typical:

```yaml
# nextjs/scaffold-boundary.yaml
forbids_writing_in:
  - src/mobile/
  - src/backend/
```

If the agent's active stack-skill is `nextjs-react` and it tries to Write `src/backend/api.go`, the hook blocks with:

```
BLOCKED: stack 'nextjs' cannot write to src/backend/. Boundary defined at:
  src/templates/nextjs/scaffold-boundary.yaml::forbids_writing_in
Switch to the right skill or open a multi-stack task.
```

## Aggregation

`cos init`, `cos add-stack`, `cos remove-stack` and `cos update` rebuild the consumer's `.coding-os/scaffold-boundary.yaml` from the installed stacks (`materialize_commands` → `_aggregate_scaffold_boundaries`). The CLI:

1. Reads each installed stack's `scaffold-boundary.yaml`.
2. Places stacks that share a root under `src/services/<id>/` and adds a wall: each forbids the other's service root.
3. Rejects two stacks that still claim one root, and warns on a forbid naming a root no stack declares.
4. Writes the merged file, which the project commits so a clone enforces the same boundary.

The consumer project's hook reads `.coding-os/scaffold-boundary.yaml` at runtime; it does not re-read the meta-repo.

## Hook integration

`enforce-scaffold-boundary.sh` (PreToolUse Write|Edit) runs `_enforce_scaffold_boundary.py` with the interpreter `cos` itself uses:

```
on Write/Edit of <path>:
  owner = the installed stack whose roots/file_patterns hold <path>
  if no owner and <path> is under some stack's forbids_writing_in:
    BLOCK
  otherwise allow  (also when the file is missing or does not parse)
```

The hook is fire-and-forget for WARN, BLOCK for forbids — never silent.

## Authoring rules

- One file per stack. Multi-stack rules belong in the consumer project's aggregated copy.
- Use forward-slash paths even on Windows hosts.
- `roots` MUST end with `/` and conventionally start with `src/`; file_patterns MUST be globs.
- Every `forbids_writing_in` entry MUST appear as a `roots` entry in another installed stack — otherwise the rule is unreachable.

## Validation

`tests/test_anatomy_contract.py` runs on every PR and asserts:

- Every `src/templates/<stack>/scaffold-boundary.yaml` parses as YAML.
- Required keys present; types match.
- `stack` field equals enclosing dir name.
- No two stacks share a root.
- No `forbids_writing_in` entry references a path no installed stack owns.

## Adding a stack

1. Drop `src/templates/<stack>/scaffold-boundary.yaml` per schema above.
2. Run `pytest tests/test_anatomy_contract.py -q` to verify.
3. Run `make manifest-regen` so `src/core/scaffold_manifest.json` picks the new stack up.
4. Run a smoke `cos init -t <stack> --debug` to confirm aggregation works.
