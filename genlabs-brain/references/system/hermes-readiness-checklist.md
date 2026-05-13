---
tags: [system, Hermes, checklist]
status: active
last-updated: 2026-05-01
---

# Hermes Readiness Checklist

## Canonical Paths

- [x] `AGENTS.md` identifies `.agents/` as canonical.
- [x] Old Codex-path references removed from top-level runtime docs.
- [x] `.claude/` documented as compatibility layer.
- [x] `.agents/workflows/` created.
- [x] `.agents/registry/` created.

## Registries

- [x] Skill registry created at `references/system/skill-registry.md`.
- [x] Machine skill registry created at `.agents/registry/skills.yml`.
- [x] Workflow registry created at `references/system/workflow-registry.md`.
- [x] Machine workflow registry created at `.agents/registry/workflows.yml`.
- [x] Integration registry created at `references/system/integration-registry.md`.
- [x] Machine integration registry created at `.agents/registry/integrations.yml`.

## Workflows

- [x] Six primary workflows created.
- [x] Legacy workflows mapped as modes/aliases.
- [x] Public output workflows require Thai QA and brand QA.
- [x] Publishing and outbound workflows require approval gates.

## Skill Cleanup

- [x] Active skill surface defined.
- [x] Support skills hidden behind operator groups.
- [x] Imported or contaminated skills marked adapt/quarantine.
- [x] Duplicate merge candidates recorded.
- [ ] Individual active `SKILL.md` files normalized to the full standard.
- [ ] Quarantined skills rewritten or archived after 30-day review.

## Integrations and Safety

- [x] External systems documented.
- [x] Approval boundaries documented.
- [x] Mass outbound marked A5 restricted.
- [x] Dry-run requirement documented.
- [ ] Connector credentials verified in Hermes runtime.

## Performance Learning

- [x] Content performance schema created.
- [x] Winning copy table updated.
- [x] Skill scorecard updated.
- [x] `learning-and-governance-engine` references the schema.
- [ ] First real published content record scored.

## Pilot Tests

- [x] Read-only routing dry run documented.
- [x] Draft-only content planning dry run documented.
- [x] Analytics learning dry run documented.
- [x] Dry-run notes written to `references/system/hermes-pilot-dry-run.md`.
- [ ] Live connector dry run completed in Hermes.
- [ ] First supervised publish completed.
- [ ] First supervised reply completed.

## Day-One Readiness

Hermes is ready for supervised day-one use when:

- [x] Canonical files are present.
- [x] Workflow and skill routing are clear.
- [x] Approval boundaries are explicit.
- [x] Quarantine list prevents contaminated automation from being used.
- [ ] Hermes runtime can read `.agents/registry/*.yml`.
- [ ] Sway approves the first supervised pilot.
