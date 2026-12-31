# RoDev Architect

**An open-source Codex skill for building, debugging, reviewing, and testing Roblox experiences.**

RoDev Architect helps AI coding agents work like careful Roblox developers: inspect the project first, make scoped Luau changes, respect client/server boundaries, validate remotes, and verify behaviour in Roblox Studio or Rustudio when tools are available.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Roblox](https://img.shields.io/badge/Platform-Roblox-00A2FF.svg)](https://www.roblox.com/)
[![Luau](https://img.shields.io/badge/Language-Luau-2C2D72.svg)](https://luau.org/)

## Why RoDev Architect?

Roblox projects are more than scripts. A good implementation must account for where code runs, how instances are organised, how clients communicate with the server, how mobile UI behaves, and whether the feature actually works in Play mode.

RoDev Architect provides a repeatable workflow for those decisions.

## Capabilities

- **Game architecture:** plan features, systems, data flow, and instance hierarchy.
- **Luau engineering:** write readable, modular, idiomatic Luau.
- **Debugging:** trace errors to their cause and provide focused fixes.
- **UI development:** create responsive interfaces for desktop, mobile, and gamepad.
- **Networking & security:** design RemoteEvents with server-side validation.
- **World building:** plan and edit Roblox instances while preserving existing work.
- **Performance reviews:** identify likely bottlenecks and recommend measured improvements.
- **Testing:** prepare and run practical checks, then report what was and was not verified.
- **Beginner teaching:** explain Roblox development step by step without overwhelming the learner.


## Specialist skill library

Focused packages cover VFX/SFX, worldbuilding, animation/cutscenes, animation review, and data/tooling. Each package contains a `SKILL.md` and `manifest.json`. See [the skill package specification](references/skill-authoring.md) and [the upstream integration catalog](references/integration-catalog.md).

**Permission limitation:** manifest `permissions` values are descriptive metadata only. This repository does not currently include a runtime permission-enforcement engine. They do not technically prevent an agent or tool from reading, writing, executing commands, or accessing the network. Agents must still follow their host platform's permission controls and request approval for consequential actions. Do not treat a manifest entry as an enforced security boundary.

## Supported environments

| Environment | Workflow |
| --- | --- |
| Roblox Studio desktop | Manual Studio instructions or a connected Studio integration, when available |
| Rustudio | Use available Rustudio MCP actions to inspect and edit the live DataModel |
| Both | Keep project structure and implementation practices portable |

Integrations are optional. The skill must only use tools that are actually available in the current session; it does not install or configure Studio/Rustudio integrations automatically.

## Install as a Codex skill

1. Download or clone this repository.
2. Copy the `rodev-architect/` skill folder into your Codex skills directory.
3. Restart or refresh Codex if the skill does not appear.
4. Ask Codex to use **RoDev Architect** for your Roblox development task.

Typical user-level location:

```text
~/.codex/skills/rodev-architect/
```

On Windows:

```text
%USERPROFILE%\.codex\skills\rodev-architect\
```

The repository root itself is the skill folder, so copy this repository's contents into `rodev-architect/` under the skills directory. Check your Codex version's current documentation if your install location differs.

## Repository layout

```text
.
├── SKILL.md
├── README.md
├── LICENSE / CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md
├── CHANGELOG.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── luau-patterns.md / luau-quality-checks.md
│   ├── performance.md / remote-events.md / roblox-services.md
│   ├── rustudio-integration.md / studio-workflows.md / ui-development.md
│   ├── game-foundations.md / system-generator.md / system-recipes.md
│   └── skill-authoring.md / integration-catalog.md
├── examples/
│   ├── coin-pickup/ / inventory/
│   ├── game-foundations/ / system-generator/
│   └── README.md
├── scripts/
│   ├── scaffold_game.py
│   ├── generate_system.py
│   └── project-audit.py
├── tests/
│   ├── test_scaffold_game.py
│   └── test_generate_system.py
├── skills/
│   ├── roblox-vfx-sfx/
│   ├── roblox-worldbuilding/
│   ├── roblox-animation/
│   ├── roblox-animation-review/
│   └── roblox-data-and-tooling/
└── .github/workflows/
    └── skill-audit.yml
```

## Reusable systems and code-review references

The v0.3 toolkit adds:
- [System recipes](references/system-recipes.md) for coin pickups, inventories, quests, and combat.
- [Luau quality checklist](references/luau-quality-checks.md) for correctness, security, style, persistence, UI, and performance reviews.
- [Coin pickup example](examples/coin-pickup/CoinPickup.server.lua), a small server-authoritative prototype.
- [Inventory service example](examples/inventory/InventoryService.lua), a server-only in-memory ModuleScript.

Read [example setup notes](examples/README.md) before copying code. Examples are starting points, not production-ready frameworks. The inventory example has no persistence or client remotes, and the coin example expects a pre-existing `leaderstats/Coins` value.

## Game foundation generator (v0.4)

Generate a starter folder for an obby, tycoon, simulator, or driving game:

```bash
python scripts/scaffold_game.py --genre driving --name "Drift Lab"
```

Preview without writing:

```bash
python scripts/scaffold_game.py --genre tycoon --name "Mini Tycoon" --dry-run
```

The generator creates a small server/client folder layout and a project README. It refuses to overwrite an existing destination. It does not build a map, vehicle physics, UI, DataStores, remotes, or a finished playable game. See [the game foundations guide](references/game-foundations.md) for exact setup and limitations.

Run the automated checks:

```bash
python -m unittest discover -s tests -v
python scripts/project-audit.py
```

## Gameplay system generator (v0.5)

Generate a focused server-side mechanic for an existing or newly scaffolded game:

```bash
python scripts/generate_system.py --system obby-checkpoints --name "Sky Tower"
```

Supported systems: `obby-checkpoints`, `tycoon-purchase`, `simulator-reward`, and `driving-spawn`. Preview first with `--dry-run`. Each generated folder contains a Script for ServerScriptService and a README with required Workspace/ServerStorage setup. The generator refuses to overwrite an existing folder.

These are starter systems, not complete games. They do not create live Studio instances, client UI, persistent saves, vehicle physics, or a production anti-cheat layer. Review and test the generated code in a separate place. See [the system generator guide](references/system-generator.md) and the [manual Roblox Studio test checklist](docs/studio-test-checklist.md).

## Development quality principles

RoDev Architect follows a few non-negotiable rules:

1. Inspect the existing project before editing.
2. Preserve unrelated scripts, objects, and user work.
3. Keep server-authoritative logic on the server.
4. Treat all client requests as untrusted and validate them server-side.
5. Use small, testable changes rather than unnecessary rewrites.
6. Never claim a test passed unless it was actually run.
7. Never expose credentials, private assets, or secrets in client code or public commits.

## Run the repository audit

Requires Python 3.9 or later. From the repository root:

```bash
python scripts/project-audit.py
```

This checks repository structure and basic skill metadata. It does **not** compile Luau or run a Roblox experience.

## Live Studio intelligence (v0.2)

The skill now includes a live-integration workflow and environment-specific references:
- [Rustudio MCP integration guide](references/rustudio-integration.md)
- [Roblox Studio desktop workflow guide](references/studio-workflows.md)

The Rustudio guide maps common inspection, source editing, property, Output, and Play-mode capabilities. It explicitly requires capability discovery and connection checks before any operation. If the integration is disconnected, the skill falls back to precise manual instructions.

GitHub Actions runs the Python tests on Python 3.9 and 3.11, validates repository structure, and runs `luau-lsp analyze` against the Luau examples and generated gameplay systems using Roblox type definitions. Static analysis catches code-level issues, but it does not execute Roblox Studio or certify gameplay behaviour.

## Roadmap

See [GitHub Issues](https://github.com/natsuki55878/rodev-architect/issues) for planned work. Initial priorities:

- [ ] Validate the skill against Codex's current skill specification.
- [ ] Add reproducible Studio desktop workflows.
- [ ] Document Rustudio MCP setup and supported actions.
- [ ] Add small, tested example systems.
- [ ] Add automated repository and documentation checks.
- [ ] Collect feedback from Roblox developers.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. Please keep examples original, tested where possible, and safe to redistribute.

## Security

Do not publish API keys, access tokens, private place files, or assets you do not have permission to share. See [SECURITY.md](SECURITY.md) for reporting guidance.

## License and status

Released under the [MIT License](LICENSE).

RoDev Architect is an independent community project. It is not affiliated with, endorsed by, or an official product of OpenAI or Roblox. Roblox, Roblox Studio, Codex, and related names belong to their respective owners.

**Current status:** early development. Use it as an assistant workflow guide, and verify all generated code in your own project.


## Upstream projects informing RoDev

RoDev's specialist workflows are informed by the Roblox Studio Agent Plugin, Rojo, Selene, Fusion, ProfileStore, EasyVFX, and the linked community skill projects. The catalog links each upstream project and describes the intended integration. Review upstream documentation and licences before using or redistributing any of their material.
