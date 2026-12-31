# Roblox services quick reference

| Service | Typical use | Important boundary |
|---|---|---|
| `Players` | Player lifecycle | Server can manage authoritative player state |
| `ReplicatedStorage` | Shared modules and remotes | Contents replicate to clients; no secrets |
| `ServerScriptService` | Server scripts and modules | Not replicated to clients |
| `ServerStorage` | Server-only assets | Not replicated to clients |
| `StarterGui` | UI templates | Cloned into each player's PlayerGui |
| `StarterPlayer` | Player scripts and character scripts | Client execution locations |
| `TweenService` | Smooth property transitions | Use on the side that owns the presentation |
| `RunService` | Frame and simulation events | Avoid unnecessary per-frame work |
| `DataStoreService` | Persistent data | Server-side; handle failures and throttling |
| `CollectionService` | Tagging instances | Useful for scalable systems |
| `MarketplaceService` | Roblox commerce flows | Validate outcomes server-side; never trust client claims |

Always verify current API details against official Roblox documentation when using unfamiliar or recently changed APIs.
