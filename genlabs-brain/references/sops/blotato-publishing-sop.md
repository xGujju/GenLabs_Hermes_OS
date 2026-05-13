---
tags: [sop]
date: 2026-03-29
---

# SOP: Blotato Social Media Publishing

> End-to-end workflow for publishing GenLabs social posts via Blotato MCP. Every post is published as a **10-second video** (generated via fal.ai xai/grok-imagine-video) — no plain image uploads to social media.

## Account Reference

| Platform | Handle | accountId | Extra Required Fields |
|---|---|---|---|
| Instagram | @genlabs.th | 37512 | `mediaType="reel"` required for all video posts (default for all posts now) |
| TikTok | @genlabs_th | 35464 | privacyLevel, disabledComments, disabledDuet, disabledStitch, isBrandedContent, isYourBrand, isAiGenerated |
| Facebook | GenLabs | 24417 | `pageId: "436505900461518"` |
| YouTube | GenLabsTH | 31634 | title, privacyStatus, shouldNotifySubscribers. Optional: containsSyntheticMedia |

## GenLabs TikTok Defaults

| Field | Default | Why |
|---|---|---|
| privacyLevel | PUBLIC_TO_EVERYONE | Maximum reach |
| disabledComments | false | Engagement wanted |
| disabledDuet | false | Engagement wanted |
| disabledStitch | false | Engagement wanted |
| isBrandedContent | false | GenLabs posting about itself, not sponsored |
| isYourBrand | true | GenLabs owns the brand |
| isAiGenerated | **true** | **HARD RULE — GenLabs is an AI platform, transparency is on-brand** |

## GenLabs YouTube Defaults

| Field | Default | Why |
|---|---|---|
| privacyStatus | public | Maximum reach |
| shouldNotifySubscribers | true | Notify subscribers on every upload |
| containsSyntheticMedia | **true** | **HARD RULE — same transparency principle as TikTok isAiGenerated** |
| title | Thai-first, SEO-optimized | YouTube search is keyword-driven; Thai title for Thai audience |
| description | Thai-first, under 200 chars | Shorts descriptions are truncated; keep short and punchy |
| hashtags | Always include #Shorts | Signals YouTube to distribute as Short |

---

## Publishing Workflow (10 Steps)

### Step 1 — Prerequisite check

- Post must have `status: image` in [[projects/500-posts/post-tracker]]
- Video File must be populated — if empty, run `generate_video.py` first (see [[references/sops/image-generation-workflow]] Step 5b)

### Step 2 — Get the public video URL

- **Primary:** R2 URL from `generate_video.py` output (logged in `projects/image-generation/generation-log.md`)
  - Example: `https://[r2-domain]/social-media/videos/YYYY-MM-DD/[POST-ID]-[RATIO]-v1.mp4`
- **Fallback:** GitHub raw URL of the `.mp4` file
- Blotato requires **publicly accessible URLs** — local file paths will not work
- Always use the **video URL** (`.mp4`), not the image URL (`.png`)

### Step 3 — Write caption

Run `social-caption-writer` skill:
- Reads: post spec from batch file, `quick-reference/brand-at-a-glance`, `brand/voice-and-tone`
- Output: Hook + Body + CTA
- **Write separate captions for each platform** the post targets (IG caption differs from FB differs from TikTok)
- All captions must be **Thai-first** per brand voice rules

### Step 4 — Thai language QA

Run `thai-language-qa` on each caption:
- Fix robotic Thai, forced translations, bilingual balance issues
- Verify Pain → Speed → Output → Business Result message shape

### Step 5 — Pull hashtags

From [[references/hashtag-bank]]:
- Match category (Beauty / Supplements / Food / Fashion / Home / Tech)
- Match subtype if applicable
- Apply channel rules: **IG 5–10**, **FB 3–5**, **TikTok 3–5**
- Always include at least 1 brand tag: `#GenLabs` or `#GenLabsThailand`
- Append hashtags to caption text after CTA, separated by a blank line

### Step 6 — Final packaging

Run `final-packaging` skill:
- Output: clean caption text with hashtags, ready to paste into Blotato call
- One packaged deliverable per platform

### Step 7 — Schedule via Blotato MCP

**Scheduling time:** Read [[references/posting-times]] for platform + day + window. Convert ICT (UTC+7) to UTC for the `scheduledTime` field.

Example: 19:00 ICT Tuesday = `2026-04-01T12:00:00Z`

Alternative: use `useNextFreeSlot: true` if Blotato schedule slots are configured.

#### Instagram

```json
{
  "accountId": "37512",
  "platform": "instagram",
  "mediaType": "reel",
  "text": "[caption with hashtags]",
  "mediaUrls": ["[R2 public video URL (.mp4)]"],
  "altText": "[Thai description of the visual — 1–2 sentences for accessibility]",
  "shareToFeed": true,
  "scheduledTime": "[ISO 8601 UTC]"
}
```

#### TikTok

```json
{
  "accountId": "35464",
  "platform": "tiktok",
  "title": "[SEO-optimized Thai title for TikTok search]",
  "text": "[caption with hashtags]",
  "mediaUrls": ["[R2 public video URL (.mp4)]"],
  "privacyLevel": "PUBLIC_TO_EVERYONE",
  "disabledComments": false,
  "disabledDuet": false,
  "disabledStitch": false,
  "isBrandedContent": false,
  "isYourBrand": true,
  "isAiGenerated": true,
  "scheduledTime": "[ISO 8601 UTC]"
}
```

#### Facebook

```json
{
  "accountId": "24417",
  "platform": "facebook",
  "pageId": "436505900461518",
  "mediaType": "reel",
  "text": "[caption with hashtags]",
  "mediaUrls": ["[R2 public video URL (.mp4)]"],
  "link": "[https://genlabs.in.th — only for conversion CTA posts, omit for engagement posts]",
  "scheduledTime": "[ISO 8601 UTC]"
}
```

#### YouTube Shorts

```json
{
  "accountId": "31634",
  "platform": "youtube",
  "title": "[SEO-optimized Thai title for YouTube search — max 100 chars]",
  "text": "[Thai description with hashtags, must include #Shorts — under 200 chars]",
  "mediaUrls": ["[R2 public video URL (.mp4)]"],
  "privacyStatus": "public",
  "shouldNotifySubscribers": true,
  "containsSyntheticMedia": true,
  "scheduledTime": "[ISO 8601 UTC]"
}
```

### Step 8 — Record the submission

- Save the `postSubmissionId` returned by Blotato
- Update post-tracker:
  - Status → `scheduled`
  - Add to Notes: `caption:done | hashtags:[count] | blotato:[postSubmissionId]`

### Step 9 — Verify publication

After the scheduled time passes:

```
blotato_get_post_status({ postSubmissionId: "[id]" })
```

- If status = `published`: update post-tracker Status → `live`, add `url:[publicUrl]` to Notes
- If status = `failed`: log `errorMessage` in Notes, diagnose, reschedule
- Most failures are permanent — do not blindly retry the same submission

### Step 10 — Batch scheduling pattern

For scheduling multiple posts at once:

1. Sort posts by Scheduled Date + Time
2. Process one post at a time through Steps 3–8
3. Verify all scheduled via `blotato_list_schedules`
4. Cross-check against post-tracker — every `scheduled` row should appear in Blotato schedule list

---

## Post-tracker Notes Format

Track publishing metadata in the existing Notes column using structured tags:

```
caption:done | hashtags:8 | blotato:abc123def | url:https://instagram.com/p/xyz
```

- `caption:done` — caption written and QA'd
- `hashtags:[count]` — number of hashtags applied
- `blotato:[id]` — postSubmissionId for status polling
- `url:[publicUrl]` — live post URL after publication

---

## Troubleshooting

| Problem | Fix |
|---|---|
| "mediaUrls must be publicly accessible" | Check R2 video URL resolves in browser. If R2 was skipped, push to GitHub and use raw `.mp4` URL |
| TikTok rejects post | Check all 7 required fields are present. `privacyLevel` is case-sensitive (must be SCREAMING_SNAKE_CASE) |
| Facebook rejects post | Confirm `pageId` is included. Must be `"436505900461518"` |
| Post stuck "in-progress" after 20s | Blotato polls internally for 20s. If still in-progress, use `blotato_get_post_status` to check. Wait at least 10s between polls |
| Scheduled post not appearing in `blotato_list_schedules` | Verify scheduledTime is in the future and in ISO 8601 UTC format |
| Instagram carousel | Pass multiple video URLs in `mediaUrls` array (one video per slide) |
| Instagram feed video | `mediaType: "reel"` is already set — all video posts go as Reels |

---

## Related notes

- [[references/posting-times]]
- [[references/hashtag-bank]]
- [[references/sops/image-generation-workflow]]
- [[projects/500-posts/post-tracker]]
- [[growth/marketing/channel-strategy]]
- [[brand/voice-and-tone]]
