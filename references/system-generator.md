# Gameplay system generator

RoDev Architect v0.5 adds `scripts/generate_system.py`, which creates a small, editable server-side gameplay system and a setup README.

## Supported systems

| System | Generated behaviour | Required setup |
| --- | --- | --- |
| `obby-checkpoints` | Ordered checkpoint progression and respawn at the current stage | Numbered BaseParts under `Workspace/Checkpoints` |
| `tycoon-purchase` | Server-validated one-time purchase, per-player plot assignment, and plot-relative item placement | Purchase pads, `Workspace/TycoonPlots` anchor parts, matching ServerStorage templates, and an existing Coins value |
| `simulator-reward` | Prompt-based activity reward with a server cooldown | ActivityStation part and existing Coins value |
| `driving-spawn` | Spawn/remove one player-owned vehicle model | StarterCar model in ServerStorage/Vehicles and VehicleSpawn part |

## Usage

Preview a system:

```bash
python scripts/generate_system.py --system driving-spawn --name "Drift Garage" --dry-run
```

Generate it:

```bash
python scripts/generate_system.py --system driving-spawn --name "Drift Garage"
```

Other system keys are `obby-checkpoints`, `tycoon-purchase`, and `simulator-reward`. Output defaults to `generated-systems/`. Existing destination folders are never overwritten.

## Roblox Studio verification

Use [`docs/studio-test-checklist.md`](../docs/studio-test-checklist.md) to record manual tests for tycoon placement, coins, vehicle spawning, and obby checkpoints. The checklist intentionally leaves actual results blank until a person runs each test in Roblox Studio.

## Safety and adaptation

- All generated scripts are server-side. Client UI and input are intentionally out of scope.
- Tycoon purchase prices, currency and ownership are checked on the server. The template assumes an existing server-created `leaderstats/Coins` IntValue.
- Simulator rewards are granted by the server with a per-player cooldown. The sample is a simple repeatable activity, not an anti-cheat system.
- Checkpoint stages are accepted sequentially; this sample does not persist progress across sessions.
- Vehicle spawning is server-triggered and tracks one active model per player. It does not implement driving controls, seat logic, physics, collision filtering, or network ownership.
- The generator writes files only. It does not create Roblox Instances, modify a live Studio/Rustudio place, or certify that a generated script compiles.
- Review paths, object classes, gameplay rules, and edge cases before copying into a real place. Test in a separate place first.
