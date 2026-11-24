---
name: "prizmkit-implement"
description: "Execute planned tasks or explicitly scoped repair findings against a caller-supplied spec.md and plan.md, updating task markers with focused verification and returning IMPLEMENTED or IMPLEMENT_BLOCKED. Use whenever reviewed spec.md and plan.md artifacts have unchecked or reopened tasks, an explicit repair scope is supplied, or the user says 'implement', 'build', 'code it', 'start coding', 'develop', or 「按 plan 开始写代码」. Do not use when no valid spec.md and plan.md exist, when the user is still scoping requirements, or for low-risk edits that need no formal plan."
---

# PrizmKit Implement

`/prizmkit-implement` executes tasks from one caller-supplied `plan.md`, including concrete repair findings explicitly included in the request.

## When to Use

- A caller supplies reviewed `spec.md` and `plan.md` artifacts with incomplete tasks.
- A caller supplies an explicit repair scope and findings for implementation repair.
- `plan.md` contains unchecked or explicitly reopened tasks, or the caller requests validation of completed task markers against the current change.
- User says "implement", "build", "code it", "start coding", "develop", or "execute".

## When NOT to Use

- No `spec.md` and `plan.md` exist for the supplied change.
- All planned tasks are complete and the caller already has a valid implementation result for the unchanged current work.
- The user is still deciding scope or asking for planning.
- The request has no reviewed implementation artifact and does not need a formal plan.

## Preconditions and Artifact Identity

| Required artifact | Check | If missing |
|---|---|---|
| `plan.md` with Tasks | Exists; contains incomplete/repairable work or completed markers requiring current-change validation | Return `IMPLEMENT_BLOCKED` with the missing-input reason. |
| `spec.md` | Exists in the same artifact directory | Return `IMPLEMENT_BLOCKED` with the missing-input reason. |

Require the caller to supply or confirm `artifact_dir`. Do not discover a different recent artifact. Optional repair input must include the exact findings and `repair_scope`; do not infer them from caller state.

## Context Loading

Before editing:

1. Read `plan.md`, `spec.md`, `{artifact_dir}/context-snapshot.md` when present, and only relevant companion artifacts; reuse files and Prizm context already loaded in the current session instead of re-reading unchanged summaries.
2. When `.prizmkit/prizm-docs/root.prizm` exists, prefer `.prizmkit/scripts/prizm-recall.py` when installed (or read `root.prizm`) to resolve the affected modules and related dependencies.
3. Follow those pointers (or recall output) to only the relevant direct-child module index, nested detail documentation, and 1-hop related dependency details. Before modifying source, read the complete relevant detail plus the complete parent/child documents needed to resolve its pointers; grep-only fragments are insufficient modification context.
4. If relevant detail documentation is missing, inspect only bounded target source files and narrowly implicated callers/contracts as fallback, record that detailed context was unavailable, and proceed without creating a placeholder. Context loading never creates or modifies documentation.
5. If the current task lands on frontend, backend, database, or mobile, perform an exact path Read of `.prizmkit/rules/builtin/coding-baseline.md`, `.prizmkit/rules/builtin/cohesive-modeling.md`, and `.prizmkit/rules/<layer>-rules.md` when those exact paths exist, and enforce them consciously during implementation. Never load all four files by default. If a task spans two layers, read both existing files. Map browser UI work to frontend, service or API work to backend, schema migration or ORM work to database, and iOS, Android, React Native, or Flutter work to mobile. Discover by exact path Read; do not depend on git tracking or glob. Use layer-rules only to fill HOW the plan does not specify. When `.prizmkit/rules/<layer>-rules.md` does not exist, do not block and do not silently skip—explicitly activate the built-in `coding-baseline` plus detected language/stack conventions (e.g., strict typing and no unhandled promises in TypeScript, no bare `except:` or mutable default arguments in Python, explicit `err` handling in Go, parameterized SQL) as the active `framework-coding-baseline` HOW guardrail. Enforce three-tier override precedence without a clarification pause: Tier 1 (highest) repository explicit contracts, current source and nested `.prizm` detail facts, committed OpenAPI/schemas, project linters/compilers, and host project instruction conventions; Tier 2 `.prizmkit/rules/<layer>-rules.md`; Tier 3 (fallback) framework `coding-baseline` and language conventions—when rules conflict, those current sources win without a clarification pause. L0 `RULES:` MUST/NEVER remain authoritative for that key.

## Optional Inline Delegation

The default is direct Main-Agent implementation. If a narrow slice is delegated, use `prompt_reference: ${SKILL_DIR}/references/implementation-subagent-procedure.md` and follow its active-checkout/no-worktree constraints. Delegation is an implementation-stage detail and does not change this Skill's output contract.

## Atomic Stage Boundary

`prizmkit-implement` owns only execution of supplied plan tasks and explicitly scoped implementation repairs. It returns `IMPLEMENTED` or `IMPLEMENT_BLOCKED` and stops. Do not create or make ad-hoc edits to `.prizmkit/rules/*`; governed project rule evolution belongs solely to the dedicated retrospective stage.

## Execution

For each unchecked or explicitly repair-scoped task, in plan order:

1. Confirm the target scope and relevant context.
2. Apply TDD when appropriate:
   - add or update a failing test first for behavior changes;
   - use the smallest meaningful verification for docs, configuration, UI-only, or mechanical changes.
3. Cover relevant happy paths, domain edges, and errors without inventing meaningless tests.
4. Avoid unrelated edits and preserve the requirement's artifact identity.
5. Mark a task complete immediately after its implementation is complete.
6. Stop dependent tasks on failure; run `[P]` tasks in parallel only when safe.
7. Execute focused implementation verification appropriate to the changed task; do not expand into a separate broad audit unrelated to implementation.

### Focused Verification Material Residue

Focused verification may run build, package, or integration commands that create or enlarge material resources beyond the task-owned source files.

> Before running any selected action that may create or enlarge material resources, inspect the action and its material project-native children to identify every generated output, cache, runtime, service, artifact, candidate, persistent dependency, shared resource, and indirect producer effect. For each result, determine from current evidence whether it is a required deliverable, a useful and bounded reusable result, a persistent or shared resource outside cleanup ownership, or an exact project-owned temporary, failed, superseded, duplicate, or obsolete result. Reuse valid outputs and treat all retries and repairs as one operation so repeated execution does not accumulate retained copies. After success, failure, cancellation, timeout, or interruption, re-observe actual state, remove every safely owned result that should not remain, preserve persistent, shared, and unproven resources, and verify the complete residual state across all resource classes. Never infer complete cleanup from one empty runtime inventory, never use broad cleanup to manufacture capacity, and never report success while an unintended or unbounded material residual remains.

### Repair Scope

When the caller requests repair, require an explicit `repair_scope` and concrete findings:

- `production`, `runtime`, `schema`, `dependency`, or `public-interface`: constrain edits to the supplied production concern.
- `test-infrastructure`: constrain edits to tests, fixtures, runner configuration, or evidence setup.
- missing or `unknown`: return `IMPLEMENT_BLOCKED`; do not guess the intended repair.

## Recovery

If interrupted:

- Reuse completed task markers and the same `artifact_dir`.
- Inspect any partially edited files before continuing.
- Reconcile plan task markers with the current diff.
- Never report `IMPLEMENTED` when tasks or supplied repair findings remain unresolved.

## Output

Return only implementation-stage outputs:

- `artifact_dir`;
- implementation summary;
- completed and remaining task markers;
- changed paths;
- focused verification performed;
- `IMPLEMENTED` when all supplied work is complete, otherwise `IMPLEMENT_BLOCKED` with exact blockers.

Return only the listed implementation outputs. Do not invoke another Skill.
