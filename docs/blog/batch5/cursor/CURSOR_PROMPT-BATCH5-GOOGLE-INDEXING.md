# Cursor Prompt — Batch 5: Google indexing after go-live

**When to run:** after Phase 1 and Phase 2 are both live on https://steepwood.com.au, and after the licence fix (505342C) has been deployed. Run this last, so Google crawls the final version of each page: real images, final links and the correct licence.

**What this does:** Cursor makes sure every page is ready to be indexed, then lets Bing know straight away. You then do the two Google steps in Search Console. They are clicks in your Google account, and Cursor cannot do them for you.

**Why part of it is manual:**
- Google's Indexing API is only for job posting and livestream pages, not blog posts ([Google Search Central](https://developers.google.com/search/apis/indexing-api/v3/quickstart?hl=en)).
- The old sitemap "ping" URL no longer works ([Google Search Central Blog](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping)).
- The supported ways are a sitemap submitted in Search Console (or through the Search Console API) and "Request indexing" in URL Inspection ([Search Console Help](https://support.google.com/webmasters/answer/7451001?hl=en)).
- The URL Inspection API can report whether a page is indexed, but it cannot request indexing ([SearchConsole.ai API reference](https://searchconsole.ai/knowledge-base/api-quota-reference)).

---

## The 14 new URLs (request indexing in this order, oldest first)

1. https://steepwood.com.au/blog/office-fitout-north-sydney/
2. https://steepwood.com.au/blog/outdoor-kitchen-newcastle/
3. https://steepwood.com.au/blog/custom-kitchens-terrigal-erina/
4. https://steepwood.com.au/blog/deck-builders-port-stephens/
5. https://steepwood.com.au/blog/bar-fitout-sydney/
6. https://steepwood.com.au/blog/home-office-joinery-hills-district/
7. https://steepwood.com.au/blog/office-fitout-wollongong/
8. https://steepwood.com.au/blog/shop-fitout-penrith/
9. https://steepwood.com.au/blog/cellar-door-fitout-hunter-valley/
10. https://steepwood.com.au/blog/deck-builders-central-coast/
11. https://steepwood.com.au/blog/kitchen-installation-port-stephens/
12. https://steepwood.com.au/blog/timber-slat-wall-sydney/
13. https://steepwood.com.au/blog/reception-desk-sydney/
14. https://steepwood.com.au/blog/barber-shop-fitout-newcastle/

Use the trailing slash. The live site redirects to it, and the canonical tag uses it.

---

## Part A — Cursor: indexing readiness

### A1. Check every blog URL

Write `scripts/indexing-check.mjs` (Node, no new dependencies). Have it read `https://steepwood.com.au/sitemap.xml` and, for every `/blog/` URL plus the 14 URLs above, check:

| Check | Pass |
| --- | --- |
| HTTP status | 200 at the trailing-slash URL, with no redirect chain |
| Canonical | `<link rel="canonical">` equals the URL itself |
| Robots | no `noindex` in the meta robots tag or the `X-Robots-Tag` header |
| Sitemap | the URL is listed in `sitemap.xml` |
| Images | the hero, og and 3 inline images return 200 and are listed in `sitemap-images.xml` |
| Placeholders | no placeholder image left on the page |
| JSON-LD | every `application/ld+json` block parses; BlogPosting, BreadcrumbList and FAQPage are present; every `legalName` is "Pavit Pty Ltd" and any licence identifier is 505342C |
| Name and licence | the page text does not contain "Pavit Cabinetry" or "Licence 489553C" |
| Internal links | at least 3 internal links to other live pages, and none of them 404 |

Print a table and exit non-zero if anything fails. Fix any failure, then deploy and re-run until all checks pass.

### A2. Make sitemap `lastmod` accurate

If this was fixed in Batch 4, just confirm it still holds. On 16 Nov 2026 about 197 URLs in the live sitemap all showed the same build time as their `lastmod`. Google only trusts `lastmod` when it is accurate ([Google Search Central Blog](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping)).

- **Blog posts:** use `dateModified`, as Batch 3 posts already do.
- **Service, location and static pages:** use the date their content last changed, from the CMS or database `updatedAt`, or from the file's last git commit date. Never use `new Date()` at build time.
- **Check:** the 14 new posts show `lastmod` `2026-11-30`, and earlier posts edited by the licence fix or the backfill show the date they were edited.
- **Robots.txt:** keep the two existing `Sitemap:` lines. Both are already correct.

### A3. Let Bing know now (IndexNow)

IndexNow tells Bing and the other IndexNow engines about new pages straight away. Google does not use it, but Bing powers Copilot and several AI search tools.

1. If Batch 4 already set up IndexNow, reuse the existing key and script. Otherwise generate a 32-character hex key. Save it as `public/{key}.txt`, with the key as the only content, so it is served at `https://steepwood.com.au/{key}.txt`.
2. Add `scripts/indexnow-submit.mjs`. It POSTs JSON to `https://api.indexnow.org/indexnow` with `host`, `key`, `keyLocation` and `urlList`.
3. The `urlList` is the 14 new URLs, every earlier post edited by the licence fix or the backfill, `/blog/`, and the two sitemaps.
4. Deploy first, then run the script. A 200 or 202 response means accepted.

### A4. Optional: submit the sitemap through the Search Console API

Only do this if I give you a Google Cloud service account that I have added in Search Console (Settings → Users and permissions) as an Owner or Full user. If I don't, skip it, because I'll submit the sitemap by hand in Part B.

- `scripts/gsc-submit-sitemaps.mjs`: call `sitemaps.submit` for `sitemap.xml` and `sitemap-images.xml` on the property (`sc-domain:steepwood.com.au` or `https://steepwood.com.au/`, whichever exists) ([Search Console API](https://developers.google.com/webmaster-tools/v1/sitemaps/submit)).
- `scripts/gsc-inspect.mjs`: run URL Inspection for the 14 URLs and print the coverage state, the last crawl time and Google's chosen canonical. This only reads the status; it cannot request indexing.
- Keep the service account key in `.env.local` and in the Vercel environment variables only. Never commit it.

### A5. Report back

- The A1 table, with all checks passing
- A sample of 5 `lastmod` values before and after A2
- The IndexNow response code and how many URLs were sent
- If A4 ran: the sitemap submit result and the 14 inspection states

---

## Part B — You: Google Search Console (about 15 minutes)

Do this the same day Cursor reports Part A done.

1. Open [Google Search Console](https://search.google.com/search-console) and pick the steepwood.com.au property.
2. **Sitemaps** (left menu): you do not need to submit them again. Just check that `sitemap.xml` and `sitemap-images.xml` show "Success" and a recent "Last read" date. If either shows an error, submit it again.
3. **URL Inspection** (search bar at the top): paste URL 1 from the list above, wait for the result, then click **Request indexing**. Repeat for URLs 2 to 14, oldest first.
4. If you see "Quota exceeded", stop there and continue the next day. Google sets a daily limit on these requests and does not publish the number.
5. If you have requests left, request indexing for the main service pages these posts support: `/office-fitout/wollongong`, `/office-fitout/sydney`, `/shopfitting/newcastle`, `/commercial-joinery/hunter-valley`, `/custom-kitchen-joinery/central-coast` and `/home-office-joinery/sydney`.
6. **Bing:** open [Bing Webmaster Tools](https://www.bing.com/webmasters), if not already set up in Batch 4, choose "Import from Google Search Console" (one time only). The sitemaps are already submitted, so you do not need to submit them again.

Request indexing only once per URL. Asking again does not make it faster.

---

## Part C — Check progress

| When | Where in Search Console | What you want to see |
| --- | --- | --- |
| Day 2–3 | Sitemaps | Both sitemaps "Success", last read date recent |
| Day 7 | URL Inspection on each of the 14 | "URL is on Google" for most |
| Day 14 | Pages report (Indexing → Pages) | All 14 indexed |
| Day 28 | Performance → Search results, filter Page contains `/blog/` | Impressions for the primary keywords in KEYWORD-MAP.md |

**If a page says "Discovered – currently not indexed":**
- Add one more internal link to it from a strong page, such as the matching service page or a popular older post.
- Wait a week.

**If a page says "Crawled – currently not indexed":**
- Check that the page adds something the matching service page doesn't (local detail, a cost table, FAQs).
- Strengthen the intro, then request indexing once more.

**If Google chose a different canonical:**
- Send me the URL and the canonical Google chose. Two pages are probably too similar.

---

## Cursor message to paste

Attach this file, then paste:

```
Phase 1 and Phase 2 are live. Now do Google indexing.

Follow "Cursor Batch 5 — Google Indexing After Go-Live.md" (also in docs/blog/batch5/cursor/CURSOR_PROMPT-BATCH5-GOOGLE-INDEXING.md), Part A only.

- A1: re-use scripts/indexing-check.mjs (build it if it does not exist) and run it on every blog URL and the 14 new posts. Fix anything that fails.
- A2: make sitemap lastmod use real edit dates, not the build time.
- A3: send the 14 new URLs and every post edited by the licence fix or backfill to IndexNow.
- A4: skip unless I give you a Search Console service account.
- Commit and push to main so Vercel deploys, check the build log, then re-run the check on the live site.

Give me the A5 report. I will do the Search Console steps myself.
```
