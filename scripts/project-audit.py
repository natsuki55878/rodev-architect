#!/usr/bin/env python3
"""Repository and specialist-skill metadata audit.

This checks repository structure and JSON skill manifests. It does not compile
Luau, execute third-party tools, or connect to Roblox Studio.
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md", "README.md", "LICENSE", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "SECURITY.md", "CHANGELOG.md",
    "agents/openai.yaml",
    "references/luau-patterns.md", "references/roblox-services.md",
    "references/remote-events.md", "references/ui-development.md",
    "references/performance.md", "references/rustudio-integration.md",
    "references/studio-workflows.md", "references/system-recipes.md",
    "references/luau-quality-checks.md", "references/integration-catalog.md",
    "references/skill-authoring.md",
    "examples/README.md", "examples/coin-pickup/CoinPickup.server.lua",
    "examples/inventory/InventoryService.lua",
    "references/game-foundations.md", "examples/game-foundations/README.md",
    "scripts/scaffold_game.py", "tests/test_scaffold_game.py",
    "scripts/generate_system.py", "tests/test_generate_system.py",
    "references/system-generator.md", "examples/system-generator/README.md",
    "skills/roblox-vfx-sfx/SKILL.md", "skills/roblox-vfx-sfx/manifest.json",
    "skills/roblox-worldbuilding/SKILL.md", "skills/roblox-worldbuilding/manifest.json",
    "skills/roblox-animation/SKILL.md", "skills/roblox-animation/manifest.json",
    "skills/roblox-animation-review/SKILL.md", "skills/roblox-animation-review/manifest.json",
    "skills/roblox-data-and-tooling/SKILL.md", "skills/roblox-data-and-tooling/manifest.json",
    ".github/workflows/skill-audit.yml",
]

errors = [f"Missing required file: {path}" for path in REQUIRED if not (ROOT / path).is_file()]

skill = ROOT / "SKILL.md"
if skill.exists():
    content = skill.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append("SKILL.md must begin with YAML frontmatter.")
    if not re.search(r"(?m)^name:\\s*rodev-architect\\s*$", content):
        errors.append("SKILL.md frontmatter is missing name: rodev-architect.")
    if len(content) < 1500:
        errors.append("SKILL.md is unexpectedly short.")

agent = ROOT / "agents/openai.yaml"
if agent.exists():
    content = agent.read_text(encoding="utf-8")
    for key in ("display_name:", "short_description:", "default_prompt:"):
        if key not in content:
            errors.append(f"agents/openai.yaml is missing {key}")

manifest_required = {
    "schema_version", "name", "display_name", "version", "description",
    "domains", "triggers", "capabilities", "requires", "optional_tools",
    "permissions", "compatibility", "license",
}
for path in sorted((ROOT / "skills").glob("*/manifest.json")):
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{path.relative_to(ROOT)} is invalid JSON: {exc}")
        continue
    missing = sorted(manifest_required - manifest.keys())
    if missing:
        errors.append(f"{path.relative_to(ROOT)} missing keys: {', '.join(missing)}")
    if manifest.get("schema_version") != 1:
        errors.append(f"{path.relative_to(ROOT)} has unsupported schema_version.")
    if not (path.parent / "SKILL.md").is_file():
        errors.append(f"{path.parent.relative_to(ROOT)} is missing SKILL.md.")
    for key in ("domains", "triggers", "capabilities", "requires", "optional_tools", "permissions"):
        if key in manifest and not isinstance(manifest[key], list):
            errors.append(f"{path.relative_to(ROOT)} field {key} must be an array.")

if errors:
    print("RoDev Architect audit: FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"RoDev Architect audit: PASSED ({len(REQUIRED)} required files checked; skill manifests valid)")
print("This is a repository/metadata check, not a Luau or Studio test.")
