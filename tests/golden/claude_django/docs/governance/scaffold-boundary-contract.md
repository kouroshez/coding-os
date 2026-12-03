<!-- domain:DOCS | layer:policy | ssot:true | updated:2026-12-03 -->
# Scaffold Boundary Contract

> P: What `.coding-os/scaffold-boundary.yaml` holds, how it is kept current, and what it blocks — so no stack writes into a subtree another stack forbids and none owns.
> R: Debugging a `boundary` block, adding or removing a stack, or auditing cross-stack imports.
> S: Authoring code inside one stack — read that stack's `anatomy.md` instead.
> N: [docs-system.md](docs-system.md)

> Nav: [Governance Index](./00-index.md)

---

## The file

`.coding-os/scaffold-boundary.yaml` lists every installed stack with four fields:

| Field | Meaning |
|---|---|
| `roots` | The subtrees the stack owns, e.g. `src/backend/`. |
| `file_patterns` | The files the stack writes, e.g. `src/backend/**/*.py`; a file inside a root that no pattern matches is the root's stack's too. Neither a pattern nor a root reaches a forbid more precise than its own base, and a sibling service's source file stays foreign. |
| `imports_from` | Where its code may import from; cross-stack code meets only in `src/shared/`. |
| `forbids_writing_in` | Subtrees it must never write, e.g. a frontend stack forbids `src/mobile/`. A forbid blocks only a subtree no installed stack owns: outside `src/services/` it is not a lane check between an installed frontend and backend. |

Two stacks that declare the same root (two backends) are each placed under `src/services/<id>/` at `cos init`, and each forbids the other's service root. `cos add-stack` refuses a stack whose root is already taken, because it never moves existing code.

## How it stays current

`cos init`, `cos add-stack`, `cos remove-stack` and `cos update` rebuild the file from the installed stacks. It is generated: edit a stack's boundary by changing the stack, never this file. It is committed, so a clone enforces the same boundary.

## What it blocks

The `enforce-scaffold-boundary` hook runs before every Write or Edit. It blocks a write into a subtree some stack forbids when no installed stack owns that path. Nothing is enforced when the file is missing; a project that predates it gets it back with `cos update`. A check that cannot run is skipped with a warning and its reason in `cos hooks-log`: a file that does not parse or cannot be read, a Python without PyYAML, or a path outside the project.
