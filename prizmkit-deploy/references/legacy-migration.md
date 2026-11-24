# Legacy Deployment Evidence Migration

Legacy artifacts are evidence, not authorization. Apply this reference when `.prizmkit/deploy/` contains the old `.prizmkit/deploy/deploy.json` sole record or earlier PrizmKit deployment artifacts before writing a v2 Profile record.

## Boundary

- Inventory only project-local deployment artifacts and do not follow a symlink outside the project.
- Preserve the old file and every uncertain legacy artifact; migration does not rename, truncate, overwrite, or delete them.
- Stop every legacy writer after inventory. Future PrizmKit state writes use `.prizmkit/deploy/profiles/<profile-id>.json` only.
- Convert only necessary non-sensitive facts corroborated by current project or target evidence.
- Secret values, hashes, raw logs, raw command output, and credential-bearing URLs never move into a v2 artifact.
- Existing project-native configuration and current target observations outrank legacy PrizmKit claims.

## Known Evidence

Treat these as possible inputs, not current formats:

- `.prizmkit/deploy/deploy.json` schema v1;
- `.prizmkit/deploy/deploy.config.json` or other old PrizmKit config;
- `.prizmkit/deploy/pending-input.json`;
- `.prizmkit/deploy/deploy.md`;
- `.prizmkit/deploy/deploy-history/*.json`;
- local Secret files under the legacy directory;
- copied target metadata, generated scripts, templates, recipes, or per-release/phase/target artifacts.

Do not execute a legacy command or continue a legacy filename pattern. Local Secret sources remain untouched; retain at most a Secret name, external source reference, and presence state when those facts can be obtained without displaying a value.

## Sole-Record Conversion

1. Parse the old `.prizmkit/deploy/deploy.json` strictly and preserve it unchanged on any malformed, unknown-version, duplicate-key, or sensitive-field finding.
2. Read its profile list and unique current.profile_id, then corroborate that Profile and target with current project/target evidence.
3. When current has one valid Profile identity and current/latest/recovery facts belong unambiguously to it, create one candidate `.prizmkit/deploy/profiles/<profile-id>.json` containing only:
   - Profile identity and current target fingerprint;
   - Secret references/presence without values;
   - verified current release/live/rollback facts;
   - one concise latest result and bounded history that fit v2;
   - minimal still-relevant recovery.
4. Do not create “already deployed” records for other legacy profile hints merely because they were listed in the old global record.
5. When current Profile identity is absent, duplicated, unsafe for the lowercase Profile filename contract, or conflicts with target evidence, do not guess. Preserve the old record and ask for one Profile/target decision only when deployment continuation needs it.
6. Name the complete v2 candidate `<profile.id>.json` and pass it through the single artifact validator, which loads the Profile schema and applies structural, semantic, and filename-identity checks before writing it. A deploy invocation authorizes this selected-Profile local state conversion; it never authorizes deletion of old evidence.

A schema-v1 `latest_result` may use BLOCKED or CANCELLED. Map it only when current evidence proves the semantic outcome:

- resumable human action → `WAITING_USER` with one pending action;
- non-resumable unsupported/stopped outcome → `FAILED` with a bounded reason;
- ambiguous result → omit conversion and preserve the old evidence.

Never convert an old successful result when its required target/release observations cannot be re-established.

## Other Legacy Inputs

- **Configuration:** copy only non-sensitive Profile/target/native-config/release-policy hints corroborated by current files. Old commands are discovery hints, not executable authority.
- **Pending input:** retain only a still-relevant non-sensitive action after target rediscovery; otherwise ask a fresh question.
- **Per-event history:** if needed, convert at most the newest 20 concise unambiguous summaries into the selected Profile record. Preserve every source event file.
- **Generated document/metadata:** use only a fact corroborated by current direct evidence.
- **Secret-bearing input:** preserve untouched; never import values.
- **Generated script/template/recipe:** preserve but never execute or regenerate as framework state.

## Conflict and Failure

Read-only discovery may continue when a legacy input is invalid. A conversion write does not continue when doing so would discard unknown meaning, associate evidence with the wrong Profile, or expose sensitive material.

After a timeout during candidate record creation, inspect whether that exact Profile record exists and validates before replay. Do not repeat a target deployment to repair local migration state.

When migration is not safely possible, leave all legacy evidence unchanged, report the exact non-sensitive conflict, and continue from current target observations whenever those observations establish a safe deployment action.

## After Migration

Read and write only the selected `.prizmkit/deploy/profiles/<profile-id>.json` for current PrizmKit state. The optional `prizmkit.deploy.json` declaration may be migrated separately only when the user asks to modify that version-controlled project file.

Legacy files remain read-only until the user explicitly chooses exact local cleanup. Removing legacy evidence or a Profile record never decommissions target resources.
