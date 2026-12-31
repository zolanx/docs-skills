"""Read-only structural checks for managed Markdown documents."""
import sys
sys.dont_write_bytecode = True

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from init import ADR_OVERVIEW, CONFIG, INDEX, LEVELS, VERSION, layout, required, settings

LINK = re.compile(r'(!?)\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+"[^"]*")?\s*\)')
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def content_lines(body):
    fence = None
    for number, line in enumerate(body.splitlines(), 1):
        marker = re.match(r"^\s*(```+|~~~+)", line)
        if marker:
            token = marker[1]
            if not fence:
                fence = token
            elif token.startswith(fence):
                fence = None
        elif not fence:
            yield number, re.sub(r"`[^`]*`", "", line)


def audit(root, level):
    if not root.is_dir():
        raise ValueError("请指定项目根目录")
    findings = []
    if (root / CONFIG).exists():
        current = settings(root)
        if level and current != level:
            raise ValueError("指定等级与项目配置冲突")
        level = current
    else:
        findings.append(f"缺少 {CONFIG}")
        level = level or "L1"
    aliases = layout(root)
    paths = {root / aliases.get(name, name) for name in required(level)}
    for path in sorted(paths):
        if not path.is_file():
            findings.append(f"缺少 {path.relative_to(root)}")
    paths.update(root.glob("*.md"))
    paths.update((root / "docs").rglob("*.md"))
    graph = {}
    for path in sorted(paths):
        if not path.is_file():
            continue
        name = path.relative_to(root)
        if not path.resolve().is_relative_to(root):
            findings.append(f"外部链接文件 {name}")
            continue
        if name.parts[:2] == ("docs", "archive"):
            continue
        if name.parts[0] == "docs":
            valid = all(NAME.fullmatch(part) for part in name.parts[1:-1])
            if not valid or (path.name != "README.md" and not NAME.fullmatch(path.stem)):
                findings.append(f"命名 {name}")
        body = path.read_text(encoding="utf-8-sig")
        if not body.strip() or "待填写" in body or "{{project}}" in body or "{{links}}" in body:
            findings.append(f"内容待补全 {name}")
        edges = graph[path.resolve()] = set()
        for number, line in content_lines(body):
            for image, enclosed, plain in LINK.findall(line):
                url = enclosed or plain
                parsed = urlsplit(url)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                raw = unquote(parsed.path)
                base = root if raw.startswith("/") else path.parent
                target = (base / raw.lstrip("/")).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    findings.append(f"断链或越界 {name}:{number} → {url}")
                elif not image:
                    edges.add(target / "README.md" if target.is_dir() else target)
    overview = (root / ADR_OVERVIEW).resolve()
    index = (root / INDEX).resolve()
    if overview in graph and overview not in graph.get(index, set()):
        findings.append(f"请在 {INDEX} 链接架构决策总览 {ADR_OVERVIEW}")
    for page in sorted(graph):
        if page.parent == overview.parent and page.name != "README.md" and page not in graph.get(overview, set()):
            findings.append(f"架构决策总览未登记 {page.relative_to(root)}")
    pending = [index]
    seen = set()
    while pending:
        page = pending.pop()
        if page not in seen:
            seen.add(page)
            pending.extend(graph.get(page, set()) - seen)
    for page in sorted(graph.keys() - seen):
        if page.is_relative_to(root / "docs"):
            findings.append(f"索引不可达 {page.relative_to(root)}")
    agents = root / aliases.get("AGENTS.md", "AGENTS.md")
    if agents.is_file() and (root / INDEX).resolve() not in graph.get(agents.resolve(), set()):
        findings.append(f"请在 {agents.name} 添加指向 docs/README.md 的 Markdown 链接")
    print(f"{level} · v{VERSION} · {len(graph)} 份文档 · {len(findings)} 项待处理")
    for finding in findings:
        print("-", finding)
    return int(bool(findings))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--level", choices=LEVELS)
    args = parser.parse_args()
    try:
        sys.exit(audit(args.project.resolve(), args.level))
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(2, f"{exc}\n")
