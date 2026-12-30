# 标准变更记录

## 1.1.0 · 2026-12-30

L2 新增必备决策索引，共 11 份必备文档。L1 为 4 份，L3 为 15 份。具体 ADR 按需创建。

从 1.0.0 升级时，先在项目副本中验证以下步骤。

1. L2 若缺少 `docs/decisions/README.md`，复制[索引模板](templates/project/docs/decisions/README.md)。已有决策时，按编号链接原文并标出状态。沿用现有 ADR 存放位置。
2. L2 在 `docs/README.md` 补上 `[决策索引](decisions/README.md)`。已有入口时复用原链接。
3. 所有等级将 `.docs-standard.json` 中的 version 改为 `1.1.0`，再用新版 audit.py 检查。通过后将对应改动应用到项目并复查。

需要回退时恢复原配置和导航，保留已写入的决策内容，使用 1.0.0 工具。

## 1.0.0 · 2026-12-30

首版提供 L1 至 L3、单一 AGENTS.md 入口、七份专题模板、分级项目模板、三个示例和 docs-manager 五种操作。初始化与结构检查使用 Python 标准库。

旧项目首次接入采用 migrate。后续每个版本记录新增规则、受影响路径、迁移与回退方法。
