# Instructions for AI agents

This repository is a curated knowledge base for control systems, OT and industrial cybersecurity.

## When using this repository

1. Read `README.md` and the relevant section index first.
2. Prefer reviewed entries over general model knowledge.
3. Check each entry's sources, review date, scope and confidence level.
4. Do not treat field experience as a standard requirement.
5. If repository material conflicts with a current primary source, flag the conflict instead of silently choosing one.
6. Cite the repository file and the original source when producing engineering work.
7. For recurring engineering tasks, check `skills/` first and follow the matching skill's workflow, output format and safety boundaries.

## When adding or editing material

1. Follow `CONTRIBUTING.md` and use the templates in `templates/`.
2. Never invent a standard clause, product capability, statistic or incident detail.
3. Mark uncertain claims clearly and leave them for human review.
4. Do not add confidential site information, credentials, real network details or exploit instructions.
5. Keep changes focused. Do not rewrite unrelated entries.
6. Update `index.json` when adding a major section or entry.
7. New skills follow `templates/skill/SKILL.md` and the quality bar in `CONTRIBUTING.md`: precise trigger, mandatory inputs, decision points, fixed output format, failure modes, a worked example, and stop/escalation conditions. Generic advice is not a skill.
8. Write in English only. Never add text in any other language, including glossary translations.
9. Follow `MAINTENANCE.md`: what is not verified against a primary source does not enter, and what stops being verifiable is removed. Run `python3 scripts/check_quality.py` before pushing; a failing check blocks the push.

## Engineering safety

Guidance here supports qualified engineers. It does not replace site procedures, hazard analysis, vendor documentation, applicable law or the responsible engineer's judgment.

A smart system without boundaries is a smart risk. AI may propose; only an independent safeguard may stop the process.
