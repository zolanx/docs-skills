# docs-skills

在目标项目的新会话里输入 `$ask-zolan 我想让订单支持保存草稿`，从需求确认开始。直接输入 `$docs-requirements 确认订单草稿需求` 使用同一访谈流程。

[ask-zolan](skills/ask-zolan/SKILL.md) 根据项目现状选择技能。明确任务时也能直接调用下列入口。

| 场景 | 技能 |
|---|---|
| 目标、范围、验收访谈 | [docs-requirements](skills/docs-requirements/SKILL.md) |
| 状态、字段、校验与双向联动 | [docs-functional](skills/docs-functional/SKILL.md) |
| 数据、接口、事务与恢复 | [docs-design](skills/docs-design/SKILL.md) |
| 系统边界与架构决策 | [docs-architecture](skills/docs-architecture/SKILL.md) |
| 评审指定方案与跨视角一致性 | [docs-review](skills/docs-review/SKILL.md) |
| 新建项目文档或接入已有资料 | [docs-init](skills/docs-init/SKILL.md)、[docs-migrate](skills/docs-migrate/SKILL.md) |
| 排查遗漏、失效链接或过期说明 | [docs-audit](skills/docs-audit/SKILL.md) |
| 按代码或发布变更同步 | [docs-sync](skills/docs-sync/SKILL.md) |
| 升级文档规范 | [docs-upgrade](skills/docs-upgrade/SKILL.md) |
| 写单篇文档或使用原有命令 | [docs-manager](skills/docs-manager/SKILL.md)，提供共享脚本、模板和规范 |

## 组合阶段

- `$ask-zolan 从需求确认到详细设计梳理订单草稿并评审` 依次确认需求、分析业务、编写设计、评审。涉及系统边界时补充架构设计。
- `$ask-zolan 继续订单草稿设计` 从工作项和现有页面恢复未决事项。
- `$ask-zolan 根据现有代码还原订单三视角文档` 从实现与测试还原技术契约和业务行为，单列缺乏依据的产品目标。
- `$docs-audit 仅凭文档能否重建订单提交？` 按[重建检查](skills/docs-manager/standards/rebuild.md)推演并报告缺口。

按[领域工作流](skills/docs-manager/standards/workflow.md)维护 `docs/product/`、`docs/functional/` 和 `docs/design/`。在 `docs/README.md` 按领域链接已有页面。每次迭代调用 `$docs-sync` 核对变更，按需更新受影响的视角。

## 与 ask-matt 一起用

Matt 工程技能按需单独安装。未安装时运行以下命令：

```sh
npx skills@latest add mattpocock/skills
```

装好后首次使用工程流程时运行 `$setup-matt-pocock-skills`，核对已有任务系统、分诊标签和领域目录。沿用项目的任务系统和分诊标签。仅限用户触发的工程技能由 ask-zolan 给出下一条命令。

- `$ask-zolan 规划登录迭代` 会根据需求是否明确，选择澄清、编写规格或拆任务的入口。
- `$ask-zolan 根据登录迭代的实际改动同步文档并检查` 会串联 docs-sync 和 docs-audit。
- 本地迭代按功能存放在 `.scratch/<feature>/spec.md` 和同级 `issues/`。新任务从 `01-topic.md` 开始，已有编号沿用。使用外部跟踪器时直接引用原工作项。
- 领域术语统一维护在根目录 `GLOSSARY.md`。架构决策放在 `docs/adr/`，从 `docs/adr/README.md` 查看生效摘要、每条决策的取舍与替代关系。参见[架构决策总览模板](skills/docs-manager/templates/project/docs/adr/README.md)。

## 交互安装

在普通终端中运行。选择项目安装时，先进入目标项目根目录。

```sh
npx skills@latest add zolanx/docs-skills
```

已有本地源码时，可直接使用本地目录，在目标项目中运行以下命令。

```powershell
npx skills@latest add "D:\Develop\Project\docs-skills"
```

1. 选择本仓库全部 12 个技能并安装在同一范围。工具选择 Codex。
2. 在 **Installation scope** 用方向键选择 **Project** 或 **Global**，按回车确认。
3. 确认安装后，在目标项目的新会话中调用 `$ask-zolan`。

| 范围 | Codex 技能位置 | 适用场景 |
|---|---|---|
| Project | `.agents/skills/` | 将技能随仓库分享给团队 |
| Global | `~/.agents/skills/` | 当前用户安装一次，在多个项目调用 |

两种范围都只在当前目标项目维护文档。全局安装后，每个项目分别执行初始化。已有文档时先执行只读检查。

在 AI 代理或自动化环境中，安装器可能跳过交互。此时可在命令末尾追加 `--project` 或 `--global` 指定范围。

## 本地 npm 包安装到当前项目

在目标项目根目录运行以下命令。需要 Node.js 20+。将文件路径换成实际的 npm 安装包路径。

```powershell
npx --yes --package="D:\Tools\project-docs-skill-0.1.0.tgz" project-docs-skill install
```

需要记录为开发依赖时，可以改用这两条命令。

```powershell
npm install -D "D:\Tools\project-docs-skill-0.1.0.tgz"
npx project-docs-skill install
```

安装目标为当前目录下的 `.agents/skills/`。重复安装会核对已有文件，遇到冲突时保留本地内容并报告路径。打开项目新会话，输入 `$docs-manager 初始化当前项目`。已有文档时先用 `$docs-manager 只读检查当前项目`。

## 使用技能

在项目新会话中输入以下任一请求。

| 需求 | 发送给 AI 的指令 |
|---|---|
| 新项目 | `$docs-manager 初始化当前项目，根据代码填写文档。` |
| 已有项目 | `$docs-manager 只读检查现有文档，给出接入方案。` |
| 只需要一篇 | `$docs-manager 用 API 模板补充订单查询接口，并更新索引。` |
| 交付前 | `$docs-manager 根据本次变更同步文档并检查。` |

离线安装时，把 `skills/` 下全部技能文件夹复制到项目的 `.agents/skills/` 下。已存在同名技能时先比较版本和本地改动。安装只提供工具，首次运行 init 时生成项目文档。

## 文件归属

| 项目内路径 | 内容 |
|---|---|
| `.agents/skills/docs-manager/` | 共享资源与兼容入口，内含规范、模板和脚本 |
| `AGENTS.md` | AI 协作入口，已有规则由 AI 逐项合并 |
| `README.md`、`docs/` 等 | 当前项目的实际文档，直接在项目中维护 |

项目级安装时，可将技能和文档一起纳入项目版本控制。全局安装时，各项目共用工具。更新工具后，按项目需要执行 `$docs-manager upgrade`。文档格式已升级到 2.2.0。旧项目参见[升级步骤](skills/docs-manager/CHANGELOG.md)。

## 选用文档

新项目初始化时生成 [14 份必备文档](skills/docs-manager/templates/project/)。需要单篇时可直接取用[模板](skills/docs-manager/templates/)。团队也可以单独使用[规范](skills/docs-manager/standards/standard.md)。

## 手动运行

在目标项目根目录执行。全局安装时，将下面脚本路径中的 `.agents/` 换为用户目录下的绝对路径。使用 Python 3.10+ 标准库。若 Windows 的 python 命令指向应用商店，可在 PowerShell 中设置 `$docsPy = "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"`，将命令开头的 python 换为 `& $docsPy`。

```powershell
python .agents/skills/docs-manager/scripts/init.py . --dry-run
python .agents/skills/docs-manager/scripts/init.py .
python .agents/skills/docs-manager/scripts/audit.py .
```

初始化只创建缺失文件。新模板中的“待填写”会计入检查报告。填写并复核后重新检查。详见[技能操作说明](skills/docs-manager/SKILL.md)。

在源码根目录运行 `npm test` 验证安装器，运行 `python -m unittest discover -s tests` 验证文档脚本。执行 `npm pack` 生成本地安装包。npm 包版本与文档规范版本分别管理。
