# ActVox plugin for Claude

Connect Claude to an [ActVox](https://actvox.com) workspace. Claude reads and updates shared pages, tables, comments, files and assigned tasks through the hosted ActVox MCP server at `https://api.actvox.com/mcp`. You choose the workspaces and the permissions when you sign in.

## What is inside

| File | Purpose |
| --- | --- |
| `.claude-plugin/plugin.json` | Plugin name, version and links |
| `.claude-plugin/icon.png` | The icon of the directory listing |
| `.mcp.json` | One remote MCP server: `https://api.actvox.com/mcp` (HTTP) |
| `skills/actvox/SKILL.md` | Tells Claude to check the connection first, read before it writes, and read back after each write |

The plugin has no hooks, no local servers, no scripts and no stored credentials.

## Install

```text
/plugin install actvox --marketplace ActVox/actvox-plugins
```

## Sign in

1. Install the plugin.
2. In Claude Code, run `/mcp` and select `actvox`. In other Claude apps, add ActVox from the Claude connectors directory (https://claude.ai/directory/connectors/actvox) and connect it.
3. Sign in to ActVox in the browser window and approve the access.

Claude uses OAuth 2.0 with PKCE. ActVox never asks you to paste a key into the chat.

## What the plugin sends

The plugin sends requests only to `https://api.actvox.com/mcp`. A request carries the tool name and its arguments, for example a page title or a row value. It reads and writes only in the workspaces that your sign-in allows. The plugin itself sends no data to any other service.

## Revoke access

Open ActVox **Settings → Connections** and pause or revoke the Claude connection. You can also remove the server in Claude.

## Links

- Documentation: https://actvox.com/en/agents
- Privacy policy: https://actvox.com/en/privacy
- Terms: https://actvox.com/en/terms
- Support: support@actvox.com

## License

MIT. See `LICENSE`.
