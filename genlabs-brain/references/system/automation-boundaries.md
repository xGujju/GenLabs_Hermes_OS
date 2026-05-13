---
tags: [system, automation, safety, Hermes]
status: canonical
last-updated: 2026-05-01
---

# Automation Boundaries

These boundaries define what Hermes can do without approval, what requires approval, and what is restricted.

## Autonomous Allowed Actions

Hermes may do these at A0-A2:

- Read vault files, registries, and internal docs.
- Summarize strategy, brand, audience, and current priorities.
- Draft posts, captions, scripts, emails, DMs, ads, product descriptions, pages, and briefs.
- Draft Airtable payloads without writing them.
- Run read-only analytics where credentials and connectors are already configured.
- Update internal docs, registries, scorecards, and decision logs after verification.
- Classify skills/workflows in the quarantine register.

## Human Approval Required

Hermes must ask approval before:

- Publishing to Instagram, TikTok, Facebook, YouTube, LinkedIn, blogs, or any public channel.
- Sending comments, DMs, private messages, WhatsApp, LinkedIn messages, or cold emails.
- Writing Airtable statuses that trigger generation, scheduling, publishing, or external sync.
- Generating final public campaign images or videos.
- Uploading public assets for campaign use.
- Adding/removing NotebookLM sources.
- Running large lead scraping jobs.
- Moving files into archives.

## Restricted Actions

These are A5 and require explicit separate approval:

- Mass DMs.
- Mass cold email.
- Account-wide engagement automation.
- Credential changes.
- Browser automation that sends messages, connects, comments, likes, or posts at scale.
- Destructive deletes.
- Wildcard file moves.
- Removing hooks, registries, workflows, or skills.

## Rate Limit Rules

- Start all new outbound automations in dry-run mode.
- Use low-volume pilots before scaling.
- Keep per-platform limits in the relevant SOP or skill.
- Stop immediately if platform errors, captchas, account warnings, or unusual failures appear.

## Platform Risk Notes

- Social platforms can penalize automated engagement, mass messaging, and low-quality repetitive posting.
- Lead scraping must respect source limits, robots/ToS constraints where applicable, and brand reputation.
- Cold email must comply with sender reputation and unsubscribe requirements.
- Persona-cloning, source-video repurposing, and voice/face generation need rights review before use.

## Emergency Stop

If an automation appears unsafe:

1. Stop external actions immediately.
2. Do not retry automatically.
3. Record the incident in `decisions/log.md` if it changes policy.
4. Update `references/system/quarantine-register.md` if a skill caused the issue.
5. Ask Sway before continuing.

## Dry-Run Requirement

Every new outbound, publishing, or generation automation must support a dry-run or draft-only path before it can become A4 controlled external.

