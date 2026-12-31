# Agent Skills

Reusable **Agent Skills** for AI tools, built for control-system, OT and industrial cybersecurity engineering.

A skill is a packaged workflow: it tells an AI agent when to act, what inputs to request, which steps to follow, what output to produce, and where the safety boundaries are. Instead of every engineer writing the same prompt from zero, the skill carries the reviewed method.

## How to use these skills

Each skill is a folder containing one `SKILL.md` file with YAML frontmatter (`name` and `description`) followed by instructions. This is the common Agent Skills format, so the same folder can be used in several ways:

- **Skill-aware agents** (tools that discover skills automatically): copy or symlink the skill folder into the tool's skills directory. The agent reads the `description` to decide when the skill applies, then loads the full instructions only when needed.
- **Chat-based AI tools**: open the `SKILL.md`, paste its content as context or system instructions, then provide your inputs.
- **Project instruction files**: reference the skill from your project's agent instructions, for example "for HMI reviews, follow `skills/review-hmi-screen/SKILL.md`".
- **Human engineers**: read the skill as a checklist. Every skill is written to be usable without an AI tool.

Skills reference the knowledge entries in this repository. When a skill links to an entry, load that entry too: the skill is the workflow, the entry is the verified knowledge behind it.

## Folder structure

```text
skills/
  README.md                  this index
  <skill-name>/
    SKILL.md                 required: frontmatter + instructions
    references/              optional: extra material loaded on demand
    scripts/                 optional: helper scripts, reviewed like code
    assets/                  optional: templates the skill fills in
```

Skill names are lowercase with hyphens, verb-first where possible, and describe one task: `review-hmi-screen`, not `hmi-stuff`.

## The skills

| Skill | Use it when | Output |
| --- | --- | --- |
| [`review-control-loop`](review-control-loop/SKILL.md) | A loop oscillates, is sluggish, or needs tuning review | Loop health report with ranked causes and safe next tests |
| [`review-hmi-screen`](review-hmi-screen/SKILL.md) | Reviewing or generating an operator screen | ISA 101 findings list with severity and fixes |
| [`rationalize-alarms`](rationalize-alarms/SKILL.md) | Alarm floods, nuisance alarms, alarm database cleanup | Rationalized alarm table with priorities and actions |
| [`assess-ot-remote-access`](assess-ot-remote-access/SKILL.md) | Vendor or engineer remote access into OT | Gap assessment against IEC 62443 with remediation plan |
| [`plan-control-system-migration`](plan-control-system-migration/SKILL.md) | Replacing or converting a PLC/DCS/SCADA system | Migration plan: inventory, mapping, equivalence tests, cutover |
| [`review-fat-sat-plan`](review-fat-sat-plan/SKILL.md) | Preparing or reviewing FAT/SAT procedures | Test-plan review with coverage gaps and punch-list rules |
| [`investigate-ot-incident`](investigate-ot-incident/SKILL.md) | Suspected OT cyber incident or unexplained system behavior | Defensive incident timeline, containment and recovery record |
| [`write-control-narrative`](write-control-narrative/SKILL.md) | Writing a control philosophy or functional description | Structured control narrative ready for engineering review |
| [`troubleshoot-industrial-communications`](troubleshoot-industrial-communications/SKILL.md) | Devices drop offline, data freezes, serial or Ethernet link intermittent | Layered fault report: physical, parameters, protocol, application, with ranked causes |
| [`review-control-code`](review-control-code/SKILL.md) | Reviewing PLC/DCS code, including AI-generated code, before FAT or download | Findings report with severity, evidence, verdict and proving tests |
| [`build-control-investment-case`](build-control-investment-case/SKILL.md) | Justifying a control-system upgrade or modernization, or challenging a vendor ROI claim | Auditable business case: alternatives, baselined benefits, lifecycle costs, NPV/LCC/payback, sensitivity and conditions |
| [`compare-control-system-families`](compare-control-system-families/SKILL.md) | Choosing between control system families or preparing a migration shortlist | Neutral evidence-based comparison: fit, migration path, lifecycle, local skills, trade-offs, no winner ranking |
| [`review-control-network-architecture`](review-control-network-architecture/SKILL.md) | Designing or auditing control network topology, redundancy and traffic separation | Findings by failure consequence, recovery versus grace time, single points, proof-test plan |

| [`assess-obsolescence`](assess-obsolescence/SKILL.md) | Spares, upgrade timing or lifecycle planning for installed components | Per-component obsolescence register verified against manufacturer lifecycle sources, with risk ratings and options |

## Quality rules

- One skill, one task. If a skill needs two unrelated workflows, split it.
- The `description` must state what the skill does **and** when to use it. Agents trigger on the description.
- Instructions are steps an agent can execute, not essays. Link to knowledge entries for the theory.
- Every skill defines its inputs, output format and quality checks.
- Every skill states its safety boundaries explicitly.
- English only, like the rest of the repository.
- No invented standard clauses, product capabilities or statistics. Mark uncertainty.

## Safety boundaries

These skills support qualified engineers. They do not replace site procedures, hazard analysis, vendor documentation, applicable law or the responsible engineer's judgment.

- Never paste confidential plant information, real network details, credentials or asset lists into an AI tool. Anonymize first: generic tags, no site names, no addresses.
- A skill must never instruct bypassing a safety instrumented function, interlock or security control.
- Defensive content only. No exploit instructions, no attack tooling.
- When data is missing, the agent must ask or mark the gap, never invent values.

A smart system without boundaries is a smart risk. AI may propose; only an independent safeguard may stop the process.

## Contributing a skill

1. Search this folder and the [`prompts/`](../prompts/) section first. Improve an existing skill instead of duplicating it.
2. Copy the template from [`templates/skill/SKILL.md`](../templates/skill/SKILL.md).
3. Ground the workflow in repository entries or primary sources, and link them.
4. Test the skill on a realistic, anonymized example. Note what you tested in the pull request.
5. Follow [`CONTRIBUTING.md`](../CONTRIBUTING.md) for review, sources and confidentiality rules.
