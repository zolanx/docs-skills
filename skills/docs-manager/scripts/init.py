"""Create only missing project files. Existing files belong to the project."""
import argparse
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
VERSION = (BASE / "VERSION").read_text(encoding="utf8").strip()
INDEX = "docs/README.md"
ADR_OVERVIEW = "docs/adr/README.md"
REQUIRED = (
    "README.md",
    "AGENTS.md",
    INDEX,
    "docs/conventions.md",
    "GLOSSARY.md",
    "docs/product/overview.md",
    "docs/architecture/overview.md",
    "docs/development/setup.md",
    "docs/agents/domain.md",
    "docs/agents/issue-tracker.md",
    ADR_OVERVIEW,
    "CHANGELOG.md",
    "docs/operations/runbook.md",
    "docs/development/testing.md",
)


def layout(root):
    if not (root / "AGENTS.md").exists() and (root / "CLAUDE.md").is_file():
        return {"AGENTS.md": "CLAUDE.md"}
    return {}


def render(root):
    files = {}
    links = []
    aliases = layout(root)
    for template in REQUIRED:
        name = aliases.get(template, template)
        if name == INDEX:
            continue
        body = (BASE / "templates/project" / template).read_text(encoding="utf8")
        if name == ADR_OVERVIEW and any((root / "docs/adr").glob("[0-9]*.md")):
            body = body.replace("暂无生效的架构决策。", "待填写已有决策的生效摘要和记录表。")
        if name == "AGENTS.md":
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


def initialize(root, preview):
    if not root.is_dir():
        raise ValueError("请指定已存在的项目根目录")
    files = render(root)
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
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        initialize(args.project.resolve(), args.dry_run)
    except (ValueError, OSError, RuntimeError) as exc:
        parser.exit(2, f"{exc}\n")
