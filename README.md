# xqc-skills

**Built with rage, not code.**

> **SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

You asked for one fix. Claude founded a company. Codex got promoted to CEO. The fix is still pending.

Eight xQc-inspired [Agent Skills](https://agentskills.io/) for coding agents. Yell the meme; give the agent an actual job.

[中文](README.zh-CN.md) · [Quotes](#xqc-quotes) · [Day 3 lore](#day-3-the-swarm-unionized) · [Meme sources](docs/MEME_ORIGINS.md)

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

### Art direction

> “Make the water watery.”\
> “I want the fish to go gulp.”\
> “I want the lasers to be more lasery.”\
> “Remove the gun mechanic entirely.”

### The job description

> “Zero knowledge, Zero lines of code.”\
> “I’m the spellcaster and you’re the book.”\
> “Why me? I am the prompter. You start a new chat.”\
> “I still don’t know what Git is, but Git worked.”

### Writing the spec

> “I’m looking for a miracle.”\
> “I yapped to you for hours. Figure out what I want.”\
> “Swarm, hallucinate, and have some fun for once.”\
> “After that, you’re fired anyway.”

### Hiring spree

> “Swarm it.”\
> “Super duper swarm.”\
> “Zerg it, swarm it, cook it.”\
> “Where is the Zerg? Four agents.”

### Performance reviews

> “Yo, car guys, I heard you guys were on break.”\
> “I want you to scold them.”\
> “You’re fired. No, you’re rehired. Sorry.”\
> “For now, everybody’s fired.”

### The handoff

> “The Avengers are now assembled.”\
> “This is way above my pay grade.”\
> “Don’t talk to me. Talk to him.”\
> “When I come back, this better be fixed.”

### Frame rate

> “I have the tokens. I have the power.”\
> “My computer’s still running nicely, which means that you are not cooking.”\
> “Well, don’t cook too hard.”\
> “Yeah, I lost frames.”

### Motion capture

> “I will do all of them.”\
> “I’m not doing all that.”\
> “I’m working for the robot.”\
> “Okay, I’ll do them.”

### Playtesting

> “The fun part? I didn’t think about that.”\
> “I forgot I’m making a game.”\
> “On paper, it was playable.”\
> “I think maybe I’m just bad at the game. Rematch.”

## Day 3: the swarm unionized

The Roblox coding saga, as told by [Binkg's Day 3 greentext](https://x.com/dummerspast39/status/2131718074302640347). Here is our version of the chaos:

```text
> day 3 of building a Roblox game with AI
> Claude briefs the new Codex crew on the sacred word: swarm
> check the roster: dozens of agents, one job to put arms on 75 guards
> "PAUSE PAUSE PAUSE IT"
> the PC leaves the meeting
> promise to use fewer agents; immediately assign more work to the swarm

> ask whether the spare PCs downstairs can boost the main one
> discover the Blender jobs are already running on your own machine
> invent remote computing: "almost like a cloud"
> pit two generators against each other in a blind loot-box audition
> the challenger wins the boxes and then gets promoted to CEO
> ask the previous CEO to arrange its own handoff
> "this is way above my pay grade"
> the wrong voice answers: "NO NOT YOU"

> the new boss cannot turn down a notification sound
> the old boss suddenly looks like a close friend
> an ocean-sized swarm; a very small finished checklist
> roll the outro before QA
```

[Read the full greentext](https://x.com/dummerspast39/status/2131718074302640347).

<details>
<summary>Manual install and other agents</summary>

Copy a whole `skills/<name>/` folder, including `references/`, into `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Ask the agent to use that Skill by name. Other Agent Skills-compatible hosts may load the same files.

</details>

---

<sub>Unofficial fan project inspired by xQc coding memes. Not affiliated with or endorsed by xQc or any AI vendor. [MIT license](LICENSE) · [Source notes](docs/MEME_ORIGINS.md)</sub>
