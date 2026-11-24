# Operation: Status — Detailed Steps

Check freshness of all .prizm docs.

PRECONDITION: .prizmkit/prizm-docs/ exists with root.prizm.

STEPS:
1. Read exact `root.prizm` and resolve registered direct-child L1 and nested L2 pointers from current filesystem content. Status never requires Git history and never inspects whether managed paths are ignored, untracked, or tracked.
2. For each L1/L2 document, compare its filesystem modification time with current mapped source files only as an advisory freshness signal, AND run `.prizmkit/scripts/diff-prizm-docs.py` / `validate-prizm-docs.py --all --check-paths` (when installed) to check structural drift and stale file references without Git history. Resolve real source submodules through SUBDIRS/SUBDIR_GROUPS and semantic concerns through DETAILS plus authoritative FILES ownership.
3. Classify freshness as FRESH (doc not older than source and paths resolve), STALE (source newer or stale path reference reported), or MISSING (a required resolving pointer or Value-Gate-qualified documented concern lacks a complete target). An absent placeholder with no Value-Gate-qualified knowledge is not MISSING.
4. Measure every `.prizm` file from its actual raw UTF-8 bytes and classify the exact path: only `.prizmkit/prizm-docs/root.prizm` is L0 with 4096B soft target; direct children are L1 with 4096B soft target; nested mirrored or semantic documents are L2 with 6144B soft target; pathological hard safety fuse is 16384B. Never infer capacity from project size, line count, character count, filename, source depth, or Git state.
5. Classify capacity as normal (<90% of soft target), warning (90% through 100% of soft target), split-recommended (>soft target through 16384B), or error (>16384B hard fuse). Sort every non-normal capacity entry by exact descending utilization (`size / soft_limit`) using integer ratio comparison, then repository-relative path ascending for ties.
6. For each non-normal entry report `DOC_PATH | LEVEL | BYTES | SOFT_LIMIT | HARD_FUSE | BAND | ACTIONS`. ACTIONS include concrete level-appropriate trim, deduplicate, move-to-child, group (`MODULE_GROUPS`/`SUBDIR_GROUPS`), and horizontal semantic-split guidance (supported for flat modules and real submodules).
7. Status is read-only. A `warning` or `split-recommended` band is advisory and does not fail validation; `error` (>16384B hard fuse) fails validation. Recommend horizontal semantic split when multiple stable concerns exceed the L2 soft target after Value/Cleanup filtering; otherwise recommend the applicable non-destructive actions or manual decision.
8. When inspecting representative or named documents, use their current measured bytes and detected level. Do not special-case paths or repeat stale measurements in guidance.

OUTPUT:
- Freshness & Drift summary: `DOC_PATH | LEVEL | STATUS | PRIZM_FILESYSTEM_MOD | SOURCE_FILESYSTEM_MOD` plus any stale path references (`STALE_REFERENCE`) or unregistered modules (advisory; no Git-history requirement).
- Capacity table: non-normal entries in descending utilization with `DOC_PATH | LEVEL | BYTES | SOFT_LIMIT | HARD_FUSE | BAND | ACTIONS`.
- Summary counts for normal, warning, split-recommended, and error. Status reports errors but does not mutate documents.
