#!/usr/bin/env python3
"""Repository structure audit. Does not compile Luau or connect to Roblox Studio."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "CHANGELOG.md",\n    "references/rustudio-integration.md",\n    "references/studio-workflows.md",
    "agents/openai.yaml",
    "references/luau-patterns.md",
    "references/roblox-services.md",
    "references/remote-events.md",
    "references/ui-development.md",
    "references/performance.md",
]

errors = [f"Missing required file: {p}" for p in REQUIRED if not (ROOT / p).is_file()]
skill = ROOT / "SKILL.md"
if skill.exists():
    content = skill.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append("SKILL.md must begin with YAML frontmatter.")
    if not re.search(r"(?m)^name:\s*rodev-architect\s*$", content):
        errors.append("SKILL.md frontmatter is missing name: rodev-architect.")
    if len(content) < 1500:
        errors.append("SKILL.md is unexpectedly short.")

agent = ROOT / "agents/openai.yaml"
if agent.exists():
    text = agent.read_text(encoding="utf-8")
    for key in ("display_name:", "short_description:", "default_prompt:"):
        if key not in text:
            errors.append(f"agents/openai.yaml is missing {key}")

if errors:
    print("RoDev Architect audit: FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"RoDev Architect audit: PASSED ({len(REQUIRED)} required files checked)")
print("This is a repository-structure check, not a Luau or Studio test.")
