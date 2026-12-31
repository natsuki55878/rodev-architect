# Roblox UI development

- Prefer `UDim2.fromScale` for responsive positioning and sizing.
- Use `UIListLayout`, `UIGridLayout`, `UIPadding`, and constraints rather than hand-positioning every element.
- Use `UISizeConstraint` and `UITextSizeConstraint` where appropriate.
- Use `GuiButton.Activated` for mouse, touch, and gamepad-friendly activation.
- Test on a narrow phone aspect ratio and a wide desktop aspect ratio.
- Keep important buttons reachable and readable.
- Avoid tiny text, overlapping controls, and hover-only interactions.
