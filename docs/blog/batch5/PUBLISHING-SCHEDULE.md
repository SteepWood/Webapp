# Publishing Schedule — Batch 5, 14 posts, publish all now

**30 November 2026:** Batch 4's last post is dated 16 November 2026. Batch 5 fills the gap with **one post per day from Tuesday 17 November to Monday 30 November 2026**, and all 14 go live today in one deploy, the same way Batches 3 and 4 did.

- `datePublished` = the date below at 07:00 Australia/Sydney. All dates are in daylight saving time, so the offset is **+11:00** (AEDT) for every post.
- `dateModified` = `2026-11-30T07:00:00+11:00` for every post (the real go-live day).
- No date gate is needed: every date is today or earlier.
- Posts link only to the 76 live posts or to earlier Batch 5 posts, so there are no forward links. The backfill (below) runs straight after go-live.
- Sitemap `lastmod` for the 14 posts = `2026-11-30`.

Sequencing logic: alternate commercial and residential; lead with the highest-value Sydney commercial post; spread the three decking and outdoor posts across the fortnight; finish on Newcastle, the home market.

## All 14 posts

| # | Date | datePublished | Slug | Primary keyword | Category | Location focus |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | Tue 17 Nov 2026 | `2026-11-17T07:00:00+11:00` | `office-fitout-north-sydney` | office fitout North Sydney | Commercial | North Sydney, St Leonards, Chatswood, Crows Nest |
| 2 | Wed 18 Nov 2026 | `2026-11-18T07:00:00+11:00` | `outdoor-kitchen-newcastle` | outdoor kitchen Newcastle | Decking | Newcastle, Merewether, Lake Macquarie, Charlestown |
| 3 | Thu 19 Nov 2026 | `2026-11-19T07:00:00+11:00` | `custom-kitchens-terrigal-erina` | custom kitchens Terrigal | Kitchen Design | Terrigal, Erina, Wamberal, Avoca Beach |
| 4 | Fri 20 Nov 2026 | `2026-11-20T07:00:00+11:00` | `deck-builders-port-stephens` | deck builders Port Stephens | Decking | Nelson Bay, Salamander Bay, Anna Bay, Raymond Terrace |
| 5 | Sat 21 Nov 2026 | `2026-11-21T07:00:00+11:00` | `bar-fitout-sydney` | bar fitout Sydney | Commercial | Sydney CBD, Surry Hills, Newtown, Parramatta |
| 6 | Sun 22 Nov 2026 | `2026-11-22T07:00:00+11:00` | `home-office-joinery-hills-district` | home office joinery Hills District | Home Offices | Castle Hill, Kellyville, Baulkham Hills, Rouse Hill |
| 7 | Mon 23 Nov 2026 | `2026-11-23T07:00:00+11:00` | `office-fitout-wollongong` | office fitout Wollongong | Commercial | Wollongong, North Wollongong, Fairy Meadow, Shellharbour |
| 8 | Tue 24 Nov 2026 | `2026-11-24T07:00:00+11:00` | `shop-fitout-penrith` | shop fitout Penrith | Commercial | Penrith, St Marys, Kingswood, Glenmore Park |
| 9 | Wed 25 Nov 2026 | `2026-11-25T07:00:00+11:00` | `cellar-door-fitout-hunter-valley` | cellar door fitout Hunter Valley | Commercial | Pokolbin, Lovedale, Rothbury, Broke |
| 10 | Thu 26 Nov 2026 | `2026-11-26T07:00:00+11:00` | `deck-builders-central-coast` | deck builders Central Coast | Decking | Gosford, Terrigal, Avoca Beach, Wyong |
| 11 | Fri 27 Nov 2026 | `2026-11-27T07:00:00+11:00` | `kitchen-installation-port-stephens` | kitchen installation Port Stephens | Kitchen Design | Nelson Bay, Salamander Bay, Anna Bay, Medowie |
| 12 | Sat 28 Nov 2026 | `2026-11-28T07:00:00+11:00` | `timber-slat-wall-sydney` | timber slat wall Sydney | Materials | Sydney CBD, North Sydney, Parramatta, Eastern Suburbs |
| 13 | Sun 29 Nov 2026 | `2026-11-29T07:00:00+11:00` | `reception-desk-sydney` | reception desk Sydney | Commercial | Sydney CBD, North Sydney, Parramatta, Macquarie Park |
| 14 | Mon 30 Nov 2026 | `2026-11-30T07:00:00+11:00` | `barber-shop-fitout-newcastle` | barber shop fitout Newcastle | Commercial | Newcastle, Darby Street Cooks Hill, Hamilton, Charlestown |

## Optional: forward schedule instead

If you would rather drip-feed, publish one post per day from Tuesday 1 December to Monday 14 December 2026 at 07:00 +11:00 in the same order, and set `datePublished` and `dateModified` to each real day. The default in the Cursor prompts is back-dated, publish all now.

---

## After go-live (1–14 December)

Do steps 1 and 2 for every post on go-live day. Spread steps 3 and 4 over the next 14 days (one GBP post and one social post per day, oldest first) so Google Business Profile shows daily activity.

### Routine per post

1. Confirm the post is live at `/blog/{slug}` and appears on `/blog`, its category archive, the sitemap and RSS.
2. Request indexing in Google Search Console (URL Inspection, then Request indexing). See `cursor/CURSOR_PROMPT-BATCH5-GOOGLE-INDEXING.md`.
3. Publish a Google Business Profile post: the hero image, a two-sentence summary, and a "Learn more" button linking to the post. Use the primary keyword naturally.
4. Share commercial posts on LinkedIn and residential or decking posts on Facebook and Instagram.
5. Log the URL, publish time and GBP post in the tracking sheet.

| Day | GBP and social post |
| --- | --- |
| Tue 1 Dec | 1 office-fitout-north-sydney |
| Wed 2 Dec | 2 outdoor-kitchen-newcastle |
| Thu 3 Dec | 3 custom-kitchens-terrigal-erina |
| Fri 4 Dec | 4 deck-builders-port-stephens |
| Sat 5 Dec | 5 bar-fitout-sydney |
| Sun 6 Dec | 6 home-office-joinery-hills-district |
| Mon 7 Dec | 7 office-fitout-wollongong |
| Tue 8 Dec | 8 shop-fitout-penrith |
| Wed 9 Dec | 9 cellar-door-fitout-hunter-valley |
| Thu 10 Dec | 10 deck-builders-central-coast |
| Fri 11 Dec | 11 kitchen-installation-port-stephens |
| Sat 12 Dec | 12 timber-slat-wall-sydney |
| Sun 13 Dec | 13 reception-desk-sydney |
| Mon 14 Dec | 14 barber-shop-fitout-newcastle |

## Promotion checklist per post

- [ ] Live, indexing requested
- [ ] GBP post with image and link
- [ ] Social post (channel by category)
- [ ] Link added from the matching service page "Related guides" block, if the template has one
- [ ] Commercial posts: email to 3–5 builder, property manager, architect or operator contacts where relevant (for example Hunter wineries for post 9)

## Backfill pass — run immediately after go-live

1. **Forward links inside Batch 5** (add one sentence with the link in the most relevant section, no other edits):
   - Post 1 office-fitout-north-sydney → 7 office-fitout-wollongong, 12 timber-slat-wall-sydney, 13 reception-desk-sydney
   - Post 2 outdoor-kitchen-newcastle → 4 deck-builders-port-stephens, 10 deck-builders-central-coast
   - Post 3 custom-kitchens-terrigal-erina → 10 deck-builders-central-coast, 11 kitchen-installation-port-stephens
   - Post 4 deck-builders-port-stephens → 10 deck-builders-central-coast, 11 kitchen-installation-port-stephens
   - Post 5 bar-fitout-sydney → 9 cellar-door-fitout-hunter-valley, 12 timber-slat-wall-sydney
   - Post 6 home-office-joinery-hills-district → 12 timber-slat-wall-sydney
   - Post 8 shop-fitout-penrith → 13 reception-desk-sydney, 14 barber-shop-fitout-newcastle
2. **Links from Batch 3 and 4 posts to Batch 5** (edit for this only; update their `dateModified` to 2026-11-30):
   - office-fitout-sydney-small-business → 1, 13
   - office-fitout-parramatta → 1, 7
   - office-fitout-timeline-nsw → 7
   - joinery-cost-guide-wollongong-illawarra → 7
   - reception-desk-cost-australia → 13
   - salon-barber-shop-fitout-nsw → 14
   - shop-fitout-newcastle-guide → 14
   - retail-shop-fitout-sydney → 8
   - restaurant-fitout-newcastle → 5
   - southern-highlands-hunter-valley-joinery-guide → 9
   - decking-cost-newcastle → 2
   - deck-builders-lake-macquarie → 4, 10
   - composite-vs-timber-decking-central-coast → 10
   - kitchen-installation-central-coast → 3
   - kitchen-installation-newcastle → 11
   - home-office-joinery-north-shore-sydney → 6
   - joinery-timber-species-guide-nsw → 12
   - timber-staircase-cost-nsw → 12
3. Add Batch 5 posts to related-articles logic for earlier posts in the same category.
4. Re-run the link audit and rebuild.

## Measurement checkpoints

| Date | Check |
| --- | --- |
| 7 Dec 2026 | All 14 submitted; fix any Search Console coverage errors |
| 14 Dec 2026 | All 14 indexed; backfill done |
| 30 Dec 2026 | Impressions and average position per post |
| 28 Feb 2027 | 90-day review; refresh titles with high impressions and low CTR, expand posts sitting on page two |
