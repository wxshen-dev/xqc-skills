# NOT WHAT I MEANT

## Structured prompt template
- Goal: one sentence.
- Must have: behavior explicitly requested or strictly necessary for the stated goal; cite the input that supports it.
- Preferences: flexible quality or style choices.
- Non-goals: what not to build/change.
- Constraints: stack, paths, dependencies, permissions, budget.
- Acceptance criteria: tests or user-visible checks.
- Plan: ordered tasks and dependencies.
- Assumptions / open questions: separate facts from inferences; put useful but unstated features here, not under must-have.
- Superseded: old requirements explicitly replaced by newer ones.

When speech transcription is ambiguous (e.g. a proper noun or file path), preserve original wording and ask only if the distinction changes the outcome. Never turn a quote or example into a new requirement by accident. Keep an unresolved implementation choice separate from a requirement. If the user needs help choosing a technical solution, offer a separate decision analysis rather than silently deciding material trade-offs.
