# Brownfield Deep Initialization — Core L2 Construction Protocol

Use this reference during Phase 5 of `/prizmkit-init` when the repository is in **Brownfield mode** (existing source code detected).

## Mode Boundary: Greenfield vs Brownfield

- **Greenfield / nearly empty projects** (no source code): do **not** run this protocol. Generate only a minimal `.prizmkit/prizm-docs/root.prizm` (L0) skeleton (`PRIZM_VERSION: 4`, `PROJECT`, `LANG`, `MODULE_INDEX: []`, core `RULES:`, and optional user-supplied `TECH_STACK:`) with **zero L1** and **zero L2** files.
- **Brownfield projects** (existing source code): run default core-module deep construction producing:
  - L0: exact `.prizmkit/prizm-docs/root.prizm` (`PRIZM_VERSION: 4`, concise project map, `MODULE_INDEX` or capacity-safe `MODULE_GROUPS` when >15 modules or capacity requires, preserving any existing `LAYER_RULES:` block analogously to `PROJECT_BRIEF:` without converting it into MUST/NEVER `RULES:` entries or globbing `.prizmkit/rules/`);
  - L1: one direct-child `.prizmkit/prizm-docs/<M>.prizm` structural index per top-level source module (using `SUBDIR_GROUPS:` when needed);
  - L2: source-evidenced, Value-Gate-qualified nested `.prizmkit/prizm-docs/<M>/<S>.prizm` (mirrored first) or deterministic horizontal semantic shards (`.prizmkit/prizm-docs/<M>/<concern-slug>.prizm` for flat modules or `.prizmkit/prizm-docs/<M>/.../<S>--<concern-slug>.prizm` for real submodules when above the 6144B soft target) for qualifying core modules.

## Hard Boundary: Legitimate Brownfield L2 vs Prohibited Placeholder L2

**Prohibited placeholder L2 files remain strictly forbidden**:
- Never generate an L2 guessed from directory names, file paths, or shallow directory listings without reading source files.
- Never repeat source-derivable signatures, boilerplate exports, or low-value file inventories.
- Never pad sections with `TBD`, `TODO`, generic advice, or fabricated traps/decisions.

**Legitimate Brownfield L2 qualification criteria**:
1. **Actual source and contract-test inspection**: Read the module's entry file(s), core implementation files, and 1–2 representative contract or behavior test files (when tests exist).
2. **Value Gate minimum**: Extract only facts that pass the future-incorrect-modification Value Gate (`Could a future AI that lacks this fact make an incorrect modification?`). Prefer concise English while retaining exact code identifiers. Every generated Brownfield L2 must contain **at least two non-obvious durable facts** (for example, wire/public contracts, cross-module invariants, state transitions, side effects, concurrency/transaction boundaries, security/auth checks, or architectural constraints). If deep-reading a candidate yields fewer than two Value-Gate-qualified non-obvious facts, do **not** force-create an L2; keep the directory as a structural-only entry in parent L1 without `->`.
3. **Mirrored L2 shape and inline `TRAPS: none` rule**:
   - Required fields: `MODULE`, `FILES` (concise role summary allowed when unsharded), `RESPONSIBILITY`, `INTERFACES`, `KEY_FILES`, `DEPENDENCIES`, `TRAPS` (never `CONCERN`).
   - Omit optional sections (`DATA_FLOW`, `RULES`, `DECISIONS`, domain-specific sections) when no fact passes the Value Gate.
   - When no source-evidenced trap exists, render `TRAPS: none` **inline** on the header line (never as a list item `- none`, which fails trap-severity validation). Likewise render `INTERFACES: none` inline when no non-obvious public/wire contract exists.
   - Every concrete trap entry must use `- [CRITICAL|HIGH|LOW] <description> | FIX: <approach>`.
4. **Horizontal Semantic L2 (flat module OR real submodule overflow)**:
   - Always start with mirrored `.prizmkit/prizm-docs/<M>/<S>.prizm` for a real source submodule when one file fits cleanly within the 6144B soft target.
   - Use deterministic horizontal semantic shards (`.prizmkit/prizm-docs/<M>/<concern-slug>.prizm` for a flat module, or `.prizmkit/prizm-docs/<M>/.../<S>--<concern-slug>.prizm` for any real source submodule) whenever multiple stable domain behavior concerns exceed the 6144B soft target after Value/Cleanup filtering.
   - Semantic L2 requires the complete terminal shape (`MODULE`, `CONCERN: <stable concern identity> | SLUG: <concern-slug>`, `FILES`, `RESPONSIBILITY`, `INTERFACES`, `DATA_FLOW`, `KEY_FILES`, `DEPENDENCIES`, `RULES`, `TRAPS`, `DECISIONS`), Unicode NFKC -> lowercase -> kebab-case slug normalization, explicit non-empty non-overlapping repository-relative `FILES`, matching direct-child L1 `DETAILS:` pointers (`- <stem>: <one-line stable behavior summary> -> .prizmkit/prizm-docs/<M>/.../<stem>.prizm`), and inline `<SECTION>: none` for any empty required behavioral section. Never coexist an unsharded mirrored L2 and semantic shard(s) claiming the exact same normalized `MODULE`.
   - Block on ambiguous boundaries, empty slugs, mirrored-path/slug collisions, or overlapping ownership; never resolve with task IDs or numeric suffixes (`-2`, `-003`).

## Six Deterministic Core-Module Selection Signals

Evaluate discovered submodules (and flat top-level modules) using these six high-signal criteria:

1. **System entry points and routing / command dispatch**: HTTP/RPC routers, CLI command dispatchers, application bootstraps, request/event entry handlers.
2. **Core business domain and state machines**: domain services, workflow/orchestration engines, rule/policy evaluators, explicit state-transition logic.
3. **Data models and persistence / migration boundaries**: schemas, ORM entities, repositories, storage engines, transactional/migration boundaries.
4. **Authentication, authorization, and security boundaries**: authn/authz flows, token/session verification, permission guards, cryptographic or secret/trust boundaries.
5. **High-fan-in cross-module contracts and external adapters**: shared core interfaces imported across multiple modules, host/platform/protocol adapters, external API/SDK/webhook integrations.
6. **Complex side-effect, concurrency, process, or Git modules**: workers/queues, locks/heartbeats, subprocess/daemon lifecycle, atomic I/O, or VCS/checkout management.

### Explicit Exclusions (Structural-Only in Parent L1 Without `->`)

Exclude these directories from Brownfield core L2 creation and keep them as structural-only entries in parent L1 without `->` pointers:
- Static assets (`public/`, `static/`, `assets/`, stylesheets, fonts, media);
- Locales and translation bundles (`locales/`, `i18n/`);
- Thin `utils/` / `helpers/` / pure formatting helpers without non-obvious invariants;
- Simple DTO, type-only, or constants-only folders (`types/`, `dto/`, `constants/`);
- Test, mock, and fixture directories (`tests/`, `__tests__/`, `mocks/`, `fixtures/`, `e2e/`);
- Generated artifacts, build output, vendored code, platform directories, and `.prizmkit/` (`dist/`, `build/`, `generated/`, `node_modules/`, `vendor/`, `.git/`, `.prizmkit/`, `.claude/`, `.codebuddy/`, `.codex/`, `.agent/`, `.agents/`, `.pi/`, `.cursor/`);
- Trivial 1–2 file edge directories lacking cross-module contracts or non-obvious invariants.

In parent L1 `SUBDIRS:`, emit `-> .prizmkit/prizm-docs/<M>/<S>.prizm` **only** when that nested L2 actually exists. Excluded and unexpanded submodules appear as structural-only entries (for example, `- utils/: shared formatting helpers`) with **no `->` pointer**.

## Bounded Single-Init Batch Budget (Context-Overflow Protection)

- **Up to 5 qualifying core candidates (`<= 5`)**: Deep-read and generate all qualifying core L2 documents in one pass.
- **More than 5 qualifying core candidates (`> 5`)**: Prioritize candidates deterministically by signal coverage (count of matched criteria among the six selection signals, breaking ties by security/persistence/entry criticality, cross-module fan-in, and source file count) and limit single-pass deep reading to the **top 5–8 highest-value core modules**.
- Before any disk write, preserve exact pre-write bytes of every existing `.prizm` file under `.prizmkit/prizm-docs/` (on reinitialize/overwrite) and track newly created targets so exact-byte rollback remains possible across the entire Init batch.
- Process selected core candidates **sequentially**, one module at a time:
  1. **Bounded source read**: Read the module's entry file(s), core implementation files, and 1–2 representative contract/behavior tests (when present). Do not bulk-load unrelated modules or generated files.
  2. **Value Gate extraction**: Extract durable non-obvious facts passing the Value Gate (`>= 2` required; skip L2 creation if fewer qualify).
  3. **Identity and formatting**: Build mirrored L2 first (or deterministic horizontal semantic L2 shards when >6144B soft target after cleanup). Use concise English and strict ALL CAPS `KEY: value` / `- item` format with zero prohibited hygiene metadata (no `CHANGELOG`, `UPDATED`/date fields, feature/bug/refactor/task/session/run/pipeline/workflow IDs, branch names, absolute worktree paths, or `.prizmkit/specs/` or `.prizmkit/state/` artifact paths). Render `TRAPS: none` inline when no trap is source-evidenced.
  4. **Per-L2 raw UTF-8 capacity preflight and validation**: Measure exact raw UTF-8 bytes against L2 soft target 6144B and hard fuse 16384B. Keep natural content unpadded; report `warning` (`90%–100%`) and `split-recommended` (`>6144B`) advisories without failing; when generated content exceeds 6144B, clean or split horizontally into semantic L2 shards without deleting protected critical knowledge. Validate per-document shape, hygiene, semantic ownership (when semantic), and `TRAPS` format before writing; any >16384B hard-fuse or unresolved format/ownership error blocks completion and rolls back prior writes.
  5. **Write validated L2 and record pointer**: Write the validated nested L2 file first (skipping byte-identical writes) and record its resolving `SUBDIRS:`/`SUBDIR_GROUPS:` or `DETAILS:` pointer for its parent direct-child L1.
  6. **Discard raw source context**: Release the completed module's raw source/test content from working focus before starting the next core module.
- **Complete bottom-up L1/L0 writes and whole-snapshot validation with exact-byte rollback**:
  1. After the core-module L2 pass completes, run raw UTF-8 capacity preflight on all direct-child L1s and L0 `root.prizm` (4096B soft target, 16384B hard fuse; remediate >4096B via `MODULE_GROUPS` on L0 or `SUBDIR_GROUPS` on L1 without deleting protected knowledge).
  2. Write bottom-up: all direct-child L1 structural indexes (emitting `SUBDIRS:`/`SUBDIR_GROUPS:`/`DETAILS:` `->` pointers only to written L2s and keeping excluded/unexpanded submodules structural-only without `->`), then L0 `root.prizm`, skipping byte-identical writes.
  3. Re-read actual written bytes across the complete `.prizmkit/prizm-docs/` snapshot and validate all affected documents (including running `.prizmkit/scripts/validate-prizm-docs.py --all` when installed in the project).
  4. If **any** post-write check fails, restore every replaced target to its exact pre-write bytes (`--restore` or exact byte backup) and remove every newly created target before reporting the blocker.

## Completion Report Follow-Up and Invariants

- **Remaining unexpanded core candidates**: When a repository has more qualifying core candidates than the 5–8 Init batch budget, list the unexpanded high-value candidates **only in the Init completion report** with recommended follow-up via existing `/prizmkit-prizm-docs hydrate`, `/prizmkit-prizm-docs rebuild <module>`, `/prizmkit-prizm-docs update`, or `/prizmkit-retrospective`.
- **No documentation state machine**: Never store pending queues, completion flags, priority scores, or a documentation state machine inside any `.prizm` file, and never create L3 or relax the 16384B hard safety fuse.
- **Git neutrality**: Never stage, commit, force-add, change or interpret `.gitignore`, require Git history, or treat `.prizmkit/**` tracking state as initialization health.
- **Post-Init fallback for unexpanded/non-core modules**: When a future session edits or reads a module with no existing L2, inspect only bounded relevant source and narrowly implicated contracts without creating a placeholder.
