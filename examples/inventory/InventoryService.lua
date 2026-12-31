--!strict
-- Location: ServerScriptService/InventoryService.lua
-- This in-memory example is server-only. Persistence and remotes are intentionally separate.

local Players = game:GetService("Players")

local InventoryService = {}

local MAX_UNIQUE_ITEMS = 24
local MAX_STACK = 999

local ITEM_CATALOGUE: {[string]: boolean} = {
	wood = true,
	stone = true,
	iron_ore = true,
}

type Inventory = {[string]: number}
local inventories: {[Player]: Inventory} = {}

local function getInventory(player: Player): Inventory
	local inventory = inventories[player]
	if not inventory then
		inventory = {}
		inventories[player] = inventory
	end
	return inventory
end

function InventoryService.AddItem(player: Player, itemId: string, amount: number): (boolean, string)
	if typeof(itemId) ~= "string" or not ITEM_CATALOGUE[itemId] then
		return false, "Unknown item."
	end
	if typeof(amount) ~= "number" or amount % 1 ~= 0 or amount < 1 or amount > MAX_STACK then
		return false, "Invalid amount."
	end

	local inventory = getInventory(player)
	local current = inventory[itemId] or 0
	if current == 0 then
		local uniqueCount = 0
		for _ in inventory do
			uniqueCount += 1
		end
		if uniqueCount >= MAX_UNIQUE_ITEMS then
			return false, "Inventory is full."
		end
	end
	if current + amount > MAX_STACK then
		return false, "Stack limit exceeded."
	end

	inventory[itemId] = current + amount
	return true, "Item added."
end

function InventoryService.RemoveItem(player: Player, itemId: string, amount: number): (boolean, string)
	if typeof(itemId) ~= "string" or not ITEM_CATALOGUE[itemId] then
		return false, "Unknown item."
	end
	if typeof(amount) ~= "number" or amount % 1 ~= 0 or amount < 1 or amount > MAX_STACK then
		return false, "Invalid amount."
	end

	local inventory = getInventory(player)
	local current = inventory[itemId] or 0
	if current < amount then
		return false, "Not enough items."
	end

	local remaining = current - amount
	if remaining == 0 then
		inventory[itemId] = nil
	else
		inventory[itemId] = remaining
	end
	return true, "Item removed."
end

function InventoryService.GetSnapshot(player: Player): Inventory
	local snapshot: Inventory = {}
	for itemId, amount in getInventory(player) do
		snapshot[itemId] = amount
	end
	return snapshot
end

function InventoryService.ClearPlayer(player: Player)
	inventories[player] = nil
end

Players.PlayerRemoving:Connect(InventoryService.ClearPlayer)

return InventoryService
