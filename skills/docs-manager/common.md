# 文档操作约定

以用户当前打开的项目根目录为 P，以本文件所在目录为 S。优先使用项目内安装的副本。只操作 P 中的项目资料，模板和脚本从 S 只读加载。排除 .agents/skills/ 下的工具与模板，避免将它们当作项目文档。单仓库含多个独立项目时，以用户指定的子项目为界。

检查 Matt 工程技能是否已安装：项目 `.agents/skills/ask-matt/SKILL.md` 或全局可用技能中有 `ask-matt` 即可。未安装时推荐运行 `npx skills@latest add mattpocock/skills`，装完运行 `$setup-matt-pocock-skills`；说明不装也能完成文档流程，继续当前任务。

读取 P 内已有的 AGENTS.md 和 docs/README.md。按任务查阅[文档规范](standards/standard.md)。以下命令在 S 执行，P 替换为带引号的项目绝对路径，python 使用可用的 Python 3.10+ 解释器。脚本只依赖标准库。找不到解释器时可按模板手工核对，标明未运行的检查。

自动补齐缺页、已核实的代码事实、格式、链接和索引。涉及需求或架构决策的实质修改、删除文档、批量迁移，先提交具体差异供用户确认。保留手写内容和未提交修改。

按项目已有的 AGENTS.md 或 CLAUDE.md 中的 Agent skills 导航读取 docs/agents/ 下的 domain.md、issue-tracker.md 和按需存在的 triage-labels.md。沿用已选跟踪器和分诊标签。领域术语统一使用根目录 GLOSSARY.md，架构决策使用 docs/adr/，总览为 docs/adr/README.md。旧路径按[迁移流程](../docs-migrate/SKILL.md)核对后合并。
