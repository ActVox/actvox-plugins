---
name: actvox-team-setup
description: "Set up or reorganize a shared ActVox workspace for a team, a project or a client: sections, a task board, a status page and ACTVOX.md. Use when the user asks for one place where a whole team or several AI agents will work together. Interviews first, proposes an exact structure, builds it after the user agrees. Not for one page, one list or one table."
---

# ActVox workspace setup

## 1. Read what exists

Call `doctor`, then `capabilities` with `sections` `["capabilities", "powers"]`. Pick the workspace with the user and keep its `workspace_id` for every call below. Call `get_workspace_tree`; while a `paging.<kind>.nextCursor` is set, call again with that `kind` and `cursor`. If `doctor` shows ACTVOX.md (`standingPages.instructions`), read it with `get_instructions`, every piece until `content_page.cursor` is empty, and keep its ETag. If it does not exist, the plan will not write it: say that a person creates it in the app, or that it stays out of this setup. Do not rebuild what is already there.

## 2. Interview

Ask at most five short questions, in one message:

- who is on the team, and which agents work with it;
- the last piece of real work: what it was, where it lived, who approved it;
- what repeats every week;
- what a person must always approve;
- which tools hold the data now.

## 3. Propose

Choose the objects:

- a page for text that people read: a plan, a brief, a status page;
- a database for many items with the same fields: tasks, clients, content; a board view for a task flow;
- a whiteboard when people will move items around;
- one task board for the team, with columns such as Inbox, Doing, Review, Done.

Show the proposal as a short tree, with the workspace name: sections, pages, the task board and its columns, and the exact lines you will add to ACTVOX.md (the map of sections and the approval rules from the interview). Say that you only add lines to ACTVOX.md and keep the rest. Wait for the user's yes to this exact proposal.

## 4. Build

1. Build the tree with `create_workspace_subtree`: one step per page, database or seed row, and one `operation_id` for the plan. Resend the same plan with the same `operation_id` if it stops.
2. Only if ACTVOX.md exists: read it again (every piece). If its ETag changed since the proposal, show the user the change and ask again. Else add the agreed lines with `patch_instructions` and the ETag as `if_match`. Its tool description gives the patch operations; add lines, do not replace the page.
3. Read each object back.

## 5. Report

Reply with the workspace link, what you built, and the first task you suggest. Ask before you invite people or change access.
