---
name: actvox
description: Check the ActVox connection and summarize what this workspace already contains
---

# ActVox status

1. Call the `actvox` MCP tools `doctor` and `capabilities`. If the server is not connected, then tell the user to open **Customize**, find `actvox`, press **Connect**, and sign in. Then stop.
2. If the connection is healthy, then call `get_workspace_tree`. Without `workspace_id` it reads the primary workspace. Follow its cursor until the list is complete, or report the list as partial.
3. Reply with these points:
   - every workspace in `connection.workspaces`, and what this connection can read or write
   - whether ACTVOX.md and DESIGN.md already exist (`standingPages`)
   - the top-level objects that you found

Make no writes.
