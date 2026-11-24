# PrizmKit Workflow State Protocol

`workflow-state.json` is lifecycle metadata created in a target project while a formal requirement is being developed. It preserves stage handoff, orchestrator ownership, and resume information without replacing skill-owned artifacts or any host-owned execution checkpoint.

## Location and Identity

```text
.prizmkit/state/workflows/<requirement-identity>.json
```

The identity is derived from the validated basename of the active `artifact_dir`, which is preserved identically across every stage:

```text
.prizmkit/specs/<requirement-slug>/
.prizmkit/bugfix/<bug-id>/
```

An existing state file pointing to a different `artifact_dir` is treated as a blocking collision and is never overwritten or auto-suffixed. The skill repository only documents this protocol; it does not create `.prizmkit/` directories until a skill runs in a target project, and it does not prescribe whether the target project commits, ignores, or shares generated state.

## Authority

The state file is a workflow index, not the authority for stage completion:

| Information | Authority |
|---|---|
| Requirement goals and acceptance criteria | `{artifact_dir}/spec.md` |
| Implementation tasks and completion | `{artifact_dir}/plan.md` plus current workspace |
| Review findings and verdict | `{artifact_dir}/review-report.md` |
| Test semantics and native execution | `{artifact_dir}/test-report.md` |
| Terminal testing result | `{artifact_dir}/test-result.json` |
| Retrospective completion | `{artifact_dir}/retrospective-result.json` |
| Durable architecture knowledge | `.prizmkit/prizm-docs/` |
| Local commit | Git history and runtime- or user-verified commit identity |
| Current stage, orchestrator, and resume entry | Workflow state |
| External orchestration progress | External host checkpoint |

Every consumer must compare workflow state with skill-owned artifacts and the current workspace. Missing or stale state is reconstructed from those sources and is never accepted as success by itself.

## Schema

```json
{
  "schema_version": 1,
  "artifact_dir": ".prizmkit/specs/example",
  "orchestrator": "prizmkit-workflow",
  "stage": "test",
  "status": "completed",
  "stage_result": "TEST_PASS",
  "completed_stages": [
    "plan",
    "implement",
    "code-review",
    "test"
  ],
  "repair_scope": null,
  "repair_round": 0,
  "next_stage": "retrospective",
  "resume_from": "prizmkit-retrospective",
  "terminal_status": null
}
```

### Fields

| Field | Meaning |
|---|---|
| `schema_version` | State schema version. Current value is `1`. |
| `artifact_dir` | The single requirement artifact root reused by every stage. |
| `orchestrator` | Semantic coordinator identifier (`prizmkit-workflow`), or `null` for direct atomic stage use. |
| `stage` | The stage that most recently wrote the state. |
| `status` | Lifecycle status: `pending`, `in_progress`, `completed`, `failed`, or `skipped`. |
| `stage_result` | Coordinator-recorded result mapped from validated atomic artifacts (`PLAN_READY`, `IMPLEMENTED`, `REVIEW_PASS`, `REVIEW_NEEDS_FIXES`, `TEST_*`, `RETRO_COMPLETE`, `COMMIT_PENDING`, `COMMITTED`, `COMMIT_BLOCKED`, etc.). |
| `completed_stages` | Ordered stages completed for this requirement. |
| `repair_scope` | `null`, `production`, or `test-infrastructure`. |
| `repair_round` | Outer automatic repair round, from `0` through `3`. |
| `next_stage` | The next semantic stage, or `null` when stopped/completed. |
| `resume_from` | The exact atomic skill name that can resume the requirement, or `null` when none is selected. |
| `terminal_status` | Optional terminal lifecycle status: `null` while active, `WORKFLOW_COMPLETED` when all mandatory stages succeed, or `WORKFLOW_BLOCKED` when an outer limit or blocker prevents progression. |

## Lifecycle States

Successful progression:

```text
PLAN_READY
  → IMPLEMENTED
  → REVIEW_PASS
  → TEST_PASS (production_changed=false)
  → RETRO_COMPLETE
  → COMMITTED
```

In direct local commit mode (`prizmkit-workflow`), `prizmkit-committer` validates the complete Git-visible workspace, reports the candidate summary, and creates and verifies the local commit directly (`COMMITTED`) without auto-pushing.

Stage-to-state mapping:

```text
plan PLAN_READY                                 → status=completed,   stage_result=PLAN_READY
plan PLAN_BLOCKED                               → status=failed,      stage_result=PLAN_BLOCKED
implementation IMPLEMENTED                      → status=completed,   stage_result=IMPLEMENTED
implementation repair/block                     → status=failed,      stage_result=IMPLEMENT_REPAIR or IMPLEMENT_BLOCKED
review-report PASS                              → status=completed,   stage_result=REVIEW_PASS
review-report NEEDS_FIXES                       → status=failed,      stage_result=REVIEW_NEEDS_FIXES
test-result TEST_PASS, production_changed=false → status=completed,   stage_result=TEST_PASS
test-result TEST_PASS, production_changed=true  → bounded re-entry; clear stale stage_result before pending delta Code Review
test-result TEST_NEEDS_FIXES                    → status=failed,      stage_result=TEST_NEEDS_FIXES
test-result TEST_BLOCKED                        → status=failed,      stage_result=TEST_BLOCKED
retrospective RETRO_COMPLETE (DOCS_UPDATED / NO_DOC_CHANGE) → status=completed, stage_result=RETRO_COMPLETE
retrospective RETRO_BLOCKED                     → status=failed,      stage_result=RETRO_BLOCKED
local commit verified                           → status=completed,   stage_result=COMMITTED
commit blocked                                  → status=failed,      stage_result=COMMIT_BLOCKED
```

## Repair Routing

```text
REVIEW_NEEDS_FIXES
  → implement
  → code-review
  → test

TEST_NEEDS_FIXES with repair_scope=test-infrastructure
  → implement
  → test

TEST_NEEDS_FIXES with repair_scope=production
  → implement
  → code-review
  → test

TEST_PASS with production_changed=true (when repair_round < 3)
  → increment repair_round, set repair_scope=production
  → invalidate code-review and test in completed_stages
  → delta code-review
  → fresh test

TEST_BLOCKED
  → do not modify production code speculatively
  → resolve the environment blocker
  → resume from test
```

The outer workflow permits at most three automatic repair rounds (including `TEST_PASS` with `production_changed=true` re-entry). `prizmkit-code-review` and `prizmkit-test` also maintain their own bounded internal review/repair limits. When an outer limit is reached, set `terminal_status` to `WORKFLOW_BLOCKED` (keeping `status=failed`), preserve the cause, and provide the next recovery entry instead of claiming success.

## Handoff Rules

1. An atomic stage performs only its own stage, writes its truthful result and artifacts, and returns control.
2. When `orchestrator` is non-null, only that orchestrator invokes the next skill.
3. Every handoff preserves the exact same `artifact_dir`.
4. A host that supports skill-to-skill invocation may continue automatically; a host without that capability reports the exact `resume_from` skill and stops cleanly.
5. External automation invokes atomic stages directly without nesting `prizmkit-workflow`, and workflow state never replaces or absorbs an external host checkpoint.
6. After `COMMITTED`, `next_stage` and `resume_from` are `null`, and `terminal_status` is `WORKFLOW_COMPLETED`.

## Recovery

When state is missing, stale, or inconsistent:

1. Reuse current context, then read `spec.md` and `plan.md` as needed.
2. Inspect task markers and the current workspace.
3. Read `review-report.md` when needed to establish review authority.
4. Validate that `test-report.md` and `test-result.json` exist, agree (including `production_changed`), and reflect the claimed result.
5. Validate `retrospective-result.json` when retrospective is claimed complete.
6. Verify the commit when commit is claimed complete.
7. Let an active external host validate its own checkpoint independently.
8. Reconstruct the latest safe predecessor stage and report the reconstruction.
9. Continue only from the first incomplete or invalid stage.

Stale state never bypasses review, testing, retrospective, commit validation, or external checkpoint enforcement.
