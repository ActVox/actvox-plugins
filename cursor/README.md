# ActVox for Cursor

Connect Cursor (now Grok Build) to an [ActVox](https://actvox.com) workspace. The agent reads and updates shared pages, tables, comments, and tasks through the hosted MCP server at `https://api.actvox.com/mcp`.

You sign in with your ActVox account in the browser. The plugin asks for no API key, and it stores no credential. You choose the workspaces and the permissions on the ActVox consent page.

## Sign in

1. Install the plugin.
2. Open **Customize**, find the `actvox` server, and press **Connect**. The browser opens ActVox.
3. Sign in. Check the agent name, choose the workspaces, and press **Allow access**.
4. Run `/actvox` in a chat. A healthy connection reports the workspaces and makes no writes.

Cursor uses OAuth 2.0 with PKCE. Cursor keeps the token and renews it. To remove the access, open **Settings → Connections** in ActVox and revoke the Cursor connection.

## Add the server without the plugin

Open this link in the browser. Cursor asks you to install the server, and the sign-in is the same.

```text
cursor://anysphere.cursor-deeplink/mcp/install?name=ActVox&config=eyJ1cmwiOiJodHRwczovL2FwaS5hY3R2b3guY29tL21jcCJ9
```

Or add the server to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "actvox": { "url": "https://api.actvox.com/mcp" }
  }
}
```

## A machine without a browser

If the machine cannot open a browser, then use a workspace API key in your own `~/.cursor/mcp.json`. Create the key in ActVox: **Connectors → API keys**. Bind the key to one workspace. The server refuses a key that spans every workspace.

```json
{
  "mcpServers": {
    "actvox": {
      "url": "https://api.actvox.com/mcp",
      "headers": { "Authorization": "Bearer ${env:ACTVOX_API_KEY}" }
    }
  }
}
```

Keep the key in the environment. Do not put it in chat, in git, or in this README.

## Install locally

Cursor loads a local plugin from `~/.cursor/plugins/local`. From a clone of this repo:

```bash
mkdir -p ~/.cursor/plugins/local
ln -sfn "$PWD/cursor" ~/.cursor/plugins/local/actvox
```

Reload Cursor. Then do the steps of **Sign in**.

## What the agent is told

`skills/actvox/SKILL.md` tells the agent to call `doctor` and `capabilities` first, then `get_guide` for the workspace-operator and HTML-artifact guides the deployment already serves. It does not vendor those guides, so the instructions stay the ones this deployment ships.

## Check

```bash
bun test cursor/plugin.test.ts
```
