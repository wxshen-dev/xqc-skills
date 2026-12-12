# Skill catalog

These are behavioral instructions for capable hosts, not new tool implementations. All v0.1 skills have a standard entrypoint and one on-demand supporting reference.

## MAKE NO MISTAKES.
- **ID:** `make-no-mistakes`
- **Purpose:** Verification and regression prevention
- **Activation:** Verify code changes against acceptance criteria with concrete evidence. Use for explicit make no mistakes requests, pre-release checks, bug fixes, or requests for rigorous verification. Do not activate for casual questions or automatically perform unrelated changes.
- **Entrypoint:** [SKILL.md](../skills/make-no-mistakes/SKILL.md)
- **Supporting reference:** [STOP-TELLING-ME-IT-WORKS.md](../skills/make-no-mistakes/references/STOP-TELLING-ME-IT-WORKS.md)

## SWARM IT.
- **ID:** `swarm-it`
- **Purpose:** Bounded multi-agent orchestration
- **Activation:** Decompose a sufficiently complex task into bounded parallel work with dependency-aware coordination. Use for explicit swarm it, multi-agent, or parallel execution requests. Fall back to sequential execution if native delegation is unavailable or the task is small.
- **Entrypoint:** [SKILL.md](../skills/swarm-it/SKILL.md)
- **Supporting reference:** [SWARM-IT-HARD.md](../skills/swarm-it/references/SWARM-IT-HARD.md)

## MEGA COOK.
- **ID:** `mega-cook`
- **Purpose:** Deep implementation and deliberate polish
- **Activation:** Improve a meaningful deliverable beyond a minimal implementation through scoped alternatives, measurable quality checks and iteration. Use when asked to mega cook, raise quality, polish a frontend, or deeply improve a solution. Do not broaden scope or overengineer.
- **Entrypoint:** [SKILL.md](../skills/mega-cook/SKILL.md)
- **Supporting reference:** [EFFORT-MAX.md](../skills/mega-cook/references/EFFORT-MAX.md)

## FIRE YOURSELF.
- **ID:** `fire-yourself`
- **Purpose:** Cross-agent handoff and continuity
- **Activation:** Prepare a safe, evidence-based handoff between coding agents, models or sessions. Use when the user asks to fire yourself, switch from Claude to Codex, resume later, or hand off work. Do not uninstall, kill, deploy, push, or transfer secrets.
- **Entrypoint:** [SKILL.md](../skills/fire-yourself/SKILL.md)
- **Supporting reference:** [DONT-TALK-TO-ME-TALK-TO-HIM.md](../skills/fire-yourself/references/DONT-TALK-TO-ME-TALK-TO-HIM.md)

## GENERATIONAL PROMPTER.
- **ID:** `rageprompt`
- **Purpose:** Requirement clarification and specification
- **Activation:** Turn messy, rapid, contradictory or speech-to-text coding requests into actionable specifications and acceptance criteria. Use for explicit rageprompt, generational prompter, or unstructured requirements. Do not invent requirements or execute a plan unless requested.
- **Entrypoint:** [SKILL.md](../skills/rageprompt/SKILL.md)
- **Supporting reference:** [NOT-WHAT-I-MEANT.md](../skills/rageprompt/references/NOT-WHAT-I-MEANT.md)

## SAVE THE OCEAN.
- **ID:** `save-the-ocean`
- **Purpose:** Resource-aware execution
- **Activation:** Control coding-agent resource use, concurrency, retries, and execution scope. Use when the user asks to conserve tokens, limit agent cost, avoid overengineering, or work on a modest computer. Never invent telemetry or guarantee a monetary cap without enforcement.
- **Entrypoint:** [SKILL.md](../skills/save-the-ocean/SKILL.md)
- **Supporting reference:** [CIVILIAN-COMPUTER.md](../skills/save-the-ocean/references/CIVILIAN-COMPUTER.md)

## SCOLD THEM.
- **ID:** `scold-them`
- **Purpose:** Skeptical review of actual work, default read-only
- **Activation:** Use for explicit scold them, second opinion, adversarial review or suspected shortcuts. Inspect evidence, challenge suspected findings, and rank confirmed defects. Never require a finding quota or claim independent review without independent tools.
- **Entrypoint:** [SKILL.md](../skills/scold-them/SKILL.md)
- **Supporting reference:** [I-WANT-YOU-TO-SCOLD-THEM.md](../skills/scold-them/references/I-WANT-YOU-TO-SCOLD-THEM.md)

## THIS IS WAY ABOVE MY PAYGRADE.
- **ID:** `above-my-paygrade`
- **Purpose:** Practical technical decisions with plain-language trade-offs
- **Activation:** Use when the user delegates technical choice or needs help understanding architectural alternatives. Inspect constraints, recommend the simplest viable approach, explain uncertainties, and preserve approval boundaries. Not a requirement parser or authorization to implement.
- **Entrypoint:** [SKILL.md](../skills/above-my-paygrade/SKILL.md)
- **Supporting reference:** [YOU-FIGURE-IT-OUT.md](../skills/above-my-paygrade/references/YOU-FIGURE-IT-OUT.md)

## Composition

Choose only relevant skills. User instructions and host authorization remain controlling. No recursive or automatic skill chaining. Use `rageprompt` to produce scope, `above-my-paygrade` for unresolved technical choices, `swarm-it` for independent tasks if warranted, `mega-cook` to improve deliverable quality, `scold-them` for skeptical defect discovery, and `make-no-mistakes` for final evidence-based verification. The review may be read-only and is not a substitute for verification. `save-the-ocean` limits work; `fire-yourself` prepares continuity when requested.
