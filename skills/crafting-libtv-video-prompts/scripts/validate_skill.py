from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
skill = root / "SKILL.md"
errors = []

if not skill.exists():
    errors.append("SKILL.md missing")
else:
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("YAML frontmatter missing")
    m_name = re.search(r"^name:\s*([^\n]+)$", text, re.M)
    m_desc = re.search(r"^description:\s*([^\n]+)$", text, re.M)
    if not m_name:
        errors.append("name missing")
    elif not re.fullmatch(r"[A-Za-z0-9-]+", m_name.group(1).strip()):
        errors.append("name must contain only letters, numbers, hyphens")
    if not m_desc:
        errors.append("description missing")
    elif not m_desc.group(1).strip().startswith("Use when"):
        errors.append("description should start with 'Use when'")

required = [
    root / "references" / "prompt-playbook.md",
    root / "templates" / "shot-prompt-template.md",
    root / "templates" / "review-checklist.md",
    root / "tests" / "acceptance-cases.md",
]
for p in required:
    if not p.exists():
        errors.append(f"missing: {p.relative_to(root)}")

if errors:
    print("FAIL")
    for e in errors:
        print("-", e)
    sys.exit(1)

print("PASS: skill structure and frontmatter validated")
