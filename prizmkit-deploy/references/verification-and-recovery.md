# Deployment Verification and Recovery

Use this reference after an action, when a required observation fails, after an unknown write outcome or interruption, and before returning a deployment result. Verification observes actual state; it does not infer success from a zero exit, accepted request, healthy old release, or repeated execution of a stronger producer.

## Minimum Sufficient Verification

Build the observation set from the selected Profile and actual target. Each observation contains:

```text
name, required, status, evidence
```

Status is one of:

```text
PASSED, FAILED, INACCESSIBLE, NOT_APPLICABLE
```

Use configured project-native health and external paths when they exist. Do not invent a conventional health URL or port. When no dedicated health boundary exists, the minimum deployment evidence is:

1. the selected target operation completed rather than merely being accepted;
2. the expected runtime/release identity exists;
3. the intended live/offline state is observed;
4. a bounded startup/log observation has no known fatal condition when such output exists and is accessible.

A local development Profile may succeed on that minimum. A Profile policy may require configured health, an external URL, or the real traffic path; every required observation must be `PASSED`. `INACCESSIBLE` and `NOT_APPLICABLE` remain truthful results, not passes.

Reuse current project-native build/test/package evidence only when it matches source/release, toolchain, selected command scope, target assumptions, and terminal result. Verification consumes producer evidence and observes runtime postconditions; it does not rerun the producer.

Bind every observation to the selected Profile, target fingerprint, and desired release. Bound and redact evidence. Persist concise statements, never raw output or full logs.

## Convergence Verification

For redeploy, observe:

- desired live release identity and expected replicas;
- actual live/traffic selector and whether old/new units receive traffic;
- bounded rollback releases retained by Profile policy;
- persistent data and shared dependencies preserved;
- exact superseded, failed, temporary, orphaned, and locked resources required to be absent.

Do not mark old live superseded before the desired candidate reaches handoff. Success requires desired live plus the expected retained/retired inventory. A healthy desired release with required old runtime/orphans remaining is not converged. Unknown ownership remains one shared/ownership decision and prevents destructive cleanup.

## Forward Progress

On an ordinary failure, keep the desired release fixed and preserve evidence about the last proven action. Then:

1. stop only actions that depend on the failed postcondition;
2. observe current target, live selector, runtime, data, and exact owned temporary resources;
3. classify a possible write as applied, not applied, or indeterminate;
4. perform already-authorized cleanup that cannot harm old live, persistent data, or shared resources;
5. choose the smallest bounded diagnostic action;
6. repair deployment configuration, restart, or redeploy the same desired release when current evidence proves that next action;
7. return `WAITING_USER` with one action when no automatic forward action remains.

A temporary return to the previous release is not deployment success. Use emergency isolation or temporary old traffic only to contain data damage, security exposure, or continuing user harm. The desired release remains pending until it becomes live and converged or no safe path exists.

Each failing step has one initial action and at most two evidence-supported repair rounds. Re-observe before each round. A different proven action may use the remaining budget, but wrappers cannot reset the limit or convert retries into an unbounded loop.

## Failure Boundaries

### Before a Write

A failed prerequisite or capacity check leaves target live state unchanged. Choose a smaller safe action, request one exact human action, or return `FAILED` when the desired release cannot be made deployable and no continuation exists. Report any exact temporary resource already created.

### Before Handoff

Keep the proven old release live. Diagnose or clean only the exact failed candidate resources authorized by the deployment envelope. Do not delete old live to force progress.

### After Handoff

Observe the actual selector and both release states. When return to the retained proven release is supported and safe, restore and verify old live immediately, then diagnose and repair the still-desired release. If reversal has unresolved data or shared-resource effects, contain harm and return one exact action. Never remove persistent/shared dependencies or hide failed convergence by deleting unexplained resources.

### Required Health Failure

A required health failure prevents `SUCCEEDED`. Before handoff, keep old live and repair the candidate. After handoff, restore the retained proven release when reversal is safe, verify availability, and continue bounded diagnosis of the desired release. The restoration is not terminal deployment success.

### Profile Record Failure

A Profile record failure does not authorize replaying target writes or rolling back a healthy desired release. Report actual live/convergence state and that local evidence is stale, preserve the rejected candidate record, and rediscover target state before a later record repair. The conversation result may describe a live successful target while separately reporting the record failure; never claim the record was updated.

## Unknown Outcome

After timeout, disconnect, or interruption during a possible write:

1. inspect target state using the planned project-scoped read-only observation;
2. if applied, verify postconditions without replay;
3. if not applied, retry only when the action is proven idempotent and its budget remains;
4. if indeterminate, return `WAITING_USER` with the exact inspection/replay decision and duplicate-effect warning.

Never infer “not applied” from a missing response. Never rerun a material producer merely to reconstruct history.

For a directly managed remote machine, reconnect through the same verified SSH destination and authentication identity used for the action. A successful SSH connection proves access only; it does not prove that the desired release, runtime, selector, health, or cleanup postconditions succeeded. An unexpected host key or destination is an identity conflict, not evidence that the write was unapplied.

## Interruption and Resume

Load only the selected Profile record's current, latest result, minimal recovery, and bounded observations. Then rediscover project revision, target fingerprint, connection transport and destination, authentication identity, desired release eligibility, actual live/candidate inventory, selector, owned residuals, configured health, and relevant tool capability. For a directly managed remote machine, re-establish the same verified SSH binding before inspecting or resuming target actions.

Resume from the first unproven current→desired action. Do not reconstruct commands from history summaries. When observed identity/effects differ, discard the stale proposed action and derive the next action from current evidence. If another operation already targets the same Profile/desired release, attach to it rather than creating a candidate.

For quick or no-confirmation deployment, continue every safe bounded forward action without waiting for progress approval. Keep intermediate updates concise and non-blocking, and notify the user after terminal verification. A missing indispensable fact may still produce `WAITING_USER`, but it contains exactly one action rather than a list of alternatives.

A human “done” response is a signal to revalidate the pending postcondition, not proof. Clear recovery only after `SUCCEEDED` or a non-resumable `FAILED` result is recorded.

## Terminal Decision

Return exactly one status:

| Status | Condition |
|---|---|
| `SUCCEEDED` | Desired release is live when deployment applies, all required observations pass, required inventory converges, and no effect needed for correctness remains unknown. |
| `WAITING_USER` | Exactly one identity, target, release-source, unresolved data-effect, shared/ownership, source-fix, or indeterminate-outcome action can resume the same desired operation. |
| `FAILED` | No safe continuation exists, the desired release is unsupported/unrecoverable within scope, or the user stopped the operation. |

A release may be live while a Profile record update failed; state both facts. A healthy old release, completed rollback, or partially live candidate never converts an incomplete desired deployment to `SUCCEEDED`.

## Final Result

Return and, when valid, persist one concise result containing:

- status and operation;
- selected Profile and target reference;
- desired and actual live release;
- each selected verification observation with required/status/evidence;
- bounded residual resources and rollback availability;
- exactly one `next_actions` entry for `WAITING_USER`, identical to `recovery.pending_action.action`, or one evidence-backed reason for `FAILED`;
- Profile record update outcome in the conversation summary.

Do not persist unrelated conversation, confirmation transcripts, raw diagnostics, credentials, or full logs. Secret values and credential-bearing URLs/headers/environment assignments are omitted before display or storage.
