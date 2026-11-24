# Changelog

All notable user-facing changes to PrizmKit will be documented in this file.

The project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and intends to use [Semantic Versioning](https://semver.org/spec/v2.0.0.html) for published releases.

## Unreleased

### Added

- Independent open-source Agent Skills package (`prizmkit`, `prizmkit-workflow`, `prizmkit-init`, the six lifecycle skills, `prizmkit-prizm-docs`, and `prizmkit-deploy`).
- Lightweight non-interactive cold-start layer rules preflight in `prizmkit-workflow` (`references/cold-start-rules.md`) and governed layer-rule evolution in `prizmkit-retrospective` (`references/rule-evolution-steps.md`).
- Brownfield core-module L2 deep initialization (`prizmkit-init/references/brownfield-deep-init.md`), plus `Hydrate` (`op-hydrate.md`) and `Note` (`op-note.md`) operations in `prizmkit-prizm-docs`.
- Intent-first fast-path deployment gateway with specialized playbooks (`fast-path-selection.md`, `playbook-project-native.md`, `playbook-container.md`, `playbook-remote-runtime.md`, `playbook-repository-hosted.md`, `playbook-generic-fallback.md`) and schema validation in `prizmkit-deploy`.
- Workflow-state protocol (`WORKFLOW-STATE.md`) for automatic handoff, deterministic manual fallback, repair routing, and recovery.
- English and Simplified Chinese user documentation.

### Changed

- `prizmkit-workflow` now triggers incremental delta `prizmkit-code-review` and fresh `prizmkit-test` re-entry when `prizmkit-test` returns `TEST_PASS` with `production_changed=true` (within the 3-round outer budget).
- `prizmkit-test` now returns `TEST_PASS`, `TEST_NEEDS_FIXES`, or `TEST_BLOCKED` backed by consistent `test-report.md` and `test-result.json` artifacts, with internal bounded repair/review loops.
- `prizmkit-committer` inspects the complete Git-visible workspace, validates prior gates/freshness/safety, reports the candidate summary, and creates and verifies a local Conventional Commit directly.
- `prizmkit-prizm-docs` enforces canonical UTF-8 soft capacity targets (4096B L0/L1, 6144B L2) and a 16384B hard safety fuse with deterministic horizontal splitting and snapshot delta verification.
- Streamlined the published skills repository layout to ship clean skill sources (`SKILL.md`, `assets/`, `references/`, `scripts/`) without internal test suites or Python cache files.

### Security

- Local commits enforce global merge-state, evidence-freshness, sensitive-file, and secret scans before staging and committing.
- Remote `git push` remains outside `prizmkit-committer` and requires explicit user action.
