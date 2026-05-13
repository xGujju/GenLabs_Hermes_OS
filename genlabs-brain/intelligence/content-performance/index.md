---
tags: [intelligence, performance, learning-loop]
type: index
status: active
last-updated: 2026-05-01
---

# Content Performance

This folder tracks what GenLabs publishes, how it performs, and what the next content system should learn.

Canonical schema: `references/system/content-performance-schema.md`.

## What Gets Logged

- Social posts across Instagram, TikTok, Facebook, YouTube, and LinkedIn.
- Blog and free-tool pages when performance data is available.
- Email, DM, paid ad, and sales copy tests.
- QA failures that reveal skill or workflow issues.

## Required Metadata

Each logged content item should include:

- `content_id`
- `source_workflow`
- `platform`
- `format`
- `avatar`
- `pain`
- `message_theme`
- `hook_type`
- `cta`
- `offer`
- `asset_url`
- `publish_url`
- `airtable_record_id`
- `published_at`
- `metrics`
- `score`
- `learning.keep`
- `learning.change`
- `learning.next_test`

## Learning Flow

1. `content-factory`, `seo-and-free-tools-engine`, or `revenue-engine` creates the content package.
2. Publishing happens only after approval.
3. `learning-and-governance-engine` pulls or receives metrics.
4. Performance is normalized into the schema.
5. Strong patterns go into `winning-copy.md`.
6. QA or performance problems go into `skill-scorecard.md`.
7. Next tests feed into `growth-command-center`.

## Related Files

- `intelligence/content-performance/winning-copy.md`
- `intelligence/content-performance/skill-scorecard.md`
- `intelligence/content-performance/qa-log.md`
- `intelligence/content-performance/rejection-patterns.md`
- `references/system/content-performance-schema.md`

