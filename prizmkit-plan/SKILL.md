---
name: "prizmkit-plan"
description: "Produce and review spec.md and plan.md with executable tasks for one formal software requirement—covering features, bug fixes, refactors, migrations, or test improvements—returning PLAN_READY or PLAN_BLOCKED. Use whenever starting a non-trivial single requirement that needs written scope, acceptance criteria, and task breakdown, or when the user says 'specify', 'plan', 'architect', 'design', 'break it down', or 「写 spec 和 plan」 without existing adequate artifacts. Do not use for trivial direct edits (typos or tiny formatting fixes), multi-item batch backlog list generation, or when reviewed spec.md and plan.md already exist."
---

# PrizmKit Plan

`/prizmkit-plan` converts one caller-supplied natural-language change into a reviewed change artifact: `spec.md` defines WHAT and WHY; `plan.md` defines HOW and executable tasks.

A change artifact can describe a feature, bug fix, refactor, migration, test improvement, or another scoped requirement.

## When to Use

- Starting any formal software requirement.
- A non-trivial change benefits from written scope, acceptance criteria, and task breakdown.
- No adequate current `spec.md` and `plan.md` exist for the requested work.
- User says "specify", "plan", "new task", "I want to add...", "architect", "design", or "break it down".

## When NOT to Use

- Direct edit: typo, pure formatting, small documentation edit, or another explicitly low-risk non-requirement change.
- The supplied artifact directory already has an adequate reviewed `spec.md` and `plan.md`; return the existing stage result instead of regenerating them.

## Input

| Parameter | Required | Description |
|---|---|---|
| `description` | Yes | Natural-language description of the requirement. |
| `artifact_dir` | No | Exact caller-supplied directory for the change artifact. If omitted, create a deterministic numbered directory under `.prizmkit/specs/` using `${SKILL_DIR}/references/artifact-identity.md`. |

## Atomic Stage Boundary

`prizmkit-plan` owns specification, plan, task generation, and planning-quality review for one supplied requirement. Its terminal outputs are `PLAN_READY` or `PLAN_BLOCKED`; it stops after producing that result.

## Intent-Aligned Planning Policy

Before proposing or finalizing a plan:
1. Establish the **intent baseline**: confirmed goal, success outcome, scope/non-goals, and explicit constraints. User requirements and confirmed decisions outrank AI preferences or general best practices; never silently violate safety, legal/privacy/data-integrity obligations, or verified existing contracts. Surface material conflicts instead.
2. Maintain **evidence status**: distinguish confirmed facts, evidence-backed inferences, recommendations, assumptions, and unknowns. Never promote an inference or recommendation into user intent.
3. **Clarify by decision impact**. Ask before choices that materially change goals, external behavior, scope, compatibility, safety, cost, or irreversible state. Resolve from project evidence first; for low-risk, local, and reversible details, record a disclosed assumption instead of interrupting.
4. Explore alternatives only when **materially different viable paths** exist. Compare meaningful trade-offs without manufacturing an option count or applying a universal default.
5. Produce a **minimum-sufficient** plan: every plan element maps to a confirmed goal, constraint, existing contract, or evidenced risk, and every goal maps to observable completion evidence. Defer unsupported future work.

## Phase 0: Initialization Check and Context

1. Reuse any project context already loaded in the current session (including `{artifact_dir}/context-snapshot.md` when supplied by the caller), and check whether `.prizmkit/prizm-docs/root.prizm`, `.prizmkit/config.json`, or a project brief exists.
2. If initialization context is missing, do not block planning; load the README, manifests, project instruction files, source structure, and relevant source files as fallback.
3. If Prizm docs exist, invoke `.prizmkit/scripts/prizm-recall.py` when installed (or read `root.prizm` and follow only its relevant module/detail pointers plus 1-hop related dependencies and active `RULES`/`TRAPS`/`DECISIONS`/`REJECTED`), using bounded source fallback when detailed documentation is absent.
4. If the current requirement lands on frontend, backend, database, or mobile, perform an exact path Read of `.prizmkit/rules/builtin/coding-baseline.md`, `.prizmkit/rules/builtin/cohesive-modeling.md`, and `.prizmkit/rules/<layer>-rules.md` when those exact paths exist, and enforce them consciously as planning criteria. Never load all four files by default. If a requirement spans two layers, read both existing files. Map browser UI work to frontend, service or API work to backend, schema migration or ORM work to database, and iOS, Android, React Native, or Flutter work to mobile. Discover by exact path Read; do not depend on git tracking or glob. When `.prizmkit/rules/<layer>-rules.md` does not exist, do not block and do not silently skip—explicitly activate the built-in `coding-baseline` plus detected language/stack conventions (e.g., strict typing and no unhandled promises in TypeScript, no bare `except:` or mutable default arguments in Python, explicit `err` handling in Go, parameterized SQL). Enforce three-tier override precedence without a clarification pause: Tier 1 (highest) repository explicit contracts, current source and nested `.prizm` detail facts, committed OpenAPI/schemas, project linters/compilers, and host project instruction conventions; Tier 2 `.prizmkit/rules/<layer>-rules.md`; Tier 3 (fallback) framework `coding-baseline` and language conventions—when rules conflict, those current sources win without a clarification pause. L0 `RULES:` MUST/NEVER remain authoritative for that key.
5. Read `${SKILL_DIR}/references/artifact-identity.md`, validate or generate `artifact_dir` exactly once, and keep it stable throughout this planning invocation.

## Phase 1: Specify (`spec.md`)

Skip regeneration when `spec.md` already exists and still matches the requested requirement.

1. Gather the requirement description. If it is missing in an interactive run, ask the user; otherwise return a clear blocked result.
2. Reuse the stable `artifact_dir` resolved in Phase 0 step 5 (validated caller-provided `artifact_dir` or newly allocated `.prizmkit/specs/<number>-<slug>/` via `${SKILL_DIR}/references/artifact-identity.md`).
3. Generate `spec.md` from `${SKILL_DIR}/assets/spec-template.md`:
   - focus on WHAT and WHY, not HOW;
   - record the intent baseline and evidence status without turning recommendations into requirements;
   - include only relevant sections;
   - give every goal acceptance criteria;
   - mark consequential ambiguity with `[NEEDS CLARIFICATION]`; retain low-risk unknowns as explicit assumptions when safe.
4. For persistence changes, inspect existing schemas and add a Data Model section using project conventions.
5. Resolve clarification markers:
   - interactive: use `${SKILL_DIR}/references/clarify-guide.md`; ask about consequential decisions and record safe low-risk assumptions without silently defaulting user intent;
   - non-interactive: choose conservative defaults only when they are safe and reversible, annotate them, and block when a consequential decision has no safe default.

Internal ID hygiene: PrizmKit IDs, task/session/run IDs, branch names, absolute worktree paths, and internal artifact paths may exist in change artifacts but must not leak into `.prizmkit/prizm-docs/`, product UI copy, API responses, emails, notifications, or expected user-visible test strings.

## Phase 2: Design (`plan.md`)

Precondition: `spec.md` exists with no unresolved blocker.

1. Read `spec.md` and relevant project context.
2. Resolve remaining clarification markers.
3. Choose a planning depth appropriate to the requirement:
   - concise for small, well-scoped formal requirements;
   - comprehensive for multi-module, public API, data model, security, permission, payment, deployment-impacting, or ambiguous requirements.
4. Generate `plan.md` from `${SKILL_DIR}/assets/plan-template.md` with:
   - active rule source (`project-layer-rules` naming loaded `.prizmkit/rules/<layer>-rules.md` path(s), `framework-coding-baseline` naming detected language/stack conventions, or `not-applicable` for non-layer tasks);
   - change approach and goal/constraint traceability;
   - decision rationale and alternatives only when materially different viable paths exist;
   - grounded existing-code evidence (exact file and line anchors plus interface signatures from loaded context) so planning review can validate alignment without scanning the repository;
   - component and file changes;
   - data migration approach when relevant;
   - interface/API contract design when relevant;
   - project-native test strategy appropriate to the requirement;
   - risks and mitigations;
   - behavior-preservation strategy for refactors.
5. Cross-check every spec goal against the plan.
6. Check alignment with project rules and available Prizm documentation.

## Phase 3: Task Generation

1. Choose an MVP-first, incremental, or safe parallel task strategy.
2. Append `## Tasks` to `plan.md` using `${SKILL_DIR}/assets/plan-template.md`.
3. Include setup, foundation, core, and polish phases only when applicable; do not manufacture empty phases for a small plan.
4. Every formal plan must contain at least one concrete risk with mitigation and at least one verification checkpoint. A small plan may use one final checkpoint instead of artificial phase checkpoints.
5. Mark `[P]` only for tasks that can safely execute independently.
6. Include appropriate implementation-local and regression verification tasks without executing them during planning.
7. Pass the drafted plan directly into Phase 4 to verify task coverage and consistency against `${SKILL_DIR}/references/verification-checklist.md`.

## Phase 4: Plan/Spec Review Loop

Run every time `spec.md` or `plan.md` is created or changed. This is the mandatory Main-Agent baseline on every host.

1. Read `${SKILL_DIR}/references/review-plan-spec-loop.md` and apply `${SKILL_DIR}/references/verification-checklist.md` within Round 1.
2. Review the current artifacts against the requirement and project context.
3. Apply all resolvable `BLOCKER` fixes and accepted `SHOULD_FIX` fixes.
4. Treat `OPTIONAL` findings as non-blocking.
5. Rerun once when fixes were applied, with a maximum of two planning-review rounds.
6. If a `BLOCKER` remains, ask targeted questions in interactive mode; otherwise record `PLAN_BLOCKED` and stop.
7. Continue only when no unresolved blocker remains.

The planning review must not modify product/source code or execute the planned verification strategy.

## Phase 5: Independent Plan Review

Run only after the Main-Agent Plan/Spec review converges. This optional check never replaces or weakens the completed local review.

1. First evaluate the Host Capability Gate before reading any reference: inspect the host's actual read-only execution units (such as a read-only exploration/research subagent or isolated read-only session) that provide fresh uncontaminated context, bounded multi-turn continuation (or one compliant fresh replacement preserving full state and remaining budget), and zero mutation authority (Main Agent alone modifies artifacts). Whenever the host provides a compliant read-only unit, enable independent review; never skip independent review out of convenience or claim a capability is "unproven" without checking available read-only units. Only when a required structural capability is genuinely unavailable on the host, do NOT read `${SKILL_DIR}/references/independent-plan-review.md`; create no Reviewer and record strict downgrade (naming the missing host capability) in `plan.md`.
2. Only when every required structural capability is proven available, read `${SKILL_DIR}/references/independent-plan-review.md` and follow its complete contract.
3. When the gate passes, provide the original requirement, confirmed clarifications, exact `artifact_dir`/`spec_path`/`plan_path`, and current spec/plan contents to one active Plan Reviewer with the reference's Initial Reviewer Prompt.
4. Use maximum two Reviewer responses. Adjudicate every correction as `accepted`, `rejected`, or `unresolved`; the Main Agent alone modifies artifacts.
5. After an accepted correction, perform targeted Plan/Spec verification and prefer native continuation when one response remains. If unavailable, the reference permits one compliant replacement with complete latest planning state and the same remaining budget.
6. If neither compliant continuation nor replacement is available after modification, record downgrade and rerun the Main-Agent local Plan/Spec review over that modification as specified by the reference.
7. If the final allowed response causes a modification, run targeted verification, record that the final state was not independently rechecked, and do not exceed the response budget.
8. Append the terminal `## Independent Plan Review` record. Appending that audit record does not trigger another response.
9. Any unresolved correction produces `PLAN_BLOCKED`; otherwise independent convergence or strict downgrade produces `PLAN_READY`.

## Output

Return only planning-stage outputs:

- the resolved `artifact_dir`;
- `spec.md` and `plan.md` paths;
- planning depth, key decisions, and task count;
- `PLAN_READY` when artifacts pass planning review, otherwise `PLAN_BLOCKED` with unresolved planning blockers.

Return only the listed planning outputs. Do not invoke another Skill.

Read `${SKILL_DIR}/references/examples.md` only when a worked planning example is needed.
