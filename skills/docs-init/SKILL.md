---
name: docs-init
description: 为新项目建立 L1、L2 或 L3 文档骨架，补齐缺失入口。
---

# 初始化项目文档

先读[操作约定](../docs-manager/common.md)，脚本和模板均相对同级 docs-manager 目录 S。缺少资源时提示补装 docs-manager。

检测已有 Matt 配置。初始化前检查预览是否与现有目录相符。自定义布局与默认路径冲突时按模板手工补缺。保留 Agent skills 区块，按需补入现有任务、领域与分诊文档的链接。已有完整配置可直接复用。

根据规模推荐等级，已有文档体系先盘点，需迁移时转 [docs-migrate](../docs-migrate/SKILL.md)，已完成盘点时直接补缺。运行 `python scripts/init.py P --level L2 --dry-run`，替换为目标等级。核对清单后去掉 --dry-run 执行。逐项比对保留的入口和模板，合并缺少的导航。依据仓库证据填写草稿，列出仍需决定的内容。执行 [docs-audit](../docs-audit/SKILL.md)。
