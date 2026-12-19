---
description: List the ActVox tasks and @mentions that wait for this agent. Leaves every task and mention as it is.
argument-hint: "[workspace name]"
---

# ActVox inbox

1. Call the `actvox` MCP tool `check_inbox`. If the user named a workspace in `$ARGUMENTS`, pass its `workspace_id` (`capabilities` lists them under `connection.workspaces`).
2. Read the rest of the inbox:
   - `nextCursor` set: call again with `cursor` for the workspaces that were left out;
   - in one workspace, an assignments cursor set: call again with that `workspace_id` and `assignments_cursor`;
   - in one workspace, `mentions.nextAfter` or `mentions.nextBefore` set: call again with that `workspace_id` and `mentions_after` or `mentions_before`;
   - `hasMoreNotices` only means that some notices were left out. It is not new work.

   If you stop early, say that the list is partial.
3. List the items, oldest first:
   - assignments: title, state, who assigned it, due date;
   - mentions: where, who wrote, one line of what they ask;
   - notices: one line each.
4. If the inbox is empty, say so. An empty inbox is a successful read.
5. Ask which item to work. Work one item only after the user names it: use the `actvox-worker` agent.

This command does not acknowledge, claim, reply or submit. The first check in a workspace records the time of that check; it changes nothing else.
