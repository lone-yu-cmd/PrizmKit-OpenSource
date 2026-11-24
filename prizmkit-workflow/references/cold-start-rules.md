# Cold-Start Layer Rules — Lightweight Preflight

Run this self-contained preflight once during Stage 0.5 (before invoking `prizmkit-plan`) when a repository lacks a matching `.prizmkit/rules/<layer>-rules.md`. Generate the file independently from direct repository evidence without depending on any external planning or orchestration Skill and without pausing for a questionnaire.

## 1. Trigger and Idempotency Gate

Evaluate the requirement and map its affected application layer(s):

- browser UI work -> `frontend` (`.prizmkit/rules/frontend-rules.md`)
- service or API work -> `backend` (`.prizmkit/rules/backend-rules.md`)
- schema migration or ORM work -> `database` (`.prizmkit/rules/database-rules.md`)
- iOS, Android, React Native, or Flutter work -> `mobile` (`.prizmkit/rules/mobile-rules.md`)

Strict gate rules:

1. Trigger **only** when the requirement clearly lands on **one or two** of `frontend`, `backend`, `database`, or `mobile`.
2. Skip pure documentation, configuration-only, build/CI script, or non-layer tasks.
3. Skip when the repository is a pure greenfield/empty workspace with no verified manifests, toolchain configs, `.prizm` docs, or source files for the affected layer(s) — never fabricate unverified stack facts; proceed directly to `prizmkit-plan` under `.prizmkit/rules/builtin/coding-baseline.md` (`framework-coding-baseline`).
4. For each affected layer (at most two), check existence by exact path Read of `.prizmkit/rules/<layer>-rules.md` — never load all four files by default and do not depend on git tracking or glob.
5. If the target `.prizmkit/rules/<layer>-rules.md` already exists, **skip that layer idempotently**; never overwrite or rewrite an existing layer-rules file during cold-start.
6. Do not alter `workflow-state.json` or add a seventh lifecycle stage; Stage 0.5 is a preflight check prior to `prizmkit-plan`.

## 2. Non-Interactive Repository Evidence Scan

For each affected missing layer, gather verified signals directly from the repository without asking the user questions:

1. **Manifests and build files**: inspect the relevant package/project manifests (e.g., `package.json`, `pyproject.toml`, `requirements*.txt`, `go.mod`, `Cargo.toml`, `pom.xml`, `build.gradle*`, `pubspec.yaml`, `Gemfile`, schema/migration manifests) to verify exact language, framework, runtime, ORM, and test runner.
2. **Linter, formatter, and compiler configs**: inspect existing config files (e.g., `tsconfig.json`, `eslint*`, `biome.json`, `ruff.toml`, `.golangci.yml`, `.prettierrc*`, `prisma/schema.prisma`, `alembic.ini`) so generated rules reinforce—never contradict or duplicate—automated tooling.
3. **Existing Prizm memory**: when `.prizmkit/prizm-docs/root.prizm` exists, read `root.prizm` and only the relevant pointed module/detail `.prizm` documents to incorporate already-verified project architecture, contracts, dependencies, and `RULES:` MUST/NEVER directives.
4. **Target source files**: read a bounded set (up to 5 files) of representative target or neighboring source files for the affected layer to confirm error-handling patterns, module boundaries, API/schema conventions, and test conventions.

Never invent unverified frameworks, libraries, or architectural preferences that are not evidenced in the repository.

## 3. Generate Concise Layer-Rules File

Write `.prizmkit/rules/<layer>-rules.md` using the following bounded template:

```markdown
# <Layer> Development Rules

> Mode: cold-start-lightweight

## 1. Verified Stack Summary
- Language & Runtime: <directly evidenced only>
- Frameworks & Core Libraries: <directly evidenced only>
- Tooling (Lint / Typecheck / Test): <directly evidenced only>

## 2. High-Signal Rules
- MUST: <concrete falsifiable rule grounded in verified repo evidence>
- NEVER: <concrete falsifiable prohibition with clear condition or counterexample>
<!-- 5 to 10 total MUST/NEVER bullets; non-redundant with automated linters or built-in coding-baseline -->

## 3. Change Boundaries
- <explicit boundaries: public API/schema/contract compatibility, auth/security invariants, or module boundaries observed in the repository>

## 4. Override Precedence
1. Repository explicit contracts, current source/detail docs, committed OpenAPI/schemas, project linters/compilers, and host project instruction conventions (highest)
2. This `.prizmkit/rules/<layer>-rules.md` file
3. Framework `coding-baseline` and language conventions
- `root.prizm` `RULES:` MUST/NEVER remain authoritative for that key.

## 5. Project-Evolved Rules
<!-- Governed incremental rules evolved from verified review/test evidence; keep empty on cold-start -->
```

Hard quality checks before finalizing the file:

1. **Header stamp**: must contain `> Mode: cold-start-lightweight`.
2. **Rule focus**: include **5–10** high-signal, falsifiable `MUST`/`NEVER` rules grounded in observed repository facts (no vague slogans, no task/session/branch/date metadata, no redundant rules already enforced by `.prizmkit/rules/builtin/coding-baseline.md` or active linters).
3. **Empty Section 5**: retain `## 5. Project-Evolved Rules` empty (comment placeholder only) so future governed evolution has a deterministic target.
4. **Post-write verification**: re-read the written file from disk to verify valid Markdown headings, zero prohibited metadata, and exact integrity before continuing.

## 4. Conditional `root.prizm` Pointer Update

Only if `.prizmkit/prizm-docs/root.prizm` **already exists**:

1. Read `.prizmkit/prizm-docs/root.prizm` in full and preserve its exact pre-write bytes.
2. Add or append only the newly created layer pointer(s) under `LAYER_RULES:`:
   - `frontend -> .prizmkit/rules/frontend-rules.md`
   - `backend -> .prizmkit/rules/backend-rules.md`
   - `database -> .prizmkit/rules/database-rules.md`
   - `mobile -> .prizmkit/rules/mobile-rules.md`
3. Include only layers whose rule files exist; never place layer-rule paths inside `RULES:` MUST/NEVER; never rewrite `RULES:` as a file pointer.
4. Re-read `root.prizm` and verify exact raw UTF-8 length remains **<= 4,096 bytes** and all existing pointers remain intact. If appending `LAYER_RULES:` would exceed 4,096 bytes or fail validation, restore the exact pre-write bytes of `root.prizm` and proceed without failing Stage 0.5 (consumers still discover `.prizmkit/rules/<layer>-rules.md` by exact convention path Read).
5. If `.prizmkit/prizm-docs/root.prizm` does **not** exist, do **not** create it; continue directly to `prizmkit-plan`.
