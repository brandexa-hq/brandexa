# Changelog

Changes to this documentation repository. This repository's versions are separate from the MCP server's version, which is listed in [server.json](server.json) and the [official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.brandexa%2Fmcp/versions/latest).

## Unreleased

### Changed

- `server.json` synced with the official registry record for `com.brandexa/mcp` 1.5.4 (published 14 December 2026). Only the version changed. The tool reference was checked against server 1.5.4; no tool changed.
- README links straight to the Brandexa registry record, and explains which benchmark actions come from the server and which come from your assistant.
- A scheduled live check compares `server.json` with the registry and runs a small MCP smoke test.

### Added

- README, quickstart, tool reference, usage limits, troubleshooting and compatibility guides for the public MCP server (server version 1.5.3).
- Client configuration examples for VS Code, Claude Code, Codex and Cursor, and example prompts.
- `server.json`: a copy of the official registry entry for `com.brandexa/mcp` 1.5.3.
- Security policy, contribution guide, notice, issue and pull request templates, and a validation workflow.
