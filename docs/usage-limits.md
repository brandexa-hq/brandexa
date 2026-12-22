# Usage limits

Both addresses of the public MCP server are free and read-only, within fair-use limits. The limits protect availability for everyone and discourage bulk extraction.

**The current limits are published at [mcp.brandexa.com](https://mcp.brandexa.com/) under Limits. That page is the source of truth; Brandexa can adjust limits to keep the service available.** The tables below are a copy as of 21 December 2026 (server version 2.0.1).

| Usage | Without an account (`/mcp`) | Signed in (`/account/mcp`) |
|---|---|---|
| Tool calls | 30 per minute, 300 per 24 hours | 60 per minute, 3,000 per 24 hours |
| Brand records returned (including repeats) | 500 per 24 hours | 5,000 per 24 hours |
| Distinct brands | 250 per 24 hours | 2,500 per 24 hours |
| Benchmark requests | 15 per 24 hours | 150 per 24 hours |
| Reverse-logo requests | 30 per 24 hours | 300 per 24 hours |
| Search results | Up to 25 per page | Up to 25 per page |

Signed in means a free Brandexa account, used through your assistant's MCP sign-in, or a Brandexa API key, at `https://mcp.brandexa.com/account/mcp`. It gives ten times the daily limits and twice the per-minute rates.

## How the limits work

- Without an account, limits apply to the network address a request comes from, not to a conversation. Your assistant may share that address with other users, and one question can make several tool calls.
- Signed in, limits follow you or your workspace, wherever you call from.
- `analyze_industry`, `draft_brand_strategy`, `get_brand_scorecard`, `watch_brands` and `compare_brands` with `analysis: true` read many profiles in one call. Without an account, each counts as 3 calls against the per-minute and daily budgets. Signed in, every call counts once.
- A full benchmark returns the target brand and 15 peers, so it counts as 16 brand records.
- The 24-hour windows are rolling. They don't reset at midnight.
- There is no bulk export. To keep a local copy current, use `list_changes`, which counts like any other tool.

## Other limits

| Item | Without an account | Signed in |
|---|---|---|
| All protocol HTTP requests | 120 per minute | 240 per minute |
| Concurrent calls | 4 | 8 |
| Returned brand rows | 120 per minute | 240 per minute |
| Benchmark calls | 5 per minute | 10 per minute |
| Reverse-logo calls | 5 per minute | 10 per minute |
| Inline logo image bytes | 10 MiB per 24 hours | 100 MiB per 24 hours |

## Size limits per call

These are the same at both addresses.

| Item | Limit |
|---|---|
| Names per `find_brands` match | 10 |
| Search, query and ticker results | 10 by default, 25 at most per page |
| Reverse-logo candidates | 5 by default, 10 at most |
| Taxonomy page size | 25 by default, 50 at most |
| Reverse-logo upload | PNG or JPEG, up to 256 KiB and 1024 × 1024 |
| Inline logo thumbnail | PNG, up to 128 KiB |
| Paging through one query | 100 brand results. `limit_reached` says when a list was cut |
| Brands per `watch_brands` call | 25 |

## When you reach a limit

The tool returns `RATE_LIMITED` with `retry_after_seconds`. Pause for that long, then try again. Don't set your client or agent to retry automatically in a loop. When an anonymous limit is reached, the reply also links the sign-up page and the signed-in address.

If normal use keeps getting blocked, or you need more access, [contact Brandexa](https://www.brandexa.com/company/contact) with your use case.

See also the [Terms of Service](https://www.brandexa.com/legal/terms).
