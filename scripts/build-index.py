"""Rebuild the report index in README.md from taxonomy/reports.json.

Run from the repo root: python3 scripts/build-index.py
The workflow in .github/workflows/update-report-index.yml runs the same script.
Reports are grouped by the model in taxonomy/reports.json; titles come from each
report's YAML title, newest report first within each model.
"""
from pathlib import Path
import json, re

root = Path(".")
start, end = "<!-- REPORT_INDEX_START -->", "<!-- REPORT_INDEX_END -->"
entries = json.loads((root / "taxonomy/reports.json").read_text(encoding="utf-8"))
reports = sorted(p.as_posix() for p in (root / "reports").glob("*.md"))
by_file = {e["file"]: e for e in entries}
missing = [r for r in reports if r not in by_file]
if missing:
    raise SystemExit("Reports with no taxonomy entry: " + ", ".join(missing))

def title(path):
    text = (root / path).read_text(encoding="utf-8")
    lines = text.split("\n")
    if lines and lines[0] == "---" and "---" in lines[1:]:
        block = lines[1:lines.index("---", 1)]
        for line in block:
            m = re.match(r'^title:\s*"?(.*?)"?\s*$', line)
            if m:
                return m.group(1).replace('\\"', '"')
    h = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    return h.group(1) if h else Path(path).stem

groups = {}
for r in reports:
    groups.setdefault(by_file[r]["model"], []).append(r)
order = sorted(groups, key=str.lower)
sections = []
for model in order:
    items = sorted(groups[model], key=lambda r: by_file[r]["date"], reverse=True)
    links = "\n".join(f"- {by_file[r]['date']}: [{title(r)}]({r})" for r in items)
    sections.append(f"#### {model}\n\n{links}")
block = start + "\n" + "\n\n".join(sections) + "\n" + end
readme = (root / "README.md").read_text(encoding="utf-8")
if start not in readme or end not in readme:
    raise SystemExit("README index markers not found")
readme = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: block, readme, flags=re.S)
(root / "README.md").write_text(readme, encoding="utf-8")
print(f"Indexed {len(reports)} reports under {len(sections)} models.")
