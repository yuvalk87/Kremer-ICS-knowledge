# ISA-88 / IEC 61512 — Batch Control Models, Recipes and States

- **Area:** standards
- **Scope:** Batch and procedure-oriented manufacturing in the process industries — specialty chemicals, pharmaceuticals, food and beverage, consumer products and similar operations where the same equipment must make different products repeatably. This entry is an orientation and design guide; it does not replace the purchased standard text, a validated recipe, or site operating procedures.
- **Standard or source edition:** ISA-88 series as listed by ISA: ISA-88.00.01-2010 (Part 1, models and terminology), ISA-88.00.02-2001 (Part 2, data structures and guidelines for languages), ISA-88.00.03-2003 (Part 3, general and site recipe models and representation), ISA-88.00.04-2006 (Part 4, batch production records), plus ISA-TR88.00.02-2022 (machine and unit states) and ISA-TR88.95.01-2008 (using ISA-88 and ISA-95 together). The IEC counterpart is IEC 61512; IEC lists IEC 61512-1:2026, edition 2, replacing the 1997 first edition. ISA and IEC editions are not automatically identical — cite the exact document and year in a specification.
- **Last reviewed:** 2026-12-31
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

ISA-88 (often called S88) solves one structural problem: in batch production, product knowledge changes faster than equipment. If recipe steps are hard-coded into equipment logic, every product change becomes a software change, with retesting and revalidation to match. ISA-88 therefore separates three things that must be designed together but changed independently: the physical model (what equipment exists), the procedural model (what ordered steps equipment can execute), and the recipe model (what a specific product requires). Its central principle is separation between recipe and equipment procedural elements, so a new recipe need not rewrite equipment procedures. It is not a software product or safety standard.

## Key concepts

### Physical model

The physical model structures the plant as a hierarchy: enterprise, site, area, process cell, unit, equipment module, and control module. A process cell groups equipment needed to make a batch; a unit carries out major processing activities, typically holding one batch at a time; an equipment module groups control modules for a minor activity; a control module is the lowest level, such as a sensor, valve or motor. The 2010 ISA revision made the hierarchy more flexible: a process cell may contain equipment or control modules directly alongside its units (for shared equipment), and a unit may contain control modules directly. The IEC 2026 second edition of Part 1 revises the model further, including generic and recipe-aware equipment modules and removal of the lower levels of the role-based equipment model; check which model a project or vendor platform implements before mapping tags to it.

### Procedural model

Procedural control is ordered in four levels: procedure, unit procedure, operation, and phase. A procedure is the strategy for making a batch in a process cell; a unit procedure is the part executed in one unit; an operation is a major processing activity within a unit procedure; a phase is the smallest procedural element that can accomplish a process-oriented task, such as charging, heating, agitating, transferring or cleaning-in-place steps. Phases are where recipes meet equipment: a recipe calls phases with parameters and equipment logic executes them. Good phases are reusable, expose a small parameter set, and behave predictably under hold, restart and abort.

### Recipe types and recipe content

ISA-88 distinguishes four recipe types, moving from equipment-independent product knowledge to an executable instance:

| Recipe type | Question it answers | Equipment dependence |
| --- | --- | --- |
| General recipe | How is this product made, in principle, anywhere? | Independent of site and equipment |
| Site recipe | How is it made at this site, with local materials and constraints? | Site-specific, still equipment-class oriented |
| Master recipe | How is it made on this process cell / equipment train? | Bound to a class or specific set of equipment |
| Control recipe | How is this one batch being made now, with actual quantities and equipment? | Instance for a single batch execution |

A recipe typically contains a header (identification, version, status, approvals), a formula (materials, quantities and process parameters), equipment requirements, the procedure, and other information such as safety, quality or regulatory notes. Version and approval status are part of the recipe: an unapproved or superseded master recipe must not execute as current.

### States and commands

Procedural elements and equipment move through states, driven by commands and by completion or fault conditions. The commonly implemented state set includes idle, running, complete, holding / held, restarting, stopping / stopped, aborting / aborted, and pausing / paused, with exact names and transitions defined by the standard edition, technical report or platform in use. ISA-TR88.00.02-2022, the machine-and-unit-states implementation example known as PackML in discrete and packaging equipment, defines its own state model; do not confuse its states with ISA-88 phase states. Every phase and unit needs defined hold, stop, abort and restart behaviour, and operators must be trained on the differences before an abnormal situation.

### Control activity model and batch records

ISA-88 also describes control activities — recipe management, production planning and scheduling, production information management, process management, unit supervision and process control — which helps assign responsibilities between ERP/MES, batch management and basic control. Part 4 addresses the batch production record: the structured evidence of what actually happened — materials and lots consumed, equipment used, parameters and events, operator actions, deviations and results. Execution without a trustworthy record solves only half the problem, especially when regulated.

## Practical guidance

1. **Design equipment phases for reuse first.** Inventory the processing tasks (charge, heat, cool, mix, transfer, sample, clean) across current and plausible future products. A phase that only works for one recipe is usually an operation in disguise.
2. **Keep recipe logic out of basic control.** Basic control and interlocks protect equipment and execute phases; the recipe sequences phases and supplies parameters. Safety interlocks must remain effective regardless of recipe state.
3. **Define the parameter contract.** For each phase, document parameters, ranges, units, defaults, who may change them, and what happens on out-of-range or missing values. Validate parameters before starting, not mid-batch.
4. **Specify states explicitly in the functional specification.** Require a state/transition table per phase and unit, including hold/restart/abort behaviour, behaviour on power or communication loss, and manual intervention rules.
5. **Manage recipes under change control.** Master recipes need versioning, approval, effective dates and audit trail. Control recipes must record the master version and every deviation from it.
6. **Plan the record with the process.** Decide during design which events, values and operator entries form the batch production record, their time resolution and retention. Retrofitting traceability after commissioning is expensive and often impossible for data never captured.
7. **Align with ISA-95 deliberately** (see ISA-TR88.95.01) for order, consumption and results exchange with Level 3/4 systems.

## Common mistakes

- **Calling any sequencer "ISA-88 compliant."** Compliance claims need a part, edition and model mapping; a step sequencer with recipe screens may still hard-code product logic in equipment code.
- **Phases that are too large or too small.** Monolithic phases cannot be reused; trivial phases push sequencing complexity into every recipe.
- **Hold, stop and abort treated as synonyms.** They have different process consequences, restart paths and product-quality implications.
- **Recipe parameters without ranges or units**, so a value valid in kilograms is entered where tonnes were assumed.
- **Manual operations outside the model.** If operators routinely open valves by hand mid-batch, the procedure, record and training must say so — otherwise the executed process and the documented process diverge.
- **Confusing ISA-88 with a safety or validation standard.** It structures batch control; hazard analysis, functional safety and GMP validation remain separate obligations.

## Limits and open questions

- This entry paraphrases models at orientation level. Conformance criteria, detailed data structures and state definitions must be read in the cited edition.
- The ISA series (Part 1: 2010) and IEC 61512-1:2026 now differ in edition and in parts of the model. Projects spanning vendors or regions must state which text governs and map terminology where they differ.
- ISA-88 concepts are widely borrowed for continuous and discrete operations, but borrowing the vocabulary does not make a continuous process a batch process; procedural automation for continuous operations is addressed by other work, such as ISA-106.

## Sources

- International Society of Automation (ISA), *ISA-88 Standards and Technical Reports Bundle — Batch Control Series*, accessed 2026-12-23, https://www.isa.org/standard/isa-88-standards-and-technical-reports-bundle
- International Electrotechnical Commission (IEC), *IEC 61512-1:2026 — Batch control, Part 1: Models and terminology*, 2026, https://webstore.iec.ch/en/publication/75287
- ISA, *ISA Members Develop Key Standards That Advance the Industrial Automation Industry* (ISA-88 history and scope), accessed 2026-12-23, https://www.isa.org/web/acom/article/isa-members-develop-key-standards-advance-industrial-automation-industry
