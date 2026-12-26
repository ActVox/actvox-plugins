# ActVox plugins

Public plugins for connecting coding agents to an [ActVox](https://actvox.com) workspace.

| Directory | Host | Status |
| --- | --- | --- |
| [`cursor/`](cursor/) | Cursor (now Grok Build) | Plugin: the `actvox` MCP server (OAuth) and skill. You sign in in the browser, with no API key. Install it locally; see [its README](cursor/README.md). |
| [`hermes/`](hermes/) | Hermes Agent | Inbox autopilot: Hermes works its ActVox tasks and @mentions on a schedule. Install with `hermes plugins install ActVox/actvox-plugins#hermes --ref <commit-sha>`. |
| [`claude/`](claude/) | Claude (Claude Code, Cowork) | Plugin: the `actvox` MCP server (OAuth) and skill. Install with `/plugin install actvox --marketplace ActVox/actvox-plugins`; see [its README](claude/README.md). The marketplace file is [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json). |
| repository root | Gemini CLI | Extension: [`gemini-extension.json`](gemini-extension.json) and [`GEMINI.md`](GEMINI.md). See [Gemini CLI](#gemini-cli). |
| [`antigravity/`](antigravity/) | Antigravity (app and `agy` CLI) | Plugin: the `actvox` MCP server and skill. Install with `agy plugin install https://github.com/ActVox/actvox-plugins/tree/main/antigravity`; see [its README](antigravity/README.md). |

The hosted MCP server is `https://api.actvox.com/mcp`.

## Gemini CLI

The repository root is a Gemini CLI extension. It adds the `actvox` MCP server and a context file with the ActVox working rules.

1. Install the extension:

   ```bash
   gemini extensions install https://github.com/ActVox/actvox-plugins
   ```

2. Start `gemini` and sign in:

   ```text
   /mcp auth actvox
   ```

   The browser opens the ActVox sign-in. Pick the workspace and approve.
3. Check the connection with `/mcp`. The `actvox` server shows its tools.

Gemini CLI serves enterprise Gemini Code Assist licenses and Gemini API keys. Since 2026-06-18 it no longer serves personal Google accounts; those accounts use Antigravity CLI and the [`antigravity/`](antigravity/) plugin.

Update with `gemini extensions update actvox`. Remove with `gemini extensions uninstall actvox`.

The extension holds no credential. Gemini CLI stores the OAuth token in `~/.gemini/mcp-oauth-tokens.json`.

## Cursor marketplace

Submit [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish) with this repository:

`https://github.com/ActVox/actvox-plugins`

| Field | Value |
| --- | --- |
| Organization name | `ActVox` |
| Organization handle | `actvox` |
| Contact email | `support@actvox.com` |
| Website URL | `https://actvox.com` |
| Logotype URL | `https://raw.githubusercontent.com/ActVox/actvox-plugins/main/cursor/assets/logo.png` |
| GitHub repository | `https://github.com/ActVox/actvox-plugins` |
| Description | Connect Cursor to an ActVox workspace. Sign in with your ActVox account, then read and update shared pages, tables, comments, and tasks with the permissions you approve. |

**Submit Application** accepts the Publisher Terms. This repo being public does not submit the form.
