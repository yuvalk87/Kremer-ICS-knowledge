---
name: plan-control-system-migration
description: Plan a PLC, DCS or SCADA migration or conversion, including inventory, logic mapping, equivalence testing, FAT/SAT and cutover with rollback. Use when replacing an obsolete control system, converting between vendors, or scoping such a project. Do not use to auto-translate safety logic without a functional-safety process.
---

# Plan a control-system migration

- **Area:** skills
- **Scope:** Plan a PLC, DCS or SCADA migration or conversion, including inventory, logic mapping, equivalence testing, FAT/SAT and cutover with rollback.
- **Last reviewed:** 2026-12-31
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Produce a migration plan that treats the old system as the specification. The risk in migration is rarely the new hardware; it is undocumented logic, hidden interlocks, timing behavior and operator habits that nobody wrote down. This skill structures discovery, mapping, proof of equivalence and cutover so surprises surface in testing, not at 3 a.m. after startup.

## When not to use this skill

- Safety instrumented logic is being converted. That work follows the functional-safety lifecycle with independent verification; escalate and plan it separately.
- The request is to generate converted code directly from old code with no inventory or testing plan. Refuse that shortcut; offer this plan first.
- The old system documentation and program cannot be accessed at all. A plan can still be scoped, but discovery becomes the first phase and estimates must say so.

## Inputs to request

Mandatory:

- Source and target systems: vendor, platform, approximate age, and what is being replaced (controllers, I/O, HMI/SCADA, historian, network).
- Scale: approximate I/O count, number of controllers, loops, sequences, and operator stations.
- Available documentation: program backups, cause-and-effect charts, loop drawings, network drawings, alarm database, and how current they are.
- Constraints: shutdown window length, whether parallel running is possible, production criticality.

Desirable: known undocumented modifications, obsolete components driving the migration, spare-parts situation, cybersecurity requirements for the new system, training needs, lifecycle notices already received for source or target components.

Anonymize: no site name, no real tag database, no program files with plant logic in external AI tools. Work from counts, structures and sanitized samples.

## Workflow

1. **Inventory before design.** List controllers, I/O by type, networks, workstations, software versions, licenses, and every interface to other systems. Inventory the software model too (see [`iec-61131-3-plc-programming-and-iec-61499.md`](../../standards/iec-61131-3-plc-programming-and-iec-61499.md)): languages in use per function — including instruction list and vendor extensions, which are migration debt — POU/library structure, task priorities and cycle-time budgets, and every operating mode and state with its restart behaviour. Mark what is undocumented. The inventory defines the project; estimates before inventory are guesses and must be labeled as such.
2. **Verify lifecycle against the manufacturer.** For source and target families, read the relevant family entry and [`comparing-control-system-families.md`](../../control-systems/comparing-control-system-families.md), then verify every component's lifecycle state, announced dates and named successor against the manufacturer's official source at planning time. Family entries age; a lifecycle claim copied from memory or a brochure is not evidence. Record per component: state, dates, successor, source and verification date. Components that cannot be verified stay marked unverified and drive a spares or last-time-buy question, not an assumption. If the target family is not yet chosen, run [`compare-control-system-families`](../compare-control-system-families/SKILL.md) first; this skill scopes the move, it does not pick the destination.
3. **Capture behavior, not just code.** Extract the functional specification from the old system: control narratives, interlock and permissive logic, sequences, alarm settings, HMI behavior operators depend on. Interview operators and maintenance; their workarounds are requirements in disguise.
4. **Map, then convert.** Build a mapping table: old block/function -> target equivalent -> differences in behavior (timing, scan, failure modes, math). AI can draft mappings and translations, but every row needs engineer review, and differences need explicit decisions, not silent acceptance.
5. **Design the target to current standards.** Tagging per ISA 5.1, HMI per ISA 101, alarms rationalized per ISA 18.2, network zones and conduits per IEC 62443, topology and redundancy matched to process grace time per [`control-network-topologies-and-redundancy.md`](../../industrial-communications/control-network-topologies-and-redundancy.md), and supervisory/control separation per [`supervisory-and-control-networks.md`](../../control-systems/supervisory-and-control-networks.md); review the target architecture with [`review-control-network-architecture`](../review-control-network-architecture/SKILL.md) before design freeze. Migration is often a practical moment to fix accumulated disorder; decide deliberately what is replicated as-is and what is improved, because improvement expands testing scope.
6. **Prove equivalence.** Define tests that demonstrate the new system behaves like the old where it must: simulation-based logic tests, cause-and-effect verification, loop checks, alarm tests, failure-mode tests (sensor fail, communication loss, restart). Use [`review-fat-sat-plan`](../review-fat-sat-plan/SKILL.md) for test-plan quality.
7. **Plan cutover and rollback.** Sequence the switchover inside the shutdown window with time estimates, staffing, spares, and a defined rollback trigger: the point at which the team reverts to the old system, decided before emotions and sunk cost take over.
8. **Plan the afterlife.** Backups of the new system from day one, documentation as-built, training, spare parts, patching and account management, and decommissioning of the old system including removal of forgotten network connections.

## Output format

```text
Migration plan: <source -> target, scope summary>
Inventory summary: <counts, interfaces, undocumented areas>
Lifecycle verification: <per-component state, successor, manufacturer source and date, unverified items>
Behavior capture: <documents and interviews needed>
Mapping approach: <table structure, review process, known behavior differences>
Standards decisions: <replicate as-is vs improve, per area>
Equivalence testing: <test types, coverage target, FAT/SAT split>
Cutover plan: <sequence, window fit, rollback trigger>
Risks and mitigations: <top risks with owners>
Open questions and missing inputs
Estimate basis: <what the estimate rests on, what would change it>
```

## Common failure modes this skill must catch

- Treating conversion as translation: code compiles, behavior differs.
- Undocumented interlocks and bypasses discovered during commissioning.
- HMI rebuilt as a copy of the old screens, preserving every bad habit, or redesigned without operator input, destroying muscle memory.
- Alarm database copied wholesale, importing years of nuisance alarms.
- No rollback plan because "we will make it work", inside a fixed shutdown window.
- Old system left connected after cutover as an unmanaged back door.
- Mode handling copied without re-entry design: blocks disabled by a scheduler keep frozen state and fight the real process after a stop or restart.
- Lifecycle assumed from memory: source spares end, or the target generation is itself superseded, discovered after contract signature.
- Legacy instruction-list or vendor-extension code discovered late, with no rewrite-and-retest budget (instruction list is not in the IEC 61131-3:2025 language suite).

## Worked example

Input: obsolete PLC platform on one production line, about 800 I/O, program backup exists but drawings are 10 years old, one 72-hour shutdown window, no parallel running.

Expected output summary: inventory phase flags drawings as unreliable, so field verification of I/O and interlocks is scheduled before design freeze; behavior capture includes operator interviews; mapping table with engineer review per function block type; HMI rebuilt to ISA 101 with operator review, alarms rationalized instead of copied; equivalence tests in simulation before FAT; cutover sequenced with a rollback trigger at hour 48 if loop checks are below an agreed completion threshold.

## Quality checks

- [ ] Inventory and documentation gaps stated before any estimate
- [ ] Behavior capture covers interlocks, sequences, alarms and operator practice
- [ ] Every mapping difference has an explicit decision path
- [ ] Equivalence testing defined before cutover planning
- [ ] Rollback trigger defined in advance, with owner
- [ ] Lifecycle of source and target components verified against manufacturer sources, unverified items marked
- [ ] Safety logic excluded and escalated, not converted by this plan

## Safety boundaries and escalation

- Never present AI-translated logic as verified. Translation drafts; engineers verify; tests prove.
- Interlocks and protective functions found during discovery are documented and escalated, never silently dropped because the new platform lacks an equivalent.
- Cutover timing and production risk belong to site management and the responsible engineer.

## References

- [`control-system-migration-with-ai.md`](../../ai-for-engineers/control-system-migration-with-ai.md): mapping logic, translating blocks and equivalence testing with AI assistance
- [`ai-workflow-for-control-engineers.md`](../../ai-for-engineers/ai-workflow-for-control-engineers.md): where AI helps and where engineer responsibility remains
- [`fat-sat-checklist.md`](../../templates/fat-sat-checklist.md): acceptance testing structure for the new system
- [`iec-62443.md`](../../standards/iec-62443.md): designing the target network in zones and conduits
- [`iec-61131-3-plc-programming-and-iec-61499.md`](../../standards/iec-61131-3-plc-programming-and-iec-61499.md): POUs, languages by edition, safety restrictions, operating modes and IEC 61499
- [`comparing-control-system-families.md`](../../control-systems/comparing-control-system-families.md): neutral family evaluation method, lifecycle and migration cost drivers
- [`compare-control-system-families/SKILL.md`](../compare-control-system-families/SKILL.md): run before this skill when the target family is not yet chosen
- [`dcs-plc-scada-architectures-compared.md`](../../control-systems/dcs-plc-scada-architectures-compared.md): architecture layers and hybrid-plant migration paths
- [`control-network-topologies-and-redundancy.md`](../../industrial-communications/control-network-topologies-and-redundancy.md): target network topology, redundancy and recovery time
- [`review-control-network-architecture/SKILL.md`](../review-control-network-architecture/SKILL.md): reviewing the target network design before freeze
- Family entries in [`control-systems/`](../../control-systems/README.md) (Siemens, Rockwell, Honeywell, Yokogawa, Emerson, ABB, Schneider, PC-based): architecture, generations and migration paths per family, each to be re-verified against the manufacturer
