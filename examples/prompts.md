# Example prompts

Each prompt lists the tool your assistant is expected to call. Assistants choose tools themselves, so the exact calls can differ. Replace anything in brackets.

| Prompt | Expected tool | What to expect |
|---|---|---|
| Use Brandexa to find the public profile for nike.com. Include the profile link and tell me which fields are unavailable. | `get_brand` | One profile with its brandexa.com link. Missing fields are reported as unavailable |
| Which of these are Brandexa brands: Nike, adidas.com, $LULU, Allbirds? | `find_brands` (match) | Each name marked matched, ambiguous or not found. Suggestions are similar names, not matches |
| Find the brands behind the tickers NVDA and MSFT. Separate the issuer's own brands from associated brands. | `find_brands` (ticker) | Listings with exchange, issuer and source. No prices |
| Find green energy brands founded after 2000. | `describe_catalog`, then `query_brands` | Field and taxonomy ids, then brands filtered on industry and founding year |
| Find brands with colors close to #0057B8. Show the matched hex codes and profile links. | `query_brands` | Brands with reviewed palettes near that color |
| Which brand might this uploaded logo belong to? | `identify_logo` | Exact or similar matches, or no match. Needs a client that can send images |
| Is the name [name] taken by a published brand? | `check_brand_name` | The address the name would make, whether a published brand holds it, and close names. Not a trademark search |
| Who owns [brand], and what are its mission and products? | `get_brand` with `family`, `positioning` and `products` | Owners, parent and sister brands, positioning statements and products where published |
| Give me the brand kit for [brand] as a Markdown document. | `get_brand_kit` | Logos, palette, typefaces, tagline and tone of voice with sources. Unpublished parts are listed, not guessed |
| Benchmark [your domain] against 15 other brands. Show the three groups separately, separate missing data from real gaps and give me three actions. | `find_brands` or `get_brand`, then `compare_brands` (benchmark) | Up to five brands each in category, similar maturity and random groups. Short groups are explained. Actions come from field coverage only |
| Compare [brand] with its competitors and include the analysis. | `compare_brands` (competitors, analysis) | Published competitors in a matrix, and a competitive analysis with a source for each statement |
| What does the [industry] landscape look like on Brandexa? | `describe_catalog`, then `analyze_industry` | Founding decades, sizes, countries, colour families, ownership and leaders, each figure with its base |
| Use Brandexa's evidence to draft a positioning statement for [brand]. | `draft_brand_strategy` | Sourced facts and framework steps. Your assistant writes the draft and marks its own inference |
| How complete is [brand]'s profile compared with its peers? | `get_brand_scorecard` | Completeness against category peers, similar brands and the catalog, with recent changes |
| What changed for [brand], [competitor] and [competitor] since [date]? | `watch_brands` | Changed, unchanged or removed, with dated launches and leadership moves. It says that a profile changed, not the old values |
| What has changed in the Brandexa catalog since version [n]? | `list_changes` | Published, updated and removed brands, oldest first |

Without an account, `analyze_industry`, `draft_brand_strategy`, `get_brand_scorecard`, `watch_brands` and `compare_brands` with analysis count as 3 calls each. See [usage limits](../docs/usage-limits.md).

## Tips

- Ask your assistant to name the Brandexa tool it used, so you know the answer came from the catalog.
- Ask it to link each brand's profile, so you can check the source.
- Ask it not to fill missing fields with guesses.
