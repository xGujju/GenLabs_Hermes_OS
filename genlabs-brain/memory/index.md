---
tags: [memory]
type: memory-index
last-updated: 2026-03-30
last-session: 2026-03-30
---

# Memory Index

> Rolling summary of system state, active decisions, recent sessions, and known preferences. Updated after every git push session. Claude reads this at the start of every session.

## System State (as of 2026-03-30 — QA gate enforcement + daily rhythm + W14 full batch)

**Brain setup status:** Core vault intelligence system built. AI sales department layer complete. Intelligence layer and NotebookLM integration complete and OPERATIONAL. Base publishing infrastructure live. NotebookLM authenticated and active. SEO keyword research layer integrated — keyword-bank + market intelligence live, blog pipeline wired to search data. Blotato MCP connected — full social publishing pipeline from image-ready to live post across IG, FB, TikTok, YouTube. Feature-to-content distribution pipeline live. **Weekly content planning system live — weekly-planner produces 35 selling-point posts/week (28 video + 7 carousel). cross-platform-publisher executes video posts (4 channels), carousel-publisher executes carousel posts (3 channels). Airtable is the review gate — all posts go to Airtable first, Sway approves before Blotato publish. 25 single-call workflows. SEO page infrastructure deployed to GenLabs GitHub. Daily Operating Rhythm live — "Good Morning" triggers daily-briefing, "Good Night" triggers daily-wrapup via UserPromptSubmit hook. Pipeline QA fully enforced: 11 gaps fixed, CRITICAL TEXT RULES mandatory, English text blocked in all negative prompt stacks, video QA gate + pre-publish Blotato verification added.**

**What's live:**
- Workflow library: 22 single-call end-to-end workflows — references/workflows/workflow-library.md + .claude/workflows/ (22 files). Covers: social posts (single-platform-publisher, cross-platform-publisher, founder-publisher), video (video-scriptwriter), images (brand-visual-creator, infographic-creator, seasonal-campaign-publisher), blog (blog-writer, blog-repurposer), email (promo-email-writer, welcome-email-writer, winback-email-writer), ads/DM/product (paid-ad-writer, dm-outreach-writer, product-description-writer), feature distribution (feature-distributor), source intake (source-intake-agent), weekly plan (weekly-planner), website copy (website-page-writer), carousel posts (carousel-publisher), write copy for approved posts (copy-approvals-writer). Each workflow self-loads context, chains skills, calls MCP, delivers packaged output.
- Daily Operating Rhythm: "Good Morning" → daily-briefing skill (vault protocol + priorities + open items + loops + suggested focus). "Good Night" → daily-wrapup skill (git activity + accomplishments + open items update + session file). Triggered automatically via daily-rhythm.js UserPromptSubmit hook — no manual invocation needed.
- Pipeline QA enforcement: 11 gap fixes applied — CLAUDE.md has 7 mandatory gates in pipeline order (pre-generation, image QA, carousel, video QA NEW, pre-publish NEW, copy QA expanded). English text blocking in all 4 negative prompt stacks. CRITICAL TEXT RULES mandatory template in image-prompt-architect with completeness enforcement.
- Daily rhythm skills: .claude/skills/daily-briefing/SKILL.md + .claude/skills/daily-wrapup/SKILL.md live (48 total skills). .claude/hooks/daily-rhythm.js + .claude/rules/daily-rhythm.md operational.
- Weekly content planning: weekly-planner produces 35 selling-point posts/week (28 video via cross-platform-publisher + 7 carousel via carousel-publisher). No founder posts. All slots = GenLabs selling points (Benefits, Resize, Price, Speed, Output Volume, Before/After, Category Demo). Distribution: 7 selling points × 6 categories × 4 avatars all rotated.
- Airtable review gate: all planned posts upload to Airtable Posts table (tblJmoiokkAtTwSOW) with status=planned. Sway reviews and approves before execution. Status flow: planned → approved → generating → scheduled → live.
- carousel-publisher carousel workflow: 3-6 static images per post, no video. Published to IG + TikTok + FB (3 channels, not YouTube). Formats: Style Gallery, Platform Resize, Category Lookbook, Step-by-Step, Campaign Batch, Before/After.
- Video-mandatory pipeline: ALL non-carousel social workflows include generate_image.py → generate_video.py before publishing. No plain images to social media. (add_logo.py removed — logo compositing no longer in pipeline)
- TikTok autoAddMusic=true on all video posts via cross-platform-publisher.
- YouTube Shorts channel: accountId 31634 (GenLabsTH). Uses 9:16 video (same as TikTok). containsSyntheticMedia=true is hard rule.
- Thai-first enforcement: all social workflow hooks, captions, titles, descriptions explicitly require Thai-first output
- Full Blotato fields: IG (altText + shareToFeed), TikTok (SEO title + autoAddMusic), FB (mediaType reel + conditional link), YouTube (title + description + containsSyntheticMedia + shouldNotifySubscribers)
- Airtable Posts schema expanded: 13 new fields (Type, Image 4:5 URL, Image 9:16 URL, Video 4:5 URL, Video 9:16 URL, Slide URLs, Caption FB, Caption IG, Caption TikTok, Caption YouTube, TikTok Title, YouTube Title, Hashtags). Type field distinguishes image-video / carousel / video. All media URLs stored for review dashboard.
- Image-first verification gate: images generated and reviewed in Airtable BEFORE video generation starts. Status flow: planned → approved → generating → image-review → generating → review → scheduled → live.
- Video prompt locked: Sway's exact prompt used for all Kie.AI video generation — never modify.
- Scripts updated: generate_image.py has --category flag + writes Image URLs to Airtable. generate_video.py has --airtable flag + writes Video URLs + uses Sway's video prompt.
- Mock testimonials: avatar-based quotes allowed for Testimonial Card, Review Wall, Case Study formats. Confirmed stats only: 11,000+ images, 574+ creators, directional language for all else.
- Vault folders: brand/ strategy/ growth/ intelligence/ (4-layer structure complete)
- Full wikilink graph: all 60+ notes cross-linked
- quick-reference/ layer: 4 compressed summary notes (brand, audience, growth, intelligence)
- memory/ system: this file + session logs
- .claude/rules/brand-voice.md: external voice rules compiled
- category-subtype-map.md: expanded to cover all 6 categories
- CLAUDE.md: upgraded with vault intelligence protocol, routing map (inc. intelligence + intake routes), full skills list, @memory/index.md import, NotebookLM CLI connection noted
- All 37 skill files updated to new folder paths (brand/strategy/growth)
- context/ files wired into Obsidian graph (wikilinks added)
- decisions/log.md: 32 entries total
- vault-health.md: created and updated in references/
- Hormozi offer stack: plans reframed as Campaign Test Pack / Growth Content Plan / Scale Engine Plan
- 4 named avatar files: solo-product-sellers, growing-sme-owners, freelancers-social-media-managers, small-agencies
- Sales messaging layer: sales-angles (8), messaging-matrix, sales-script, message-themes (7), objection-handling (10)
- 7 new sales/conversion skills: offer-engineer, sales-angle-writer, objection-handler, dm-copywriter, ad-copy-writer, video-script-writer, product-description-writer
- intelligence/ layer: index + market/ + customers/ + content-performance/ + research/ all built
- sources/intake/: intake-protocol.md + _template.md
- sources/notebooklm-registry.md: notebook tracker live
- sources/media/: download landing zone for binary artifacts
- references/examples/_template.md: ready to receive real outputs
- references/sops/notebooklm-to-vault.md: full step-by-step SOP
- 3 Obsidian base views: sources/sources.base, intelligence/intelligence.base, growth/content-calendar.base
- templates/session-summary.md: updated with Outputs Produced + NotebookLM Activity sections
- context/goals.md: metrics table with structure (TBD values pending from Sway)
- 500-post production system: 40 format types, Thai hook bank, category headline bank, seasonal events calendar, seasonal-campaign-director skill, 500-posts project, Twitter/X channel rules, content pillars expanded
- references/content-format-taxonomy.md: 40 graphic format types with full metadata
- references/thai-hook-bank.md: 56+ Thai-first hooks by avatar × message theme
- references/category-headline-bank.md: on-image headlines for all 6 categories and subtypes
- references/seasonal-events-calendar.md: full Thai seasonal calendar (13 events) with palette, tone, hooks, visual direction
- .claude/skills/seasonal-campaign-director/SKILL.md: new skill — seasonal intelligence brain (38 skills total)
- projects/500-posts/README.md: batch production project live
- growth/marketing/channel-strategy.md: Twitter/X section added
- growth/marketing/content-pillars.md: format types and sales angles mapped per pillar
- CLAUDE.md: updated to 38 skills, added seasonal and 500-posts routing routes
- NotebookLM: authenticated, CLI v0.3.4 operational, English default language
- GenLabs Brain notebook (ID: 9945ea21-196a-4e91-881b-9503bd7620bb): 23 sources loaded — brand, audience, visual, messaging, offers, Thai language governance
- NotebookLM artifacts: briefing doc + mind map generated and saved to intelligence/research/
- references/sops/notebooklm-verification.md: verification SOP with 4 standard prompts (image prompt, blog, social caption, campaign brief)
- image-generation-workflow.md: Step 2b added — mandatory NLM verification gate before generation
- intelligence/content-performance/qa-log.md: verification tracking for non-image deliverables
- sources/notebooklm-registry.md: populated with GenLabs Brain notebook entry
- 7 feedback loops: operational — L1 (rejection analysis), L2 (example library), L5 (CLAUDE.md refinement), L6 (cross-skill grading), L7 (graph health), L9 (vocab evolution), L10 (strategy advisor)
- projects/feedback-loops/loop-tracker.md: tracks all 7 loops with 3-day cadence
- references/sops/feedback-loops.md: master SOP with NLM query templates for all loops
- intelligence/content-performance/: rejection-patterns, skill-scorecard, vocab-performance, winning-copy — all tracking files live
- 23 skill SKILL.md files updated with feedback sections (Known Failure Patterns, Proven Winners, Proven Patterns, or Calibration Log)
- brand-guardian output format includes origin-skill, output-type, failure-category for all rejections
- qa-log.md expanded with Origin Skill and Failure Category columns covering all 14 output types
- Vault intelligence protocol Step 8: loop overdue check added
- Batch 01: 60 post specs (10 per category) across beauty, supplements, food, fashion, home, consumer tech — full rewrite with embedded cinematic 3D JSON prompts, 4:5/9:16 only, production-ready
- references/json-prompt-schema.md: canonical JSON prompt schema for all image generation
- references/prompt-vocabulary.md: 70+ curated keyword bank for prompt writing
- projects/500-posts/post-tracker.md: rebuilt tracker for 60 posts with Mode column, all status=draft
- projects/500-posts/tracker.base: Obsidian Base for batch-level view
- references/hashtag-bank.md: full hashtag sets per category + channel + subtype + seasonal overlays + awareness-stage rules
- references/posting-times.md: Thai market posting windows per channel with format-specific rules and Phase 1 weekly pattern
- decisions/log.md: 26 entries total (3 new 2026-03-28 — Batch 01 rebuild decisions)
- references/brand-assets/brand-assets-logo.md: logo asset reference with sub_type → placement map
- 10/60 Batch 01 posts generated and branded: B-001, B-002, B-003, F-001, F-005, H-002, H-008, S-001, T-001, T-005
- projects/image-generation/generation-log.md: generation records for all 10 images
- Branded images use -logo suffix alongside raw files (both preserved)
- references/keyword-bank.md: Ubersuggest keyword data, 4-tier system (Monster/Commercial/Platform/Emerging), ~70 keywords, priority queue, keyword clusters, social signals
- intelligence/market/thai-seo-landscape.md: first market intelligence note — Thai AI image search landscape, competitive signals, GenLabs opportunity map, first-mover plays, CPC intelligence
- Blog pipeline Stage 1 now reads keyword-bank before proposing topics (blog-strategist, blog-production-pipeline both updated)
- 3 skills updated with keyword-bank input: blog-strategist, ad-copy-writer, content-strategist
- CLAUDE.md: SEO/keyword routing path added, blog routing updated to start with keyword-bank
- decisions/log.md: 63 entries total (8 new 2026-03-29g — Airtable media + type + video prompt + image gate)
- Blotato MCP: connected, all 13 tools permitted — IG @genlabs.th (37512), TikTok @genlabs_th (35464), FB GenLabs (24417, pageId 436505900461518), YouTube GenLabsTH (31634)
- Airtable MCP: connected — Base appyBRn0yYB5UufOu, Blog Posts table tblh3eE3AMe9nCEDu
- references/sops/blotato-publishing-sop.md: 10-step publishing workflow live
- image-generation-workflow.md: Step 9 added — Blotato scheduling/publishing
- references/posting-times.md: TikTok section added, daily 5x/platform cadence (15 posts/day = 450/month)
- Post-tracker publishing flow: image → caption → hashtags → schedule → live (tracked via structured Notes tags)
- CLAUDE.md: Tools section updated (MCP servers listed), social scheduling routing added
- SEO page infrastructure (GenLabs GitHub): 8 use-case page slugs + 4 comparison page slugs registered with enabled:false, about + FAQ pages deployed with skeleton content, case-study template ready. Routes: /use-case/:slug, /compare/:slug, /about, /faq. Sitemap dynamically includes only enabled pages.
- Technical SEO fixes deployed: max-snippet/max-image-preview directives, AI referral tracking (ChatGPT/Gemini/Perplexity/Claude), CollectionPage schema on blog, SearchAction on WebSite, founder Person schema + areaServed Thailand on Organization
- website-page-writer website page copy workflow: keyword-bank → audience → brand → message → website-copywriter → QA → JSON package for server.js insertion
- projects/seo-pages/tracker.md: tracks all SEO pages through content-pending → content-draft → qa-pass → deployed → live

**What's still needed (future sessions):**
- Sway to fill in TBD baseline metrics in context/goals.md
- ~~Batch 01 (60 specs, 10 images)~~ (deleted 2026-03-29 — replaced by weekly weekly-planner planning)
- Execute first weekly-planner weekly plan (week of Mar 30 - Apr 5) — 35 posts to Airtable for review
- After Sway approves: execute approved posts via cross-platform-publisher (video) and carousel-publisher (carousel)
- Songkran posts must be scheduled for Apr 10-12 (cyan palette, playful tone)
- End-to-end test: run 1 full cross-platform-publisher + 1 full carousel-publisher, verify Blotato publishes work
- Build Google Sheets performance template (post ID + metrics columns) — before or after first live posts
- references/examples/ — fill with real outputs as they're produced
- references/sops/ — add new SOPs as workflows solidify and repeat
- context/goals.md — add hard Q1 targets once baselines are established
- context/work.md — update Revenue Streams table with new plan names (confirm with Sway)
- context/current-priorities.md — proposed update pending Sway review
- Write first use-case page content via website-page-writer workflow (target: ai-product-photography-thailand — T2 keyword)
- Write remaining 7 use-case page content (1-2 per week cadence)
- Write 4 comparison page content (start after 3+ use-case pages live)
- Upgrade /about and /faq with Brain-quality copy (website-copywriter + brand-guardian)
- Write 2 case studies when real customer data available
- Sync keyword-bank.md and thai-seo-landscape.md to NotebookLM GenLabs Brain notebook
- Run first feature distribution — pick test case for full pipeline
- Start weekly weekly-planner cadence — run every Sunday/Monday for the coming week

## Active Decisions (top items from decision log)

1. Folders: brand/strategy/growth/intelligence — do not revert to Phase-1/2/3 naming
2. Vault intelligence protocol is git-push-triggered — session summaries, wikilinks, decisions, memory all update on push
3. quick-reference/ layer is the first read for all skills — full notes only when deeper detail needed
4. Hormozi framework applied to offer, audience, and messaging — plans are transformation packages, not credit tiers
5. 4 named avatars are the primary audience architecture — use situational trigger + best message per avatar for all content
6. 7 new sales skills built — brain now has full sales and conversion layer alongside content creation layer
7. intelligence/ is the 4th vault layer — holds all external knowledge that feeds strategy
8. NotebookLM is primary intake tool for rich media; text sources go direct to vault
9. NotebookLM registry lives at sources/notebooklm-registry.md — updated every session
10. NotebookLM language defaults: English for internal research, Thai for customer-facing artifacts
11. 500-post production system built — 40 format types, Thai hook bank, seasonal calendar, seasonal-campaign-director skill; run pipeline from content-format-taxonomy before producing any batch post
12. Seasonal palette shifts are locked in seasonal-events-calendar.md — Songkran = blue/cyan, never orange; read seasonal-campaign-director before any seasonal post
13. No hard % stats in posts unless confirmed from real data — use directional language only
14. Post specs (batch files) are production briefs with embedded JSON prompts — pipe directly to generate_image.py, no intermediate brief step needed
19. Batch 01 specs: 60 posts (10 per category), all with embedded JSON prompts, 4:5 or 9:16 only, cinematic 3D vocabulary — rebuilt 2026-03-28
20. Songkran palette override: A-010 (Fashion) uses cyan #00d4ff in place of orange #ff6a00 — must go live before Apr 10
15. Blotato confirmed as publishing layer; Google Sheets as performance database (linked by post ID)
16. How It Works Strip (#19) at 16:9 ratio maps to FB, not IG
17. Platform format scope is context-dependent — Sway's own content = 4:5 + 9:16 only; client product copy = always 15+ formats. Never conflate the two.
18. image-prompt-architect has two modes: Aesthetic Mode (brand visual, descriptive paragraph, Nano Banana / Kie) and Infographic Mode (explanatory, structured layout sections, CRITICAL TEXT RULES block) — always identify mode before writing
21. Single unified "GenLabs Brain" notebook (ID: 9945ea21-196a-4e91-881b-9503bd7620bb) — all brand, audience, visual, messaging sources in one notebook for cross-referencing
22. NotebookLM verification is mandatory Step 2b in image generation pipeline — every prompt must pass before generation
23. 4 standard verification prompts locked in notebooklm-verification.md — image prompt, blog, social caption, campaign brief
24. 7 feedback loops cover ALL 23+ skills — not just image generation. Every skill that produces output is trackable, gradable, and improvable.
25. Winning copy consolidated into ONE living doc (winning-copy.md) = 1 NotebookLM source. Saves ~150 sources over 3 months vs separate files.
26. Cross-skill grading (Loop 6) runs continuously via brand-guardian output format — not scheduled
27. Loop check is Step 8 in vault intelligence protocol — runs on every session start
28. Obsidian CLI is the preferred tool for vault health checks (unresolved, orphans, deadends, tags), property management, and base queries — replaces grep/glob workarounds in protocol Steps 2 and 7
29. add_logo.py removed — logo compositing no longer part of the pipeline. generate_image.py → generate_video.py is the current flow.
30. (removed — logo suffix no longer applies)
31. (removed — logo placement via CLI flag no longer applies)
32. Keyword data enters vault as references/keyword-bank.md (lookup table) + intelligence/market/thai-seo-landscape.md (analysis) — two-layer pattern matching banks in references/ and analysis in intelligence/market/
33. Blog pipeline Stage 1 requires keyword-bank read before topic selection — topics grounded in real Thai search volume
34. 4-tier keyword system (Monster/Commercial/Platform/Emerging) with priority queue — tiers map to different content strategies; Tier 2 and Tier 4 are GenLabs sweet spot
35. Blotato MCP connected — IG @genlabs.th (37512), TikTok @genlabs_th (35464), FB GenLabs (24417, pageId 436505900461518). All 13 tools permitted.
36. TikTok isAiGenerated=true is a hard rule — GenLabs is an AI platform, transparency is on-brand
37. Blotato publishing SOP (10-step workflow) at references/sops/blotato-publishing-sop.md — caption → QA → hashtags → schedule → verify
38. Post-tracker uses structured Notes tags (caption:done | hashtags:8 | blotato:id | url:link) — no new columns added
39. R2 public URL is primary media URL for Blotato; GitHub raw URL is fallback
40. Posting cadence: 5 posts/day/platform (IG + FB + TT) = 15 posts/day = 450/month. Batch 01 (60 posts) covers ~4 days at this rate.
41. Feature distribution pipeline: feature-distribution-director skill reads FEATURES.md snapshot → produces Feature Content Brief → feeds blog/social/keyword/image pipelines in parallel. Prompt Master called 3x per feature.
42. Cross-repo bridge: intelligence/product/features-snapshot.md mirrors FEATURES.md — manual sync trigger, no git submodules. Sway controls what enters distribution.
43. Vault protocol Step 9: checks FEATURES.md for changes at session start — git log on product repo vs features-snapshot last-synced date
44. Feature bundling: minor features grouped into bundles (Tool Suite, Multi-Platform, Pricing Value, Brand System) for single distribution briefs
45. SEO pages use staggered rollout — all pages start enabled:false in server.js. Brain produces content via website-page-writer → brand-guardian QA → deploy one at a time (1-2/week) to avoid Google spam signals. Blog posts via blog-writer at 2-3/week max, always enter Airtable as Draft first.
46. SEO page content outputs as JSON-ready blocks matching USE_CASE_PAGES/COMPARISON_PAGES data structure — no manual reformatting needed, paste directly into server.js
47. Video is mandatory for ALL social posts — generate_video.py runs after generate_image.py. No plain image uploads to any platform. (add_logo.py removed from pipeline)
48. YouTube Shorts = 4th social channel. accountId 31634. Reuses 9:16 video from TikTok pipeline. containsSyntheticMedia=true is hard rule.
49. All social copywriting explicitly Thai-first in every workflow instruction — hooks, captions, titles, descriptions.
50. TikTok title = dedicated SEO-optimized Thai title from copywriter, not a reused hook.
51. FB link field is conditional — conversion CTA posts include link, engagement posts skip it. Tag in post-tracker for A/B analysis.
52. cross-platform-publisher uses dual visual pipelines: 4:5 (IG+FB) + 9:16 (TikTok+YouTube) running in parallel.
53. Posting cadence now spans 4 channels: IG + FB + TikTok + YouTube = 20 posts/day at 5x/day/platform.
54. Batch 01 deleted (60 specs, 10 images, all tracker data, 60 Airtable records) — replaced by weekly-planner weekly content planning at 35 posts/week.
55. No founder posts — all 35 weekly slots = brand selling-point content (Benefits, Resize, Price, Speed, Output Volume, Before/After, Category Demo).
56. carousel-publisher workflow: 7 carousels/week (3-6 static images each), published to IG + TikTok + FB (not YouTube). Best formats: Style Gallery, Platform Resize, Category Lookbook, Step-by-Step, Campaign Batch, Before/After.
57. TikTok autoAddMusic=true on all video posts.
58. Airtable = review gate before Blotato. All posts upload to Airtable with status=planned. Sway approves before execution. Status flow: planned → approved → generating → scheduled → live.
59. Mock testimonials allowed (avatar-based quotes); confirmed stats only (11,000+ images, 574+ creators, directional language for all else). No hard percentages.
60. Type field: image-video (10s from still) vs carousel (static slides) vs video (actual filmed, future)
61. All media URLs stored in Airtable — Image 4:5/9:16, Video 4:5/9:16, Slide URLs
62. Per-platform captions in separate Airtable fields (FB, IG, TikTok, YouTube)
63. Video prompt = Sway's exact words, never modify
64. Image-first verification gate — images approved before video generation starts
65. --category required for weekly plan post IDs (W14-XX)
66. SOP-only requirements are not enforced — must also be in CLAUDE.md QA Gates or workflow files (SOP-to-Workflow Propagation Rule)
67. English text blocking in all 4 negative prompt stacks — AI was generating English headlines when Thai rendering failed; negative prompts now explicitly block it
68. CRITICAL TEXT RULES block is mandatory in all image prompts — image-prompt-architect enforces completeness
69. Daily Operating Rhythm: "Good Morning" → daily-briefing, "Good Night" → daily-wrapup — automated via UserPromptSubmit hook

## Recent Sessions

### 2026-04-01 — NotebookLM Infographic Pipeline + Screencast Ad Pipeline Fixes
Two-phase notebooklm-infographic-publisher workflow refactored and deployed. Phase A executed for 5 posts (NB-002 to NB-006) — all Airtable records created. Correct marketing notebook identified (3100aa4c). Infographic prompt principle established: single Thai headline only, no message blocks. First test infographic generated and awaiting Sway review. Screencast ad pipeline fixed end-to-end (ffprobe→mutagen, ElevenLabs timestamps, Remotion Windows fix, ffmpeg normalization). See [[memory/sessions/2026-04-01]].

### 2026-03-30 — Pipeline QA Enforcement + Daily Rhythm System + W14 Full Batch (W14-11 to W14-20)
11 QA gate enforcement fixes (English text blocking, CRITICAL TEXT RULES mandatory, video QA gate added, pre-publish Blotato verification). Built Daily Operating Rhythm system (daily-rhythm.js hook + daily-briefing + daily-wrapup skills). Generated W14 second batch images (W14-11 to W14-20 across beauty/supplements/food/fashion/home/tech including 3 carousel posts). copy-approvals-writer copy workflow run for all 10 approved posts. Backfilled 4 session summary files. 5 new decisions logged. See [[memory/sessions/2026-03-30]].

### 2026-03-29g — Production Pipeline Fix: Airtable Media + Type + Video Prompt + Image Gate
First production run (10 posts) exposed gaps: no media URLs in Airtable, no type distinction, video prompt needed Sway's version, images and videos generated without review checkpoint. Created 13 new Airtable fields, replaced video prompt, added image-first verification gate, updated cross-platform-publisher/carousel-publisher/weekly-planner workflows, backfilled 10 records. 8 new decisions logged. See [[memory/sessions/2026-03-29g]].

### 2026-03-29f — Fresh Start: Weekly Content Planning + Carousels
Deleted Batch 01 (60 specs, 10 images, 60 Airtable records). Shifted to weekly-planner weekly content planning at 35 posts/week (28 video + 7 carousel). Created carousel-publisher carousel workflow. Added TikTok autoAddMusic. No founder posts — all selling points. Airtable = review gate before Blotato. 6 new decisions logged. See [[memory/sessions/2026-03-29f]].

### 2026-03-29e — Video-Mandatory Pipeline + YouTube Shorts + Thai-First Enforcement
Upgraded social workflows from caption-only to full image+video+caption pipelines. Added video step to image generation workflows. Created youtube-publisher (YouTube Shorts). Added YouTube as 4th channel in multiple social workflows. Enforced Thai-first across all social workflows. Maximized Blotato fields per platform. Updated SOP + workflow library + CLAUDE.md. 8 new decisions logged. See [[memory/sessions/2026-03-29e]].

### 2026-03-29d — Workflow Library (22 Single-Call Workflows)
Built 22 end-to-end workflows covering all GenLabs content, image, blog, email, sales, and system operations. Each workflow is a self-contained prompt that chains skills, reads vault context, calls MCP tools, and delivers packaged output from a single trigger phrase. Prompt Master generated all 21 optimized prompts. Files: .claude/workflows/ + references/workflows/workflow-library.md. CLAUDE.md updated with Workflows section. See [[references/workflows/workflow-library]].

### 2026-03-29c — Feature-to-Content Distribution Pipeline
Built feature distribution system: feature-distribution-director skill (40th), feature-distribution-pipeline SOP (6-stage), tracker + base, features-snapshot (21+ features synced from FEATURES.md). Prompt Master integrated for 3 channel-optimized prompts per feature. Vault protocol Step 9 added (FEATURES.md change detection). CLAUDE.md updated (routing, skills, protocol). 4 new decisions logged. See [[memory/sessions/2026-03-29c]].

### 2026-03-29b — Blotato MCP Integration + Publishing Infrastructure
Connected Blotato MCP (13 tools, 3 accounts: IG @genlabs.th, TikTok @genlabs_th, FB GenLabs). Created blotato-publishing-sop.md (10-step workflow). Added Step 9 to image-generation-workflow. Added TikTok posting times. Set posting cadence to 5x/day/platform (15 posts/day = 450/month). Updated CLAUDE.md Tools section + social scheduling routing. 6 new decisions logged. See [[memory/sessions/2026-03-29]].

### 2026-03-29 — Ubersuggest Keyword Research Integration
Analyzed 8 Ubersuggest CSV exports (~70 Thai keywords). Created keyword-bank.md (4-tier system, priority queue, keyword clusters) and thai-seo-landscape.md (first market intelligence note). Wired keyword-bank into blog-strategist, ad-copy-writer, content-strategist skills + blog-production-pipeline SOP. Added SEO routing to CLAUDE.md. See [[memory/sessions/2026-03-29]].

### 2026-03-28 — Batch 01 Rebuild + Logo Pipeline + 10 Branded Images
Rewrote all 6 batch files (60 specs with cinematic 3D JSON prompts). Built logo compositing pipeline (add_logo.py via nano-banana-2/edit). Generated and branded 10 images across 5 categories (B-001, B-002, B-003, F-001, F-005, H-002, H-008, S-001, T-001, T-005). Updated post-tracker, generation-log, registry, image-generation-workflow SOP. See [[memory/sessions/2026-03-28]].

### 2026-03-27 — Cinematic 3D Visual Prompt Architecture Refactor
Diagnosed root cause of flat AI image outputs (2D CSS vocabulary). Rewrote infographic taxonomy (9 layouts, rendering dictionary), brand visual taxonomy (4 sub-types, obsidian/fluid dynamics materials), graphic-language (3D spatial framing, holographic icon rule), layout-system (Octane/UE5 requirements), and image-prompt-architect skill (cinematic 3D scene mandate). Post-merge diagnostics: clean, no conflicts. See [[memory/sessions/2026-03-27-visual-refactor]].

### 2026-03-27 — Visual Prompt System Simulation + Format Rules
Simulated 10 infographic prompts (5 category-mix, 5 platform-resize focus). Locked platform format rule: own content = 4:5 + 9:16 only; client messaging = 15+ formats. Committed visual taxonomy + prompt architecture refinements. See [[memory/sessions/2026-03-27]].

### 2026-03-26b — Batch 01 + Base Infrastructure
Wrote 120 post specs across 6 categories (beauty, supplements, food, fashion, home, tech). Full review: removed unverified stats, fixed CTAs, fixed channel errors, fixed brief inconsistencies. Built hashtag-bank, posting-times, post-tracker. Merged to master. See [[memory/sessions/2026-03-26-batch01-infrastructure]].

### 2026-03-26 — 500-Post Production System Build
Built 40 graphic format types taxonomy, Thai hook bank (56+ hooks), category headline bank, Thai seasonal events calendar (13 events), seasonal-campaign-director skill, 500-posts project. Updated channel-strategy (Twitter/X), content-pillars (format types per pillar), CLAUDE.md (38 skills, new routing routes). See [[memory/sessions/2026-03-26]].

### 2026-03-25 — Intelligence Base Layer Build
Built intelligence/ vault layer (market, customers, content-performance, research), sources/intake/ SOP, NotebookLM registry, 3 base views, quick-reference/intelligence-at-a-glance. Updated CLAUDE.md, master-index, decisions log, session template, vault-health, obsidian rules. See [[memory/sessions/2026-03-25-intelligence-layer]].

### 2026-03-25 — Vault Intelligence System Build
Full vault restructure. Renamed Phase folders, wired 50+ notes with wikilinks, created quick-reference layer, memory system, brand-voice rules, expanded category maps, upgraded CLAUDE.md. See [[memory/sessions/2026-03-25]].

### 2026-03-25b — Hormozi Marketing Analysis + AI Sales Department Build
Applied Hormozi framework to offer, audience, messaging. Rebuilt offer structure as transformation packages. Built 4 named avatar files. Built sales angles, messaging matrix, objection-handling, sales script, message themes. Added 7 new sales/conversion skills. CLAUDE.md updated to 37 skills. See [[memory/sessions/2026-03-25b]].

## Known Preferences

- Sway operates solo — all "team" references mean AI agents and skills
- Vault intelligence triggers on git push — no separate command needed
- Quick-reference notes first, full strategy notes only when depth needed
- Session summaries go to memory/sessions/ — one file per push date
- Decision log is append-only — never edit or delete existing entries
- No emojis ever in any output
- Sway's own content formats: 4:5 (posts) and 9:16 (Reels/TikTok/Stories) only — never 1.91:1 in GenLabs' own image prompts
- Client product messaging: always say GenLabs supports 15+ formats — never shrink the capability claim
- Talk like a sharp operator, not a corporate assistant
- Thai-first for all external content
- context/ files: propose changes, do not auto-write without confirmation

## Open Items for Next Session

- Review W14-11 to W14-20 images in Airtable — approve or reject each one
- After approval: execute video generation (cross-platform-publisher) for approved non-carousel posts
- After approval: complete carousel slides for W14-11 (home), W14-12 (tech), W14-16 (fashion) — only slide 1 generated so far
- Songkran posts must be scheduled for Apr 10-12 (cyan palette, playful tone)
- End-to-end publish test: run 1 cross-platform-publisher + 1 carousel-publisher carousel through Blotato to confirm full pipeline works
- FEATURES.md flag: "Add free public Background Remover tool for SEO funnel" (commit 7fcbc79, 2026-03-29) — features-snapshot.md last-synced 2026-03-29, may need sync + feature distribution for Background Remover
- Start weekly weekly-planner cadence — run every Sunday/Monday for the coming week
- Execute website-page-writer for first use-case page: ai-product-photography-thailand
- Write first blog post using keyword-bank Priority Queue (target: ai สร้างภาพสินค้า or ถ่ายรูปสินค้า)
- Sync keyword-bank.md and thai-seo-landscape.md to NotebookLM GenLabs Brain notebook
- Set hard Q1 2026 metrics targets in context/goals.md (need baselines from Sway)
- Build Google Sheets performance template before or alongside first live posts
- Run first feature distribution — Background Remover or AI Image Transform as test case
- Loops L1/L2/L5/L7/L9/L10 due 2026-03-31 — run during next session

## Vault Health Summary
- All 60+ notes: fully wikilinked
- All notes: YAML frontmatter present
- Broken wikilinks: several unresolved (workflow files, session files, image outputs — orphans list is large due to output files not being vault notes)
- Draft files: none
- Skills in CLAUDE.md vs .claude/skills/: synced (48 skills — added daily-briefing + daily-wrapup)
- All skill vault paths: updated to brand/strategy/growth
- context/ files: wired into Obsidian graph
- New avatar files: all 4 have wikilinks to audiences-index, messaging-matrix, sales-angles
- intelligence/ layer: fully built, market/ has first note (thai-seo-landscape.md)
- sources/notebooklm-registry.md: live, empty (correct — no notebooks yet)
- references/examples/: has _template only (correct — fills as outputs are produced)
- Base views: 3 created (sources, intelligence, content-calendar)
- references/content-format-taxonomy.md: 40 format types, fully mapped
- references/thai-hook-bank.md: 56+ hooks, avatar × theme grid complete
- references/category-headline-bank.md: 6 categories, all subtypes covered
- references/seasonal-events-calendar.md: 13 events, palette + tone + hooks per event
- .claude/skills/seasonal-campaign-director/: new skill live
- projects/500-posts/README.md: batch production project active
- projects/500-posts/batch-01-*.md: DELETED — replaced by weekly-planner weekly planning + weekly-plans/ folder
- references/json-prompt-schema.md: live — canonical prompt schema for all generation
- references/prompt-vocabulary.md: live — 70+ curated keyword bank
- scripts/add_logo.py: DELETED — logo compositing removed from pipeline
- references/brand-assets/brand-assets-logo.md: logo asset reference with placement rules
- Batch 01 images deleted — outputs/images/social-media/2026-03-27/ and 2026-03-28/ removed
- .claude/workflows/carousel-publisher-carousel-post.md: carousel post workflow (3-6 static images, 3 channels) — REBUILT 2026-03-30: carousel content architecture rule (one idea → N supporting points), --slide N generation commands, batch Slide URLs write to Airtable
- scripts/generate_image.py: --slide N flag added — carousel slide-numbered filenames (W14-07-s01-4x5-v1.png), slide 1 sets Image Preview (main banner), all carousel slides skip Image URL fields, prints SLIDE N URL for batch collection
- 5 skills updated with carousel-specific guidance: format-architect (frame mapping), image-prompt-architect (carousel slide mode + visual continuity), creative-director (shared visual system), social-hook-writer (carousel hook pattern), social-caption-writer (carousel caption rules)
- image-prompt-architect, graphic-language, layout-system, both taxonomies: fully upgraded to cinematic 3D rendering standard (volumetric lighting, subsurface scattering, holographic icon rules, Octane/UE5 vocabulary)
- references/brand-visual-taxonomy.md: 5 sub-types with execution lens, platform fit, glow source behavior
- references/infographic-layout-taxonomy.md: cinematic 3D rendering dictionary added, 9 layout types refined
- strategy/visual/layout-system.md: 4:5 confirmed as primary social portrait format; negative space rules per ratio locked
- Platform format rule: Sway's own content = 4:5 + 9:16 only; client product messaging = always 15+ formats
- Obsidian CLI operational — symlinked to `~/.local/bin/obsidian`, integrated into vault health checklist (CLI Quick-Check Commands section) and vault intelligence protocol (Steps 2 and 7). Use for: `unresolved`, `orphans`, `deadends`, `tags`, `tasks`, `bases`, `base:query`, `property:set/read`, `search`, `backlinks`. Requires Obsidian app running.
- references/keyword-bank.md: 4-tier keyword system (~70 Thai keywords), priority queue, keyword clusters, social signals — refreshed monthly from Ubersuggest
- intelligence/market/thai-seo-landscape.md: first market intelligence note — competitive signals, opportunity map, first-mover plays
- Blog pipeline (blog-strategist + blog-production-pipeline) wired to keyword-bank — topics grounded in real search data
- 3 skills read keyword-bank: blog-strategist, ad-copy-writer, content-strategist
- CLAUDE.md vault routing map: SEO/keyword routing added, blog routing starts with keyword-bank
- Feature distribution pipeline: feature-distribution-director skill (40th skill) + SOP + tracker + cross-repo snapshot
- intelligence/product/features-snapshot.md: vault-local mirror of FEATURES.md with 21+ features, distribution priority queue, per-channel status tracking
- .claude/skills/feature-distribution-director/SKILL.md: takes shipped feature → Feature Content Brief → feeds blog/social/keyword/image pipelines + 3 prompt-master calls
- references/sops/feature-distribution-pipeline.md: 6-stage SOP (sync → brief → parallel distribution → QA → track → publish)
- projects/feature-distribution/tracker.md + tracker.base: per-feature, per-channel distribution tracking (4 phases: recent updates → high-value → bundles → remaining)
- Vault protocol Step 9: FEATURES.md change detection added — checks product repo at session start
- CLAUDE.md: 48 skills documented, 25 workflows, Daily Operating Rhythm section added, SOP-to-Workflow Propagation Rule added, 7 mandatory QA gates in pipeline order
- decisions/log.md: 73 entries total (5 new 2026-03-30 — SOP propagation rule, English text blocking, CRITICAL TEXT RULES mandatory, daily rhythm)
- .claude/workflows/youtube-publisher-youtube-shorts.md: YouTube Shorts workflow (accountId 31634)
- .claude/workflows/copy-approvals-writer-write-copy-approved-posts.md: batch copy generation for approved Airtable posts
- .claude/hooks/daily-rhythm.js: UserPromptSubmit hook — detects "Good Morning"/"Good Night", injects context tags
- .claude/rules/daily-rhythm.md: behavioral rule for Claude to respond to daily rhythm tags
- .claude/skills/daily-briefing/SKILL.md + daily-wrapup/SKILL.md: morning/evening automated routines
- references/prompt-vocabulary.md: English text blocking added to all 4 negative prompt temperature stacks
- .claude/skills/image-prompt-architect/SKILL.md: CRITICAL TEXT RULES mandatory template + completeness enforcement rule
- All social workflows: video-mandatory pipeline, Thai-first copywriting, full Blotato platform fields
- outputs/images/social-media/2026-03-30/: W14-11 to W14-20 images generated (beauty, supplements, food, fashion carousel, home carousel, tech carousel)
- outputs/prompts/social-media/2026-03-30/: 20 prompt files (W14-01 to W14-20, both v3 updates and new posts)

## Related notes
- [[context/me]]
- [[context/work]]
- [[context/team]]
- [[context/current-priorities]]
- [[context/goals]]
- [[decisions/log]]
- [[brand/master-index]]
- [[intelligence/index]]
- [[sources/notebooklm-registry]]
