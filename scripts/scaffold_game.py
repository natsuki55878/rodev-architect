#!/usr/bin/env python3
"""Create a safe, editable Roblox starter layout for a supported game genre."""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
import unicodedata
from pathlib import Path

GENRES = {
    "obby": {
        "title": "Obby",
        "loop": "Reach checkpoints, overcome obstacles, and finish the course.",
        "systems": ["Checkpoint progression", "Fall/respawn handling", "Stage completion"],
        "next": "Add checkpoint parts and a server-owned checkpoint progression system.",
    },
    "tycoon": {
        "title": "Tycoon",
        "loop": "Earn currency, purchase unlocks, and expand a player-owned base.",
        "systems": ["Server-owned currency", "Purchase validation", "Base ownership"],
        "next": "Define server-owned purchase IDs, prices, prerequisites, and base ownership.",
    },
    "simulator": {
        "title": "Simulator",
        "loop": "Perform an activity, earn progression, and unlock new goals.",
        "systems": ["Server-owned progression", "Upgrade catalogue", "Reward validation"],
        "next": "Choose one core activity and define server-calculated rewards and upgrade costs.",
    },
    "driving": {
        "title": "Driving",
        "loop": "Spawn a vehicle, drive a route, and improve driving skill.",
        "systems": ["Vehicle ownership", "Spawn/despawn lifecycle", "Driving input and camera"],
        "next": "Choose a vehicle model and inspect its chassis, constraints, and seat setup before scripting.",
    },
}


def make_slug(value: str) -> str:
    normalized = unicodedata.normalize("NFC", value).casefold()
    slug: list[str] = []
    pending_separator = False
    for character in normalized:
        category = unicodedata.category(character)[0]
        if category in {"L", "M", "N"}:
            if pending_separator and slug:
                slug.append("-")
            slug.append(character)
            pending_separator = False
        else:
            pending_separator = True
    return "".join(slug).strip("-")


def safe_name(value: str) -> str:
    cleaned = "".join(character for character in unicodedata.normalize("NFC", value) if unicodedata.category(character)[0] in {"L", "M", "N"} or character in " _-").strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    if not cleaned:
        raise argparse.ArgumentTypeError("Project name must contain letters or numbers.")
    return cleaned[:48]


def luau_string(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def build_files(name: str, genre: str) -> dict[str, str]:
    info = GENRES[genre]
    config = f'''--!strict
-- ModuleScript: ServerScriptService/GameConfig.lua
-- Keep authoritative gameplay tuning on the server.

local GameConfig = {{
    Name = {luau_string(name)},
    Genre = {luau_string(genre)},
    StartingCoins = 0,
    DebugMode = false,
}}

return table.freeze(GameConfig)
'''
    server = '''--!strict
-- Script: ServerScriptService/GameBootstrap.server.lua
-- This is a small startup check, not the full gameplay implementation.

local config = require(script.Parent:WaitForChild("GameConfig"))
print(("[Game] %s (%s) server booted"):format(config.Name, config.Genre))

-- TODO: Create server-owned systems here, one module at a time.
-- Never accept client-provided currency, rewards, damage, or ownership as truth.
'''
    client = '''--!strict
-- LocalScript: StarterPlayer/StarterPlayerScripts/ClientBootstrap.client.lua
-- Client startup is for presentation and input only.

print("[Game] Client booted")

-- TODO: Add UI and input modules here.
-- Ask the server to perform actions; do not decide authoritative outcomes here.
'''
    gameplay = f'''--!strict
-- Script: ServerScriptService/Gameplay.server.lua
-- Starter notes for the {info["title"]} game loop.
-- Inspect the place and implement one mechanic at a time.

local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
    print(("[Game] %s joined {info["title"]}"):format(player.Name))
end)

-- First implementation target:
-- {info["next"]}
'''
    systems = "\n".join(f"- {item}" for item in info["systems"])
    readme = f'''# {name}

Genre: {info["title"]}

## Core loop
{info["loop"]}

## Starter systems to build
{systems}

## Roblox Studio placement
Copy the generated folders into the matching services in Explorer:

- `ServerScriptService/`: server Script and ModuleScript files.
- `StarterPlayer/StarterPlayerScripts/`: client LocalScripts.

The files are intentionally a foundation, not a finished game. The server bootstrap only loads configuration and prints a startup message. The gameplay script is a planning stub. No DataStores, remotes, vehicle physics, UI, maps, or monetisation are generated.

## First development task
{info["next"]}

Test in a separate place first. Read every generated script and adapt it to the existing project before merging it into a larger experience.
'''
    return {
        "README.md": readme,
        "ServerScriptService/GameConfig.lua": config,
        "ServerScriptService/GameBootstrap.server.lua": server,
        "ServerScriptService/Gameplay.server.lua": gameplay,
        "StarterPlayer/StarterPlayerScripts/ClientBootstrap.client.lua": client,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a Roblox game foundation.")
    parser.add_argument("--genre", required=True, choices=sorted(GENRES))
    parser.add_argument("--name", required=True, type=safe_name)
    parser.add_argument("--output", type=Path, default=Path("generated-games"))
    parser.add_argument("--dry-run", action="store_true", help="List files without writing them.")
    args = parser.parse_args()

    slug = make_slug(args.name)
    if not slug:
        print("Project name must produce a non-empty folder name.", file=sys.stderr)
        return 2
    target = args.output.expanduser() / slug
    files = build_files(args.name, args.genre)

    if args.dry_run:
        print(f"Would create {target}:")
        for relative in files:
            print(f"- {relative}")
        return 0

    if target.exists():
        print(f"Refusing to overwrite existing path: {target}", file=sys.stderr)
        print("Choose a new --name or --output path. Existing files are never replaced.", file=sys.stderr)
        return 2

    staging: Path | None = None
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        staging = Path(tempfile.mkdtemp(prefix=f".{target.name}.tmp-", dir=target.parent))
        for relative, content in files.items():
            destination = staging / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")
        staging.rename(target)
    except OSError as error:
        if staging is not None:
            shutil.rmtree(staging, ignore_errors=True)
        print(f"Could not create starter project: {error}", file=sys.stderr)
        return 1

    print(f"Created {target}")
    print("Copy the generated service folders into the matching Roblox Studio services.")
    print("These are starter files, not a complete playable game.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
