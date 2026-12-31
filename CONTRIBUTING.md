# Contributing

Thank you for helping build a reliable knowledge base for control systems, OT and industrial cybersecurity.

## Before you contribute

1. Search the repository first. Improve an existing entry instead of creating a duplicate.
2. Use the templates in [`templates/`](templates/).
3. Cite primary or authoritative sources whenever a claim depends on a standard, product, incident or statistic.
4. Separate verified facts, professional interpretation and field experience.
5. State the scope: industry, system type, standard edition and conditions where the guidance applies.
6. Add a review date and confidence level.

## Safety and confidentiality

Never submit:

- Confidential information from an employer, customer or site
- Real network diagrams, IP addresses, hostnames, credentials or asset lists
- Vulnerability details that would help attack a real system
- Instructions for bypassing safety systems or security controls
- Copyrighted text from standards, vendor manuals or paid training

General defensive knowledge, public case studies and anonymized lessons are welcome.

## Writing style

- Be practical. Explain what an engineer should do, check or decide.
- Prefer short sections, tables and checklists over long essays.
- Define abbreviations on first use.
- Write in English only. All repository content, including the glossary, is English.
- Do not present AI-generated text as reviewed knowledge. A human contributor is responsible for every claim.

## Contributing an Agent Skill

Skills live in [`skills/`](skills/), one folder per skill with a `SKILL.md` file. Copy the template from [`templates/skill/SKILL.md`](templates/skill/SKILL.md).

A skill is accepted only if it is a real engineering tool:

- Precise trigger: when to use it and when not to
- Mandatory and desirable inputs, with a stop-and-ask rule for missing critical data
- Workflow with decision points and practical acceptance criteria
- Fixed output format with evidence, uncertainty, risks and owned follow-up actions
- Common failure modes the skill must catch
- At least one worked example with anonymized data
- Sharp safety and confidentiality boundaries, with stop and escalation conditions

Generic advice lists are rejected. Test the skill on a realistic example and describe the test in the pull request.

## Pull requests

A pull request should explain:

- What knowledge was added or changed
- Which sources support it
- Who reviewed it
- Whether any part is field experience rather than a verified requirement

Maintainers may request stronger sources, narrower claims or removal of sensitive detail before merging. The review rules, double control and removal process are defined in [`MAINTENANCE.md`](MAINTENANCE.md); `python3 scripts/check_quality.py` must pass before pushing.
