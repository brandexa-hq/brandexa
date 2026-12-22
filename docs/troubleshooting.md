# Troubleshooting

| Problem | What to try |
|---|---|
| My assistant can't connect | Check that the URL is exactly `https://mcp.brandexa.com/mcp` (ending in `/mcp`), that your client supports remote MCP servers, and that your plan or workspace allows custom connections. |
| The URL shows an error in my browser | That's expected. The endpoint speaks the MCP protocol and isn't a web page. Opening it in a browser, or sending a plain GET, doesn't test whether MCP works. Use your client's connection check instead. |
| No tools appear | Restart or reconnect the server in your client, and accept any trust prompt. In VS Code, use Agent mode. In Claude Code, run `/mcp`. |
| The assistant answers without calling Brandexa | Name Brandexa in your prompt ("Use Brandexa to…") and check that the server is enabled for this chat. |
| No brand matches | Try the brand's official name or its domain, or `find_brands` with several spellings. For tickers, add the exchange (for example `XNAS:NVDA`). Not every brand is in the catalog, and only published profiles are served. |
| A field is missing | Missing means the catalog has no published value for it, not that the brand lacks it. |
| The benchmark has fewer than 15 peers | Each group reports how many peers it found and why it has fewer. Your assistant should report the gap, not fill it. |
| The logo doesn't display | Some clients don't show images. Use the `url` in the result. A missing logo isn't evidence that a brand has none. |
| Logo upload doesn't work | Your client has to forward the image to the tool. Use a PNG or JPEG up to 256 KiB and 1024 × 1024. |
| A request is rate-limited | Pause for the `retry_after_seconds` in the reply. For higher limits, connect to `https://mcp.brandexa.com/account/mcp` with a free Brandexa account or API key. See [usage limits](usage-limits.md). |
| A request times out or the service is unavailable | Wait a few minutes and try again. Check [mcp.brandexa.com](https://mcp.brandexa.com/) for notices. |

## Reporting a problem

[Open an issue](https://github.com/brandexa-hq/brandexa/issues/new/choose) with your client and version, what you asked, what you expected and what happened. Remove credentials, private data and full request payloads first. For private matters, use [Brandexa contact](https://www.brandexa.com/company/contact).
