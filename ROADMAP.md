# Roadmap

Current state, 2026-12-31: 104 reviewed entries. The repository reached 100 entries that day; a full internal audit then removed unverified claims across the repository, and the external-repositories entry was removed entirely because it linked to offensive-security collections. Quality over count: the milestone does not justify keeping material that is not verified or not suitable. A public announcement is a separate maintainer decision and has not been made.

## Phase 1: Foundation

- [x] Repository structure
- [x] Contribution and quality rules
- [x] AI-agent instructions
- [x] Entry, case-study and checklist templates
- [x] First reviewed standards entries
- [x] English glossary seed (English only)

## Phase 2: Core knowledge

- [x] IEC 62443 practical guide
- [x] ISA 5.1 documentation and tagging guide
- [x] ISA 88 batch control and ISA 95 plant integration guides
- [x] IEC 61511 functional safety guide
- [x] ISA 101 HMI and ISA 18.2 alarm-management guides
- [x] Control-loop dynamics and practical PID checks
- [x] Process-control core set: sensors and measurement, sampling and filtering, PID tuning criteria and derivative action, control valves, advanced regulatory control (cascade/ratio/feedforward/RGA), loop performance and common mistakes
- [x] Backup, restore and recovery guidance for OT
- [x] Industrial communications comparison
- [x] Physical layer and network design: RS-232/RS-485, Ethernet copper and fibre, addressing, managed switches, serial migration
- [x] Stuxnet defensive-lessons case study from public sources
- [x] OT security program priorities: response readiness, defensible architecture, monitoring, secure access, cloud and AI boundaries
- [x] Purdue model, ICS architecture and risk by layer: levels 0-5, IDMZ, AIC priorities, transition risk and conduit rules
- [x] IEC 61131-3 PLC programming (2025 edition), PLCopen safety restrictions and IEC 61499 event-driven function blocks

## Phase 3: Engineering workflows

- [x] AI-assisted control-system design workflow
- [x] AI-assisted code generation and review workflow (specification-first generation, PLCopen rule families, semantic failure-state review)
- [x] Control-system migration workflow with AI
- [x] HMI generation and review workflow (in ISA 101 and AI workflow entries)
- [x] FAT and SAT checklist template
- [x] HMI style guide template (hierarchy, template zones, colour, navigation, faceplates, acceptance testing)
- [x] Alarm performance metrics and audit guide, with alarm philosophy and rationalization template
- [x] Reviewed control-engineering prompts
- [x] Agent Skills library: first 8 skills (loop review, HMI review, alarm rationalization, remote-access assessment, migration planning, FAT/SAT review, incident investigation, control narrative)
- [x] Industrial-communications troubleshooting skill (layered physical/parameters/protocol/application diagnosis)
- [x] Code-review skill (`review-control-code`): specification trace, PLCopen subset, semantic checks, verdict and proving tests
- [x] Family-comparison and control-network-architecture skills
- [x] Obsolescence assessment skill
- [ ] More skills: historian analysis, OT backup/restore audit

## Phase 4: Community

- [ ] Public contribution review process
- [ ] Maintainers for each knowledge area
- [ ] Periodic review of stale entries
- [ ] Searchable published site generated from the repository

## Phase 3.5: Stabilization to 100 entries

- [x] Add the MIT `LICENSE` file referenced by the README
- [x] Normalize entry metadata: area, scope, confidence, reviewer and last review date
- [x] Strengthen single-source OT entries with independent government or standards sources
- [x] Replace signed vendor links and mixed country-site links with stable global manufacturer pages where available
- [x] Sort and expand the glossary for architecture, topology, redundancy and control-system families
- [x] Add 23 gap-closing entries across industrial communications, OT cybersecurity, standards, HMI/SCADA, case studies, AI, templates and skills (100 entries reached 2026-12-31)
- [x] Add an automated pre-push quality check for internal links, English-only content, duplicate IDs, missing paths and required metadata (`scripts/check_quality.py`)
- [x] Full internal audit of all entries against primary sources; unverified claims removed or verified, external-repositories entry removed (99 entries, 2026-12-31)
- [x] Publish review and maintenance policy before any public announcement (`MAINTENANCE.md`)
- [x] First control-logic wave: interlocks/permissives/trips/resets, control modes and bumpless transfer, startup/shutdown/recovery logic, state machines and equipment control, motor/pump/drive control patterns (104 entries, 2026-12-31)
