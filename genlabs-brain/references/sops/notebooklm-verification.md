---
tags: [sop]
date: 2026-03-28
---

# SOP: NotebookLM Verification Gate

Use the GenLabs Brain notebook as an independent QA layer before any deliverable ships. NotebookLM cross-checks outputs against the source strategy documents — catching brand drift, audience mismatch, and Thai language issues that generation skills might miss.

## Setup

- **Notebook:** GenLabs Brain
- **ID:** `9945ea21-196a-4e91-881b-9503bd7620bb`
- **Sources:** GenLabs Brain source files — brand strategy, positioning, value prop, voice/tone, messaging architecture, messaging pillars, audience files, service-market playbook, Thai cultural notes, visual identity, color system, imagery direction, brand do/dont, layout system, brand visual taxonomy, infographic taxonomy, JSON prompt schema, prompt vocabulary, offer structure, Thai language governance
- **Language default:** English (internal). Use `--language th` for customer-facing artifact generation.

---

## When to Verify

| Deliverable type | Verify BEFORE | Required? |
|---|---|---|
| Image prompt (JSON) | Running `generate_image.py` | Yes — every prompt |
| Blog post draft | Publishing or scheduling | Yes |
| Social caption | Scheduling in Blotato | Recommended |
| Campaign brief | Generating a batch | Yes |
| Website copy | Publishing to genlabs.in.th | Yes |
| Email copy | Sending | Recommended |
| Ad copy | Launching ad | Yes |

---

## Verification Workflow

### Step 1 — Set notebook context

```bash
notebooklm use 9945ea21-196a-4e91-881b-9503bd7620bb
```

### Step 2 — Run the verification query

Use one of the standard verification prompts below, pasting the deliverable content where indicated.

### Step 3 — Read the verdict

NotebookLM returns a verification result grounded in the source documents. Look for:
- **PASS indicators:** "consistent with," "aligns with," "matches"
- **FAIL indicators:** "contradicts," "not found in sources," "does not match," "deviates from"

### Step 4 — Act on the result

- **PASS** → proceed to next pipeline step
- **FAIL** → fix the flagged issues, then re-verify
- **Log** the result in the appropriate tracker (see Tracking below)

---

## Standard Verification Prompts

### A. Image Prompt Verification

```bash
notebooklm ask "Verify this image generation prompt against the GenLabs brand system. Check all of the following:

1. COLOR: Does the palette use dark premium background (#0b0f1a range) with warm orange glow (#ff6a00)? Any seasonal palette override?
2. RENDERING: Does it use cinematic 3D vocabulary (Octane, UE5, volumetric lighting, subsurface scattering)?
3. COMPOSITION: Does the layout match a recognized type from the infographic or brand visual taxonomy?
4. NEGATIVE PROMPT: Does it include the standard negative stack from the prompt vocabulary?
5. POSITIONING: Does the image position GenLabs as the SERVICE helping this product or service business — not as the product seller, clinic, restaurant, property brand, educator, spa, local-service provider, or client business?
6. THAI TEXT: Is any on-image Thai text natural (not robotic/translated)? Does it follow the messaging architecture (Pain > Speed > Output > Business Result)?
7. AUDIENCE: Which avatar does this target? Is the message angle appropriate for that avatar?

Return PASS or FAIL for each check, with specific source references for any failures.

PROMPT JSON:
[paste prompt JSON here]"
```

### B. Blog Post Verification

```bash
notebooklm ask "Review this blog post draft against the GenLabs brand strategy. Check:

1. POSITIONING: Does it position GenLabs as a creative production engine (not a design tool, not generic AI)?
2. MESSAGE SEQUENCE: Does it follow Pain > Speed > Output > Business Result?
3. CLAIMS: Are any specific numbers or claims made that are not supported by the source documents? Flag unsupported claims.
4. THAI-ENGLISH BALANCE: Does it maintain Thai-first with English only for standard terms?
5. AVATAR FIT: Which avatar is this targeting? Does it use the right pain points and trigger language for that avatar?
6. TONE: Does it match the approved blog tone (educational, commercially relevant, practical)?
7. CTA: Is the CTA direct, action-oriented, and tied to a clear benefit?

Return PASS or FAIL per check with source references.

BLOG DRAFT:
[paste blog text here]"
```

### C. Social Caption Verification

```bash
notebooklm ask "Review this social media caption against the GenLabs brand voice. Check:

1. VOICE: Punchy, useful, proof-heavy? No AI hype language? No generic SaaS copy?
2. THAI NATURALNESS: Does it read like natural Thai, not translated or robotic?
3. AVATAR: Which avatar does this speak to? Is it using the right trigger language?
4. CTA: Direct, action-oriented, benefit-tied?
5. MESSAGE: Does it follow the Pain > Speed > Output > Business Result arc?

Return PASS or FAIL per check.

CAPTION:
[paste caption here]"
```

### D. Campaign Brief Verification

```bash
notebooklm ask "Verify this campaign brief against the GenLabs brand and audience strategy. Check:

1. AUDIENCE: Is the target avatar correctly identified? Does the brief use avatar-appropriate pain points?
2. POSITIONING: Does every piece frame GenLabs as the solution — not the product seller, client service business, clinic, restaurant, property brand, educator, spa, or local-service provider?
3. SEASONAL: If seasonal, does palette/tone match the seasonal events calendar? (Check for palette overrides.)
4. MESSAGE HIERARCHY: Is there a clear main claim, support points, proof direction, and CTA?
5. VISUAL DIRECTION: Does the visual brief align with the visual identity system (dark premium, cinematic 3D)?
6. CATEGORY: If category-specific, does it use the right product family and subtype — not a stereotypical default?

Return PASS or FAIL per check with source references.

BRIEF:
[paste brief here]"
```

---

## Tracking

### Image prompts
Add verification result to the existing QA flow in [[references/sops/image-generation-workflow]]:
- In `projects/image-generation/registry.md`, the `qa-notes` column captures NLM verification result
- Format: `NLM: PASS` or `NLM: FAIL — [reason]`

### Non-image deliverables
Log in [[intelligence/content-performance/qa-log]]:

```
| Date | Type | ID/Slug | Verdict | Issues | Action |
```

---

## Tips

- For high-stakes deliverables (website copy, ad campaigns), ask NotebookLM for a second pass focused on the specific failure area
- When NotebookLM flags something as "not found in sources," it might mean the source docs need updating — not that the deliverable is wrong. Use judgment.
- Periodically add new approved examples to the notebook as sources — this trains better verification over time

---

## Related notes
- [[references/sops/image-generation-workflow]]
- [[sources/notebooklm-registry]]
- [[intelligence/content-performance/qa-log]]
- [[brand/brand-strategy]]
- [[strategy/visual/visual-identity]]
- [[strategy/audiences/service-market-playbook-thailand]]
