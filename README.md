# AI 工作流

这个仓库收集了 6 个供 OpenCode 和 Codex 共用的项目级技能，用于澄清需求、推敲方案、复盘开发过程和交接会话。两个工具都能从 `.agents/skills/` 读取技能。

## 快速开始

在项目根目录打开 OpenCode 或 Codex。以讨论笔记应用的离线同步方案为例，按所用客户端选择一种写法。

| 客户端 | 示例 |
| --- | --- |
| OpenCode V2 | `@grill-me 我想让笔记支持离线编辑，恢复联网后自动同步。动手前需要做哪些决定？` |
| Codex CLI 或 IDE 扩展 | `$grill-me 我想让笔记支持离线编辑，恢复联网后自动同步。动手前需要做哪些决定？` |
| ChatGPT 桌面端 | 输入 `@` 选择 `grill-me`，再输入上面的问题。 |

技能会分轮提问，并为每个问题给出建议。回答本轮问题后，再继续讨论依赖这些答案的决定。

更多调用方式见 [OpenCode 技能文档](https://opencode.ai/docs/skills/) 和 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

## 选择技能

| 你想做什么 | 技能名称 | 预期结果 |
| --- | --- | --- |
| 确认 AI 是否理解了需求 | [`in-your-own-words`](.agents/skills/in-your-own-words/SKILL.md) | 用自己的话复述你的目标和想解决的问题，方便你纠正偏差 |
| 找到描述问题的专业术语 | [`reframe`](.agents/skills/reframe/SKILL.md) | 结合项目文件和相邻领域的案例解释术语，再用这些术语改写需求 |
| 找出方案中尚未决定的细节 | [`grill-me`](.agents/skills/grill-me/SKILL.md) | 按决策之间的依赖关系分轮提问，列出建议和理由 |
| 复盘一次编程会话 | [`retro`](.agents/skills/retro/SKILL.md) | 从会话记录中找出反复受阻的原因，按严重程度列出环境和工作流程改进建议 |
| 编写或修改智能体指引 | [`writing-for-agents`](.agents/skills/writing-for-agents/SKILL.md) | 指导编写技能、`AGENTS.md` 和 `CLAUDE.md`，明确何时加载相关资料 |
| 换个会话继续工作 | [`handoff`](.agents/skills/handoff/SKILL.md) | 生成交接文档，引用已有成果，并针对下一轮任务推荐技能 |

## 跨会话交接

在 OpenCode V2 中用 `@handoff`，在 Codex CLI 或 IDE 扩展中用 `$handoff`，然后说明下一轮要做什么。例如：

> 下一轮重点处理两台设备离线修改同一条笔记时的冲突。请保留已确定的规则和待验证的场景。

交接文档保存在系统临时目录中，Windows 下为 `%TEMP%`。复制生成的文件路径，在新会话中发送：

> 请先阅读「交接文档的完整路径」，核对当前分支和文件状态，再继续处理同步冲突。

## 复盘依赖

`retro` 默认复盘当前会话，并先读取 `writing-for-agents` 中的写作规范。仓库已包含这两个技能。将 `retro` 复制到其他项目时，请一并复制整个 `writing-for-agents` 目录，包括 [技能编写指南](.agents/skills/writing-for-agents/SKILL-MECHANICS.md)。
