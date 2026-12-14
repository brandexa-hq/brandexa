# Example prompts

Each prompt lists the tool your assistant is expected to call. Assistants choose tools themselves, so the exact calls can differ. Replace anything in brackets.

| Prompt | Expected tool | What to expect |
|---|---|---|
| Use Brandexa to find the public profile for nike.com. Include the profile link and tell me which fields are unavailable. | `get_brand` | One profile with its brandexa.com link. Missing fields are reported as unavailable |
| Which of these are Brandexa brands: Nike, Instagram, $LULU, tesla.com? | `resolve_brands` | Each name marked matched, ambiguous or not found |
| List the available categories, then find brands in Athletic shoes. | `list_taxonomies`, then `search_brands` | Category ids, then brands filtered by that category |
| Benchmark lululemon against 15 other brands. Show the three groups separately, separate missing data from real gaps and give me three actions. | `get_brand_benchmark` | Up to five brands each in category, similar age and random groups. Short groups are explained. Actions come from field coverage only |
| Who are Nike's main competitors? | `get_competitors` | Published competitors first, then category peers labelled as peers |
| Who owns [brand], and what other brands are in its family? | `get_brand_family` | Owners, parent, sub-brands and sister brands where published. Empty lists mean no published relation |
| Find the brands behind the tickers NVDA and MSFT. Separate the issuer's own brands from associated brands. | `get_brands_by_ticker` or `resolve_brands` | Listings with exchange, issuer and source. No prices |
| Find brands with colors close to #663399. Show the matched hex codes and profile links. | `get_brands_by_color` | Brands with reviewed palettes near that color |
| Retrieve the primary logo for Nike. Include the asset URL, variant and rights note. | `get_brand_logo` | A logo URL, size and rights note. A different variant is marked as a fallback |
| Which brand might this uploaded logo belong to? | `get_brands_by_logo` | Exact or similar matches, or no match. Needs a client that can send images |
| What has changed in the Brandexa catalog since version [n]? | `list_changes` | Published, updated and removed brands, oldest first |

## Tips

- Ask your assistant to name the Brandexa tool it used, so you know the answer came from the catalog.
- Ask it to link each brand's profile, so you can check the source.
- Ask it not to fill missing fields with guesses.
