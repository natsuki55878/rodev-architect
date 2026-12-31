# Game foundations and scaffolding

RoDev Architect can generate a small project layout for four starter genres. The generator creates files only. It does not open Roblox Studio, create Instances in a live DataModel, build a map, or produce a complete game.

## Supported foundations

| Genre | Initial design focus | First real mechanic |
|---|---|---|
| Obby | Stages, checkpoints, respawns | Server-owned checkpoint progression |
| Tycoon | Base ownership, currency, unlocks | Server-validated purchase catalogue |
| Simulator | Core activity, rewards, upgrades | Server-calculated activity reward |
| Driving | Vehicle lifecycle, controls, camera | Inspect and configure an existing vehicle chassis |

## Run the generator

Requires Python 3.9 or later. From the repository root:

```bash
python scripts/scaffold_game.py --genre driving --name "Drift Lab"
```

Other genre values are `obby`, `tycoon`, and `simulator`.

Choose a different output folder:

```bash
python scripts/scaffold_game.py --genre obby --name "Sky Steps" --output ./prototypes
```

Preview the files without writing:

```bash
python scripts/scaffold_game.py --genre tycoon --name "Mini Tycoon" --dry-run
```

The generator refuses to overwrite an existing project folder. It does not have a force-overwrite option.

## Generated layout

```text
project-name/
├── README.md
├── ServerScriptService/
│   ├── GameConfig.lua
│   ├── GameBootstrap.server.lua
│   └── Gameplay.server.lua
└── StarterPlayer/
    └── StarterPlayerScripts/
        └── ClientBootstrap.client.lua
```

Copy the generated service folders into the matching Roblox Studio services. The `GameConfig.lua` file is a ModuleScript, the two server files are Scripts, and `ClientBootstrap.client.lua` is a LocalScript.

## Safety and project-preservation rules

- Generate into a new folder, not inside an existing live project unless the destination is new.
- Inspect the existing place before adapting generated code.
- Keep authoritative state, rewards, purchases, and progression on the server.
- Do not add RemoteEvents until a real client-server interaction is required.
- Never assume a vehicle model is ready to drive. Inspect its chassis, constraints, seats, and ownership model first.
- Add persistence only after the in-memory gameplay rules are tested.
- Do not call a generated foundation a playable game.

## Validation

Run:

```bash
python -m unittest discover -s tests -v
python scripts/project-audit.py
```

These checks validate the Python generator and repository structure. They do not compile Luau or verify gameplay in Roblox Studio/Rustudio.
