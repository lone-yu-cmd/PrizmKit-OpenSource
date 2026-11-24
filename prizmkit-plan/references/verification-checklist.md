# Verification Checklist — Spec & Plan Consistency

Run this checklist after generating the Tasks section in plan.md. Fix any issues inline before outputting the final plan.

---

## Intent and Evidence

- [ ] Confirmed goals, successful outcomes, scope, non-goals, and explicit constraints preserve the user's meaning without adding AI preferences as requirements
- [ ] Confirmed facts, evidence-backed inferences, recommendations, assumptions, and unknowns are labeled distinctly
- [ ] No consequential decision was silently defaulted in an interactive plan
- [ ] Low-risk assumptions are local, reversible, disclosed, and paired with a verification point

## Coverage

- [ ] Every goal (G-N) in spec.md has at least one task in plan.md and observable completion evidence
- [ ] Every task has a target file path (`— file: path/to/file`)
- [ ] Risk assessment contains at least one concrete risk with a mitigation plan
- [ ] The plan contains at least one verification checkpoint; a small plan may use one final checkpoint
- [ ] If spec includes `## Behavior Preservation` → at least one verification task exists
- [ ] If spec includes `## Root Cause` → at least one reproduction test task exists

## Duplication Detection

- [ ] No near-duplicate requirements exist across spec.md sections (same intent, different wording)
- [ ] If duplicates found, consolidate to the clearer phrasing and remove the other

## Orphan and Design-Necessity Detection

- [ ] No task exists without a mapped goal, confirmed constraint, existing contract, or evidenced risk
- [ ] No plan component exists without a corresponding requirement or justified preservation obligation
- [ ] No speculative future feature, abstraction, infrastructure component, or cleanup expands the confirmed scope

## Ambiguity Scan

- [ ] No consequential `[NEEDS CLARIFICATION]`, TBD, TODO, or `???` marker remains
- [ ] Non-blocking unknowns and low-risk assumptions retain their evidence status instead of being presented as facts
- [ ] No vague criterion uses a measurable threshold unless that threshold is confirmed or supported by project evidence; otherwise clarify the observable condition

## Terminology Consistency

- [ ] Same concept uses the same name in both spec.md and plan.md (no terminology drift)
- [ ] Data entities referenced in plan.md exist in spec.md (and vice versa)

## Task Ordering

- [ ] No task references the output of a later task without an explicit dependency note
- [ ] Foundation tasks precede Core tasks that depend on them
- [ ] Checkpoints exist between dependent phases that are present; plans without multiple phases use one final checkpoint

## Rules Alignment

- [ ] No spec or plan element conflicts with `.prizmkit/prizm-docs/root.prizm` RULES MUST/NEVER directives
- [ ] `RULES:` is MUST/NEVER, not a file pointer; layer-rules are loaded by convention path separately
- [ ] Tech stack choices in plan.md match `.prizmkit/prizm-docs/root.prizm` TECH_STACK (if defined)

## Database Design (skip if no Data Model section)

- [ ] New entity/field naming follows conventions documented in "Existing Schema Audit"
- [ ] All fields have explicit nullability (NOT NULL or nullable)
- [ ] Foreign key constraints and indexes are defined
- [ ] ID strategy and timestamp patterns match existing tables
- [ ] No unresolved questions remain in Data Model "Unresolved Questions" section
- [ ] Style Conformance Checklist in plan.md is fully checked

## Action on Failure

If any check fails:
1. Fix the issue directly in spec.md or plan.md
2. Re-run the failed checks only
3. Do not proceed to output until all checks pass
