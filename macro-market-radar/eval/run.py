"""Check the local documents required by the macro radar workflow."""
from pathlib import Path
import re

skill = Path(__file__).resolve().parents[1]
entry = skill / "SKILL.md"
documents = [entry, *sorted((skill / "references").glob("*.md"))]
missing = []
for document in documents:
    for target in re.findall(r"\]\(([^)]+)\)", document.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("#"):
            continue
        if not (document.parent / target.split("#", 1)[0]).is_file():
            missing.append(f"{document.name}: {target}")
if missing:
    raise SystemExit("\n".join(missing))

print("Workflow references resolve. Manual scenarios: eval/replay.md")