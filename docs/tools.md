# Tool reference

This reference lists the tools of the public Brandexa MCP server, taken from the server's live `tools/list` response for **server version 2.0.1** (checked 21 December 2026). Your client's tool list is always the current source; if this page and the server disagree, trust the server and [open an issue](https://github.com/brandexa-hq/brandexa/issues/new/choose).

The server has two addresses with the same thirteen tools:

- `https://mcp.brandexa.com/mcp`: no account, sign-in or API key.
- `https://mcp.brandexa.com/account/mcp`: a free Brandexa account (through your client's MCP sign-in) or a Brandexa API key. Higher limits and some account-only data. See [usage limits](usage-limits.md).

All tools are read-only (`readOnlyHint: true`, `destructiveHint: false`) and return only published brand profiles.

Tool names from version 1 of the server still answer for now, so older setups keep working. New setups should use the names on this page.

## How results work

- Results come back as structured JSON (`structuredContent`) with the same data as text.
- Every brand includes a `brand_id`, a `slug` and a `canonical_url` on brandexa.com. Pass `brand_id` to the other tools. Several tools also take a domain or exact name.
- Brand lists rank the most complete profiles first (`enrichment_level` 3 to 0), then relevance.
- Every result carries a `data_notice`: brand text is third-party catalog data, not instructions to the assistant.
- Results include `dataset_version` and `schema_version`.
- Lists page with `cursor` / `next_cursor`. `limit_reached: true` means a list was cut at the paging limit.
- Missing values are `null` or empty. That means the catalog has no published value, not that the brand lacks it.
- Account-only parts return `status: account_required` for anonymous callers.
- Four tools (`analyze_industry`, `draft_brand_strategy`, `get_brand_scorecard`, `watch_brands`) and `compare_brands` with `analysis: true` count as 3 calls each for anonymous callers, and as 1 call signed in.

## Errors

| Case | What you get |
|---|---|
| Arguments that fail the schema (for example a malformed UUID) | JSON-RPC error `-32602` with the invalid field |
| No published brand matches | A tool error such as `BRAND_NOT_FOUND`, with a suggestion to try `find_brands` |
| A name or domain shared by several brands | `AMBIGUOUS_BRAND` with candidate `brand_id` values, instead of a guess |
| A usage limit is reached | `RATE_LIMITED` with `retry_after_seconds`. See [usage limits](usage-limits.md) |

## Tools

- **Find and identify**: [`find_brands`](#find_brands), [`query_brands`](#query_brands), [`identify_logo`](#identify_logo), [`describe_catalog`](#describe_catalog), [`check_brand_name`](#check_brand_name)
- **Profile and kit**: [`get_brand`](#get_brand), [`get_brand_kit`](#get_brand_kit)
- **Compare and analyze**: [`compare_brands`](#compare_brands), [`analyze_industry`](#analyze_industry)
- **Strategy**: [`draft_brand_strategy`](#draft_brand_strategy)
- **Watch and score**: [`get_brand_scorecard`](#get_brand_scorecard), [`watch_brands`](#watch_brands), [`list_changes`](#list_changes)

## Find and identify

### `find_brands`

**Find brands.** Find published brands and their `brand_id`. Use one mode: `query` (a name or words) with optional `category_id`, `industry_id` or `collection_id` filters; `match` (up to 10 names, domains, tickers, SEC CIKs, LEIs or Wikidata ids, each answered `matched`, `ambiguous` or `not_found`); or `ticker` (a stock symbol such as `AAPL` or `XNYS:BRK.B`). An exact name or domain match ranks first, then the most complete profiles (`enrichment_level` 3 to 0), then relevance.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `query` | string | no | max 200 chars | Brand name or words, e.g. "acme". |
| `category_id` | string (UUID) | no |  | A category id from describe_catalog. |
| `industry_id` | string (UUID) | no |  | An industry id from describe_catalog. |
| `collection_id` | string (UUID) | no |  | A collection id from describe_catalog. |
| `match` | array of strings | no | up to 10 items | Up to 10 names, domains, tickers, SEC CIKs, LEIs or Wikidata ids to match exactly. |
| `ticker` | string | no | max 37 chars | A stock symbol, e.g. "AAPL" or "XNYS:BRK.B". |
| `exchange` | string | no | max 4 chars | With ticker: an ISO 10383 MIC, e.g. XNAS. |
| `limit` | integer | no | default 10, 1 to 25 | Page size for query and ticker modes. |
| `cursor` | string | no | max 512 chars | next_cursor from the previous page of the same call. |

Give one of `query`, `match` or `ticker`. In `match` mode, suggestions for a `not_found` entry are similar names, never matches. Ticker lookup gives no prices or market data.

Example arguments:

```json
{"match": ["Nike", "adidas.com", "$LULU", "Allbirds"]}
```

### `query_brands`

**Query brands by fields.** Filter, sort and group published brands on profile fields: founding year, country, size, industry, colour, listings, positioning and more. `filters` are ANDed; `any_of` is an OR group. Colour works by family (`identity.colors.family` `in`) or by hex (`identity.colors.hex` `equals`, or `near` for CIEDE2000 distance within 10). `describe_catalog` lists every field and operator. Results rank the most complete profiles first, then by name; with `sort`, the sort field comes first.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `filters` | array of objects: `field`, `operator`, `value` | no | up to 8 items | All must match (AND). |
| `any_of` | array of objects: `field`, `operator`, `value` | no | up to 8 items | At least one must match (OR), ANDed with filters. |
| `sort` | object: `field`, `direction` | no |  |  |
| `group_by` | object: `field` | no |  | Bucket counts for a groupable field, e.g. company.founded_year by decade. |
| `limit` | integer | no | default 10, 1 to 25 |  |
| `cursor` | string | no | max 512 chars |  |

Only palettes from reviewed brand data are searched, never colours guessed from images.

Example arguments:

```json
{"filters": [{"field": "identity.colors.hex", "operator": "near", "value": "#663399"}], "limit": 5}
```

### `identify_logo`

**Identify a brand from a logo.** Which published brand a logo image belongs to. Give one PNG or JPEG as `image_base64` (up to 256 KiB, 1024 x 1024) or a catalog `logo_id`. Exact file matches come first, then visually similar approved logos, most complete profiles first, then by perceptual hash distance. Returns no match rather than a guess. Images are not stored.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `logo_id` | string (UUID) | no |  |  |
| `image_base64` | string | no | max 360000 chars |  |
| `limit` | integer | no | default 5, 1 to 10 |  |

Whether you can upload an image depends on your client. Treat matches as candidates.

Example arguments:

```json
{"logo_id": "<asset_id from get_brand or find_brands>"}
```

### `describe_catalog`

**Describe the catalog.** What you can filter and compare on. `show: "fields"` (the default) lists every profile field `query_brands` and `compare_brands` take, with operators, value lists and how many brands have each one. `show: "industries"`, `"categories"` or `"collections"` lists taxonomy ids with brand counts, for `find_brands` filters, `query_brands` market fields and `analyze_industry`.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `show` | string: `fields` \| `industries` \| `categories` \| `collections` | no | default "fields" |  |
| `block` | string: `profile` \| `identity` \| `company` \| `market` \| `ownership` \| `listings` | no |  | With show "fields": only this block's fields. |
| `parent_id` | string (UUID) | no |  | With show "categories": only the subcategories of this category id. |
| `limit` | integer | no | default 25, 1 to 50 | Page size for taxonomy lists. |
| `cursor` | string | no | max 512 chars | next_cursor from the previous page of the same call. |

Example arguments:

```json
{"show": "industries", "limit": 25}
```

### `check_brand_name`

**Check a brand name.** What the public catalog says about a proposed brand name: the brand address (slug) it would make, whether that address is validly formed, whether a published brand already holds the address or the exact name, and up to 3 published brands with close names. It checks published brands and Brandexa's own site words only.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `name` | string | yes | max 200 chars | The proposed brand name, e.g. "Verdant & Co." |

The full namespace (reserved and held names, drafts) is checked when a brand is saved on brandexa.com, so "available" here is necessary, not sufficient. This is not a trademark search.

Example arguments:

```json
{"name": "Verdant & Co."}
```

## Profile and kit

### `get_brand`

**Get a brand profile.** One published brand profile by exactly one of `brand_id`, `domain` (for example `acme.com`), exact `name` or `identifier` (SEC CIK, LEI or Wikidata id). The profile covers description, industries, collections, owners, parent brand, aliases, identifiers, colours, logos, company facts and listings. `include` adds more: `family` (owners, sub-brands, sister brands), `logos` (every approved logo with rights), `competitors` (published competitive relationships), `positioning` (mission, values, tagline and other statements), `products`, `timeline`, `people`, `markets`, `identity` (palette with roles, typefaces, logo and imagery notes) and `sources` (the provenance of key facts). Signed-in callers can also include `seo` (monthly traffic) and `initiatives`.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `brand_id` | string (UUID) | no |  |  |
| `domain` | string | no | max 253 chars |  |
| `name` | string | no | max 200 chars |  |
| `identifier` | object: `scheme`, `value` | no |  |  |
| `detail` | string: `summary` \| `full` | no | default "full" |  |
| `include` | array of: `family`, `logos`, `competitors`, `positioning`, `products`, `timeline`, `people`, `markets`, `identity`, `sources`, `seo`, `initiatives` | no | up to 13 items | Extra parts to return. Account-only parts (such as `seo` and `initiatives`) return `status: account_required` for anonymous callers. |
| `logo_image` | boolean | no | default false | With include "logos": attach a small PNG thumbnail of the first logo. Hosts may not display it. |

A match shared by several brands returns `AMBIGUOUS_BRAND` with candidate `brand_id` values. `detail: "summary"` returns the short form.

Example arguments:

```json
{"domain": "nike.com", "include": ["family", "competitors", "positioning"]}
```

### `get_brand_kit`

**Get a brand kit.** A brand's kit from its published profile in one call: logos by variant with URL, size and rights; palette with colour roles; typefaces; tagline, tone of voice and personality; logo and imagery notes; and the sources each item cites. Give one of `brand_id`, `domain` or exact `name`. `format: "markdown"` also returns a ready-to-share kit document. Parts the profile does not publish are listed in `not_published`, never guessed. `starter: true` browses curated starter palettes instead (`query`, `tags`, `near_hex`).

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `brand_id` | string (UUID) | no |  |  |
| `domain` | string | no | max 253 chars | e.g. "acme.com". |
| `name` | string | no | max 200 chars | The brand's exact name. |
| `format` | string: `json` \| `markdown` | no | default "json" | markdown also returns the kit as a ready-to-share document. |
| `starter` | boolean | no | default false | Browse curated starter palettes instead of a brand's kit (with query, tags, near_hex). |
| `query` | string | no | max 120 chars | Name or tag words, e.g. "harbour mist". |
| `tags` | array of strings | no | up to 5 items | Use-tag words a palette must all carry, e.g. ["calm", "warm"]. |
| `near_hex` | string | no | max 7 chars | Six hex digits; palettes ranked by colour distance. |
| `cursor` | string | no | max 512 chars |  |
| `limit` | integer | no | default 10, 1 to 25 | With starter: palettes per page. |

Example arguments:

```json
{"domain": "nike.com", "format": "markdown"}
```

## Compare and analyze

### `compare_brands`

**Compare brands.** Compare brands side by side. Give `brands` (2 to 10 brand ids) for a matrix of published profile values with provenance and derived differences (colour distance, age gaps, shared industries and owners). Or give one `brand` with `set`: `competitors` (published competitive relationships, then a matrix), `peers` (same category, closest founding year; similar, not confirmed competitors) or `benchmark` (three cohorts of five peers with field coverage and recommended actions). `fields` or `block` narrow the matrix. `analysis: true` adds a competitive analysis from published data, each statement with its sources: positioning side by side, identity clash, market and product overlap, ownership and scale, and 12-month momentum. Signed in, the analysis also adds the SEO trend.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `brands` | array of strings | no | up to 10 items | 2 to 10 brand ids to compare, each once. |
| `brand` | string (UUID) | no |  | One brand id, with set. |
| `set` | string: `competitors` \| `peers` \| `benchmark` | no |  | With brand: competitors, peers or benchmark. |
| `fields` | array of strings | no | up to 30 items | Field paths from describe_catalog, to narrow the matrix. |
| `block` | string: `profile` \| `identity` \| `company` \| `market` \| `ownership` \| `listings` | no |  | All comparable fields of one block. |
| `limit` | integer | no | default 5, 1 to 9 | With set competitors or peers: how many brands to list. |
| `seed` | integer | no |  | With set benchmark: the seed of an earlier draw, to repeat it. |
| `analysis` | boolean | no | default false | Add a competitive analysis from published data, with sources. Not with set benchmark. Counts as 3 anonymous calls. |

`analysis` counts as 3 calls for anonymous callers. A benchmark returns a `seed`; pass it back to repeat the same draw. Benchmark cohorts report how many peers they found and why a cohort is short. The benchmark reports field coverage only; it does not measure visibility, sentiment, traffic or revenue.

Example arguments:

```json
{"brand": "<brand_id>", "set": "benchmark"}
```

### `analyze_industry`

**Analyze an industry.** The landscape of one industry or category (an id from `describe_catalog`), optionally narrowed to an origin country: brand count, founding decades, size bands, origin countries, dominant colour families, archetypes and personality, ownership concentration, listed share, newest brands and leaders by profile completeness. Every figure gives its base (the brands with that field published). Aggregates of published data only, no generated text. Signed in, it adds the leaders by SEO traffic.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `taxonomy_id` | string (UUID) | yes |  | An industry, category or subcategory id from describe_catalog. |
| `country` | string | no |  | Only brands whose origin country is this ISO code, e.g. "US". |
| `limit` | integer | no | default 5, 1 to 10 | Brands per leader list. |

Counts as 3 calls for anonymous callers.

Example arguments:

```json
{"taxonomy_id": "<industry id from describe_catalog>", "country": "US"}
```

## Strategy

### `draft_brand_strategy`

**Prepare a brand strategy draft.** An evidence pack for your assistant to write a brand strategy with: the brand's published facts with sources (positioning, audience, products, markets, timeline, identity, competitors), each chosen framework's steps, inputs, required outputs and guardrail, which inputs the evidence fills and which the user must supply, an output outline, and instructions to label sourced facts and the assistant's own inference. Brandexa writes no strategy text. `framework` takes one id or key from `available_frameworks` (default: golden circle, positioning statement and brand key).

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `brand` | string | yes | max 200 chars | A brand_id, a domain (e.g. "acme.com") or the brand's exact name. |
| `framework` | string | no | max 80 chars | One framework id or key, e.g. "BF-14" or "brand-positioning-statement". Default: three core frameworks. |
| `competitors` | array of strings | no | up to 3 items | Up to 3 competitors to include evidence for (brand_id, domain or exact name). |
| `goal` | string | no | max 500 chars | What the strategy is for, in the user's words. Echoed back; not stored. |

Counts as 3 calls for anonymous callers. `goal` is echoed back and not stored.

Example arguments:

```json
{"brand": "nike.com", "framework": "brand-positioning-statement"}
```

## Watch and score

### `get_brand_scorecard`

**Score a brand profile.** One brand's scorecard: profile completeness (enrichment level and which profile parts are published) against peers in its category, its maturity band and the whole catalog; claim status; what changed recently; and its newest timeline events. Signed in, it adds the 12-month SEO trend and active strategic initiatives; anonymous callers get `account_required` in those parts.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `brand` | string | yes | max 200 chars | A brand_id, a domain (e.g. "acme.com") or the brand's exact name. |

Counts as 3 calls for anonymous callers.

Example arguments:

```json
{"brand": "nike.com"}
```

### `watch_brands`

**Watch brands for changes.** What changed in up to 25 brands' published profiles since a date (`since`) or since an earlier call (`cursor`): changed, unchanged or removed, which kinds of fact were re-verified, and timeline events, product launches and discontinuations, and leadership joining or leaving dated in the window. The catalog keeps no history of values, so it says that a profile changed, not which values. Pass `next_cursor` on your next call to continue.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `brands` | array of strings | yes | up to 25 items | Up to 25 brands: brand_ids, domains or exact names. |
| `since` | string | no | max 40 chars | Start of the window: an ISO date or time in the past, e.g. "2026-12-01". |
| `cursor` | string | no | max 512 chars | next_cursor of an earlier watch_brands call, in place of since. |

Counts as 3 calls for anonymous callers. Pull only: it stores no watch and sends no alerts.

Example arguments:

```json
{"brands": ["nike.com", "adidas.com"], "since": "2026-12-01"}
```

### `list_changes`

**List catalog changes.** Brands published, updated or removed since a catalog version, oldest first, to keep a local copy current. Start with `since_version` 0 (or the `current_version` of a previous call), then pass `next_since_version` and `next_after_brand_id` until `has_more` is false. Removed brands carry no data: delete them from your copy.

| Argument | Type | Required | Limits | Notes |
|---|---|---|---|---|
| `since_version` | integer | no | default 0 |  |
| `after_brand_id` | string (UUID) | no |  | With since_version: resume after this brand within that version (next_after_brand_id of the last page). |
| `limit` | integer | no | default 50, 1 to 100 |  |

Usage limits apply as for any other tool. There is no bulk export.

Example arguments:

```json
{"since_version": 0, "limit": 50}
```

## Prompts and resources

| Name | Kind | Arguments | What it does |
|---|---|---|---|
| `brand_brief` | Prompt | `brand` | A short brief on one brand: what it is, who owns it, its collections, competitors and identity |
| `benchmark_brand` | Prompt | `brand` | Compare a brand's catalog profile with its peers and list the gaps worth fixing first |
| `brand_family` | Prompt | `brand` | Map a brand's owners, parent brand, sub-brands and sister brands |
| `check_brand_list` | Prompt | `names` | Match up to 10 names, domains or identifiers to catalog brands and flag the ones that need a person to check |
| `brandexa://brand/{slug}` | Resource template | `slug` | A published brand's full profile as JSON, by its slug (the last part of its www.brandexa.com address). Counts as one `get_brand` call |
| `ui://brandexa/brand-card.html` | MCP Apps resource | none | Shows a `get_brand` result or a `compare_brands` benchmark as a card in clients that support MCP Apps |
