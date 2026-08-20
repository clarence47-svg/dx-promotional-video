#!/usr/bin/env python3
"""Validate the local promotional-video workflow package without network or external tools."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "promo-video-workflow": "N0",
    "promo-video-planning": "N1",
    "promo-video-outline": "N2",
    "generate-script-keyframes": "N3",
    "crafting-libtv-video-prompts": "N4",
    "promo-video-editing": "N6",
}
REQUIRED_ROOT_FILES = (
    ".codex-plugin/plugin.json",
    "README.md",
    "PROJECT_CHECKLIST.md",
    "CONTRIBUTING.md",
    "Install-In-ClaudeCode.md",
    "LICENSE",
    "references/workflow-contract.md",
    "references/manual-confirmation-gates.md",
    "references/video-generation-node.md",
    "assets/README.md",
)


def error(errors: list[str], message: str) -> None:
    errors.append(message)


def read_text(path: Path, errors: list[str]) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        error(errors, f"cannot read {path.relative_to(ROOT)}: {exc}")
        return ""


def check_manifest(errors: list[str]) -> None:
    path = ROOT / ".codex-plugin/plugin.json"
    if not path.is_file():
        error(errors, "missing .codex-plugin/plugin.json")
        return
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        error(errors, f"invalid plugin manifest: {exc}")
        return
    if manifest.get("name") != "telecom-promo-video-workflow":
        error(errors, "plugin manifest name is incorrect")
    if manifest.get("skills") != "./skills/":
        error(errors, "plugin manifest skills path must be ./skills/")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
        error(errors, "plugin manifest version must use strict semver")
    interface = manifest.get("interface")
    if not isinstance(interface, dict):
        error(errors, "plugin manifest interface is missing")
    elif not interface.get("defaultPrompt"):
        error(errors, "plugin manifest interface.defaultPrompt is missing")
    icon = interface.get("composerIcon") if isinstance(interface, dict) else None
    if icon and not (ROOT / str(icon).removeprefix("./")).is_file():
        error(errors, f"plugin composerIcon does not exist: {icon}")


def check_skill(name: str, gate: str, errors: list[str]) -> None:
    skill_dir = ROOT / "skills" / name
    skill_path = skill_dir / "SKILL.md"
    metadata_path = skill_dir / "agents" / "openai.yaml"
    if not skill_path.is_file():
        error(errors, f"missing {skill_path.relative_to(ROOT)}")
        return
    text = read_text(skill_path, errors)
    frontmatter = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not frontmatter:
        error(errors, f"{skill_path.relative_to(ROOT)} has no YAML frontmatter")
    else:
        name_match = re.search(r"^name:\s*(.+)$", frontmatter.group(1), re.MULTILINE)
        description_match = re.search(r"^description:\s*(.+)$", frontmatter.group(1), re.MULTILINE)
        if not name_match or name_match.group(1).strip() != name:
            error(errors, f"{name}/SKILL.md frontmatter name mismatch")
        if not description_match or not description_match.group(1).strip():
            error(errors, f"{name}/SKILL.md description missing")
    if "[TODO" in text or "Use -" in text:
        error(errors, f"{name}/SKILL.md contains a placeholder or malformed skill call")
    if not metadata_path.is_file():
        error(errors, f"missing {metadata_path.relative_to(ROOT)}")
    if gate not in text and name != "promo-video-workflow":
        error(errors, f"{name}/SKILL.md does not declare confirmation gate {gate}")


def check_workflow_contract(errors: list[str]) -> None:
    path = ROOT / "skills/promo-video-workflow/SKILL.md"
    text = read_text(path, errors)
    for marker in ("N0", "N1", "N2", "N3", "N4", "N5", "N6", "awaiting_confirmation", "confirmed"):
        if marker not in text:
            error(errors, f"workflow contract is missing {marker}")
    if "confirmation_required: true" not in text:
        error(errors, "workflow contract does not require manual confirmation")
    if "edit_substatus" not in text:
        error(errors, "workflow contract is missing edit_substatus")


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED_ROOT_FILES:
        if not (ROOT / relative).exists():
            error(errors, f"missing root file: {relative}")
    check_manifest(errors)
    for name, gate in SKILLS.items():
        check_skill(name, gate, errors)
    check_workflow_contract(errors)
    if errors:
        print("PROJECT VALIDATION FAILED")
        for item in errors:
            print(f"- {item}")
        return 1
    print(f"PROJECT VALIDATION PASSED: {len(SKILLS)} skills, manual gates N0-N6, plugin manifest and docs checked")
    print("No network, browser, video editor, renderer, or external API was called.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
