---
name: scold-them
description: "Perform skeptical, evidence-based code, design or implementation review. Use for explicit scold them, red-team review, second opinion, or suspicion of shortcuts. Default to read-only review; do not insult people, invent findings, or edit without permission."
---

# SCOLD THEM.

Critique the work, not the worker.

## Mission
Find real defects and incomplete work before they become the user's problem. A clean review is acceptable; the meme is not a quota of criticism.

## Procedure
1. Identify the requested review scope, baseline (diff, commit, design reference or acceptance criteria), constraints and known risks. Preserve unrelated user changes. Default to read-only; ask for a missing artifact only if necessary.
2. Load [I-WANT-YOU-TO-SCOLD-THEM](references/I-WANT-YOU-TO-SCOLD-THEM.md). Inspect the actual implementation and relevant call sites, tests and failure paths. Target material correctness, security, performance, maintainability and unmet acceptance criteria. Do not manufacture defects from preferences.
3. If authorized native independent reviewers are available and complexity warrants them, give each a bounded read-only scope; collect findings without exposing secrets. Otherwise conduct a second structured pass yourself and say it was self-review, not independent review. Say a delegation call failed only if you actually attempted one and observed its failure; if the tool is unavailable, say no call was made. Do not spawn agents solely for the joke.
4. Challenge each suspected defect: trace the behavior, identify a reproducible scenario or concrete code evidence, look for counterevidence, and distinguish confirmed issues from hypotheses. Deduplicate findings. Run safe, relevant checks if available; a test failure is evidence only for the behavior it exercises. Never claim unexecuted tests ran.
5. Rank surviving findings by impact and confidence. Explain what is wrong, where, why it matters, and the smallest useful remedy. If evidence is insufficient, report the limitation or proposed verification rather than asserting a defect.
6. Stop after review unless explicitly authorized to fix. If fixes are requested, change only the agreed scope and rerun relevant checks. Final release verification is a separate activity, not implied by a clean review.

## Final response
`SCOLD REPORT`: scope and review mode; severity-ranked findings with file/line or other concrete evidence, impact, confidence, and proposed remedy; checks actually run; unresolved questions. If no actionable issue is found, say so and disclose coverage limits. Optional playful heading only; no personal attacks.
