# Prototype Script Review

Reviewed before any execution.

## Collectible.server.lua

- Runs as a server Script in ServerScriptService.
- Creates only a local prototype Part, ProximityPrompt, and leaderstats value.
- No network requests, dynamic code loading, third-party requires, persistence, purchases, or destructive edits.
- Checks the triggering Player, character root, living Humanoid, server-measured distance, and IntValue type.
- Uses a server-side claim lock and disables the prompt during the shared collectible cooldown.
- Remaining test risk: this is not a substitute for live exploit testing or Studio multiplayer verification.

## CollectibleUI.client.lua

- Runs as a LocalScript in StarterPlayerScripts.
- Creates one local ScreenGui and label; reads only the replicated Coins IntValue.
- Uses bounded WaitForChild calls and handles missing data with a visible fallback.
- Makes no RemoteEvent calls and does not award or mutate currency.
- Remaining test risk: device layout and replication timing require Studio testing.

## Execution status

Static review completed. No Roblox Studio/Rustudio session or Luau/Selene/Lune executable was available in the current environment, so neither script was executed. Runtime behaviour remains unverified until the manual test in README.md is run in a disposable Studio place.
