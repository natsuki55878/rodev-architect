--!strict
-- Place in ServerScriptService as Collectible.server.lua.
-- Reviewed before execution: no external requests, dynamic loading, persistence, or destructive operations.

local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

local function setupPlayer(player: Player)
	local existingStats = player:FindFirstChild("leaderstats")
	local leaderstats: Folder

	if existingStats then
		if not existingStats:IsA("Folder") then
			warn("Collectible prototype: leaderstats must be a Folder")
			return
		end
		leaderstats = existingStats
	else
		leaderstats = Instance.new("Folder")
		leaderstats.Name = "leaderstats"
		leaderstats.Parent = player
	end

	local existingCoins = leaderstats:FindFirstChild("Coins")
	if existingCoins then
		if not existingCoins:IsA("IntValue") then
			warn("Collectible prototype: leaderstats.Coins must be an IntValue")
		end
		return
	end

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Value = 0
	coins.Parent = leaderstats
end

Players.PlayerAdded:Connect(setupPlayer)

for _, player in Players:GetPlayers() do
	setupPlayer(player)
end

local existingCollectible = Workspace:FindFirstChild("PrototypeCollectible")
local collectible: BasePart

if existingCollectible then
	assert(existingCollectible:IsA("BasePart"), "PrototypeCollectible must be a BasePart")
	collectible = existingCollectible
else
	local part = Instance.new("Part")
	part.Name = "PrototypeCollectible"
	part.Anchored = true
	part.CanCollide = false
	part.Size = Vector3.new(2, 2, 2)
	part.Position = Vector3.new(0, 3, 0)
	part.Color = Color3.fromRGB(255, 213, 0)
	part.Parent = Workspace
	collectible = part
end

local existingPrompt = collectible:FindFirstChildOfClass("ProximityPrompt")
local prompt: ProximityPrompt

if existingPrompt then
	prompt = existingPrompt
else
	local newPrompt = Instance.new("ProximityPrompt")
	newPrompt.ActionText = "Collect"
	newPrompt.ObjectText = "Token"
	newPrompt.HoldDuration = 0
	newPrompt.MaxActivationDistance = 10
	newPrompt.Parent = collectible
	prompt = newPrompt
end

local claimed = false
local respawnSeconds = 5

prompt.Triggered:Connect(function(player: Player)
	if claimed or not prompt.Enabled or player.Parent ~= Players then
		return
	end

	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")

	if not root or not root:IsA("BasePart") or not humanoid or humanoid.Health <= 0 then
		return
	end

	local allowedDistance = prompt.MaxActivationDistance + 2
	if (root.Position - collectible.Position).Magnitude > allowedDistance then
		return
	end

	local leaderstats = player:FindFirstChild("leaderstats")
	local coins = leaderstats and leaderstats:FindFirstChild("Coins")
	if not coins or not coins:IsA("IntValue") then
		return
	end

	claimed = true
	prompt.Enabled = false
	collectible.Transparency = 1
	collectible.CanQuery = false
	coins.Value += 1

	task.delay(respawnSeconds, function()
		if not collectible.Parent then
			return
		end

		collectible.Transparency = 0
		collectible.CanQuery = true
		prompt.Enabled = true
		claimed = false
	end)
end)
