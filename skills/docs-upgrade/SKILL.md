---
name: docs-upgrade
description: 升级 docs-standard 版本或调整已配置项目的文档等级。
---

# 升级文档规范

先读[操作约定](../docs-manager/common.md)，脚本和模板均相对同级 docs-manager 目录 S。缺少资源时提示补装 docs-manager。

在隔离副本中用目标配置执行 [docs-init](../docs-init/SKILL.md)，核对降级时保留的页面及手写差异。目标版本和等级已匹配时直接检查。

比较当前配置、目标 [VERSION](../docs-manager/VERSION)、[版本记录](../docs-manager/CHANGELOG.md) 及两版模板。输出新增、冲突和需人工合并的条目。等级变更也走此流程。先在隔离副本验证目标配置与缺页，再应用已授权变更，最后写入项目版本和等级。复查 [docs-audit](../docs-audit/SKILL.md) 和差异。缺少旧模板时明确标出手写内容待核对，保留原页。
