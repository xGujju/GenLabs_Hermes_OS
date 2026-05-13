---
tags: [system, analytics, learning-loop]
status: canonical
last-updated: 2026-05-01
---

# Content Performance Schema

Hermes must use this schema when logging or scoring content performance.

```yaml
content_id: string
source_workflow: string
platform: instagram | tiktok | facebook | youtube | blog | email | other
format: reel | short | carousel | static | story | blog | email | dm | ad
avatar: solo-product-seller | sme-owner | freelancer | agency | partner | other
pain: string
message_theme: string
hook_type: result | pain | contrast | proof | tutorial | seasonal | founder
cta: starter | growth | pro | free-tool | dm | comment | blog | none
offer: string
asset_url: string
publish_url: string
airtable_record_id: string
published_at: ISO-8601 datetime
metrics:
  impressions: number
  views: number
  likes: number
  comments: number
  shares: number
  saves: number
  clicks: number
  leads: number
score:
  attention_score: number
  engagement_score: number
  conversion_score: number
  business_score: number
learning:
  keep: string
  change: string
  next_test: string
```

## Scoring Notes

- `attention_score`: reach, views, watch time, hook strength, or stop-scroll signal.
- `engagement_score`: likes, comments, shares, saves, replies, or qualitative response.
- `conversion_score`: clicks, leads, DMs, trial starts, purchases, or sales conversations.
- `business_score`: fit with GenLabs offer, audience quality, sales usefulness, and strategic value.

Use `0` only when a metric is known to be zero. Use blank or `unknown` in draft/sample rows when data is unavailable.

## Learning Rule

Every scored item must produce:

- `keep`: what should be repeated.
- `change`: what should be improved or avoided.
- `next_test`: the next concrete variation to try.

Do not treat one data point as a permanent conclusion.

