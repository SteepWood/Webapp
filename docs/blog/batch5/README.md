# SteepWood Blog Batch 5 — 14-Day Publishing Package (Start Here)

14 SEO blog posts, one per day, dated **Tuesday 17 November to Monday 30 November 2026** (the day after Batch 4 finished, up to today), **all published at once on 30 November 2026**. Target markets: Newcastle, Port Stephens and the Hunter Valley, the Central Coast (Terrigal, Erina, Gosford, Wyong), Sydney (North Sydney, the Hills, Penrith, city-wide) and Wollongong. Services: office fitout, shops and hospitality, commercial joinery, kitchen installation, decking and outdoor kitchens, and custom home office joinery.

Prepared for Cursor to implement on steepwood.com.au in two phases:

- **Phase 1:** publish all 14 posts. 25 image slots use the owner's photos (already cleaned, cropped and tagged). The other 45 slots get on-brand placeholders.
- **Phase 2:** generate and install the remaining 45 photorealistic images in the existing site style.

---

## 1. Start here (for Cursor)

1. Read this README.
2. Run `cursor/CURSOR_PROMPT-BATCH5-PUBLISH-ALL-NOW.md`. It uses Phase 1 (`cursor/CURSOR_PROMPT-BATCH5-PHASE1.md`) for everything, includes the site-wide licence fix, and pauses for a report.
3. When Phase 1 is live and accepted, run `cursor/CURSOR_PROMPT-BATCH5-PHASE2.md`.
4. After Phase 2, run `cursor/CURSOR_PROMPT-BATCH5-GOOGLE-INDEXING.md`.
5. Posts ship with `[[FAQ]]` markers. Run `python3 scripts/build_and_validate.py --build` only if the site template does not render FAQs from frontmatter (Phase 1 Step 2 explains).
6. Straight after go-live, run the backfill pass in `PUBLISHING-SCHEDULE.md`.
7. Copy this folder into the repo at `docs/blog/batch5/` and save `research/NSW-MARKET-RESEARCH-BATCH5.md` as `docs/blog/PERPLEXITY-BLOG-BATCH5-RESEARCH-HANDOFF.md`.

Shared inputs reused from earlier batches (unchanged): `blog-batch2/SHARED_CONTEXT.md`, `blog-batch2/cursor/SCHEMA-SPEC.md`, `blog-batch2/cursor/LOCAL-SEO-PLAYBOOK.md`, `blog-batch2/images/ART-DIRECTION.md`, and the Batch 3 and 4 implementation already live.

## 2. What is in the package

| Path | Contents |
| --- | --- |
| `posts/` | 14 posts, Markdown with frontmatter, validated |
| `PUBLISHING-SCHEDULE.md` | Dates, timestamps, keywords, categories, 14-day GBP routine, backfill links, optional forward schedule |
| `KEYWORD-MAP.md` | Primary and secondary keywords, cannibalisation check against the 76 live posts, anchor rules, clusters |
| `research/NSW-MARKET-RESEARCH-BATCH5.md` | Location data, competitors by market, gaps, keyword strategy, structure, schema, local SEO actions, measurement, sources |
| `research/LOCATION-STRATEGY.md` | Sub-market tiers, GBP constraint, location by post, next sub-markets |
| `research/POST-BRIEFS-01-14.md` | One brief per post: keywords, meta, sources, H2s, links, FAQ, flags |
| `research/RESEARCH-{slug}.md` (14) | Per-post record: word count, keywords, schema service node, sources, links, image alts, owner flags |
| `research/IMAGE-ALT-TEXT.md` | 70 alt texts, with source (owner photo or generate) |
| `images/ready/public/blog/` | 25 owner photos at final size, ready to copy into `public/blog/` |
| `images/IMAGE-PROMPTS.md` | 45 photorealistic prompts to generate, 25 slots marked SKIP |
| `images/image-metadata.json` | 70 metadata records (alt, title, caption, IPTC, loading hints, source, prompt) |
| `images/blog-image-manifest.json` | Slug → slot → alt and source; input for placeholders and generation |
| `cursor/` | Publish-all, Phase 1, Phase 2 and Google indexing prompts |
| `scripts/` | Validator, handoff builder, image pack builder, owner photo preparation |

## 3. The 14 posts

| # | Date | Post | Primary keyword | Category | Images ready |
| ---: | --- | --- | --- | --- | --- |
| 1 | 17 Nov | `office-fitout-north-sydney` | office fitout North Sydney | Commercial | hero, og |
| 2 | 18 Nov | `outdoor-kitchen-newcastle` | outdoor kitchen Newcastle | Decking | hero, og |
| 3 | 19 Nov | `custom-kitchens-terrigal-erina` | custom kitchens Terrigal | Kitchen Design | hero, og |
| 4 | 20 Nov | `deck-builders-port-stephens` | deck builders Port Stephens | Decking | none |
| 5 | 21 Nov | `bar-fitout-sydney` | bar fitout Sydney | Commercial | hero, og |
| 6 | 22 Nov | `home-office-joinery-hills-district` | home office joinery Hills District | Home Offices | hero, og, inline-wide |
| 7 | 23 Nov | `office-fitout-wollongong` | office fitout Wollongong | Commercial | hero, og |
| 8 | 24 Nov | `shop-fitout-penrith` | shop fitout Penrith | Commercial | none |
| 9 | 25 Nov | `cellar-door-fitout-hunter-valley` | cellar door fitout Hunter Valley | Commercial | hero, og |
| 10 | 26 Nov | `deck-builders-central-coast` | deck builders Central Coast | Decking | none |
| 11 | 27 Nov | `kitchen-installation-port-stephens` | kitchen installation Port Stephens | Kitchen Design | none |
| 12 | 28 Nov | `timber-slat-wall-sydney` | timber slat wall Sydney | Materials | all 5 |
| 13 | 29 Nov | `reception-desk-sydney` | reception desk Sydney | Commercial | hero, og, inline-01 |
| 14 | 30 Nov | `barber-shop-fitout-newcastle` | barber shop fitout Newcastle | Commercial | hero, og |

Every post: 1,000–1,900 words; primary keyword in the title, H1, slug, meta description and first 100 words; 6+ H2s; 2+ tables; 4+ inline sources; one SteepWood CTA block; 5 FAQs (FAQPage); the trust line with ABN, licence 505342C, $20M public liability and 10-year structural warranty; links only to live pages or earlier Batch 5 posts.

Validator result: **14 posts checked, 0 errors, 0 warnings.**

## 4. Why these topics and locations

Full evidence in `research/NSW-MARKET-RESEARCH-BATCH5.md`. In short:

- **North Sydney and Wollongong offices:** two strong office markets (Wollongong vacancy fell to 13.4 per cent) with fitout firms but no joiner-written guides.
- **Bars, cellar doors and barber shops:** owners search for joinery, and the ranking pages are builders and estimators.
- **Port Stephens and the Central Coast:** fast growth (597 Port Stephens dwelling approvals; 861 new Central Coast houses) and directory-led search results.
- **Penrith and the Hills:** $1.24bn non-residential approvals in Penrith and 1,319 new houses in the Hills.
- **Reception desks and slat walls:** product searches dominated by catalogue sellers, with no plain-English guide to AS 1428.2 or NCC fire groups.

## 5. Owner confirmations

Confirm these when you can; Cursor then edits the affected posts and updates `dateModified`.

| # | Item | Affects |
| --- | --- | --- |
| 1 | **Licence number.** The live site footer and the company records show **NSW Contractor Licence 505342C (Carpenter)**. The 10 Batch 4 posts say "Carpentry Contractor Licence 489553C", which is the nominated supervisor's personal licence. Batch 5 uses 505342C and the publish prompt fixes the Batch 4 posts. Confirm 505342C is the number you want on every post. | All 14, plus Batch 4 |
| 2 | **Deck licence wording.** Softened as agreed: decks sit within the carpentry licence, and larger structural decks may need another licence class, which we flag at quote stage. | Posts 2, 4, 10 |
| 3 | **Build `/decking` pages?** Decking posts link to `/locations/...` and `/quote` only. | Posts 2, 4, 10 |
| 4 | **Named clients and competitors.** Posts name no SteepWood clients. Competitors are named as market context only. Say if case studies can be added or a competitor name removed. | Posts 1, 5, 7, 8, 14 |
| 5 | **Lead times and install durations.** Planning ranges as written. Confirm they match SteepWood practice. | Posts 3, 6, 11, 13 |
| 6 | **Home office "from $3,000"** on the live page. Confirm it still applies beside the published Hills ranges. | Post 6 |
| 7 | **Owner photos are AI-generated illustrations.** The generator badge was removed for a clean look, but each file keeps honest metadata (IPTC DigitalSourceType trainedAlgorithmicMedia) and the "Illustrative image" caption. Do not describe them as completed SteepWood projects. Supply real job photos to replace any slot. | 25 slots |
| 8 | **Wollongong page price.** The live `/office-fitout/wollongong` page shows $80k–$250k. That fits the per-m² ranges in post 7 for 100–150 m². Confirm it still reflects SteepWood pricing. | Post 7 |
| 9 | **Cellar door work.** Confirm SteepWood wants to promote winery and cellar door fitouts before GBP and email promotion. | Post 9 |

## 6. Images

70 slots (5 per post). 25 use the owner's photos: cleaned (badge removed), cropped to final size, compressed under budget and tagged with SteepWood creator and copyright plus the AI-disclosure field. 45 are generated in Phase 2 from prompts in the locked six-block style, with new region clauses for North Sydney, Port Stephens, the Hills, Wollongong and Penrith. Two owner photos (vanity, Japandi living room) were not a fit for this batch and are unused.
