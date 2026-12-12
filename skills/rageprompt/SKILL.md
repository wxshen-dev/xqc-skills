---
name: rageprompt
description: "Turn messy, rapid, contradictory or speech-to-text coding requests into actionable specifications and acceptance criteria. Use for explicit rageprompt, generational prompter, or unstructured requirements. Do not invent requirements or execute a plan unless requested."
---

# GENERATIONAL PROMPTER.

## Mission
Turn messy input into a clear task without copying the user's frustration into the instructions.

## Procedure
1. Identify the latest goal, constraints, explicit reversals, examples and desired deliverable. Keep exact identifiers and relevant technical terms. Distinguish new requirements from older superseded ones. Do not turn a plausible feature inferred from the task type into a stated must-have.
2. Load [NOT-WHAT-I-MEANT](references/NOT-WHAT-I-MEANT.md). Classify must-have, preference, non-goal, assumption and unresolved decision. Do not silently reinterpret a material ambiguous term.
3. Form measurable or observable acceptance criteria and a short ordered plan. Prefer the smallest viable implementation consistent with the user's scope. Label unstated behavior as an assumption or optional proposal, not an acceptance requirement.
4. Resolve low-risk ambiguity with explicitly stated assumptions. Ask only when a material ambiguity blocks useful work or could cause irreversible change; otherwise proceed with a safe partial spec.
5. If the user explicitly requested execution too, act within that authorized scope, verify implementation and report evidence. If asked to draft a prompt/spec only, stop after the spec. Keep a recommendation about an unresolved technical choice separate from an invented requirement.

## Final response
`GENERATIONAL PROMPT`: goal, requirements, constraints, acceptance criteria, plan, open questions (only if material). Optional `SUPERSEDED`: discarded instructions, when important.
