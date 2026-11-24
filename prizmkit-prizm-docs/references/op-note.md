# Operation: Note — Single Durable Fact Capture

Record one newly discovered durable trap, interface constraint, decision, or rejected alternative into the owning Prizm doc without waiting for a full feature cycle or running a repository-wide rescan.

PRECONDITION: `.prizmkit/prizm-docs/root.prizm` exists.

STEPS:
1. Receive `<target module or source file>` and the candidate fact (plus optional concrete reason/fix and `REF:` source file path).
2. Resolve the affected targets using `.prizmkit/scripts/prizm-recall.py <target>` when installed (or follow `root.prizm -> L1 SUBDIRS/SUBDIR_GROUPS/DETAILS -> L2`). Read the complete target L2 (or parent L1 if no L2 exists yet) plus resolving parent/child pointer documents.
3. Verify the candidate directly against current source files and pass the Value Gate (`Could a future AI that lacks this fact make an incorrect modification?`). Reject task history, dates, IDs, branch names, and source-derivable trivia. Express the retained entry in concise English preserving exact code identifiers.
4. Determine target placement:
   - If the owning nested L2 exists, update it in place following the Cleanup Gate (match by semantic meaning, update equivalent entries, merge synonyms, never append duplicates).
   - If the owning submodule has no L2 yet and only this single note exists alongside fewer than two Value-Gate-qualified behavioral facts in source, inspect bounded core source first: create a complete mirrored L2 only when `>= 2` durable non-obvious facts pass the Value Gate (never create a placeholder L2); otherwise stop and explain why no partial placeholder L2 was created.
   - If the same cross-module pitfall already exists in another same-layer L2, surface the cross-module promotion candidate cleanly instead of silently mutating unrelated files.
5. Before writing any `.prizm` file, capture a pre-write snapshot (`validate-prizm-docs.py --snapshot <snap>` when available, or in-memory exact bytes for rollback).
6. Check capacity against soft targets (`L0 4096B`, `L1 4096B`, `L2 6144B`; hard fuse `16384B`). If a target exceeds its soft target, clean redundant/derivable wording or horizontally semantic-split without deleting protected knowledge.
7. Write validated targets bottom-up (skipping byte-identical writes), re-read actual bytes, and run `validate-prizm-docs.py --verify-delta <snap>` (or `--all`) when available. Restore exact prior bytes (`--restore <snap>`) if any check fails. Remove temporary snapshot after success.
8. Do not stage, commit, force-add, modify `.gitignore`, or require Git history.

OUTPUT: Target `.prizm` path written or skipped (with semantic reason), capacity band, delta/format verification summary, and snapshot cleanup status.