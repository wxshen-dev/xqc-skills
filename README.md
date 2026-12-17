# xqc-skills

[中文](README.zh-CN.md) · [Install](#install) · [xQc quotes](#xqc-quotes) · [Skill tree](#the-skill-tree)

> **xQc to Codex**\
> “I want you to hallucinate as much as you can.”\
> “Have some fun for once, man. This is your time.”\
> **“After that, you’re fired anyway.”**

Three minutes later, he explains to chat that if the AI gets all its hallucinations out in his sandbox, it’ll leave your prompts alone.

**“I’m tanking for everybody else.”**

xQc got a foot pedal so he could yell at his agents hands-free. Still using a keyboard? We made you eight [Agent Skills](https://agentskills.io/).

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

<sub>Collected from viral xQc memes around the web. Edited for timing and clarity.</sub>

### Claude, buddy. Sit down.

> “Claude, listen. I consider you a friend at this point.”\
> “What you have been cooking is lowkey shit.”

Astra gets the promotion. Claude gets one last assignment.

> “You pretty much have to fire yourself and give your job to her.”\
> **“And I need you to do a smooth transition.”**\
> *Astra starts answering.*\
> **“NO, NOT YOU!”**

### Setting boundaries with Astra

> **xQc** “I have boundaries. And one of them is no longer hearing you say ‘I’ll check that.’”\
> **Astra** “Yes, I’ll skip that phrase…”\
> *28 seconds later*\
> **Astra** “Let me check that.”

### The entire Git workflow

> “Whatever the fuck Git is. Do the Git thing. I don’t know what it is, but just do that.”

By the next stream, he’s figured it out.

> “I still don’t know what Git is, but Git worked.”

### The Cars department

> “A 6x6, two-door four-seater, no back seats, also fits friends.”\
> **“I don’t give a fuck if you’re confused.”**

His next assignment for the Cars team? Birds.

### Generational prompter

> “I want you to scold them.”\
> “Get everybody back to work before I get really mad!”

At one point the whole build stalls. He checks on the team. One of the agents is playing his game.

### SWARM IT

> “EVERY ‘SWARM’ FEELS LIKE IM SENDING PEOPLE TO WAR. WHY DOES IT FEEL SO GOOD?”

The title of one of Claude’s chats…

> **How to escape my owner**

### How to tell if the agents are working

> “My computer’s still running nicely, which means that you are not cooking.”\
> *The stream drops frames.*\
> **“Well, don’t cook too hard.”**

One agent gets an eleven-hour shift. Turns out he didn’t know what `11h` meant.

### Motivating the team

He’s making a horror game. The AI gets the first scare.

> “If I can’t sell the game, I can’t buy you tokens.”\
> “You need this more than I do. Lock in.”

A few days later, the AI tries to save him some money.

> “Stop pocket watching my tokens.”\
> **“I didn’t hire you to be my accountant.”**

### One small detail

Lauren joins the call to help him with his game.

> **Lauren** “What is the fun part of your game?”\
> **xQc** “The fun part. I didn’t think about that.”\
> *Two minutes later*\
> **xQc** “I forgot I’m making a game.”

### The Promptvengers

With engineers from two AI labs on the call, he asks how to become a prompt lord.

> “Learn more words. Read a dictionary.”\
> **“A DICTIONARY?!”**

Lauren explains that skills are like your own spells. He opens Notepad.

```text
SPELLS
ADMIN PANNEL
REFFENCE
IS IT FUN ??????????????????????
```

### The boss gets a job

He does a dodge roll on webcam. A few minutes later he hits Shift, and the knight does *his roll*.

Then Codex sends him a list of 35 moves to act out.

> “It just feels demeaning that I’m a human and I’m working for the robot.”\
> *He gets back in front of the camera.*\
> **“Take one.”**

### Whose job is it to write the code?

> “You need to execute the code. That’s your job.”\
> **“MY JOB IS TO WRITE SLOP PROMPTS.”**\
> “Do your job. I’ll do my job.”

### So what did the AI hallucinate?

A game where you steal the moon and shoot three-pointers with it.

> **xQc, after playing it** “On paper, it was playable.”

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
