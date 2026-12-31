# Luau patterns

## Prefer explicit, typed interfaces when they help

```lua
type PlayerData = {
    Coins: number,
    Level: number,
}

local function addCoins(data: PlayerData, amount: number)
    data.Coins += amount
end
```

Do not add types mechanically to tiny examples if they make the lesson harder to follow.

## Avoid legacy scheduling APIs

Prefer `task.wait()` instead of `wait()`, `task.spawn()` instead of `spawn()`, and `task.delay()` instead of `delay()`.

## Handle optional instances

```lua
local folder = workspace:FindFirstChild("Collectibles")
if not folder then
    warn("Collectibles folder is missing")
    return
end
```

Use `WaitForChild` when waiting for replicated setup is expected. Use a timeout when an indefinite wait could conceal a setup mistake.

## Keep functions focused

A function should ideally do one clear job. Use descriptive names such as `awardCoins` or `validatePurchase`, not vague names such as `doThing`.
