# RemoteEvent security checklist

A client remote request is a request, not proof.

For each remote:
- Validate the player from the server-provided `OnServerEvent` argument.
- Validate every additional argument's type and shape.
- Clamp or reject unreasonable numeric values.
- Check distance, ownership, permissions, game phase, and cooldown on the server.
- Rate-limit requests.
- Compute rewards, damage, prices, and inventory changes on the server.
- Return only the information the client needs.
- Handle repeated or out-of-order requests safely.

Never expose secrets or authoritative game state in client scripts.
