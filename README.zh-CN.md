# xqc-skills

**Built with rage, not code.**

> **SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

你只让 Claude 修一个问题，它成立了一家公司；Codex 升任 CEO；问题还在。

八个受 xQc 热梗启发的 [Agent Skills](https://agentskills.io/)。喊出梗，让 Agent 真正领到活儿。

## 安装

```bash
npx skills add wxshen-dev/xqc-skills
```

在你的项目里运行，然后试试：

```text
用 swarm-it 处理这个功能。把能独立完成的工作拆开，
控制并发，最后整合改动。
```

[English](README.md) · [Day 3 整活儿](#day-3蜂群成立了工会) · [热梗来源](docs/MEME_ORIGINS.md)

## 解锁技能树

| 你喊什么 | Skill | Agent 干什么 |
| --- | --- | --- |
| **SWARM IT** | [swarm-it](skills/swarm-it/SKILL.md) | 拆分独立任务、协调 Agent、整合成果。 |
| **SCOLD THEM** | [scold-them](skills/scold-them/SKILL.md) | 审查代码，找出有证据的问题。 |
| **MAKE NO MISTAKES** | [make-no-mistakes](skills/make-no-mistakes/SKILL.md) | 对照需求检查结果，讲清检查过什么。 |
| **MEGA COOK** | [mega-cook](skills/mega-cook/SKILL.md) | 把做出来的东西继续打磨。 |
| **RAGEPROMPT** | [rageprompt](skills/rageprompt/SKILL.md) | 把一通输出整理成能执行的规格。 |
| **ABOVE MY PAYGRADE** | [above-my-paygrade](skills/above-my-paygrade/SKILL.md) | 解释难题和取舍，给出建议。 |
| **FIRE YOURSELF** | [fire-yourself](skills/fire-yourself/SKILL.md) | 把工作清楚地交给下一个 Agent 或会话。 |
| **SAVE THE OCEAN** | [save-the-ocean](skills/save-the-ocean/SKILL.md) | 别让蜂群吃光电脑和预算。 |

先挑一个用，场面失控时再连招。[查看完整技能目录](docs/SKILL_CATALOG.md)。

## Day 3：蜂群成立了工会

Claude 给 Codex 新同事解释什么叫 swarm；几十个 Agent 同时上工，电脑先下班。盲测战利品箱，换了 CEO，旧 CEO 还得亲自办理交接。然后新老板连通知音量都调不好。

灵感来自 [Binkg 的 Day 3 greentext](https://x.com/dummerspast39/status/2131718074302640347)。[英文版整活儿全文](README.md#day-3-the-swarm-unionized)。

<details>
<summary>手动安装</summary>

把完整的 `skills/<name>/` 文件夹（包括 `references/`）复制到 Claude Code 项目的 `.claude/skills/`，或 Codex 项目的 `.agents/skills/`，然后点名让 Agent 使用该 Skill。

</details>

---

<sub>受 xQc 编程热梗启发的非官方粉丝项目，与 xQc 或任何 AI 厂商无关联。[MIT 许可证](LICENSE) · [热梗来源](docs/MEME_ORIGINS.md)</sub>
