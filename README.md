<img src="assets/brandexa-logo.svg" alt="Brandexa logo" width="96" height="96">

# Brandexa MCP: Brand Data & Intelligence

**The world of brands, in one place.**

Discover, compare and understand brands directly within your AI assistant. Brandexa provides structured public brand data for marketers, analysts, designers, developers and AI agents.

Brandexa is a hosted, read-only MCP server with thirteen tools over a catalog of published, reviewed brand profiles. Your assistant can find a brand by name, domain, ticker or identifier, read its profile (owners and brand family, competitors, positioning, products, logos, colors and stock listings), pull a brand kit, compare brands or benchmark one against 15 peers, sum up an industry, score how complete a profile is, check what changed, and gather sourced evidence for a brand strategy, without collecting the information by hand from many websites.

[Connect Brandexa](https://mcp.brandexa.com/) · [Developer docs](https://www.brandexa.com/developers/docs) · [Explore brands](https://www.brandexa.com/) · [Official MCP Registry record](https://registry.modelcontextprotocol.io/v0.1/servers/com.brandexa%2Fmcp/versions/latest)

## Quickstart

Turn company names and domains into structured brand profiles, then pull ownership, competitors, logos, colors and brand kits into GitHub Copilot or any MCP client.

[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Brandexa_MCP-0098FF?logo=visualstudiocode&logoColor=white)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522brandexa%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.brandexa.com%252Fmcp%2522%257D)

The button opens VS Code and shows the server entry for you to review before you choose **Install**. Then, in Copilot Chat in **Agent** mode, ask:

> Use Brandexa to find the public profile for nike.com. Return the Brandexa profile link, the company's official domain, and any requested fields the catalog marks unavailable.

What we got on 14 December 2026, when the server was at version 1.5.4 (VS Code 1.150.0, GitHub Copilot Chat 0.78.0, macOS 26.5.2, fresh VS Code profile): VS Code discovered the server's tools, Copilot called **Get brand profile** (`get_brand`) once, and returned the Brandexa card for [NIKE](https://www.brandexa.com/nike): Consumer goods, United States, founded 1964, categories Athletic shoes and Footwear, color `#000000`, listing XNYS: NKE. Catalog values change as profiles are updated. Full test details are in [compatibility](docs/compatibility.md).

To check a list instead, ask: "Which of these are Brandexa brands: Nike, adidas.com, $LULU, Allbirds?" That uses `find_brands` in match mode, which takes up to 10 mixed names, domains, tickers and identifiers in one call and answers each one matched, ambiguous or not found.

### Connection details

Brandexa is a hosted remote MCP server. You don't install anything, and the server URL needs no Brandexa account or API key. [Usage limits](docs/usage-limits.md) apply.

| | |
|---|---|
| Server URL | `https://mcp.brandexa.com/mcp` |
| Transport | Streamable HTTP |
| Authentication | None |
| Access | Read-only, published brand profiles |
| Registry name | `com.brandexa/mcp` |
| Server version | 2.0.1 |

### Two ways in

Both addresses answer with the same thirteen tools.

| | Without an account | Signed in |
|---|---|---|
| Address | `https://mcp.brandexa.com/mcp` | `https://mcp.brandexa.com/account/mcp` |
| Authentication | None: no sign-in, OAuth or API key | A free Brandexa account through your assistant's MCP sign-in (OAuth), or a Brandexa API key sent as a Bearer token |
| Tool calls | 30 a minute and 300 a day, counted per network address | 60 a minute and 3,000 a day, counted for you or your workspace |
| Job tools (`analyze_industry`, `draft_brand_strategy`, `get_brand_scorecard`, `watch_brands`) and `compare_brands` analysis | Count as 3 calls each | Count once |
| Data | Published brand profiles, kits and benchmarks | The same, plus monthly SEO traffic and strategic initiatives where a brand has them |

Both are read-only. Start with the address that needs no account; the setup steps below use it. Full limits are in [usage limits](docs/usage-limits.md).

### Claude

Brandexa is available in Claude's connector directory: [Brandexa on Claude](https://claude.ai/plugins/id/plugin_01WrVT1wvqc1JiRK6fcxtBmt). You can also add it as a custom connector: open **Customize → Connectors**, choose **Add custom connector**, paste the server URL and choose no sign-in. Team and Enterprise organizations may need an administrator to approve custom connectors.

### Claude Code

```bash
claude mcp add --transport http --scope user brandexa https://mcp.brandexa.com/mcp
```

Check the connection with `claude mcp list`, or `/mcp` inside Claude Code. [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp)

### VS Code and GitHub Copilot

Use the [Install in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522brandexa%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.brandexa.com%252Fmcp%2522%257D) button above, or set it up by hand: run **MCP: Open User Configuration** from the Command Palette and add this entry to the existing `servers` object. Keep your other servers.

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

Start Brandexa from the MCP server list, accept the trust prompt and use Agent mode in Copilot Chat. [VS Code MCP documentation](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

### Codex

```bash
codex mcp add brandexa --url https://mcp.brandexa.com/mcp
```

[Codex MCP documentation](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

### ChatGPT, Cursor and other clients

Add a remote MCP server with the URL above and no authentication, where your client, plan and workspace policy allow custom connections. Step-by-step guides for each client are in the [quickstart](docs/quickstart.md), and the setup files are in [examples](examples/). Which clients we have tested is in [compatibility](docs/compatibility.md).

### Your first question

> Use Brandexa to find the public profile for nike.com. Return the Brandexa profile link, the company's official domain, and any requested fields the catalog marks unavailable.

Check that your assistant actually calls a Brandexa tool (in the Quickstart test above, Copilot called `get_brand`). Every brand in a result links to its profile on brandexa.com.

Clients that support MCP prompts also show four ready-made prompts: a brand brief, a benchmark, a brand family and a check of a list of names.

## What you can ask

**Find and identify**

- "Which of these are Brandexa brands: Nike, adidas.com, $LULU, Allbirds?"
- "Find green energy brands founded after 2000."
- "Find the brands behind the tickers NVDA and MSFT."
- "Find brands with colors close to #0057B8. Show the matched hex codes and profile links."
- "Which brand might this uploaded logo belong to?" (where your client can send images)
- "Is the name [name] taken by a published brand?"

**Profiles and kits**

- "Who owns [brand], and what are its mission and products?"
- "Give me the brand kit for [brand] as a Markdown document."

**Compare and analyze**

- "Benchmark [your domain] against 15 other brands. Show the three groups separately and separate missing data from real gaps."
- "Compare [brand] with its competitors and include the analysis."
- "What does the [industry] landscape look like on Brandexa?"

**Strategy, scores and changes**

- "Use Brandexa's evidence to draft a positioning statement for [brand]."
- "How complete is [brand]'s profile compared with its peers?"
- "What changed for [brand], [competitor] and [competitor] since [date]?"

More prompts, with the tool each one uses, are in [examples/prompts.md](examples/prompts.md).

## MCP tools

All thirteen tools are read-only. Every brand list ranks the most complete profiles first.

| Tool | What it does |
|---|---|
| `find_brands` | Find brands by name or words (with industry, category or collection filters), match up to 10 names, domains, tickers, SEC CIKs, LEIs or Wikidata ids at once, or look up a stock ticker |
| `query_brands` | Filter, sort and group brands on profile fields such as founding year, country, size, industry, colour (family or hex, exact or near) and listings |
| `identify_logo` | Name the brand behind a logo image or a catalog logo, or say there is no match |
| `describe_catalog` | The fields you can filter and compare on, and the industry, category and collection ids |
| `check_brand_name` | What the catalog says about a proposed brand name: the address it would make, who holds it, and close names |
| `get_brand` | One brand profile by brand ID, domain, exact name or identifier, with optional family, logos, competitors, positioning, products, timeline, people, markets, identity and sources |
| `get_brand_kit` | A brand's logos, palette with colour roles, typefaces, tagline and tone of voice with sources, as JSON or Markdown, or curated starter palettes |
| `compare_brands` | 2 to 10 brands side by side, or one brand with its competitors, category peers or a 15-brand benchmark, with an optional sourced competitive analysis |
| `analyze_industry` | How one industry or category looks across the catalog: founding decades, sizes, countries, colour families, ownership and leaders |
| `draft_brand_strategy` | Sourced evidence and framework steps for your assistant to write a brand strategy from. Brandexa writes no strategy text |
| `get_brand_scorecard` | How complete a brand's profile is next to its category peers, brands of a similar age and the whole catalog, with claim status and recent changes |
| `watch_brands` | What changed in up to 25 brands' profiles since a date or your last call, with dated launches, discontinued products and leadership moves |
| `list_changes` | Brands published, updated or removed since a catalog version, to keep a copy in sync |

`analyze_industry`, `draft_brand_strategy`, `get_brand_scorecard`, `watch_brands` and `compare_brands` with analysis count as 3 calls each without an account. Tool names from version 1 of the server still answer for now, so older setups keep working.

The server also offers four prompts (`brand_brief`, `benchmark_brand`, `brand_family`, `check_brand_list`), a brand profile resource (`brandexa://brand/{slug}`) and a brand card for clients that support MCP Apps. Arguments and behavior are in the [tool reference](docs/tools.md).

## Brandexa API

Brandexa also has a REST API for bringing your own workspace data into your applications. Every request needs an API key from your workspace. See the [API overview](https://www.brandexa.com/developers/api) and the [developer docs](https://www.brandexa.com/developers/docs). Guides for the API will be added to this repository.

## Agent skills

The [brandexa-hq/skills](https://github.com/brandexa-hq/skills) repository has agent skills for Claude Code, Cursor, Codex and other coding agents.

## Try it on Glama

Brandexa is listed as a [Glama connector](https://glama.ai/mcp/connectors/com.brandexa/mcp). There you can browse its tools, check its tool quality score and endpoint health, and try the server in [MCP Inspector](https://glama.ai/mcp/inspector) before you add it to your own client.

[![Brandexa MCP connector](https://glama.ai/mcp/connectors/com.brandexa/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.brandexa/mcp)

## Access, privacy and responsible use

The public MCP server gives read-only access to published brand profiles, at both addresses. It can't see or change private workspaces, make purchases or edit brand records. A lookup doesn't run a new brand assessment. Missing fields mean the catalog has no published value, not that the brand lacks it. A `compare_brands` benchmark returns `recommended_actions`: each is a catalog field the brand has no published value for, mapped to a Brandexa practice where one applies. `draft_brand_strategy` returns evidence and a framework, not a strategy: your assistant writes the draft and is asked to mark which points are sourced and which are its own inference. Anything else your assistant suggests is its own commentary on the returned data; treat it separately from the recorded facts and from the server's actions.

Brand names, logos and marks belong to their owners. Access to an asset doesn't grant unrestricted reuse rights. Don't send sensitive information or confidential documents to the public server.

[Terms of Service](https://www.brandexa.com/legal/terms) · [Privacy Policy](https://www.brandexa.com/legal/privacy)

## About this repository

This is the official public integration and documentation repository for Brandexa. Brandexa hosts and operates the MCP server. The server code and the brand database are not part of this repository. See [NOTICE.md](NOTICE.md) for licensing and trademarks.

## Feedback and support

What brand data would be useful in your application or agent workflow? [Open an issue](https://github.com/brandexa-hq/brandexa/issues/new/choose) with your use case, the data you're missing or a connection problem you can reproduce. Please don't post credentials, private data or full request payloads.

For private support, use [Brandexa contact](https://www.brandexa.com/company/contact). To report a security issue, see [SECURITY.md](SECURITY.md).

---

Brandexa is the brand data and intelligence platform for the age of AI.
