# Cursor Prompt — Batch 5, Phase 1: Publish 14 posts (25 owner photos, 45 placeholders)

Run this with `CURSOR_PROMPT-BATCH5-PUBLISH-ALL-NOW.md`, which sets the go-live order and checks. Work through the steps in order. Do not skip Step 0.

**Phase 1 scope.** All 14 Batch 5 posts imported, routed and live today (Monday 30 November 2026), back-dated one per day from 17 to 30 November 2026, with full schema. **25 image slots use owner photos that are already cleaned, cropped and tagged** in `images/ready/public/blog/` and are copied straight in. **The other 45 slots get placeholders at final dimensions.** No image generation in this phase. Phase 2 (`CURSOR_PROMPT-BATCH5-PHASE2.md`) replaces the 45 placeholders only.

**Inputs (this package):**

```
blog-batch5/
├── README.md                         overview and owner-confirmation list
├── PUBLISHING-SCHEDULE.md            14 dates, timestamps, keywords, GBP routine, backfill
├── KEYWORD-MAP.md                    keywords, cannibalisation check, clusters
├── posts/{slug}.md                   × 14 article bodies with frontmatter
├── scripts/
│   ├── build_and_validate.py         validator; --build expands [[FAQ]] markers
│   ├── build_handoff.py              rebuilds research records and briefs
│   ├── build_image_pack.py           builds prompts, metadata and manifest
│   └── image_data.py                 per-image subjects and alt text
├── images/
│   ├── IMAGE-PROMPTS.md              45 prompts to generate + 25 marked SKIP
│   ├── image-metadata.json           70 SEO metadata records (source: owner-photo | generate)
│   ├── blog-image-manifest.json      slug → slot → {alt, source}
│   └── ready/public/blog/{slug}/{slot}.jpg   25 owner photos, final size and metadata
├── research/
│   ├── NSW-MARKET-RESEARCH-BATCH5.md competitors, gaps, locations, keywords, schema
│   ├── LOCATION-STRATEGY.md          sub-market tiers and location by post
│   ├── POST-BRIEFS-01-14.md          one brief per post
│   ├── RESEARCH-{slug}.md × 14       per-post record, schema service node, owner flags
│   └── IMAGE-ALT-TEXT.md             70 alt texts
└── cursor/
    ├── CURSOR_PROMPT-BATCH5-PUBLISH-ALL-NOW.md
    ├── CURSOR_PROMPT-BATCH5-PHASE1.md   this file
    └── CURSOR_PROMPT-BATCH5-PHASE2.md   image generation and install
```

Reused without changes: `blog-batch2/cursor/SCHEMA-SPEC.md`, `blog-batch2/cursor/LOCAL-SEO-PLAYBOOK.md`, `blog-batch2/SHARED_CONTEXT.md`, and the Batch 3 and 4 implementation already live on the site.

---

## Step 0 — Inspect before changing anything

Report what you find before writing code.

1. Open a live Batch 4 post, for example `childcare-centre-joinery-nsw`. Record the exact frontmatter field names, order and value types. Batch 5 must match them field for field.
2. Confirm the post template renders the hero, OG, inline images, breadcrumb, category eyebrow, reading time, author aside, related articles, FAQ, CTA blockquote and footer CTA the same way it did for Batch 4.
3. Confirm the **Commercial**, **Kitchen Design**, **Decking**, **Home Offices** and **Materials** categories exist.
4. Find how Batch 4 rendered the FAQ (frontmatter, body, or both) and repeat it.
5. Find the sitemap, RSS and JSON-LD code used for Batch 4.
6. Find the Batch 3/4 placeholder script and manifest location.

**Report all six findings, then continue.** If the Batch 5 frontmatter does not match the live schema, adapt the posts to the live schema. Never change the live schema to fit the posts.

---

## Step 1 — Guardrails (hard failures)

- **Never modify, republish or duplicate the 76 live posts** (6 Batch 1, 30 Batch 2, 30 Batch 3, 10 Batch 4), except the backfill link additions listed in `PUBLISHING-SCHEDULE.md` and the licence fix ("Carpentry Contractor Licence 489553C" → "Contractor Licence 505342C (Carpenter)") in the publish-all prompt.
- **Never recreate the retired slugs** (301 redirected): `kitchen-storage-planning-australia`, `joinery-materials-guide-2pac-timber`, `australian-home-joinery-trends-2026`.
- **Do not touch the redirect map** except to confirm it.
- **Do not create new service or location pages.** Posts link only to existing pages. `/decking` does not exist and needs owner approval first (README §5 item 3).
- **Do not change the design system.** No new fonts, colours, radii or components.
- **Keep the diff to blog content, images, schema, sitemap and the docs folder.** No repo-wide prettier or eslint runs.

---

## Step 2 — Build and validate

From `blog-batch5/`:

```bash
python3 scripts/build_and_validate.py           # must report: 14 posts checked, 0 errors, 0 warnings
python3 scripts/build_and_validate.py --build   # expands [[FAQ]] into "## Frequently asked questions" + H3 Q&As
```

If the live template renders FAQ from frontmatter (Step 0.4), skip `--build` and delete the `[[FAQ]]` marker line instead, so the FAQ is not shown twice. Every FAQ in the schema must be visible on the page.

---

## Step 3 — Import

1. Copy each `posts/{slug}.md` into the content directory with the live file extension.
2. Map the frontmatter to the live schema, exactly as Batch 4 was mapped (`primaryKeyword`, `secondaryKeywords`, `locationFocus`, `internalLinks`, `relatedPosts`).
3. `datePublished` = frontmatter date at **07:00 Australia/Sydney, +11:00**. Example: `2026-11-17T07:00:00+11:00`. `dateModified` = `2026-11-30T07:00:00+11:00` for all 14.
4. Render the `> **STEEPWOOD ...` blockquote with the CTA component Batch 4 used.

### MDX safety pass

```bash
grep -rn '<[0-9]' posts/ || echo "clean"
```

Check that every table row has the same number of columns as its header.

---

## Step 4 — Images: 25 owner photos now, 45 placeholders

Five image slots per post at exact final dimensions, so layout, CLS and OG previews are right now and Phase 2 is a file swap.

| File | Dimensions | Purpose |
| --- | --- | --- |
| `hero.jpg` | 1600 × 1000 | Article hero |
| `og.jpg` | 1200 × 630 | Open Graph and Twitter card |
| `inline-01.jpg` | 1200 × 900 | Two-up grid, left |
| `inline-02.jpg` | 1200 × 900 | Two-up grid, right |
| `inline-wide.jpg` | 1600 × 1000 | Full width, after the FAQ |

Path: `public/blog/{slug}/{slot}.jpg`. **Do not overwrite any Batch 1–4 image folder.**

1. **Owner photos (25 files).** Copy `blog-batch5/images/ready/public/blog/` into `public/blog/` as is:
   ```bash
   cp -rn blog-batch5/images/ready/public/blog/. public/blog/
   ```
   These are already cropped, compressed (under 400 KB at 1600 px, under 250 KB at 1200 px) and tagged. Do not re-encode or resize them. In `images/image-metadata.json` they have `"source": "owner-photo"`.
2. **Placeholders (45 files).** For every record with `"source": "generate"`, make a placeholder with the Batch 3/4 placeholder script and `blog-batch5/images/blog-image-manifest.json`. The script must skip any slot whose `source` is `owner-photo` and any file that already exists.
3. **Check:** 70 files under the 14 new folders, every one at its exact size.

Alt text is final now. Wire alt, title and caption from `images/image-metadata.json` for all 70. Hero alt equals frontmatter `hero.alt`. Show the caption "Illustrative image from SteepWood's guide: {title}." the same way Batch 4 does, for owner photos too: the owner photos are AI-generated illustrations, not photos of completed SteepWood jobs.

---

## Step 5 — Schema

Implement `blog-batch2/cursor/SCHEMA-SPEC.md` exactly, with the Batch 3 additions, which Batch 5 keeps:

- One JSON-LD `@graph` per post: `BlogPosting`, `BreadcrumbList`, `FAQPage`, Organization/LocalBusiness reference, `ImageObject` hero.
- `BlogPosting.about` → `Service` node with `serviceType` from the "Service node" line in each `research/RESEARCH-{slug}.md` (Office fitout, Shopfitting, Commercial joinery, Custom kitchen joinery, Outdoor kitchen joinery, Deck construction, Home office joinery).
- `BlogPosting.spatialCoverage` → `Place` nodes from `locationFocus`.
- No `Product`, `Offer` or article-level `Review`. Do not add decking to `hasOfferCatalog` or `makesOffer`.

Validate at least five posts (Commercial, Kitchen Design, Decking, Home Offices, Materials) in the Rich Results Test and Schema Markup Validator. Zero errors.

---

## Step 6 — Dates and order

No date gate is needed: every date is 30 November 2026 or earlier. Keep the existing date gate code in place.

On `/blog` the newest post is `barber-shop-fitout-newcastle` (30 Nov). The oldest Batch 5 post, `office-fitout-north-sydney` (17 Nov), sits just above Batch 4's `childcare-centre-joinery-nsw` (16 Nov). Category archives and RSS sort the same way.

---

## Step 7 — Internal links and sitemap

1. Extract every internal href in the 14 posts and confirm each returns 200 on the preview:
   ```bash
   grep -rhoE '\]\(/[^)]+\)' blog-batch5/posts/ | sed 's/^](//;s/)$//' | sort -u
   ```
2. Confirm no post links to a later-dated Batch 5 post (the validator checks this).
3. No trailing slashes on body hrefs.
4. All 14 posts in the sitemap with `lastmod` = `2026-11-30`. Add the images to `sitemap-images.xml` if the site has one.

---

## Step 8 — Store the research in the repo

Copy `blog-batch5/` to `docs/blog/batch5/` (skip `images/ready/`, those files go to `public/`). Save `research/NSW-MARKET-RESEARCH-BATCH5.md` as `docs/blog/PERPLEXITY-BLOG-BATCH5-RESEARCH-HANDOFF.md` next to the Batch 2, 3 and 4 handoff files. Docs only; nothing in `docs/` is built into the site.

---

## Step 9 — Acceptance checklist

**Build and routing**

- [ ] Build passes with zero errors and no new warnings
- [ ] All 14 posts render at `/blog/{slug}` with every template block intact
- [ ] The 76 live posts unchanged, except backfill link additions and the licence fix
- [ ] `grep -rn "489553C"` returns nothing in post content (it may remain only where it names the nominated supervisor, if the site does that); `grep -rn "Pavit Cabinetry"` returns nothing
- [ ] Retired slugs still return 301

**Content**

- [ ] Validator: 14 posts, 0 errors, 0 warnings
- [ ] FAQ visible once per post
- [ ] No emoji, no markdown italics, no exclamation marks
- [ ] Author is Sukhveer Kaur on all 14

**Images**

- [ ] 25 owner photos copied byte-for-byte from `images/ready/public/blog/` (check with `cmp`)
- [ ] 45 placeholders at exact dimensions under `public/blog/{slug}/`
- [ ] Alt, title and caption wired from `image-metadata.json`
- [ ] OG card renders in a link-preview tool

**Schema**

- [ ] Rich Results Test zero errors on five posts across five categories
- [ ] Every FAQ in the markup is visible on the page

**Dates and indexing**

- [ ] `datePublished` 2026-11-17 to 2026-11-30, all +11:00; `dateModified` 2026-11-30T07:00:00+11:00
- [ ] Sitemap and RSS list all 14
- [ ] Sitemap submitted in Search Console

---

## Step 10 — Report back

Report: files added, files modified, owner photos copied (25) and placeholders made (45), frontmatter mapping, FAQ rendering choice, link audit result, schema validation result, the docs copy, and open owner-confirmation items (README §5).
