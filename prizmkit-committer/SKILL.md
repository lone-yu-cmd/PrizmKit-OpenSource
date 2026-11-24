---
name: "prizmkit-committer"
description: "Validate readiness evidence and the complete Git-visible workspace for one final change, creating a single verified local Conventional Commit or preparing an explicit runtime commit request without pushing. Use whenever a caller supplies verified change evidence for formal local committing, asks to commit validated PrizmKit work, or requests explicit runtime commit preparation—returning COMMITTED, COMMIT_REQUEST_READY, or COMMIT_BLOCKED. Do not use for remote git push, pull requests, branch merges, or application deployment (use prizmkit-deploy), and do not trigger on ambiguous 'ship it' requests without clarifying commit versus deploy."
---

# PrizmKit Committer

`/prizmkit-committer` handles one caller-supplied final workspace through one commit operation:

- direct/default invocation or `operation=interactive-commit`: inspect the complete Git-visible workspace, report the validated candidate, then stage, commit, and verify it locally without asking for another confirmation;
- explicit `operation=prepare-runtime-commit`: validate the complete Git-visible workspace and write a pathless Runtime request without staging or committing.

Remote publication is outside this Skill.

## Input

| Parameter | Required | Description |
|---|---|---|
| `artifact_dir` | Yes | Exact caller-supplied artifact root for this commit stage. |
| `operation` | No | Defaults to direct local commit. `interactive-commit` is the compatible explicit name for that behavior; `prepare-runtime-commit` must be supplied explicitly for request-only preparation. |
| `evidence_paths` | Yes | Exact caller-supplied artifacts that establish final Review/Test/Retrospective readiness. |
| `causal_bookkeeping_path` | Direct-commit conditional | The one exact caller-owned coordinator state whose truthful finalization must follow this commit. It cannot exclude ordinary content. |
| `request_path` | Preparation only | Must equal `{artifact_dir}/runtime-commit-request.json`. |

There is no caller-supplied commit-path manifest, support-path admission record, or ownership classification. Do not discover another artifact root or choose preparation mode from provider, platform, prompt style, tracking policy, checkout cleanliness, or human availability. Reject any non-empty `operation` value other than `interactive-commit` or `prepare-runtime-commit`. Only explicit `operation=prepare-runtime-commit` selects request-only preparation; an omitted operation or `operation=interactive-commit` uses direct local commit.

## Stage Boundary

This Skill owns only final-workspace inspection and its selected commit operation. It does not invoke another Skill or repair incorrect content. Each invocation creates at most one local commit and never amends, resets, merges, pushes, opens a pull request, deploys, or publishes.

In preparation mode it must not stage, unstage, or commit. It may write only the exact Runtime request after validation succeeds.

## Complete Git-Visible Workspace

The candidate commit is the complete current Git-visible workspace:

- staged and unstaged tracked changes;
- added, modified, deleted, renamed, and copied paths;
- non-ignored untracked files.

Ignored files remain naturally absent, stay local, do not block, and are never force-added. Git visibility is independent of path provenance: product, test, documentation, `.prizmkit`, generated, instruction, lock, host-support, or previously existing content receives no namespace-based admission or exclusion. A non-clean starting checkout is acceptable when the combined final workspace is correct and fully validated.

The only non-final Git-visible content that may remain outside a commit snapshot is exact active coordinator/Runtime bookkeeping whose final mutation cannot truthfully precede the commit: one validated caller-supplied direct-commit coordinator-state path, or the automated request/checkpoint and post-commit receipt. This is a causal operation boundary, not a directory allowlist, denylist, or general exclusion mechanism.

## Step 1: Validate Evidence and the Complete Final Workspace

1. Resolve `artifact_dir`, every `evidence_paths` entry, the optional direct-commit `causal_bookkeeping_path`, and preparation `request_path` exactly as supplied. Reject any causal path not proven to be the active caller-owned coordinator state finalized after this operation.
2. Reject missing, unreadable, stale, contradictory, blocked, or explicitly non-passing readiness evidence.
3. Inventory staged, unstaged, untracked, deleted, renamed, and copied Git-visible files with bounded Git status and diff commands. Do not discover ignored files. Identify only the exact active causal bookkeeping path for the selected operation; every other visible path remains a candidate.
4. Inspect every candidate path and its relevant diff/content. Correct pre-existing or requirement-adjacent changes may be included even when they were not created in the current implementation session.
5. Require behavior-affecting content to be covered by the supplied final Code Review and Test authority. If production behavior changed after authoritative Review/Test, block with the exact stale-evidence reason so the caller can re-enter those stages.
6. Reject unresolved merge state, known incorrect or incoherent changes, unreadable or unverifiable final content, real environment files, credentials, Secrets, private keys/certificates, dangerous local settings, and other sensitive material. Safety checks apply globally without namespace exceptions.
7. When `.prizmkit/prizm-docs/root.prizm` and `.prizmkit/scripts/validate-prizm-docs.py` exist in the workspace, run the validator (`--all`) Git-neutrally regardless of whether `.prizmkit/` is tracked or ignored, blocking on any nonzero format, pointer, or hard-fuse failure; if non-`.prizmkit/` behavior or contract files changed cleanly with no updated Prizm docs and no retrospective evidence note supplied, include an informational readiness note without performing retrospective work here.
8. Confirm no requested final output remains to be generated and that at least one commit candidate exists.
9. Never force-add, change or interpret ignore policy, or reject a valid candidate merely because it is unrelated to the original requirement or came from a dirty checkout.

The caller decides which readiness evidence is required and how the returned stage result is routed. This Skill validates supplied evidence and current content but does not infer a larger lifecycle.

## Step 2: Build the Commit Message

Generate one concise single-line Conventional Commit message describing the combined final workspace:

```text
<type>(<scope>): <description>
```

A heterogeneous but coherent workspace may use the narrowest truthful shared scope and description. If no truthful single commit description exists, block as incoherent content rather than silently omit files.

## Step 3A: Direct Local Commit

For a default/direct invocation or `operation=interactive-commit`:

1. Report the complete Git-visible candidate set, the exact validated causal bookkeeping path retained locally when visible, change summary, diff statistics, sensitive-content result, proposed message, and that every candidate will be committed while ignored files stay local. This is an informational report, not a confirmation gate.
2. Immediately before Git mutation, repeat the bounded whole-workspace status, evidence-freshness, merge-state, and sensitive-content checks. If the workspace changed, rebuild the candidate and message and validate again; block when coherence or safety cannot be re-established. Never ask the user merely to continue the validated commit.
3. Stage the complete workspace with ordinary `git add -A -- .` semantics, then reset only the validated `causal_bookkeeping_path` in the index to `HEAD` when it is Git-visible. Never force-add ignored content or accept any other exclusion.
4. Verify that the staged paths equal the latest validated candidate set, no non-ignored unstaged/untracked candidate remains outside the exact causal state, no incidental path appeared, and the staged snapshot still passes global sensitive-content checks.
5. Create the local commit and verify its hash, single parent, message, committed path set, and remaining Git-visible workspace against the validated snapshot.
6. Return `COMMITTED`, commit hash/message, committed paths, and any remaining ignored or causal bookkeeping content that is intentionally local.

## Step 3B: Runtime Commit Request

For `operation=prepare-runtime-commit`:

1. Require `request_path={artifact_dir}/runtime-commit-request.json`.
2. Read the current full `HEAD` as `base_head`.
3. Write this JSON atomically without Git mutation:

```json
{
  "schema_version": 2,
  "artifact_dir": ".prizmkit/specs/example",
  "base_head": "<full current HEAD hash>",
  "commit_message": "feat(scope): concise description"
}
```

4. Verify:
   - `artifact_dir` equals the supplied artifact root;
   - `base_head` equals current `HEAD`;
   - `commit_message` is one non-empty line;
   - the request has no path manifest or caller-owned commit receipt;
   - the complete current Git-visible workspace passed Step 1;
   - the exact request and workflow checkpoint are treated only as causal Runtime bookkeeping when Git-visible.
5. Return `COMMIT_REQUEST_READY`, request path, message, and explicit confirmation that no Git staging or commit mutation occurred.
6. Stop.

Schema version 1 path-manifest requests are not silently reinterpreted as workspace authorization.

## Output

Direct/default and `interactive-commit` operations return exactly one of:

```text
COMMITTED | COMMIT_BLOCKED
```

Preparation operation returns exactly one of:

```text
COMMIT_REQUEST_READY | COMMIT_BLOCKED
```

Every blocked result includes concrete missing evidence, unsafe or incorrect content, stale authority, or validation errors. Return only the listed commit-operation outputs.
