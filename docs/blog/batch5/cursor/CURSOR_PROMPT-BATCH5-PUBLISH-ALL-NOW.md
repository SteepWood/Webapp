# Cursor Prompt — Batch 5: Publish all 14 posts now

**Goal:** all 14 Batch 5 posts live in one deploy today, Monday 30 November 2026. They are dated one per day from 17 to 30 November 2026 (Batch 4's last post is 16 November), in the order in `PUBLISHING-SCHEDULE.md`. Use `CURSOR_PROMPT-BATCH5-PHASE1.md` for the detail of each step. Phase 1 only: stop after step 11 and report. Phase 2 (images) waits for my go-ahead.

---

## Steps

1. **Phase 1, Step 0.** Inspect and report.
2. **Phase 1, Steps 1–5.** Guardrails, validate, import, images (copy the 25 owner photos, make 45 placeholders) and schema. `datePublished` = frontmatter date at 07:00 +11:00. `dateModified` = `2026-11-30T07:00:00+11:00`.
3. **Licence fix, site-wide.** The company licence shown on the live site footer is **NSW Contractor Licence 505342C (Carpenter)**, held by Pavit Pty Ltd. The 10 Batch 4 posts (and possibly some older posts or schema) say "NSW Carpentry Contractor Licence 489553C", which is the nominated supervisor's personal licence, not the company's.
   - Run `grep -rn "489553C" .` across content, components, schema, seed files and config, and query the production database for posts whose content contains `489553C`.
   - In post content, replace "Carpentry Contractor Licence 489553C" with "Contractor Licence 505342C (Carpenter)", and any other "Licence 489553C" with "Licence 505342C". Also fix "within Carpentry Licence 489553C" style deck wording to "within our NSW carpentry licence".
   - In Organization/LocalBusiness schema, the `identifier` or licence property must be 505342C.
   - Text only. Do not change anything else in those files, and do not re-encode images.
   - If posts are stored in Prisma, update the stored content in the production database as well, not only the seed files.
   - Update `dateModified` to `2026-11-30T07:00:00+11:00` on every post you edit. Pages that already show 505342C are correct; leave them.
   - If the site names the nominated supervisor with their own licence anywhere (for example on `/about`), leave that line alone and tell me where it is.
4. **Phase 1, Steps 6–7.** Order check and internal link audit. All 14 in the sitemap with `lastmod` = `2026-11-30`.
5. **Phase 1, Step 8.** Copy the package to `docs/blog/batch5/` and save the research as `docs/blog/PERPLEXITY-BLOG-BATCH5-RESEARCH-HANDOFF.md`.
6. **Seed, build, commit and push to `main`.** Posts are seeded into Prisma, as Batches 1–4 were, so run the seed against the production database too, or the live site will not show them. Vercel deploys automatically. Open the Vercel build log, wait for the production deployment to finish and confirm it shows Ready with no build errors.
7. **Check live.** All 14 return 200 at `https://steepwood.com.au/blog/{slug}`. Each is in `/blog`, its category archive, `/sitemap.xml` and RSS. The 25 owner photos load on their posts; the other 45 slots show placeholders.
8. **Backfill now.** Add the links listed in `PUBLISHING-SCHEDULE.md` "Backfill pass" (inside Batch 5, and from Batch 3 and 4 posts to Batch 5). Add Batch 5 posts to related-articles for earlier posts in the same category. Update `dateModified` on edited posts. Re-run the link audit, commit, push, let Vercel redeploy and confirm Ready again.
9. **Phase 1, Step 9.** Run the acceptance checklist.
10. **Search Console.** Not yet. Indexing runs after Phase 2 with `CURSOR_PROMPT-BATCH5-GOOGLE-INDEXING.md`.
11. **Report back, then pause.** Phase 1 Step 10 format, the number of licence replacements by file and by database row, plus a table of the 14 live URLs with `datePublished`, HTTP status, sitemap status and image status (owner photo or placeholder count). Then stop and wait for me to say "start phase 2".

## Check before deploy

```bash
cd blog-batch5
python3 scripts/build_and_validate.py                  # must end: 14 posts checked, 0 errors, 0 warnings
grep -h '^date:' posts/*.md | sort | sed -n '1p;$p'    # 2026-11-17 … 2026-11-30
grep -L "505342C" posts/*.md                           # must print nothing
grep -l "489553C" posts/*.md                           # must print nothing
find images/ready -name '*.jpg' | wc -l                # 25
```

## Do not

- Do not change any post body, title, slug or keyword, except backfill link sentences and the licence fix.
- Do not date any post later than 30 November 2026.
- Do not remove the date gate code.
- Do not create `/decking` or any new service or location page.
- Do not re-encode, resize or rename the 25 owner photos.
- Do not start Phase 2 until I say so.
