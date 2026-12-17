# xqc-skills

[English](README.md) · [安装](#安装) · [xQc 语录合集](#xqc-语录合集) · [技能树](#解锁技能树)

「我要你产生幻觉，越多越好。」

「哥们儿，放开了玩一回。该你表演了。」

**「反正干完这票你就被开了。」**

八个灵感来自 xQc 编程热梗的 [Agent Skills](https://agentskills.io/)。

## 安装

```bash
npx skills add wxshen-dev/xqc-skills
```

装完，进项目里试试这句。

```text
用 scold-them。你说登录修好了对吧？我刚点了登录。
你猜我现在在哪个页面？先别改代码，给我找出到底哪一步出了问题。
```

<details>
<summary>手动安装</summary>

把完整的 `skills/<name>/` 文件夹（包括 `references/`）复制到 Claude Code 项目的 `.claude/skills/`，或 Codex 项目的 `.agents/skills/`，然后点名让 Agent 使用该 Skill。

</details>

## xQc 语录合集

<sub>源自网络热梗收集，中文为口语化意译。</sub>

> 「代码你来跑，那是你的活。」
>
> **「我负责写垃圾提示词！」**
>
> 「你干你的，我干我的。」

> 「我他妈哪知道 Git 是什么。你就 Git 一下。」
>
> **「我还是不知道 Git 是啥，但上次 Git 了一下，确实好使。」**

> 「Claude，听我说。咱俩到这份上，我真拿你当朋友了。」
>
> 「你最近整出来的东西吧，说实话，有点屎。」
>
> **「你去把你自己开了，把你的活交给她。」**
>
> 「交接一定要平稳。」

> 「游戏卖不出去，我拿什么给你买 Token？」
>
> **「咱俩谁更需要这游戏卖出去，你心里有数吧？给我上点心。」**

> 「别老盯着我花了多少 Token。」
>
> **「我他妈招你进来是给我当会计的吗？」**

> **「我都跟你叭叭好几个小时了。你自己琢磨我到底想要啥。」**

> 「我要一辆六轮六驱，双门四座，不要后座，还得能带上我朋友。」
>
> **「我他妈管你听没听懂。」**

> 「我没说你在骗我。你只要证明你没骗我就行。」

> 「我有底线的。其中一条就是，别再让我听见你说『我查一下』。」

> **「开新对话？你自己开啊。凭什么我来？我只负责写提示词。」**

> 「你去替我骂他们一顿。」
>
> **「趁我还没真生气，叫所有人滚回去干活！」**

> 「我电脑到现在还这么流畅，说明你们压根没在干活。」
>
> **「欸，倒也不用这么卖力。」**

> 「我花了这么多钱写些屁用没有的提示词，可我停不下来。」
>
> **「每喊一次 SWARM，我都感觉自己在派人上战场。怎么他妈这么爽啊？」**

> 「AI 唯一不会的，就是装得像个人。」
>
> 「我一活生生的人，搁这儿给机器人打工。说真的，有点屈辱。」

> 「我让它在我这儿一次把幻觉用完，省得它去祸害你们的提示词。」
>
> **「我这是在给全服扛伤害啊。」**

## 解锁技能树

**SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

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

---

**Built with rage, not code.**

<sub>受 xQc 编程热梗启发的非官方粉丝项目，与 xQc 或任何 AI 厂商无关联。[MIT 许可证](LICENSE)</sub>
