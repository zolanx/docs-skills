"""Create only missing project files. Existing files belong to the project."""
import argparse
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
VERSION = (BASE / "VERSION").read_text(encoding="utf8").strip()
CONFIG = ".docs-standard.json"
INDEX = "docs/README.md"
ADR_OVERVIEW = "docs/adr/README.md"
LEVELS = {
    "L1": ["README.md", "AGENTS.md", INDEX, "docs/conventions.md"],
    "L2": ["GLOSSARY.md", "docs/product/overview.md", "docs/architecture/overview.md",
           "docs/development/setup.md", "docs/agents/domain.md", "docs/agents/issue-tracker.md",
           ADR_OVERVIEW],
    "L3": ["CHANGELOG.md", "docs/operations/runbook.md",
           "docs/development/testing.md", "docs/governance.md"],
}


def layout(root):
    if not (root / "AGENTS.md").exists() and (root / "CLAUDE.md").is_file():
        return {"AGENTS.md": "CLAUDE.md"}
    return {}


def required(level):
    paths = []
    for tier, additions in LEVELS.items():
        paths.extend(additions)
        if tier == level:
            return paths
    raise ValueError("未知等级，请使用 L1、L2 或 L3")


def settings(root):
    data = json.loads((root / CONFIG).read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or data.get("level") not in list(LEVELS):
        raise ValueError("配置缺少有效的 level")
    if data.get("version") != VERSION:
        raise ValueError(f"项目版本 {data.get('version')}，请使用匹配的工具或执行 upgrade 至 {VERSION}")
    return data["level"]


def render(root, level):
    files = {CONFIG: json.dumps(dict(level=level, version=VERSION), indent=2) + "\n"}
    links = []
    aliases = layout(root)
    for template in required(level):
        name = aliases.get(template, template)
        if name == INDEX:
            continue
        body = (BASE / "templates/project" / template).read_text(encoding="utf8")
        if name == ADR_OVERVIEW and any((root / "docs/adr").glob("[0-9]*.md")):
            body = body.replace("暂无生效的架构决策。", "待填写已有决策的生效摘要和记录表。")
        if name == "AGENTS.md" and level != "L1":
            body += (
                "\n## Agent skills\n"
                "\n### Issue tracker\n\n见 [工作项](docs/agents/issue-tracker.md)。\n"
                "\n### Domain docs\n\n见 [领域语言与决策](docs/agents/domain.md)。\n"
            )
            if (root / "docs/agents/triage-labels.md").is_file():
                body += "\n### Triage labels\n\n见 [分诊标签](docs/agents/triage-labels.md)。\n"
        files[name] = body.replace("{{project}}", root.name)
        target = name[5:] if name.startswith("docs/") else "../" + name
        links.append(f"- [{files[name].splitlines()[0][2:]}]({target})")
    index = (BASE / "templates/project" / INDEX).read_text(encoding="utf8")
    files[INDEX] = index.replace("{{links}}", "\n".join(links)).replace("{{project}}", root.name)
    return files


def initialize(root, level, preview):
    if not root.is_dir():
        raise ValueError("请指定已存在的项目根目录")
    if (root / CONFIG).exists():
        current = settings(root)
        if level and current != level:
            raise ValueError("等级变更请通过 upgrade 核对差异")
        level = current
    if not level:
        raise ValueError("首次初始化请指定 --level L1、L2 或 L3")
    files = render(root, level)
    for name in files:
        path = root / name
        if not path.resolve().is_relative_to(root) or path.is_symlink():
            raise ValueError(f"路径指向链接或项目外部 {name}")
        if path.exists() and not path.is_file():
            raise ValueError(f"目标被目录占用 {name}")
    for name, body in files.items():
        path = root / name
        if path.exists():
            print("保留", name)
        elif preview:
            print("拟新增", name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            try:
                with path.open("x", encoding="utf8", newline="\n") as output:
                    output.write(body)
                print("新增", name)
            except FileExistsError:
                print("保留", name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--level", choices=LEVELS)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        initialize(args.project.resolve(), args.level, args.dry_run)
    except (ValueError, OSError, RuntimeError) as exc:
        parser.exit(2, f"{exc}\n")
