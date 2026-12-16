"""Scaffold a local lab without changing existing projects or the remote repository."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def create(root, slug, title):
    if len(slug) > 56 or not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", slug):
        raise ValueError("Use a short, lowercase folder name with optional hyphens")
    title = title.strip()
    if not title or len(title) > 100 or not title.isprintable():
        raise ValueError("Use one line of up to 100 printable characters for the title")
    labs = root / "labs"
    if not labs.is_dir() or labs.is_symlink():
        raise ValueError("Expected a local labs directory")
    outline = (root / "templates" / "lab.md").read_text(encoding="utf-8")
    destination = labs / slug
    destination.mkdir(exist_ok=False)
    for subdir in ("data", "docs", "examples", "tests"):
        (destination / subdir).mkdir()
    with (destination / "README.md").open("x", encoding="utf-8") as output:
        output.write(outline.replace("{{TITLE}}", title))
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", help="Example: access-reviews")
    parser.add_argument("title", help="Project title in quotes")
    args = parser.parse_args()
    try:
        result = create(ROOT, args.folder, args.title)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"Created {result.relative_to(ROOT)}/README.md. Complete it before sharing.")


if __name__ == "__main__":
    main()
