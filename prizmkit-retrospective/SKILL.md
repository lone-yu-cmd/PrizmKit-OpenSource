---
name: "prizmkit-retrospective"
description: "Synchronize durable Prizm documentation and optionally evolve existing layer rules for caller-supplied project change paths, writing retrospective-result.json and returning RETRO_COMPLETE or RETRO_BLOCKED. Use whenever a completed code change needs incremental documentation sync, durable trap/rule/decision capture, or a resumed retrospective on exact change paths—including 「做完需求同步一下 Prizm 文档」「沉淀这次改动的坑和规则」. Do not use for first-time doc initialization, format validation, migration, or out-of-band drift repair after merges or branch switches (use prizmkit-prizm-docs), or when no exact project change paths are supplied."
---

# PrizmKit Retrospective

`/prizmkit-retrospective` synchronizes durable project documentation for one explicitly supplied project change. It performs targeted structural synchronization and durable knowledge injection, or records `NO_DOC_CHANGE` when no update passes the Value Gate.

For first-time documentation setup, validation, rebuild, migration, or out-of-band repair after docs drift, use `/prizmkit-prizm-docs` independently. Retrospective consumes the established Prizm documentation policy but never invokes that Skill.

## Input

| Parameter | Required | Description |
|---|---|---|
| `artifact_dir` | Yes | Exact caller-supplied directory in which to write `retrospective-result.json`. |
| `change_paths` | Yes | Exact caller-supplied non-`.prizmkit/` `change_paths` whose current project changes are the only authoritative documentation input. An explicit empty list is allowed only for a caller-requested no-change determination. |
| `change_summary` | No | Supporting context only; it cannot establish a fact that the supplied project paths do not establish. |

Do not discover a different artifact directory, expand the path set, or infer prerequisite work.

## Atomic Boundary

`prizmkit-retrospective` owns only targeted structural documentation synchronization, durable knowledge injection, optional Phase B governed evolution of existing `.prizmkit/rules/<layer>-rules.md` files, and `{artifact_dir}/retrospective-result.json` for the supplied paths. It does not invoke another Skill, does not read or mutate caller or checkpoint state, and does not choose stage order or routing.

It does not stage, commit, force-add, reset, checkout, or stash; it does not add, remove, or interpret `.gitignore` entries; and it does not directly edit generated platform outputs. `.prizmkit/**` is the PrizmKit framework directory, and this Skill owns only its exact documentation, governed project-rule, and result writes. The project controls whether those paths are ignored, untracked, or tracked; retrospective behavior is otherwise identical and never requires Git history. Capacity maintenance does not add a capacity state machine, fact scoring system, routing field, caller-state field, or fourth documentation level. The stage returns `RETRO_COMPLETE` or `RETRO_BLOCKED` and stops.

## When to Use

- A caller supplies exact project change paths that may affect durable documentation.
- A previously interrupted synchronization is resumed with the same exact inputs.
- The user explicitly requests a retrospective for one named project change.

## When NOT to Use

- Required paths are missing, unsafe, contradictory, outside the checkout, under `.prizmkit/`, or cannot be inspected.
- The caller asks this Skill to discover what work should be documented.
- First-time initialization or repository-wide out-of-band drift repair is needed.

## Exact Input Scope and Candidate Authority

Treat only the exact caller-supplied non-`.prizmkit/` `change_paths` as authoritative project-change input.

1. Normalize `artifact_dir` and every path exactly as supplied without broadening the set.
2. Reject paths outside the checkout, paths under `.prizmkit/`, and paths that do not belong to the supplied project change.
3. Inspect the current change only through exact pathspecs for the validated paths. Use narrowly required source context only when one eligible change raises a concrete ambiguity about its interface, caller, dependent, data flow, or behavior.
4. Generated artifacts, lifecycle records, caller metadata, `change_summary`, repository-wide discovery, and existing Prizm text must not independently establish a candidate fact or expand the input scope. Existing Prizm documents are target/current-state evidence only. When `{artifact_dir}/spec.md`, `{artifact_dir}/plan.md`, `{artifact_dir}/review-report.md`, `{artifact_dir}/test-report.md`, or `{artifact_dir}/test-result.json` exist, Phase A and Phase B may inspect them **strictly read-only** alongside validated `change_paths` — deriving design/rejection rationale (`DECISIONS`/`REJECTED`) from `plan.md` and non-obvious defects/invariants (`TRAPS`) from `review-report.md` and `test-report.md` after confirming against current source — while keeping `.prizmkit/` strictly out of `change_paths` and `documentation_paths`.
5. Map exact changes to only the affected targets and their necessary direct parent summaries or pointers (preferring `.prizmkit/scripts/prizm-recall.py` when installed, with `root.prizm` pointer fallback, and reading any matching active `.prizmkit/rules/<layer>-rules.md` to avoid duplicating promoted rules). Never perform an unconditional repository-wide documentation rewrite.
6. If exact inputs cannot safely establish candidate or target scope, prepare `RETRO_BLOCKED` with the exact blocker.

Only targeted `.prizmkit/prizm-docs/` changes, governed Phase B updates to existing `.prizmkit/rules/<layer>-rules.md` files, and `{artifact_dir}/retrospective-result.json` are outputs.

## Value and Cleanup Gates

Before retaining any candidate from an eligible source change, ask:

> Could a future AI that lacks this fact make an incorrect modification?

Retain a fact only when the answer is yes and the fact is current, durable, non-obvious, actionable, source-established, and placed at its lowest owning documentation level. Prefer concise English entries to maximize information density while preserving domain identifiers and symbol names verbatim. Preserve rejected alternatives that future sessions are likely to propose again only when their durable reasons remain source-established.

Reject source-derivable structure or signatures, transient conclusions, historical/task/change material, duplicate meanings, stale or conflicting statements, test inventories, long procedures, parent-copied behavior, and low-value file lists or wording.

For every existing target:

1. Read each complete existing target before preparing its replacement, including every complete resolving parent/child pointer document necessary for that target (plus matching `.prizmkit/rules/<layer>-rules.md` so promoted layer rules are referenced rather than duplicated).
2. Establish the protected set of still-valid contracts, constraints, `[CRITICAL]`/`[HIGH]` traps, `MUST`/`NEVER` rules, data flow, dependencies, decisions (`REJECTED`), side effects, and safety/integrity knowledge.
3. Match existing and candidate facts by semantic meaning; update the canonical entry in place, merge synonymous facts, and remove obsolete, stale, derivable, duplicate, conflicting, or parent-copied material. Never silently delete an active protected entry: any legitimate deletion or supersession must be justified explicitly in `protected_removals` (or promoted via Phase B when a cross-module hazard moves to `.prizmkit/rules/<layer>-rules.md`).
4. Add only genuinely new facts that pass the Value Gate and have no equivalent canonical entry. Append-only synchronization is prohibited.

Before reading any reference, confirm `.prizmkit/prizm-docs/` exists and `change_paths` is non-empty: if `.prizmkit/prizm-docs/` does not exist, record Phase A `NO_DOC_CHANGE` with `reason: "PRIZM_DOCS_NOT_INITIALIZED"` without reading `${SKILL_DIR}/references/knowledge-injection-steps.md` or `${SKILL_DIR}/references/structural-sync-steps.md` (if `change_paths` is non-empty, still run optional Phase B below before writing `retrospective-result.json`); if `change_paths` is empty or no inspected change produces a Value-Gate-passing durable candidate, record Phase A `NO_DOC_CHANGE` without reading `${SKILL_DIR}/references/structural-sync-steps.md`.

Only when `.prizmkit/prizm-docs/` is initialized and eligible changes exist, read `${SKILL_DIR}/references/knowledge-injection-steps.md` to extract candidates and evaluate the Value Gate.

## Capacity Preflight and Structural Sync

Only when candidate updates pass the Value Gate and require writing or modifying `.prizm` targets, read `${SKILL_DIR}/references/structural-sync-steps.md` and run its preflight for every target before replacement (skip this reference on `NO_DOC_CHANGE` or `PRIZM_DOCS_NOT_INITIALIZED`):

1. Measure the existing target's exact raw UTF-8 bytes.
2. Build the complete candidate result, including cleanup, before replacement and measure its exact raw UTF-8 bytes.
3. Apply path-classified soft targets and hard safety fuse: exact `.prizmkit/prizm-docs/root.prizm` uses soft target 4096B, every other direct `.prizm` child uses soft target 4096B, and every nested `.prizm` document uses soft target 6144B; every `.prizm` document enforces a pathological hard safety fuse of 16384B. Classify normal below 90% of soft target, warning from 90% through soft target, split-recommended above soft target through 16384B, and error above 16384B.
4. If current or candidate content exceeds its soft target (`> 4096B` for root/module index or `> 6144B` for a nested detail document), perform the minimum safe cleanup, cross-module layer-rule promotion, parent grouping (`SUBDIR_GROUPS`), or horizontal semantic concern split before final replacement to bring content cleanly back within `<= soft_target`; never pad naturally concise output.
5. Never delete protected knowledge merely to satisfy a byte check. If protected knowledge cannot fit below 16384B (or comfortably within 6144B when splittable), use an unambiguous stable horizontal semantic boundary or block safely.

Plan and write bottom-up: create or update the most specific detail first, then synchronize its direct module index (`SUBDIRS`, `SUBDIR_GROUPS`, `DETAILS`) and the root project map only as concise summaries and resolving pointers. Complete `INTERFACES`, `DATA_FLOW`, `TRAPS`, `DECISIONS`, and full `RULES` remain in the owning detail rather than being copied into parents.

An unsharded mirrored detail uses `<module>/<submodule>.prizm` (and may summarize `FILES:` concisely with explicit file count). Both flat modules (`<module>/<concern-slug>.prizm`) and real source submodules (`<module>/.../<submodule>--<concern-slug>.prizm`) may split horizontally into sibling concern details under a direct-module `DETAILS` pointer without adding a fourth documentation level when the structural reference's identity, non-overlapping ownership, collision, and complete-terminal-shape checks pass.

## Safe Write, Verification, and Idempotency

1. Before the first write, preserve exact pre-write bytes for every existing target in the bounded affected set and record which candidates are new. When `.prizmkit/scripts/validate-prizm-docs.py` is installed, take a Git-independent pre-write snapshot (`--snapshot <temp-snapshot-path>`) before mutating files.
2. Do not replace a target whose candidate already violates format, identity, pointer, protected-knowledge, or `16384B` hard-fuse checks.
3. Write the validated affected set bottom-up. After each write, re-read the actual file rather than trusting the proposed content.
4. Re-read every written `.prizm` file as raw bytes, recompute its raw UTF-8 byte length, verify against soft target / `16384B` hard fuse, validate its format and stale path references, and resolve every affected pointer in both directions. Validate all affected parent and child documents, not only the last file written. When `.prizmkit/scripts/validate-prizm-docs.py` is installed, run `--all` and `--verify-delta <temp-snapshot-path> --justifications <retrospective-result-path> --strict-delta` (checking every removed protected trap/rule/decision against sibling horizontal splits, `.prizmkit/rules/<layer>-rules.md` promotion, or `protected_removals`), and remove the temporary snapshot file only after validation passes; never depend on a framework-repository-only path or Git history.
5. Review the final targeted documentation diff. Never report `RETRO_COMPLETE` after a failed check.
6. If any post-write check fails, restore every replaced target to its exact pre-write bytes (or invoke `--restore <temp-snapshot-path>`) and remove any invalid newly created target so no invalid oversized or broken final document remains. Do not use Git reset, checkout, or stash for restoration.
7. Compare each validated candidate with current target bytes before replacement. If byte-identical, do not rewrite or reorder the document. With identical source changes and inputs and no intervening project change, a second run produces no `.prizm` content diff and returns `NO_DOC_CHANGE` with an already-synchronized reason.

When `.prizmkit/prizm-docs/` does not exist, record `NO_DOC_CHANGE` with reason `PRIZM_DOCS_NOT_INITIALIZED` and recommend initialization as a separate action.

## Phase B: Project Rules Evolution Check (Optional)

After Phase A documentation synchronization completes (including when Phase A results in `NO_DOC_CHANGE`), run this optional Phase B whenever `change_paths` is non-empty and maps to one or more application layers (`frontend`, `backend`, `database`, or `mobile`):

1. Read `${SKILL_DIR}/references/rule-evolution-steps.md` and follow its complete contract.
2. Consume `{artifact_dir}/spec.md`, `{artifact_dir}/plan.md`, `{artifact_dir}/review-report.md`, `{artifact_dir}/test-report.md`, and `{artifact_dir}/test-result.json` strictly read-only alongside validated `change_paths`; never place `.prizmkit/` paths in `change_paths` or `.prizmkit/rules/` paths in `documentation_paths`.
3. Admit a clause only if it passes all four AND gates (cross-task reusable or isomorphic across two or more module detail docs — single-module traps belong in Prizm `TRAPS:`, real-evidence-driven, falsifiable `MUST`/`NEVER` with concrete condition or counterexample, and non-redundant with linters/compilers, `.prizmkit/rules/builtin/*`, or single-module details) and avoids every banned category (one-off details, temporary workarounds, unagreed style preferences, vague slogans, and task/date/branch/worktree/artifact metadata).
4. Enforce strictly incremental, non-append-only governance across the four project layer files (`.prizmkit/rules/{frontend,backend,database,mobile}-rules.md`, never `.prizmkit/rules/builtin/*`): never create a missing `.prizmkit/rules/<layer>-rules.md` from scratch; for existing target files, read in full, preserve exact pre-write bytes, deduplicate/merge in place (and deduplicate promoted rules out of redundant Prizm detail docs), remove obsolete evolved rules, append `## 5. Project-Evolved Rules` if missing on a pre-existing file, re-read actual bytes to verify structural integrity and zero banned metadata, and restore exact pre-write bytes on any validation failure.
5. Auto-persist evidence-backed non-conflicting clauses into `## 5. Project-Evolved Rules` (`RULES_UPDATED` with empty `proposals`); emit `RULES_PROPOSED` without auto-overwriting when altering `Decision Ledger` core choices, relaxing safety/data redlines, resolving cross-layer conflicts, reconciling a verified Tier 1 repository-fact conflict against an outdated static clause in `## 1` through `## 4`, or targeting an absent layer file; emit `NO_RULE_CHANGE` when no candidate qualifies or bytes are unchanged.

## Capacity Blocker Contract

If protected knowledge cannot fit below 16384B safely and no unambiguous stable horizontal split exists, do not leave the oversized candidate as final content. Restore any earlier writes from this attempt and write `RETRO_BLOCKED` with `result: null`.

The existing seven fields carry all evidence; add no new field. Put the exact target path, measured current or candidate bytes, applicable soft target / 16384B hard fuse / band, protected knowledge that prevented trimming, and concrete recommended split boundary in `reason`. Put only checks actually attempted, including candidate capacity or pointer checks, in `validation`. Preserve the exact supplied `change_paths`; `documentation_paths` follows the schema and lists only documentation paths actually changed during the attempt. Never invent validation or claim success after restoration/validation failure.

## Result Artifact

Read `${SKILL_DIR}/references/retrospective-result-schema.json` and atomically write `{artifact_dir}/retrospective-result.json` with these seven required keys (plus optional `rule_evolution` and optional `protected_removals` on `RETRO_COMPLETE` when applicable):

```json
{
  "schema_version": 1,
  "outcome": "RETRO_COMPLETE",
  "result": "DOCS_UPDATED",
  "reason": "Durable module contract changed and affected documentation passed validation",
  "change_paths": ["src/example.py"],
  "documentation_paths": [".prizmkit/prizm-docs/example/module.prizm"],
  "validation": ["target raw UTF-8 capacity check: 3120B <= 6144B", "affected parent/child pointer resolution check: passed"],
  "rule_evolution": {
    "status": "NO_RULE_CHANGE",
    "updated_paths": [],
    "proposals": []
  },
  "protected_removals": []
}
```

Every retrospective artifact requires these seven keys: `schema_version`, `outcome`, `result`, `reason`, `change_paths`, `documentation_paths`, and `validation`, and on `RETRO_COMPLETE` may include the optional `rule_evolution` object (`status`: `"RULES_UPDATED" | "NO_RULE_CHANGE" | "RULES_PROPOSED"`, `updated_paths`: `[".prizmkit/rules/<layer>-rules.md"]`, `proposals`: `[{"target_path", "clause", "reason"}]`) and the optional `protected_removals` array (`[{"path", "entry", "justification"}]` explaining any intentionally removed or superseded `[CRITICAL]`/`[HIGH]` trap, `MUST`/`NEVER` rule, or `REJECTED` decision). Legacy seven-key artifacts without `rule_evolution` or `protected_removals` remain fully valid. `documentation_paths` remains strictly `.prizmkit/prizm-docs/*.prizm`, and top-level `result` remains governed solely by Phase A documentation (`NO_DOC_CHANGE` with empty `documentation_paths` and non-empty `validation` is valid alongside `rule_evolution.status: "RULES_UPDATED"` or `"RULES_PROPOSED"`).

A capacity or validation blocker uses only the seven required keys (`rule_evolution` and `protected_removals` omitted after exact-byte rollback) without adding state:

```json
{
  "schema_version": 1,
  "outcome": "RETRO_BLOCKED",
  "result": null,
  "reason": "Target .prizmkit/prizm-docs/example/module.prizm candidate=16500B hard_limit=16384B; protected public contract prevents trimming; ownership check could not prove a stable horizontal split; recommended boundary: separate transport from persistence behavior",
  "change_paths": ["src/example.py"],
  "documentation_paths": [],
  "validation": ["candidate raw UTF-8 capacity check: 16500B > 16384B", "semantic ownership check: ambiguous"]
}
```

- `RETRO_COMPLETE` pairs only with `DOCS_UPDATED` or `NO_DOC_CHANGE`.
- `DOCS_UPDATED` requires non-empty `documentation_paths` and `validation` lists.
- `NO_DOC_CHANGE` uses a concrete reason and truthful empty or unchanged documentation path evidence.
- When `rule_evolution` is present on `RETRO_COMPLETE`: `RULES_UPDATED` requires non-empty `updated_paths`, empty `proposals`, and non-empty top-level `validation`; `NO_RULE_CHANGE` requires empty `updated_paths` and empty `proposals`; `RULES_PROPOSED` requires non-empty `proposals` (and non-empty top-level `validation` whenever `updated_paths` is non-empty).
- When `protected_removals` is present on `RETRO_COMPLETE`: each entry carries non-empty `path` (`.prizmkit/prizm-docs/...`), exact `entry`, and source-verified `justification`.
- `RETRO_BLOCKED` uses `result: null`, omits `rule_evolution` and `protected_removals`, and records a non-empty exact reason, the exact input paths, only truthful documentation paths, and only checks actually attempted.

Do not add checkpoint, routing, capacity-state, caller-state, evidence-manifest, hash, or attestation fields.

## Output

Return only:

- `artifact_dir` and `retrospective-result.json` path;
- `RETRO_COMPLETE` with `DOCS_UPDATED` or `NO_DOC_CHANGE`, or `RETRO_BLOCKED` with the exact blocker;
- documentation paths updated or intentionally unchanged;
- optional Phase B `rule_evolution` summary (`RULES_UPDATED`, `NO_RULE_CHANGE`, or `RULES_PROPOSED` with updated paths or proposals);
- durable knowledge decisions and validation evidence.

Return only the listed retrospective outputs. Do not invoke another Skill.
