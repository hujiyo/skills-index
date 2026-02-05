"""Fetch ComposioHQ/awesome-claude-skills README and emit skills-index entries."""
from __future__ import annotations

import re
from collections import OrderedDict
from urllib.parse import urlparse

import requests

README_URL = "https://raw.githubusercontent.com/ComposioHQ/awesome-claude-skills/master/README.md"
BULLET_RE = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\) - (.+)$")


def normalize_repo_path(link: str) -> str | None:
    """Convert a README link into owner/repo[/path] form.

    Returns ``None`` when the target无法表示为标准 owner/repo 格式，方便调用方过滤。
    """

    link = link.strip()
    # Local relative paths inside the awesome repo
    if link.startswith("./"):
        path = link[2:].strip("/")
        return f"ComposioHQ/awesome-claude-skills/{path}"

    # Raw GitHub URLs
    if link.startswith("http://") or link.startswith("https://"):
        parsed = urlparse(link)
        if parsed.netloc.lower() != "github.com":
            return None

        parts = [p for p in parsed.path.strip("/").split("/") if p]
        if len(parts) < 2:
            return None

        owner, repo = parts[:2]
        rest = parts[2:]

        # Strip tree/main or blob/main prefices if present
        if rest and rest[0] in {"tree", "blob"} and len(rest) >= 2:
            rest = rest[2:]

        if rest:
            return "/".join([owner, repo] + rest)
        return f"{owner}/{repo}"

    # Already owner/repo format
    if "/" in link:
        return link
    return None


def strip_description(desc: str) -> str:
    desc = desc.strip()
    if "*By" in desc:
        desc = desc.split("*By", 1)[0].strip()
    return desc.rstrip("*").strip()


def fetch_entries() -> OrderedDict[str, list[str]]:
    text = requests.get(README_URL, timeout=30).text
    categories: "OrderedDict[str, list[str]]" = OrderedDict()
    current_category: str | None = None

    for raw_line in text.splitlines():
        line = raw_line.strip()

        if line.startswith("### "):
            current_category = line[4:].strip()
            if current_category not in categories:
                categories[current_category] = []
            continue

        if not line.startswith("- ") or current_category is None:
            continue

        match = BULLET_RE.match(line)
        if not match:
            continue

        name, link, desc = match.groups()
        repo_path = normalize_repo_path(link)
        if not repo_path:
            continue

        description = strip_description(desc)
        entry_line = f"{repo_path}[{description}]"
        categories[current_category].append(entry_line)

    # Remove empty categories if any
    return OrderedDict((cat, lines) for cat, lines in categories.items() if lines)


def main() -> None:
    categories = fetch_entries()
    print("# awesome-claude-skills 自动导入")
    for category, lines in categories.items():
        print(f"~{category}")
        for line in lines:
            print(line)
        print()


if __name__ == "__main__":
    main()
