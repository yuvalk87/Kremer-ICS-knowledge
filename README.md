# Kremer ICS Knowledge

**Control systems, OT and industrial cybersecurity knowledge, curated for engineers and AI agents.**

Control at a different standard · Kremer ICS Academy

**Current status:** 105 entries. The repository reached 100 entries on 2026-12-31; a full internal audit the same day removed unverified claims, and one entry (external repositories, which linked to offensive-security collections) was removed entirely rather than kept for the count, leaving 99. A first control-logic wave then added five entries (interlocks, control modes, startup/shutdown/recovery, state machines, motor/pump/drive patterns) under the maintenance policy, and a post-quantum cryptography transition entry followed on 2027-01-02. Counts by area: control systems 27, OT cybersecurity 17, Agent Skills 14, industrial communications 11, standards 8, HMI/SCADA 8, case studies 8, AI for engineers 6, templates 5 and prompts 1. The glossary is maintained separately and is not counted as an entry.

## Why this repository exists

Control and OT engineers repeatedly search for the same standards, templates, failure patterns and practical explanations. Each person asks an AI tool, checks the answer, builds a document, and the knowledge disappears into a private chat or folder.

This repository turns that repeated work into cumulative, reviewed knowledge. An engineer, or an AI agent working for one, can start from structured, source-referenced material instead of starting from zero — and must still verify claims against the cited primary sources before relying on them.

## What belongs here

- Practical explanations of control and OT standards
- Control-system engineering methods and checklists
- Defensive OT cybersecurity guidance
- Industrial communications references
- HMI and SCADA design guidance
- AI workflows for control engineers
- Public case studies with sources
- Reusable templates and prompts
- Agent Skills: packaged workflows AI tools can execute for engineering tasks
- A technical glossary of control and OT terms

## What does not belong here

- Confidential plant, company or customer information
- Network diagrams, addresses, credentials or asset inventories from real sites
- Exploit instructions or material that endangers industrial systems
- Copied copyrighted standards, manuals or training material
- Unverified AI output presented as fact

## Repository map

| Area | Purpose |
| --- | --- |
| [`standards/`](standards/) | IEC, ISA and related standards explained for practice (8) |
| [`control-systems/`](control-systems/) | Loops, instrumentation, safety, lifecycle and migration (27) |
| [`ot-cybersecurity/`](ot-cybersecurity/) | Defensive architecture, access, backup and recovery (16) |
| [`industrial-communications/`](industrial-communications/) | Fieldbus, industrial Ethernet and protocols (11) |
| [`hmi-scada/`](hmi-scada/) | Operator interfaces, alarms and SCADA (8) |
| [`ai-for-engineers/`](ai-for-engineers/) | AI in design, code, testing, migration and operations (6) |
| [`templates/`](templates/) | Reusable engineering documents and checklists (5) |
| [`case-studies/`](case-studies/) | Public incidents and projects, with sources (8) |
| [`prompts/`](prompts/) | Reviewed prompts for engineering work (1) |
| [`skills/`](skills/) | Agent Skills: reusable AI workflows for control and OT engineering tasks (14) |
| [`glossary/`](glossary/) | Technical terms and definitions |

## Quality rule

Every knowledge entry must state its sources, last review date, applicable scope and confidence level. Field experience is welcome, but it must be clearly separated from standards and verified facts.

**Language rule: English only.** All repository content, including the glossary, is written in English.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) before adding material, and [`MAINTENANCE.md`](MAINTENANCE.md) for the review and maintenance policy, including the automated quality check (`python3 scripts/check_quality.py`) that must pass before pushing. AI agents should also read [`AGENTS.md`](AGENTS.md).

## Maintainer

Created and curated by **Yuval Kremer**, electrical, instrumentation and control engineering manager and OT site cyber engineer, as part of **Kremer ICS Academy**.

## License

MIT. See [`LICENSE`](LICENSE).
