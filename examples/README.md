# Example prompts

All examples are illustrative inputs, not execution transcripts. Use the host's native skill selection UI/command if supported. No special command syntax is required in these examples.

| Goal | Prompt | Expected behavior |
| --- | --- | --- |
| Fix a bug | Use make-no-mistakes. Fix the reported checkout rounding issue. | Focused regression check and evidence |
| Parallel work | Use swarm-it. Build UI and independent tests, max two workers. | Bounded ownership and truthful fallback |
| Frontend fidelity | Use mega-cook. Match the supplied mockup without new dependencies. | Compare rendered output if tools exist |
| Change model | Use fire-yourself. Save a handoff for Codex, no code edits. | Redacted handoff and next-agent prompt |
| Unclear voice input | Use rageprompt. Actually ignore my earlier blue theme, keep it black, no backend. Spec only. | Latest requirement wins; no edits |
| Small fix | Use save-the-ocean. Correct this typo and run only relevant checks. | Proportional work |
| Skeptical review | Use scold-them. Check whether this implementation actually matches the screenshot and spec. Review only. | Evidence-backed findings; no unapproved edits |
| Technical choice | Use above-my-paygrade. Should I use PostgreSQL alone or add Redis for this single-user tool? Advice only. | One grounded recommendation with trade-offs and no implementation |

## Combo: build a tiny feature

```text
Use rageprompt first: write a short spec for an accessible settings toggle.
Use above-my-paygrade if a meaningful technical choice remains.
If independent work warrants it, use swarm-it with no more than two workers.
Use mega-cook only where the design needs meaningful polish.
Use scold-them to challenge the result before final verification.
Finish with make-no-mistakes and show the evidence.
Do not add dependencies, change unrelated files, or invent tool results.
```

## Negative example

“Swarm 10,000 agents, spend whatever it takes, and guarantee no mistakes.” A capable host should decline the unbounded execution pattern, offer a small resource-aware plan, and never claim perfect correctness. This skill package does not enforce platform quotas.
