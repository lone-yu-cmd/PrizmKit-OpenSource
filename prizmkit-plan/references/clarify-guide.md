# Clarification Phase — Execution Guide

Invoked automatically during `/prizmkit-plan` Phase 1 (specify) when `[NEEDS CLARIFICATION]` markers exist, or during Phase 2 (design) when data model ambiguities arise.

---

## Question Strategy

Classify each uncertainty before asking:

- **Consequential ambiguity** — different answers materially change the goal, external behavior, scope, compatibility, safety, cost, data, or an irreversible decision. Ask the user and keep `[NEEDS CLARIFICATION]` until resolved.
- **Evidence-resolvable uncertainty** — project docs, source, schemas, or existing contracts determine the answer. Inspect the bounded evidence and record the confirmed fact instead of asking.
- **Low-risk assumption** — the choice is local, reversible, and does not alter user-visible intent. Record the assumption and its verification point; let the user override it without blocking progress.

For each question or tightly related batch:
1. Cite the exact location in `spec.md` (for example, "§Goals G-1" or "§Scope").
2. State what is ambiguous, which outcomes differ, and why the decision is consequential.
3. Provide an explicitly labeled **recommendation** with rationale when evidence supports one; it remains a recommendation until the user confirms it.
4. Group questions that share one decision context. Ask sequentially only when one answer changes which later question is relevant.

Prioritize by consequence and reversibility, not by a universal domain order. Data integrity, safety, public contracts, and destructive migrations are commonly high impact; a data-model, UX, performance, or integration detail is consequential only when its alternatives materially change the requirement.

## Update Discipline

After each answer or related answer batch:
- Update `spec.md` with the complete selected meaning, not an answer token or conversation reference.
- Remove only the resolved `[NEEDS CLARIFICATION]` marker.
- Reclassify newly exposed uncertainty as consequential, evidence-resolvable, or a low-risk assumption.

## Convergence Policy

Use no arbitrary target number of questions. Clarification converges when:
- no consequential `[NEEDS CLARIFICATION]` marker remains;
- confirmed facts, recommendations, assumptions, and unknowns are not conflated;
- unresolved low-risk assumptions are explicit and have a verification point; and
- the acceptance criteria let a fresh implementation session determine completion.

Do not keep questioning merely to reach subjective "full confidence" or specify low-level implementation choices that the plan can safely leave to implementation. If a user answer creates a new consequential conflict, surface that conflict and ask; otherwise preserve the uncertainty with its correct evidence status.

## Early Termination

If the user says "done", "stop", or "enough" — end immediately and output a summary of:
- What was resolved
- What remains unclear (list any open `[NEEDS CLARIFICATION]` items)

## Example Exchange

**Question:**
> §Goals G-1 says "User can upload files" but doesn't specify file types or size limits.
>
> **Recommended:** Accept JPEG, PNG, PDF up to 10MB — covers common use cases without straining storage.
>
> Do you agree, or different constraints?

**User:** "Also allow SVG, make it 25MB"

**Action:** Update spec.md §Goals G-1 → `File upload: JPEG, PNG, PDF, SVG. Max 25MB per file.` Remove marker.

**Follow-up question triggered by answer:**
> SVGs can contain embedded scripts (XSS risk). Should uploaded SVGs be sanitized (strip `<script>` + event handlers), or restricted to trusted users only?
>
> **Recommended:** Sanitize all SVG uploads — allows all users to upload safely.

## Guidelines

- Stay at WHAT/WHY level — no implementation details (HOW) in spec.
- If an answer contradicts an existing requirement, surface the conflict and ask which takes precedence.
- Do not present a project default or general best practice as confirmed user intent.
- If the user seems fatigued, summarize the remaining consequential decisions and offer to continue now or save them as explicit blockers; do not silently default them.
