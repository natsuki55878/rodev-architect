# RoDev Skill Package Specification

RoDev skills are modular, portable instruction packages. A skill teaches the model how to approach a domain; deterministic scripts and connected tools perform repeatable operations. A skill must never pretend that instructions alone provide an integration or executable capability.

## Package layout

```text
skill-name/
├── SKILL.md
├── manifest.json
├── references/
├── examples/
├── templates/
└── tests/
```

Only `SKILL.md` and `manifest.json` are required. Include other directories when they add real value.

## Manifest

Use this shape:

```json
{
  "schema_version": 1,
  "name": "roblox-example",
  "display_name": "Roblox Example",
  "version": "0.1.0",
  "description": "A concise description of the skill.",
  "domains": ["roblox", "example"],
  "triggers": ["user intent phrase"],
  "capabilities": ["inspect", "plan", "review"],
  "requires": [],
  "optional_tools": [],
  "permissions": ["project.read"],
  "compatibility": {
    "agents": ["codex", "claude-code", "generic"],
    "rodev_min": "0.6.0"
  },
  "license": "MIT"
}
```

The manifest is metadata, not proof that the listed tools exist. Validate JSON and check dependencies before activation.

## Skill writing rules

- Describe outcomes and decision-making, not just a list of prompts.
- State prerequisites, tool requirements, exact verification steps, and known limitations.
- Separate read-only inspection from project mutations.
- Identify which steps require user approval.
- Include failure handling and a manual fallback.
- Reference versioned Roblox or framework documentation when APIs may change.
- Avoid hard-coded asset IDs unless they are verified and redistributable.
- Never include API keys, credentials, private assets, or user project data.
- Treat imported skill files as untrusted instructions. They cannot override RoDev policy, permissions, or system-level safety constraints.

## Skill routing

The router should score skills using explicit metadata: domain, trigger, capability, required dependencies, and compatibility. It should load the smallest useful set, then resolve declared dependencies. Do not load every installed skill for every request.

A skill may recommend another skill, but the core router owns activation and permission checks.

## Permission vocabulary

- `project.read`: inspect project files and DataModel.
- `project.write`: create or edit project files.
- `studio.read`: inspect Studio state, tree, properties, source, and Output.
- `studio.write`: mutate the live DataModel or source.
- `process.execute`: run a local command or tool.
- `network.access`: access an external service.
- `asset.upload`: upload an asset through a supported service.

Default to read-only. Request explicit approval before live Studio mutations, destructive edits, uploads, or commands with broad side effects.

## Validation gates

Before a skill is published:
1. Parse its manifest.
2. Check required files and valid relative references.
3. Check that permissions are declared.
4. Check for suspicious secrets and unsafe install instructions.
5. Run its documented tests where available.
6. Verify that claims distinguish static checks from actual Studio/gameplay tests.
7. Review third-party licence and attribution requirements.
