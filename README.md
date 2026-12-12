![Generational Prompter Hero: neon coding robots, all eight Skill cards, and the xqc-skills install command](assets/hero.png)

**Planned public install** (copyable command; available after the skill files are pushed and CLI discovery is verified):

```bash
npx skills add wxshen-dev/xqc-skills
```

<h1 align="center">xqc-skills: GENERATIONAL PROMPTER.</h1>

<p align="center"><strong>Built with rage, not code.</strong></p>

<p align="center"><strong>The most unhinged software engineering methodology on the internet.</strong></p>
<p align="center">xQc memes. Actual Agent Skills. Questionable management style.</p>
<p align="center">
  <a href="#install">Install</a> · <a href="#unlock-the-skill-tree">Skill Tree</a> · <a href="#the-generational-combo">Combo</a> · <a href="docs/MEME_ORIGINS.md">The Lore</a> · <a href="README.zh-CN.md">中文</a>
</p>

> **SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

You gave Claude one job. It gave you a plan, three new dependencies, and a feature that doesn't work.

Codex says it's done. The frontend disagrees.

You asked for a fix. The agents started a company.

**Enough. Unlock the skill tree.**

Eight meme-inspired, portable [Agent Skills](https://agentskills.io/) for turning chaotic coding sessions into actual engineering workflows. The memes get you here. The skills give you a reason to stay.

**8 skills · 40 behavior test cases · 0 runtime dependencies · 0 fake guarantees**

## Install

The code block beneath the Hero is real selectable text. The command drawn **inside the artwork** and its copy icon are decorative. The [skills CLI](https://github.com/vercel-labs/skills) currently requires Node.js 22.20 or later. For a local preview now, copy a whole `skills/<name>/` directory, including `references/`, into a disposable project's host skill location (listed below). Confirm it appears in the host's skill list, then ask your coding agent to use it by name. For example:

```text
Use scold-them to review this PR. Then use make-no-mistakes to
verify the fixes. Do not claim tests passed unless you ran them.
```

Written in the open Agent Skills format for Claude Code and Codex; other compatible agents may load the same instructions. No API keys, backend or additional runtime service are required by this repository. A host may still require its own login or model access.

> **Preview status:** [`wxshen-dev/xqc-skills`](https://github.com/wxshen-dev/xqc-skills) has been created, but this command is not a verified live install until the Skill files are published and remote CLI discovery is tested. The skills CLI discovered and copied all eight Skills from this local tree into disposable Claude Code and Codex projects on Node 22.20.0; structural validation also passes. All 40 defined behavior cases have been run once in Codex CLI and met their expected outcomes. Claude Code discovered all eight local Skills and passed 19 selected cases; its other 21 cases were not run. Automatic triggering, successful native delegation and other-host compatibility remain unverified. The eight cards in the Hero are playful summaries; the linked Skill table below describes their real limits. See [evaluation status](evals/README.md).

## Unlock the skill tree

*Eight abilities. One questionable management philosophy.*

| Ability | What you say | What the agent actually does |
| :--- | :--- | :--- |
| ⚡ [**SWARM IT**](skills/swarm-it/SKILL.md) | “Swarm it. Hard.” | Split independent work, assign ownership, use bounded native workers when available, integrate and verify. |
| 🛡️ [**MAKE NO MISTAKES**](skills/make-no-mistakes/SKILL.md) | “Show me the evidence.” | Check acceptance criteria, edge cases, real tests, regressions and unresolved risks. |
| 🔥 [**MEGA COOK**](skills/mega-cook/SKILL.md) | “This is not cooked.” | Improve actual quality, inspect the result, compare against references and avoid pointless complexity. |
| 📢 [**SCOLD THEM**](skills/scold-them/SKILL.md) | “I want you to scold them.” | Skeptical, read-only review: find shortcuts and evidence-backed defects. Roast the code, not the coder. |
| 🎙️ [**RAGEPROMPT**](skills/rageprompt/SKILL.md) | “No, that's not what I meant.” | Resolve messy or contradictory requirements into a scoped spec and acceptance criteria. |
| 🧠 [**ABOVE MY PAYGRADE**](skills/above-my-paygrade/SKILL.md) | “You figure it out.” | Compare technical options, recommend a practical decision and explain the trade-offs in plain English. |
| 🔄 [**FIRE YOURSELF**](skills/fire-yourself/SKILL.md) | “Don't talk to me. Talk to him.” | Create a safe, evidence-based handoff between agents, sessions or models. No secrets, no silent switching. |
| 🌊 [**SAVE THE OCEAN**](skills/save-the-ocean/SKILL.md) | “I have a civilian computer.” | Limit concurrency, retries and unnecessary work; report resource usage only when measured. |

The phrases above are **example invocations and meme-inspired copy**, not a list of verified verbatim xQc quotes. See [the lore](docs/MEME_ORIGINS.md) for source classifications.

## The generational combo

```text
CHAOTIC IDEA
     │
     ▼
 RAGEPROMPT             turn the rant into a spec
     │
     ▼
 ABOVE MY PAYGRADE      make the hard technical decisions understandable
     │
     ▼
 SWARM IT               divide useful work, not chaos
     │
     ▼
 MEGA COOK              deliver something worth shipping
     │
     ▼
 SCOLD THEM             find the problems before your users do
     │
     ▼
 MAKE NO MISTAKES       verify the evidence
     │
     ▼
 SHIP IT                only when the actual acceptance bar is met
```

Use **SAVE THE OCEAN** whenever the agent starts doing too much. Use **FIRE YOURSELF** when it's time to hand the project over to another session or model. Pick the steps that fit your task; a one-line fix does not need a swarm.

## POV: your agent says "done"

A fictional example of what these instructions are designed to change. Not a benchmark or a real execution transcript.

| Without a review workflow | With `scold-them` + `make-no-mistakes` |
| :--- | :--- |
| “Implemented successfully.” | “Here's what changed, where, and why.” |
| “The UI matches the reference.” | “Here are the mismatches and what I inspected.” |
| “All tests should pass.” | “Here are the commands, results, and checks not run.” |
| “No issues found.” | “Here are the review scope and remaining unknowns.” |

**Trust me, bro is not a test framework.**

<details>
<summary><strong>More things to yell at your coding agent</strong></summary>

```text
Use swarm-it. Implement the independent parts with at most two workers.
If native delegation is unavailable, execute sequentially and say so.

Use mega-cook. Match this design reference. Inspect the rendered page,
including mobile. Do not stop just because the build passes.

Use scold-them. Review the actual diff for shortcuts, N+1 queries,
missing states and broken assumptions. Review only; do not edit.

Use above-my-paygrade. Compare the viable architecture options and
recommend the simplest one. Explain the trade-offs before changing code.

Use rageprompt. Turn my messy voice notes into an actionable spec.
Do not implement until I ask.

Use fire-yourself. Write a handoff for the next coding session with
completed work, changed files, checks, blockers and next steps.

Use save-the-ocean. Keep concurrency and retries bounded. Do not add
infrastructure or skip required checks just to save tokens.
```

[More examples](examples/README.md) · [Full skill catalog](docs/SKILL_CATALOG.md)

</details>

## Not just another prompt pack

Each skill has its own `SKILL.md`, activation description, procedure, failure handling, output contract and a meme-themed supporting reference. For example:

```text
skills/scold-them/
├── SKILL.md
└── references/I-WANT-YOU-TO-SCOLD-THEM.md

skills/fire-yourself/
├── SKILL.md
└── references/DONT-TALK-TO-ME-TALK-TO-HIM.md
```

The jokes are not a license to waste tokens, invent agents, fabricate findings or bypass approvals. A skill cannot create tools, enforce hard budgets or guarantee flawless code. Your host controls execution and permissions.

<details>
<summary><strong>Manual installation and compatibility</strong></summary>

The quick install command uses the [skills CLI](https://github.com/vercel-labs/skills). Review the skill instructions before installing. If you prefer manual installation, copy the selected `skills/<name>/` directory, including its `references/` folder, into the relevant location.

| Host | Project | Personal |
| :--- | :--- | :--- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `~/.agents/skills/` |

Use the host's native skill selector or explicitly ask for the skill by name. Verify current host documentation for discovery and configuration. Multi-agent behavior uses native capabilities only when supported and authorized. Other Agent Skills-compatible hosts are intended targets, not verified integrations.

</details>

<details>
<summary><strong>Engineering receipts</strong></summary>

- [Agent Skills specification](https://agentskills.io/specification)
- [Skill catalog](docs/SKILL_CATALOG.md) and [examples](examples/README.md)
- [Meme origins and attribution](docs/MEME_ORIGINS.md)
- [40 behavior test definitions and evaluation status](evals/README.md)
- [Repository contribution rules](AGENTS.md)

Run the optional dependency-free structural check from the repository root:

```bash
python evals/validate.py
```

Structural validation does not establish model behavior or host compatibility. The behavior cases are test definitions, not 40 passing model tests.

</details>

## The next patch is in your hands

Found a new xQc coding meme? Turn it into an engineering ability. Bring the source, a distinct workflow, a concrete example, and behavior tests. Read [AGENTS.md](AGENTS.md) before contributing.

<p align="center"><strong>If this made you laugh, star the repo.<br>If it helped you ship, tell another prompter.</strong></p>
<p align="center">Planned home: <a href="https://github.com/wxshen-dev/xqc-skills">wxshen-dev/xqc-skills</a> · <a href="https://github.com/wxshen-dev">Maintainer</a></p>

---

<sub>Unofficial fan-made project, inspired by xQc's vibe-coding memes. Not affiliated with or endorsed by xQc or any AI vendor. The supplied Hero depicts stylized coding robots without a human likeness. The OPEN SOURCE badge contains a GitHub-like cat icon; xQc, Claude, Codex, Cursor and GPT appear as text. Its drawn swarm statuses and copy icon are illustrative, not proof of live agents, tested Cursor support or one-click installation. See <a href="LICENSE">MIT license</a> and <a href="docs/MEME_ORIGINS.md">source notes</a>. No paid service or token is associated with this repository.</sub>
