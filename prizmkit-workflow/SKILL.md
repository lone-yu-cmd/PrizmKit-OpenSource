---
name: "prizmkit-workflow"
description: "Coordinate a single formal software requirement end to end through PrizmKit's complete six-stage lifecycle from specification to a verified local commit. Use strictly when the user invokes /prizmkit-workflow or explicitly requests the full six-stage lifecycle, a plan-to-commit run, or 「跑完整六阶段流程」「从规划到提交一条龙」 for one requirement. Do not trigger on generic 'build', 'implement', 'add feature', or 'fix bug' requests, trivial direct edits, multi-requirement batches, first-time project setup (use prizmkit-init), standalone doc repair (use prizmkit-prizm-docs), or deployment (use prizmkit-deploy)."
---

# PrizmKit Workflow

`/prizmkit-workflow` is the optional composite entry point for one interactive formal software requirement. The user describes the requirement once; this skill coordinates the six atomic lifecycle skills in order and preserves the same requirement context throughout. It does not replace or reimplement any atomic stage.

```text
prizmkit-plan
  → prizmkit-implement
  → prizmkit-code-review
  → prizmkit-test
  → prizmkit-retrospective
  → prizmkit-committer
```

The six stages are mandatory for a formal requirement. The order is not a suggestion and no stage is silently optional.

## When to Use

Use this composite entry point when the user:

- explicitly invokes `/prizmkit-workflow`;
- explicitly asks for the full six-stage PrizmKit lifecycle;
- asks for one formal requirement to be coordinated from plan through commit;
- asks for a plan-to-commit or single-requirement full lifecycle;
- wants the workflow to continue automatically after each successful stage.

Generic "implement", "build", "add feature", "fix bug", or "refactor" requests do not select this workflow by themselves. Use the applicable individual skill unless the user explicitly asks for this complete lifecycle; external integrations may also invoke individual skills through their published contracts.

Use an individual atomic stage skill when the user explicitly wants only planning, implementation, review, testing, documentation maintenance, or committing.

Do not use this skill for:

- a typo, pure formatting change, or explicitly low-risk direct edit;
- first-time project initialization only; recommend `/prizmkit-init`;
- standalone Prizm documentation repair; use `/prizmkit-prizm-docs`;
- deployment or operations; use `/prizmkit-deploy` separately;
- multiple requirements in one invocation; this composite handles one requirement only.

## Inputs

Accept:

- `description`: the natural-language formal requirement;
- `artifact_dir`: optional explicit requirement artifact root;
- `execution_mode`: `interactive`;
- `resume`: optional workflow state path or requirement slug for recovery.

If `description` is missing and no resumable workflow is supplied, ask for the requirement before invoking `prizmkit-plan`. External automation must invoke atomic stages directly with its own execution checkpoint rather than nesting this composite workflow.

## Core Orchestration Rules

### 0.5. Lightweight Cold-Start Rules Preflight

Before invoking `prizmkit-plan`, check whether the requirement clearly lands on one or two application layers (`frontend`, `backend`, `database`, or `mobile`) and whether each affected `.prizmkit/rules/<layer>-rules.md` already exists via exact path Read (never load all four files by default and do not depend on git tracking or glob):

- Skip pure documentation, config-only, script, non-layer tasks, pure greenfield/empty repositories lacking manifests, toolchain configs, Prizm docs, or source evidence for the affected layer(s), and skip any layer whose `.prizmkit/rules/<layer>-rules.md` already exists (idempotent).
- When one or two affected layer files are absent and verifiable repository evidence exists, read `${SKILL_DIR}/references/cold-start-rules.md` and follow its self-contained non-interactive procedure to generate a concise `Mode: cold-start-lightweight` `.prizmkit/rules/<layer>-rules.md` with verified stack summary, 5–10 high-signal `MUST`/`NEVER` rules, change boundaries, and an empty `## 5. Project-Evolved Rules` section, appending the matching `LAYER_RULES:` pointer only if `.prizmkit/prizm-docs/root.prizm` already exists.
- Perform this preflight independently without depending on any external planning or orchestration Skill, without questionnaire pauses, and without altering the six-stage `workflow-state.json` schema.

### 1. Start with Plan

Invoke `/prizmkit-plan` with the requirement and any explicit `artifact_dir`. Do not write a second plan in this orchestrator.

If initialization context is missing, let `prizmkit-plan` use its source fallback. Initialization is not a hidden lifecycle stage.

### 2. Preserve Requirement Identity

Once `prizmkit-plan` resolves an `artifact_dir`, capture it and pass the exact same value to every later stage. Read `${SKILL_DIR}/references/artifact-identity.md` before deriving or opening workflow state. The artifact root is generic and is not restricted to one directory family:

```text
.prizmkit/specs/<requirement-slug>/
.prizmkit/bugfix/<bug-id>/
```

Never select a different most-recent plan when resuming or handing off. Derive the workflow state path from the exact artifact-directory basename, validate its safe identity, and fail closed if an existing state path belongs to another artifact:

```text
.prizmkit/state/workflows/<requirement-identity>.json
```

Read `${SKILL_DIR}/references/artifact-identity.md` for path/collision rules and `${SKILL_DIR}/references/workflow-state-protocol.md` for the shared state content contract. This workflow state remains distinct from any external host execution checkpoint. The target project controls whether generated `.prizmkit/` files are committed, ignored, or shared; do not modify its Git policy.

### 3. Advance Only on Truthful Success

After each atomic stage:

1. Read the stage-local result and stage-owned artifacts.
2. Validate those artifacts independently.
3. Map the domain result to this composite's lifecycle status and update workflow state itself.
4. Preserve the same `artifact_dir`.
5. Continue only on the permitted success result.
6. Supply explicit stage-local inputs to the next invocation; atomic Skills never read this composite's state or choose routing.
7. If the host cannot invoke another Skill automatically, stop with one deterministic next invocation and caller-owned state path.

Expected transitions:

| Stage | Required success | Next stage |
|---|---|---|
| `prizmkit-plan` | `PLAN_READY` plus valid `spec.md`/`plan.md` | `prizmkit-implement` |
| `prizmkit-implement` | `IMPLEMENTED` plus completed task markers | `prizmkit-code-review` |
| `prizmkit-code-review` | `PASS` plus valid `review-report.md` | `prizmkit-test` |
| `prizmkit-test` | `TEST_PASS` plus a consistent report/result pair with `production_changed=false` | `prizmkit-retrospective` |
| `prizmkit-retrospective` | `RETRO_COMPLETE` plus an artifact whose `outcome` and `result` agree | `prizmkit-committer` |
| `prizmkit-committer` | `COMMITTED` after automatic direct-commit validation and verification | end |

Before accepting a Test transition, require `production_changed` to be a boolean and agree between `test-report.md` and `test-result.json`. A passing result with `production_changed=true` follows the bounded production-repair route below and is not final Test authority for Retrospective.

Before invoking `prizmkit-retrospective`, pass `artifact_dir` and the exact changed project paths outside `.prizmkit/` as `change_paths` with a concise `change_summary` (allowing read-only inspection of `{artifact_dir}/{spec.md, plan.md, review-report.md, test-report.md}` alongside `change_paths` without inferring extra paths). After `prizmkit-retrospective` finishes, inspect `{artifact_dir}/retrospective-result.json` including any optional `rule_evolution` (`status`, `updated_paths`, `proposals`) and `protected_removals` summaries.

`TEST_NOT_APPLICABLE` is not a valid lifecycle success. Lightweight changes must execute deterministic verification and return `TEST_PASS`.

### 4. Do Not Duplicate Stage Responsibilities

The composite must not:

- reinterpret a plan as implementation;
- repair production code itself instead of invoking the appropriate atomic stage with explicit repair input;
- claim tests passed without a consistent `test-report.md` and terminal `test-result.json`;
- reinterpret testing-domain results as runtime/session outcomes;
- perform retrospective documentation changes itself;
- stage or commit before `prizmkit-committer` completes final-workspace validation and enters its direct-commit boundary;
- invoke `prizmkit-deploy` as a hidden seventh stage.

## Failure and Repair Routing

Use caller-owned workflow state and authoritative stage artifacts to determine routing. Atomic Skills never own this decision.

### Review Failure

`REVIEW_NEEDS_FIXES` maps from the final review report result `NEEDS_FIXES`. Route to:

```text
prizmkit-implement
  → prizmkit-code-review
  → prizmkit-test
```

The Main-Agent review skill owns its internal review repairs and its internal ten-round limit before returning its terminal result. The outer workflow repair counter is separate.

### Passing Test with Production Repair

A `TEST_PASS` whose consistent final artifacts report `production_changed=true` proves the Test stage repaired production code after prior Code Review. It does not authorize Retrospective or Committer.

```text
TEST_PASS + production_changed=true + repair_round < 3
  → preserve the Test artifacts as repair evidence
  → increment the outer repair round
  → invalidate prior final Code Review/Test completion in coordinator state
  → clear stale stage_result before re-entry
  → invoke prizmkit-code-review review_scope=delta
  → require a fresh prizmkit-test result

fresh TEST_PASS + production_changed=false
  → prizmkit-retrospective

TEST_PASS + production_changed=true + repair_round >= 3
  → WORKFLOW_BLOCKED
```

On re-entry, retain only stages that remain authoritative before Code Review in `completed_stages`, set `repair_scope=production`, and set the next/resume entry to delta Code Review without inventing a new atomic result. Repeated Test production repairs consume the same existing outer repair budget; they do not create an unbounded success loop.

### Test Non-Pass

`prizmkit-test` already performs bounded test construction, execution-failure repair, mandatory Main-Agent review, and optional independent review before returning. The composite consumes its terminal artifacts without recreating those loops.

```text
TEST_NEEDS_FIXES
  → preserve test-report.md and test-result.json
  → when the outer repair budget remains, supply the exact correction to prizmkit-implement
  → require fresh prizmkit-code-review and prizmkit-test results
  → otherwise stop with WORKFLOW_BLOCKED

TEST_BLOCKED
  → preserve test-report.md and test-result.json
  → stop with the unresolved truth, input, safety, environment, or reliability blocker
```

The composite's bounded outer repair policy owns that fresh invocation route; it does not recreate the testing-local repair loop. It must never treat either non-pass result as an AI CLI crash.

### Environment Block

`TEST_BLOCKED` means a safe testing verdict is unavailable because truth, required input, environment, permission, external-target safety, execution reliability, or required review input remains unresolved.

Interactive behavior:

```text
TEST_BLOCKED
  → persist the blocker
  → do not make speculative production edits
  → stop with a deterministic prizmkit-test resume entry
```

### Repair Limit

The outer orchestrator allows at most three automatic repair rounds. These are cross-stage rounds: one repair route from `implement` through all gates required by the repair scope.

```text
repair_round: 0 → 1 → 2 → 3
```

When the limit is reached:

- set workflow `terminal_status` to `WORKFLOW_BLOCKED` (keeping `status=failed`);
- preserve the latest reports and terminal results;
- report completed rounds and unresolved cause;
- report the exact skill, `artifact_dir`, and state path from which a user may resume after resolving the cause or explicitly authorizing another attempt;
- do not claim the requirement is complete.

The internal `prizmkit-code-review` limit of ten completed review rounds remains separate and does not increment `repair_round`.

## Automatic Local Commit Boundary

The composite reaches `/prizmkit-committer operation=interactive-commit`, which automatically creates the validated local commit without another user-confirmation pause.

The composite must validate all prior stage artifacts, derive exact non-`.prizmkit/` source-change paths for retrospective input, and validate its result. Code Review and Test must have treated the complete behavior-affecting Git-visible workspace as their final scope, including correct changes that predated this implementation session or live in framework, generated, instruction, lock, or host-support namespaces. If production behavior changes after those final gates, re-enter Review/Test rather than carrying stale authority into Committer.

Invoke Committer with the same `artifact_dir`, exact `evidence_paths`, `operation=interactive-commit`, and `causal_bookkeeping_path` equal to this workflow's exact state path. Do not assemble or pass `intended_paths`, support-path admission records, namespace classifications, or ordinary content exclusions. Committer inventories and validates the complete current Git-visible workspace, reports the candidate and message, revalidates immediately before mutation, and then stages, creates, and verifies the local commit without asking the user to continue. A non-clean starting checkout is not a blocker when the combined final content is correct and validated.

Ignored paths remain naturally absent, stay local, and never block or require force-add. Global Secret, sensitive-content, merge-state, evidence-freshness, and content-correctness checks apply to every Git-visible candidate without provenance exceptions. The exact `.prizmkit/state/workflows/<requirement-identity>.json` remains local during the direct commit because this coordinator must finalize it after Committer returns. Exact active Runtime request/checkpoint and post-commit receipt writes follow the same causal rule in automation; no broader or caller-selected exclusion is allowed.

Remote publication remains separate.

## Automatic Handoff and Manual Fallback

When the host supports semantic skill-to-skill invocation, the active composite invokes the next atomic stage after each permitted success transition.

When it does not:

1. update or verify workflow state;
2. stop without claiming the next stage ran;
3. print one exact recovery instruction:

```text
Next stage: /prizmkit-<skill>
artifact_dir: <same resolved artifact_dir>
workflow_state: .prizmkit/state/workflows/<requirement-identity>.json
```

The user can invoke that one atomic skill and this composite can resume with `resume` later.

## Resume Protocol

On resume:

1. Read the workflow state specified by `resume` or discover the target project's active workflow state.
2. Read `${SKILL_DIR}/references/workflow-state-protocol.md`.
3. Verify `spec.md`, `plan.md`, review report, test report/result pair, retrospective result, and current workspace against state.
4. If state is missing or stale, reconstruct the safest recoverable predecessor and report the reconstruction.
5. Continue from the first incomplete stage; never bypass a required gate based only on stale state.
6. Preserve the same `artifact_dir` and repair-round count.
7. When an external host is involved, let it validate its own checkpoint independently; never merge that checkpoint into workflow state.

## Completion Report

At successful completion, report:

```text
WORKFLOW_COMPLETED
artifact_dir: <path>
stages:
  - status=completed, stage_result=PLAN_READY
  - status=completed, stage_result=IMPLEMENTED
  - status=completed, stage_result=REVIEW_PASS
  - status=completed, stage_result=TEST_PASS
  - status=completed, stage_result=RETRO_COMPLETE (result=DOCS_UPDATED | NO_DOC_CHANGE)
  - status=completed, stage_result=COMMITTED
rule_evolution: NO_RULE_CHANGE | RULES_UPDATED (<paths>) | RULES_PROPOSED (<N> pending confirmation; see <artifact_dir>/retrospective-result.json)
commit: <hash>
push: not performed automatically
next_action: invoke /prizmkit-deploy separately if deployment is needed
```

When `{artifact_dir}/retrospective-result.json` reports `rule_evolution.status = "RULES_PROPOSED"`, include the `rule_evolution` line above and explicitly list each proposed item (`target_path`, `clause`, `reason`) plus `{artifact_dir}/retrospective-result.json` in the completion report so pending rule confirmations are never hidden.

There is no confirmation-decline state for direct local commit. If Committer returns `COMMIT_BLOCKED`, preserve the committer stage as incomplete with the exact safety, evidence, coherence, or Git blocker and the `/prizmkit-committer operation=interactive-commit` resume entry. `COMMIT_PENDING` remains reserved for a validated Runtime commit request.

If blocked, report:

```text
WORKFLOW_BLOCKED
stage: <stage>
reason: <evidence-backed reason>
repair_round: <0..3>
resume_from: <skill>
artifact_dir: <same path>
```

Never report success for a stage that did not produce its required terminal result.
