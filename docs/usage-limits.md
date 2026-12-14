# Usage limits

Public access is free and read-only, within fair-use limits. The limits protect availability for everyone and discourage bulk extraction.

**The current limits are published at [mcp.brandexa.com](https://mcp.brandexa.com/) under Limits. That page is the source of truth; Brandexa can adjust limits to keep the service available.** The table below is a copy as of 13 December 2026.

| Usage | Limit |
|---|---|
| Tool calls | 30 per minute, 300 per 24 hours |
| Brand records returned (including repeats) | 500 per 24 hours |
| Distinct brands | 250 per 24 hours |
| Benchmark requests | 15 per 24 hours |
| Reverse-logo requests | 30 per 24 hours |
| Search results | Up to 25 per page |

## How the limits work

- Limits apply to an observable request source, not to an account or a conversation. Your assistant may share a network with other users, and one question can make several tool calls.
- A full benchmark returns the target brand and 15 peers, so it counts as 16 brand records.
- The 24-hour windows are rolling. They don't reset at midnight.
- There is no bulk export. To keep a local copy current, use `list_changes`, which counts like any other tool.

## Size limits per call

| Item | Limit |
|---|---|
| Names per `resolve_brands` call | 10 |
| Search, color and ticker results | 10 by default, 25 at most per page |
| Reverse-logo candidates | 5 by default, 10 at most |
| Taxonomy page size | 25 by default, 50 at most |
| Reverse-logo upload | PNG or JPEG, up to 256 KiB and 1024 × 1024 |

## When you reach a limit

The tool returns an error with retry guidance. Pause, then try again later. Don't set your client or agent to retry automatically in a loop.

If normal use keeps getting blocked, or you need more access, [contact Brandexa](https://www.brandexa.com/company/contact) with your use case.

See also the [Terms of Service](https://www.brandexa.com/legal/terms).
