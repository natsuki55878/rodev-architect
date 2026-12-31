# RoDev Architect

**Plan smarter. Build with guardrails. Test what you ship.**

RoDev Architect is an open-source AI development skill for Roblox creators. It helps AI coding agents plan, build, debug, review, and validate Roblox experiences across Roblox Studio and Rustudio.

> **The direction:** a hybrid AI game builder where models provide creativity and the application provides reliable, tested building blocks.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Platform: Roblox](https://img.shields.io/badge/Platform-Roblox-00A2FF.svg)](https://www.roblox.com/)
[![Language: Luau](https://img.shields.io/badge/Language-Luau-2C2D72.svg)](https://luau.org/)
[![Status: Early development](https://img.shields.io/badge/Status-Early%20development-orange.svg)](#project-status)

---

## The idea

Game development should not depend on a model getting every detail right on the first try.

RoDev Architect is moving toward a **hybrid architecture**:

| Creative AI layer | Reliable application layer |
| --- | --- |
| Interprets the developer's idea | Validates structured plans |
| Proposes layouts and themes | Uses tested building blocks |
| Suggests difficulty and progression | Enforces safety limits and constraints |
| Chooses text, colours, and style | Applies known-good templates |
| Proposes requested changes | Shows a preview and waits for approval |

The model returns a structured plan. The application validates that plan before using it to build anything. This separation is intended to make results more predictable across supported models.

**No model is assumed to work well just because it is connected.** Compatibility must be demonstrated through repeatable tests.

## How the proposed builder works

```text
Developer idea
     |
     v
Requirement analysis
     |
     v
Creative model returns a structured plan
     |
     v
Plan validation and safety checks
     |
     v
Tested templates and building blocks
     |
     v
Preview changes and request approval
     |
     v
Build, test, and report results
```

The builder is a design direction, not a shipped capability. Its implementation remains paused until the current reliability work in [PR #9](https://github.com/natsuki55878/rodev-architect/pull/9) has been tested.

See [the AI Game Builder design](docs/ai-game-builder-design.md) for the proposed architecture, evaluation plan, first UI scope, and release gates.

## What exists today

RoDev Architect already provides an AI-assisted Roblox development workflow and small repository-side generators.

- **Game architecture:** plan features, systems, data flow, and instance hierarchy.
- **Luau engineering:** write readable, modular, idiomatic Luau.
- **Debugging and review:** investigate errors and recommend focused fixes.
- **Responsive UI guidance:** account for desktop, mobile, and gamepad.
- **Networking and security:** keep important decisions server-authoritative and validate client requests.
- **World-building guidance:** plan Roblox instances while preserving existing work.
- **Testing workflow:** prepare practical checks and report what was and was not verified.
- **Beginner teaching:** explain Roblox development step by step.

### Current generators

Create a starter folder for an obby, tycoon, simulator, or driving game:

```bash
python scripts/scaffold_game.py --genre obby --name "Skybound"
```

Generate a focused gameplay system:

```bash
python scripts/generate_system.py --system obby-checkpoints --name "Sky Tower"
```

Both tools support `--dry-run`. They generate starter files; they do not create a complete live Roblox experience or certify gameplay. Review generated code and test it in Studio or Rustudio.

## Proposed first builder experience

The first planned obby experience is intentionally small:

- Stage counter
- Timer
- "You finished!" completion screen

These will be assembled from reviewed UI and script templates rather than arbitrary model-written runtime code. The server will own stage progression, finish validation, and elapsed time. The client will display server-provided state only.

Layouts should use scale-based sizing and be checked at phone and desktop dimensions. Proposed changes should be previewed and approved before they are applied.

## Model support must be measured

A strong model may produce better plans, but a weaker supported model should not be called compatible until evidence says it is.

The planned comparison gives the same obby requests to stronger and weaker candidate models several times each. We will measure:

- Valid structured plans
- Successful builds
- Playable results
- Cost per attempt
- Time to a validated result

A setup test will check whether a model can return a valid plan. If it cannot, the builder should explain the failure clearly instead of pretending the model is supported.

## Supported development environments

| Environment | Workflow |
| --- | --- |
| Roblox Studio desktop | Manual Studio instructions or a connected Studio integration, when available |
| Rustudio | Use available Rustudio MCP actions to inspect and edit the live DataModel |
| Both | Keep project structure and implementation practices portable |

Integrations are optional. The skill only uses tools actually available in the current session. It does not install or configure Studio/Rustudio integrations automatically.

## Install as a Codex skill

1. Download or clone this repository.
2. Copy the repository contents into a `rodev-architect/` folder in your Codex skills directory.
3. Refresh or restart Codex if the skill does not appear.
4. Ask Codex to use **RoDev Architect** for your Roblox development task.

Typical user-level location:

```text
~/.codex/skills/rodev-architect/
```

On Windows:

```text
%USERPROFILE%\.codex\skills\rodev-architect\
```

Check your Codex version's current documentation if your install location differs.

## Engineering principles

1. Inspect the existing project before editing.
2. Preserve unrelated scripts, objects, and user work.
3. Keep server-authoritative logic on the server.
4. Treat client requests as untrusted and validate them server-side.
5. Validate model output before it reaches a builder.
6. Use small, testable changes rather than unnecessary rewrites.
7. Show proposed changes and obtain approval before applying them.
8. Never claim a test passed unless it was actually run.
9. Report failed, skipped, and unverified checks honestly.
10. Never expose credentials, private assets, or secrets in client code or public commits.

## Run repository checks

Requires Python 3.9 or later:

```bash
python -m unittest discover -s tests -v
python scripts/project-audit.py
```

These checks validate repository-side Python tooling and repository structure. They do not compile Luau or certify Roblox gameplay.

## Project status

**Early development.** Existing skill guidance and generators are available, while the hybrid AI Game Builder remains a proposed design. Roblox Studio gameplay results must be recorded from real test runs.

The current priority is to finish and validate [PR #9](https://github.com/natsuki55878/rodev-architect/pull/9). The builder stays paused until that work has passed its required checks. No production-readiness or zero-bug guarantee is made.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. Keep examples original, tested where possible, and safe to redistribute.

## License and independence

Released under the [MIT License](LICENSE).

RoDev Architect is an independent community project. It is not affiliated with, endorsed by, or an official product of OpenAI or Roblox. Roblox, Roblox Studio, Codex, and related names belong to their respective owners.
