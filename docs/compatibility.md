# Client compatibility

Statuses:

- **Tested**: we connected and made at least one successful read on the date shown.
- **Untested**: the setup follows the client's current documentation, but we haven't run it ourselves yet.
- **Unsupported**: known not to work.

A custom connection that you add yourself is different from a listing in a client's directory or marketplace.

The tests below were run against the address that needs no account, `https://mcp.brandexa.com/mcp`. Rows dated 13 and 14 December 2026 were run against server version 1.5.x, before the 2.0 tool set. Sign-in to the signed-in address, `https://mcp.brandexa.com/account/mcp`, hasn't been tested from these clients yet.

| Client | Version | Setup | Status | Date | Notes |
|---|---|---|---|---|---|
| Claude (web, connector directory) | Not recorded | Connector directory or custom connector | Tested | December 2026 | Listed in Claude's connector directory. Org admins may need to approve custom connectors |
| Claude Code | 2.1.285 | `claude mcp add --transport http` | Tested (connection) | 13 Dec 2026 | `claude mcp list` reports Connected; all tools verified over MCP on the same date |
| VS Code / GitHub Copilot | VS Code 1.150.0, Copilot Chat 0.78.0 (macOS 26.5.2) | Install in VS Code button (`vscode:mcp/install`), which writes a `servers` entry with `"type": "http"` | Tested | 14 Dec 2026 | Fresh VS Code profile, Copilot Free sign-in, Agent mode. Server 1.5.4. The server's tools were discovered; the nike.com prompt called `get_brand` once and showed the Brandexa brand card. Copilot policy in your organization may need to allow MCP |
| Codex CLI | | `codex mcp add --url` | Untested | | |
| ChatGPT (custom MCP server) | | Plugins → Add custom MCP server | Untested | | Depends on plan and workspace settings. Not an OpenAI directory listing |
| Cursor | | `mcpServers` entry with `url` | Untested | | |
| MCP Inspector / any Streamable HTTP client | Protocol 2025-06-18 | Streamable HTTP, no auth | Tested | 13 Dec 2026 | Server 1.5.x. `initialize`, `tools/list`, `prompts/list`, `resources/list` and one call per tool |
| Plain JSON-RPC over HTTPS (curl) | Protocol 2025-11-25 | Streamable HTTP, no auth | Tested | 21 Dec 2026 | Server 2.0.1. `initialize`, `tools/list` (13 tools), `prompts/list` (4 prompts), `resources/list`, `resources/templates/list`, and `find_brands` and `get_brand` calls |

## Capabilities that depend on the client

| Capability | Depends on |
|---|---|
| Uploading a logo image for `identify_logo` | The client must be able to pass an image to the tool. Without it, use a catalog `logo_id` |
| Showing logo thumbnails inline | The client must render image content. The logo `url` always works |
| Brand cards | The client must support MCP Apps. Others show the same data as text |
| One-click prompts | The client must support MCP prompts |

Tested a client we haven't? A [compatibility report](https://github.com/brandexa-hq/brandexa/issues/new/choose) with the client, version, date and result helps everyone.
