---
name: actvox-html-page
description: "Build one self-contained interactive_html block on an ActVox page, for example a chart, calculator, dashboard or comparison, and check that it renders. Use when the user asks for something to click, filter or calculate with that other people with access to the workspace will open or that must stay after this chat. Not for a simple table or a chart that the user wants only in the chat."
---

# ActVox interactive HTML

## Steps

1. Call `doctor`, then `capabilities` with `sections` `["powers"]` and `ids` `["create_artifact", "patch_artifact"]`. Keep the `workspace_id`.
2. If DESIGN.md exists, read it with `get_design` and use its colors and fonts.
3. Build one `interactive_html` block:
   - an HTML fragment, self-contained: no network calls, no external scripts or fonts;
   - at most 100 KB;
   - light and dark mode with CSS (`prefers-color-scheme`);
   - keyboard access for every control;
   - a full `fallbackText` that says what the block shows, for readers who cannot run it;
   - `console.info("actvox:ready")` when it has drawn.

   The tool descriptions of `create_artifact` and `patch_artifact` give the exact block fields.
4. Put the block on the page the user named (`patch_artifact`, `append_blocks`, with the ETag of your last read as `if_match`), or on a new page (`create_artifact` with `actvox-page-v1` content). Use a new `operation_id`. Ask before you change a page that has a public share.
5. Check the render: `render_block` with the page id as `artifact_id`, the `block_id`, and `theme` `light`; then again with `theme` `dark`. Each call answers a queued render: poll `get_block_render` with its `render_id` and the `workspace_id` until the status is `ready` or `failed`. A pass needs `ready` and `result.applicationStatus` ok, with no console errors, in both themes. Fix the block and check again until both pass.
6. Reply with the page link and one line on how to use the block.
