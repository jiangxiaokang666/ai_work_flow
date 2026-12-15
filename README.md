# AI 工作流

这个仓库收集供 OpenCode 和 Codex 共用的项目级技能，用于澄清需求、推敲方案、开发功能、复盘开发过程和交接会话。两个工具都能从 `.agents/skills/` 读取技能。

除了技能，它还带三样东西：一份常驻入口（`.agents/ENTRY.md`）、一套决策记录规范（`notes/`）、以及几个零依赖的自检脚本（`.agents/scripts/`）。把它放进任意项目即可用，不带任何特定项目的构建命令、编码约定或历史记录。

## 快速开始

在项目根目录打开 OpenCode 或 Codex。以讨论笔记应用的离线同步方案为例，按所用工具选择一种写法。

| 工具 | 示例 |
| --- | --- |
| OpenCode V2 | `@grill-me 我想让笔记支持离线编辑，恢复联网后自动同步。动手前需要做哪些决定？` |
| Codex CLI 或 IDE 扩展 | `$grill-me 我想让笔记支持离线编辑，恢复联网后自动同步。动手前需要做哪些决定？` |
| ChatGPT 桌面端 | 输入 `@` 选择 `grill-me`，再输入上面的问题。 |

技能会分轮提问，并为每个问题给出建议。回答本轮问题后，再继续讨论依赖这些答案的决定。

更多调用方式见 [OpenCode 技能文档](https://opencode.ai/docs/skills/) 和 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

## 选择技能

| 你想做什么 | 技能名称 | 预期结果 |
| --- | --- | --- |
| 从需求跑到代码与用例 | [`feature-dev`](.agents/skills/feature-dev/SKILL.md) | 六段链路：需求分析、疑问确认、设计、计划与执行、用例整理 |
| 记一条长期有用的决策 | [`notes/README.md`](.agents/notes/README.md) | Agent Note 的骨架、分类与归档规则：为什么这么定、放弃了什么、代价是什么 |
| 确认 AI 是否理解了需求 | [`in-your-own-words`](.agents/skills/in-your-own-words/SKILL.md) | 用自己的话复述你的目标和想解决的问题，方便你纠正偏差 |
| 找到描述问题的专业术语 | [`reframe`](.agents/skills/reframe/SKILL.md) | 结合项目文件和相邻领域的案例解释术语，再用这些术语改写需求 |
| 找出方案中尚未决定的细节 | [`grill-me`](.agents/skills/grill-me/SKILL.md) | 按决策之间的依赖关系分轮提问，列出建议和理由 |
| 复盘一次编程会话 | [`retro`](.agents/skills/retro/SKILL.md) | 从会话记录中找出反复受阻的原因，按严重程度列出环境和工作流程改进建议 |
| 编写或修改智能体指引 | [`writing-for-agents`](.agents/skills/writing-for-agents/SKILL.md) | 指导编写技能、`AGENTS.md` 和 `CLAUDE.md`，明确何时加载相关资料 |
| 换个会话继续工作 | [`handoff`](.agents/skills/handoff/SKILL.md) | 生成交接文档，引用已有成果，并针对下一轮任务推荐技能 |

## 开发功能

`feature-dev` 管的是「从一份需求原文一路做到用例写完」。它不绑定任何语言或框架，三段东西由项目自己填进 `work/<功能>/01_元信息.md`：

- **子系统清单**：这次改哪几块代码，之后每份文档的分节都取这里的名字
- **检查与构建**：收尾按什么顺序跑哪几条命令，没有构建就写「无」
- **对外目录**：给外部读者的文档放哪

链路自己定的只有文档骨架、五要素、六条铁律与增量路径。中途不接管分支与提交，全程不承诺运行验证——终点是「用例写好」，不是「验证过」。

第一次用的时候按这个顺序：

1. 读完 [`SKILL.md`](.agents/skills/feature-dev/SKILL.md) 的六段表与六条铁律。
2. 让 skill 带你走第 1 段，把 `01_元信息.md` 填出来。
3. 之后每段开工前读对应的 `references/NN-*.md`，一份不超过 150 行。

## 决策记录

`notes/` 只放一种文档：Agent Note。规范在 [`notes/README.md`](.agents/notes/README.md) 里，写了六个分类的闭集、何时写、覆盖检查与合并、文件骨架、归档与删除。

目录现在是空的，刻意如此——规范先立着，不带任何历史项目记录。第一份 note 认真写，它同时是这套规范的第一次检验。

## 跨会话交接

在 OpenCode V2 中用 `@handoff`，在 Codex CLI 或 IDE 扩展中用 `$handoff`，然后说明下一轮要做什么。例如：

> 下一轮重点处理两台设备离线修改同一条笔记时的冲突。请保留已确定的规则和待验证的场景。

交接文档保存在系统临时目录中，Windows 下为 `%TEMP%`。复制生成的文件路径，在新会话中发送：

> 请先阅读「交接文档的完整路径」，核对当前分支和文件状态，再继续处理同步冲突。

## 常驻入口与自检

项目根的 `AGENTS.md` 是 `.agents/ENTRY.md` 的副本，三个工具共读。同盘 NTFS 上可以改成硬链接，改一侧另一侧同步；跨盘或不支持硬链接时保持副本，改完记得同步。

两条自检命令：

```bash
python .agents/scripts/verify_doc_budgets.py --list   # 常驻入口字数用量
python .agents/scripts/run_tests.py                   # 全部脚本测试
```

常驻入口只写红线、索引和工具差异，每条不超过 3 行，字数上限记在 `.agents/scripts/doc-budgets.manifest.json`，只降不升。

## 复盘依赖

`retro` 默认复盘当前会话，并先读取 `writing-for-agents` 中的写作规范。仓库已包含这两个技能。将 `retro` 复制到其他项目时，请一并复制整个 `writing-for-agents` 目录，包括 [技能编写指南](.agents/skills/writing-for-agents/SKILL-MECHANICS.md)。

## 本机路径

每台机器不一样的事实（资源目录、关联源码仓库、本机工具路径）不进库。复制 `.agents/local/example.md` 为 `.agents/local/paths.md` 并按实际填写，该文件已被 `.gitignore` 排除。AI 遇到没配的项会先问，不会猜路径。
