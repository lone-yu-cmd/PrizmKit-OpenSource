# Project-Native Deployment Playbook

Use this playbook when the project already defines the selected deploy, release, status, health, logs, restart, or rollback controller.

## Activation Evidence

Evidence may include package-manager scripts, Make/Task targets, executable project scripts, deployment manifests, repository workflows, or documented project commands. Examples such as `npm run deploy`, `make deploy`, or `task deploy` are eligible only when the current project defines them.

## Derivation

1. Identify the exact working directory, environment input, Release source, authentication references, and expected target.
2. Expand the selected command through aliases and material child scripts until every branch reaches a known executable, target-native action, or human boundary.
3. Reuse project-native status, health, logs, rollback, and cleanup commands when their scope matches the selected environment.
4. Map the observed command effects to semantic capabilities and conditional Gates before execution.

Do not invent an undocumented flag or run an opaque wrapper to discover its effects.

## Repair and Verification

Repair project-owned deployment scripts or configuration when current parser, validation, help, or execution evidence identifies a bounded deployment defect. Do not change application business logic.

Verify the actual target, Release identity, live selector, required health, and owned residual resources after the project-native command completes. A command exit or queued workflow is not deployment success.

An existing deployment script is not by itself CI/CD. Classify automation only when current project evidence proves an automatic trigger and target handoff.
