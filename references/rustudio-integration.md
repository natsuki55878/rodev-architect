# Rustudio MCP integration guide

RoDev Architect can work with Rustudio when its MCP server is connected and the relevant tools are available in the current session.

## Safety-first sequence

1. Check session information and connection state.
2. Inspect the DataModel tree before assuming paths.
3. Read the relevant source and properties.
4. Explain the planned changes and their exact targets.
5. Apply the smallest scoped edits.
6. Check synchronization status when using collaborative/live editing.
7. Read Output and inspect the resulting tree/source.
8. Run a Play test if the environment is connected and the task warrants it.
9. Stop the test session and report what was actually verified.

## Common capability groups

The following are examples of Rustudio MCP actions. Discover the actual names and schemas from the connected server each time; availability can differ.

| Task | Example action |
|---|---|
| Session context | `session_info` |
| Explorer inspection | `get_tree` |
| Property inspection | `get_properties` |
| Source inspection | `get_source`, `grep_scripts` |
| Output inspection | `read_output` |
| Source/property edits | `set_source`, `set_properties` |
| Instance creation/movement | `create_instance`, `move_instance` |
| Diagnostic execution | `run_luau` |
| Play testing | `play`, `stop` |
| Recovery | `undo`, `redo` |

## Important distinctions

- A successful tool call means the operation returned successfully; it does not prove the gameplay feature works.
- Read-only inspection should precede any edit.
- Commands targeting the edit DataModel can modify the project.
- Server/client Play contexts are distinct. Do not run a client-only diagnostic in the server context or vice versa.
- Collaborative editing may require waiting for edits to synchronize and checking for conflicts.
- Do not delete or replace existing objects unless the user explicitly approves the destructive change.

## When Rustudio is disconnected

Stop live operations. Tell the user the connection is unavailable, then provide manual Roblox Studio steps or ask them to reconnect Rustudio before resuming. Never claim to have inspected or tested a disconnected place.
