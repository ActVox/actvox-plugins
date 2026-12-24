---
description: Check the ActVox connection and show what the workspace holds. Changes no pages, tasks or comments.
---

# ActVox status

1. Call the `actvox` MCP tool `doctor`. If it errors, tell the user the connection is not ready: in Claude Code, run `/mcp` and select `actvox`. Then stop.
2. If `doctor` returns `plugin.status` `outdated`, tell the user once that a newer plugin exists, with `plugin.upgrade`.
3. Call `capabilities` with `sections` `["powers"]`. Call `get_workspace_tree`. While a `paging.<kind>.nextCursor` is set, call it again with that `kind` and `cursor`. If you stop early, say that the list is partial.
4. Reply with:
   - the workspace name and link, and who you are in it (`self`);
   - what this connection can read and write;
   - whether ACTVOX.md and DESIGN.md exist (`standingPages`);
   - the top-level sections, folders and databases, by title.
