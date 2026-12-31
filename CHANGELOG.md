# Changelog

## [Unreleased]

### Added
- Gameplay system generator for obby checkpoints, tycoon purchases, simulator rewards, and driving vehicle spawn lifecycle.
- Generator tests and expanded CI validation.
- Live Studio intelligence workflow with connection, inspection, scoped-edit, synchronization, and verification guidance.
- Rustudio MCP capability map and disconnected-session fallback.
- Roblox Studio desktop workflow reference.
- GitHub Actions workflow for repository structure checks.
- Specialist skill packages for VFX/SFX, worldbuilding, animation/cutscenes, animation review, and data/tooling.
- Skill package specification, upstream integration catalog, and specialist routing guidance.
- Skill manifest validation in the repository audit.
- No third-party source code, models, effects, or assets were copied into the specialist packages.
- Added runtime warnings when coin-based systems are missing `leaderstats/Coins`.
- Prevented dead characters from collecting tagged coins and cleared vehicle ownership records when vehicles are destroyed externally.
- Added vehicle spawn overlap checks and bounded tycoon item placement to each plot's measured footprint.
- Made both Python generators clean up failed staging writes and preserve Unicode letters and combining marks in folder names.
- Added Python 3.9/3.11 test jobs and Roblox-definition-backed Luau analysis for examples and generated systems.

All notable changes to RoDev Architect are documented here.

## [0.1.0] - 2026-12-31

### Added
- Initial Codex skill for Roblox game development.
- Build, teach, debug, review, design, and audit workflows.
- Roblox Studio desktop and Rustudio workflow guidance.
- References for Luau, Roblox services, RemoteEvent security, UI, and performance.
- Repository structure audit script.

