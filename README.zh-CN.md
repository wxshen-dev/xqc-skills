![完整 Hero：霓虹编程机器人、八个 Skill 卡片和安装命令](assets/hero.png)

**计划中的公开安装命令**（下方是真正可选择、可复制的文字；Skill 文件推送且 CLI 发现验证后才可用）：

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

[`wxshen-dev/xqc-skills`](https://github.com/wxshen-dev/xqc-skills) 已创建，**还不是已验证可用的安装地址**；Skill 文件发布并完成远程 CLI 发现测试后才能确认该命令可用。该 [CLI 当前要求 Node.js 22.20 或更新版本](https://github.com/vercel-labs/skills)。本地源目录已在 Node 22.20.0 下经 skills CLI 识别，并把八个 Skill 全部复制安装到一次性 Claude Code 与 Codex 项目。现在也可把选中的整个 `skills/<name>/` 目录（包括 `references/`）手动复制到一次性测试项目：Claude Code 放在 `.claude/skills/<name>/`，Codex 放在 `.agents/skills/<name>/`，然后在客户端确认发现。Codex CLI 的 40 条定义用例各至少一次最终符合预期。Claude Code 已发现全部八个本地 Skill，19 条抽样用例最终通过，其余 21 条未运行；这不证明自动触发、原生代理委派成功或其他宿主兼容。详情见[评估状态](evals/README.md)及[英文 README](README.md)。

首图使用用户提供的完整机器人海报，保留八个 Skill 卡片及霓虹风格，没有真人肖像或 Pepe。中下方 OPEN SOURCE 徽章含 GitHub 风格猫形图标，顶部及右侧状态屏、底部出现 xQc、Claude、Codex、Cursor、GPT 等文字名称。图片中的代理状态板、复制图标与安装命令是示意画面，真正可复制的命令在图下方；卡片文案是玩梗概述，实际边界以链接的 Skill 为准。本项目与 xQc 或 AI 厂商无关联。

热梗来源见 [MEME_ORIGINS](docs/MEME_ORIGINS.md)，贡献规范见 [AGENTS.md](AGENTS.md)，评估见 [evals](evals/README.md)。
