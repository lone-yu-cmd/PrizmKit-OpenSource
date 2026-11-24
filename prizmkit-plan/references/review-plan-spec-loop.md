# Review Plan/Spec Loop

## Purpose

Run this local planning-quality gate after `spec.md` and `plan.md` are drafted or updated, before returning `PLAN_READY`.

This mandatory Main-Agent baseline runs inside `prizmkit-plan` to improve the planning artifacts only. Its maximum of two local rounds remains independent of the optional Reviewer described in `independent-plan-review.md`.

## Non-Goals

Do not do any of the following from this guide:

- Start implementation or edit product/source code.
- Run tests, builds, lint, or package commands.
- Start implementation or any other execution process.
- Create a separate review-loop skill.
- Expand scope beyond improving `spec.md` and `plan.md`.

## Required Inputs

- `spec.md` in the selected artifact directory.
- `plan.md` in the selected artifact directory.
- Relevant Prizm docs and source summaries already loaded by `prizmkit-plan`.

Use source reads sparingly. Prefer the context already loaded for planning. Read additional source only when a finding cannot be classified without confirming an existing interface, naming pattern, dependency, or constraint.

## Review Dimensions

Review both artifacts against these dimensions:

| Dimension | Check |
|---|---|
| Intent fidelity | Goals, success outcomes, scope, non-goals, and constraint precedence preserve confirmed user meaning instead of substituting AI preferences or generic best practices. |
| Evidence status | Confirmed facts, evidence-backed inferences, recommendations, assumptions, and unknowns remain distinct; consequential choices are not silently defaulted. |
| Ambiguity | Consequential requirements, scope, terms, or expected behavior are unclear or internally inconsistent; low-risk reversible assumptions are explicit rather than over-questioned. |
| Acceptance criteria completeness | Each goal has verifiable acceptance criteria; edge/error cases are included when meaningful. |
| Missing constraints | Security, data, compatibility, performance, platform, deployment, migration, or non-goal constraints are absent where relevant. |
| Task ordering errors | Tasks are sequenced before their prerequisites, checkpoints are misplaced, or dependency order is unsafe. |
| Dependency assumptions | The plan assumes missing APIs, schemas, files, services, packages, auth, environment variables, or generated artifacts without evidence. |
| Scope drift | The plan adds unrelated work, backlog items, nice-to-haves, or implementation beyond the spec. |
| Overengineering | The plan introduces abstractions, services, agents, workflows, data stores, cross-module rewrites, or speculative future work that no goal, confirmed constraint, existing contract, or evidenced risk justifies. |
| Decision traceability | Every design element has a justified source and every goal maps to observable completion evidence; material alternatives are compared only when genuine viable paths exist. |
| Implementation readiness | Tasks are actionable, file-scoped when possible, testable, and resumable; blockers are explicit. |
| Source-reading overhead | The implementation plan avoids broad rereads and identifies the minimum context/files needed for execution. |

## Finding Classification

Use exactly these classifications:

### BLOCKER

A finding is `BLOCKER` when implementation would likely fail, produce the wrong behavior, or require user clarification before a safe plan exists.

Examples:
- Acceptance criteria contradict each other.
- A required interface/data model decision is unresolved.
- The task order starts implementation before required schema/context decisions.
- The plan includes scope that conflicts with explicit non-goals.

### SHOULD_FIX

A finding is `SHOULD_FIX` when the artifact can be improved directly without changing user intent or requiring clarification.

Examples:
- Add missing acceptance criteria derived from the stated goal.
- Clarify a constraint already implied by the task context.
- Reorder dependent tasks.
- Remove an unjustified overengineered step.
- Add a minimal file/context note to reduce source-reading overhead.

### OPTIONAL

A finding is `OPTIONAL` when it is a nice-to-have improvement that does not block implementation readiness.

Examples:
- Extra detail that could help but is not necessary.
- Alternative task grouping with no correctness impact.
- A lower-risk cleanup suggestion outside current scope.

Optional findings do not block planning completion.

## Loop Algorithm

1. Read this guide, then review the current `spec.md` and `plan.md` together.
2. Produce a concise internal finding list grouped by `BLOCKER`, `SHOULD_FIX`, and `OPTIONAL`.
3. Apply fixes directly to `spec.md` and/or `plan.md` for:
   - every `BLOCKER` that can be resolved from existing task context;
   - every `SHOULD_FIX` that is accepted as aligned with the user's intent.
4. Do not apply `OPTIONAL` findings unless they clearly improve readiness without expanding scope. `OPTIONAL` findings never trigger a second review round on their own.
5. **Decision Anchoring**: once a `BLOCKER` or `SHOULD_FIX` is repaired in Round 1, keep that design choice anchored in Round 2; do not oscillate to an alternative equivalent design unless Round 2 proves the fix still violates a confirmed goal, constraint, or contract.
6. If any `BLOCKER` or accepted `SHOULD_FIX` fixes were applied, rerun this review once.
7. Stop after at most 2 total review rounds.
8. If unresolved `BLOCKER` findings remain after the final round, stop planning and ask targeted clarification questions. Do not treat independent review as blocker recovery.
9. If no unresolved blockers remain, report that the mandatory Main-Agent planning quality gate passed and proceed to the optional independent Plan review boundary in `independent-plan-review.md`.

## Output Summary

At completion, include a short summary:

- Review rounds run: `1` or `2`.
- Fixes applied to `spec.md`: short list or `none`.
- Fixes applied to `plan.md`: short list or `none`.
- Optional findings deferred: short list or `none`.
- Unresolved blockers: `none` before `PLAN_READY`.
