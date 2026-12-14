# Client examples

Ready-to-copy configuration for the Brandexa public MCP server. Each client has its own format, so use the file for your client and merge the `brandexa` entry into your existing configuration. Don't replace your other servers.

| Client | File | Where it goes |
|---|---|---|
| VS Code / GitHub Copilot | [vscode/mcp.json](vscode/mcp.json) | User configuration (**MCP: Open User Configuration**) or `.vscode/mcp.json` in a workspace |
| Claude Code | [claude-code/.mcp.json](claude-code/.mcp.json) | `.mcp.json` at a project root, or use `claude mcp add` instead |
| Codex | [codex/config.toml](codex/config.toml) | `~/.codex/config.toml`, or use `codex mcp add` instead |
| Cursor | [cursor/mcp.json](cursor/mcp.json) | Cursor's project or user MCP configuration |

These files live here on purpose: cloning this repository never configures your editor. Copy what you need.

The registry type `streamable-http` (in [server.json](../server.json)) is the protocol name. Client configs use their own names for it, such as `"type": "http"`.

Example prompts are in [prompts.md](prompts.md). Test status for each client is in [compatibility](../docs/compatibility.md).
