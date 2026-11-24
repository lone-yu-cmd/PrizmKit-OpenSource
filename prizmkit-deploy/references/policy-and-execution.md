# Deployment Policy and Execution

Use this reference for a deployment write, material producer, migration, redeploy, promotion, dependency change, decommission, or optional automation setup. The selected action comes from the capability contract; this reference owns execution and conditional Gate policy.

## Invocation Policy

An explicit deploy invocation authorizes the selected Profile's standard deployment envelope. Show a compact execution summary for awareness, then continue without asking the user to approve the same ordinary plan again.

`deploy plan` is read-only. It reports the selected Profile, observed current state, latest allowed desired release, expected actions, downtime/data/rollback/resource/cleanup effects, verification, and optional automation opportunity without performing writes.

The standard envelope covers project-owned, bounded actions needed to build/package, resolve project-declared dependencies, apply non-destructive native migrations, create a candidate, start/restart, hand off live traffic, verify, retain bounded rollback when not explicitly declined, retire exact old runtime resources, clean failed/temporary resources, and update the selected Profile record.

For a selected directly managed remote machine, connecting and running bounded project-scoped actions through the established SSH destination are part of that standard envelope. Do not ask for another confirmation merely because the next executable is `ssh`; use established non-interactive credentials first. Explicit permission to use local SSH credentials authorizes the installed SSH client to consume the selected target's configured alias, agent, and key files without another question, but never authorizes reading or exposing private-key values. A missing Profile record or ordinary first deployment also does not create a checkpoint when one non-conflicting target resolves from current evidence.

### User Intent and Fast Completion

Treat explicit user constraints as operation policy. A quick or no-confirmation deployment collects only indispensable missing facts and keeps progressing through bounded deployment, repair, recovery, and verification until a terminal result. Effects summaries and progress updates remain concise and non-blocking; they do not become approval gates.

An explicit no-confirmation instruction satisfies already-identified confirmation and effect decisions within the user's established authority. Do not ask the same decision again. The instruction does not supply a missing target or authentication fact, establish unknown ownership, or make an unknown or unbounded effect safe.

An explicit no-backup instruction overrides default rollback retention for this operation. Create no new data backup, snapshot, or retained application rollback release. Keep proven current live through candidate proof and handoff, then retire exact superseded application runtime. Leave unrelated pre-existing backups and snapshots untouched unless the user explicitly requests their deletion. For a fully identified, bounded data action, no-backup intent records acceptance of the disclosed no-backup consequence and resolves that Data Gate decision without another question.

If a project-native tool or enforced target policy makes no-backup execution impossible, do not silently create a backup. Return exactly one `WAITING_USER` action naming the single conflict that must be resolved. Unknown or insufficiently bounded data effects remain unresolved because no-backup intent cannot supply missing effect evidence.

Exhaust bounded automatic discovery, target resolution, configured non-interactive authentication, and every safe bounded forward action before pausing with one exact `WAITING_USER` action. Pause only for:

1. an identity or authentication action that only the user can complete after established methods have been attempted;
2. a target choice still absent, ambiguous, or conflicting after current evidence is inspected;
3. an irreversible data effect not already accepted for the exact target and action, or data impact that cannot be bounded safely;
4. a shared or unknown-ownership resource decision not already resolved within the user's established authority.

Known bounded downtime, material work inside the standard envelope, and missing reliable rollback are disclosed while execution continues; they do not create another approval. Privileged/global work not already established by the selected target boundary is treated as an authorization or shared-ownership decision rather than silently executed.

## Effect and Resource Policy

Read-only project-scoped observations may run directly when their selected command is known, output is bounded, and no durable cache, temporary resource, material traffic, or charge is created.

Resource impact has three values:

| Impact | Policy |
|---|---|
| `negligible` | Small bounded observation with no durable material output; execute directly. |
| `material` | Finite build, test, cache, transfer, provider, or temporary-resource work; execute inside one internal aggregate budget without another confirmation. |
| `unbounded` | A material dimension, repetition, ownership, cleanup, or stop boundary is unknown; reduce to a finite action or request one human decision. |

A material budget covers aggregate attempts rather than resetting per retry. Establish enough controller/target capacity, timeout/attempt limits, owned temporary outputs, cleanup, and stop thresholds to prevent uncontrolled work. Do not free capacity by pruning unowned, global, persistent, or shared resources.

### Material Resource Lifecycle

Build, package, verification, and rehearsed candidate actions can create or enlarge producer caches, generated output, temporary candidates, and release artifacts beyond the selected environment's runtime. A successful command exit and an empty runtime inventory do not prove the material postcondition.

> Before running any selected action that may create or enlarge material resources, inspect the action and its material project-native children to identify every generated output, cache, runtime, service, artifact, candidate, persistent dependency, shared resource, and indirect producer effect. For each result, determine from current evidence whether it is a required deliverable, a useful and bounded reusable result, a persistent or shared resource outside cleanup ownership, or an exact project-owned temporary, failed, superseded, duplicate, or obsolete result. Reuse valid outputs and treat all retries and repairs as one operation so repeated execution does not accumulate retained copies. After success, failure, cancellation, timeout, or interruption, re-observe actual state, remove every safely owned result that should not remain, preserve persistent, shared, and unproven resources, and verify the complete residual state across all resource classes. Never infer complete cleanup from one empty runtime inventory, never use broad cleanup to manufacture capacity, and never report success while an unintended or unbounded material residual remains.

Do not run a material producer when current project-native evidence already covers the same source/release, toolchain, target assumptions, and required scope. Run the least expensive missing producer at most once for that binding. A changed binding starts a newly observed current→desired decision; it does not justify automatic repeated full rings.

## SSH Execution Boundary

For each selected SSH action, preserve the verified destination, authentication identity, proxy path, host-key evidence, and project-owned working boundary used during discovery. Execute the smallest exact remote command needed for the current difference, with bounded connection/action time and output. Reuse one proven connection binding across observation, transfer, write, and verification instead of silently changing users or endpoints between steps.

When local credential use is authorized, perform target-scoped discovery through the SSH client: resolve the selected destination's effective configuration, inspect available agent public-key fingerprints when relevant, and let SSH select its configured key files. Do not open private-key files to obtain their contents, enumerate unrelated host aliases or keys, or print local credential paths in the result.

Do not pass Secret values in command arguments, print private-key material, start a broad remote inventory, or bypass host-key verification. Attempt one bounded non-interactive connection with the established SSH configuration before deciding authentication cannot complete; continue immediately when it succeeds. If it fails, preserve bounded safe diagnostics and classify whether the cause is unresolved destination, name resolution, timeout/no route, connection refusal, host-key trust/conflict, unavailable local key/agent, public-key denial, SSH service policy, or connected-user authorization. Only then return one exact `WAITING_USER` connection-enablement action when user input is unavoidable. State the exact missing server fact or cloud/server configuration change needed for durable automatic access, then retry and perform the server work through SSH; never ask the user to log in and run deployment commands. If the target key or destination differs from established evidence, treat it as an identity conflict rather than a transient retry. After a disconnect during a possible write, use the same verified SSH destination to inspect actual state before considering replay.

## Current → Desired Loop

For one selected environment and its internal Profile record:

1. Observe authoritative target state, project revision, automation, live selector, owned resources, persistent/shared dependencies, and existing reusable evidence.
2. Bind the Profile policy's latest eligible desired release and keep it fixed for this operation.
3. If the same release is already live and required minimum health passes, perform no material build/package/release/restart action.
4. Compute the remaining difference and choose the smallest proven next action.
5. Activate only the Resource, Supersession, Data, Shared Resource, Human Checkpoint, or Unknown Outcome Gate that applies.
6. Execute once within its aggregate budget, then observe before selecting another action.
7. Continue until desired is live and the Profile inventory converges, or until one human action/no safe continuation remains.

When an active recoverable operation already targets the same Profile and desired release, attach to or resume that operation instead of creating another candidate. Different Profiles may progress independently; do not use one Profile's current/recovery as another Profile's state.

The target control plane and actual workload state outrank the Profile record. Reconcile drift before writing. A target-fingerprint mismatch or unexplained ownership conflict requires one target/ownership decision.

## Supersession Gate

When a current deployment exists, inventory exact live, candidate, rollback, superseded, failed, temporary, and orphaned project-owned units plus the live selector. Separate persistent data and shared dependencies before retirement.

Prefer an evidence-supported candidate/handoff transition:

1. keep the proven old live release;
2. create desired candidate without disturbing it;
3. run candidate pre-handoff checks;
4. switch the supported live/traffic selector;
5. verify desired through the actual live path;
6. unless the user explicitly requested no backup or rollback retention, retain the Profile's bounded rollback set; when neither project-native nor Profile policy defines one, retain one verified previous release if the target supports it, otherwise disclose rollback absence and continue without another confirmation;
7. retire exact superseded, failed, temporary, and orphaned runtime resources;
8. observe the converged inventory.

Use in-place replacement only when the target lacks coexistence and its downtime/data effects are known. Missing rollback alone does not pause, but irreversible data or unknown/shared effects do.

Candidate failure before handoff preserves old live and cleans exact candidate resources.

After handoff, a required verification failure returns the live selector to the retained proven release immediately when current evidence proves reversal is safe. Verify restored availability, then diagnose and repair the still-desired release. If reversal itself has unresolved data or shared-resource effects, contain ongoing harm and return one exact decision instead of guessing.

Restoring old live protects availability but does not change the desired release or count as deployment success. Persistent data, shared infrastructure, and unproven resources are never classified as old application runtime merely because code changed.

## Data and Dependency Gates

Use project-native locked dependency mechanisms and actual installed capability. Project-local or target-local declared resolution within the selected deployment is standard. Never silently install or replace a privileged/global dependency, guess a wildcard version, or transfer a controller dependency directory whose target compatibility is unproven.

For a data-affecting action, establish migration identity, old/new compatibility, locks/downtime, irreversible transformations, backup/restore evidence when required and not explicitly declined, traffic sequencing, post-migration verification, and unknown-outcome inspection. Non-destructive native migration can remain in the standard envelope. A user who explicitly accepts one fully identified, bounded irreversible action without backup has resolved that action's Data Gate; proceed without another confirmation and report the no-backup consequence in the terminal result. Insufficiently bounded impact still pauses for one data decision.

Do not treat a routing, certificate, firewall, load-balancer, domain, shared network/storage/database, or shared runtime change as project-owned until current evidence proves ownership and consumers. Shared or unknown ownership pauses before mutation.

## Build Once, Promote Many

When the project produces an immutable artifact, build it once for one source/toolchain binding. Test, staging, production, and custom Profiles should promote the same verified artifact identity when their release policies and target compatibility allow it. Do not rebuild merely because the destination Profile changed.

A production-like Profile may require an artifact already verified by another Profile. Promotion still observes the destination current state and performs only its missing transfer/release/configure/handoff/verification work.

When no artifact mechanism exists, use the current committed revision only when the worktree is clean. A dirty worktree pauses for one release-source action. If current worktree is selected, create a bounded immutable content identity without committing or including ignored files and Secrets.

## Retry, Unknown Outcomes, and Forward Work

Each failing deployment step receives one initial execution and at most two evidence-supported repair rounds. Re-observe the target before each round. A repair round may choose a smaller or corrected action; it does not blindly replay the failed wrapper.

Replay only a proven read-only or idempotent action whose current evidence shows the intended effect did not occur. Do not repeat the same failure without new evidence or reset the two-round budget through another wrapper. After the budget is exhausted, select a bounded diagnostic or a different proven forward action only when that action closes a newly observed difference.

After timeout, disconnect, or lost response during a possible write, inspect current target state before replay:

- applied: verify and continue without replay;
- not applied: retry only when the action remains idempotent and within budget;
- indeterminate: return one `WAITING_USER` unknown-outcome action rather than duplicating state.

Authentication denial, invalid input, target mismatch, destructive uncertainty, and unknown ownership are not automatic retry conditions.

## Secret, Log, and Output Policy

Secret values stay in external user/target systems. Actions and managed records contain only Secret names, source references, and presence. Omit credentials from URLs, headers, arguments, environment output, logs, errors, and summaries.

Bound logs by source, purpose, time and/or line count. Prefer omission when reliable redaction is unavailable. Do not run broad account, process, filesystem, network, or infrastructure inventory when a project-scoped observation answers the current question.

## Post-Success Automation

Assess automation only after deployment has already reached `SUCCEEDED`. When project-native evidence shows no suitable automation exists, the terminal result always includes one concise, target-compatible recommendation. The recommendation is not a condition of deployment success.

In ordinary interaction, ask whether to configure automation only after reporting deployment success; acceptance starts a separate optional project-file operation. For quick or no-confirmation deployment, provide the recommendation without asking another question.

### Remote Environment

When repository evidence identifies GitHub and the target supports non-interactive deployment, offer GitHub Actions. Ask the user whether to configure it and derive the trigger from project release policy; if no policy resolves main-branch, tag/release, or manual dispatch behavior, ask one trigger question.

Separate quick push and pull-request checks from CD. CD should reuse a verified immutable artifact when available and perform only the selected Profile's missing deployment, verification, and convergence work. Keep credentials in repository Environments/Secrets or the target Secret system. A production approval, when requested by the user, belongs to repository environment policy rather than repeated Deploy Skill confirmation.

For another repository host, offer only a semantically equivalent automation proven by current project and host capability. Do not route by provider name alone.

### Local Environment

Do not create remote CI/CD for local deployment. Offer the best existing project-native local loop in this order when supported: watch or hot reload, incremental build and restart, container file sync/watch, then a lightweight commit-triggered local deploy.

Local automation affects only the selected local environment. It does not run production migration, access a remote environment, or execute a complete release-candidate/production ring on every file save. When no incremental capability exists, keep manual one-click deploy rather than inventing scripts.

Do not create a PrizmKit automation-state artifact. Detect automation from project-native workflow/config files. A declined or failed setup does not change the completed deployment result.

## Profile Lifecycle

Removing a declaration entry or local Profile record does not remove a target deployment.

- **Decommission:** inventory exact Profile-owned runtime resources, obtain any data/shared decision that applies, remove only authorized target resources, and verify the intended offline state.
- **Forget:** remove only local PrizmKit management evidence after disclosing that the target is untouched.

Never infer decommission from file deletion or forget from a failed target cleanup.
