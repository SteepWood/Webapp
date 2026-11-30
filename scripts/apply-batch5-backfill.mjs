/**
 * Batch 5 backfill: add forward links inside Batch 5 and from Batch 3/4 posts.
 * From docs/blog/batch5/PUBLISHING-SCHEDULE.md "Backfill pass".
 */
import { readFileSync, writeFileSync, existsSync } from "node:fs";
import path from "node:path";

const ROOT = process.cwd();

const PATHS = {
  batch5: path.join(ROOT, "docs", "blog", "batch5", "posts"),
  batch4: path.join(ROOT, "docs", "blog", "batch4", "posts"),
  batch3: path.join(ROOT, "docs", "blog", "batch3", "posts"),
  batch2: path.join(ROOT, "docs", "steepwood-blog-batch2", "posts"),
};

/** Insert before the FAQ H2 as a short related-guides block. */
const BATCH5_FORWARD = {
  "office-fitout-north-sydney": [
    {
      url: "/blog/office-fitout-wollongong",
      anchor: "office fitout guide for Wollongong",
    },
    {
      url: "/blog/timber-slat-wall-sydney",
      anchor: "timber slat wall guide for Sydney",
    },
    {
      url: "/blog/reception-desk-sydney",
      anchor: "custom reception desk guide for Sydney",
    },
  ],
  "outdoor-kitchen-newcastle": [
    {
      url: "/blog/deck-builders-port-stephens",
      anchor: "deck builders in Port Stephens",
    },
    {
      url: "/blog/deck-builders-central-coast",
      anchor: "deck builders on the Central Coast",
    },
  ],
  "custom-kitchens-terrigal-erina": [
    {
      url: "/blog/deck-builders-central-coast",
      anchor: "deck builders on the Central Coast",
    },
    {
      url: "/blog/kitchen-installation-port-stephens",
      anchor: "kitchen installation in Port Stephens",
    },
  ],
  "deck-builders-port-stephens": [
    {
      url: "/blog/deck-builders-central-coast",
      anchor: "deck builders on the Central Coast",
    },
    {
      url: "/blog/kitchen-installation-port-stephens",
      anchor: "kitchen installation in Port Stephens",
    },
  ],
  "bar-fitout-sydney": [
    {
      url: "/blog/cellar-door-fitout-hunter-valley",
      anchor: "cellar door fitout in the Hunter Valley",
    },
    {
      url: "/blog/timber-slat-wall-sydney",
      anchor: "timber slat wall guide for Sydney",
    },
  ],
  "home-office-joinery-hills-district": [
    {
      url: "/blog/timber-slat-wall-sydney",
      anchor: "timber slat wall guide for Sydney",
    },
  ],
  "shop-fitout-penrith": [
    {
      url: "/blog/reception-desk-sydney",
      anchor: "custom reception desk guide for Sydney",
    },
    {
      url: "/blog/barber-shop-fitout-newcastle",
      anchor: "barber shop fitout guide for Newcastle",
    },
  ],
};

const EARLIER_TO_BATCH5 = {
  "office-fitout-sydney-small-business": {
    dir: "batch3",
    links: [
      {
        url: "/blog/office-fitout-north-sydney",
        anchor: "office fitout guide for North Sydney",
      },
      {
        url: "/blog/reception-desk-sydney",
        anchor: "custom reception desk guide for Sydney",
      },
    ],
  },
  "office-fitout-parramatta": {
    dir: "batch4",
    links: [
      {
        url: "/blog/office-fitout-north-sydney",
        anchor: "office fitout guide for North Sydney",
      },
      {
        url: "/blog/office-fitout-wollongong",
        anchor: "office fitout guide for Wollongong",
      },
    ],
  },
  "office-fitout-timeline-nsw": {
    dir: "batch3",
    links: [
      {
        url: "/blog/office-fitout-wollongong",
        anchor: "office fitout guide for Wollongong",
      },
    ],
  },
  "joinery-cost-guide-wollongong-illawarra": {
    dir: "batch2",
    links: [
      {
        url: "/blog/office-fitout-wollongong",
        anchor: "office fitout guide for Wollongong",
      },
    ],
  },
  "reception-desk-cost-australia": {
    dir: "batch2",
    links: [
      {
        url: "/blog/reception-desk-sydney",
        anchor: "custom reception desk guide for Sydney",
      },
    ],
  },
  "salon-barber-shop-fitout-nsw": {
    dir: "batch3",
    links: [
      {
        url: "/blog/barber-shop-fitout-newcastle",
        anchor: "barber shop fitout guide for Newcastle",
      },
    ],
  },
  "shop-fitout-newcastle-guide": {
    dir: "batch3",
    links: [
      {
        url: "/blog/barber-shop-fitout-newcastle",
        anchor: "barber shop fitout guide for Newcastle",
      },
    ],
  },
  "retail-shop-fitout-sydney": {
    dir: "batch3",
    links: [
      {
        url: "/blog/shop-fitout-penrith",
        anchor: "shop fitout guide for Penrith",
      },
    ],
  },
  "restaurant-fitout-newcastle": {
    dir: "batch4",
    links: [
      {
        url: "/blog/bar-fitout-sydney",
        anchor: "bar fitout guide for Sydney",
      },
    ],
  },
  "southern-highlands-hunter-valley-joinery-guide": {
    dir: "batch2",
    links: [
      {
        url: "/blog/cellar-door-fitout-hunter-valley",
        anchor: "cellar door fitout in the Hunter Valley",
      },
    ],
  },
  "decking-cost-newcastle": {
    dir: "batch3",
    links: [
      {
        url: "/blog/outdoor-kitchen-newcastle",
        anchor: "outdoor kitchen guide for Newcastle",
      },
    ],
  },
  "deck-builders-lake-macquarie": {
    dir: "batch4",
    links: [
      {
        url: "/blog/deck-builders-port-stephens",
        anchor: "deck builders in Port Stephens",
      },
      {
        url: "/blog/deck-builders-central-coast",
        anchor: "deck builders on the Central Coast",
      },
    ],
  },
  "composite-vs-timber-decking-central-coast": {
    dir: "batch3",
    links: [
      {
        url: "/blog/deck-builders-central-coast",
        anchor: "deck builders on the Central Coast",
      },
    ],
  },
  "kitchen-installation-central-coast": {
    dir: "batch3",
    links: [
      {
        url: "/blog/custom-kitchens-terrigal-erina",
        anchor: "custom kitchens in Terrigal and Erina",
      },
    ],
  },
  "kitchen-installation-newcastle": {
    dir: "batch3",
    links: [
      {
        url: "/blog/kitchen-installation-port-stephens",
        anchor: "kitchen installation in Port Stephens",
      },
    ],
  },
  "home-office-joinery-north-shore-sydney": {
    dir: "batch4",
    links: [
      {
        url: "/blog/home-office-joinery-hills-district",
        anchor: "home office joinery in the Hills District",
      },
    ],
  },
  "joinery-timber-species-guide-nsw": {
    dir: "batch2",
    links: [
      {
        url: "/blog/timber-slat-wall-sydney",
        anchor: "timber slat wall guide for Sydney",
      },
    ],
  },
  "timber-staircase-cost-nsw": {
    dir: "batch2",
    links: [
      {
        url: "/blog/timber-slat-wall-sydney",
        anchor: "timber slat wall guide for Sydney",
      },
    ],
  },
};

function relatedBlock(links) {
  const items = links
    .map((link) => `- [${link.anchor}](${link.url})`)
    .join("\n");
  return `\n## Related guides in this series\n\n${items}\n`;
}

function applyLinks(dirKey, slug, links) {
  const filePath = path.join(PATHS[dirKey], `${slug}.md`);
  if (!existsSync(filePath)) {
    throw new Error(`Missing post file: ${filePath}`);
  }
  let raw = readFileSync(filePath, "utf8");

  const already = links.every((link) => raw.includes(link.url));
  if (already) {
    console.log("skip (links present):", slug);
    return false;
  }

  if (raw.includes("## Related guides in this series")) {
    // Append any missing links to the existing list.
    let changed = false;
    for (const link of links) {
      if (!raw.includes(link.url)) {
        raw = raw.replace(
          "## Related guides in this series\n\n",
          `## Related guides in this series\n\n- [${link.anchor}](${link.url})\n`,
        );
        changed = true;
      }
    }
    if (changed) {
      writeFileSync(filePath, raw, "utf8");
      console.log("extended related guides:", slug);
      return true;
    }
    console.log("skip (already backfilled):", slug);
    return false;
  }

  const markers = ["## Frequently asked questions", "## FAQ"];
  const marker = markers.find((heading) => raw.includes(heading));
  if (!marker) {
    throw new Error(`Missing FAQ heading in ${slug}`);
  }

  raw = raw.replace(marker, `${relatedBlock(links)}\n${marker}`);
  writeFileSync(filePath, raw, "utf8");
  console.log("backfilled:", slug);
  return true;
}

let updated = 0;

for (const [slug, links] of Object.entries(BATCH5_FORWARD)) {
  if (applyLinks("batch5", slug, links)) updated += 1;
}

for (const [slug, entry] of Object.entries(EARLIER_TO_BATCH5)) {
  if (applyLinks(entry.dir, slug, entry.links)) updated += 1;
}

console.log(`Updated ${updated} posts.`);
