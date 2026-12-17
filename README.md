# xqc-skills

**Built with rage, not code.**

> **SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

You asked for one fix. Claude founded a company. Codex got promoted to CEO. The fix is still pending.

Eight xQc-inspired [Agent Skills](https://agentskills.io/) for coding agents. Yell the meme; give the agent an actual job.

[中文](README.zh-CN.md) · [Quotes](#xqc-quotes) · [Meme sources](docs/MEME_ORIGINS.md)

## Install

```bash
npx skills add wxshen-dev/xqc-skills
```

Run it in your project, then try:

```text
Use swarm-it on this feature. Split independent work, keep the swarm
under control, and bring back the finished changes.
```

## The skill tree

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

## xQc quotes

<sub>Collected from around the web · [中文意译](README.zh-CN.md#xqc-语录合集)</sub>

### Generational prompter

> “Start mass swarming other chats for car designers.”\
> “Okay, about the blueprints. Forget about that. Overcooked. Overcooked.”\
> “I want you to scold them.”\
> **“Get everybody back to work before I get really mad!”**

### The dodge roll

> “I’m gonna send you a video of what the roll should look like and you do that.”\
> “The only thing the AI can’t do is act human.”\
> “It’s glorious, brother!”\
> “I’m working for the robot.”

### Who writes the code?

> “You need to execute the code. That’s your job.”\
> **“MY JOB IS TO WRITE SLOP PROMPTS.”**\
> “Do your job. I’ll do my job.”

### Swarm it

> “Zero knowledge, Zero lines of code.”\
> “SWARM IT.”\
> “MAKE NO MISTAKES.”\
> “I’m overspending on useless prompts but I CANT STOP.”\
> “EVERY ‘SWARM’ FEELS LIKE IM SENDING PEOPLE TO WAR. WHY DOES IT FEEL SO GOOD?”

### The token economy

> “Tibo loaded the tokens up. Maxed out.”\
> “Since we’re juiced up, can we crank it up a notch?”\
> “If I can’t sell the game, I can’t buy you tokens.”\
> “You need this more than I do. Lock in.”

### Dozens of agents to put arms on 75 guards

> “PAUSE PAUSE PAUSE IT!”\
> “Let’s swarm a little bit less, maybe.”\
> “Also, just swarm everything that we’re doing.”

### Reinventing the cloud

> “I have more PCs downstairs.”\
> “We need a data center, chat.”\
> “What if I had those things run somewhere else and it runs the results back to main…”\
> “Almost like a cloud.”

### The loot box blind test

> “I’m not saying you’re lying. Just prove that you’re not lying…”\
> “I do owe you an apology. I wasn’t familiar with your game.”\
> “I said I liked it. I lied just to see and test you.”\
> “The Avengers are now assembled.”

### Claude trains its replacement

> “This is way above my pay grade.”\
> “Don’t talk to me. Talk to him.”\
> “NO, NOT YOU!”\
> “Sorry, Maple. I’m talking to Claude.”

### One more check

> **xQc** “I have boundaries. And one of them is no longer hearing you say, ‘I’ll check that.’”\
> *A minute later*\
> **Astra** “I’ll check that.”\
> **xQc** “No, no, no. You don’t have to check anything. I was talking to myself.”

### Creative freedom

> “Swarm, hallucinate and have some fun for once, man.”\
> “This is your time.”\
> “After that, you’re fired anyway.”

<details>
<summary>Manual install and other agents</summary>

Copy a whole `skills/<name>/` folder, including `references/`, into `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Ask the agent to use that Skill by name. Other Agent Skills-compatible hosts may load the same files.

</details>

---

<sub>Unofficial fan project inspired by xQc coding memes. Not affiliated with or endorsed by xQc or any AI vendor. [MIT license](LICENSE) · [Source notes](docs/MEME_ORIGINS.md)</sub>
