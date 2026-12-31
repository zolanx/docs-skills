---
name: docs-upgrade
description: 按当前文档规范升级已有项目的文档结构和导航。
---

# 升级文档规范

先读[操作约定](../docs-manager/common.md)，脚本和模板均相对同级 docs-manager 目录 S。缺少资源时提示补装 docs-manager。

对照目标 [VERSION](../docs-manager/VERSION)、[版本记录](../docs-manager/CHANGELOG.md) 和项目模板，列出缺页、冲突和需人工合并的内容。结构和内容已匹配时直接检查。

在隔离副本中执行 [docs-init](../docs-init/SKILL.md)，合并导航并保留手写内容。用 [docs-audit](../docs-audit/SKILL.md) 验证后应用已授权变更，复查项目差异和审计结果。缺少旧模板时标出待核对的手写内容。
