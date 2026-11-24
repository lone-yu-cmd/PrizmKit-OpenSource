# Deployment Capability Contract

Use this reference when current evidence must be converted into one deploy or operations action. Capability names express semantic outcomes; product, provider, tool, language, framework, controller, and operating-system names remain evidence only.

## Capability Vocabulary

```text
discover, connect, authenticate, build, package, transfer, configure, migrate,
release, start, stop, restart, rollback, status, health, logs, history, validate,
diagnose, takeover
```

Select only the capabilities required to close the current → desired difference. An unavailable prerequisite stays visible, but an unrelated capability does not need an empty descriptor.

## Evidence Precedence

Use current evidence in this order:

1. directly observed project-native configuration and target/control-plane state;
2. actual installed-tool capability, version, help, and authentication identity;
3. official documentation applicable to the observed version and target;
4. a valid optional deployment declaration;
5. the selected valid Profile record and preserved legacy evidence;
6. user statements, labeled as supplied rather than observed.

Lower evidence may identify what to inspect but cannot override current direct observation. Re-observe when project revision, target identity, tool version, authentication identity, native configuration, selected action, release input, live inventory, health boundary, or retention policy changes.

A maintained recipe is reusable only while its project, tool, target, artifact, command, health, ownership, resource, and cleanup fingerprint matches. Otherwise derive the action from current project evidence, real capability evidence, and applicable official documentation. A product name or remembered command is never enough for a write.

## Concrete Controller Input

Select concrete controller guidance through `${SKILL_DIR}/references/fast-path-selection.md` and its matching playbook before deriving a material action. The playbook supplies observed command knowledge; this contract still owns semantic action fields, evidence, effects, Gates, and verification.

For a direct remote target, load `${SKILL_DIR}/references/playbook-remote-runtime.md`. When that target exposes shell access, the installed `ssh` executable is the default implementation of semantic `connect`; a browser dashboard or web terminal is not an equivalent transport. Explicit permission to use local SSH credentials resolves the credential-use decision: allow SSH to use the selected target's configured alias, agent, and key files without another question, while never reading or exposing private-key material. Browser automation is considered only for an exact authoritative control-plane operation with no supported project-native command, API, CLI, or SSH path. An SSH authentication failure does not authorize a silent transport change. A remote playbook cannot bypass target identity, host-key, authentication, ownership, or unknown-outcome boundaries.

## Base Action Contract

Every selected automatic or human action contains only these base facts:

| Field | Contract |
|---|---|
| `purpose` | The current → desired difference this action closes. |
| `evidence` | Bounded current observations, origins, freshness, and conflicts; no Secret values. |
| `effects` | Project, target, traffic, data, credential, cost, and residual-resource effects that actually apply. |
| `action` | Complete executable plus arguments, target-native action, or one exact human action. |
| `verification` | Observable required and optional postconditions for this action. |

Keep executable and arguments separate where possible. Use project-relative working directories and external Secret systems because opaque interpolation can expose credentials or change command meaning.

Classify an action as automatic only when current evidence proves its target, effects, ownership, finite resource behavior, executable shape, and verification. Treat an explicit user decision for one fully identified action and effect, including no-confirmation or no-backup intent, as a resolved Gate decision within the user's established authority.

Before creating a Human Checkpoint:

1. complete bounded read-only discovery;
2. resolve any unique evidence-backed target;
3. try established non-interactive authentication;
4. honor an explicit decision already made for the exact identified effect.

Return one human action only when identity, target, irreversible or unbounded data effect, or shared ownership still requires a person. For failed SSH access, classify the observed resolver, network, host-key, authentication, service, or remote-authorization failure and request only the missing durable connection fact or configuration change; never delegate the deployment commands to the user. Missing facts and unproven ownership remain information boundaries because user intent cannot make them known. When no safe action can be established, report the missing evidence or unsupported capability instead of fabricating a command.

Evidence derivation basis such as maintained recipe or current dynamic derivation is internal provenance, not a user-visible deployment status and not a risk classification.

## Conditional Gates

Attach a Gate only when its condition applies:

- **Resource Gate:** material compute, memory, disk/cache, network, provider cost, temporary resources, or repetition.
- **Supersession Gate:** an existing live/candidate/rollback deployment may be replaced, retained, or retired.
- **Data Gate:** migration or another persistent-data effect occurs.
- **Shared Resource Gate:** another workload may consume the resource or ownership is uncertain.
- **Human Checkpoint:** unresolved identity/authentication/target choice after bounded automatic attempts, irreversible data, or shared ownership requires the user.
- **Unknown Outcome Gate:** a write may have happened but its result is not proven.

The applicable Gate owns its additional facts and policy. Do not add supersession to status/log actions, data analysis to a build without data effects, or a human checkpoint to an ordinary authorized write.

## Selected Command Expansion

Inspect only the command/action selected for execution and its material project-native children. Expand through manifest aliases, task runners, workflows, and scripts until each material branch reaches a known executable, target-native action, or human boundary. Record hidden repetition, parallelism, downloads, caches, generated/temporary outputs, provider calls, cleanup, and interruption effects.

Do not run an opaque wrapper to learn what it does. If a material child remains opaque, choose a smaller known action, ask for the exact human action, or report that no safe automatic action is available.

Read-only status, health, history, or bounded logs do not require expansion of unrelated build/release workflows.

## Release and Profile Evidence

Bind every action to one selected Profile, target fingerprint, and desired release when deployment is involved. Actual target state outranks a stale Profile summary. A missing Profile record means no PrizmKit-managed state exists, not that target confirmation is required. Use an explicit request, valid declared default/native configuration, or one unambiguous project-native/SSH target as a provisional locator, inspect it directly, and ask only when no unique non-conflicting target can be resolved. Never assume a first physical deployment.

Prefer an immutable project-native artifact. When test, staging, and production policies allow the same artifact, preserve its identity across environments rather than rebuilding. When no artifact mechanism exists and the worktree is clean, use the current committed revision. A dirty worktree requires one release-source action: current worktree with a bounded immutable content identity, current commit, or stop.

## Intent Starting Points

- **Deploy/redeploy:** discover current, bind desired, validate prerequisites, then select only the actions needed to converge release, runtime, health, retention, and cleanup.
- **Status/health/logs/history:** use project-scoped read-only observations and no local record write.
- **Restart/stop/rollback:** observe the exact current project-owned unit/release, perform the selected action, and verify the intended live/offline state.
- **Validate/diagnose:** run negligible observations directly; a material producer or invasive repair enters the deployment policy.
- **Takeover/resume:** rediscover ownership and actual effects before selecting a write; never reconstruct execution from a history summary.
- **Decommission/forget:** decommission changes exact target resources; forget removes only local management evidence. Never infer one from the other.

## Conflict Outcome

A conflict affecting project/target identity, authorization, selected command, data, live selector, health, release identity, or ownership prevents that action. Resolve it through a smaller read-only observation or one exact `WAITING_USER` action. Unrelated incomplete evidence does not block an otherwise proven action.
