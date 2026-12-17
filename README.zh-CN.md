# xqc-skills

**Built with rage, not code.**

> **SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

你只让 Claude 修一个问题，它成立了一家公司；Codex 升任 CEO；问题还在。

八个受 xQc 热梗启发的 [Agent Skills](https://agentskills.io/)。喊出梗，让 Agent 真正领到活儿。

[English](README.md) · [语录合集](#xqc-语录合集) · [热梗来源](docs/MEME_ORIGINS.md)

## 安装

```bash
npx skills add wxshen-dev/xqc-skills
```

在你的项目里运行，然后试试：

```text
用 swarm-it 处理这个功能。把能独立完成的工作拆开，
控制并发，最后整合改动。
```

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

## xQc 语录合集

<sub>来源自网络 · [英文版](README.md#xqc-quotes)</sub>

### 一代提示词之神

> “把其他聊天窗口的蜂群都拉起来，给我招汽车设计师。”\
> “刚才说的图纸？算了算了，搞过头了，搞过头了。”\
> “你去给我骂他们一顿。”\
> **“趁我还没真生气，让所有人滚回去干活！”**

### 给 AI 示范一个翻滚

> “这翻滚怎么滚，我给你录个视频，你照着做。”\
> “AI 唯一不会的，就是演人。”\
> “帅炸了，兄弟！”\
> “我在给机器人打工。”

### 到底谁写代码

> “代码得你来跑。那是你的活儿。”\
> **“我的活儿就是写垃圾提示词！”**\
> “你干你的活儿，我干我的活儿。”

### 蜂群上头了

> “零基础，零行代码。”\
> “上蜂群！”\
> “一个错都不许犯。”\
> “我在一堆没用的提示词上疯狂烧钱，但我停不下来！”\
> “每喊一次「上蜂群」，我都感觉自己在派人上战场。怎么这么爽啊？”

### 谁养活谁

> “Tibo 把 Token 给我充满了。拉满了。”\
> “既然都充满了，咱们能不能再拉高一档？”\
> “我要是卖不出去游戏，就没钱给你买 Token。”\
> “你比我更需要这游戏卖出去。给我认真点。”

### 几十个 Agent，给 75 个守卫装胳膊

> “停停停！快暂停！”\
> “要不，咱们蜂群少开一点？”\
> “还有，咱们手头上所有的活儿，全给我上蜂群。”

### 重新发明云计算

> “我楼下还有几台电脑。”\
> “兄弟们，咱们得搞个数据中心。”\
> “要是能让这些活儿在别的地方跑，再把结果传回主机……”\
> “就有点像……云。”

### 宝箱盲测

> “我没说你在撒谎。你只要证明你没撒谎就行……”\
> “我确实欠你一句道歉。刚才是我有眼不识泰山。”\
> “我是说过我喜欢。骗你的，测测你而已。”\
> “复仇者联盟，集结完毕。”

### 让 Claude 亲自带接班人

> “我这点工资可管不了这事。”\
> “别跟我说，跟他说。”\
> “不，不是叫你！”\
> “抱歉啊 Maple，我在跟 Claude 说话。”

### 我再查一下

> **xQc** “我有底线。其中一条就是别再让我听见你说「我查一下」。”\
> *一分钟后*\
> **Astra** “我查一下。”\
> **xQc** “不不不，你什么都不用查。我刚才在自言自语。”

### 放手让 AI 创作

> “上蜂群，放开了瞎编，兄弟，好歹也玩开心一回。”\
> “这是你的高光时刻。”\
> “反正干完这票你就被开了。”

<details>
<summary>手动安装</summary>

把完整的 `skills/<name>/` 文件夹（包括 `references/`）复制到 Claude Code 项目的 `.claude/skills/`，或 Codex 项目的 `.agents/skills/`，然后点名让 Agent 使用该 Skill。

</details>

---

<sub>受 xQc 编程热梗启发的非官方粉丝项目，与 xQc 或任何 AI 厂商无关联。[MIT 许可证](LICENSE) · [热梗来源](docs/MEME_ORIGINS.md)</sub>
