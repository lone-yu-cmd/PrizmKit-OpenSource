# PrizmKit

[简体中文](README.zh-CN.md)

PrizmKit is a platform-agnostic collection of Agent Skills for completing one formal software requirement through a structured lifecycle:

```text
plan → implement → code-review → test → retrospective → committer
```

The toolkit gives each stage a clear responsibility, preserves handoff state, routes repairs through the affected quality gates, synchronizes durable documentation and layer rules, and verifies the complete Git-visible workspace before creating a local Conventional Commit.

## Why PrizmKit?

AI coding sessions often blur planning, implementation, review, testing, documentation, and commit responsibilities. PrizmKit separates those responsibilities while keeping them connected:

- requirements begin with explicit goals, acceptance criteria, and independent plan review;
- implementation follows a reviewed task plan with checkpoint tracking and local verification;
- the Main Agent reviews and repairs the complete change before final testing;
- project-native testing validates the final reviewed workspace with structured evidence;
- durable Prizm documentation and optional layer rules are synchronized before commit;
- the complete Git-visible workspace is validated for freshness, coherence, and safety before creating a verified local commit (without auto-pushing).

## Skill Map

```text
PrizmKit
├── prizmkit
│   └── Framework introduction and navigation
├── prizmkit-workflow
│   └── One-entry orchestration for the formal requirement lifecycle
├── prizmkit-init
│   └── Recommended one-time project initialization
├── Formal requirement lifecycle
│   ├── prizmkit-plan
│   ├── prizmkit-implement
│   ├── prizmkit-code-review
│   ├── prizmkit-test
│   ├── prizmkit-retrospective
│   └── prizmkit-committer
├── prizmkit-prizm-docs
│   └── Independent Prizm documentation management
└── prizmkit-deploy
    └── Independent deployment and operations entry point
```

## Installation

Install this repository with a skills-compatible installer:

```bash
npx skills add <owner>/<repository>
```

Follow the installer prompt and select the PrizmKit skills you want. Install all six formal lifecycle skills to use the complete requirement lifecycle.

This repository publishes platform-neutral `SKILL.md` sources. The host determines where skills are installed, which tools they may use, and whether one skill can invoke the next automatically.

## Quick Start

### 1. Entering a Project for the First Time

Run `prizmkit-init` to inspect the project and create useful PrizmKit context:

```text
/prizmkit-init
```

- **Existing repositories (Brownfield)**: detects the tech stack and development layers (`frontend`, `backend`, `database`, `mobile`), runs an optional infrastructure quick scan, and builds L0 `root.prizm`, L1 module indexes, and source-evidenced L2 detail docs for core submodules.
- **Empty repositories (Greenfield)**: creates a minimal L0 `root.prizm` skeleton without empty placeholder L1/L2 docs.

Initialization is recommended, not mandatory. If it has not run, `prizmkit-plan` explains the benefits and can continue using the README, manifests, project rules, source tree, and relevant source files as fallback context.

### 2. Start a Formal Requirement

For the one-entry experience, invoke:

```text
/prizmkit-workflow <requirement>
```

It coordinates the same six stage skills and preserves the requirement context. When an existing codebase lacks `.prizmkit/rules/<layer>-rules.md` for affected layers, `prizmkit-workflow` can also generate lightweight non-interactive cold-start rules before planning. You can also invoke `/prizmkit-plan` directly when you want to start or control the lifecycle manually.

The formal lifecycle is fixed:

```text
prizmkit-plan
  → prizmkit-implement
  → prizmkit-code-review
  → prizmkit-test
  → prizmkit-retrospective
  → prizmkit-committer
```

All six stages run for a formal requirement. A stage may select a scope-appropriate depth, but it is not silently skipped.

### 3. Verified Local Commit

Before creating a local Git commit, `prizmkit-committer` inspects the complete Git-visible workspace and reports:

- the full candidate path set (and any intentionally local causal bookkeeping path);
- change summary and diff statistics;
- sensitive-content, merge-state, and evidence-freshness checks;
- Prizm documentation validation status (when `.prizmkit/prizm-docs/root.prizm` and validator scripts exist);
- the proposed Conventional Commit message.

After reporting and re-validating the workspace, `prizmkit-committer` creates and verifies the local commit directly without pausing for a redundant confirmation. Remote `git push` is always outside this skill and remains an explicit user action.

### 4. Deploy Separately

Deployment is not a seventh requirement gate. Invoke it independently when needed:

```text
/prizmkit-deploy
```

## Formal Lifecycle

### Plan

`prizmkit-plan` creates and reviews:

```text
.prizmkit/specs/<requirement>/
├── spec.md
└── plan.md
```

It is the lifecycle entry point and preserves one `artifact_dir` for every later stage.

### Implement

`prizmkit-implement` executes the reviewed tasks, records checkpoints, and performs implementation-local verification. Initial implementation always proceeds to code review.

### Code Review

`prizmkit-code-review` is a bounded Main-Agent loop. The Main Agent:

1. reviews the complete current change;
2. adjudicates concrete findings;
3. directly repairs accepted findings;
4. runs targeted repair verification;
5. repeats until `PASS` or `NEEDS_FIXES`.

Full testing comes after review so the final test evidence corresponds to the final reviewed workspace.

### Test

`prizmkit-test` validates the final reviewed change with project-native tools and auditable evidence (`test-report.md` and `test-result.json`, including a synchronized `production_changed` boolean). Its valid terminal outcomes are:

- `TEST_PASS` — required scope-appropriate verification succeeded (`production_changed=false` advances to Retrospective; `production_changed=true` triggers an incremental delta Code Review and fresh Test);
- `TEST_NEEDS_FIXES` — reliable evidence shows a concrete defect remaining after the skill's own bounded internal repair loops;
- `TEST_BLOCKED` — environment, scope, evidence, or reliability prevents a trustworthy verdict.

`prizmkit-test` runs its own bounded internal repair and review loops before returning and never invokes another lifecycle stage. Documentation-only or formatting-only requirements still execute deterministic lightweight verification and return `TEST_PASS` when successful.

### Retrospective

`prizmkit-retrospective` examines the final reviewed and tested change (`production_changed=false`), writes `retrospective-result.json`, and:

- synchronizes affected `.prizmkit/prizm-docs/` files (`DOCS_UPDATED`) or records `NO_DOC_CHANGE` with a reason;
- optionally performs governed evolution of existing `.prizmkit/rules/<layer>-rules.md` files for verified durable patterns.

First-time documentation setup and out-of-band repair belong to `prizmkit-prizm-docs` instead.

### Committer

`prizmkit-committer` verifies all prior gates and evidence freshness for the complete Git-visible workspace, enforces global safety and sensitive-content checks, reports the candidate summary, stages cleanly, creates one verified local Conventional Commit, and never pushes automatically.

## Repair Routing

Repairs return through only the gates invalidated by the change:

```text
REVIEW_NEEDS_FIXES
  → implement
  → code-review

TEST_NEEDS_FIXES (affecting only tests, fixtures, or test-runner configuration)
  → implement
  → test

TEST_NEEDS_FIXES (affecting production code, runtime configuration, schema,
dependencies, or public interfaces)
  → implement
  → code-review
  → test

TEST_PASS with production_changed=true
  → delta code-review
  → fresh test

TEST_BLOCKED
  → pause without speculative production edits
  → resume from test when the environment is available
```

The outer lifecycle allows at most three automatic repair rounds (including `TEST_PASS` with `production_changed=true` re-entry). The internal code-review and test loops each have their own bounded round limits. When a limit or external blocker prevents completion, the workflow stops with evidence and a deterministic resume entry instead of claiming success.

## Automatic Handoff and Manual Fallback

PrizmKit defines semantic handoffs, not a platform-specific orchestration API:

```text
stage completes
  → persist truthful state
  → request the next semantic skill
```

- If the host supports skill-to-skill invocation, the lifecycle can continue automatically from `prizmkit-plan`.
- If it does not, the current stage reports exactly one next skill and persists the resume context.

A host without automatic handoff can still complete the same lifecycle by invoking the reported next skill.

## Workflow State

An active requirement may create:

```text
.prizmkit/state/workflows/<requirement-identity>.json
```

The file records the current stage, status, stage result, completed stages, repair round, repair scope, next stage, resume entry, and terminal status. It is only a workflow index:

| Information | Authority |
|---|---|
| Requirement goals and acceptance criteria | `{artifact_dir}/spec.md` |
| Implementation tasks and completion | `{artifact_dir}/plan.md` plus current workspace |
| Review findings and verdict | `{artifact_dir}/review-report.md` |
| Test semantics and native execution | `{artifact_dir}/test-report.md` |
| Terminal testing result | `{artifact_dir}/test-result.json` |
| Retrospective completion | `{artifact_dir}/retrospective-result.json` |
| Durable architecture knowledge | `.prizmkit/prizm-docs/` |
| Local commit | Git history and verified commit identity |
| Current stage and resume entry | Workflow state |

See [WORKFLOW-STATE.md](WORKFLOW-STATE.md) for the protocol.

PrizmKit does not prescribe whether a target project commits, ignores, or shares generated `.prizmkit/` state.

## Independent Skills

### `prizmkit-workflow`

Provides the one-entry experience for a formal requirement. It runs optional non-interactive cold-start layer rules preflight, coordinates the six existing lifecycle skills, preserves one `artifact_dir`, enforces review/test repair routes (including `TEST_PASS` with `production_changed=true` delta review re-entry), pauses on environment blockers, and drives verified local commit completion. It is an interactive single-requirement orchestrator, not a batch pipeline runtime.

### `prizmkit`

Explains the framework and routes users to the correct skill. It does not coordinate or execute the formal lifecycle itself.

### `prizmkit-init`

Provides recommended first-time project initialization (Brownfield core L2 deep init or Greenfield L0 skeleton, layer detection, and optional infrastructure quick scan). It is a soft prerequisite and may be skipped.

### `prizmkit-prizm-docs`

Manages `.prizmkit/prizm-docs/` across `Init`, `Hydrate`, `Note`, `Update`, `Status`, `Rebuild`, `Validate`, and `Migrate`, enforcing Value/Cleanup gates, soft UTF-8 byte targets (4096B for L0/L1, 6144B for L2), and a 16384B hard safety fuse. It is not an extra stage inside every formal requirement.

### `prizmkit-deploy`

Provides an intent-first fast-path deployment and operations gateway across project-native tooling, containers, remote SSH runtimes, repository-hosted platforms, or generic fallbacks, with optional schema-validated `prizmkit.deploy.json` declarations and `.prizmkit/deploy/profiles/<profile-id>.json` records. Deployment support varies by target and remains subject to host permissions, credentials, and infrastructure availability.

## Platform Compatibility

Compatibility has three distinct levels:

| Level | Meaning |
|---|---|
| Installable | The host can install and expose standard Agent Skills. |
| Resumable | The host can persist generated project artifacts and users can invoke the deterministic next skill. |
| Automatic handoff | The host can semantically invoke the next installed skill in the current lifecycle. |

The protocol is platform-neutral. Platform names and command forms are examples, not protocol identifiers or allowlists.

## Scope and Non-Goals

This open-source skills release does **not** include or require:

- `app-planner` or another multi-feature/batch planner;
- feature, bug, or refactor batch lists;
- pipeline launchers or an autonomous batch pipeline runtime;
- multi-requirement queueing, scheduling, or parallel orchestration;
- universal automatic handoff on every host;
- identical deployment automation for every target;
- automatic remote push, package publishing, or version management;
- permissions beyond the host's sandbox, tools, credentials, and environment.

Some skills optionally consult helper scripts or built-in baseline rules when installed by a fuller host setup (for example `.prizmkit/scripts/prizm-recall.py`, `.prizmkit/scripts/validate-prizm-docs.py`, or `.prizmkit/rules/builtin/`) and fall back gracefully when absent. `app-planner` remains an external extension outside this standalone skills package.

## Repository Layout

```text
PrizmKit-OpenSource/
├── README.md
├── README.zh-CN.md
├── WORKFLOW-STATE.md
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
├── scripts/
└── <skill-name>/
    ├── SKILL.md
    ├── assets/
    ├── references/
    └── scripts/
```

Individual skill directories include only the assets, references, and scripts they need.

## Security

Skills are instructions executed under the host's permission and safety model. They do not bypass approval requirements, sandboxes, secrets policy, or infrastructure authorization.

Report suspected security issues through the private process in [SECURITY.md](SECURITY.md). Do not publish secrets or exploitable details in a public issue.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for lifecycle invariants, validation, testing, and pull-request expectations. Community participation follows [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

PrizmKit is available under the [MIT License](LICENSE).
