---
name: actvox
description: Use when the user wants Antigravity to read or update an ActVox workspace — pages, databases, comments, files, or assigned tasks. Uses the actvox MCP server. Inspects first and writes only when the user asked for that change.
---

# ActVox

ActVox is the shared workspace. This Antigravity session reaches it through the `actvox` MCP server at `https://api.actvox.com/mcp`.

## Sign in

The server uses OAuth. The user signs in once: Agent settings → **Customizations** → **Authenticate** next to `actvox`, then approves the workspace on the ActVox page.

Never ask the user for a password, token, or API key in chat. If an `actvox` tool answers that authorization is required, tell the user to authenticate the `actvox` server, then stop.

Do not use the ActVox CLI or a Python client from this plugin. Those are a different transport. If the MCP server is not connected, say so and stop.

## Start

1. Call `doctor`. If it errors, stop and tell the user the ActVox connection is not ready. Do not invent a workspace id.
2. Before the first write, call `capabilities` with `sections` `["capabilities", "powers"]`. Use only tools the result marks as allowed. A read-only request does not need this call: `doctor` already lists the scopes and the workspaces.
3. Before the first write, also call `get_guide` with `skill` `actvox-workspace-operator` and `path` `SKILL.md`: it says how to organize pages, databases, whiteboards, and tasks. Follow that guide. When it names another file, call `get_guide` again with that path. For an interactive HTML page, call `get_guide` with `skill` `actvox-html-artifact`. A read-only request does not need a guide: Read narrowly, below, is the rule for reads.

`doctor` reports standing pages in `standingPages`. `instructions` is ACTVOX.md and `design` is DESIGN.md. `null` means that page does not exist. An existing one describes how this workspace is organized. Read it whole once with `get_instructions` or `get_design`, before your first write in a session. On a repeat check, pass `if_none_match`. For a question about the rules, search it like any page (see Read narrowly). Do not create either page just to look around.

## Writes

A read-only request makes no remote writes. That includes pages, comments, memory, imports, and standing documents.

When the user asked for a specific change, do that change. When they asked to explore or to see options, propose the object and the edit, then wait.

- Create with a new `operation_id`. Retry the same payload with the same id. A different task gets a new id.
- On a conflict, re-read and plan again. Do not overwrite.
- After a write, read the object back. Tell the user what changed, the workspace URL, and one next action on that object.

Archive, share, and publish only when the user asked for that action and `capabilities` allows it.

## Read narrowly

Use the smallest read that settles the question. Stop when an untruncated snippet answers it and no later match overrides it.

- **You know the page:** `get_artifact`, always with `compact: true`. First send `terms`: 1 to 5 rare words that the answer must hold, for all questions about that page in one call, without `view`. Need more than the snippet: read the `section` around it with `view: "markdown"`: it takes a heading's text or section id, not the `blockId` of a match. No match: try other words, then list the headings (`view: "outline"`, `headings_only: true`).
- **You do not know the page:** `search_workspace` with 1 or 2 words, `kinds` and `limit: 5`. If `truncated` is true and the target is not in the results, narrow first: add `tags`, use a rarer word, or add `updated_since`. Then raise `limit` to 15.
- **A status, an owner, a list:** `list_database_rows` with either `q` or `filters`, plus `fields` and `row_view: "minimal"`. A row holds option ids (`todo`), not the labels that people see (`Backlog`). To report a status, read the labels once from the database: `get_artifact` with `kind: "database"` lists each column's `options` as `id` and `label`. A field that is missing from a row is empty, or its name is wrong. Minimal rows hold no ETag: call `get_database_row` before you patch one. A total: `count_database_rows`.
- **What changed:** `list_workspace_changes` with `since` and `view: "compact"`.

Look at every match, not only the first: a later section can replace an older one. If a narrow read does not settle the answer, read more. Read a whole page when the user asks about all of it, or before you rewrite it.

`get_workspace_tree` is for an inventory or a setup, not for a lookup. While a `paging.<kind>.nextCursor` is set, call it again with that `kind` and `cursor`, or say the inventory is partial. Folders have no cursor: if `paging.folder.hasMore` is true, call again with a larger `limit_per_root` (at most 500), or say that the folder list is partial.
