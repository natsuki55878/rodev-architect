# Example systems

These examples are intentionally small starting points, not drop-in production frameworks.

## Coin pickup

- File: `coin-pickup/CoinPickup.server.lua`
- Class: Script
- Location: `ServerScriptService/CoinPickup.server.lua`
- Setup: Tag each coin BasePart with `Coin` using CollectionService. Optionally set a positive integer `CoinValue` attribute.
- Requirement: Each player must already have `leaderstats/Coins` as an IntValue. This example does not create leaderstats or save currency.

## Inventory service

- File: `inventory/InventoryService.lua`
- Class: ModuleScript
- Location: `ServerScriptService/InventoryService.lua`
- Use: Require it only from server Scripts or server-only ModuleScripts.
- Scope: In-memory item counts with a small server-owned catalogue, stack limit, and unique-item limit.
- Not included: DataStore persistence, UI, tools/equipment, trading, or client remotes.

Before publishing, adapt the item catalogue and limits, add persistence deliberately, and test the system in a separate place. Never expose authoritative inventory mutation directly to the client.
