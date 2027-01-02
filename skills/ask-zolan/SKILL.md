---
name: ask-zolan
description: 识别产品需求、业务分析、技术设计或维护任务，按项目现状组合 Zolan 阶段技能，按需衔接 Matt 工程流程。
---

# 选择下一步

先看用户目标、项目入口、已有配置、文档索引和相关改动。优先当前项目安装的技能，其次查全局可用技能。只加载命中项，先读目标 SKILL.md 再解释或执行。保留用户指定的范围、只读要求和原始上下文。

## 从问题选入口

| 用户的处境 | 第一步 |
|---|---|
| 提出想法、希望新增能力、确认目标或验收 | [docs-requirements](../docs-requirements/SKILL.md) 主动确认需求 |
| 状态、权限、字段、业务校验、跨领域联动 | [docs-functional](../docs-functional/SKILL.md) 分析业务行为 |
| 表结构、接口实现、算法、事务和恢复 | [docs-design](../docs-design/SKILL.md) 编写详细设计 |
| 系统组件、服务边界、架构选型 | [docs-architecture](../docs-architecture/SKILL.md) |
| 审阅具体方案、需求遗漏或跨视角冲突 | [docs-review](../docs-review/SKILL.md) |
| “不知道怎么优化” | 只读查看项目现状。文档有缺口时执行 [docs-audit](../docs-audit/SKILL.md)。工程问题按下文匹配 Matt。给出一项有路径证据的优先动作。 |
| 新建项目文档、已有项目接入规范 | 新建走 [docs-init](../docs-init/SKILL.md)，已有资料需整理走 [docs-migrate](../docs-migrate/SKILL.md) |
| 文档缺漏、过时、链接失效 | 先 [docs-audit](../docs-audit/SKILL.md)，用户要求修复时按证据修复并复验 |
| 代码或发布有变化、只写一篇 | 变更走 [docs-sync](../docs-sync/SKILL.md)，术语、架构决策总览等单篇走 [docs-manager](../docs-manager/SKILL.md) |
| 升级文档规范 | [docs-upgrade](../docs-upgrade/SKILL.md) |

用户要求执行时，直接依照选中的技能完成授权工作，交付结果与验证证据。咨询时只给建议。组合任务只串联必要步骤，例如“同步并检查”执行 docs-sync → docs-audit。遇到旧入口按具体子任务处理，避免互相转回。

## 组合与续接

按用户最终交付物选择阶段。明确点名技能时从该技能开始。先判断是提出改动、查询现状还是要求实施。例如“想让订单支持草稿”启动需求确认，“现在草稿会占库存吗”只查证回答，“按已批准规格实现草稿”衔接工程流程。

1. 读取[领域工作流](../docs-manager/standards/workflow.md)和命中阶段的 SKILL.md。直接执行其步骤，与单独调用共用同一流程。缺少阶段时查全局，报告具体缺项。
2. 从需求到设计依次执行 docs-requirements → docs-functional → docs-design → docs-review。涉及系统边界时在详细设计之前插入 docs-architecture。仅请求其中一段时按范围截取。已有可靠产出时复核并跳过已完成的工作。
3. 要求从源码补文档时先由 docs-sync 定位变更，再按 docs-design → docs-functional → docs-requirements 还原，缺少证据的动机留待确认。交付前核对各视角。
4. 传递原始目标、已确认选择、文档路径、证据和未决问题。只在需要决定时等待用户。收到回答或要求继续时从工作项与当前差异恢复，沿用已确认答案。阶段技能直接交接给当前流程，避免递归路由。

## 与 Matt 配合

1. 先查 Matt 工程技能是否已安装：项目 `.agents/skills/ask-matt/SKILL.md` 或全局可用技能中有 `ask-matt` 即可。未安装时推荐运行 `npx skills@latest add mattpocock/skills`，装完运行 `$setup-matt-pocock-skills`；说明文档流程仍可独立完成，继续当前任务。
2. 已安装时读取项目 Agent skills 配置和实际可用的 ask-matt/SKILL.md。首次使用 Matt 工程流程时核对 setup-matt-pocock-skills 的前置要求。缺少配置时给出该入口和项目路径 `GLOSSARY.md` 和 `docs/adr/`。
3. 产品确认优先使用 docs-requirements。用户指定 Matt 访谈时查 grill-with-docs。架构优化查 improve-codebase-architecture，故障查 diagnosing-bugs，迭代规划查 to-spec 与 to-tickets，实施查 implement 或 implement-spec。工程目标模糊时按 ask-matt 的选择规则定位第一步。
4. 核对候选的 SKILL.md 和调用策略。允许自动调用且用户已要求执行时直接执行。仅限用户触发时，给一条可复制的 `$技能名 具体任务`，带上相关文件或任务编号。缺少候选时说明缺项，仍完成可独立执行的文档工作。仅安装本套件也能使用全部文档流程。
5. 遵循 docs/agents/issue-tracker.md。使用本地 Markdown 时，按功能复用 `.scratch/<feature>/spec.md` 和同级 `issues/`，跨功能迭代通过现有跟踪器或链接聚合。外部跟踪器保留原编号和状态。工程完成且需要同步时将实际变更和验收证据交给 docs-sync。
