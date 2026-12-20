# ActVox plugin for Claude

Connect Claude to an [ActVox](https://actvox.com) workspace. Claude reads and updates shared pages, tables, comments, files and assigned tasks through the hosted ActVox MCP server at `https://api.actvox.com/mcp`. You choose the workspaces and the permissions when you sign in.

## What is inside

| File | Purpose |
| --- | --- |
| `.claude-plugin/plugin.json` | Plugin name, version and links; the listing icon lies next to it |
| `.mcp.json` | One remote MCP server: `https://api.actvox.com/mcp` (HTTP) |
| `skills/actvox/SKILL.md` | Tells Claude to check the connection first, read before it writes, and read back after each write |
| `skills/actvox-document/SKILL.md` | Writes a brief, report or plan as an ActVox page, with sources, and reads it back |
| `skills/actvox-html-page/SKILL.md` | Builds an interactive chart, calculator or dashboard block and checks its render |
| `skills/actvox-team-setup/SKILL.md` | Interviews the user, proposes a workspace structure and builds it after a yes |
| `commands/actvox-status.md` | `/actvox:actvox-status`: connection check and a summary of the workspace, no writes |
| `commands/actvox-inbox.md` | `/actvox:actvox-inbox`: the tasks and mentions that wait for this agent, no writes |
| `commands/actvox-setup.md` | `/actvox:actvox-setup`: starts the workspace setup interview |
| `agents/actvox-worker.md` | Works one assignment or mention that the user picked: take, do, read back, submit for review |

The plugin has no hooks, no local servers, no scripts and no stored credentials. Every instruction is in these files; the server sends workspace data and tool descriptions only.

## Install

```text
/plugin install actvox --marketplace ActVox/actvox-plugins
```

## Sign in

1. Install the plugin.
2. In Claude Code, run `/mcp` and select `actvox`. In other Claude apps, install the plugin from the Claude plugin directory (https://claude.ai/customize/plugins/id/17048558-8f33-4f13-8424-5f2062efaa64%40anthropic-plugin-directory) and connect ActVox. If the app does not offer plugins, add the connector alone (https://claude.ai/directory/connectors/actvox).
3. Sign in to ActVox in the browser window and approve the access.

Claude uses OAuth 2.0 with PKCE. ActVox never asks you to paste a key into the chat.

## What the plugin sends

The plugin sends requests only to `https://api.actvox.com/mcp`. A request carries the tool name and its arguments, for example a page title or a row value. It reads and writes only in the workspaces that your sign-in allows. The plugin itself sends no data to any other service.

## Revoke access

Open ActVox **Settings → Connections** and pause or revoke the Claude connection. You can also remove the server in Claude.

## Links

- Documentation: https://actvox.com/agents
- Privacy policy: https://actvox.com/privacy
- Terms: https://actvox.com/terms
- Support: support@actvox.com

## License

MIT. See `LICENSE`.
