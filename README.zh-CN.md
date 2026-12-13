![完整 Hero：霓虹编程机器人、八个 Skill 卡片和安装命令](assets/hero.png)

**复制命令，召唤技能树。** 下方是真正可选择、可复制的安装命令，已从公开 GitHub 仓库实测：

```bash
npx skills add wxshen-dev/xqc-skills
```

# Generational Prompter / xqc-skills

**Built with rage, not code.**

**SWARM IT. SCOLD THEM. MAKE NO MISTAKES.**

Claude 说做完了，前端说没有。Codex 说测试应该能过，测试说不知道。

别再只会喊 MAKE NO MISTAKES 了，解锁八个技能，把梗变成真正的工程工作流。

非官方粉丝开源项目，与 xQc 或各 AI 厂商无关联。所有 Skill 均使用标准 `SKILL.md`，没有运行时依赖、后端或安装脚本。

| Skill | 功能 |
| --- | --- |
| [make-no-mistakes](skills/make-no-mistakes/SKILL.md) | 用可观察证据验收，不宣称未执行测试通过 |
| [swarm-it](skills/swarm-it/SKILL.md) | 有界任务拆分、并行执行与集成；无原生工具则串行 |
| [mega-cook](skills/mega-cook/SKILL.md) | 有目标地提升实现质量，避免过度工程化 |
| [fire-yourself](skills/fire-yourself/SKILL.md) | 安全的跨模型/跨会话交接 |
| [rageprompt](skills/rageprompt/SKILL.md) | 把口语化、矛盾需求整理成可执行规格 |
| [save-the-ocean](skills/save-the-ocean/SKILL.md) | 控制并发、重复操作和资源消耗 |
| [scold-them](skills/scold-them/SKILL.md) | 主动挑刺，寻找有证据的缺陷、偷工减料和未满足要求；默认只审查 |
| [above-my-paygrade](skills/above-my-paygrade/SKILL.md) | 技术选型和复杂决策，用通俗语言解释建议、成本和取舍 |

## 安装说明

在项目目录运行图下方的命令，即可通过 [skills CLI](https://github.com/vercel-labs/skills) 安装八个 Skill；CLI 要求 Node.js 22.20 或更新版本。也可以手动复制整个 `skills/<name>/` 目录（包括 `references/`）：Claude Code 放在 `.claude/skills/<name>/`，Codex 放在 `.agents/skills/<name>/`。

公开安装命令已从 GitHub 实测，八个 Skill 均成功安装到一次性测试项目。Codex 的 40/40 条定义用例最终符合预期；Claude Code 的 19 条抽样用例最终通过，其余 21 条未运行。具体证据与能力边界见[评估状态](evals/README.md)。海报卡片是玩梗概述，各 Skill 的实际用法以链接的文档为准。本项目与 xQc 或各 AI 厂商无关联。

## Day 3：蜂群成立了工会

Claude 给 Codex 新同事解释什么叫 swarm；几十个 Agent 同时上工，电脑先下班。盲测战利品箱，换了 CEO，旧 CEO 还得亲自办理交接。然后新老板连通知音量都调不好。

灵感来自 [Binkg 的 Day 3 greentext](https://x.com/dummerspast39/status/2131718074302640347)；[英文 README 有独立的 greentext 栏目](README.md#day-3-the-swarm-unionized)。这场 AI 公司管理大戏还解锁了四个工程技能：[swarm-it](skills/swarm-it/SKILL.md) 控制任务拆分、[save-the-ocean](skills/save-the-ocean/SKILL.md) 控制并发、[make-no-mistakes](skills/make-no-mistakes/SKILL.md) 查证据、[fire-yourself](skills/fire-yourself/SKILL.md) 做交接。

热梗来源见 [MEME_ORIGINS](docs/MEME_ORIGINS.md)，贡献规范见 [AGENTS.md](AGENTS.md)，评估见 [evals](evals/README.md)。
