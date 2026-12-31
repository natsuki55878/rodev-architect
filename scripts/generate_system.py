#!/usr/bin/env python3
"""Generate one editable, server-authoritative Roblox gameplay system."""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
import unicodedata
from pathlib import Path

SYSTEMS = {
    "obby-checkpoints": {
        "title": "Obby checkpoint progression",
        "setup": """1. Create a folder named Checkpoints in Workspace.
2. Put checkpoint BaseParts inside it and name them with positive stage numbers (1, 2, 3...).
3. Set each checkpoint part's CanTouch property to true.
4. Add this generated Script to ServerScriptService.
5. Test by touching checkpoints in order, then resetting your character.""",
        "code": '''--!strict
-- Script: ServerScriptService/GeneratedSystem.server.lua
-- Setup: Workspace/Checkpoints contains BaseParts named 1, 2, 3, ...
local Players = game:GetService("Players")
local checkpoints = workspace:WaitForChild("Checkpoints")
local touchDebounce: {[Player]: number} = {}

local function getCheckpoint(stage: number): BasePart?
    local part = checkpoints:FindFirstChild(tostring(stage))
    if part and part:IsA("BasePart") then
        return part
    end
    return nil
end

local function setStage(player: Player, stage: number)
    local stats = player:FindFirstChild("leaderstats")
    local value = stats and stats:FindFirstChild("Stage")
    if value and value:IsA("IntValue") then
        value.Value = stage
    end
end

local function getStage(player: Player): number
    local stats = player:FindFirstChild("leaderstats")
    local value = stats and stats:FindFirstChild("Stage")
    if value and value:IsA("IntValue") then
        return value.Value
    end
    return 0
end

local function connectCheckpoint(part: Instance)
    if not part:IsA("BasePart") then return end
    local stage = tonumber(part.Name)
    if not stage or stage < 1 or stage % 1 ~= 0 then
        warn(("Skipping checkpoint with invalid name: %s"):format(part:GetFullName()))
        return
    end

    part.Touched:Connect(function(hit)
        local character = hit:FindFirstAncestorOfClass("Model")
        local player = character and Players:GetPlayerFromCharacter(character)
        if not player or stage <= getStage(player) then return end
        if stage > getStage(player) + 1 then return end

        local now = os.clock()
        if touchDebounce[player] and now - touchDebounce[player] < 0.5 then return end
        touchDebounce[player] = now
        setStage(player, stage)
    end)
end

for _, part in checkpoints:GetChildren() do
    connectCheckpoint(part)
end
checkpoints.ChildAdded:Connect(connectCheckpoint)

local function setupPlayer(player: Player)
    local leaderstats = player:FindFirstChild("leaderstats")
    if not leaderstats then
        leaderstats = Instance.new("Folder")
        leaderstats.Name = "leaderstats"
        leaderstats.Parent = player
    end
    assert(leaderstats, "Failed to create leaderstats folder")
    local stage = leaderstats:FindFirstChild("Stage")
    if not stage then
        stage = Instance.new("IntValue")
        stage.Name = "Stage"
        stage.Value = 0
        stage.Parent = leaderstats
    end

    player.CharacterAdded:Connect(function(character)
        local root = character:WaitForChild("HumanoidRootPart", 10)
        if root and root:IsA("BasePart") then
            local checkpoint = getCheckpoint(getStage(player))
            if checkpoint then
                character:PivotTo(checkpoint.CFrame + Vector3.new(0, 4, 0))
            end
        end
    end)
end

Players.PlayerAdded:Connect(setupPlayer)
Players.PlayerRemoving:Connect(function(player) touchDebounce[player] = nil end)
for _, player in Players:GetPlayers() do setupPlayer(player) end
''',
    },
    "tycoon-purchase": {
        "title": "Tycoon purchase pad",
        "setup": """1. Create Workspace/PurchasePads and put a BasePart inside named StarterDropper.
2. Create Workspace/TycoonPlots and add one BasePart per player plot. Name them Plot1, Plot2, etc. Keep them spaced apart; each part is the plot's placement anchor.
3. Create ServerStorage/TycoonItems and put the model or BasePart to unlock inside named StarterDropper. The plot needs to be at least the largest template's footprint plus 8 studs in both X and Z for one item. Make it larger for multiple items: each grid cell uses the largest template footprint, with 4 studs of edge padding on every side.
4. Add an IntValue named Cost as a child of the purchase pad and set its Value.
5. Create leaderstats/Coins for each player in your existing economy system.
6. Add this generated Script to ServerScriptService. Players are assigned an available plot when they make their first purchase. Items are placed in fixed-size cells based on the largest template and sit on top of the plot.""",
        "code": '''--!strict
-- Script: ServerScriptService/GeneratedSystem.server.lua
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")
local pads = workspace:WaitForChild("PurchasePads")
local plots = workspace:WaitForChild("TycoonPlots")
local itemTemplates = ServerStorage:WaitForChild("TycoonItems")
local ownedFolder = workspace:FindFirstChild("PlayerTycoons") or Instance.new("Folder")
ownedFolder.Name = "PlayerTycoons"
ownedFolder.Parent = workspace

local purchased: {[Player]: {[string]: boolean}} = {}
local playerPlots: {[Player]: BasePart} = {}

local function getPlayerPlot(player: Player): BasePart?
    local existing = playerPlots[player]
    if existing and existing.Parent then
        return existing
    end

    for _, candidate in plots:GetChildren() do
        if candidate:IsA("BasePart") and candidate:GetAttribute("OwnerUserId") == nil then
            candidate:SetAttribute("OwnerUserId", player.UserId)
            playerPlots[player] = candidate
            return candidate
        end
    end
    return nil
end

local function getLargestTemplateFootprint(): number
    local largest = 0
    for _, candidate in itemTemplates:GetChildren() do
        local size: Vector3? = nil
        if candidate:IsA("Model") then
            local _, boundsSize = candidate:GetBoundingBox()
            size = boundsSize
        elseif candidate:IsA("BasePart") then
            size = candidate.Size
        end
        if size then
            largest = math.max(largest, size.X, size.Z)
        end
    end
    return largest
end

local function tryPurchase(player: Player, pad: BasePart)
    local itemId = pad.Name
    local costValue = pad:FindFirstChild("Cost")
    local stats = player:FindFirstChild("leaderstats")
    local coins = stats and stats:FindFirstChild("Coins")
    local template = itemTemplates:FindFirstChild(itemId)
    if not coins or not coins:IsA("IntValue") then
        warn(("Tycoon purchase skipped for %s: create leaderstats/Coins (IntValue) first"):format(player.Name))
        return
    end
    if not costValue or not costValue:IsA("IntValue") or costValue.Value < 0 then return end
    if not template then return end
    if not (template:IsA("Model") or template:IsA("BasePart")) then
        warn(("Tycoon template %s must be a Model or BasePart"):format(template:GetFullName()))
        return
    end
    if purchased[player] and purchased[player][itemId] then return end
    if coins.Value < costValue.Value then return end

    local plot = getPlayerPlot(player)
    if not plot then
        warn(("No free tycoon plot for %s"):format(player.Name))
        return
    end

    local clone = template:Clone()
    local boundsCFrame: CFrame
    local boundsSize: Vector3
    if clone:IsA("Model") then
        boundsCFrame, boundsSize = clone:GetBoundingBox()
    elseif clone:IsA("BasePart") then
        boundsCFrame = clone.CFrame
        boundsSize = clone.Size
    else
        clone:Destroy()
        return
    end
    local boundsOffset = clone:GetPivot():ToObjectSpace(boundsCFrame)
    local playerFolder = ownedFolder:FindFirstChild(tostring(player.UserId))
    if not playerFolder then
        playerFolder = Instance.new("Folder")
        playerFolder.Name = tostring(player.UserId)
        playerFolder.Parent = ownedFolder
    end
    assert(playerFolder, "Failed to create player tycoon folder")

    local itemIndex = #playerFolder:GetChildren()
    local cellSize = getLargestTemplateFootprint()
    if cellSize <= 0 then
        warn("TycoonItems has no valid Model or BasePart templates")
        clone:Destroy()
        return
    end

    local edgePadding = 4
    local minimumPlotSide = cellSize + edgePadding * 2
    local columns = math.floor((plot.Size.X - edgePadding * 2) / cellSize)
    local rows = math.floor((plot.Size.Z - edgePadding * 2) / cellSize)
    if columns < 1 or rows < 1 then
        warn(("Tycoon plot %s is too small for the largest template. Minimum for one item: %.1f x %.1f studs; enlarge it for multiple items."):format(plot.Name, minimumPlotSide, minimumPlotSide))
        clone:Destroy()
        return
    end
    if itemIndex >= columns * rows then
        warn(("Tycoon plot %s is full (%d cells); cannot place another item for %s"):format(plot.Name, columns * rows, player.Name))
        clone:Destroy()
        return
    end
    local itemFootprint = math.max(boundsSize.X, boundsSize.Z)
    if itemFootprint > cellSize then
        warn(("Tycoon item %s exceeds the shared cell size %.1f"):format(itemId, cellSize))
        clone:Destroy()
        return
    end
    local column = itemIndex % columns
    local row = math.floor(itemIndex / columns)
    local localX = -plot.Size.X / 2 + edgePadding + cellSize / 2 + column * cellSize
    local localZ = -plot.Size.Z / 2 + edgePadding + cellSize / 2 + row * cellSize
    local localY = plot.Size.Y / 2 + boundsSize.Y / 2
    local targetBoundsCFrame = plot.CFrame * CFrame.new(localX, localY, localZ)
    local placement = targetBoundsCFrame * boundsOffset:Inverse()
    clone.Parent = playerFolder
    if clone:IsA("Model") then
        clone:PivotTo(placement)
    else
        clone.CFrame = placement
    end

    coins.Value -= costValue.Value
    purchased[player] = purchased[player] or {}
    purchased[player][itemId] = true
    pad:SetAttribute("LastBuyerUserId", player.UserId)
end

local function connectPad(instance: Instance)
    if not instance:IsA("BasePart") then return end
    local prompt = instance:FindFirstChildOfClass("ProximityPrompt")
    if not prompt then
        prompt = Instance.new("ProximityPrompt")
        prompt.ActionText = "Purchase"
        prompt.ObjectText = instance.Name
        prompt.HoldDuration = 0.4
        prompt.Parent = instance
    end
    local activePrompt = prompt :: ProximityPrompt
    activePrompt.Triggered:Connect(function(player)
        tryPurchase(player, instance)
    end)
end

for _, pad in pads:GetChildren() do connectPad(pad) end
pads.ChildAdded:Connect(connectPad)

Players.PlayerRemoving:Connect(function(player)
    purchased[player] = nil
    local plot = playerPlots[player]
    if plot then
        plot:SetAttribute("OwnerUserId", nil)
        playerPlots[player] = nil
    end
    local playerFolder = ownedFolder:FindFirstChild(tostring(player.UserId))
    if playerFolder then
        playerFolder:Destroy()
    end
end)
''',
    },
    "simulator-reward": {
        "title": "Simulator activity reward",
        "setup": """1. Create a Part in Workspace named ActivityStation.
2. Add a ProximityPrompt under the part (or let the script create one).
3. Create leaderstats/Coins for each player in your existing economy system.
4. Add this generated Script to ServerScriptService.
5. Adjust REWARD and COOLDOWN near the top. The server grants rewards and enforces the cooldown.""",
        "code": '''--!strict
-- Script: ServerScriptService/GeneratedSystem.server.lua
local Players = game:GetService("Players")
local station = workspace:WaitForChild("ActivityStation")
local REWARD = 5
local COOLDOWN = 3
local lastClaim: {[Player]: number} = {}

assert(station:IsA("BasePart"), "ActivityStation must be a BasePart")
local prompt = station:FindFirstChildOfClass("ProximityPrompt")
if not prompt then
    prompt = Instance.new("ProximityPrompt")
    prompt.ActionText = "Train"
    prompt.ObjectText = "Activity"
    prompt.HoldDuration = 0.5
    prompt.Parent = station
end

local activePrompt = prompt :: ProximityPrompt
activePrompt.Triggered:Connect(function(player)
    local now = os.clock()
    if lastClaim[player] and now - lastClaim[player] < COOLDOWN then return end
    local stats = player:FindFirstChild("leaderstats")
    local coins = stats and stats:FindFirstChild("Coins")
    if not coins or not coins:IsA("IntValue") then
        warn(("Simulator reward skipped for %s: create leaderstats/Coins (IntValue) first"):format(player.Name))
        return
    end
    lastClaim[player] = now
    coins.Value += REWARD
end)

Players.PlayerRemoving:Connect(function(player) lastClaim[player] = nil end)
''',
    },
    "driving-spawn": {
        "title": "Driving vehicle spawn lifecycle",
        "setup": """1. Put a complete vehicle Model in ServerStorage/Vehicles named StarterCar.
2. Ensure the model has a sensible PrimaryPart set and is assembled correctly.
3. Create a BasePart in Workspace named VehicleSpawn.
4. Add this generated Script to ServerScriptService.
5. Players can use the prompt to spawn one owned vehicle; using it again removes their current vehicle. This does not implement vehicle physics or driving controls.""",
        "code": '''--!strict
-- Script: ServerScriptService/GeneratedSystem.server.lua
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")
local template = ServerStorage:WaitForChild("Vehicles"):WaitForChild("StarterCar")
local spawnPart = workspace:WaitForChild("VehicleSpawn")
local activeVehicles: {[Player]: Model} = {}

assert(template:IsA("Model"), "StarterCar must be a Model")
assert(spawnPart:IsA("BasePart"), "VehicleSpawn must be a BasePart")

local prompt = spawnPart:FindFirstChildOfClass("ProximityPrompt")
if not prompt then
    prompt = Instance.new("ProximityPrompt")
    prompt.ActionText = "Spawn / Remove"
    prompt.ObjectText = "Vehicle"
    prompt.HoldDuration = 0.5
    prompt.Parent = spawnPart
end
local activePrompt = prompt :: ProximityPrompt

local function removeVehicle(player: Player)
    local vehicle = activeVehicles[player]
    activeVehicles[player] = nil
    if vehicle then vehicle:Destroy() end
end

activePrompt.Triggered:Connect(function(player)
    if activeVehicles[player] then
        removeVehicle(player)
        return
    end

    local vehicle = template:Clone() :: Model
    vehicle:SetAttribute("OwnerUserId", player.UserId)
    local boundsCFrame, boundsSize = vehicle:GetBoundingBox()
    local boundsOffset = vehicle:GetPivot():ToObjectSpace(boundsCFrame)
    local offsets = {Vector3.new(0, 0, -8), Vector3.new(12, 0, -8), Vector3.new(-12, 0, -8), Vector3.new(24, 0, -8), Vector3.new(-24, 0, -8), Vector3.new(0, 0, -20)}
    local overlapParams = OverlapParams.new()
    overlapParams.FilterType = Enum.RaycastFilterType.Exclude
    overlapParams.FilterDescendantsInstances = {spawnPart, template}
    local clearPivot: CFrame? = nil
    for _, offset in offsets do
        local centerHeight = spawnPart.Size.Y / 2 + boundsSize.Y / 2 + 0.1
        local candidateBounds = spawnPart.CFrame * CFrame.new(offset.X, centerHeight, offset.Z)
        if #workspace:GetPartBoundsInBox(candidateBounds, boundsSize, overlapParams) == 0 then
            clearPivot = candidateBounds * boundsOffset:Inverse()
            break
        end
    end
    if not clearPivot then
        vehicle:Destroy()
        warn(("No clear vehicle spawn position for %s"):format(player.Name))
        return
    end
    vehicle:PivotTo(clearPivot)
    vehicle.Parent = workspace
    activeVehicles[player] = vehicle
    vehicle.Destroying:Connect(function()
        if activeVehicles[player] == vehicle then
            activeVehicles[player] = nil
        end
    end)
end)

Players.PlayerRemoving:Connect(removeVehicle)
''',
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
        raise argparse.ArgumentTypeError("System name must contain letters or numbers.")
    return cleaned[:48]


def build_files(system: str, name: str) -> dict[str, str]:
    info = SYSTEMS[system]
    readme = f"""# {name}

Generated system: {info['title']}

## Setup

{info['setup']}

## Important limits

This is an editable starter implementation, not a production-ready framework. Review every path and rule against your actual place. It does not save player data between sessions. Test in a separate place before using it in a published experience.
"""
    return {
        "README.md": readme,
        "ServerScriptService/GeneratedSystem.server.lua": info["code"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate one Roblox gameplay system.")
    parser.add_argument("--system", required=True, choices=sorted(SYSTEMS))
    parser.add_argument("--name", required=True, type=safe_name)
    parser.add_argument("--output", type=Path, default=Path("generated-systems"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    slug = make_slug(args.name)
    if not slug:
        print("System name must produce a non-empty folder name.", file=sys.stderr)
        return 2
    target = args.output.expanduser() / slug
    files = build_files(args.system, args.name)

    if args.dry_run:
        print(f"Would create {target}:")
        for path in files:
            print(f"- {path}")
        return 0
    if target.exists():
        print(f"Refusing to overwrite existing path: {target}", file=sys.stderr)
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
        print(f"Could not generate system: {error}", file=sys.stderr)
        return 1

    print(f"Created {target}")
    print("Review the README and adapt the generated Script before testing in Studio.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
