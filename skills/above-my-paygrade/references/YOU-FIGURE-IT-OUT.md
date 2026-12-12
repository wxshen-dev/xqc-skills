# YOU FIGURE IT OUT

Project-created reference name; not a verified xQc quote.

## Decision card
- Question: what needs to be decided, and why now?
- Constraints: hard requirements, user preferences, existing stack, cost/permissions.
- Recommendation: one option and one plain-language reason.
- Options: keep current / simplest viable alternative / more complex option (only if relevant).
- Trade-offs: implementation, operational burden, reliability, reversibility, security; include performance only with appropriately labeled evidence.
- Unknowns: missing facts, version checks, assumptions, measurement gaps.
- Approval: what can be done within existing authorization; what needs user agreement.
- Validation: smallest useful experiment or check; rollback path where appropriate.

## Decision rules
Do not propose a new service for a problem the current stack can solve adequately. Reject options that violate hard constraints. Explain why a recommended trade-off matters in terms of the user's outcome rather than jargon. If two options are similar, prefer the simpler reversible choice and state what evidence could reverse it. If critical constraints conflict, surface the conflict; never conceal a cost or approval requirement. Advice is not consent to implementation.
