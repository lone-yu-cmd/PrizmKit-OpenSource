# Structural Sync — Capacity-Safe Detailed Steps

## 1. Validate supplied changed files

Use only the caller-supplied `change_paths`. Normalize each repository-relative path, reject paths outside the checkout or under `.prizmkit/`, and verify its current added/modified/deleted/renamed state with exact pathspecs.

Do not expand the path set through repository-wide status or diff discovery. Never run an unconditional repository-wide documentation rewrite. If the validated list is empty, structural sync is not needed.

## 2. Map exact changes to a bounded target set

Read `.prizmkit/prizm-docs/root.prizm` only as the project map, then map each exact changed path through its MODULE_INDEX or MODULE_GROUPS pointer to the most specific existing documentation owner (invoking `.prizmkit/scripts/prizm-recall.py --files <changed_paths>` when installed for deterministic target and 1-hop related resolution).

The writable set contains only:

- the most specific detail targets that own eligible changed paths;
- their necessary direct parent summary or pointer at each affected level;
- a new detail target only when the eligible source change proves meaningful durable behavior and deterministic identity;
- root only when module structure or its resolving module/group pointer changes.

Affected docs may be read to reconcile current content and resolve pointers, but they cannot independently add source facts or pull sibling docs into the writable set. Do not clean unrelated targets merely because they are stale or near a limit.

If a changed source path maps to no module, evaluate only that path and narrowly required directory context to determine whether its directory is a real logical module with entry/config/interface files or cross-module dependency use. Do not perform a repository scan to manufacture a module.

## 3. Classify eligible structural changes

- `A` added: update navigation only when the file passes the Value Gate; check source-established public/wire contracts.
- `D` deleted: remove stale owned navigation and source-invalidated knowledge.
- `M` modified: check non-obvious public/wire interfaces, dependencies, data flow, behavior, traps, rules, and decisions.
- `R` renamed: update only implicated ownership and resolving paths.

Skip structural writes for comments, whitespace, formatting, internal implementation detail with no durable contract/behavior impact, and test-only changes that reveal no durable boundary. Do not skip a bug or test change when its exact source evidence changes durable behavior or constraints.

## 4. Select the most specific detail identity

### Mirrored source identity

When identities compete, unsharded mirrored source identity takes precedence over an un-namespaced slug.

A real source submodule starts with its mirrored detail path (`<module>/<submodule>.prizm`), and on unsharded mirrored details `FILES:` may use a concise role summary with explicit count (`<role summary> (<N> files)`) when listing every file is noisy. If protected durable knowledge still exceeds the 6144B soft target after safe cleanup and layer-rule deduplication, split that submodule horizontally into sibling concern details without adding a fourth documentation level. Update an existing mirrored detail before considering a horizontal semantic split.

A new mirrored detail uses these required sections:

```text
MODULE
FILES
RESPONSIBILITY
INTERFACES
KEY_FILES
DEPENDENCIES
TRAPS
```

Add `DATA_FLOW`, `RULES`, `DECISIONS`, rejected alternatives, or domain sections only for facts that pass the Value Gate.

### Deterministic semantic concern identity

Both a flat source module AND an oversized real source submodule (`> 6144B` soft target after cleanup) may create horizontal semantic concern details when current eligible source proves multiple stable product/domain behavior concerns. A semantic concern remains a nested detail document and never adds a fourth documentation level.

Derive one deterministic concern slug:

1. Choose a concise stable product/domain concern name from current source responsibility; task, change, file-count, or temporary initiative labels are invalid.
2. Normalize the name with Unicode NFKC.
3. Apply Unicode lowercase.
4. Replace each maximal run of characters that is neither a Unicode letter nor a Unicode decimal digit with one ASCII hyphen.
5. Trim leading/trailing hyphens and require one non-empty, unambiguous lowercase kebab-case result.
6. Compare it with sibling semantic concerns, sibling `DETAILS` entries, and mirrored submodule paths. Task IDs, numeric suffixes, timestamps, and branch names are prohibited as collision workarounds.

The detail path is `.prizmkit/prizm-docs/<module>/<concern-slug>.prizm` for a flat module, or `.prizmkit/prizm-docs/<module>/.../<submodule>--<concern-slug>.prizm` for a horizontal submodule concern split (in which case the parent index uses `DETAILS` and removes/replaces any unsharded sibling `<submodule>.prizm` — unsharded and `--<concern-slug>` shards must never coexist for the same submodule). Each semantic concern detail has `MODULE`, `CONCERN`, `FILES`, `RESPONSIBILITY`, `INTERFACES`, `DATA_FLOW`, `KEY_FILES`, `DEPENDENCIES`, `RULES`, `TRAPS`, and `DECISIONS`; use `<SECTION>: none` rather than invented filler when a required behavioral section has no qualifying fact.

`FILES` on semantic concern shards is a non-empty exhaustive normalized source-file ownership list for the concern. Sibling semantic details under the same owner require explicit non-overlapping `FILES` ownership. The direct module parent has matching `DETAILS` pointers:

```text
- <concern-slug>: <concise stable behavior summary> -> .prizmkit/prizm-docs/<module>/<concern-slug>.prizm
- <submodule>/<concern-slug>: <concise stable behavior summary> -> .prizmkit/prizm-docs/<module>/.../<submodule>--<concern-slug>.prizm
```

The pointer path, target `MODULE`, normalized `CONCERN` slug, and `FILES` ownership must agree. Ambiguity, collision, coexistence of unsharded and sharded sibling files, or overlapping ownership blocks the split. Never add a suffix or partial semantic document to guess around it.

## 5. Preflight every target before replacement

For each target in the bounded writable set:

1. Read current content and resolving parent/child pointers. For an existing target, preserve its exact pre-write bytes; for a new target, record that no pre-write file exists.
2. Measure the current target before replacement using exact raw UTF-8 bytes, never characters, lines, rounded kilobytes, or locale-dependent encoding.
3. Establish a protected set before cleanup. It includes every still-valid public or wire contract, CRITICAL/HIGH trap, data-flow or data-integrity constraint, security/concurrency/transaction/compatibility rule, cross-module rule, non-obvious dependency, side effect, and durable decision with necessary rationale.
4. Build the complete candidate result before replacement. Match existing and candidate facts by meaning; update the canonical entry in place, merge synonyms, remove equivalent, stale, derivable, conflicting, duplicate, or parent-copied material, and never append another version of the same knowledge.
5. Measure the candidate as exact raw UTF-8 bytes and classify both current and candidate against the target's level.

Capacity soft targets, safety fuse, and bands:

- Exact root project map: soft target 4096B, hard safety fuse 16384B.
- Direct module index: soft target 4096B, hard safety fuse 16384B.
- Nested mirrored or semantic detail: soft target 6144B, hard safety fuse 16384B.
- normal: `size * 100 < soft_target * 90` (below 90%).
- warning: `size * 100 >= soft_target * 90` and `size <= soft_target` (90%–100%).
- split-recommended: `size > soft_target` and `size <= 16384`.
- error: `size > 16384`.

When the current or candidate exceeds its soft target (`> 4096B` for root/direct index or `> 6144B` for a nested detail), perform the minimum safe cleanup, cross-module layer-rule deduplication, parent directory grouping (`SUBDIR_GROUPS`), or horizontal semantic split before final replacement:

1. trim stale, source-derivable, procedural, historical, transient, and low-value wording (preferring concise English while keeping identifiers verbatim);
2. merge synonymous facts, remove duplicate meanings, and reference promoted `.prizmkit/rules/<layer>-rules.md` clauses rather than duplicating cross-module traps;
3. move child-owned behavior from the root/module index into the existing or newly justified resolving detail, or group dense direct subdirectories with `SUBDIR_GROUPS:` on the direct module index;
4. if a flat-module or real-submodule detail still exceeds the 6144B soft target with protected durable knowledge, apply deterministic horizontal semantic sharding across sibling concern details whenever stable identity and non-overlapping `FILES` ownership are unambiguous.

Aim to settle cleanly at or below soft target (`<= 4096B` for a root/module index and `<= 6144B` for a detail document; never above the 16384B hard fuse). Do not pad naturally concise output and do not force a needless split when minimum safe cleanup already establishes `<= soft_target`.

Never remove protected knowledge solely to pass capacity validation; any legitimate deletion or supersession of a protected entry requires an explicit reason in `protected_removals`. If content cannot fit below 16384B (or comfortably around soft target when splittable) after concise wording, safe movement, or an unambiguous horizontal split, do not replace that target.

## 6. Write bottom-up

Prepare all candidates before the first replacement and write only after each candidate passes its local format, identity, protected-set, and capacity preflight. Take a pre-write snapshot (`.prizmkit/scripts/validate-prizm-docs.py --snapshot` when installed, plus exact pre-write bytes in memory).

1. Create or update the most specific detail first.
2. Re-read and validate that detail before modifying its parent.
3. Update the direct module index only as concise summaries and resolving pointers, using `SUBDIRS`, `SUBDIR_GROUPS`, or `DETAILS` as applicable.
4. Update the root project map last and only when module structure or its concise resolving pointer changed.

Complete `INTERFACES`, `DATA_FLOW`, `TRAPS`, `DECISIONS`, and full RULES owned by a child must not be copied into the module index or root project map. Parent docs retain the shortest useful summary and pointer. Preserve any root `PROJECT_BRIEF:` line because it is managed separately. Preserve any root `LAYER_RULES:` block analogously; do not convert it into MUST/NEVER `RULES:` entries.

Before each replacement, compare candidate bytes with current bytes. A byte-identical candidate is not written, reordered, or reported as an update.

## 7. Re-read and validate the actual final files

After every write:

1. Re-read the actual bytes from disk and recompute exact raw UTF-8 size.
2. Reapply the 4096B/4096B/6144B soft targets, 16384B hard safety fuse, and utilization band formulas.
3. Validate required KEY/value format, stale path references, and memory hygiene.
4. Resolve every affected `MODULE_INDEX`, `MODULE_GROUPS`, `SUBDIRS`, `SUBDIR_GROUPS`, and `DETAILS` pointer; validate both each changed target and its affected direct parent/child.
5. Confirm semantic `MODULE`, `CONCERN`, path, slug, and `FILES` ownership agree and do not collide, overlap, or coexist between unsharded `<submodule>.prizm` and sibling `<submodule>--*.prizm`.
6. Review only the targeted documentation diff (or run `.prizmkit/scripts/validate-prizm-docs.py --verify-delta <snap> --justifications <retro-result> --strict-delta` alongside `--all` when installed) to confirm zero silent loss of protected `[CRITICAL]`/`[HIGH]` traps, `MUST`/`NEVER` rules, or `REJECTED` decisions, zero copied child behavior, and zero unstable reorder.

If any post-write check fails, restore every replaced target from its preserved exact pre-write bytes (or `--restore <snap>`) and remove any invalid newly created target. Re-read the restored affected set and ensure no invalid oversized or broken final document remains. Restoration is a bounded file operation; never use Git reset, checkout, or stash.

## 8. Capacity blocker evidence

When no safe compression or stable split exists, stop with no invalid candidate left in place. The blocked result's `reason` must include:

- exact target path;
- measured current bytes and/or candidate bytes, soft target, hard fuse (16384B), and band;
- protected knowledge that prevented trimming;
- why attempted cleanup, movement, or identity/ownership checks could not establish a safe split;
- a concrete recommended split boundary that a future manual decision can evaluate.

Its `validation` contains only checks actually attempted. Its `documentation_paths` follows the result schema and never invents a change. `RETRO_COMPLETE` is prohibited after any unresolved capacity, pointer, format, delta-preservation, or restoration check.

## 9. Bounded TRAPS staleness check

Run whenever an affected detail target's `TRAPS` section has more than 8 entries (or after updating an active detail's trap list). Process stale candidates cleanly:

1. Delete a trap only when eligible source evidence proves it stale (including an invalid/deleted `REF:` or `STALE_IF:` path), and record any `[CRITICAL]`/`[HIGH]` removal reason in `protected_removals`.
2. Ensure every retained trap beyond the 8th entry carries explicit `REF:` or `STALE_IF:` anchors where source-evidenced, or mark uncertain traps `[REVIEW]` rather than guessing.
3. Never remove a still-valid CRITICAL/HIGH trap merely for capacity; promote cross-module hazards (>= 2 same-layer modules) through Phase B or split concerns horizontally instead.
