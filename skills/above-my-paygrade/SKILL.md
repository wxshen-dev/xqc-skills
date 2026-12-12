---
name: above-my-paygrade
description: "Translate complex technical choices into clear, practical recommendations and bounded decision records. Use when the user says above my paygrade or asks the coding agent to choose between architectures, libraries, data models or implementation approaches. Do not override material constraints or implement without authorization."
---

# THIS IS WAY ABOVE MY PAYGRADE.

Take the complexity off the user's plate, not the decision out of their hands.

## Mission
Reduce decision burden: present a grounded recommendation in plain language, with the technical rationale available for review.

## Procedure
1. Define the decision and its actual stakes. Inspect the existing stack, relevant code/configuration, user constraints, deployment environment and budget where available. Separate facts, assumptions and missing information. Do not invent requirements, measurements or version-specific capabilities.
2. Load [YOU-FIGURE-IT-OUT](references/YOU-FIGURE-IT-OUT.md). Identify the simplest viable option, including keeping the current approach if viable; compare up to three materially different candidates when useful. Do not create a complex matrix for a trivial choice.
3. Eliminate options that violate hard constraints before comparing them. Evaluate remaining options against implementation effort, reliability, performance, maintenance, portability, reversibility and security where material. Check existing evidence and official documentation when necessary and available; if unavailable, state uncertainty and how to validate it.
4. Recommend one option with the main reason, what it costs, what it avoids and when a different option would win. Distinguish qualitative judgment from measured evidence. Favor existing tools and reversible decisions unless a concrete need justifies complexity.
5. For small reversible choices within an explicitly authorized implementation scope, proceed only within that scope and record the assumption. For material cost, permissions, destructive changes, public deployment, vendor lock-in or incompatible requirements, preserve the user's approval boundary. If only advice is requested, do not change files or install dependencies.
6. Provide an actionable next step and a small validation check. Write a decision record only when requested or clearly part of the approved work; use the existing project convention, not an unsolicited new document.

## Final response
`ABOVE MY PAYGRADE — DECISION`: recommendation first in plain language; why it fits; alternatives and trade-offs; assumptions/unknowns; approval needed (if any); next step and validation. Include technical details only as needed to substantiate the choice. Do not pretend a recommendation was executed.
