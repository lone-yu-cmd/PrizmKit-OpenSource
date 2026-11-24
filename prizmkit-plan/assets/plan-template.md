# Plan: [TITLE]

## Change Approach
- Active Rule Source: [project-layer-rules (<paths>) | framework-coding-baseline (<detected language/stack conventions>) | not-applicable]

[Description of the minimum-sufficient technical approach — how these changes integrate with the existing system]

## Decision Traceability
| Goal / Constraint / Existing Contract / Evidenced Risk | Design Response | Evidence Status and Rationale | Completion Evidence |
|---|---|---|---|
| [G-1 or constraint] | [Necessary design response] | [confirmed fact / inference / recommendation / assumption] | [Observable test or check] |

## Alternatives and Decision Rationale
<!-- Include only when materially different viable paths exist. Do not manufacture alternatives to fill this section. Delete when not applicable. -->
- Selected approach: [Complete meaning and why it fits the confirmed intent]
- Material alternatives: [Alternative + meaningful trade-off]
- Reconsider when: [Constraint or evidence change that would alter the decision]

## Component Design

### New Components
- [Component]: [Purpose]

### Modified Components
- [Component]: [What changes and why]

## Behavior Preservation Strategy
<!-- Include when the task modifies existing behavior. Delete if not applicable (e.g., greenfield feature). -->
<!-- Strategy: one of test-gate / snapshot / manual -->
<!-- test-gate: all tests must pass after each task -->
<!-- snapshot: before-after comparison of outputs -->
<!-- manual: reviewer verification at checkpoints -->
- Strategy: [test-gate / snapshot / manual]
- Baseline: [describe green test suite or snapshot state]

## Data Model
<!-- Include when changes involve database / data persistence. Delete if not applicable. -->
<!-- IMPORTANT: Read existing schema/model files BEFORE designing new tables -->

### Existing Schema Audit
<!-- List existing tables/models reviewed. Note observed conventions. -->
- Tables reviewed: [list tables examined]
- Naming convention: [snake_case/camelCase — document what existing schema uses]
- ID strategy: [UUID/auto-increment/CUID — match existing]
- Timestamp fields: [created_at/updated_at pattern — match existing]
- Soft delete: [yes/no, field name if applicable]
- Constraint patterns: [NOT NULL defaults, UNIQUE patterns, index conventions]

### Schema Changes
| Entity | Type | Fields | Constraints | Relationships | Migration Notes |
|--------|------|--------|-------------|---------------|-----------------|
| [name] | new/modify | [field: type, ...] | [NOT NULL, UNIQUE, INDEX, ...] | [FK → existing_table(id)] | [migration strategy] |

### Style Conformance Checklist
- [ ] Table/column naming matches existing conventions
- [ ] ID strategy consistent with existing tables
- [ ] Timestamp fields follow existing patterns
- [ ] Foreign key constraints and indexes defined
- [ ] Soft delete strategy matches existing pattern (if applicable)
- [ ] All fields have explicit nullability (NOT NULL or nullable)

### Unresolved Questions
<!-- NONE — all DB design questions must be resolved inline before proceeding to Tasks -->

## Interface Design
[API endpoints, request/response formats, module interfaces — include all details here]

## Integration Points
- [Service/Module]: [How integrated]

## Testing Strategy
- Unit: [Approach]
- Integration: [Approach]
- E2E: [Approach]

## Risk Assessment
<!-- Every formal plan keeps at least one concrete risk and mitigation. Use a truthful low-impact risk for small changes rather than filler. -->
| Risk | Impact | Mitigation |
|------|--------|------------|
| [Risk] | [H/M/L] | [Plan] |

## Deployment Considerations
<!-- Include when there is deployment impact (new services, infra, environment changes). Delete if not applicable. -->

### New Infrastructure Requirements
- [Component]: [Deployment target from config deploy_strategy] — [any special config needed]

### New Environment Variables
| Variable | Required | Description | Example |
|----------|----------|-------------|---------|
| [VAR_NAME] | yes/no | [Purpose] | [example value] |

### Deployment Impact
- [ ] No infrastructure changes needed (skip this section)
- [ ] New service/container required
- [ ] New environment variables added
- [ ] Database migration required in production
- [ ] CI/CD pipeline update needed

## Pre-Implementation Gates
- [ ] Intent fidelity: goals, success outcome, scope, and non-goals match the confirmed requirement
- [ ] Evidence honesty: facts, inferences, recommendations, assumptions, and unknowns remain distinct
- [ ] Spec coverage: all goals mapped to components and observable completion evidence
- [ ] Design necessity: every component/task maps to a goal, confirmed constraint, existing contract, or evidenced risk
- [ ] Minimum sufficiency: unsupported future work and unjustified abstractions are absent
- [ ] Data model reviewed — existing schema conventions documented and followed (if applicable)
- [ ] All `[NEEDS CLARIFICATION]` items resolved
- [ ] Testing approach agreed
- [ ] Behavior preservation strategy defined (if modifying existing behavior)
- [ ] Root cause is confirmed with evidence or explicitly retained as a bounded hypothesis/unknown with reproduction and investigation tasks (if fixing a defect)

## Tasks

### Strategy: [MVP-first | Incremental | Parallel]

### Phase: Setup
- [ ] [T-001] [Description] — file: [path]

### Phase: Foundation
- [ ] [T-010] [Description] — file: [path]

### Phase: Core
<!-- Organize by goals (G-1, G-2, ...) or by logical grouping appropriate to the task -->
- [ ] [T-100] [P] [G-1] [Task description] — file: [path]

### Phase: Polish
- [ ] [T-900] Final verification
- [ ] [T-901] Update required project/user-facing documentation <!-- Conditional; Prizm memory synchronization is Retrospective-owned, not an implementation task. -->

### Checkpoints
<!-- Every formal plan has at least one verification checkpoint. Keep only checkpoints for phases that actually exist; a small plan may use one final checkpoint. -->
- [ ] [CP-1] After Setup: project builds and tests pass
- [ ] [CP-2] After Foundation: base changes verified
- [ ] [CP-3] After each Core group: acceptance criteria pass
- [ ] [CP-FINAL] Final: planned acceptance and regression verification passes

## Independent Plan Review
<!-- Append this terminal audit record after the Main-Agent review and the optional independent-review attempt. -->
<!-- Appending this terminal record does not trigger another Reviewer response and does not add an implementation task. -->

- Capability Gate: <ENABLED | DOWNGRADED>
- Capability Basis: <platform-neutral structural evidence or unavailable>
- Downgrade Reason: <reason or none>
- Reviewer Responses: <0..2>
- Continuation Mode: <native | replacement | mixed | not-applicable>
- Reviewer Replacements: <0..1>
- Convergence: <no correction | all rejected | final-budget verification | local-review fallback | strict downgrade>
- Final State Independently Rechecked: <yes | no | not applicable>
- Unresolved Corrections: <none for PLAN_READY>

### Adjudication
<!-- Repeat for every proposed correction. Use `None.` when there were no corrections. -->
- Correction: <summary>
- Decision: <accepted | rejected | unresolved>
- Evidence: <evidence>
- Modification: <actual change or none>
