# xqc-skills

[中文](README.zh-CN.md) · [Install](#install) · [xQc quotes](#xqc-quotes) · [Skill tree](#the-skill-tree)

“I want you to hallucinate as much as you can.”

“Have some fun for once, man. This is your time.”

**“After that, you’re fired anyway.”**

Eight [Agent Skills](https://agentskills.io/) inspired by xQc’s rage prompts.

## Install

```bash
npx skills add wxshen-dev/xqc-skills
```

Try this in your project.

```text
Use scold-them. You said you fixed login. I clicked Sign in.
Guess what page I'm on. Show me where it breaks. No edits yet.
```

<details>
<summary>Manual install and other agents</summary>

Copy a whole `skills/<name>/` folder, including `references/`, into `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Ask the agent to use that Skill by name. Other Agent Skills-compatible hosts may load the same files.

</details>

## xQc quotes

<sub>Collected from viral xQc memes around the web.</sub>

> “You need to execute the code. That’s your job.”
>
> **“MY JOB IS TO WRITE SLOP PROMPTS.”**
>
> “Do your job. I’ll do my job.”

> “Whatever the fuck Git is. Do the Git thing.”
>
> **“I still don’t know what Git is, but Git worked.”**

> “Claude, listen. I consider you a friend at this point.”
>
> “What you have been cooking is lowkey shit.”
>
> **“You pretty much have to fire yourself and give your job to her.”**
>
> “And I need you to do a smooth transition.”

> “If I can’t sell the game, I can’t buy you tokens.”
>
> **“You need this more than I do. Lock in.”**

> “Stop pocket watching my tokens.”
>
> **“I didn’t hire you to be my accountant.”**

> **“I yapped to you for hours. Figure out what I want.”**

> “A 6x6, two-door four-seater, no back seats, also fits friends.”
>
> **“I don’t give a fuck if you’re confused.”**

> “I’m not saying you’re lying. Just prove that you’re not lying.”

> “I have boundaries. And one of them is no longer hearing you say ‘I’ll check that.’”

> **“You start a new chat. Why me? I am the prompter.”**

> “I want you to scold them.”
>
> **“Get everybody back to work before I get really mad!”**

> “My computer’s still running nicely, which means that you are not cooking.”
>
> **“Well, don’t cook too hard.”**

> “I’m overspending on useless prompts but I CANT STOP.”
>
> **“EVERY ‘SWARM’ FEELS LIKE IM SENDING PEOPLE TO WAR. WHY DOES IT FEEL SO GOOD?”**

> “The only thing the AI can’t do is act human.”
>
> “It just feels demeaning that I’m a human and I’m working for the robot.”

> “I’m letting it hallucinate in this sandbox so it doesn’t do it on other people’s prompts.”
>
> **“I’m tanking for everybody else.”**

## The skill tree

**SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

| What you yell | Skill | What happens |
| --- | --- | --- |
| **SWARM IT** | [swarm-it](skills/swarm-it/SKILL.md) | Divide independent work, coordinate the agents, put the pieces together. |
| **SCOLD THEM** | [scold-them](skills/scold-them/SKILL.md) | Review the code and call out real problems. |
| **MAKE NO MISTAKES** | [make-no-mistakes](skills/make-no-mistakes/SKILL.md) | Check the result against the request and show what was checked. |
| **MEGA COOK** | [mega-cook](skills/mega-cook/SKILL.md) | Improve the result until the rough edges are gone. |
| **RAGEPROMPT** | [rageprompt](skills/rageprompt/SKILL.md) | Turn a chaotic rant into a usable spec. |
| **ABOVE MY PAYGRADE** | [above-my-paygrade](skills/above-my-paygrade/SKILL.md) | Explain the hard choice and recommend a way forward. |
| **FIRE YOURSELF** | [fire-yourself](skills/fire-yourself/SKILL.md) | Hand the work to another agent or session cleanly. |
| **SAVE THE OCEAN** | [save-the-ocean](skills/save-the-ocean/SKILL.md) | Stop the swarm from eating your computer and budget. |

Pick one. Combine them when the chaos calls for it. [Browse all eight](docs/SKILL_CATALOG.md).

---

**Built with rage, not code.**

<sub>Unofficial fan project inspired by xQc coding memes. Not affiliated with or endorsed by xQc or any AI vendor. [MIT license](LICENSE)</sub>
