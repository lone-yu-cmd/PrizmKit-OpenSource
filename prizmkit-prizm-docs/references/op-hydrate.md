# Operation: Hydrate — Resumable Core L2 Expansion

Incrementally construct complete, source-evidenced nested L2 documents for qualifying core submodules that remained structural-only after Brownfield Init or grew afterward, without exceeding context budgets or storing queues in `.prizm` files.

PRECONDITION: `.prizmkit/prizm-docs/root.prizm` exists alongside direct-child L1 structural indexes.

STEPS:
1. Scan direct-child L1 `SUBDIRS:` and `SUBDIR_GROUPS:` entries on disk to find structural-only submodule entries that have **no `->` pointer** yet. Never store unexpanded queues, priorities, or state machines inside `.prizm` files.
2. Score remaining unexpanded submodules deterministically against the six core-module selection signals (`entry/routing`, `core business domain/state machines`, `data models/persistence/migrations`, `auth/security boundaries`, `high-fan-in contracts/adapters`, `complex side effects/concurrency/process/Git`) and exclude utility/static/asset/test/fixture/DTO/1-2-file edge directories.
3. Select the next ranked batch (default `<= 5–8` submodules unless the caller specifies another bounded batch size). If zero qualifying candidates remain, report complete coverage and stop without modifying files.
4. Capture a pre-write snapshot of `.prizmkit/prizm-docs/` (`validate-prizm-docs.py --snapshot <snap>` when installed, plus pre-write path tracking).
5. Process each selected submodule **sequentially** one at a time:
   - Read bounded source (entry points, core files, and 1–2 contract tests when present); discard raw source context before the next submodule.
   - Extract Value-Gate-qualified non-obvious facts (`>= 2` required; skip creating any L2 if fewer qualify). Write concise English preserving exact code identifiers.
   - Use mirrored L2 shape first (`MODULE`, concise `FILES`, `RESPONSIBILITY`, `INTERFACES`, `KEY_FILES`, `DEPENDENCIES`, `TRAPS`, optional `DATA_FLOW`/`RULES`/`DECISIONS`; render `TRAPS: none` or `INTERFACES: none` inline when absent). If required protected knowledge genuinely exceeds `6144B`, split horizontally using deterministic `<submodule>--<concern-slug>.prizm` semantic shards with disjoint explicit `FILES:` and parent `DETAILS:` pointers.
   - Re-read and check raw UTF-8 bytes against `6144B` soft target / `16384B` hard fuse and format/hygiene rules; write validated L2 file(s) first and record the resolving `SUBDIRS:`/`DETAILS:` pointer(s) for parent L1.
6. Update affected parent L1 structural index(es) bottom-up with resolving pointers only (never copying L2 behavior; switch to `SUBDIR_GROUPS:` if L1 exceeds `4096B` soft target). Recompute and validate L0 only if module navigation changed.
7. Run `validate-prizm-docs.py --verify-delta <snap>` (or `--all`). If any post-write check fails, run `--restore <snap>` (or restore exact pre-write bytes and delete new files) before failing closed. Remove temporary snapshot after success.
8. Report newly created L2 files, skipped low-fact submodules, remaining unexpanded core candidate count (report-only), capacity diagnostics, and validation result. Never stage, commit, or depend on Git history.

OUTPUT: Batch summary (created L2 paths, skipped candidates, remaining qualifying count), capacity diagnostics, and verification status.