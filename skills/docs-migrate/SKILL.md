---
name: docs-migrate
description: 为已有文档体系接入统一文档规范，规划旧目录、链接和历史记录迁移。
---

# 接入旧项目

先读[操作约定](../docs-manager/common.md)，脚本和模板均相对同级 docs-manager 目录 S。缺少资源时提示补装 docs-manager。

只读评估时止于映射和风险清单。复用已配置的领域与任务文档，保留历史编号和外部链接。

盘点原目录、入口、历史决策、任务系统和引用，生成旧路径到新路径的映射，标出重复、冲突及回退方法。把旧术语映射中的定义归入根目录 GLOSSARY.md，旧决策归入 docs/adr/。核对重号和引用，维护 docs/adr/README.md 的生效摘要与记录表，同步 docs/agents/domain.md 和文档导航。获得批量迁移确认后分批处理，每批核对正文、引用和差异。复用 [docs-init](../docs-init/SKILL.md) 补缺，审查保留的文件，运行 [docs-audit](../docs-audit/SKILL.md) 并对照原清单逐项交代去向。
