# Review Report Lifecycle Template

`{artifact_dir}/review-report.md` is the only required persisted review artifact.

## Execution Start

Every `/prizmkit-code-review` execution replaces any prior report with:

```markdown
# Review Report

## Status: IN_PROGRESS
```

Within that execution, append sections only. Never edit or replace an earlier progress section.

## Progress Sections

### Review Scope

Append once after complete workspace inventory and before the first review round:

```markdown
## Review Scope

- Git-Visible Paths:
  - <exact staged, unstaged, deleted, renamed, copied, or non-ignored untracked path or None.>
- Active Rule Source: <project-layer-rules (<paths>) | framework-coding-baseline (<detected language/stack conventions>) | not-applicable>  # included when supplied
```

Every Git-visible path is review scope regardless of provenance. Ignored paths remain absent rather than becoming exclusions.

### Main-Agent Review Round

```markdown
## Main Review Round <N>

- Status: COMPLETED
- Findings: <count>
- Accepted: <count>
- Rejected: <count>
- Unresolved: <count>
- Next: <next action>
- Finding: [<accepted|rejected|unresolved>] <target> — <problem> (Evidence: <evidence>)  # optional per-finding record when findings > 0
```

### Repair Verification

```markdown
## Repair Verification

- Fixed Findings: <count>
- Verification: <evidence summary>
- Next: <next action>
```

### Independent Review Round

```markdown
## Independent Review Round <N>

- Capability Gate: ENABLED
- Capability Basis: <platform-neutral structural evidence>
- Continuation Mode: <native | replacement>
- Reviewer Replacements: <0..1>
- Result: <NO_CORRECTION_NEEDED | CORRECTION_NEEDED | REVIEW_BLOCKED>
- Corrections: <count>
- Accepted: <count>
- Rejected: <count>
- Unresolved: <count>
- Next: <next action>
```

### Independent Adjudication

```markdown
## Independent Adjudication

- Correction: <summary>
- Decision: <accepted | rejected | unresolved>
- Evidence: <evidence>
- Modification: <actual change or none>
```

Repeat this section once per proposed correction.

### Independent Review Downgrade

```markdown
## Independent Review Downgrade

- Reason: <missing capability, creation failure, or unavailable compliant continuation/replacement>
- Capability Basis: <platform-neutral structural evidence or unavailable>
- Continuation Mode: <native | replacement | mixed | not-applicable>
- Reviewer Replacements: <0..1>
- Fallback: <completed Main-Agent review or Main-Agent re-review of repair>
- Final State Independently Rechecked: <yes | no | not applicable>
```

Use this section for strict downgrade, including final-budget handling when the final allowed response causes a repair that cannot receive another independent response.

### Final Verification

```markdown
## Final Verification

- Status: <COMPLETED|FAILED>
- Evidence: <evidence summary>
```

## Final Result

Exactly one Final Result terminates a completed execution and updates the top status header from `## Status: IN_PROGRESS` to `## Status: COMPLETED (<PASS | NEEDS_FIXES>)` matching the final verdict without modifying earlier progress sections:

```markdown
## Final Result

- Verdict: <PASS | NEEDS_FIXES>
- Main Review Rounds: <count>
- Accepted Findings: <count>
- Fixed Findings: <count>
- Rejected Findings: <count>
- Unresolved Findings: <count>
- Summary: <concise conclusion>
```

## Rules

- Start of a new execution removes stale progress and terminal results from prior executions.
- A phase appends its result before the next phase starts.
- Main-Agent round numbers are from `1` through `10`; independent Reviewer response numbers are from `1` through `5`.
- Independent Reviewer results are `NO_CORRECTION_NEEDED`, `CORRECTION_NEEDED`, or `REVIEW_BLOCKED`; they never replace the terminal review verdict.
- For an independent round, `accepted + rejected + unresolved = corrections`; `NO_CORRECTION_NEEDED` requires zero corrections.
- Finding counts satisfy `accepted + rejected + unresolved = findings`.
- `PASS` requires every accepted finding fixed and zero unresolved findings.
- `NEEDS_FIXES` requires at least one unfixed accepted or unresolved finding.
- An IN_PROGRESS report without Final Result is incomplete.
- Generic or incidental verdict text outside the last Final Result does not prove completion.
- Do not append any section after Final Result.
- Do not create a separate review-state JSON file; `review-report.md` is the complete stage artifact.

## Renderer Stdin JSON Payloads

`scripts/render_review_report.py append <report>` reads stdin JSON as either a single event object or a non-empty JSON array `[...]` of event objects (validated atomically before appending; invalid items or duplicate `independent-review-round` response numbers abort without partial writes).

- `scope-classification`: `{"event": "scope-classification", "in_scope_paths": ["path/a", ...], "active_rule_source": "project-layer-rules (...) | framework-coding-baseline (...) | not-applicable"}` (`in_scope_paths` array may be empty `[]`; `active_rule_source` is optional for backward compatibility and, when provided, must be a non-empty string)
- `main-review-round`: `{"event": "main-review-round", "round": 1..10, "findings": n, "accepted": a, "rejected": r, "unresolved": u, "next": "...", "items": [{"target": "...", "decision": "accepted|rejected|unresolved", "problem": "...", "evidence": "..."}]}` (`accepted + rejected + unresolved == findings`; `items` is optional but recommended whenever `findings > 0`)
- `repair-verification`: `{"event": "repair-verification", "fixed_findings": n, "verification": "...", "next": "..."}`
- `independent-review-round`: `{"event": "independent-review-round", "response": 1..5, "capability_basis": "...", "continuation_mode": "native|replacement", "reviewer_replacements": 0..1, "result": "NO_CORRECTION_NEEDED|CORRECTION_NEEDED|REVIEW_BLOCKED", "corrections": c, "accepted": a, "rejected": r, "unresolved": u, "next": "..."}`
- `independent-adjudication`: `{"event": "independent-adjudication", "correction": "...", "decision": "accepted|rejected|unresolved", "evidence": "...", "modification": "..."}`
- `independent-review-downgrade`: `{"event": "independent-review-downgrade", "reason": "...", "capability_basis": "...", "continuation_mode": "native|replacement|mixed|not-applicable", "reviewer_replacements": 0..1, "fallback": "...", "final_state_independently_rechecked": "yes|no|not applicable"}`
- `final-verification`: `{"event": "final-verification", "status": "COMPLETED|FAILED", "evidence": "..."}`

`scripts/render_review_report.py finalize <report>` reads stdin JSON:
- `{"verdict": "PASS|NEEDS_FIXES", "main_review_rounds": 0..10, "accepted_findings": a, "fixed_findings": f, "rejected_findings": r, "unresolved_findings": u, "summary": "..."}` (`PASS` requires `unresolved_findings == 0`, `fixed_findings == accepted_findings`, and that the latest `Final Verification` status is not `FAILED`)
