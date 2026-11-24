PRIZM_SPEC_VERSION: 4
PURPOSE: AI-only documentation framework for vibe coding projects
AUDIENCE: AI agents (not humans)
FORMAT: KEY: value pairs, ALL CAPS section headers, arrow pointers
FILE_EXT: .prizm
DOC_ROOT: .prizmkit/prizm-docs/
LICENSE: MIT

---

## Table of Contents

1. Overview
2. Architecture
3. Document Format Specification
4. Format Conventions
5. Path Mapping Rules
6. Progressive Loading Protocol
7. Auto-Update Protocol
8. Anti-Patterns
9. Initialization Procedure
10. Skill Definition
11. Hook Configuration
12. Language-Specific Initialization Hints

---

# SECTION 1: OVERVIEW

WHAT: Prizm is a self-maintaining documentation system where AI reads, generates, updates, and loads project context progressively.
WHY: Reduce AI hallucinations, minimize token waste, ensure AI has accurate project knowledge at all times.
HOW: Three-level progressive loading (L0 -> L1 -> L2) with task-scoped retrospective when code changes affect structure, interfaces, dependencies, behavior, or durable project knowledge.

CORE_PRINCIPLES:
- Token efficiency and concise English over human readability (retaining exact domain identifiers, symbol names, and paths verbatim)
- Progressive disclosure (load only what is needed; use `.prizmkit/scripts/prizm-recall.py` for deterministic resolution when available)
- Self-maintaining (framework owners reconcile managed docs without owning project Git policy)
- Universal (language and framework agnostic)
- Durable project knowledge over auxiliary history (decisions, traps, interfaces, dependencies)
- Value-gated retention: before keeping a candidate fact, ask `Could a future AI that lacks this fact make an incorrect modification?`; retain it only when yes, current, durable, non-obvious, and owned at this level
- Protected critical knowledge: preserve still-valid public/wire contracts, cross-module constraints, non-obvious dependencies, traps, decisions with necessary rationale, likely-to-recur rejected alternatives and reasons, side effects, and security/data-integrity/concurrency/transaction/compatibility rules
- Rejected low-value material: omit source-derivable structure, task/change history, test inventories, temporary conclusions, stale statements, duplicate meanings, long procedures, low-value file lists, and child-owned behavioral detail copied into parents
- Cleanup in place: Update and Rebuild read existing targets, update equivalent meanings in place, merge synonyms, remove stale/duplicate/derivable/parent-copied content, and add only genuinely new durable knowledge
- Memory hygiene over traceability noise (no CHANGELOG sections/files, UPDATED/date metadata, feature/bug/refactor/task/session/run/pipeline/workflow IDs, branch names, absolute worktree paths, or `.prizmkit/specs/` or `.prizmkit/state/` artifact paths)
- Bounded soft targets (L0 4096B, L1 4096B, L2 6144B) with a 16384B hard safety fuse, unified via grouping and horizontal L2 sharding instead of raising hierarchy depth
- Capacity-aware (raw UTF-8 byte bands drive warnings, horizontal sharding, and pre/post-write delta protection; critical knowledge is never deleted silently)
- Value-gated L2 generation (brownfield Init generates source-evidenced core L2 docs within a bounded batch; greenfield Init stays L0-only; remaining structural modules expand on demand via Hydrate or retrospective; placeholder L2s are always prohibited)
- Rules hierarchy (root.prizm RULES are authoritative; project-wide rules in `.prizmkit/rules/<layer>-rules.md` deduplicate shared cross-module traps; module RULES supplement only)
- Three levels only (semantic concern documents and horizontal submodule shards remain L2, never a fourth level or memory state machine)

---

# SECTION 2: ARCHITECTURE

## 2.1 Progressive Loading Levels

LEVELS:
- L0: Root index. ALWAYS loaded at session start. Soft target 4096 raw UTF-8 bytes (hard safety fuse 16384B).
  FILE: exact .prizmkit/prizm-docs/root.prizm only
  CONTAINS: concise project meta, module summaries with pointers, build commands, tech stack, top rules
  DOES NOT CONTAIN: child-owned interfaces, data flow, TRAPS, DECISIONS, full rules, or copied behavioral detail

- L1: Structural index. Loaded ON DEMAND when AI works in a module area. Soft target 4096 raw UTF-8 bytes each (hard safety fuse 16384B).
  FILE: direct .prizm child of .prizmkit/prizm-docs/, excluding exact root.prizm
  CONTAINS: concise module responsibility, source submodule pointers (or SUBDIR_GROUPS summaries), semantic detail pointers, key navigation files, dependency summary, critical rules summary (1-3 only)
  DOES NOT CONTAIN: interface signatures, data flow, TRAPS, DECISIONS, full rules, or content already complete in L2

- L2: Behavioral detail. Loaded completely before modifying its owned source or when deep understanding is required. Soft target 6144 raw UTF-8 bytes each (hard safety fuse 16384B).
  FILE: every nested .prizm document below .prizmkit/prizm-docs/, whether mirrored source detail (`<module>/<child>.prizm`), flat semantic concern (`<module>/<concern-slug>.prizm`), or horizontal submodule semantic shard (`<module>/.../<submodule>--<concern-slug>.prizm`)
  CONTAINS: Value-Gate-qualified public interfaces, data flow, rules, TRAPS, DECISIONS, domain-specific sections, and rejected approaches
  IDENTITY: a real source submodule path takes precedence over an un-namespaced semantic slug; horizontal submodule shards use explicit `--<concern-slug>` naming under the owning parent and remain L2 documents without ever adding an L3 level

PATH_CLASSIFICATION: Classification depends only on the repository-relative document path: exact root is L0, direct document children are L1, and nested documents are L2. Source depth, filename, module size, and Git state never change the level.

## 2.2 Directory Layout

STRUCTURE: Direct L1 documents index top-level source modules; nested L2 documents mirror owned source submodules or stable semantic concerns.

EXAMPLE (Go project):
  .prizmkit/prizm-docs/
    root.prizm                            # L0
    internal.prizm                        # L1 for internal/
    internal/
      logic.prizm                         # L2 for internal/logic/
      model.prizm                         # L2 for internal/model/
      repo.prizm                          # L2 for internal/repo/
      service.prizm                       # L2 for internal/service/

EXAMPLE (JS/TS project):
  .prizmkit/prizm-docs/
    root.prizm                            # L0
    src.prizm                             # L1 for src/
    src/
      components.prizm                    # L2 for src/components/
      hooks.prizm                         # L2 for src/hooks/
      services.prizm                      # L2 for src/services/

EXAMPLE (Python project):
  .prizmkit/prizm-docs/
    root.prizm                            # L0
    app.prizm                             # L1 for app/
    app/
      models.prizm                        # L2 for app/models/
      views.prizm                         # L2 for app/views/
      services.prizm                      # L2 for app/services/

## 2.3 Framework Directory and Git Neutrality

FRAMEWORK_DIRECTORY: `.prizmkit/**` contains PrizmKit-managed capabilities and artifacts; an owning framework capability may read or write its exact managed paths.
GIT_POLICY: The project alone decides whether `.prizmkit/**` paths are ignored, untracked, or tracked. Documentation generation, reconciliation, and validation do not add, remove, force-add, stage, commit, or interpret `.gitignore` entries and do not treat tracking state as a documentation error.
CONSISTENCY: Managed documentation behavior is identical across ignored, untracked, and tracked states apart from ordinary Git visibility.

## 2.4 Capacity Classification and Remediation

MEASUREMENT: exact raw UTF-8 bytes; never characters, lines, rounded kilobytes, or locale-dependent encoding
LANGUAGE: prefer concise English for `.prizm` documentation entries to maximize information density per byte while retaining domain identifiers verbatim
LEVEL_LIMITS:
- L0: exact `.prizmkit/prizm-docs/root.prizm` -> soft target 4096B, hard safety fuse 16384B
- L1: direct `.prizm` child of `.prizmkit/prizm-docs/` -> soft target 4096B, hard safety fuse 16384B
- L2: nested `.prizm` document -> soft target 6144B, hard safety fuse 16384B (mirrored and semantic concern details alike)
BANDS:
- normal: size * 100 < soft_target * 90 (below 90%)
- warning: size * 100 >= soft_target * 90 and size <= soft_target (90%–100%)
- split-recommended: size > soft_target and size <= 16384
- error: size > 16384
TARGET_RANGE:
- L0/L1 automatic remediation: `<= 4096B` (aim cleanly within soft target without padding naturally concise output)
- L2 automatic remediation: `<= 6144B` (aim cleanly within soft target without padding naturally concise output)
- Trigger remediation uniformly whenever current size or a candidate write exceeds its soft target (`> 4096B` for L0/L1, `> 6144B` for L2)
ACTION_ORDER:
1. trim stale, derivable, procedural, historical, and low-value wording
2. deduplicate repeated meanings, merge synonyms, and reference promoted `.prizmkit/rules/<layer>-rules.md` rules instead of duplicating them verbatim
3. move child-owned behavior out of L0/L1 to a resolving child pointer (or organize many direct subdirs with L1 `SUBDIR_GROUPS:`)
4. semantic-split an oversized flat module OR any oversized real submodule horizontally into deterministic L2 concern documents (`<module>/<concern-slug>.prizm` or `<module>/.../<submodule>--<concern-slug>.prizm`)
PRESERVATION: establish a pre-write `--snapshot` and protected critical knowledge inventory (`[CRITICAL]`/`[HIGH]` traps, `MUST`/`NEVER` rules, `REJECTED` decisions) before remediation; never remove still-valid contracts, constraints, dependencies, traps, decisions, side effects, or safety/integrity rules merely to reduce bytes; verify post-write preservation with `--verify-delta` (recording explicit reasons in `protected_removals` for any legitimate deletion) or roll back via `--restore`
COMPLETION: after automatic cleanup or split, measure every affected parent and child; each remains within its soft target (or explicitly below the 16384B hard fuse when semantic sharding cannot subdivide further); unresolved `> 16384B` hard-fuse errors fail validation
REPORT_ORDER: non-normal entries sort by exact descending utilization ratio relative to soft target, then repository-relative path ascending for ties
REPORT_FIELDS: path, level, current raw bytes, soft target, hard fuse, utilization band, target range, and actionable trim, deduplicate, move-to-child, group, or horizontal semantic-split guidance
EXIT: warning and split-recommended diagnostics alone do not fail Validate; > 16384B hard-fuse, delta-loss, or format errors fail and cannot be downgraded

---

# SECTION 3: DOCUMENT FORMAT SPECIFICATION

## 3.1 L0: root.prizm

TEMPLATE:

  PRIZM_VERSION: 4
  PROJECT: <name>
  LANG: <primary language>
  FRAMEWORK: <primary framework or "none">
  BUILD: <build command>
  TEST: <test command>
  ENTRY: <entry point file(s)>

  ARCHITECTURE: <layer1> -> <layer2> -> <layer3> -> ...
  LAYERS:
  - <layer-name>: <one-line description>

  TECH_STACK:
  - runtime: <list>
  - deps: <key external dependencies>
  - infra: <infrastructure: databases, queues, caches, etc.>

  MODULE_INDEX:
  - <top-level-source-module>: <file-count> files. <one-line description>. -> .prizmkit/prizm-docs/<module>.prizm
  (Every root pointer resolves to one direct-child L1. L1 then resolves only the relevant nested L2 pointers.)

  ENTRY_POINTS:
  - <name>: <file-path> (<protocol/port if applicable>)

  RULES:
  - MUST: <project-wide mandatory rule>
  - NEVER: <project-wide prohibition>
  - PREFER: <project-wide preference>

  LAYER_RULES:
  - frontend -> .prizmkit/rules/frontend-rules.md
  - backend -> .prizmkit/rules/backend-rules.md
  - database -> .prizmkit/rules/database-rules.md
  - mobile -> .prizmkit/rules/mobile-rules.md
  (Optional. Include only configured layers. Omit the key when no layer file was written. Never place these paths in RULES.)

  PATTERNS:
  - <pattern-name>: <one-line description of code pattern used across project>

  CROSS_CUTTING:
  - <concern-name>: <one-line description>. Modules: <affected-module-list>.
  (Optional: -> .prizmkit/prizm-docs/cross-cutting/<name>.prizm for detailed cross-cutting doc.
   Only record concerns spanning 2+ modules. Single-module patterns go in that module's RULES.)

  DECISIONS:
  - <project-level architectural decision and rationale>
  - REJECTED: <rejected approach + why>

CONSTRAINTS:
- Soft budget target 4096 raw UTF-8 bytes (utilization bands classify growth and recommend MODULE_GROUPS or compression); 16384B is the absolute structural hard safety fuse (project size never raises the safety fuse)
- Every line must be a KEY: value pair or a list item
- MODULE_INDEX must have arrow pointer (->) for every entry
- MODULE_INDEX and MODULE_GROUPS entries point to direct-child L1 documents only
- RULES limited to 5-10 most critical conventions
- RULES is MUST/NEVER (and optional PREFER), never a file-pointer list
- LAYER_RULES is optional; entries use arrow pointers only to `.prizmkit/rules/frontend-rules.md`, `.prizmkit/rules/backend-rules.md`, `.prizmkit/rules/database-rules.md`, and `.prizmkit/rules/mobile-rules.md`
- Omit skipped layers from LAYER_RULES; omit the key entirely when no layer file was written
- Init, Update, Rebuild, and Retrospective preserve an existing LAYER_RULES block analogously to PROJECT_BRIEF and do not convert it into MUST/NEVER RULES entries
- No prose paragraphs
- root.prizm RULES are AUTHORITATIVE: they override any conflicting L1/L2 RULES

### MODULE_GROUPS (capacity-safe alternative to MODULE_INDEX)

When MODULE_INDEX exceeds or approaches the L0 4096B soft target, replace it with MODULE_GROUPS. More than 15 modules is a mandatory grouping trigger, and measured L0 capacity may require grouping earlier so L0 stays scannable within the 16384B hard safety fuse. Group modules by stable functional domain; never add a project-size override beyond the safety fuse:

  MODULE_GROUPS:
    <domain-name>:
      - <module>: <file-count> files. <one-line description>. -> .prizmkit/prizm-docs/<module>.prizm
      - <module>: <file-count> files. <one-line description>. -> .prizmkit/prizm-docs/<module>.prizm
    <domain-name>:
      - <module>: <file-count> files. <one-line description>. -> .prizmkit/prizm-docs/<module>.prizm

CONSTRAINTS for MODULE_GROUPS:
- Exactly ONE of MODULE_INDEX or MODULE_GROUPS must be present in root.prizm (not both)
- Grouping changes navigation shape only; L0 remains a concise summary/pointer map within the 4096B soft target and 16384B hard safety fuse
- Domain names: lowercase, descriptive (e.g., api, frontend, infrastructure, shared, data)
- 3-8 domains is the ideal range
- Each module appears in exactly one domain
- Every entry must have an arrow pointer (->), same as MODULE_INDEX
- AI should load the relevant domain's modules when working on a task, not all domains

### Optional Keyword Tags (applies to both MODULE_INDEX and MODULE_GROUPS)

Entries may include keyword tags for AI intent matching:

  MODULE_INDEX:
    - auth [login, session, jwt, oauth]: 12 files. Authentication and authorization. -> .prizmkit/prizm-docs/auth.prizm
    - payments [stripe, billing, subscription]: 8 files. Payment processing. -> .prizmkit/prizm-docs/payments.prizm
    - users: 6 files. User management. -> .prizmkit/prizm-docs/users.prizm

Tags are optional, enclosed in square brackets after the module name. They contain lowercase keywords that describe the module's domain concepts. AI matches user requirement descriptions against tags to identify relevant modules before loading L1. Tags are auto-generated during Init from module source content (function names, imports, domain terms) and refined during Rebuild.

## 3.2 L1: module.prizm (Structural Index)

TEMPLATE:

  MODULE: <source-path>
  FILES: <count>
  RESPONSIBILITY: <one-line>

  SUBDIRS:
  - <name>/: <one-line source-submodule summary>. -> .prizmkit/prizm-docs/<child-path>.prizm

  SUBDIR_GROUPS:
  - <group-name> (<N> dirs: <dir1>, <dir2>, ...): <one-line role summary> -> .prizmkit/prizm-docs/<group-or-child-path>.prizm
  (Optional grouping when a module has many direct subdirectories that would push L1 above 4096B.)

  DETAILS:
  - <concern-slug>: <one-line stable behavior summary> -> .prizmkit/prizm-docs/<module>/<concern-slug>.prizm
  - <submodule>/<concern-slug>: <one-line stable behavior summary> -> .prizmkit/prizm-docs/<module>/.../<submodule>--<concern-slug>.prizm
  (DETAILS owns semantic concern L2 pointers for both flat modules and horizontal submodule concern splits. SUBDIRS owns unsharded mirrored real source-submodule pointers.)

  KEY_FILES:
  - <filename>: <role/purpose>

  DEPENDENCIES:
  - imports: <internal modules this module uses>
  - imported-by: <internal modules that depend on this>
  - external: <third-party packages used>

  RULES:
  - MUST: <1-3 most critical module-specific rules only — full list in L2>

CONSTRAINTS:
- Soft target 4096 raw UTF-8 bytes (hard safety fuse 16384B); project expansion never requires creating an L3 level
- L1 is a STRUCTURAL INDEX — it answers "what exists here" not "how it works"
- DOES NOT CONTAIN: INTERFACES, DATA_FLOW, TRAPS, DECISIONS, full RULES, or copied L2 behavioral content
- RULES: summary only, max 3 entries of the most critical constraints. Full rules in L2.
- DEPENDENCIES has 3 sub-categories (imports, imported-by, external)
- SUBDIRS entries point only to mirrored real source-submodule details; SUBDIR_GROUPS groups dense directory fan-outs; every pointer must resolve
- DETAILS entries point either to `<module>/<concern-slug>.prizm` (flat module) or `<module>/.../<submodule>--<concern-slug>.prizm` (horizontal submodule shard); each pointer must resolve to one L2 whose MODULE and CONCERN match
- An unsharded mirrored real submodule doc (`<submodule>.prizm`) must not coexist with sharded sibling `<submodule>--*.prizm` docs for the same submodule; ambiguity or overlap blocks creation
- KEY_FILES lists only navigation-critical files that pass the Value Gate (max 10-15, often fewer); never use it as a file inventory
- If a child L2 contains the complete rule, interface, trap, decision, or data flow, L1 keeps only the shortest useful summary and pointer
- RULES may only SUPPLEMENT root.prizm RULES with module-specific exceptions, never contradict them

TRAPS_FORMAT_REFERENCE (spec-only — do NOT include this block in generated .prizm files):
- Severity levels: CRITICAL = data loss/security/financial/crash, HIGH = functional failure/silent error, LOW = naming/minor quality
- Temporary prefix: [REVIEW] may precede severity (e.g., `[REVIEW][HIGH]`) — signals the TRAP needs re-validation. Consumed by the next retrospective: verify and either remove [REVIEW] or delete the TRAP.
- REF: first 7 chars of the commit where the trap was discovered (optional, for traceability)
- STALE_IF: glob pattern — when matched files are deleted or heavily rewritten, this trap needs re-validation (optional)
- Minimal valid format: `- [SEVERITY] <description> | FIX: <approach>`
- Full format: `- [SEVERITY] <description> | FIX: <approach> | REF: <hash> | STALE_IF: <glob>`

## 3.3 L2: detail.prizm (Behavioral Detail)

COMMON_TEMPLATE:

  MODULE: <source-submodule path for mirrored detail, or flat parent module path for semantic detail>
  CONCERN: <stable concern identity> | SLUG: <concern-slug>
  (CONCERN is required only for semantic concern details and prohibited on mirrored source-submodule details.)
  FILES: <comma-separated repository-relative source files owned by this detail, or `<one-line role summary> (<N> files)` on an unsharded single mirrored detail>
  RESPONSIBILITY: <one-line durable behavior boundary>

  INTERFACES:
  - <non-obvious public/exported signature or wire contract>: <modification consequence>

  DATA_FLOW:
  - <numbered non-obvious step, side effect, transaction, or cross-boundary flow>

  <DOMAIN-SPECIFIC SECTIONS>
  (AI generates these only when entries pass the Value Gate.)

  KEY_FILES:
  - <repository-relative source file>: <why a future modification needs this navigation pointer>

  DEPENDENCIES:
  - uses: <external dependency>: <non-obvious contract or constraint>
  - imports: <internal module>: <consumed public contract or coupling>

  RULES:
  - MUST: <module-specific mandatory rule>
  - NEVER: <module-specific prohibition>
  - PREFER: <module-specific preference>

  TRAPS:
  - [CRITICAL|HIGH|LOW] <incorrect-looking-safe change or non-obvious side effect> | FIX: <correct approach>

  DECISIONS:
  - <durable decision> — <only the rationale needed to preserve it>
  - REJECTED: <alternative future sessions are likely to propose again> — <why it remains rejected>

REQUIRED_FIELDS:
- Mirrored source-submodule L2: MODULE, FILES, RESPONSIBILITY, INTERFACES, KEY_FILES, DEPENDENCIES, TRAPS. DATA_FLOW, RULES, DECISIONS, and domain-specific sections are present only when facts pass the Value Gate, preserving existing mirrored-document compatibility.
- Semantic concern L2 complete terminal shape: MODULE, CONCERN, FILES, RESPONSIBILITY, INTERFACES, DATA_FLOW, KEY_FILES, DEPENDENCIES, RULES, TRAPS, DECISIONS
- In a semantic concern L2, if a required behavioral section has no fact that passes the Value Gate, render the section as `<SECTION>: none`; never invent filler to populate it
- In a mirrored source-submodule L2, optional sections (DATA_FLOW, RULES, DECISIONS, and domain-specific sections) are omitted when no fact passes the Value Gate; if a required behavioral field such as INTERFACES or TRAPS has no source-evidenced fact passing the Value Gate, render it inline as `INTERFACES: none` or `TRAPS: none` (never as a bullet item `- none`) rather than fabricating entries
- DOMAIN-SPECIFIC sections are optional and contain only Value-Gate-qualified facts

SEMANTIC_CONCERN_TERMINAL_SHAPE:
- Eligibility: either a flat source module OR any real source submodule has multiple stable behavior concerns and Value-Gate-qualified protected knowledge (after trimming/deduplicating and promoting cross-module rules) cannot fit one L2 within the 6144B soft target
- Path: `.prizmkit/prizm-docs/<module>/<concern-slug>.prizm` for flat modules, or `.prizmkit/prizm-docs/<module>/.../<submodule>--<concern-slug>.prizm` for horizontal submodule splits; both remain L2 documents and never introduce an L3 level
- MODULE: exact owning source module or submodule path
- CONCERN: stable source-evidenced product/domain behavior name plus its deterministic slug
- FILES: non-empty exhaustive list of repository-relative source files owned by this concern shard (on unsharded mirrored L2s, `FILES:` may alternatively be a concise one-line role summary plus explicit file count `(<N> files)` when listing every file is noisy; sharded semantic L2s always keep disjoint explicit file lists)
- Ownership: sibling semantic concerns under the same parent module or submodule must have non-overlapping FILES; unclear or overlapping ownership blocks automatic creation
- Parent: parent L1 DETAILS entry resolves to the semantic file (and for submodule horizontal splits, replaces any unsharded `<submodule>.prizm` entry in SUBDIRS — unsharded and `--<concern-slug>` shards must not coexist for the same submodule); the slug, path, MODULE, and CONCERN must agree
- Mirrored precedence: an un-namespaced path identical to a real source submodule belongs to that mirrored submodule; horizontal semantic sharding of that submodule must use explicit `<submodule>--<concern-slug>.prizm` naming
- Terminal outcomes: write the complete required shape, or report the ambiguity/collision/ownership blocker and required manual decision; never emit a partial semantic file

DOMAIN_SPECIFIC_SECTION_EXAMPLES:
- For state transition logic: STATES, TRIGGERS, TRANSITIONS
- For API handlers: ENDPOINTS, REQUEST_FORMAT, RESPONSE_FORMAT, ERROR_CODES
- For data stores: TABLES, QUERIES, INDEXES, CACHE_KEYS
- For config modules: CONFIG_KEYS, ENV_VARS, DEFAULTS
- For UI components: PROPS, EVENTS, SLOTS, STYLES

CONSTRAINTS:
- Soft budget target 6144 raw UTF-8 bytes (growth past 6144B triggers horizontal semantic sharding or compression per Sections 3.3 and 5.4); 16384B is the absolute structural hard safety fuse
- L2 is the BEHAVIORAL DETAIL — it answers only non-obvious "how it works, what can go wrong, what was decided" questions that pass the Value Gate
- INTERFACES lists only non-obvious PUBLIC/EXPORTED or wire contracts; omit source-derivable signatures as `INTERFACES: none`
- DATA_FLOW records only flows or side effects whose absence could cause an incorrect modification
- RULES contains the full retained module-specific rules list; L1 has at most a short summary
- DECISIONS records durable rationale only; keep it current by updating equivalent decisions in place and removing stale ones
- TRAPS entries MUST have severity prefix ([CRITICAL], [HIGH], or [LOW]); [REVIEW] may precede severity as a temporary staleness marker
- TRAPS optional fields: append `| REF: <7-char-hash>` for traceability, `| STALE_IF: <glob>` for auto-expiry detection
- TRAPS severity: CRITICAL = data loss/security/financial/crash, HIGH = functional failure/silent error, LOW = naming/minor quality (see TRAPS_FORMAT_REFERENCE in Section 3.2)
- REJECTED entries exist only for alternatives likely to recur and include the durable reason
- FILES is an ownership list, not a low-value repository inventory; mirrored details list files in their source boundary and semantic details list their explicitly owned files
- KEY_FILES contains only navigation-critical files and never line counts, complexity inventories, or derivable descriptions
- RULES may only SUPPLEMENT root.prizm RULES with module-specific exceptions, never contradict them

## 3.4 Metadata Policy

TEMPORAL_INFO: Change timing and edit history are outside Prizm memory; use project history when the project provides it.
AUXILIARY_FIELDS: Do not generate CHANGELOG or UPDATED fields in .prizm files.
WORKFLOW_METADATA: Do not write feature/bug/refactor/task/session/run/pipeline/workflow IDs, branch names, absolute worktree paths, or `.prizmkit/specs/` or `.prizmkit/state/` artifact paths into .prizm files.
RATIONALE: Keep project memory focused on durable architecture, interfaces, dependencies, traps, rules, and decisions.

---

# SECTION 4: FORMAT CONVENTIONS

HEADERS: ALL CAPS followed by colon (MODULE:, FILES:, RESPONSIBILITY:, etc.)
VALUES: Single space after colon, value on same line (KEY: value)
LISTS: Dash-space prefix for items within a section (- item)
POINTERS: Arrow notation (->) to reference other .prizm files
NESTING: Indent 2 spaces for sub-keys within a section
COMMENTS: None. Every line carries information. No comments in .prizm files.
TIMESTAMPS: No date/time fields in .prizm files. Temporal history is outside Prizm memory and is never required for documentation operation.

---

# SECTION 5: PATH MAPPING RULES

## 5.1 Mapping Algorithm

RULE: Root index = exact .prizmkit/prizm-docs/root.prizm (L0)
RULE: L1 for top-level source module M = direct child .prizmkit/prizm-docs/<M>.prizm
RULE: Mirrored L2 for source submodule M/S = nested .prizmkit/prizm-docs/<M>/<S>.prizm
RULE: Semantic L2 for a stable flat-module concern = nested .prizmkit/prizm-docs/<M>/<concern-slug>.prizm
RULE: Nested source depth never creates L3; the owning nested document remains L2 and uses explicit MODULE/FILES identity

## 5.2 Examples

SOURCE_PATH                   L1_PRIZM_FILE                         L2_PRIZM_FILE
internal/                     .prizmkit/prizm-docs/internal.prizm   none until durable detail exists
internal/logic/               (parent L1 SUBDIRS pointer)           .prizmkit/prizm-docs/internal/logic.prizm
src/                          .prizmkit/prizm-docs/src.prizm        none until durable detail exists
src/components/               (parent L1 SUBDIRS pointer)           .prizmkit/prizm-docs/src/components.prizm
app/                          .prizmkit/prizm-docs/app.prizm        none until durable detail exists
app/services/                 (parent L1 SUBDIRS pointer)           .prizmkit/prizm-docs/app/services.prizm

## 5.3 Discovery Rule

FOR any source file at path P:
  1. Resolve its top-level source module M through root MODULE_INDEX or MODULE_GROUPS to direct-child L1 `.prizmkit/prizm-docs/<M>.prizm` (or invoke `.prizmkit/scripts/prizm-recall.py --files P` when installed for deterministic resolution)
  2. Read that complete L1 and resolve the matching SUBDIRS, SUBDIR_GROUPS, or semantic DETAILS pointer that owns P
  3. An unsharded mirrored `<submodule>.prizm` takes precedence over un-namespaced slugs; when a flat module or submodule is horizontally sharded via DETAILS, semantic FILES ownership selects the matching concern shard
  4. Before modifying P, read the complete selected L2, resolving parent/child pointer documents, and 1-hop related dependent L2 docs
  5. If ownership is absent, overlaps, or disagrees with its pointer, report ambiguity instead of guessing
  6. If no relevant L2 exists, inspect only the bounded source files needed for P and proceed without creating a placeholder; documentation creation remains an owning brownfield-core-init, hydrate, retrospective, or repair operation

## 5.4 Deterministic Semantic Concern Identity

ELIGIBILITY:
- Either a flat source module OR a real source submodule has multiple stable product/domain behavior boundaries
- Required protected knowledge cannot fit one 6144B soft-target L2 after the Value Gate, Cleanup Gate, layer-rule deduplication, and concise English wording

SLUG_ALGORITHM:
1. Choose one concise stable product/domain behavior concern name evidenced by current source responsibility; task, feature, bug, session, workflow, branch, temporary initiative, and file-count labels are invalid identities.
2. Normalize the identity with Unicode NFKC.
3. Apply Unicode lowercase.
4. Replace each maximal run of characters that is neither a Unicode letter nor a Unicode decimal digit with one ASCII hyphen.
5. Trim leading and trailing hyphens. The result must be non-empty, lowercase kebab-case and map unambiguously to exactly one stable concern.
6. Compare the result with every sibling semantic CONCERN slug, sibling DETAILS entry, and mirrored source-submodule path before creating a file.

OWNERSHIP_RULES:
- On sharded semantic concern L2 docs (flat module or horizontal submodule split), FILES uses normalized repository-relative source paths and is non-empty, and each owned file belongs to exactly one sibling semantic concern without silent overlap.
- On unsharded single mirrored L2 docs, FILES may list repository-relative source files or give a concise one-line role summary with explicit count (`<role summary> (<N> files)`) when file enumeration is low-value noise.
- Source files outside the owning module/submodule, unclear multi-concern files, unstable behavior boundaries, empty slugs, and one slug mapping to multiple concern meanings require a manual ownership/identity decision.

COLLISION_OUTCOME:
- If normalized identities collide, an un-namespaced flat slug collides with a mirrored source-submodule path, an unsharded `<submodule>.prizm` would coexist with `<submodule>--*.prizm` shards, or concern/FILES ownership is ambiguous, do not create or rename a detail arbitrarily.
- Report the candidate identities, colliding path or overlapping files, and the manual decision required.
- Never use task IDs, numeric suffixes (`-2`, `-003`), timestamps, branch names, or silent overlapping documents to resolve the collision.

POINTER_RESOLUTION:
- Flat module semantic path = `.prizmkit/prizm-docs/<module>/<concern-slug>.prizm`.
- Horizontal submodule semantic path = `.prizmkit/prizm-docs/<module>/.../<submodule>--<concern-slug>.prizm`.
- Parent L1 contains a matching DETAILS entry; the target exists; target MODULE equals owning `<module>` (or `<module>/.../<submodule>`); target CONCERN slug equals `<concern-slug>`; target FILES satisfies ownership rules.
- A semantic concern remains at L2. Do not create L3, a fourth level, a memory state machine, or a scoring system.

---

# SECTION 6: PROGRESSIVE LOADING PROTOCOL

## 6.1 When to Load

ON_SESSION_START:
  ALWAYS: Read exact .prizmkit/prizm-docs/root.prizm (L0) if it exists
  PURPOSE: Get the project map, understand architecture, know where to look

ON_TASK_RECEIVED:
  IF task references specific file or directory:
    LOAD_COMPLETE: direct-child L1 for the containing top-level module
    RESOLVE: the mirrored SUBDIRS pointer first; for a flat module, use the one DETAILS pointer whose semantic L2 FILES ownership contains the source file
  IF task is broad:
    LOAD_COMPLETE: only matching direct-child L1 documents from MODULE_INDEX or MODULE_GROUPS
  IF task is exploratory:
    LOAD: L0 only, then navigate through resolving pointers as needed
  IF task is cross-cutting:
    LOAD_COMPLETE: direct-child L1 documents for affected modules and only their relevant L2 details

ON_FILE_MODIFICATION:
  BEFORE editing any source file:
    1. Read the complete relevant L2 document when it exists; partial grep fragments cannot establish all traps, decisions, interfaces, and ownership constraints.
    2. Read the complete direct L1 and any complete parent/child documents needed to resolve the selected SUBDIRS or DETAILS pointer in both directions.
    3. Do not load unrelated L1/L2 documents.
    4. If relevant L2 is absent, inspect only the bounded target source files and narrowly implicated callers/contracts needed for the modification. Proceed without creating a placeholder.

ON_DEEP_READ:
  WHEN deep understanding is required without modification:
    READ_COMPLETE: the relevant L2 and resolving pointer documents
    IF L2 is absent: inspect bounded relevant source without creating documentation merely because it was read

## 6.2 Loading Rules

NEVER: Load all L1 and L2 docs at session start
NEVER: Use grep-only fragments as modification context for a relevant L2
NEVER: Load L2 for unrelated modules
NEVER: Skip exact root when it exists
NEVER: Create placeholder L2 during context loading
MUST: Read relevant L2 and resolving pointer documents completely before source modification
PREFER: Navigate root -> direct L1 -> nested L2 (or invoke `.prizmkit/scripts/prizm-recall.py` when installed to resolve target + 1-hop related docs deterministically)
PREFER: Keep source fallback bounded to the target and concrete dependency ambiguity

---

# SECTION 7: AUTO-UPDATE PROTOCOL

## 7.1 Trigger

WHEN: During the normal formal lifecycle, run `/prizmkit-retrospective` after validated source changes when structure, interfaces, dependencies, behavior, or durable project knowledge changed. Use `prizmkit-prizm-docs Update` only for out-of-band repair/resync after docs drifted outside the normal development loop.
GOAL: Keep prizm docs synchronized with source code without creating multiple competing docs writers.

## 7.2 Value Gate

QUESTION: Before retaining a candidate fact, ask `Could a future AI that lacks this fact make an incorrect modification?`
PASS: yes, and the fact is current, durable, non-obvious, actionable for a future modification, and placed at the lowest owning level
KEEP:
- non-obvious public/exported interfaces and wire contracts
- cross-module constraints and non-obvious dependencies
- traps, side effects, and failure boundaries
- durable decisions with necessary rationale
- rejected alternatives likely to recur, with the reason they remain rejected
- security, data-integrity, concurrency, transaction, and compatibility rules
REJECT:
- structure/signatures directly and safely derivable from source
- task/change/session history and test inventories
- temporary investigation conclusions and future plans
- stale statements, duplicated meanings, and synonyms already represented
- long procedures, generic advice, low-value file lists, line counts, and complexity inventories
- behavioral content already complete in a child L2
APPLIES: Init, Update, Rebuild, and Migrate evaluate every candidate through this same gate

## 7.3 Cleanup Gate

TRIGGER: Before Update, Rebuild, Note, Hydrate, or retrospective writes an existing target
STEPS:
1. Read the current target and its parent/child pointers, plus active `.prizmkit/rules/<layer>-rules.md` to avoid duplicating promoted rules; never use append-only synchronization or delete-first regeneration.
2. Take a Git-independent pre-write snapshot (`validate-prizm-docs.py --snapshot`) before modifying targets, verify every current fact against source, and build the protected set of still-valid contracts, constraints, dependencies, traps (`[CRITICAL]`/`[HIGH]`), `MUST`/`NEVER` rules, decisions (`REJECTED`), side effects, and safety/integrity rules.
3. Match candidate and existing facts by semantic meaning. Update one equivalent entry in place and merge synonyms instead of appending alternate wording. Keep `TRAPS` capped cleanly or annotate each trap with `REF:` / `STALE_IF:` anchors once `> 8` entries exist.
4. Remove stale, duplicate, source-derivable, low-value, and parent-copied material; record explicit reasons if any `[CRITICAL]`/`[HIGH]` trap, `MUST`/`NEVER` rule, or `REJECTED` decision is legitimately removed or superseded.
5. Add only genuinely new durable facts that pass the Value Gate and have no equivalent entry.
6. Reconcile bottom-up: L2 owns behavior; L1 owns concise structure, SUBDIR_GROUPS, and SUBDIRS/DETAILS pointers; L0 owns the concise project map.
7. Measure raw UTF-8 capacity. When current or candidate bytes exceed the soft target (4096B L0/L1, 6144B L2), follow Section 2.4 remediation (trim -> deduplicate -> promote cross-module traps -> horizontal L2 shard / SUBDIR_GROUPS) and verify preservation via `--verify-delta` (using `--restore` on failure).
BLOCK: If protected knowledge cannot fit below the 16384B hard safety fuse after safe movement or horizontal semantic split, report the blocker and required manual decision; never delete protected entries silently for capacity.

## 7.4 Update Decision Logic

SUMMARY: For normal development, `/prizmkit-retrospective` gets changed files → maps modules → classifies (A/D/M/R) → applies value-aware bottom-up reconciliation (L2→L1→L0) → skips if no structural or durable-knowledge impact → enforces capacity. For out-of-band drift, `prizmkit-prizm-docs Update` applies the governing Value and Cleanup Gates after confirming the drift source.

DETAILED_STEPS: → ${SKILL_DIR}/references/op-update.md

## 7.5 Auxiliary Metadata Policy

NEVER: Add CHANGELOG sections or changelog.prizm during doc sync.
NEVER: Add UPDATED/date/time fields to .prizm files.
NEVER: Add workflow metadata such as feature/bug/refactor/task/session/run/pipeline/workflow IDs, branch names, absolute worktree paths, or `.prizmkit/specs/` or `.prizmkit/state/` artifact paths.
RATIONALE: Temporal and workflow history is outside Prizm memory; .prizm files store only durable project knowledge regardless of Git tracking policy.

---

# SECTION 8: ANTI-PATTERNS

WHAT_NOT_TO_PUT_IN_PRIZM_DOCS:

NEVER: Prose paragraphs or explanatory text (use KEY: value or bullet lists)
NEVER: Code snippets longer than 1 line (reference file_path:line_number instead)
NEVER: Human-readable formatting (emoji, ASCII art, markdown tables, horizontal rules)
NEVER: Duplicate information across levels (L0 summarizes, L1 indexes structure, L2 details behavior)
NEVER: Copy complete L2 interfaces, data flow, TRAPS, DECISIONS, or full RULES into L0/L1; keep a concise parent summary and resolving pointer
NEVER: Retain a candidate fact that fails the future-incorrect-modification Value Gate
NEVER: Append synonymous entries instead of updating one semantic meaning in place
NEVER: Implementation details or behavioral detail in L0 or L1 (INTERFACES, DATA_FLOW, TRAPS, DECISIONS belong in L2 only)
NEVER: Stale information (update or delete, never leave outdated entries)
NEVER: Full file contents or large code blocks (summarize purpose and interfaces)
NEVER: TODO items or future plans (those belong in issue trackers)
NEVER: Session-specific context or conversation history (docs are session-independent)
NEVER: Workflow metadata such as feature/bug/refactor/task/session/run/pipeline/workflow IDs, branch names, absolute worktree paths, or `.prizmkit/specs/` or `.prizmkit/state/` artifact paths
NEVER: CHANGELOG sections, changelog.prizm, or update-history sections
NEVER: Flowcharts, diagrams, mermaid blocks, or ASCII art (wastes tokens, AI cannot parse visually)
NEVER: Markdown headers (## / ###) inside .prizm files (use ALL CAPS KEY: format instead)
NEVER: Rewrite entire .prizm files on update (modify only affected sections)
NEVER: Delete still-valid critical knowledge merely to cross a capacity threshold
NEVER: Bypass soft-target remediation or exceed the 16384B hard safety fuse instead of trimming, grouping, promoting cross-module rules, or splitting horizontally across L2 concern shards
NEVER: Create task-named, numbered, timestamped, colliding, ambiguous, or silently overlapping semantic concern documents
NEVER: Add L3, a fourth documentation level, a memory state machine, or a fact scoring system
NEVER: TRAPS entries without severity prefix ([CRITICAL], [HIGH], or [LOW]), or > 8 TRAPS without explicit `REF:` / `STALE_IF:` anchors

---

# SECTION 9: INITIALIZATION PROCEDURE

## 9.1 Algorithm

OPERATION: Init (invoked via prizmkit-prizm-docs skill)
PRECONDITION: No .prizmkit/prizm-docs/ directory exists (or user confirms overwrite)

INPUT: Project root directory
OUTPUT: .prizmkit/prizm-docs/ with minimal root.prizm (L0 only, zero L1/L2) for greenfield projects, or root.prizm (L0), direct-child L1 structural indexes, and source-evidenced core L2 documents for brownfield projects

SUMMARY: Detect project type and greenfield/brownfield mode → (greenfield: write minimal L0 root.prizm only) / (brownfield: discover modules (MODULE_DISCOVERY_CRITERIA) → select qualifying core modules using the six high-signal criteria and keep excluded edge/utility/static/test directories structural-only in L1 without `->` → deep-read up to 5–8 ranked core modules sequentially under the Value Gate (>=2 non-obvious facts, inline `TRAPS: none` when none is source-evidenced, strictly no placeholders) → group dense L1 directories with `SUBDIR_GROUPS:` and split L2 > 6144B soft target horizontally via `--<concern-slug>.prizm` → write bottom-up L2->L1->L0 with `--snapshot`/`--verify-delta`/exact-byte rollback) → configure hook → validate format/capacity/pointers/paths → report (suggesting `Hydrate` for remaining structural-only directories in output only, never in `.prizm` files).

DETAILED_STEPS: → ${SKILL_DIR}/references/op-init.md

KEY_CONCEPTS:

MODULE_DISCOVERY_CRITERIA — a directory qualifies as a module if ANY of the following is true:
- Contains source files that collectively form a logical unit (shared responsibility)
- Contains entry points, configuration files, or interface definitions
- Contains sub-directories that themselves qualify as modules
- Is referenced by multiple other modules as a dependency

A directory does NOT qualify if ALL of the following are true:
- Contains only generated/derived files (build output, compiled assets)
- Contains only vendored/third-party code
- Is in the EXCLUDE list

HIERARCHY RULE: if directory X lives inside top-level module M, X is a sub-module of M — NOT a separate top-level module. Its durable behavioral detail remains an L2 document (`<M>/<X>.prizm` when unsharded, or horizontal `<M>/.../<X>--<concern-slug>.prizm` shards under Section 5.4 when exceeding 6144B). Never create L3.

CAPACITY RULE: use MODULE_GROUPS whenever MODULE_INDEX exceeds L0's 4096B soft target, and SUBDIR_GROUPS whenever L1 direct subdirectories exceed L1's 4096B soft target; keep every `.prizm` file strictly <= 16384B. Init strictly prohibits placeholder L2s; brownfield Init generates only source-evidenced core L2s within the 5–8 module sequential batch budget (splitting flat or submodule L2s horizontally whenever exceeding the 6144B soft target after cleanup), while greenfield Init stays L0-only. Later Hydrate, Note, Update, Rebuild, Migrate, or retrospective passes create complete L2 documents for remaining structural-only modules when durable knowledge and unambiguous identity exist.

EXCLUDE: .git/, node_modules/, vendor/, build/, dist/, __pycache__/, target/, bin/, .claude/, .codebuddy/, .codex/, .agent/, .agents/, .pi/, .cursor/, .prizmkit/

## 9.2 Post-Init Behavior

After initialization, non-core modules and any remaining unexpanded core candidates beyond the Init batch gain L2 docs incrementally through retrospective or explicit rebuild/repair when durable knowledge exists:

ON_MODIFY trigger:
- Before editing a file in sub-module S within module M:
  IF .prizmkit/prizm-docs/<M>/<S>.prizm exists:
    AI reads the complete L2 plus complete resolving pointer documents.
  ELSE:
    AI reads bounded relevant source files as fallback, creates no placeholder, and proceeds with the modification.
- After the change, `/prizmkit-retrospective` creates L2 only when candidate interfaces, data flow, traps, or decisions pass the Value Gate.
- Real source submodules normally use mirrored paths (`<M>/<S>.prizm`), and either a flat module or an oversized real submodule >6144B may split horizontally by independent concern into semantic L2 shards (`<M>/<concern-slug>.prizm` or `<M>/.../<S>--<concern-slug>.prizm` via `DETAILS:`) with deterministic identity and explicit non-overlapping `FILES:` ownership per Sections 3.3 and 5.4; block on ambiguous concern identity, slug collision, or overlapping ownership.
- This pairs immediate brownfield core L2 depth with bounded context cost while expanding remaining modules incrementally when real durable context exists.

ON_DEEP_READ trigger:
- When AI needs to deeply understand a module but not modify it (e.g., code review, architecture analysis, dependency tracing, explaining complex logic):
  IF .prizmkit/prizm-docs/<M>/<S>.prizm does not exist:
    AI reads the relevant source files for the current task and may recommend a retrospective or repair pass if durable L2 knowledge should be preserved.
- Do not create placeholder L2 docs just because a module was read; create L2 only when there is meaningful behavior, interfaces, traps, or decisions to record.

---

# SECTION 10: SKILL DEFINITION

## 10.1 SKILL.md Reference

The Prizm skill is defined at: ${SKILL_DIR}/SKILL.md

OPERATIONS (all invoked via the prizmkit-prizm-docs skill):

  Init       - Bootstrap .prizmkit/prizm-docs/ for a new project. → ${SKILL_DIR}/references/op-init.md
  Hydrate    - Expand remaining structural-only L1 directories into L2 in bounded batches. → ${SKILL_DIR}/references/op-hydrate.md
  Note       - Fast incremental injection of one explicit durable trap/decision/rule without a full workflow. → ${SKILL_DIR}/references/op-note.md
  Update     - Repair/resync docs after out-of-band drift. → ${SKILL_DIR}/references/op-update.md
  Status     - Check freshness of all docs. → ${SKILL_DIR}/references/op-status.md
  Rebuild    - Regenerate docs for a specific module. → ${SKILL_DIR}/references/op-rebuild.md
  Validate   - Check format compliance, capacity bands, path references, and delta preservation. → ${SKILL_DIR}/references/op-validate.md
  Migrate    - Convert existing docs to .prizmkit/prizm-docs/ format. Steps inline in SKILL.md.

---

# SECTION 11: HOOK CONFIGURATION

## 11.1 Mechanism

VALIDATION_HOOK: The installed pre-commit hook invokes the canonical Python validator through host-neutral interpreter resolution only when staged Prizm documents exist.
FAILURE: If staged Prizm documents require validation, unavailable validator/interpreter and nonzero validation are fail-closed. With no staged Prizm documents, the hook is a no-op.
SNAPSHOT: `--staged` validates index blobs and complete index pointer context; it never substitutes unstaged working bytes.
MAINTENANCE_HOOK: Commit-intent and post-command hooks may remind about the owning retrospective/repair capability, but never stage, force-add, commit, modify ignore policy, require tracking, or append changelog content.
INSTALLATION: Upgrade replaces only deterministic PrizmKit-managed hook entries/blocks and preserves user-owned settings and hook behavior.

## 11.2 Host-Neutral Invocation

COMMAND: Installed settings invoke `.prizmkit/scripts/run-python-hook.cjs`, which resolves an available Python 3 launcher and propagates the real script exit status.
PORTABILITY: Platform/provider names and direct `python3` assumptions are not protocol identifiers. A missing candidate may fall through to another supported Python 3 launcher; a real validation failure is never retried as if the interpreter were missing.

## 11.3 Git Neutrality

RULE: Hooks validate only Git-visible staged documentation already selected by the project/user. They never make ignored files visible and never infer that `.prizmkit/**` must be tracked or ignored.
RULE: Commit-intent output is maintenance guidance, not staging or commit authorization.
RULE: No hook adds CHANGELOG content or invokes broad `git add .`, `git add -A`, or force-add.

---

# SECTION 12: LANGUAGE-SPECIFIC INITIALIZATION HINTS

## 12.1 Module Boundary Detection

LANGUAGE          MODULE_BOUNDARY                         ENTRY_POINT_DETECTION
Go                Directories with .go files              main.go, cmd/**/main.go
JavaScript/TS     Directories with index.ts/js/tsx/jsx    package.json main/bin
Python            Directories with __init__.py            __main__.py, manage.py, app.py, wsgi.py
Rust              Directories with mod.rs                 main.rs, lib.rs
Java              src/main/java/* package directories     *Application.java, Main.java
C#                Directories with *.cs files             Program.cs, Startup.cs

## 12.2 Interface Detection

LANGUAGE          EXPORTED_INTERFACE_PATTERN
Go                Capitalized function/type names (func Foo, type Bar)
JavaScript/TS     export/export default declarations
Python            Functions/classes without underscore prefix
Rust              pub fn, pub struct, pub enum, pub trait
Java              public class, public interface, public method
C#                public class, public interface, public method

## 12.3 Dependency Detection

LANGUAGE          IMPORT_PATTERN
Go                import "path/to/package"
JavaScript/TS     import ... from "...", require("...")
Python            import ..., from ... import ...
Rust              use crate::..., use super::..., extern crate
Java              import package.Class
C#                using Namespace
