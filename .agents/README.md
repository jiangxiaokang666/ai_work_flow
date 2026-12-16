# AI 工作流资产仓库

本机 AI 工作流资产仓库，供 OpenCode V2 与 Codex 共用，独立于业务仓库（业务仓库用 `.git/info/exclude` 排除 `.agents/`，不入库）。

## 目录

| 路径 | 内容 |
| --- | --- |
| `ENTRY.md` | 常驻入口；项目根 `AGENTS.md` 复制或硬链接到这里 |
| `skills/<id>/SKILL.md` | 技能，OpenCode V2 自动发现 |
| `skills/<id>/references/` | 只服务该技能的参考文件，按需加载 |
| `skills/<id>/scripts/` | 只服务该技能的脚本 |
| `scripts/` | 多技能共用或机器级脚本，含 `doc-budgets.manifest.json` |
| `notes/README.md` | 决策记录规范：目录、分类、骨架、覆盖检查与归档 |
| `local/example.md` | 本机路径模板；本机副本 `local/paths.md` 不入库 |

## 当前技能与脚本

| 名称 | 用途 |
| --- | --- |
| `architecture` | 架构初始化、分析、设计、评审、同步与巡检 |
| `feature-dev` | 从需求原文到用例写完的六段链路 |
| `grill-me` | 逐条追问计划或设计，直到达成共识 |
| `handoff` | 把当前会话压成交接文档，供新会话接手 |
| `in-your-own-words` | 复述理解到的目标，便于纠正偏差 |
| `reframe` | 找到描述问题的专业术语，再用它改写需求 |
| `retro` | 复盘一次编程会话，找环境与流程上的改进点 |
| `writing-for-agents` | 写给 agent 看的文档怎么写（技能、AGENTS.md） |
| `scripts/verify_doc_budgets.py` | 常驻文档字数预算门禁 |
| `scripts/run_tests.py` | 汇总运行 `.agents` 下所有测试 |

## 两边工具映射

skill 正文只写能力，不写具体工具名；两边的对应关系记在这里。

| 能力 | OpenCode | Codex |
| --- | --- | --- |
| 常驻入口 | 根 `AGENTS.md`，自动加载 | 根 `AGENTS.md`，自动加载 |
| 技能发现 | `.agents/skills` 自动发现 | [自动发现](https://developers.openai.com/codex/skills/)从当前工作目录到仓库根目录各级的 `.agents/skills/` |
| 技能调用 | `@<技能名>` | `$<技能名>` 或输入 `@` 选择 |

## 自检

- 全部测试：`python .agents/scripts/run_tests.py`（目录名带连字符时 `unittest discover` 不会自动递归，所以有这个汇总脚本）。
- 常驻文档字数：`python .agents/scripts/verify_doc_budgets.py`（`--list` 只看用量）。

## 本机路径

本机特有的路径不写进入库文件，放在 `local/paths.md`，由 `.gitignore` 排除，每台机器各配各的，全部可选：

- 新机器：复制 `local/example.md` 为 `local/paths.md`，按实际情况填写，用不到的项删掉。
- 新增可配项：同一个改动里更新 `local/example.md`，让其他机器知道可以配什么。

## 约定

- 决策记录放 `notes/` 下，规则见 `notes/README.md`。
- 根 `AGENTS.md` 是 `ENTRY.md` 的副本或硬链接：同盘 NTFS 上用 `New-Item -ItemType HardLink`，跨盘或不支持硬链接时用副本，改完记得同步另一份。
- 仓库内不放 `opencode.jsonc`：provider、模型与 `mcp` 都在全局 `~/.config/opencode/opencode.json`，换机器要重配。
- 常驻入口只写红线、索引和工具差异，每条不超过 3 行；字数上限见 `scripts/doc-budgets.manifest.json`，只降不升，抬上限要在同一改动里写明理由。
- skill 正文只写能力，不写具体工具名。

## 不带的东西

本仓库刻意不收这几类内容，缺了不算遗漏：

- 具体项目的构建命令、编码约定、工程登记规则。它们由使用者的 `01_元信息.md` 与 `ENTRY.md` 自己写。
- 绑定某一个项目的历史决策记录。`notes/` 空目录起步。
- 编辑器与 IDE 配置、本机绝对路径、凭据。
