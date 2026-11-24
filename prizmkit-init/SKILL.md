---
name: "prizmkit-init"
description: "Bootstrap PrizmKit in a greenfield or brownfield repository by scanning the codebase, generating .prizmkit/config.json, initial Prizm docs, and a project brief for downstream work. Use whenever setting up PrizmKit for the first time, taking over an existing repository, or after installing PrizmKit skills when .prizmkit/prizm-docs/ is missing—including 「初始化 PrizmKit」「接手这个项目」 or 'bootstrap PrizmKit'. Do not use to check, validate, migrate, or repair already-initialized docs after drift (use prizmkit-prizm-docs), sync docs after normal coding (use prizmkit-retrospective), or interactively design greenfield app vision and per-layer dev rules."
---

# PrizmKit Init

Recommended project initialization skill. Scans any brownfield or greenfield project, generates Prizm documentation and a project brief, and adapts to the current AI coding host when platform-specific instruction files are present.

### When to Use
- Taking over a new project (brownfield or greenfield)
- User says "initialize PrizmKit", "set up PrizmKit", "take over this project"
- First time using PrizmKit on a project
- After the PrizmKit skills are installed (for example with `npx skills add`) when the project has no `.prizmkit/prizm-docs/`

### When NOT to Use
- All artifacts exist and are up to date → skip init; use `/prizmkit-prizm-docs` Status/Validate for health checks
- Docs drifted outside the normal development loop (manual edits, merge, branch switch) → use `/prizmkit-prizm-docs` Update/Rebuild for repair
- Normal development just finished and docs need syncing → use `/prizmkit-retrospective`, not init
- User wants to start a feature on an already-initialized project → skip init, go to `/prizmkit-plan`

### Error Handling
- If artifacts already exist: idempotent status check offers regenerate/skip choices (see Phase 3: Idempotent Status Check)
- If no source files found in any directory: fall back to greenfield mode

### Artifact Ownership

`.prizmkit/**` is the PrizmKit framework directory. Initialization may read and write only its declared managed artifacts, but it does not stage, commit, force-add, change or interpret `.gitignore`, require Git history, or decide whether those paths are ignored, untracked, or tracked. The project controls Git visibility; initialization behavior is otherwise identical. Root instruction and platform-support files remain support data rather than initialization-owned commit output.

## Host-Neutral Interaction and Discovery

- Ask required questions through the current Host's available user-interaction capability. If no structured interaction capability exists, ask directly in ordinary conversation and wait for the user's answer.
- In non-interactive/headless sessions with no conversational user, skip optional interactive questions and apply safe non-destructive defaults (preserve existing artifacts, write deferred markers for unresolved infrastructure, and infer the project brief from repository metadata without waiting for user input).
- Describe required filesystem evidence and bounded discovery results semantically. Do not require a specific tool name, shell, command, or operating system.
- Platform-specific commands may be shown only as non-normative examples after the Host has established that they are available; an unavailable example never blocks an equivalent Host-native operation.

## Execution Steps

**Phase 1: Platform Detection**
1. Detect the current AI coding host through available environment signals. Platform-specific files such as `AGENTS.md`, `CLAUDE.md`, or `CODEBUDDY.md` are non-exhaustive examples, not protocol identifiers.
2. Hold detected platform value in memory — written to disk in Phase 6 along with other config fields.

**Phase 2: Mode Detection**
- If project has source code: brownfield mode
- If project is nearly empty: greenfield mode

**Phase 3: Idempotent Status Check**

Scan all init artifacts and display their status:

| Artifact | Path | Check |
|----------|------|-------|
| Prizm docs | `.prizmkit/prizm-docs/` | Directory exists + `root.prizm` present |
| Runtime config | `.prizmkit/config.json` | File exists |
| Project brief | `.prizmkit/plans/project-brief.md` | File exists |

Display status table to user:
```
Init Status Check:
  [exists]  .prizmkit/prizm-docs/          (N files)
  [exists]  .prizmkit/config.json
  [missing] .prizmkit/plans/project-brief.md
```

- **If all missing**: skip interaction, proceed to generate everything.
- **If some exist**: ask user once:
  - **[A] Regenerate all** — overwrite all existing artifacts (fresh start)
  - **[B] Only generate missing** — skip existing, fill gaps (default)
  - **[C] Pick per item** — ask for each existing artifact: regenerate or skip

Each subsequent phase checks its artifact's action before executing:
- `action == skip` → output "Skipped (exists)" and move on
- `action == generate | regenerate` → run normally
- **Special case for `.prizmkit/prizm-docs/`**:
  - `skip` = **Update** mode: preserve existing L1/L2 docs, re-scan tech stack, merge changes, check for missing docs (see `${SKILL_DIR}/references/update-supplement.md`)
  - `regenerate` = **Reinitialize**: overwrite everything

BROWNFIELD WORKFLOW (existing project):

**Phase 4: Project Scanning**

Skip Phase 4 (including reading `${SKILL_DIR}/references/tech-stack-catalog.md`) if both `.prizmkit/prizm-docs/` and `.prizmkit/config.json` have `action == skip` and `.prizmkit/prizm-docs/` is not running Update gap-fill.

1. Detect tech stack from build files (`package.json`, `requirements.txt`, `go.mod`, `pom.xml`, `Cargo.toml`, etc.)
2. Map directory structure using a TWO-TIER model — flat structures lose the nesting relationships that AI needs to navigate the codebase:
   - TOP-LEVEL modules: directories directly under project root that contain source files or sub-directories with source files (e.g. `src/`, `internal/`, `lib/`)
   - SUB-MODULES: directories INSIDE a top-level module (e.g. `src/routes/`, `src/models/`)
   - Exact `root.prizm` is L0; top-level module M maps to direct-child `.prizmkit/prizm-docs/<M>.prizm` (L1); sub-module S maps to nested `.prizmkit/prizm-docs/<M>/<S>.prizm` (L2). Deeper source ownership remains L2 and never creates L3.
   - Exclude: `.git/`, `node_modules/`, `vendor/`, `build/`, `dist/`, `__pycache__/`, `target/`, `bin/`, `.agent/`, `.agents/`, `.codex/`, `.claude/`, `.codebuddy/`, `.pi/`, `.cursor/`, and the complete `.prizmkit/` framework directory.
   - **Bounded discovery contract** — use the current Host's available directory-listing or file-search capability to enumerate at most two directory levels, apply the exclusions above before analysis, preserve parent/child relationships, and report the resulting project-relative structure. Do not require a POSIX shell pipeline or any other operating-system-specific command.
3. Identify entry points by language convention
4. Catalog dependencies (external packages)
5. Count source files per directory (feeds Phase 5 core-module selection in brownfield mode)
6. Detect detailed tech stack (adaptive — only include fields that apply):
   → Read `${SKILL_DIR}/references/tech-stack-catalog.md` for the full field catalog.

   **IMPORTANT**: Not all projects have all fields. A pure backend API will have no `frontend_framework` or `frontend_styling`. A library may have no database. Only record what is actually detected — never generate empty or placeholder values.

**Phase 4.5: Layer Detection**

After tech stack detection (skip when `.prizmkit/config.json` action is `skip`), determine which development layers exist in the project (`frontend`, `backend`, `database`, `mobile`). This is a quick detection step, not an interactive Q&A — rules can be configured later based on detected layers.

1. Read `${SKILL_DIR}/references/rules/layer-detection.md` for the detection signal table, AI judgment guidelines, and ambiguous mobile confirmation prompt (using the Host-neutral interaction contract above).
2. Assemble `detected_layers` array (e.g., `["frontend", "backend", "database"]`), or `[]` when no layers are detected (library/CLI project).

**Phase 4.6: Infrastructure Quick Scan**

Detect database and deployment signals, then ask 1-2 brief questions. This phase is **optional** — users can skip and configure later.

- **BROWNFIELD**: Auto-detect infrastructure signals from existing files, then ask 1-2 brief questions (pre-filled with detection results)
- **GREENFIELD**: No auto-detection possible — ask the 2 brief questions directly (database need and deployment target)

1. **Auto-detect infrastructure signals** (no user interaction):
   - **Database signals**: ORM/database client dependencies in `package.json`, `requirements.txt`, `go.mod`, `Cargo.toml`, `pyproject.toml` (look for: prisma, typeorm, sequelize, mongoose, sqlalchemy, django, gorm, diesel, sqlx, pg, mysql2, etc.); directories named `migrations/`, `db/`, `schema/`, `prisma/`; environment variables `DATABASE_URL`, `DB_HOST`, `DB_NAME`, `MONGO_URI` in `.env*` files
   - **Deployment signals**: `Dockerfile`, `docker-compose.yml`, `vercel.json`, `fly.toml`, `railway.json`, `netlify.toml`, `cloudflare.json`, `.github/workflows/`, `Procfile`, `app.yaml`, `serverless.yml`, `terraform/`, `pulumi/`

2. **Brief inquiry** (ask through the Host-neutral interaction contract, max 2 questions):

   **Question 1 — Database**:
   - If database signals detected: pre-fill with detected info
   - Question: "Does your project use a database?"
   - Options:
     - "Yes — {detected ORM/DB}" (if detected, mark as Recommended)
     - "Yes — different database" (let user specify)
     - "No database needed"
     - "Skip — decide later"
   - If "Yes": follow up to confirm database type (MySQL / PostgreSQL / MongoDB / SQLite / Other) — skip this follow-up if already clear from detection

   **Question 2 — Deployment target**:
   - If deployment signals detected: pre-fill with detected info
   - Question: "Where will this project be deployed?"
   - Options:
     - "{Detected platform}" (if detected, e.g., "Vercel" from vercel.json, mark as Recommended)
     - "Own server / VPS"
     - "SaaS platform" (if no specific platform detected)
     - "Container (Docker / K8s)"
     - "Skip — decide later"
   - If "SaaS platform": follow up with platform selection (Vercel / Railway / Fly.io / Cloudflare / AWS / Other)

3. **Write results**:
   - Append `### Infrastructure` to the detected host's main instruction file when that file exists. Use the host's conventional main instruction file; examples include `AGENTS.md`, `CLAUDE.md`, and `CODEBUDDY.md`. Do not write Infrastructure to private instruction files reserved for framework protocol imports. Format:
     ```markdown
     ### Infrastructure

     #### Database
     - **Type**: [PostgreSQL / MySQL / MongoDB / SQLite / none]
     - **ORM**: [detected ORM or "none detected"]

     #### Deployment
     - **Target**: [platform name or "undecided"]
     ```
     → This is intentionally minimal (Quick Scan). Full conventions and deployment details can be added later.
   - If user selects "Skip — decide later" for BOTH topics: write deferred marker instead:
     ```markdown
     ### Infrastructure
     <!-- infrastructure: deferred -->
     ```
   - If user skips only one topic, write the answered one normally and mark the skipped one:
     ```markdown
     #### Database
     <!-- database: deferred -->
     ```

**Phase 5: Prizm Documentation Generation**
Invoke prizmkit-prizm-docs (Init operation), passing the two-tier module structure from Phase 4, and read `${SKILL_DIR}/references/brownfield-deep-init.md` for brownfield core L2 selection, bounded batch deep-reading, and rollback rules:
  - Create only documentation directories needed by complete documents; strictly prohibit placeholder L2 files (guessed from directory names, repeating derivable signatures, or padded with TBD/generic prose).
  - Generate exact `root.prizm` (L0) with `PRIZM_VERSION: 4`, project meta, and MODULE_INDEX listing only top-level modules. If module count > 15 or measured capacity requires it, use MODULE_GROUPS.
  - When generating `root.prizm`, preserve an existing `LAYER_RULES:` block analogously to `PROJECT_BRIEF:`; do not convert it into MUST/NEVER `RULES:` entries and do not invent it by globbing `.prizmkit/rules/`.
  - For each module entry in MODULE_INDEX/MODULE_GROUPS, include only high-value intent tags and a pointer to one direct-child L1 at `.prizmkit/prizm-docs/<M>.prizm`.
  - Generate one direct-child L1 structural index for each top-level module (use `SUBDIR_GROUPS:` when `> 15` submodules or exceeding 4096B soft target). Emit a `SUBDIRS:`/`SUBDIR_GROUPS:` or `DETAILS:` `->` pointer only when its complete nested L2 exists; keep edge/utility/static/test and unexpanded submodules as structural-only entries without `->`.
  - **Brownfield default core L2 construction**: capture a pre-write snapshot (`validate-prizm-docs.py --snapshot` / pre-write bytes), then select qualifying core modules using the six high-signal criteria in `${SKILL_DIR}/references/brownfield-deep-init.md` (`<=5` candidates all in one pass; `>5` top 5–8 ranked candidates sequentially via bounded source/test read -> >=2 non-obvious Value-Gate facts in concise English, omitting empty optional sections and rendering `TRAPS: none` inline when no trap is source-evidenced -> mirrored L2 first or horizontal semantic L2 when >6144B soft target -> safe remediation if >6144B -> write validated L2 -> discard raw source context), then finish bottom-up L1->L0 writes and whole-snapshot validation with exact-byte rollback on failure. Report remaining unexpanded core candidates only in Phase 8—never store a state machine in `.prizm` files. When a later session modifies source whose L2 is absent, inspect bounded relevant source as fallback without creating a placeholder.
  - Do not create auxiliary `changelog.prizm`, CHANGELOG sections/files, UPDATED/date metadata, feature/bug/refactor/task/session/run/pipeline/workflow IDs, branch names, absolute worktree paths, or `.prizmkit/specs/` or `.prizmkit/state/` artifact paths; temporal history is outside Prizm memory

**Phase 6: Workspace Initialization**
If `.prizmkit/config.json` action is `skip`, output `Skipped (exists)` and move to Phase 7; otherwise:

6a. Create `.prizmkit/` directory structure (if missing):
  - `.prizmkit/config.json` (adoption_mode, platform installation metadata, detected_layers, tech_stack)
  - `.prizmkit/specs/` (empty)
  - `.prizmkit/plans/` (empty — needed by Phase 7 and future pipeline tasks)

6b. Read `${SKILL_DIR}/references/config-schema.md` for merge strategy, field definitions, and write detected `tech_stack` to `.prizmkit/config.json`.

6c. Write observed layers to `.prizmkit/config.json` (alongside `tech_stack`):
   - `"detected_layers": ["frontend", "backend"]` records only the observed layers from Phase 4.5. Active rule adoption is determined directly by the presence of `.prizmkit/rules/<layer>-rules.md` files (never tracked by a separate config boolean/array).
   - For greenfield projects (Phase 4.5 skipped), write `"detected_layers": []` until code exists.
   - Future re-detection updates observed layers without modifying existing `.prizmkit/rules/*` files.

**Phase 7: Project Brief Generation**

If action for project brief == skip, output "Project brief: skipped (exists)" and proceed to Phase 8 (Report).

Otherwise, generate `.prizmkit/plans/project-brief.md` to capture the user's product vision (referenced by `root.prizm`). Read `${SKILL_DIR}/assets/project-brief-template.md` and follow its **Brownfield Init** (infer from `root.prizm`, `README.md`, package metadata, and key entry points in generated L1/core L2 docs → present checklist draft for user confirmation/editing) or **Greenfield Init** (Rounds 1–4 progressive questioning until problem, users, core features, boundaries, and technical direction are clear → confirm checklist draft) procedure, then write `.prizmkit/plans/project-brief.md`.

**After writing the brief**:
- Check if `root.prizm` already contains a `PROJECT_BRIEF:` line
- If exact match `PROJECT_BRIEF: .prizmkit/plans/project-brief.md` exists: skip (already correct)
- If `PROJECT_BRIEF:` exists with a different path: warn user and ask to confirm update or keep old path
- If not present: add `PROJECT_BRIEF: .prizmkit/plans/project-brief.md` at the end of `root.prizm`, after all standard sections
- If `root.prizm` already contains a `LAYER_RULES:` block, preserve it analogously to `PROJECT_BRIEF:` and do not convert it into MUST/NEVER `RULES:` entries. Do not invent `LAYER_RULES:` by globbing `.prizmkit/rules/`.
- This ensures every AI session that loads L0 knows to read the project brief

**Phase 8: Report**
Output summary: platform detected, tech stack detected (with detail), modules discovered, L1 and source-evidenced core L2 docs generated, any remaining unexpanded high-value core candidates beyond the single-Init batch budget (with follow-up `/prizmkit-prizm-docs hydrate`, `/prizmkit-prizm-docs rebuild <module>`, `/prizmkit-prizm-docs update`, or `/prizmkit-retrospective` guidance—never stored in `.prizm` files), project brief status, next recommended steps.

Tech stack report format (only show detected fields, adapt to project type):
```
Tech stack detected:
  Language:     TypeScript
  Runtime:      Node.js 20
  Frontend:     React + Tailwind CSS
  Backend:      Express.js
  Database:     PostgreSQL (Prisma)
  Testing:      Vitest
  Bundler:      Vite
  Project type: fullstack
```

Adapt fields to match project type — only show detected fields.

Saved to: `.prizmkit/config.json` → `tech_stack` field

Next step: "Use `/prizmkit-plan` to start your first feature"

GREENFIELD WORKFLOW (new project):
- Skip Phase 4 code scanning (no code to scan — Phase 4.5 Layer Detection is skipped; no layers to detect yet):
  - Ask the user about their intended tech stack:
  - "What language/framework will you use?" (e.g. React + Node.js, Python + FastAPI, etc.)
  - Record answers in `config.json` `tech_stack` with `"_auto_detected": false` (user-provided, not auto-detected)
  - If user is unsure, skip tech_stack — it can be populated later on re-init after code exists
- Phase 4.6: Run Infrastructure Quick Scan — in greenfield mode, no auto-detection is possible, so only ask the 2 brief questions (database need and deployment target). If user is unsure, skip — these can be configured later.
- Phase 5: Create minimal `.prizmkit/prizm-docs/` with only `root.prizm` (L0) skeleton (`PRIZM_VERSION: 4`, `PROJECT`, `LANG`, `MODULE_INDEX: []`, core `RULES`, and `TECH_STACK` from user answers if provided) — zero L1 and zero L2 files
- Phase 7: Generate project brief (greenfield flow — ask user about project goals, see Phase 7 above)
- Phases 6, 8: Same as brownfield (Phase 8 Report recommends `/prizmkit-plan` for first feature)

## Example

**Brownfield init on a fullstack Node.js project:**
```
$ /prizmkit-init
Platform detected: Claude Code | Mode: Brownfield
Init Status Check: [missing] .prizmkit/prizm-docs/, config.json, project-brief.md -> generating all.
Tech stack: TypeScript, Node.js 20, React + Tailwind CSS, Express.js, PostgreSQL (Prisma), Vitest, Vite
Layer Detection: frontend, backend, database -> saved to detected_layers
Infrastructure Quick Scan: Database=PostgreSQL (Prisma), Deployment=Vercel -> written to main host instruction file (not .private.md)
Modules: src/ -> .prizmkit/prizm-docs/src.prizm (L1); core L2: src/routes.prizm, src/models.prizm (source-evidenced; edge dirs structural-only without ->; zero placeholder L2s)
Brief: inferred and confirmed -> .prizmkit/plans/project-brief.md
Generated: root.prizm + 1 L1 + 2 core L2 docs; saved .prizmkit/config.json. Next: /prizmkit-plan
```

**Re-init (choosing `[B] Only generate missing`):**
- Existing `config.json` merges auto-detected fields while preserving user overrides (`_auto_detected: false`).
- Existing `prizm-docs/` runs Update gap-fill per Phase 3 (`update-supplement.md`), keeping source submodules without placeholder L2.
- Missing artifacts (e.g., `project-brief.md`) are generated normally.
