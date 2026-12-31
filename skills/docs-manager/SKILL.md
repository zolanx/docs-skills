---
name: docs-manager
description: 按模板编写单篇项目文档、ADR、API、调研、交接或发布记录。兼容原有 docs-manager 命令。
---

# 文档模板与旧入口

先读[操作约定](common.md)。旧指令按目标读取同级技能的 SKILL.md 并执行，传递原项目路径、等级、范围和只读限制。

| 指令 | 技能 |
|---|---|
| init、初始化 | [docs-init](../docs-init/SKILL.md) |
| audit、检查 | [docs-audit](../docs-audit/SKILL.md) |
| sync、同步 | [docs-sync](../docs-sync/SKILL.md) |
| migrate、迁移 | [docs-migrate](../docs-migrate/SKILL.md) |
| upgrade、升级或变更等级 | [docs-upgrade](../docs-upgrade/SKILL.md) |

遇到组合请求按用户顺序串联。缺少所需技能时提示从同一版本补装。单篇文档直接按下文处理。

## 按需添加单篇文档

用户仅请求某类文档时，先查找现有权威页面，优先更新它。新建页面从以下模板选择，替换占位内容并修正相对链接。保留当前项目等级。长期页面加入项目索引，临时工作按本项目任务系统存放。

- 新建架构决策时先核对编号，用 [ADR](templates/adr.md) 编写 `docs/adr/NNNN-topic.md`，发布前确认决策内容。按[总览模板](templates/project/docs/adr/README.md)维护 `docs/adr/README.md`，同步生效摘要、状态、取舍和替代关系，并从 `docs/README.md` 链接总览。
- 接口与发布使用 [API](templates/api.md) 或 [发布记录](templates/release.md)。
- 开发使用 [规格](templates/spec.md) 和 [任务](templates/issue.md)。
- 会话切换或调研使用 [交接](templates/handoff.md) 或 [调研](templates/research.md)。
- 补项目基础页面时按目标路径读取 [项目模板](templates/project/)。
