---
name: "prizmkit-deploy"
description: "Deploy, verify, operate, repair, and roll back the current project across local, SSH server, container/Docker, or cloud hosting environments, plus optional post-deploy CI/CD or hot-reload setup. Use whenever the user asks to deploy, redeploy, promote, take over, inspect status/health/logs, restart, rollback, resume, or decommission an app, site, or API—including 「部署到测试/正式环境」「回滚上线」「查看线上健康和日志」「配部署 CI/CD」. Do not use for application feature coding, general unrelated server admin, or local Git commits (use prizmkit-committer), and clarify ambiguous 'ship it' requests when commit versus deploy is unclear."
---

# PrizmKit Deploy — Intent-First Fast-Path Gateway

`/prizmkit-deploy` deploys and operates the current project through semantic capabilities proven from current project, target, tool, and official evidence. Product, provider, controller, language, framework, tool, and operating-system names are evidence, not protocol routes.

Universal deployment means choosing the shortest truthful path for the observed target. It does not mean inventing unsupported commands or bypassing a human-only boundary.

## Scope

Use this Skill for:

- first deployment, redeploy, release promotion, and existing-deployment takeover;
- status, configured health, bounded logs, restart, stop, rollback, and history;
- deployment validation, diagnostics, interrupted-operation resume, and decommission/forget intent;
- optional post-success remote CI/CD or local continuous-development setup.

Do not use it for unrelated application implementation, general server administration, or resources outside the selected environment and its necessary deployment dependencies. If the user says only “ship it” without explicitly invoking this Skill, clarify commit versus deploy; explicit invocation means deploy.

Deployment verification is Release-and-target convergence, not a generic software-development lifecycle. A caller cannot add hidden planning, review, commit, or exhaustive unit/integration/contract/browser test prerequisites. Run only checks required by the selected project-native deployment/preflight controller or by target-appropriate deployment verification, unless the user separately requests broader development work. A selected immutable worktree Release does not require creating a Git commit.

## Invocation and Authority

```text
/prizmkit-deploy               → deploy the project default environment
/prizmkit-deploy <environment> → deploy the named environment
/prizmkit-deploy plan          → discover and preview without writes
```

An existing Profile ID remains a compatible internal locator, but ordinary interaction uses environment names. Default to one deployable unit. Enable multiple units only when project-native configuration proves independent targets or lifecycles. When multiple environments exist, use the configured default environment; ask one target question only when no default exists and current evidence cannot identify one environment unambiguously.

Explicit deploy invocation authorizes the standard deployment envelope: project reads, build/package, project-declared dependency resolution, non-destructive native migration, candidate creation, start/restart, live handoff, minimum verification, bounded retry, exact old-release retirement, failed-candidate/temporary-resource cleanup, and the selected environment's internal Profile record update.

User intent controls optional confirmation and backup policy for the selected operation. For quick deployment, no-confirmation intent, or equivalent wording, collect only information indispensable to identify the target, authenticate, choose the release source, bind the release, or resolve an otherwise unknowable effect. Continue bounded discovery, execution, repair, recovery, and verification until a terminal outcome. Keep progress updates concise and non-blocking, then notify the user of the final verified result.

An explicit no-confirmation instruction satisfies any confirmation or effect decision already identified within the user's established authority; do not ask again. An explicit no-backup instruction creates no new data backup, snapshot, or retained application rollback copy for this operation. Preserve current live only until the desired candidate is proven, then retire exact superseded runtime after handoff. Leave unrelated pre-existing backups untouched unless the user explicitly requests their deletion. These instructions do not invent missing facts, choose whether uncommitted code is deployed, make unknown effects bounded, bypass target identity, or establish ownership the user has not demonstrated.

Explicit permission to use local SSH credentials authorizes target-scoped use of configured SSH aliases, agent identities, and key files through the installed `ssh` executable. Do not ask whether to use them again. Let SSH consume the credential; do not read, copy, print, upload, or request the private-key value. This permission does not identify a missing destination, accept an unverified or changed host key, or authorize unrelated hosts.

Do not ask for a second complete-plan confirmation for standard actions. Before returning `WAITING_USER`, exhaust bounded read-only discovery, unambiguous target resolution, configured non-interactive authentication, and every safe bounded forward action. Pause only when no safe automatic continuation remains and the next action requires:

1. a release-source choice because tracked or untracked worktree changes exist;
2. an identity or authentication action only the user can complete after established credentials have been tried;
3. a target choice that remains absent, conflicting, or ambiguous after current evidence is inspected;
4. an irreversible data effect not already accepted for this exact target and action, or a data effect that remains insufficiently bounded;
5. a shared or unknown-ownership resource decision not already resolved within the user's established authority.

A missing Profile record, ordinary first deployment, selected-target connection, known bounded downtime, material work inside the standard envelope, or missing rollback mechanism does not create a confirmation. Disclose relevant effects while continuing. Privileged or global work outside the selected environment's established target boundary is an authorization/ownership decision and pauses before execution.

When SSH still cannot connect after bounded target-scoped discovery and use of authorized local credentials, diagnose the observed failure class before pausing. Report why connection failed, which non-sensitive binding was attempted, and exactly which destination, username, port, proxy/VPN, trusted host-key fingerprint, public-key registration, network rule, SSH service, or remote permission fact must change for future automatic access. Return one connection-enablement action, then retry and perform the server work yourself. Never ask the user to log into the server and run deployment commands on this Skill's behalf.

## Managed Artifacts

Prefer project-native deployment configuration. PrizmKit owns only:

| Identity | Role |
|---|---|
| `prizmkit.deploy.json` | Optional version-controlled non-sensitive declaration index for Profile hints and policy |
| `.prizmkit/deploy/profiles/<profile-id>.json` | One local non-sensitive current/result/recovery record per stable Profile |

A missing Profile record means only that PrizmKit has not recorded this location. Resolve a provisional target from the explicit request, valid declaration and referenced native configuration, or one unambiguous project-native target. Inspect the target directly and derive the stable lowercase Profile ID after resolution. Do not pause merely because the record is absent or the target came from a valid declared default. Ask one target question only when no location resolves, multiple candidates remain, or target evidence conflicts. Absence never proves the target is empty; adopt observed current state instead of creating a duplicate deployment.

Keep actual IP addresses, URLs, credentials, and dynamic endpoints out of Profile IDs and filenames. Use non-sensitive target references and fingerprints inside managed objects. File count grows only with declared environments, never with deployments, releases, phases, capabilities, history entries, or recovery events.

Validate either managed artifact through one read-only entry point using a compatible Python 3 interpreter resolved through the current Host's executable capability (do not require one operating-system-specific command name): `<resolved Python 3 interpreter> "${SKILL_DIR}/scripts/validate-deploy-artifact.py" --kind <declaration|record> "<path>"`.

The validator loads the matching shipped JSON Schema, applies structural and semantic checks, and for a Profile record requires `<path>` to end in `<profile.id>.json`. Use managed fields only when validation passes. On failure, preserve the rejected candidate and actual target state; never replay or roll back deployment work merely to repair a record. Profile record writes are part of the standard deploy envelope. Modifying the optional version-controlled declaration remains an explicit project-file request.

When legacy `.prizmkit/deploy/` evidence exists, read `${SKILL_DIR}/references/legacy-migration.md`. Preserve uncertain evidence and stop legacy writers.

Secret values stay in user- or target-owned Secret systems. Managed artifacts contain only names, external source references, and presence states. Never persist raw command output or full logs.

## Deployment Unit, Environment, and Fast Path

Default to one deployable unit and resolve its environment from the explicit request, the valid declared default, one project-native default, or one unambiguous observed target.

Read `${SKILL_DIR}/references/fast-path-selection.md` after resolving the operation and candidate environment. Select the smallest controller supported by current evidence, then load only the matching playbook:

- project-native command or controller → `${SKILL_DIR}/references/playbook-project-native.md`
- repository-hosted deployment → `${SKILL_DIR}/references/playbook-repository-hosted.md`
- image or multi-service container deployment → `${SKILL_DIR}/references/playbook-container.md`
- direct remote machine, process supervisor, or reverse-proxy handoff → `${SKILL_DIR}/references/playbook-remote-runtime.md`
- no specialized match → `${SKILL_DIR}/references/playbook-generic-fallback.md`

Products and tools are evidence examples, not protocol identifiers. Existing project-native coordination decides whether multiple units deploy together or independently.

A cloud server, virtual machine, or directly managed host remains a direct remote-runtime target when project evidence establishes shell access. On that path, use the installed `ssh` executable as the default connection transport. A provider dashboard does not reclassify the machine as repository-hosted deployment. Do not use browser automation or a web terminal as a substitute for SSH to transfer a Release, execute deployment commands, or inspect runtime state. Browser automation is eligible only for an exact authoritative control-plane operation when no project-native command, API, CLI, or SSH path can perform that operation; it never bypasses identity or authentication boundaries.

## AutoDeploy Workflow

### 1. Resolve Unit and Environment

1. Treat the project as one deployable unit unless project-native evidence proves multiple independent units.
2. Resolve the explicit or configured default environment automatically.
3. Inspect one unambiguous target before creating an internal Profile record.
4. Ask one environment/target action only when no unique target resolves.

Profile records remain internal state caches. Existing unified deployment controllers preserve their coordination boundary; otherwise independent units remain independent. When the same environment already has recoverable work, attach to or resume it instead of creating a second candidate.

### 2. Observe Current and Select a Fast Path

Read only the project-native files and target observations needed to establish:

- current source/release and the environment policy's latest allowed release;
- actual target identity, authorization, live selector, runtime units, and configured health;
- exact project-owned candidates, rollback releases, superseded units, failed attempts, temporary resources, and orphans;
- persistent/shared dependencies that must not be retired;
- project-native reports or immutable artifacts that can be reused;
- selected commands and material child effects through an executable, target-native, or human boundary.

Use `fast-path-selection.md` to select one evidence-backed controller and load only the implicated playbook. Current target and project-native control-plane evidence outrank the local Profile summary. Reconcile drift from observed state. Do not expose Secret values or substitute conventional ports/endpoints for observed configuration.

Read `${SKILL_DIR}/references/capability-contract.md` when selecting or deriving an action.

### 3. Bind Desired Release

Fix one desired release for the operation:

1. use the environment policy's latest eligible immutable project artifact when available;
2. otherwise, when the worktree is clean, use the current committed revision;
3. when the worktree is dirty, return one `WAITING_USER` release-source action with mutually exclusive choices: current worktree, current commit, or stop;
4. when current worktree is selected, create a bounded immutable build input with a content identity, exclude ignored files and Secrets, and do not create a Git commit.

Keep the desired release fixed through retries and recovery. When current and desired are the same release and required minimum health passes, report the same release as converged and run no material build, package, release, or restart.

### 4. Converge

Read `${SKILL_DIR}/references/policy-and-execution.md` before a write or material action. Repeatedly:

1. compute the current → desired difference;
2. choose the smallest evidence-supported next action;
3. activate only the conditional Gates implicated by that action;
4. execute once, then allow at most two evidence-supported repair rounds for that failing step;
5. observe the result before selecting another action.

Each repair round starts from fresh target observations. Do not repeat the same action after the same failure unless new evidence changes its preconditions or executable shape.

For redeploy, preserve the proven old live release until the candidate passes its handoff boundary. After handoff, retain the bounded rollback set and retire exact superseded, failed, temporary, and orphaned project-owned runtime resources. Persistent/shared dependencies are never superseded merely because application code changed.

Ordinary failure uses forward progress: diagnose, repair project-owned deployment configuration, restart, or redeploy the same desired release within the two-round repair budget. A temporary return to an old release protects availability but does not change desired or count as success.

### 5. Verify and Record

Use the Profile's configured verification when present; otherwise require the minimum target-operation, expected runtime/release identity, intended live state, and bounded startup evidence available for that target. Do not invent a fixed health endpoint. Read `${SKILL_DIR}/references/verification-and-recovery.md` only when those observations cannot directly establish ordinary success or when failure, unknown outcome, rollback, interruption, or resume handling applies.

Success requires the desired release live and the Profile converged. Write one concise result to that Profile record. A record-write problem never authorizes replaying a deployment; report the actual target state and rediscover before record repair.

Terminal status is exactly one of:

```text
SUCCEEDED, WAITING_USER, FAILED
```

`WAITING_USER` is resumable and contains exactly one non-sensitive `next_actions` entry matching `recovery.pending_action.action`. Never return multiple user actions. Use `FAILED` only when no safe continuation exists or the user stops the operation.

### 6. Offer Automation

After deployment has already reached `SUCCEEDED`, detect existing project-native automation and classify the controller/target boundary from observed evidence rather than the Profile ID or environment label. When no suitable automation exists, include one concise recommendation in the terminal success result:

- for a remote environment backed by a GitHub repository, offer a GitHub Actions CI/CD setup with project-appropriate push, tag/release, or manual trigger policy;
- for another remote repository, offer only an equivalent supported by current project/host evidence;
- for a local environment, offer project-native watch/hot reload, incremental restart, container sync/watch, or a lightweight commit-triggered local deploy.

Automation setup is optional and separate from the completed deployment. In ordinary interaction, the user may accept the recommendation as a new optional operation after deployment succeeds. A decline or setup failure does not change `SUCCEEDED`. Do not create a PrizmKit automation-state file; detect automation from project-native workflow/config evidence. Credentials remain in the repository host or target Secret system.

For quick or no-confirmation deployment, do not turn automation into another question. Always provide the one non-blocking recommendation when suitable automation is absent.

## Output

Report:

- terminal status and operation;
- selected environment and target reference, plus the internal Profile record result when one exists;
- for failed SSH access, the observed failure class, attempted non-sensitive binding, exact missing connection fact or durable server/cloud configuration change, and one retry action;
- desired and actual live release;
- concise verification observations and residual resources;
- rollback availability without treating it as required approval;
- one exact recovery action for `WAITING_USER`, or the evidence-backed failure reason;
- one non-blocking automation recommendation after successful convergence when suitable automation is absent.

Bound and redact all output. A command exit, queued control-plane request, healthy old release, or completed rollback is not proof that the desired deployment succeeded.

## Interaction Examples

- Clean worktree plus configured default environment: resolve the environment, deploy, repair if needed, verify, and return `SUCCEEDED` without a blocking question.
- Dirty worktree: return one action such as “Choose this deployment's Release source: current worktree, current commit, or stop.” Resume the same operation from the selected source.

## Conditional Reference Loading

Load only the branch needed now. The controller branch and matching playbook are selected in §Deployment Unit, Environment, and Fast Path.

- action derivation or evidence conflict → `${SKILL_DIR}/references/capability-contract.md`
- write, material work, migration, redeploy, dependency, promotion, or automation setup → `${SKILL_DIR}/references/policy-and-execution.md`
- success cannot be established directly, or failure, unknown outcome, rollback, interruption, or resume applies → `${SKILL_DIR}/references/verification-and-recovery.md`
- Profile record read/write → `${SKILL_DIR}/references/deploy-record-schema.json` through the single artifact validator
- declaration read/write → `${SKILL_DIR}/references/deployment-declaration-schema.json` through the single artifact validator
- existing legacy evidence → `${SKILL_DIR}/references/legacy-migration.md`
- an explicitly requested real external-resource test rather than an ordinary selected-environment deployment → `${SKILL_DIR}/references/real-resource-test-policy.md`
- reviewing, optimizing, or modifying this skill (do not load during ordinary deployment runs) → `${SKILL_DIR}/design.md`
