# Project Rules Evolution — Strictly Gated Phase B Steps

Run this optional Phase B (`Project Rules Evolution Check`) after Phase A Prizm documentation synchronization whenever `change_paths` is non-empty. Phase B governs incremental evolution of the four project layer files (`.prizmkit/rules/{frontend,backend,database,mobile}-rules.md`) without violating the atomic stage boundary; never modify `.prizmkit/rules/builtin/*`.

## 1. Read-Only Evidence Intake and Scope Boundary

1. Keep `change_paths` strictly limited to the exact validated non-`.prizmkit/` project paths supplied by the caller. Never add `.prizmkit/` paths to `change_paths`, and never add `.prizmkit/rules/` paths to `documentation_paths`.
2. Inspect `{artifact_dir}/spec.md`, `{artifact_dir}/plan.md`, `{artifact_dir}/review-report.md`, `{artifact_dir}/test-report.md`, and `{artifact_dir}/test-result.json` strictly **read-only** when present alongside the validated source diff (`git diff HEAD -- <exact validated change_paths>`) to identify concrete review findings, test regressions, security/data/concurrency/compatibility hazards, or newly introduced heavy dependencies.
3. Map the validated `change_paths` to affected application layers (`frontend` for browser UI, `backend` for service/API, `database` for schema migration/ORM, `mobile` for iOS/Android/React Native/Flutter). Inspect at most the matching layer(s) by exact path Read of `.prizmkit/rules/<layer>-rules.md` — never load all four files by default and do not depend on git tracking or glob.
4. Phase B is strictly incremental and **never creates a missing `.prizmkit/rules/<layer>-rules.md` from scratch**. If the target layer file does not exist:
   - if no candidate passes all four admission gates below, record `status: "NO_RULE_CHANGE"` (`updated_paths: []`, `proposals: []`);
   - if one or more cross-task candidates pass all four gates, emit `status: "RULES_PROPOSED"` with `updated_paths: []` and concrete `proposals` without creating the file.

## 2. Four-Gate AND Admission Rubric

A candidate rule clause is eligible **only** when it passes **all four gates simultaneously**:

1. **Cross-Task Reusable**: applies across future tasks in the target layer rather than one isolated file or module. Single-module bugs, quirks, or localized gotchas belong in Prizm detail docs `TRAPS:`; however, when an isomorphic trap or `MUST`/`NEVER` hazard recurs across two or more sibling/same-layer module detail docs, promote that generalized invariant here and deduplicate the per-module copies.
2. **Real-Evidence-Driven**: directly backed by concrete evidence from this change's validated diff, two or more same-layer module detail docs sharing an isomorphic trap, and/or read-only `{artifact_dir}/review-report.md`, `test-report.md`, or `test-result.json` — specifically:
   - an actual pitfall or test regression caught during review or testing;
   - a substantive review defect that revealed a reusable layer hazard;
   - a security, data-integrity, concurrency, or wire-compatibility redline;
   - a newly added heavy stack or core dependency contract; or
   - a verified Tier 1 repository-fact conflict where validated `change_paths`, active repository scripts/contracts, or read-only review/test reports directly contradict an existing static clause in `## 1` through `## 4` (or `Decision Ledger`) of the matching `.prizmkit/rules/<layer>-rules.md` (for example, an outdated toolchain prohibition superseded by the repository's real canonical contract or generator workflow).
3. **Falsifiable `MUST` / `NEVER`**: phrased as an unambiguous `MUST:` or `NEVER:` directive with a concrete condition, trigger, or counterexample that a future implementer or reviewer can objectively test as pass/fail.
4. **Non-Redundant**: not already enforced automatically by project linters, formatters, or compilers; not already covered by built-in rules under `.prizmkit/rules/builtin/` (including `coding-baseline.md` and `cohesive-modeling.md`); and not already owned by a Prizm detail document.

## 3. Explicitly Banned Categories (Always Reject)

Reject any candidate that falls into any of these categories:

- one-off requirement details or feature-specific business logic;
- temporary workarounds or short-lived migration hacks;
- unagreed stylistic or subjective formatting preferences;
- vague slogans (e.g., "write clean code", "follow best practices", "keep it maintainable");
- temporal or lifecycle metadata: task, feature, bug, refactor, session, run, pipeline, or workflow IDs; dates or timestamps; branch names; absolute worktree paths; or `.prizmkit/specs/` or `.prizmkit/state/` artifact paths.

## 4. Automation vs Confirmation Boundaries

Classify every candidate that passes all four gates before modifying any file:

- **Auto-Persist into `## 5. Project-Evolved Rules`**: permitted **only** when the target `.prizmkit/rules/<layer>-rules.md` already exists, the clause is evidence-backed and non-conflicting with existing rules or `Decision Ledger` choices, it does not weaken safety/security/data-integrity redlines, and it introduces no cross-layer conflict.
- **Emit `RULES_PROPOSED` without Auto-Overwriting**: required whenever a candidate would:
  1. alter `Decision Ledger` core technology, framework, or architectural choices;
  2. relax or remove an existing safety, security, authorization, or data-integrity redline;
  3. require resolving a cross-layer conflict between two layer-rules files;
  4. target a missing `.prizmkit/rules/<layer>-rules.md`; or
  5. reconcile or retire an existing static clause in `## 1` through `## 4` that directly contradicts verified Tier 1 repository contracts, source, or canonical tooling exercised by the current change (never auto-edit `## 1` through `## 4`; quote the drifted static clause and the concrete Tier 1 evidence in `reason`, and skip unexercised or purely stylistic clauses).

Each proposal entry in `rule_evolution.proposals` must carry exact keys:

```json
{
  "target_path": ".prizmkit/rules/<layer>-rules.md",
  "clause": "MUST/NEVER: <falsifiable clause with concrete condition or counterexample>",
  "reason": "<exact confirmation trigger: Decision Ledger change / safety redline relaxation / cross-layer conflict / static-rule Tier 1 drift / missing layer file>"
}
```

Status selection rules:

- `NO_RULE_CHANGE`: no file written and no proposals (`updated_paths: []`, `proposals: []`).
- `RULES_UPDATED`: one or more existing layer files updated in place and **zero** proposals (`updated_paths: [...]`, `proposals: []`), with non-empty top-level `validation` evidence.
- `RULES_PROPOSED`: one or more proposals emitted (`proposals: [...]`). When all candidates require confirmation, `updated_paths` is `[]`; when an unaffected layer also had a safe non-conflicting auto-persisted update in the same run, keep that path in `updated_paths` and record validation evidence in top-level `validation` while emitting `status: "RULES_PROPOSED"` so pending confirmation is never hidden.

## 5. Non-Append-Only Governance, Verification, and Rollback

For every existing `.prizmkit/rules/<layer>-rules.md` receiving an auto-persisted update:

1. **Full-File Read & Pre-Write Capture**: read the complete target file before editing and preserve its exact pre-write bytes in memory.
2. **Locate or Append Section 5**: locate `## 5. Project-Evolved Rules`. If a pre-existing layer file lacks `## 5. Project-Evolved Rules`, append that heading at the end of the file in place when persisting the first evolved rule. Never overwrite earlier sections (`## 1` through `## 4` or `Decision Ledger`) during auto-persistence; when verified Tier 1 evidence directly contradicts a static clause there, emit a `RULES_PROPOSED` drift proposal instead.
3. **Non-Append-Only Reconciliation**:
   - match existing entries in `## 5. Project-Evolved Rules` and new candidates by semantic meaning, not literal string match;
   - deduplicate and merge overlapping or synonymous rules in place into one concise falsifiable bullet;
   - remove an existing evolved rule only when current validated source/dependency evidence proves it obsolete;
   - preserve stable order for unchanged bullets; never perform blind append-only growth.
4. **Byte-Identical Idempotency**: compare complete candidate UTF-8 bytes against preserved pre-write bytes. If identical, skip writing and omit the file from `updated_paths`.
5. **Post-Write Re-Read Verification & Exact-Byte Rollback**:
   - after writing, re-read the actual bytes from disk;
   - verify valid Markdown headings, structural integrity, and zero banned metadata (IDs, dates, branch names, worktree paths, artifact paths);
   - record concrete check summaries in top-level `validation` (e.g., `.prizmkit/rules/backend-rules.md structural hygiene check: passed, evolved rules: 3`);
   - if **any** post-write check fails, immediately restore every modified layer file to its exact preserved pre-write bytes (never use Git reset, checkout, or stash), re-verify restored bytes, and fail closed with `outcome: "RETRO_BLOCKED"`, `result: null`, exact failure/rollback details in `reason` and `validation`, and `rule_evolution` omitted.
