---
name: docs-manager
description: 按模板编写单篇项目文档、ADR、API、调研、交接或发布记录。兼容原有 docs-manager 命令。
---

# 文档模板与旧入口

先读[操作约定](common.md)。旧指令按目标读取同级技能的 SKILL.md 并执行，传递原项目路径、范围和只读限制。

| 指令 | 技能 |
|---|---|
| init、初始化 | [docs-init](../docs-init/SKILL.md) |
| audit、检查 | [docs-audit](../docs-audit/SKILL.md) |
| sync、同步 | [docs-sync](../docs-sync/SKILL.md) |
| migrate、迁移 | [docs-migrate](../docs-migrate/SKILL.md) |
| upgrade、升级规范 | [docs-upgrade](../docs-upgrade/SKILL.md) |
| 需求确认、产品功能说明 | [docs-requirements](../docs-requirements/SKILL.md) |
| 业务分析、功能详细说明 | [docs-functional](../docs-functional/SKILL.md) |
| 技术实现、领域详细设计 | [docs-design](../docs-design/SKILL.md) |
| 系统架构与边界 | [docs-architecture](../docs-architecture/SKILL.md) |
| 方案评审、跨视角核对 | [docs-review](../docs-review/SKILL.md) |

遇到组合请求按用户顺序串联。缺少所需技能时提示从同一版本补装。单篇文档直接按下文处理。

## 按需添加单篇文档

用户仅请求某类文档时，先查找现有权威页面，优先更新它。新建页面从以下模板选择，替换占位内容并修正相对链接。长期页面加入项目索引，临时工作按本项目任务系统存放。

- 新建架构决策时先核对编号，用 [ADR](templates/adr.md) 编写 `docs/adr/NNNN-topic.md`，发布前确认决策内容。按[总览模板](templates/project/docs/adr/README.md)维护 `docs/adr/README.md`，同步生效摘要、状态、取舍和替代关系，并从 `docs/README.md` 链接总览。
- 领域文档按[领域工作流](standards/workflow.md)和上表阶段技能维护。
- 接口与发布使用 [API](templates/api.md) 或 [发布记录](templates/release.md)。
- 补项目基础页面时按目标路径读取 [项目模板](templates/project/)。

## 临时工作文档

已有规格或任务优先更新原工作项。发布规格优先用 Matt 的 `to-spec`，拆分任务优先用 `to-tickets`。先核对对应 SKILL.md 的调用限制，仅限用户触发时给出带任务上下文的可复制命令。仅写草稿或对应技能不可用时，使用下表简版格式。

按[文档规范](standards/standard.md)存放。新文档以主题为标题，标明草稿状态，按内容组织以下字段。

| 类型 | 必填内容 |
|---|---|
| 规格 | 使用场景与范围、验收条件与边界、未决问题 |
| 本地任务 | `Status: draft`、`Blocked by: none`（有依赖时填阻塞任务编号）、目标、验收步骤、验收证据、`## Comments` |
| 交接 | 已完成事项及证据、阻塞与未验证项、下一步命令和预期结果 |
| 调研 | 问题与范围、来源与发现、结论及局限 |
