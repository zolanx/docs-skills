---
name: ask-zolan
description: 不知道项目该先优化哪里、如何选择文档或工程技能，或要串联文档与 Matt 工程流程时使用。
---

# 选择下一步

先看用户目标、项目入口、已有配置、文档索引和相关改动。优先当前项目安装的技能，其次查全局可用技能。只加载命中项，先读目标 SKILL.md 再解释或执行。保留用户指定的范围、只读要求和原始上下文。

## 从问题选入口

| 用户的处境 | 第一步 |
|---|---|
| “不知道怎么优化” | 只读查看项目现状。文档有缺口时执行 [docs-audit](../docs-audit/SKILL.md)。工程问题按下文匹配 Matt。给出一项有路径证据的优先动作。 |
| 新建项目文档、已有项目接入规范 | 新建走 [docs-init](../docs-init/SKILL.md)，已有资料需整理走 [docs-migrate](../docs-migrate/SKILL.md) |
| 文档缺漏、过时、链接失效 | 先 [docs-audit](../docs-audit/SKILL.md)，用户要求修复时按证据修复并复验 |
| 代码或发布有变化、只写一篇 | 变更走 [docs-sync](../docs-sync/SKILL.md)，术语、架构决策总览等单篇走 [docs-manager](../docs-manager/SKILL.md) |
| 升级文档规范 | [docs-upgrade](../docs-upgrade/SKILL.md) |

用户要求执行时，直接依照选中的技能完成授权工作，交付结果与验证证据。咨询时只给建议。组合任务只串联必要步骤，例如“同步并检查”执行 docs-sync → docs-audit。遇到旧入口按具体子任务处理，避免互相转回。

## 与 Matt 配合

1. 先查 Matt 工程技能是否已安装：项目 `.agents/skills/ask-matt/SKILL.md` 或全局可用技能中有 `ask-matt` 即可。未安装时推荐运行 `npx skills@latest add mattpocock/skills`，装完运行 `$setup-matt-pocock-skills`；说明文档流程仍可独立完成，继续当前任务。
2. 已安装时读取项目 Agent skills 配置和实际可用的 ask-matt/SKILL.md。首次使用 Matt 工程流程时核对 setup-matt-pocock-skills 的前置要求。缺少配置时给出该入口和项目路径 `GLOSSARY.md` 和 `docs/adr/`。
3. 按本机版本匹配候选。架构优化查 improve-codebase-architecture，故障查 diagnosing-bugs，需求澄清查 grill-with-docs，迭代规划查 to-spec 与 to-tickets，实施查 implement 或 implement-spec。跨阶段或目标模糊时按 ask-matt 的选择规则定位第一步。
4. 核对候选的 SKILL.md 和调用策略。允许自动调用且用户已要求执行时直接执行。仅限用户触发时，给一条可复制的 `$技能名 具体任务`，带上相关文件或任务编号。缺少候选时说明缺项，仍完成可独立执行的文档工作。仅安装本套件也能使用全部文档流程。
5. 遵循 docs/agents/issue-tracker.md。使用本地 Markdown 时，按功能复用 `.scratch/<feature>/spec.md` 和同级 `issues/`，跨功能迭代通过现有跟踪器或链接聚合。外部跟踪器保留原编号和状态。工程完成且需要同步时将实际变更和验收证据交给 docs-sync。
