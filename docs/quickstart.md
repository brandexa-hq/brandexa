# Quickstart

Connect an AI assistant to Brandexa's public MCP server and make your first brand lookup. You don't install anything, and you don't need a Brandexa account or API key.

| | |
|---|---|
| Server URL | `https://mcp.brandexa.com/mcp` |
| Transport | Streamable HTTP |
| Authentication | None |
| Access | Read-only, published brand profiles |

`https://mcp.brandexa.com/mcp` is a machine endpoint. Opening it in a browser won't show a page; the setup page is [mcp.brandexa.com](https://mcp.brandexa.com/).

Your assistant may need an eligible plan, permission to add custom connections, or your confirmation before it calls a tool. Brandexa itself asks for no sign-in at this address.

The steps below use the address that needs no account. There is also a signed-in address with higher limits; see [the signed-in address](#the-signed-in-address).

## Claude (web and desktop)

Brandexa is in Claude's connector directory: [Brandexa on Claude](https://claude.ai/plugins/id/plugin_01WrVT1wvqc1JiRK6fcxtBmt).

To add it as a custom connector instead:

1. Open **Customize → Connectors**.
2. Choose **+ Add**, then **Add custom connector**, and paste the server URL.
3. Name it Brandexa and choose no sign-in if asked.
4. Enable the connector and ask your first question.

Team and Enterprise organizations may need an administrator to add or approve custom connectors.

## Claude Code

```bash
claude mcp add --transport http --scope user brandexa https://mcp.brandexa.com/mcp
claude mcp list
```

`--scope user` makes Brandexa available in all your projects. Leave it out to add it to the current project only. Inside Claude Code, `/mcp` shows the connection and its tools. To share it with a team through a project file, use [examples/claude-code/.mcp.json](../examples/claude-code/.mcp.json).

Remove it with `claude mcp remove brandexa` (add `--scope user` if you added it that way).

[Claude Code MCP documentation](https://code.claude.com/docs/en/mcp)

## VS Code and GitHub Copilot

1. Open the Command Palette and run **MCP: Open User Configuration**.
2. Add the `brandexa` entry to the existing `servers` object. Keep your other servers.

   ```json
   {
     "servers": {
       "brandexa": {
         "type": "http",
         "url": "https://mcp.brandexa.com/mcp"
       }
     }
   }
   ```

3. Start Brandexa from the MCP server list (or the **Start** link above the entry) and accept the trust prompt.
4. Open Copilot Chat in Agent mode and check that Brandexa's tools are listed under the tools button.

To remove it, delete the entry or run **MCP: List Servers** and stop or uninstall it. Your organization's Copilot policy may need to allow MCP servers.

[VS Code MCP documentation](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Codex

```bash
codex mcp add brandexa --url https://mcp.brandexa.com/mcp
codex mcp list
```

Or add the entry in [examples/codex/config.toml](../examples/codex/config.toml) to `~/.codex/config.toml`. Remove it with `codex mcp remove brandexa`.

[Codex MCP documentation](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

## ChatGPT

Where your plan and workspace allow custom MCP servers:

1. On ChatGPT web, open **Plugins**.
2. Choose the plus button, then **Add custom MCP server**.
3. Enter Brandexa, paste the server URL and choose **No authentication**.
4. Review the notice and create the plugin, then install it.
5. In a conversation, type `@`, choose Brandexa and ask your question.

A custom connection is your own setup. Brandexa is not listed in an OpenAI directory today.

## Cursor

Add the entry from [examples/cursor/mcp.json](../examples/cursor/mcp.json) to Cursor's project or user MCP configuration, keeping your existing servers, then enable it in Cursor's MCP settings.

## Other clients

Choose a remote Streamable HTTP MCP connection, name it Brandexa, paste the server URL and choose no authentication. Your client's tool discovery should list thirteen tools.

## Your first lookup

> Use Brandexa to find the public profile for nike.com. Include the profile link and tell me which fields are unavailable.

You should see your assistant call `get_brand` and return a profile with a link to `https://www.brandexa.com/nike`. More prompts are in [examples/prompts.md](../examples/prompts.md).

## The signed-in address

`https://mcp.brandexa.com/account/mcp` answers with the same thirteen tools. It takes a free Brandexa account, through your client's MCP sign-in (OAuth), or a Brandexa API key sent as a Bearer token. Signed in, you get ten times the daily limits and twice the per-minute rates, counted for you or your workspace, every call counts once, and some tools add monthly SEO traffic and strategic initiatives where a brand has them. Your client needs to support MCP sign-in or let you send an Authorization header. See [usage limits](usage-limits.md).

If something doesn't work, see [troubleshooting](troubleshooting.md).

## Disconnecting

Remove or disable Brandexa in your client's connectors, plugins or MCP settings. The `/mcp` address creates no Brandexa account, so there is nothing else to revoke. If you connected with an API key, manage the key in your workspace settings.
