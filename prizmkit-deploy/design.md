# PrizmKit Deploy — Design Framework

## 1. Design Purpose & Architecture Layering

`prizmkit-deploy` is the independent post-development deployment and operations entry point in PrizmKit L1. It deploys, verifies, operates, repairs, and rolls back projects using observed project-native and target evidence rather than hardcoded provider protocols.

Architecture layers:

- **Gateway & Workflow (`SKILL.md`)**: Defines intent-first authority, bounded confirmation/pause rules, managed artifact boundaries, release binding, convergence loop, terminal statuses (`SUCCEEDED`, `WAITING_USER`, `FAILED`), and post-success automation suggestions.
- **Deterministic Validator (`scripts/validate-deploy-artifact.py`)**: Read-only standard-library validator enforcing closed JSON Schemas, forbidden sensitive-field bans, cross-field invariants, UTF-8/BOM-safe strict JSON loading, and exact case-sensitive Profile filename-to-ID binding across case-sensitive and case-insensitive filesystems without dereferencing symlinks.
- **On-Demand References (`references/`)**: Closed schemas (`deploy-record-schema.json`, `deployment-declaration-schema.json`), `fast-path-selection.md`, controller playbooks, capability/policy/recovery contracts, and migration/real-resource policies—loaded conditionally to minimize context overhead.

## 2. Core Principles & Judgment Criteria

- **Evidence-First Fast Path**: Select the smallest project-native or target-native controller proven by current evidence; product, OS, and cloud names are evidence examples, not protocol routes.
- **Safe Convergence Over Speculation**: Preserve live availability until the candidate passes handoff; cap repair rounds to two evidence-backed attempts per failing step; never replay a deployment solely to fix a record write.
- **Cross-Platform Determinism**: Resolve Python 3 via host executable capability (never hardcode `python3`), quote paths containing spaces, accept UTF-8 BOM JSON without loosening strict UTF-8 validation, and verify on-disk directory entry casing without `Path.resolve()`.

## 3. Non-Negotiable Boundaries

- **Independence**: Never couple `prizmkit-deploy` into the six-stage development lifecycle gate or depend on L2 planners/runtimes.
- **Secret & Target Safety**: Never store secret values, private keys, or raw logs in managed artifacts; never bypass authentication, host-key verification, or irreversible-effect human boundaries.
- **Symlink & Schema Integrity**: Never relax schema checks, forbidden-field bans, symlink rejection (`INPUT_NOT_REGULAR_FILE`), or exact filename-to-Profile-ID binding.
- **Anti-Overfitting**: Do not hardcode provider-specific recipes or one-off deployment workarounds into core protocol rules.

## 4. Iteration Admission & Maintenance Process

- **Admission Bar**: Accept changes that fix verifiable contract/portability gaps, strengthen schema or filesystem determinism, or clarify conditional playbook boundaries while preserving zero regression on POSIX/macOS.
- **Maintenance Rule**: Read this `design.md` before and after modifying `prizmkit-deploy`. Revise `design.md` only when core architectural layers, judgment criteria, or non-negotiable boundaries actually change.
