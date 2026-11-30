#!/usr/bin/env python3
"""Build the Batch 5 research handoff files from the finished posts.

Outputs (same format as Batch 2):
  research/RESEARCH-{slug}.md      one research record per post
  research/POST-BRIEFS-01-14.md    briefs for posts 1-10
Run from blog-batch5/:  python3 scripts/build_handoff.py
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_and_validate import SLATE, faq_md, words as count_words  # noqa: E402

POSTS = ROOT / "posts"
RESEARCH = ROOT / "research"
MANIFEST = json.loads((ROOT / "images" / "blog-image-manifest.json").read_text())

SERVICE_RULES = [
    (("office-fitout",), "Office fitout"),
    (("shop", "bar-fitout", "barber", "cellar-door"), "Shopfitting"),
    (("reception-desk", "slat-wall"), "Commercial joinery"),
    (("kitchen-installation", "custom-kitchens"), "Custom kitchen joinery"),
    (("outdoor-kitchen",), "Outdoor kitchen joinery"),
    (("deck",), "Deck construction"),
    (("home-office",), "Home office joinery"),
]


def service(slug):
    for keys, name in SERVICE_RULES:
        if any(k in slug for k in keys):
            return name
    return "Joinery"

# Owner-confirmation items by slug (README section 5 numbering).
LIC = "README §5 item 1: company licence is NSW Contractor Licence 505342C (Carpenter). Batch 5 uses it; the publish prompt also replaces the old 489553C trust line in live Batch 4 posts."
DECK = "README §5 item 2: deck wording is softened (decks within the carpentry licence; larger structural decks may need another licence class). Confirm."
DECKPAGE = "README §5 item 3: there is no /decking page; decking posts link to /locations pages and /quote. Decide whether to build one."
NAMES = "README §5 item 4: no clients are named. Confirm whether named case studies can be added at backfill."
TIMES = "README §5 item 5: confirm the lead times and install durations quoted in this post match SteepWood practice."
HOMEOFFICE = "README §5 item 6: confirm the live 'from $3,000' home office price still applies."
PHOTOS = "README §5 item 7: hero and some inline images are owner-supplied AI-generated illustrations, captioned 'Illustrative image' with DigitalSourceType trainedAlgorithmicMedia. Do not describe them as completed SteepWood projects."
WOLL = "README §5 item 8: the live /office-fitout/wollongong page shows $80k–$250k. That sits inside the per-m² ranges in this post for 100–150 m²; check it still reflects SteepWood pricing."
CELLAR = "README §5 item 9: cellar door planning notes (Cessnock RU4, Vineyards District DCP, Singleton for Broke) are general. Confirm SteepWood offers cellar door work before promoting widely."
NORTH = "README §5 item 4: competitors are named as market context only. Remove any name the owner prefers not to mention."
OWNER = {
    "office-fitout-north-sydney": [LIC, NORTH, PHOTOS],
    "outdoor-kitchen-newcastle": [DECK, PHOTOS],
    "custom-kitchens-terrigal-erina": [TIMES, PHOTOS],
    "deck-builders-port-stephens": [DECK, DECKPAGE],
    "bar-fitout-sydney": [NAMES, PHOTOS],
    "home-office-joinery-hills-district": [HOMEOFFICE, TIMES, PHOTOS],
    "office-fitout-wollongong": [WOLL, PHOTOS],
    "shop-fitout-penrith": [NAMES],
    "cellar-door-fitout-hunter-valley": [CELLAR, PHOTOS],
    "deck-builders-central-coast": [DECK, DECKPAGE],
    "kitchen-installation-port-stephens": [TIMES],
    "timber-slat-wall-sydney": [PHOTOS],
    "reception-desk-sydney": [TIMES, PHOTOS],
    "barber-shop-fitout-newcastle": [NAMES, PHOTOS],
}

LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\((https?://[^)\s]+)\)")


def load(slug):
    text = (POSTS / f"{slug}.md").read_text()
    _, fm, body = text.split("---", 2)
    return yaml.safe_load(fm), body


def words(body, fm):
    return count_words(body.replace("[[FAQ]]", faq_md(fm.get("faq", []))))


def sources(body):
    seen, out = set(), []
    for anchor, url in LINK_RE.findall(body):
        if url in seen:
            continue
        seen.add(url)
        out.append((anchor.strip(), url))
    return out


def h2s(body):
    return [h.strip() for h in re.findall(r"^## (.+)$", body, re.M)]


def tables(body):
    return len(re.findall(r"^\|\s*-{3}", body, re.M))


def research_record(n, date, slug, fm, body):
    alts = MANIFEST.get(slug, {})
    lines = [
        f"# Research record — {slug}",
        "",
        f"- Post number: {n:02d} · Publish {date} 07:00 Australia/Sydney",
        f"- Final word count: {words(body, fm)} (body including FAQ, excluding YAML frontmatter)",
        f"- Primary keyword: `{fm['primaryKeyword']}` — title, H1, slug, meta description and first 100 words.",
        "- Secondary keywords: "
        + ", ".join(f"`{k}`" for k in fm.get("secondaryKeywords", []))
        + " — used in H2s, tables and FAQ.",
        f"- Category: {fm['category']} · Service node (`about`): {service(slug)}",
        f"- locationFocus: {', '.join(fm.get('locationFocus', []))}",
        "- Schema types: `BlogPosting` (with `about` Service and `spatialCoverage`), `BreadcrumbList`, `FAQPage`, `ImageObject`.",
        "",
        "## Sources used",
        "",
    ]
    lines += [f"- {a} — {u}" for a, u in sources(body)]
    lines += ["", "## Internal links", ""]
    lines += [f"- `{l['url']}` — anchor \"{l['anchor']}\"" for l in fm.get("internalLinks", [])]
    lines += ["", "## Image alt text", ""]
    lines += [f"- {k} ({v['source']}): {v['alt']}" for k, v in alts.items()]
    lines += ["", "## NEEDS_OWNER_CONFIRMATION", ""]
    items = OWNER.get(slug)
    if items:
        lines += [f"- {i}" for i in items]
    else:
        lines.append("- No owner confirmation item identified. All ranges are presented as market planning figures, not SteepWood-specific prices or lead times.")
    return "\n".join(lines) + "\n"


def brief(n, date, slug, fm, body):
    links = ", ".join(f"`{l['url']}`" for l in fm.get("internalLinks", []))
    facts = sources(body)
    out = [
        f"### {n:02d} · `{slug}`",
        "",
        f"- **Publish** {date} 07:00 Sydney · **Category** {fm['category']} · **Service** {service(slug)} · **locationFocus** {', '.join(fm.get('locationFocus', []))}",
        f"- **Title / metaTitle** {fm['title']}",
        f"- **metaDescription** {fm['description']}",
        f"- **Primary** {fm['primaryKeyword']} · **Secondary** {', '.join(fm.get('secondaryKeywords', []))}",
        f"- **Sources ({len(facts)})**",
    ]
    out += [f"  - [{a}]({u})" for a, u in facts]
    out += [
        f"- **H2s** {' · '.join(h2s(body))}",
        f"- **Tables** {tables(body)}",
        f"- **Internal links** {links}",
        f"- **Related posts** {', '.join(fm.get('relatedPosts', []))}",
        f"- **FAQ** {' · '.join(q['question'] for q in fm.get('faq', []))}",
    ]
    flags = OWNER.get(slug)
    out.append("- **Flags** " + (" ".join(flags) if flags else "None."))
    out += ["", "---", ""]
    return "\n".join(out)


HEADER = """# Post Briefs {rng}

Batch 5 briefs, recorded from the finished posts so Cursor, an editor or a future writer can see the intent of each post at a glance. Read `README.md` and `research/NSW-MARKET-RESEARCH-BATCH5.md` first. Batch 2 rules in `blog-batch2/SHARED_CONTEXT.md` still apply (brand, NAP, CTA block, tone), except where Batches 3, 4 and 5 override them:

- 1,000–1,900 words, Australian English, author Sukhveer Kaur.
- Direct answer to the primary keyword inside the first 100 words.
- At least 6 H2s, 2 tables, 4 inline sources and 5 FAQs matching the `FAQPage` schema.
- One SteepWood CTA block and the trust line exactly: \"SteepWood is Pavit Pty Ltd trading as SteepWood, ABN 52 697 313 269, NSW Contractor Licence 505342C (Carpenter), with $20 million public liability and a 10-year structural warranty.\".
- Internal links only to pages live on the post's publish date (checked by `scripts/build_and_validate.py`).
- 5 image slots per post: hero, og, inline-01, inline-02, inline-wide.

---

"""


def main():
    briefs = []
    for n, (date, slug) in enumerate(SLATE, 1):
        fm, body = load(slug)
        (RESEARCH / f"RESEARCH-{slug}.md").write_text(research_record(n, date, slug, fm, body))
        briefs.append(brief(n, date, slug, fm, body))
    (RESEARCH / "POST-BRIEFS-01-14.md").write_text(HEADER.format(rng="01–14") + "\n".join(briefs))
    print(f"Wrote {len(SLATE)} research records and 1 brief file")


if __name__ == "__main__":
    main()
