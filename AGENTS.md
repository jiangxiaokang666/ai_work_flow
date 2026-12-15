# 项目指令

三个工具（OpenCode、Codex、CodeBuddy）共读本文件；换工具或换机器时以这里为准。

## 资产位置

- AI 资产都在 `.agents/`：`skills/`、`notes/`、`scripts/`；目录说明与工具映射见 `.agents/README.md`。
- 本机路径见 `.agents/local/paths.md`，不入库、可选；没配先问，不猜。
- 仓库内不放 `opencode.jsonc`；provider、模型与 `mcp` 配置在全局 `~/.config/opencode/opencode.json`。

## 红线

- 决策记录写进 `.agents/notes/{proposed|implemented|rejected}/<分类>/日期-主题.md`，不放别处。
- 入库一律走单独分支，不直接提交主分支；分支创建与 add、commit、push 都要先等指示。
- 常驻文档改完跑 `python .agents/scripts/verify_doc_budgets.py`，超上限先搬内容出去，不抬天花板。

## 检索

- 查符号、引用、调用链先用索引化检索，最后才用 grep 或 ripgrep 兜底；结论写「相对仓库根路径:行号」。
- 索引结果不是唯一证据，未核实的说法标注「推测」。

## 输出符号

- 只用 ASCII 与中文标点（，。、；：？！「」【】《》（））；不用 `§` `≥` `≤` `→` `←` `✓` `✗`。
- 章节引用写「第 8 节第 6 条」；箭头写 `->`，比较写 `>=`、`<=`，编号用 `1.` 或 `1)`。

## 工具差异

- skill 正文只写能力，不写具体工具名；OpenCode 与 Codex 的对应关系见 `.agents/README.md`。
