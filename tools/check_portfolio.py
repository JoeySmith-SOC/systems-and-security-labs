"""Check the opt-in index consumed by the public portfolio site."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def validate(data, root=ROOT):
    if set(data) != {"version", "labs"} or data["version"] != 1:
        raise ValueError("Expected portfolio index v1")
    entries = data["labs"]
    if not isinstance(entries, list) or len(entries) > 32:
        raise ValueError("Invalid publication list")
    seen = set()
    for entry in entries:
        if set(entry) != {"slug", "title", "summary", "reviewed"} or entry["reviewed"] is not True:
            raise ValueError("Only reviewed public text is allowed")
        slug = entry["slug"]
        if not re.fullmatch(r"[a-z][a-z0-9-]{1,47}", slug) or slug in seen:
            raise ValueError("Invalid or duplicate lab folder")
        seen.add(slug)
        for field, limit in (("title", 60), ("summary", 145)):
            value = entry[field]
            if (value != value.strip() or not 4 <= len(value) <= limit
                    or not re.fullmatch(r"[A-Za-z0-9 ,.'()+&-]+", value)
                    or re.search(r"\w\.\w|\d{7}", value)):
                raise ValueError("Review the public " + field)
        lab = root / "labs" / slug
        if not ((lab / "README.md").is_file() and any((lab / "tests").glob("test_*.py"))
                and any(p.is_file() for p in (lab / "examples").glob("*"))):
            raise ValueError("Missing lab instructions, test or example")
    return len(entries)


if __name__ == "__main__":
    count = validate(json.loads((ROOT / "portfolio/published.json").read_text()))
    print(f"{count} entries passed structural checks. Review all public text manually.")
