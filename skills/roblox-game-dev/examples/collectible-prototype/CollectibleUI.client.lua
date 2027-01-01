--!strict
-- Place in StarterPlayer/StarterPlayerScripts as CollectibleUI.client.lua.
-- Reviewed before execution: local-only UI, no external requests or privileged operations.

local Players = game:GetService("Players")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui", 10)
if not playerGui or not playerGui:IsA("PlayerGui") then
	warn("Collectible prototype: PlayerGui was unavailable")
	return
end

local screenGui = Instance.new("ScreenGui")
screenGui.Name = "CollectiblePrototypeHUD"
screenGui.ResetOnSpawn = false
screenGui.Parent = playerGui

local label = Instance.new("TextLabel")
label.Name = "CoinsLabel"
label.AnchorPoint = Vector2.new(0, 0)
label.Position = UDim2.fromScale(0.02, 0.03)
label.Size = UDim2.fromScale(0.24, 0.08)
label.BackgroundColor3 = Color3.fromRGB(28, 32, 42)
label.BackgroundTransparency = 0.12
label.TextColor3 = Color3.fromRGB(255, 255, 255)
label.TextScaled = true
label.Font = Enum.Font.GothamBold
label.Text = "Coins: loading..."
label.Parent = screenGui

local sizeConstraint = Instance.new("UISizeConstraint")
sizeConstraint.MinSize = Vector2.new(120, 36)
sizeConstraint.MaxSize = Vector2.new(260, 64)
sizeConstraint.Parent = label

local textConstraint = Instance.new("UITextSizeConstraint")
textConstraint.MinTextSize = 14
textConstraint.MaxTextSize = 28
textConstraint.Parent = label

local leaderstats = player:WaitForChild("leaderstats", 10)
if not leaderstats then
	label.Text = "Coins: unavailable"
	return
end

local coins = leaderstats:WaitForChild("Coins", 10)
if not coins or not coins:IsA("IntValue") then
	label.Text = "Coins: unavailable"
	return
end

local function updateLabel()
	label.Text = string.format("Coins: %d", coins.Value)
end

updateLabel()
coins:GetPropertyChangedSignal("Value"):Connect(updateLabel)
