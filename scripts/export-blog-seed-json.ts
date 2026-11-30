/**
 * Export launch-pack blog posts as JSON for production upsert via Supabase SQL.
 * Usage: pnpm exec tsx scripts/export-blog-seed-json.ts [out.json]
 */
import { writeFileSync } from "node:fs";
import path from "node:path";

import {
  encodeAboutServiceTag,
  encodeFaqTag,
  encodeImageAltTag,
  encodeLocationFocusTags,
  loadLaunchPackPosts,
} from "../src/lib/blog/launchPack";
import { blogPostCoverPath } from "../src/lib/images";

const RELATED_TAG_PREFIX = "related:";

function encodeRelatedPostTags(slugs: string[]): string[] {
  return slugs.map((slug) => `${RELATED_TAG_PREFIX}${slug}`);
}

const outPath =
  process.argv[2] ??
  path.join(process.cwd(), "tmp", "blog-seed-export.json");

const posts = loadLaunchPackPosts().map((post) => {
  const faqTag = encodeFaqTag(post.faq);
  const imageAltTag = encodeImageAltTag(post.imageAlts);
  const tags = [
    ...post.tags,
    ...encodeRelatedPostTags(post.relatedPosts),
    ...encodeLocationFocusTags(post.locationFocus),
    imageAltTag,
    ...(faqTag ? [faqTag] : []),
    ...(post.aboutService ? [encodeAboutServiceTag(post.aboutService)] : []),
  ];

  return {
    slug: post.slug,
    title: post.title,
    excerpt: post.excerpt,
    content: post.content,
    metaTitle: post.metaTitle,
    metaDescription: post.metaDescription,
    coverImageUrl: blogPostCoverPath(post.slug),
    coverImageAlt: post.coverImageAlt,
    authorName: post.authorName,
    category: post.category,
    tags,
    isPublished: true,
    publishedAt: post.publishedAt.toISOString(),
  };
});

writeFileSync(outPath, JSON.stringify(posts), "utf8");
console.log(`Wrote ${posts.length} posts to ${outPath}`);
