<img src="assets/brandexa-logo.svg" alt="Brandexa logo" width="96" height="96">

# Brandexa MCP: Brand Data & Intelligence

**The world of brands, in one place.**

Discover, compare and understand brands directly within your AI assistant. Brandexa provides structured public brand data for marketers, analysts, designers, developers and AI agents.

Look up company profiles, owners and brand families, logos, color palettes, stock listings, industry classifications and competitors, and benchmark a brand against its peers, without collecting the information by hand from many websites.

[Connect Brandexa](https://mcp.brandexa.com/) · [Developer docs](https://www.brandexa.com/developers/docs) · [Explore brands](https://www.brandexa.com/) · [Official MCP Registry record](https://registry.modelcontextprotocol.io/v0.1/servers/com.brandexa%2Fmcp/versions/latest)

## Quickstart

Resolve company domains to structured brand profiles, then pull ownership, competitors, logos and colors into GitHub Copilot or any MCP client.

[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Brandexa_MCP-0098FF?logo=visualstudiocode&logoColor=white)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522brandexa%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.brandexa.com%252Fmcp%2522%257D)

The button opens VS Code and shows the server entry for you to review before you choose **Install**. Then, in Copilot Chat in **Agent** mode, ask:

> Use Brandexa to find the public profile for nike.com. Return the Brandexa profile link, the company's official domain, and any requested fields the catalog marks unavailable.

What we got on 14 December 2026 (VS Code 1.150.0, GitHub Copilot Chat 0.78.0, macOS 26.5.2, fresh VS Code profile): VS Code discovered 12 tools, Copilot called **Get brand profile** (`get_brand`) once, and returned the Brandexa card for [NIKE](https://www.brandexa.com/nike): Consumer goods, United States, founded 1964, categories Athletic shoes and Footwear, color `#000000`, listing XNYS: NKE. Catalog values change as profiles are updated. Full test details are in [compatibility](docs/compatibility.md).

To enrich a list instead, ask: "Resolve these to Brandexa brands: nike.com, $LULU, tesla.com, Instagram." That uses `resolve_brands`, which takes mixed domains, names and tickers in one call.

### Connection details

Brandexa is a hosted remote MCP server. You don't install anything, and public access needs no Brandexa account or API key. [Usage limits](docs/usage-limits.md) apply.

| | |
|---|---|
| Server URL | `https://mcp.brandexa.com/mcp` |
| Transport | Streamable HTTP |
| Authentication | None |
| Access | Read-only, published brand profiles |
| Registry name | `com.brandexa/mcp` |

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

## What you can ask

**Explore brands**

- "Show the public brand profile for tesla.com."
- "Which of these are Brandexa brands: Nike, Instagram, $LULU, tesla.com?"
- "List the available categories, then find brands in Athletic shoes."

**Analyze brands**

- "Benchmark lululemon against 15 other brands. Separate missing data from real gaps."
- "Who are Nike's main competitors?"
- "Who owns [brand], and what other brands are in its family?"
- "Find the brands behind the tickers NVDA and MSFT."

**Build with brand data**

- "Retrieve the primary logo for Nike, with its file link and rights note."
- "Find brands using purple, or colors close to #663399."
- "Which brand might this uploaded logo belong to?" (where your client can send images)

More prompts, with the tool each one uses, are in [examples/prompts.md](examples/prompts.md).

## MCP tools

All twelve tools are read-only.

| Tool | What it does |
|---|---|
| `search_brands` | Search published brands by name or domain words, or filter by industry, category or collection |
| `resolve_brands` | Match up to 10 names, domains, tickers, SEC CIKs, LEIs or Wikidata ids in one call |
| `get_brand` | One brand profile by brand ID, domain, exact name or identifier |
| `get_brand_family` | A brand's owners, parent brand, sub-brands, sister brands and collections |
| `get_competitors` | Published competitors first, then labelled category peers |
| `list_taxonomies` | Industries, categories and collections to filter by |
| `get_brand_benchmark` | Compare a brand with category peers, brands of a similar age and random brands |
| `get_brands_by_color` | Brands by color family or hex code, exact or near match |
| `get_brands_by_ticker` | Published brands behind a stock symbol (no prices or market data) |
| `get_brand_logo` | One approved logo with its file URL, size, type and rights note |
| `get_brands_by_logo` | Identify a brand from a catalog logo or an uploaded PNG/JPEG |
| `list_changes` | Brands published, updated or removed since a catalog version |

The server also offers four prompts (`brand_brief`, `benchmark_brand`, `brand_family`, `check_brand_list`), a brand profile resource (`brandexa://brand/{slug}`) and a brand card for clients that support MCP Apps. Arguments and behavior are in the [tool reference](docs/tools.md).

## Brandexa API

Brandexa also has a REST API for bringing your own workspace data into your applications. Every request needs an API key from your workspace. See the [API overview](https://www.brandexa.com/developers/api) and the [developer docs](https://www.brandexa.com/developers/docs). Guides for the API will be added to this repository.

## Agent skills

The [brandexa-hq/skills](https://github.com/brandexa-hq/skills) repository has agent skills for Claude Code, Cursor, Codex and other coding agents.

## Try it on Glama

Brandexa is listed as a [Glama connector](https://glama.ai/mcp/connectors/com.brandexa/mcp). There you can browse its tools, check its tool quality score and endpoint health, and try the server in [MCP Inspector](https://glama.ai/mcp/inspector) before you add it to your own client.

[![Brandexa MCP connector](https://glama.ai/mcp/connectors/com.brandexa/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.brandexa/mcp)

## Access, privacy and responsible use

The public MCP server gives read-only access to published brand profiles. It can't see or change private workspaces, make purchases or edit brand records. A lookup doesn't run a new brand assessment. Missing fields mean the catalog has no published value, not that the brand lacks it. The benchmark tool returns `recommended_actions`: each is a catalog field the brand has no published value for, mapped to a Brandexa practice where one applies. Anything else your assistant suggests is its own commentary on the returned data; treat it separately from the recorded facts and from the server's actions.

Brand names, logos and marks belong to their owners. Access to an asset doesn't grant unrestricted reuse rights. Don't send sensitive information or confidential documents to the public server.

[Terms of Service](https://www.brandexa.com/legal/terms) · [Privacy Policy](https://www.brandexa.com/legal/privacy)

## About this repository

This is the official public integration and documentation repository for Brandexa. Brandexa hosts and operates the MCP server. The server code and the brand database are not part of this repository. See [NOTICE.md](NOTICE.md) for licensing and trademarks.

## Feedback and support

What brand data would be useful in your application or agent workflow? [Open an issue](https://github.com/brandexa-hq/brandexa/issues/new/choose) with your use case, the data you're missing or a connection problem you can reproduce. Please don't post credentials, private data or full request payloads.

For private support, use [Brandexa contact](https://www.brandexa.com/company/contact). To report a security issue, see [SECURITY.md](SECURITY.md).

---

Brandexa is the brand data and intelligence platform for the age of AI.
