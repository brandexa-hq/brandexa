# Changelog

Changes to this documentation repository. This repository's versions are separate from the MCP server's version, which is listed in [server.json](server.json) and the [official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.brandexa%2Fmcp/versions/latest).

## Unreleased

Nothing yet.

## docs-v1.0.0 (14 December 2026)

First release of this documentation repository. Tested against MCP server **1.5.4** (registry record `com.brandexa/mcp` 1.5.4).

### Tested

- VS Code 1.150.0 with GitHub Copilot Chat 0.78.0 on macOS 26.5.2, in a fresh VS Code profile: the Install in VS Code button added the server, VS Code discovered 12 tools, and the nike.com prompt called `get_brand`. Details in [compatibility](docs/compatibility.md).

### Changed

- README Quickstart opens with the Install in VS Code button, the first prompt, the dated Copilot result and a `resolve_brands` example. The manual VS Code JSON setup stays as the fallback.
- README has a "Try it on Glama" section with the Glama connector badge.

- `server.json` synced with the official registry record for `com.brandexa/mcp` 1.5.4 (published 14 December 2026). Only the version changed. The tool reference was checked against server 1.5.4; no tool changed.
- README links straight to the Brandexa registry record, and explains which benchmark actions come from the server and which come from your assistant.
- A scheduled live check compares `server.json` with the registry and runs a small MCP smoke test.

### Added

- README, quickstart, tool reference, usage limits, troubleshooting and compatibility guides for the public MCP server (server version 1.5.3).
- Client configuration examples for VS Code, Claude Code, Codex and Cursor, and example prompts.
- `server.json`: a copy of the official registry entry for `com.brandexa/mcp` 1.5.3.
- Security policy, contribution guide, notice, issue and pull request templates, and a validation workflow.
