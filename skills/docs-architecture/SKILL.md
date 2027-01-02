---
name: docs-architecture
description: 梳理系统架构、组件职责、服务边界和选型取舍，维护架构概览及 ADR。
---

# 架构设计

先读[领域工作流](../docs-manager/standards/workflow.md)，按其范围、权限和交接约定执行。

1. 读取[架构概览模板](../docs-manager/templates/project/docs/architecture/overview.md)、项目架构、已生效决策和领域要求。确定系统范围、外部参与者、关键质量目标与约束。
2. 追踪一条关键链路，标出组件职责、数据归属、通信方式、信任边界和故障传播。核对容量、可用性、一致性与恢复要求的依据。复杂关系用组件图表达。
3. 对需要取舍的边界列出候选、代价、兼容与回退方式。难以撤销的选择按[ADR 模板](../docs-manager/templates/adr.md)和[决策维护规则](../docs-manager/SKILL.md)起草。获批后更新生效摘要、替代关系与索引。
4. 维护 docs/architecture/overview.md 与必要的主题页，链接对应领域设计。核对每条跨组件调用的双方职责、契约及失败处理。

完成条件是能够定位每项系统责任、关键依赖、故障边界和决策依据。交接影响领域实现的约束与待决事项。
