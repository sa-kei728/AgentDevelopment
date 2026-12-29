"""Checks the documents: the translations have the same shape, and links and named sections exist.

Run it in any folder: python3 scripts/check_docs.py
It compares the numbers of headings, rows, list items, and lines of code, and not the meaning.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE = re.compile(r"^ *```[^\n]*\n(.*?)^ *```", re.DOTALL | re.MULTILINE)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
SHAPE = {
    "headings of level 2": r"^## ",
    "headings of level 3": r"^### ",
    "rows of tables": r"^\|",
    "list items": r"^ *(?:-|\d+\.) ",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def prose(text: str) -> str:
    """The text without blocks of code and comments."""
    return COMMENT.sub("", CODE.sub("", text))


def shape(text: str) -> dict[str, int]:
    counts = {name: len(re.findall(rule, prose(text), re.MULTILINE)) for name, rule in SHAPE.items()}
    lines = [line for block in CODE.findall(text) for line in block.splitlines()]
    # A translation may have its own comments in the code.
    counts["lines of code"] = sum(1 for line in lines if not line.strip().startswith("#"))
    return counts


def translations(root: Path) -> list[tuple[Path, Path]]:
    """English documents and their translations. A project that is not bilingual has none."""
    pairs = []
    if (root / "README.ja.md").exists():
        pairs.append((root / "README.md", root / "README.ja.md"))
    if (root / "docs/ja").is_dir():
        folder = root / "docs/ja"
        pairs += [(root / "docs" / path.relative_to(folder), path) for path in sorted(folder.rglob("*.md"))]
    return pairs


def check_translations(root: Path) -> list[str]:
    problems = []
    for english, japanese in translations(root):
        name = japanese.relative_to(root).as_posix()
        if not english.exists():
            problems.append(f"{name}: the English document is missing")
            continue
        other = shape(read(japanese))
        problems += [
            f"{name}: {other[key]} {key}, but {count} in English"
            for key, count in shape(read(english)).items()
            if other[key] != count
        ]
    return problems


def anchors(text: str) -> set[str]:
    """The anchors that GitHub makes from the headings."""
    seen: dict[str, int] = {}
    found = set()
    for heading in re.findall(r"^#+ +(.+?) *$", prose(text), re.MULTILINE):
        label = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()
        slug = re.sub(r"[^\w\- ]", "", label).replace(" ", "-")
        number = seen.get(slug, 0)
        seen[slug] = number + 1
        found.add(f"{slug}-{number}" if number else slug)
    return found


def link_problem(path: Path, link: str) -> str:
    """What is wrong with a link, or nothing."""
    if re.match(r"[a-z]+:", link):
        return ""
    name, _, anchor = link.partition("#")
    target = path.parent / name if name else path
    if not target.exists():
        return "the file does not exist"
    if anchor and target.suffix == ".md" and anchor not in anchors(read(target)):
        return "the heading does not exist"
    return ""


def documents(root: Path) -> list[Path]:
    folders = [root / "docs", root / ".github", root / ".claude/skills"]
    return sorted(root.glob("*.md")) + [path for folder in folders for path in sorted(folder.rglob("*.md"))]


def check_links(root: Path) -> list[str]:
    problems = []
    for path in documents(root):
        for link in re.findall(r"\]\(([^)\s]+)\)", prose(read(path))):
            problem = link_problem(path, link)
            if problem:
                problems.append(f"{path.relative_to(root).as_posix()}: {link}: {problem}")
    return problems


def check_sections(root: Path) -> list[str]:
    """Sections of docs/rules.md that AGENTS.md names in words, and not with a link."""
    rules = root / "docs/rules.md"
    if not rules.exists():
        return []
    headings = re.findall(r"^#+ +(?:\d+\. )?(.+?) *$", prose(read(rules)), re.MULTILINE)
    named = re.findall(r'`docs/rules\.md` says (?:more )?under "([^"]+)"', read(root / "AGENTS.md"))
    return [f'AGENTS.md: docs/rules.md has no section "{name}"' for name in named if name not in headings]


def main() -> int:
    problems = check_translations(ROOT) + check_links(ROOT) + check_sections(ROOT)
    for problem in problems:
        print(problem)
    print(f"{len(problems)} problems" if problems else "The documents are fine")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
