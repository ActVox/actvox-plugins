---
name: actvox
description: Use when the person wants Hermes to read or update an ActVox workspace — pages, databases, comments, files or assigned tasks. Uses the actvox MCP server. Inspects first and writes only the change the person asked for.
---

# ActVox

ActVox is the team's shared workspace. Hermes reaches it through the `actvox` MCP server at
`https://api.actvox.com/mcp`. Hermes names its tools `mcp__actvox__<tool>`. When Tool Search
is on, search for `actvox` plus the action, for example `actvox check inbox`.

Hermes holds the sign-in (OAuth). Never ask the person for a password, code, key or token.
Never print one.

For workspace reads and writes, use the MCP server only. The `actvox` CLI on this machine is
for the inbox gate. Do not use it for writes.

## Start

1. Call `doctor`. If it fails, tell the person the ActVox connection is not ready and stop.
   The person can run `/actvox status` to see the fix. Do not invent a workspace id.
   `doctor` returns `plugins.hermes.latest`. `/actvox status` compares it with this plugin's
   version and prints the update command when a newer plugin exists. If it does, tell the
   person once. Then continue: the old plugin still works.
2. Before the first write, call `capabilities` with `sections` `["capabilities", "powers"]`.
   Use only the tools it allows. A read-only request does not need this call: `doctor`
   already lists the scopes and the workspaces.
3. Before the first create or change of a page, database or whiteboard, call `get_guide` with
   skill `actvox-workspace-operator` and path `SKILL.md`: it says how to organize them. Follow
   that guide. When it names another file, call `get_guide` again with that path. For an
   interactive HTML page, call `get_guide` with skill `actvox-html-artifact`. A read-only
   request does not need a guide: "Read narrowly" below is the rule for reads.

`doctor` lists standing pages in `standingPages`: `instructions` is ACTVOX.md and `design` is
DESIGN.md. Read an existing one whole, once, with `get_instructions` or `get_design` before
you write in that workspace. On a repeat check, pass its last `etag` as `if_none_match`. Do
not create either page only to look around.

## Writes

A read-only request makes no remote writes: no pages, comments, memory, imports or standing documents.

When the person asks for a specific change, make that change. When they ask to explore or
to see options, propose the object and the edit, then wait.

- Give each create a new `operation_id`. Retry the same payload with the same id.
- On a conflict, read the object again and plan again. Do not overwrite.
- After a write, read the object back. Tell the person what changed, the workspace URL, and
  one next action on that object.

Archive, share and publish only when the person asks for that action and `capabilities`
allows it.

## Read narrowly

Use the smallest read that settles the question. Stop when an untruncated snippet answers it
and no later match overrides it.

- **You know the page:** `get_artifact`, always with `compact: true`. First send `terms`: 1 to
  5 rare words that the answer must hold, for all questions about that page in one call,
  without `view`. Need more than the snippet: read the `section` around it with
  `view: "markdown"`: it takes a heading's text or section id, not the `blockId` of a match.
  No match: try other words, then list the headings (`view: "outline"`,
  `headings_only: true`).
- **You do not know the page:** `search_workspace` with 1 or 2 words, `kinds` and `limit: 5`.
  If `truncated` is true and the target is not in the results, narrow first: add `tags`, use a
  rarer word, or add `updated_since`. Then raise `limit` to 15.
- **A status, an owner, a list:** `list_database_rows` with either `q` or `filters`, plus
  `fields` and `row_view: "minimal"`. A row holds option ids (`todo`), not the labels that
  people see (`Backlog`). To report a status, read the labels once from the database:
  `get_artifact` with `kind: "database"` lists each column's `options` as `id` and `label`. A
  field that is missing from a row is empty, or its name is wrong. Minimal rows hold no ETag:
  call `get_database_row` before you patch one. A total: `count_database_rows`.
- **What changed:** `list_workspace_changes` with `since` and `view: "compact"`.

Look at every match, not only the first: a later section can replace an older one. If a narrow
read does not settle the answer, read more. Read a whole page when the person asks about all
of it, or before you rewrite it.

`get_workspace_tree` is for an inventory or a setup, not for a lookup. While a
`paging.<kind>.nextCursor` is set, call it again with that `kind` and `cursor`, or say the
inventory is partial. Folders have no cursor: if `paging.folder.hasMore` is true, call again
with a larger `limit_per_root` (at most 500), or say that the folder list is partial.

## Tasks and mentions

For assigned tasks and @mentions, load the skill `actvox:actvox-inbox` and follow it.
