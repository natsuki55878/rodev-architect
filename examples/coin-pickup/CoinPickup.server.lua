--!strict
-- Location: ServerScriptService/CoinPickup.server.lua
-- Setup: Tag coin BaseParts with "Coin" using CollectionService.
-- Each coin may have a positive integer CoinValue attribute.

local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")

local COIN_TAG = "Coin"
local DEFAULT_VALUE = 1

local collected: {[BasePart]: boolean} = {}
local touchConnections: {[BasePart]: RBXScriptConnection} = {}

local function getCoinsValue(player: Player): IntValue?
	local leaderstats = player:FindFirstChild("leaderstats")
	if not leaderstats then
		return nil
	end

	local coins = leaderstats:FindFirstChild("Coins")
	if coins and coins:IsA("IntValue") then
		return coins
	end

	return nil
end

local function getPlayerFromHit(hit: BasePart): Player?
	local character = hit:FindFirstAncestorOfClass("Model")
	if not character then
		return nil
	end

	return Players:GetPlayerFromCharacter(character)
end

local function connectCoin(instance: Instance)
	if not instance:IsA("BasePart") then
		warn("Coin tag must be applied to a BasePart:", instance:GetFullName())
		return
	end

	local coin = instance
	if touchConnections[coin] then
		return
	end
	touchConnections[coin] = coin.Touched:Connect(function(hit: BasePart)
		if collected[coin] or not coin:IsDescendantOf(workspace) then
			return
		end

		local player = getPlayerFromHit(hit)
		if not player then
			return
		end

		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not humanoid or humanoid.Health <= 0 then
			return
		end

		local coins = getCoinsValue(player)
		if not coins then
			warn(("Coin pickup skipped for %s: create leaderstats/Coins (IntValue) first"):format(player.Name))
			return
		end

		local rawValue = coin:GetAttribute("CoinValue")
		local value = if typeof(rawValue) == "number" then rawValue else DEFAULT_VALUE
		if value < 1 or value > 100000 or value % 1 ~= 0 then
			warn("Ignoring invalid CoinValue on", coin:GetFullName())
			return
		end

		collected[coin] = true
		coins.Value += value
		coin:Destroy()
	end)
end

for _, coin in CollectionService:GetTagged(COIN_TAG) do
	connectCoin(coin)
end

CollectionService:GetInstanceAddedSignal(COIN_TAG):Connect(connectCoin)
CollectionService:GetInstanceRemovedSignal(COIN_TAG):Connect(function(instance)
	if instance:IsA("BasePart") then
		local connection = touchConnections[instance]
		if connection then
			connection:Disconnect()
			touchConnections[instance] = nil
		end
		collected[instance] = nil
	end
end)
