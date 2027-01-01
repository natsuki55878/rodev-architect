# UI, Input, and Fusion

Load for ScreenGui, responsive layouts, menus, HUDs, input, and reactive UI.

## Native Roblox UI

- Inspect the current UI tree and existing design conventions before adding a framework.
- Prefer layout objects and constraints over manually positioning every child.
- Use scale for adaptable layout proportions, offsets for small deliberate spacing, and size/aspect constraints to bound extremes.
- Use `AutomaticSize` and `AutomaticCanvasSize` where content should drive size; test long text and localization.
- Use `GuiButton.Activated` for cross-platform activation where appropriate.
- Test mouse, touch, keyboard, and gamepad flows when the experience supports them.
- Make text readable at phone sizes. Avoid relying on hover-only affordances or tiny touch targets.
- Keep presentation on the client; validate all meaningful actions on the server.

## Fusion

Fusion is an optional external reactive UI library.

- Install it from the [official Fusion repository](https://github.com/dphfox/Fusion) or its documented package distribution; pin the version and check the matching API documentation.
- Do not copy Fusion's implementation into the skill or assume APIs from a different major/minor version.
- If the project already uses Fusion, follow its existing state, scope, and cleanup conventions.
- If it does not, compare the benefit of introducing it against native Instances and the project's current UI architecture.
- Keep UI state separate from authoritative game state. A client-side Fusion state value is never proof of a server-approved purchase, reward, or unlock.
- Clean up observers, scopes, connections, and temporary Instances when the UI is destroyed.

## Review checklist

- Does the layout survive phone, tablet, desktop, and safe-area changes?
- Are buttons keyboard/gamepad navigable where required?
- Are loading, empty, error, disabled, and success states visible?
- Can repeated clicks create duplicate requests or duplicate UI?
- Is the server still the source of truth for consequential state?

## Current Roblox references

- [UI size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers)
- [GuiObject API](https://create.roblox.com/docs/reference/engine/classes/GuiObject)
- [UIListLayout API](https://create.roblox.com/docs/reference/engine/classes/UIListLayout)
