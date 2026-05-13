---
tags: [decisions, log]
---

# Decision Log

[2026-04-06] DECISION: Adopt Free Tools Growth Strategy as primary Thai SEO organic traffic play. Ship 6 free tool landing pages (image-compressor, image-converter, enhance-photo, watermark-remover, ai-image-generator, ai-photo-editor) + optimize existing bg-remover page (10 SEO tasks for ลบพื้นหลัง 368K/mo + ตัดพื้นหลัง 90.5K/mo). Priority order: (0a) bg-remover optimization, (0b) image-compressor (SD 2 — easiest rank in entire keyword bank), (0c) image-converter (SD 5). Each tool page is a conversion page in disguise — free tool solves one problem, GenLabs solves the whole campaign via Starter ฿99 upsell. | REASONING: Ubersuggest Thai keyword research uncovered 6 free tool opportunities totaling ~62,780/mo Thai search volume. บีบอัดรูปภาพ at SD 2 is the easiest-ranking keyword in the entire bank. Thai ลบพื้นหลัง (SD 37) is 30-50% easier than English equivalent. Every week of delay loses first-mover SEO window. | CONTEXT: Plan written to C:\Users\USER\.claude\plans\fluttering-orbiting-bubble.md, approved 2026-04-06. See [[intelligence/market/free-tools-seo]], [[intelligence/market/background-removal-seo]], [[growth/blog/blog-content-plan-free-tools]], [[references/sops/tool-page-template]].

[2026-04-04] DECISION: Upgraded 7 marketing/sales skill files based on Hormozi/Schwartz/UGC framework audit (avg script score 7.05/10). Changed: (1) pain ratio from 1 setup line to 2-3 beats (40-50% of script), (2) added mandatory soft peer frame likelihood requirement to scripts/ads, (3) replaced "ลิงก์ในไบโอ" closes with 3-part close (dream outcome + risk removal + direction). (4) Added primary/secondary pain classification, (5) Hormozi 4-variable gate to brand-guardian checks, (6) Hook-to-Solution Match Test to social-hook-writer. UGC conversational voice preserved — structural quality upgraded, not style. | REASONING: Sway rated 10 TikTok scripts against Hormozi/Schwartz framework. 3 systemic failures found across all scripts: pain is a setup not the pitch, no likelihood variable, no real close. Average 7.05/10. Brief updated as canonical source first, then 6 downstream skills updated. | CONTEXT: Soft peer frames (not specific stats) are the approved likelihood format for scripts. Specific numbers (574+, 11,000+, 4.9/5) forbidden in scripts and ads — feel like ads not UGC.

Append-only. When a meaningful decision is made, log it here.

Format: `[YYYY-MM-DD] DECISION: ... | REASONING: ... | CONTEXT: ...`

[2026-05-01] DECISION: Promote `seedance-Director` from support to active in the GenLabs Brain skill registry. | REASONING: Sway explicitly requested Seedance Director be moved to active so Hermes can route video prompt direction as part of the primary GenLabs visual/video operating surface. Final public video generation remains approval-gated under existing automation boundaries. | CONTEXT: Updated `.agents/registry/skills.yml` and `references/system/skill-registry.md` on branch `master`.

---

[2026-03-25] DECISION: Rename Phase-1/Phase-2/Phase-3 folders to brand/strategy/growth | REASONING: Phase labels were scaffolding from initial build — professional names reflect actual content and make routing more intuitive for both Claude and Sway | CONTEXT: Vault intelligence system build session, 2026-03-25

[2026-03-25] DECISION: Build vault intelligence protocol triggered by git push | REASONING: Vault was growing as a static knowledge base with zero compounding mechanisms — decision log empty, no session memory, no wikilink graph, context files stale, no mechanism for the system to learn from sessions | CONTEXT: Sway conversation reviewing vault intelligence gaps, 2026-03-25

[2026-03-25] DECISION: quick-reference/ layer is the first read for all skills and routing | REASONING: Without compressed summaries, Claude was reading 4-6 full strategy notes per task (~2,400 tokens). With quick-reference first, common tasks require 1 note (~300 tokens). Only go deeper when the task genuinely requires it | CONTEXT: Token efficiency audit, 2026-03-25

[2026-03-25] DECISION: future-automation-opportunities.md promoted from status: draft to status: canonical | REASONING: Was the only draft file in a vault of canonical notes — inconsistency removed, date stamp added | CONTEXT: Frontmatter audit, 2026-03-25

[2026-03-25] DECISION: category-subtype-map.md expanded to cover all 6 categories | REASONING: Was Beauty-only — Claude defaulted to stereotypical products for Supplements, F&B, Fashion, Home, and Consumer Tech without subtype guidance. Now all 6 categories have rotation rules | CONTEXT: Category creative audit, 2026-03-25

[2026-03-25] DECISION: Apply Hormozi marketing framework to restructure offer, audience, and messaging strategy | REASONING: Offers were framed as credit tiers instead of transformation packages; audiences were general categories instead of named avatars with specific pain/trigger/message; messaging lacked angle-selection logic and objection-handling scripts | CONTEXT: Hormozi marketing analysis session, 2026-03-25

[2026-03-25] DECISION: Define 4 named avatars (solo product sellers, growing SME owners, freelancers/SMMs, small agencies) as the primary audience architecture | REASONING: Previous audience notes were too broad to drive copy decisions — named avatars with situational triggers, emotional pain, and best message give skills and Claude enough to write avatar-specific content without extra prompting | CONTEXT: Audience architecture rebuild, 2026-03-25

[2026-03-25] DECISION: Frame GenLabs plans as transformation stages, not credit tiers | REASONING: Starter = Campaign Test Pack, Growth = Growth Content Plan, Pro = Scale Engine Plan. Credit framing commoditizes the offer; transformation framing sells outcomes | CONTEXT: Hormozi offer stack build, 2026-03-25

[2026-03-25] DECISION: Build 7 new sales and conversion skills (offer-engineer, sales-angle-writer, objection-handler, dm-copywriter, ad-copy-writer, video-script-writer, product-description-writer) | REASONING: Brain had strong content creation skills but zero sales and conversion layer — no offer framing, no angle selection, no objection handling, no paid media copy, no DM outreach | CONTEXT: AI sales department build, 2026-03-25

[2026-03-25] DECISION: Build intelligence/ as a new top-level vault layer (alongside brand/, strategy/, growth/) | REASONING: Vault had no home for external knowledge — market signals, customer data, research outputs, and content performance had nowhere to live. Without this layer, the vault could only hold internal strategy, never compound from real-world input | CONTEXT: Intelligence base layer build, 2026-03-25

[2026-03-25] DECISION: NotebookLM is the primary intake tool for rich media sources (PDFs, video, audio, Google Docs) | REASONING: NotebookLM can process and synthesize these formats natively; attempting to process them directly in Claude is inefficient and lossy. Text-based sources go direct to vault. | CONTEXT: Intelligence base layer build, 2026-03-25

[2026-03-25] DECISION: NotebookLM registry lives at sources/notebooklm-registry.md (not a separate folder) | REASONING: It's a single tracking file, not a content type. Keeping it in sources/ with the rest of the intake infrastructure is more logical than a standalone notebooklm/ folder | CONTEXT: Intelligence base layer build, 2026-03-25

[2026-03-25] DECISION: Use notebooklm source add-research for autonomous market intelligence population | REASONING: Claude can populate intelligence/market/ without Sway manually finding sources — this is what makes the brain grow without constant manual input | CONTEXT: Intelligence base layer build, 2026-03-25

[2026-03-25] DECISION: NotebookLM language defaults — English for internal research, Thai for customer-facing artifacts | REASONING: Internal briefing docs and analysis are easier to process in English. Audio overviews, podcasts, slides intended for Sway to share should be Thai-first to match the GenLabs audience | CONTEXT: Intelligence base layer build, 2026-03-25

[2026-03-26] DECISION: No hard % stats in posts unless confirmed from real data | REASONING: Brand voice rules prohibit unverified numbers — 5 posts (B-008, F-008, S-008, A-008, H-008) had unverified % claims removed and replaced with directional language | CONTEXT: Batch 01 review pass, 2026-03-26

[2026-03-26] DECISION: Post specs are production briefs — pipeline still needed to generate images, expand captions, add hashtags, schedule | REASONING: 120 specs = 120 blueprints; actual pipeline (image gen → caption → hashtags → schedule → publish) is a separate layer to build | CONTEXT: Automation discussion with Sway, 2026-03-26

[2026-03-26] DECISION: Blotato confirmed as the publishing layer | REASONING: Sway selected Blotato for multi-platform publishing; replaces Buffer in stack recommendation | CONTEXT: Tool stack discussion, 2026-03-26

[2026-03-26] DECISION: Google Sheets (not Airtable) as performance database — linked to vault via post ID | REASONING: Performance tracking is tabular not relational; Sheets is free, n8n-native, Claude-readable; Airtable adds sync complexity for this use case | CONTEXT: Automation and performance tracking architecture discussion, 2026-03-26

[2026-03-26] DECISION: Base infrastructure first — hashtag bank, posting times, post tracker before automation or publishing tools | REASONING: Sway's priority is having correct foundations visible and manageable before automating | CONTEXT: Infrastructure planning discussion, 2026-03-26

[2026-03-26] DECISION: How It Works Strip (#19) maps to FB not IG for 16:9 ratio | REASONING: Instagram does not natively support 16:9 static posts; this ratio is native to Facebook and Twitter | CONTEXT: Channel/ratio audit during Batch 01 review, 2026-03-26

[2026-03-27] DECISION: Social media image format defaults set to 4:5 (posts) and 9:16 (Reels/TikTok/Stories). 16:9 restricted to blog/presentation only. 1:1 is backup only. | REASONING: Sway defined permanent rule — 90% of social image generation uses 4:5 or 9:16. Previous vault mixed 1:1 and 16:9 defaults without a clear hierarchy. | CONTEXT: System-wide rule applied to CLAUDE.md, skills, references, and taxonomy files, 2026-03-27

[2026-03-27] DECISION: Platform format rule is context-dependent — Sway's own GenLabs content = 4:5 and 9:16 only (no 1.91:1); client-facing product messaging always references 15+ formats | REASONING: These are two different scopes. Sway's content strategy excludes 1.91:1 as a posting format. GenLabs' product capability covers 15+ formats — underselling that in copy would hurt conversion | CONTEXT: Image prompt production session, 2026-03-27

[2026-03-27] DECISION: image-prompt-architect operates in two distinct modes — Aesthetic Mode (brand visual, descriptive paragraph, Nano Banana / Kie style) and Infographic Mode (explanatory, structured layout sections, CRITICAL TEXT RULES block) | REASONING: Previous prompt outputs were inconsistent — mixing paragraph format with structured layout sections. Dual-mode architecture enforces the right format for the right graphic type and prevents mode drift | CONTEXT: Visual taxonomy + prompt architecture refinement, 2026-03-27

- [2026-03-27] DECISION: Prompt generation must describe 3D cinematic scenes, not flat 2D layout specs | REASONING: AI generators interpret flat CSS-like language ("orange border", "2x4 grid panel") literally, producing SaaS-style vector graphics instead of high-end renders | CONTEXT: Visual quality diagnostic and prompt architecture refactor, 2026-03-27

- [2026-03-27] DECISION: Icons in all image prompts must be described as 3D holographic glass symbols, never flat 2D vectors | REASONING: Flat icon language is the fastest path to low-quality AI output; 3D holographic language forces the renderer into premium mode | CONTEXT: graphic-language.md update, 2026-03-27

- [2026-03-27] DECISION: Typography in image prompts upgraded to cinematic variable-weight modern UI — Kanit Bold alone is insufficient | REASONING: "Kanit Bold" as a sole instruction produces generic text rendering; adding "physical 3D presence, perfect anti-aliasing, glossy reflections" forces premium type quality | CONTEXT: image-prompt-architect SKILL.md update, 2026-03-27

---

## Related notes
- [[memory/index]]
- [[brand/master-index]]

[2026-03-28] DECISION: Batch 01 reduced from 120 specs to 60 (10 per category) | REASONING: Old 120 specs used flat 2D vocabulary, wrong aspect ratios (1:1/16:9 for own content), and no JSON prompts — misaligned with the cinematic 3D visual system. Fewer, higher-quality specs replace more, lower-quality ones. | CONTEXT: Full batch rebuild session, 2026-03-28

[2026-03-28] DECISION: All Batch 01 specs embed full production-ready JSON prompts — no intermediate visual-brief-builder step | REASONING: Sway confirmed preference for embedded JSON to pipe directly to generate_image.py | CONTEXT: Batch rebuild spec format decision, 2026-03-28

[2026-03-28] DECISION: Seasonal palette override for A-010 (Fashion Songkran post) — cyan #00d4ff replaces orange #ff6a00 throughout the prompt | REASONING: Songkran = blue/cyan palette per seasonal-events-calendar.md; orange is brand default and conflicts with water festival palette | CONTEXT: batch-01-fashion.md A-010 spec, 2026-03-28

[2026-03-28] DECISION: Every visual request promotes GenLabs — category/product/business type = the client use case GenLabs serves, never standalone product marketing | REASONING: Sway requested a Som Tum restaurant graphic and Claude produced a restaurant promotional image instead of a GenLabs promotional image showing how GenLabs helps restaurants. GenLabs is an AI image creation SERVICE — every visual must sell GenLabs, not the end product. | CONTEXT: Permanent hard rule — applies to all image generation, all copy, all content without exception

[2026-03-28] DECISION: All on-image text in generated visuals must be Thai — never default to English headlines | REASONING: Brand voice is Thai-first. English headlines appeared on first generation attempt. Thai is the default for all customer-facing content. | CONTEXT: Permanent hard rule — added to negative prompt standard stack

[2026-03-28] DECISION: NotebookLM authenticated and operational — single unified notebook ("GenLabs Brain") instead of 3 separate notebooks | REASONING: All sources are about the same brand system. One notebook enables cross-referencing (brand + visual + audience in one query). Less operational friction for a solo operator. NotebookLM handles 50+ sources per notebook so capacity is not a constraint. | CONTEXT: NotebookLM integration session, 2026-03-28

[2026-03-28] DECISION: NotebookLM verification gate added as mandatory Step 2b in image generation workflow | REASONING: NotebookLM acts as an independent second brain that cross-checks prompts against source documents — catching brand drift that Claude skills might miss because they read the same vault they wrote. Every image prompt must pass NLM verification before generation. | CONTEXT: NotebookLM integration session, 2026-03-28

[2026-03-28] DECISION: Standard verification prompts locked in references/sops/notebooklm-verification.md — 4 templates (image prompt, blog, social caption, campaign brief) | REASONING: Consistent verification queries ensure every QA check covers the same 5-7 brand dimensions. Ad-hoc questions produce inconsistent coverage. | CONTEXT: NotebookLM verification SOP build, 2026-03-28

[2026-03-28] DECISION: All brand-related vault files (brand/, strategy/, growth/, references/, quick-reference/) must be synced to the GenLabs Brain notebook in NotebookLM | REASONING: NotebookLM verification is only as good as its source material. Partial coverage = blind spots in QA. Full vault sync means every verification query has complete brand context. | CONTEXT: NotebookLM full sync session, 2026-03-28

[2026-03-28] DECISION: NotebookLM sync is Step 5b in vault intelligence protocol — runs after every git push that touches brand-related files | REASONING: Manual sync will be forgotten. Automating it as part of the existing push-triggered protocol ensures the notebook stays current without extra effort. | CONTEXT: NotebookLM auto-sync rule, 2026-03-28

[2026-03-28] DECISION: 7 feedback loops implemented covering ALL 23+ skills with 3-day cadence | REASONING: The brain had 39 skills but zero learning mechanisms. Image generation had some QA tracking but 15+ copywriting, strategy, and sales skills were flying blind — no rejection tracking, no winner cataloguing, no vocabulary evolution, no cross-skill grading. Without feedback loops, bad patterns repeat forever. | CONTEXT: Feedback loops implementation session, 2026-03-28

[2026-03-28] DECISION: Winning copy consolidated into ONE living document (winning-copy.md) instead of separate files per winner | REASONING: NotebookLM has 300 source limit. One living doc = 1 source updated in place. Separate files = 50+ sources per month. This saves ~150 sources over 3 months. | CONTEXT: NotebookLM budget optimization, 2026-03-28

[2026-03-28] DECISION: Cross-skill grading (Loop 6) runs continuously, embedded in brand-guardian output format — not scheduled | REASONING: Every QA pass is a grading opportunity. Scheduling it separately would miss real-time data. brand-guardian now outputs origin-skill, output-type, and failure-category on every rejection. | CONTEXT: Feedback loops architecture, 2026-03-28

[2026-03-28] DECISION: 23 skill SKILL.md files updated with feedback sections (Known Failure Patterns, Proven Winners, Proven Patterns, or Calibration Log) | REASONING: Skills need backward links to QA data. Without feedback sections, rejected patterns and proven winners live only in logs — never reaching the skill instructions that could prevent/replicate them. | CONTEXT: Feedback loops implementation, 2026-03-28

[2026-03-28] DECISION: Content-to-image pipeline SOP built as upstream companion to image-generation-workflow | REASONING: The image generation SOP started at prompt creation (creative-director) but skipped the 6 upstream steps: brief interpretation, brand context loading, content strategy, audience mapping, message hierarchy, and format selection. Without these steps, prompts were written ad-hoc with no strategic grounding — wrong avatars, wrong layouts, no hook bank usage. The new SOP chains 11 skills across 11 steps from raw idea to published image. | CONTEXT: Workflow gap identified when attempting to create 5 GenLabs feature images without running any strategy skills, 2026-03-28

[2026-03-28] DECISION: Installed Obsidian CLI and integrated into vault intelligence protocol and health checklist | REASONING: Native vault operations (unresolved links, orphans, tags, properties, base queries) replace grep/glob workarounds — saves ~3-5K tokens per session, improves accuracy, enables base queries that were previously impossible | CONTEXT: CLI ships with Obsidian 1.12.7, was enabled in app but not in PATH or integrated into workflows. Symlinked to ~/.local/bin/obsidian.

[2026-03-28] DECISION: Logo compositing is a standalone script (add_logo.py), not an extension of generate_image.py | REASONING: Generation and post-processing are distinct pipeline stages with different inputs, failure modes, and retry logic. Separation enables idempotent re-runs (re-logo without re-generating) and batch retroactive application to existing images. | CONTEXT: Logo compositing pipeline build, 2026-03-28

[2026-03-28] DECISION: Logo placement derived from layout sub_type mapping with CLI override | REASONING: Prompts already reserve specific logo zones per layout type ("Reserve clean top-center logo area"). The placement map formalizes what the prompts already do. Per-spec override via --placement handles edge cases. | CONTEXT: Logo compositing pipeline build, 2026-03-28

[2026-03-28] DECISION: Branded images use -logo suffix (B-001-4x5-v1-logo.png) alongside raw files | REASONING: Keeps both raw and branded versions. Raw file enables re-compositing with different placement/variant without re-generating. Post-tracker tracks both via Image File and Logo File columns. | CONTEXT: Logo compositing pipeline build, 2026-03-28

[2026-03-29] DECISION: Keyword data enters vault as references/keyword-bank.md (lookup table) + intelligence/market/thai-seo-landscape.md (analysis) | REASONING: Matches existing pattern — banks in references/, analysis in intelligence/market/. Two-layer approach separates reusable data from strategic interpretation. | CONTEXT: First Ubersuggest import, 8 CSV files, ~70 keywords across 4 tiers

[2026-03-29] DECISION: Blog pipeline Stage 1 now requires keyword-bank read before topic selection | REASONING: Blog-strategist was proposing keywords without search data. Now grounded in real Thai search volume and competition data. | CONTEXT: Ubersuggest keyword research integration

[2026-03-29] DECISION: 4-tier keyword system (Monster/Commercial/Platform/Emerging) with priority queue | REASONING: Tiers map to different content strategies — Monster for pillar articles, Commercial for blog sweet spot, Platform for marketplace content, Emerging for first-mover plays. Priority queue orders by opportunity (commercial intent + low competition + GenLabs relevance). | CONTEXT: Thai AI image keyword landscape analysis

[2026-03-29] DECISION: Blotato MCP connected as social publishing layer — IG @genlabs.th (37512), TikTok @genlabs_th (35464), FB GenLabs (24417, pageId 436505900461518) | REASONING: Closes the last-mile gap between image generation and live social posts. All 13 Blotato tools now permitted. Replaces manual copy-paste publishing. | CONTEXT: Blotato MCP integration session, 2026-03-29

[2026-03-29] DECISION: TikTok isAiGenerated=true is a hard rule for all GenLabs posts | REASONING: GenLabs is an AI image generation platform — being transparent about AI use is on-brand and builds trust. Hiding it would contradict the product message. | CONTEXT: TikTok platform-specific fields configuration, 2026-03-29

[2026-03-29] DECISION: Blotato publishing SOP created as references/sops/blotato-publishing-sop.md — 10-step workflow from image-ready to live post | REASONING: Standardizes the publishing flow across 3 platforms with platform-specific field requirements, TikTok defaults, scheduling time calculations, and status tracking back to post-tracker. | CONTEXT: Blotato MCP integration session, 2026-03-29

[2026-03-29] DECISION: Post-tracker uses structured Notes tags for caption/hashtags/URL tracking instead of adding new columns | REASONING: Table is already 14 columns wide. Adding 3 more makes markdown unreadable. Structured tags (caption:done hashtags:8 blotato:id url:link) keep the table manageable while maintaining traceability. | CONTEXT: Post-tracker publishing column design, 2026-03-29

[2026-03-29] DECISION: R2 public URL is the primary media URL for Blotato posts; GitHub raw URL is the fallback | REASONING: R2 is already built into generate_image.py and produces permanent public URLs. GitHub raw URLs work but depend on the repo being public or the URL pattern not changing. | CONTEXT: Blotato media URL strategy, 2026-03-29

[2026-03-29] DECISION: Posting frequency set to 5 posts per day per platform (IG, FB, TikTok) = 15 posts/day, 450/month | REASONING: Sway wants aggressive daily presence across all channels. At this pace Batch 01 (60 posts) covers ~4 days — batch production must scale massively. | CONTEXT: Publishing cadence decision, 2026-03-29

[2026-03-29] DECISION: Feature-to-content distribution pipeline built — 1 new skill (feature-distribution-director) + 1 SOP + 1 tracker + 1 cross-repo snapshot | REASONING: FEATURES.md in the product repo has 21+ features that never get systematically turned into blogs, keywords, or social posts. Pipeline follows seasonal-campaign-director pattern: read source, produce structured directive, feed existing downstream chains. | CONTEXT: Feature distribution pipeline build, 2026-03-29

[2026-03-29] DECISION: Cross-repo bridge uses intelligence/product/features-snapshot.md (vault-local copy) instead of git submodules or symlinks | REASONING: Simple, manual-trigger sync avoids git complexity. Sway controls what enters the distribution pipeline. Snapshot note mirrors FEATURES.md "Recent Updates" + full registry with distribution status. | CONTEXT: Feature distribution pipeline architecture, 2026-03-29

[2026-03-29] DECISION: Prompt Master called 3x per feature distribution (blog prompt, social prompt, image prompt) | REASONING: Channel-optimized prompts encode feature context so downstream skills do not need to re-read FEATURES.md. PM-1 seeds blog-strategist, PM-2 seeds hook-writer + caption-writer, PM-3 seeds image-prompt-architect. | CONTEXT: Feature distribution pipeline — prompt-master integration, 2026-03-29

[2026-03-29] DECISION: Vault protocol Step 9 added — checks FEATURES.md for changes at session start | REASONING: Piggybacks on existing session-start protocol. No hooks, no cron. git log on product repo compared against features-snapshot last-synced date. Lightweight detection. | CONTEXT: Feature distribution pipeline — change detection, 2026-03-29

[2026-03-29] DECISION: Video is mandatory for ALL social media posts — no plain image uploads to any platform | REASONING: SOP mandated this but workflows didn't implement it. Video (10s fal.ai xai/grok-imagine-video) gets algorithmic boost on all platforms. All workflows now include generate_video.py step. | CONTEXT: Workflow audit against blotato-publishing-sop.md, 2026-03-29

[2026-03-29] DECISION: YouTube Shorts added as 4th social channel — accountId 31634, reuses 9:16 video from TikTok pipeline | REASONING: Same 9:16 video already generated for TikTok can be reused — zero extra generation cost. YouTube is untapped distribution channel. youtube-publisher created + YouTube added to cross-platform-publisher, founder-publisher, single-platform-publisher, seasonal-campaign-publisher. | CONTEXT: Sway directive to add YouTube Shorts, 2026-03-29

[2026-03-29] DECISION: YouTube containsSyntheticMedia=true is a hard rule matching TikTok isAiGenerated=true | REASONING: GenLabs is an AI platform — transparency about AI-generated content is on-brand across all channels. Both fields are HARD RULES in the SOP. | CONTEXT: YouTube platform field configuration, 2026-03-29

[2026-03-29] DECISION: All social media copywriting must be explicitly Thai-first in every workflow instruction | REASONING: Audit found gaps in cross-platform-publisher, founder-publisher, single-platform-publisher where hooks and captions had no Thai-first directive, risking English-default output. Fixed across all social workflows. | CONTEXT: Thai language enforcement audit, 2026-03-29

[2026-03-29] DECISION: TikTok title must be a dedicated SEO-optimized Thai title written by copywriter, not a reused hook | REASONING: TikTok search discovery is keyword-driven. A proper SEO title performs better than repurposing the hook line. Applies to tiktok-publisher, cross-platform-publisher, founder-publisher, single-platform-publisher, seasonal-campaign-publisher. | CONTEXT: TikTok platform field optimization, 2026-03-29

[2026-03-29] DECISION: FB link field is conditional — include for conversion CTA posts only, skip for engagement posts | REASONING: Creates A/B analysis opportunity. Tag in post-tracker whether link was included to measure impact on reach vs conversions. | CONTEXT: Facebook Blotato field optimization, 2026-03-29

[2026-03-29] DECISION: cross-platform-publisher uses dual visual pipelines — 4:5 (IG+FB) and 9:16 (TikTok+YouTube) in parallel | REASONING: Platform-native ratios outperform cropped alternatives. Two generations is acceptable since visual quality directly impacts engagement. | CONTEXT: cross-platform-publisher ratio architecture, 2026-03-29

[2026-03-29] DECISION: Delete Batch 01 (60 specs, 10 generated images, all tracker data) and shift to weekly-planner weekly content planning at 35 posts/week | REASONING: Pre-specced batches created overhead without flexibility; weekly planning via weekly-planner adapts to seasonal events and feeds directly into cross-platform-publisher/carousel-publisher execution | CONTEXT: 55/60 specs still draft, only 5 had images, none published. Airtable records also cleared.

[2026-03-29] DECISION: No founder posts — all 35 weekly slots go to brand selling-point content | REASONING: Every post must push GenLabs value — benefits, resize, 10 baht/image, speed, output volume. Founder content dilutes sales message at this stage | CONTEXT: Selling points: Benefits, Resize/Multi-platform, Price, Speed, Output Volume, Before/After, Category Demo

[2026-03-29] DECISION: Add carousel-publisher carousel workflow — 7 carousel posts per week mixed with 28 video posts | REASONING: Carousels get higher IG engagement and naturally fit formats like Style Gallery, Platform Resize, Step-by-Step. Blotato supports IG/TikTok/FB carousels via mediaUrls array | CONTEXT: Carousel = 3-6 static images, no video. Published to 3 channels (IG, TikTok, FB), not YouTube.

[2026-03-29] DECISION: TikTok autoAddMusic=true on all video posts | REASONING: Zero-effort, algorithm-friendly. TikTok auto-selects trending music. | CONTEXT: Added to cross-platform-publisher TikTok Blotato call

[2026-03-29] DECISION: Airtable must always sync with vault content — review gate before Blotato | REASONING: Sway reviews in Airtable before anything publishes. Vault and Airtable must never drift apart. | CONTEXT: Posts table (tblJmoiokkAtTwSOW) is the review dashboard. Status flow: planned → approved → generating → scheduled → live

[2026-03-29] DECISION: Mock testimonials allowed using avatar-based quotes; confirmed stats only (11,000+ images, 574+ creators, directional language for everything else) | REASONING: No real customer testimonials yet. Directional language avoids unverified claims while keeping proof formats usable. | CONTEXT: Formats #9 Testimonial, #10 Review Wall, #13 Case Study use mock quotes. Stat Card #11 uses confirmed numbers only.

[2026-03-29] DECISION: Type field added to Airtable Posts — image-video (10s from still via Kie.AI), carousel (static slides), video (actual filmed, future) | REASONING: Need to distinguish generated video content from real video content as the platform evolves | CONTEXT: First production run showed "video" was ambiguous

[2026-03-29] DECISION: All media URLs stored in Airtable — Image 4:5 URL, Image 9:16 URL, Video 4:5 URL, Video 9:16 URL, Slide URLs | REASONING: Sway needs to see generated assets directly in Airtable review dashboard, not hunt through local files | CONTEXT: First 10 posts had no URLs in Airtable

[2026-03-29] DECISION: Per-platform captions stored in Airtable — Caption FB, Caption IG, Caption TikTok, Caption YouTube as separate fields | REASONING: Each platform has different format requirements; separate fields enable per-platform review and editing | CONTEXT: Captions were lost in agent memory during first production run

[2026-03-29] DECISION: TikTok Title and YouTube Title as dedicated Airtable fields | REASONING: Titles are SEO-optimized and separate from captions; need independent review | CONTEXT: cross-platform-publisher workflow requires platform-specific titles

[2026-03-29] DECISION: Hashtags field in Airtable for quick review | REASONING: Sway flagged missing hashtags in Airtable during first production review | CONTEXT: Hashtags were embedded in captions but not separately visible

[2026-03-29] DECISION: Video prompt is Sway's exact words — never modify | REASONING: Sway's prompt is the approved video direction: subtle soft motion, clean/modern/professional, loopable, no graphic/text changes, no strong animations | CONTEXT: Previous Prompt Master version was too specific; Sway's version is the production standard

[2026-03-29] DECISION: Image-first verification gate — images must be approved before video generation | REASONING: Video generation costs Kie.AI credits and takes 5-10 min per video; generating videos from bad images wastes both | CONTEXT: First production run generated images and videos back-to-back with no review checkpoint

[2026-03-29] DECISION: --category flag required for weekly plan post IDs (W14-XX format) | REASONING: W14-XX post IDs don't have category prefixes (B/S/F/A/H/T), so scripts fall back to "general" folder; explicit --category ensures correct categorization | CONTEXT: All 10 first-run outputs went to outputs/.../general/ instead of category folders

[2026-03-30] DECISION: Carousel = ONE idea broken into 4-5 supporting points — not 4-5 independent posts | REASONING: Carousels built as independent posts look incoherent and kill swipe-through rate; a single arc rewards completion and builds narrative momentum | CONTEXT: Added carousel content architecture rule to carousel-publisher workflow and all 5 connected skills (format-architect, image-prompt-architect, creative-director, social-hook-writer, social-caption-writer)

[2026-03-30] DECISION: Slide 1 of every carousel = main banner — must work as a standalone post if someone stops swiping | REASONING: Most viewers stop at slide 1; if slide 1 only teases and doesn't deliver, the carousel fails as a feed post even before swipe behavior matters | CONTEXT: Encoded in carousel-publisher CAROUSEL CONTENT ARCHITECTURE RULE, image-prompt-architect Carousel Slide Mode, creative-director Carousel Visual Direction, social-hook-writer Carousel Hooks section

[2026-03-30] DECISION: generate_image.py --slide N flag controls carousel slide numbering and Airtable routing — slide 1 sets Image Preview (banner), all slides skip Image URL fields, Slide URLs written as batch after all slides complete | REASONING: Parallel generation creates race conditions on Airtable field writes; batch write after all slides guarantees complete URL set; slide-numbered filenames (W14-07-s01-4x5-v1.png) make slide order unambiguous | CONTEXT: scripts/generate_image.py updated with --slide flag; carousel-publisher Step 6 updated with batch Airtable MCP call to fldMHlDqQg72tK2Tq

[2026-03-30] DECISION: Carousel visual system runs creative-director ONCE — shared palette, typography, material, layout grid locked across all slides; only subject/content varies per slide | REASONING: Visual inconsistency across slides breaks the sequence into what looks like N separate posts; one shared system is what makes it a campaign | CONTEXT: carousel-publisher Step 5 updated; creative-director Carousel Visual Direction section added; image-prompt-architect visual continuity rule added as MANDATORY

[2026-03-30] DECISION: SOP-only requirements are not enforced — all mandatory requirements must also appear in CLAUDE.md QA Gates or workflow files | REASONING: S17 audit found 11 requirements that existed in SOPs but were skipped under batch pressure because there was no gate in the execution flow | CONTEXT: Pipeline gap remediation (S20) — 11 fixes implemented across CLAUDE.md, prompt-vocabulary.md, image-prompt-architect SKILL.md

[2026-03-30] DECISION: English text blocking added to all 4 negative prompt stacks (warm dark, warm light, cool dark, cool light) | REASONING: Previous negative prompts blocked broken Thai glyphs but not English text substitution — AI was generating English headlines when Thai rendering failed | CONTEXT: references/prompt-vocabulary.md updated; pre-generation QA gate now checks for CRITICAL TEXT RULES block

[2026-03-30] DECISION: CRITICAL TEXT RULES block is mandatory in all image prompts — image-prompt-architect must output this block with completeness check | REASONING: Writers were skipping the Thai text specification under batch pressure, leading to English text appearing in generated images | CONTEXT: image-prompt-architect SKILL.md updated with mandatory template and completeness enforcement rule

[2026-03-30] DECISION: Daily Operating Rhythm system — "Good Morning" triggers daily-briefing skill, "Good Night" triggers daily-wrapup skill via daily-rhythm.js UserPromptSubmit hook | REASONING: Sway was starting sessions without context and ending without documentation — automated rhythm forces consistency without manual skill invocation | CONTEXT: daily-rhythm.js + daily-briefing + daily-wrapup skills + daily-rhythm.md rule + CLAUDE.md Daily Operating Rhythm section

[2026-04-02] DECISION: Changed default image ratio from 4:5 to 3:4 and video engine from fal.ai xai/grok-imagine-video to fal.ai xai/grok-imagine-video | REASONING: Better platform fit for 3:4 portrait format; Grok Imagine provides native 3:4 support without silent ratio remapping that kling-3.0 required | CONTEXT: Forward-only change — existing generated assets retain original ratios/engine

[2026-05-07] DECISION: Expand GenLabs positioning from product-led visuals to product and service-business campaign graphics | REASONING: GenLabs now serves any business that needs one-click graphics, including services beyond the website examples: clinics, dental, restaurants, spas, wellness, fitness, real estate, education, hospitality, home/auto services, events, pet, and professional/local services. Service-market messaging should focus on bookings, inquiries, reservations, walk-ins, leads, trust, and local visibility while keeping product sellers as a core wedge. | CONTEXT: Service-market brain update across brand, strategy, copy, offers, references, and skills
[2026-05-01] DECISION: GenLabs Brain cleanup will use `.agents/` as the Hermes-facing canonical source and keep `.claude/` as a compatibility layer during migration. | REASONING: The project had duplicate skill trees, stale `.Codex` references, workflow count drift, and imported skills with non-GenLabs assumptions; Hermes needs one clear source of truth before autonomous execution. | CONTEXT: Hermes readiness cleanup created six primary workflows, machine-readable registries, approval boundaries, quarantine tracking, and a performance learning schema before moving the project into Hermes.

[2026-05-01] DECISION: Hermes/Fah will use `xGujju/GenLabs_Brain` on branch `master` as the canonical GenLabs repo; `xGujju/GenLabs_Repo` is legacy and should not be used as the default GenLabs source of truth. | REASONING: Sway confirmed the new repo already contains the full GenLabs brain, marketing, and sales-team operating context, so the correct move is to restart from that repo instead of continuing to build around the old Hermes-codebase mirror. | CONTEXT: Local canonical path is `/root/GenLabs_Brain`; remote is `https://github.com/xGujju/GenLabs_Brain.git`; only branch `master` should be used unless Sway explicitly changes this later.

[2026-05-01] DECISION: Fah profile memory and runtime context were refreshed to prevent legacy GenLabs_Repo / old Obsidian assumptions from leaking into GenLabs Brain. | REASONING: Sway explicitly requested an unlearn/relearn reset after the repo cutover. The old profile carried stale carousel, old vault, old Marketing OS, and old repo assumptions that conflict with GenLabs Brain. | CONTEXT: Profile memory was rewritten around `/root/GenLabs_Brain`, `AGENTS.md`, `.agents/` registries/workflows, approval gates, Thai QA, brand QA, and supervised external-action boundaries. Profile Obsidian override now points to `/root/GenLabs_Brain`.
