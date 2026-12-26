---
name: actvox
description: Use when the user wants Cursor to read or update an ActVox workspace — pages, databases, comments, files, or assigned tasks. Uses the actvox MCP server. Inspects first and writes only when the user asked for that change.
---

# ActVox

ActVox is the shared workspace. This Cursor session reaches it through the `actvox` MCP server at `https://api.actvox.com/mcp`.

The user signs in to ActVox in the browser when Cursor first connects to the server. Never ask the user for a password, an API key, or a token in chat.

Do not use the ActVox CLI or a Python client from this plugin. Those are a different transport. If the MCP server is not connected, then do step 1 of **Start**.

## Start

1. Call `doctor`. The user must sign in if the `actvox` tools are missing, or if the call asks for a sign-in. If the user must sign in, then tell them to open **Customize**, find `actvox`, press **Connect**, and sign in. Then stop. If `doctor` fails for another reason, then say that the ActVox connection is not ready, and stop. Do not invent a workspace id.

   The plugin is outdated only if the server instructions contain `ACTVOX_PLUGIN_OUTDATED`, or if `doctor` returns `plugin.status` `outdated`. If the plugin is outdated, then tell the user once to update it with `plugin.upgrade`. Then continue, because the old plugin still works.
2. Call `capabilities`. Use only tools the result marks as allowed. A sign-in can cover several workspaces: `connection.workspaces` lists them. If the user did not name one, then ask which one before the first write.
3. For how to organize pages, databases, whiteboards, and tasks, call `get_guide` with `skill` `actvox-workspace-operator` and `path` `SKILL.md`. Follow that guide. When it names another file, call `get_guide` again with that path. For an interactive HTML page, call `get_guide` with `skill` `actvox-html-artifact`.

`doctor` reports standing pages in `standingPages`. `instructions` is ACTVOX.md and `design` is DESIGN.md. `null` means that page does not exist. Read an existing one with `get_instructions` or `get_design`. Do not create either page just to look around.

## Writes

A read-only request makes no remote writes. That includes pages, comments, memory, imports, and standing documents.

When the user asked for a specific change, do that change. When they asked to explore or to see options, propose the object and the edit, then wait.

- Create with a new `operation_id`. Retry the same payload with the same id. A different task gets a new id.
- On a conflict, re-read and plan again. Do not overwrite.
- After a write, read the object back. Tell the user what changed, the workspace URL, and one next action on that object.

Archive, share, and publish only when the user asked for that action and `capabilities` allows it.

## Looking around

`get_workspace_tree` lists the workspace. Follow its cursor until the tree is complete, or say the inventory is partial. `search_workspace` finds a known title. Neither call is a reason to create objects.
