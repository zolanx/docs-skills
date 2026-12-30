# docs-skills

在需要文档管理的项目中安装 `docs-manager`。项目自己的文档、决策和配置随项目提交。安装包只提供通用规则、模板与工具。

## 交互安装

在普通终端中运行。选择项目安装时，先进入目标项目根目录。

```sh
npx skills@latest add zolanx/docs-skills
```

已有本地源码时，可直接使用本地目录，在目标项目中运行以下命令。

```powershell
npx skills@latest add "D:\Develop\Project\docs-skills"
```

1. 如果出现工具选择，选 Codex。
2. 在 **Installation scope** 用方向键选择 **Project** 或 **Global**，按回车确认。
3. 确认安装后，在目标项目的新会话中调用 `$docs-manager`。

| 范围 | Codex 技能位置 | 适用场景 |
|---|---|---|
| Project | `.agents/skills/docs-manager/` | 将技能随仓库分享给团队 |
| Global | `~/.agents/skills/docs-manager/` | 当前用户安装一次，在多个项目调用 |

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

安装目标为当前目录下的 `.agents/skills/docs-manager/`。重复安装会核对已有文件，遇到冲突时保留本地内容并报告路径。打开项目新会话，输入 `$docs-manager 按 L2 初始化当前项目`。已有文档时先用 `$docs-manager 只读检查当前项目`。

## 使用技能

在项目新会话中输入以下任一请求。

| 需求 | 发送给 AI 的指令 |
|---|---|
| 新项目 | `$docs-manager 按 L2 初始化当前项目，根据代码填写文档。` |
| 已有项目 | `$docs-manager 只读检查现有文档，给出接入方案。` |
| 只需要一篇 | `$docs-manager 用 API 模板补充订单查询接口，并更新索引。` |
| 交付前 | `$docs-manager 根据本次变更同步文档并检查。` |

离线安装时，把完整的 `skills/docs-manager` 文件夹复制到项目的 `.agents/skills/` 下。已存在同名技能时先比较版本和本地改动。安装只提供工具，首次运行 init 时生成项目文档。

## 文件归属

| 项目内路径 | 内容 |
|---|---|
| `.agents/skills/docs-manager/` | 独立技能副本，内含规范、模板和脚本 |
| `AGENTS.md` | AI 协作入口，已有规则由 AI 逐项合并 |
| `.docs-standard.json` | 当前项目等级和规范版本 |
| `README.md`、`docs/` 等 | 当前项目的实际文档，直接在项目中维护 |

项目级安装时，可将技能和文档一起纳入项目版本控制。全局安装时，各项目共用工具，分别管理文档格式版本。更新工具后，按项目需要执行 `$docs-manager upgrade`。工具包沿用 1.1.0 文档格式，已采用该格式的项目直接执行 audit。

## 选用文档

[L1 示例](examples/l1/docs/README.md) 含 4 份必备文档。[L2 示例](examples/l2/docs/README.md) 含 11 份，包括架构决策索引。[L3 示例](examples/l3/docs/README.md) 含 15 份。需要单篇时可直接取用[模板](skills/docs-manager/templates/)。团队也可以单独使用[规范](skills/docs-manager/standards/standard.md)。

## 手动运行

在目标项目根目录执行。全局安装时，将下面脚本路径中的 `.agents/` 换为用户目录下的绝对路径。使用 Python 3.10+ 标准库。若 Windows 的 python 命令指向应用商店，可在 PowerShell 中设置 `$docsPy = "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"`，将命令开头的 python 换为 `& $docsPy`。

```powershell
python .agents/skills/docs-manager/scripts/init.py . --level L2 --dry-run
python .agents/skills/docs-manager/scripts/init.py . --level L2
python .agents/skills/docs-manager/scripts/audit.py .
```

初始化只创建缺失文件。新模板中的“待填写”会计入检查报告。填写并复核后重新检查。详见[技能操作说明](skills/docs-manager/SKILL.md)。

在源码根目录运行 `npm test` 验证安装器，运行 `python -m unittest discover -s tests` 验证文档脚本。执行 `npm pack` 生成本地安装包。npm 包版本与文档规范版本分别管理。
