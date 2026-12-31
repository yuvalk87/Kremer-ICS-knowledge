# Startup, Shutdown and Recovery Logic

- **Area:** control systems
- **Scope:** Control logic and automated or operator-guided procedures for startup, normal and emergency shutdown, and restart after power failure, communication loss or a trip. Supports engineering and operations decisions; it does not replace site procedures, hazard analysis, applicable law, vendor documentation or the responsible engineer's judgment.
- **Standard or source edition:** ANSI/ISA-106.00.01-2023, *Procedure Automation for Continuous Process Operations*, verified by title and catalogue description only (see Limits); OSHA 29 CFR 1910.119, paragraphs (f) and (i), for covered processes; UK HSE operating-procedures guidance.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the operating-phase principles taken from OSHA and HSE; medium for the recovery design guidance, which is professional interpretation to be adapted to the process, its hazard analysis and the actual controller platform.
- **Reviewer:** Kremer ICS Academy

## Summary

Steady operation is the easy case. In startup, shutdown and recovery, inventory, energy, equipment state and operator attention are all in transition, and logic written only for normal running fails: a sequence resumes from a step the process has left, or a unit restarts itself before anyone knows why it stopped. Treat each transition as a designed state, with entry conditions, a safe state to fall back to, explicit retained-versus-reinitialized decisions, and confirmation points where human judgment authorizes the next move.

## Key concepts

### Transitions are operating phases, not exceptions

For covered processes, OSHA 1910.119(f)(1)(i) requires written procedures with steps for each operating phase: initial startup, normal and temporary operations, emergency shutdown (including its conditions and assignment of responsibility to qualified operators), emergency operations, normal shutdown, and startup following a turnaround or emergency shutdown, plus operating limits and consequences of deviation. HSE guidance likewise lists start-up and shut-down among the subjects comprehensive procedures should address, warns that many hazards can be realised then — delayed furnace ignition, flammable vapours where oxygen elimination is relied on without effective inert purging, batch reactors restarted after agitator failure — and states that procedures should be ordered and phased so interlinked operations resume or cease safely.

Interpretation: logic should mirror that phase structure. Initial startup and restart after an emergency shutdown differ in process state, unknowns and required checks, so the control system should distinguish them too.

### The safe state is a design decision, per unit and per failure

Interpretation: "safe state" is not automatically "everything off." For some units it is de-energized, isolated and depressured; for others, stopping everything removes cooling, agitation, inerting or circulation the inventory still needs, and the safe state is a holding condition with specific equipment running. It also depends on the failure: loss of power, instrument air or communication, a controller fault and a process trip have different achievable end states. Final elements move to their failure position on loss of motive energy regardless of the logic (see [Control Valves and Final Elements](control-valves-and-final-elements.md)).

Document, per unit and failure: the safe state, how the process gets there, how long it can stay there, and what must be verified before leaving it. Safety instrumented functions belong to the functional safety lifecycle, not basic control logic (see [IEC 61511 Functional Safety](../standards/iec-61511-functional-safety.md)).

### Normal shutdown, emergency shutdown and trip are different paths

A normal shutdown is planned: rates reduced, inventory routed or consumed in order, equipment left in a known condition. An emergency shutdown reaches the safe state under time pressure, accepting upset as the price of stopping escalation. A trip is an automatic protective action; the restart question it leaves — what caused it, and is that cleared — is separate.

Interpretation: design and test all three. Logic with only "run" and "stop" uses the normal path when the emergency path was needed, or makes minor stops so disruptive that operators seek ways around them (see [Management of Change and Bypasses](management-of-change-and-bypasses.md)).

### State retention versus reinitialization

On controller restart every internal value either survives or is reinitialized, by mechanisms that differ by platform. Examples from manufacturer documentation: Siemens states that in S7-1200/S7-1500 systems Retain is variable-granular in optimized-access blocks and block-granular in standard-access blocks, and retained data is saved at switch-off and restored at switch-on. Rockwell Automation documents a prescan/first-scan mechanism in Logix 5000 safety applications, where non-constant safety tags must be initialized before Run mode, e.g. by a first-scan subroutine. Retention is configurable, partial and easy to assume wrongly.

Interpretation: classify state deliberately rather than accepting defaults.

- **Retain:** configuration, tuning, setpoints within approved ranges and totalizers — values whose retained state cannot command motion or energy on its own.
- **Reinitialize:** run commands, sequence steps that assume a process condition, and latched demands — anything that would start equipment, open a valve or advance a step before conditions are re-verified.
- **Retain but re-validate:** recipe or mode selections, bypass and shelving status, accumulated timers — useful information that must be confirmed against the actual process before use.

Retained command state meeting a changed process is the dangerous combination.

### Recovery after power failure or communication loss

On power failure, controllers, I/O, drives and final elements each follow their failure design and recover at different speeds. On communication loss, the controller may run on frozen or substituted inputs while remote outputs hold, drop or go to a configured fault state.

Interpretation: design for staggered, partial restoration, not a clean reboot. Treat inputs as untrusted until quality is good and values plausible and stable; keep outputs in the safe state until deliberately re-enabled; make automatic restart of rotating equipment or energy input after power restoration the exception hazard analysis justifies, not the default. Redundant-controller takeover with synchronized state is a different recovery from a cold restart; test both (see [Controller Redundancy and High Availability](controller-redundancy-and-high-availability.md)).

### Operator confirmation points and partial restart

Interpretation: place confirmation points where the decision depends on what the control system cannot verify — field line-up, mechanical completion, trip cause cleared, area clear — and proceeding wrongly has large consequences. The operator must see the relevant state, have time to judge it, and be able to say no; a button always pressed is decoration.

Partial restart is the companion concept: often only part of a plant restarts, or part restarts while another stays down. Build modular sequences with permissives at module boundaries, so one area can be held, repeated or aborted without forcing the whole unit back to step one. Watch alarm behaviour in transitions, when floods hide the alarm that matters (see [Alarm Management](../hmi-scada/alarm-management.md)).

### Procedure automation as a framework

ANSI/ISA-106.00.01-2023, *Procedure Automation for Continuous Process Operations*, is listed in ISA's official catalogue as a published standard: a structured approach to automating procedures in continuous process industries, mapping procedure requirements to physical assets and implementation modules in a basic process control system, with committee focus including modularization, exception handling and lifecycle management. At that level it frames the decisions above; it does not substitute for them. No clause-level content is claimed (see Limits).

## Practical guidance

1. **List phases and paths:** initial startup, normal/temporary operation, normal and emergency shutdown, restart after turnaround, trip, power failure and communication loss — each with entry conditions, sequence, end state and abort route.
2. **Define the safe state per unit and per failure**, including final-element failure positions and how long the safe state can be held.
3. **Classify every retained value** as retain, reinitialize, or retain-but-re-validate, and verify it against the actual platform configuration, not the intended one.
4. **Make restart deliberate:** cause identified or explicitly accepted, inputs good-quality and stable, operator confirmation before reintroducing energy or feed — unless hazard analysis justifies automatic restart for that equipment.
5. **Design for partial restart:** modular sequences, permissives at module boundaries, and the ability to hold, repeat or abort one module without invalidating the rest.
6. **Gate startup on readiness.** OSHA 1910.119(i) requires a pre-startup safety review for new facilities, and for modified facilities where the modification significantly changes process safety information, confirming e.g. that equipment matches design and procedures are in place and adequate. The CSB's preliminary findings on the 2005 BP Texas City explosion state the raffinate splitter should not have been started up given malfunctions of its level indicator, level alarm and a control valve, and that overfilling the tower during startup caused the accident. Interpretation: known-faulty instrumentation the startup depends on is a stop condition.
7. **Test the transitions, not only steady running:** power loss and restoration, communication loss, controller restart and trip-and-restart, including staggered recovery and retained-state behaviour.
8. **Treat changes to transition logic as changes.** Sequence steps, permissives, retention settings and restart behaviour go through management of change, with procedures and training updated before startup of the affected part.

## Common mistakes

- Designing for the clean start and clean stop, and leaving trip recovery, power restoration and communication loss to improvisation.
- Assuming "safe state" means "everything off" for a unit that needs cooling, agitation or inerting to stay safe.
- Retaining run commands and sequence steps by platform default, so equipment restarts into a process condition nobody has verified.
- Automatic restart after power restoration applied plant-wide because it is convenient for a few loads that genuinely need it.
- Confirmation points that present no information and are always accepted.
- Starting up with known malfunctions in the instrumentation the startup relies on, or with bypass status not re-verified after the shutdown.

## Limits and open questions

- ANSI/ISA-106.00.01-2023 is paid; only title, edition, catalogue description and committee scope were verified in ISA's catalogue. No clause-level requirement is claimed; use the licensed text for its models and requirements.
- OSHA 1910.119 and HSE guidance apply in their own jurisdictions and scopes. The phase structure is widely applicable as engineering practice, but legal duties must come from the law applying to the site.
- Retention, prescan and fault-state behaviour are platform-specific; the examples show mechanisms differ and do not replace the installed system's documentation.
- This entry does not design safety instrumented functions, relief systems or emergency response.

## Sources

- International Society of Automation (ISA), official catalogue, "ISA-106 Series of Standards", listing ANSI/ISA-106.00.01-2023, *Procedure Automation for Continuous Process Operations*, and the ISA106 committee scope. https://www.isa.org/standards/isa-106-series-of-standards
- International Society of Automation (ISA), catalogue entry for ANSI/ISA-106.00.01-2023. https://www.isa.org/standard/isa-106-00-01
- Occupational Safety and Health Administration (OSHA), "1910.119 — Process safety management of highly hazardous chemicals", paragraphs (f) and (i). https://www.osha.gov/node/45918
- UK Health and Safety Executive (HSE), "Operating procedures", Technical Measures Document. https://www.hse.gov.uk/comah/sragtech/techmeasoperatio.htm
- U.S. Chemical Safety and Hazard Investigation Board (CSB), "CSB Issues Preliminary Findings in BP Texas City Refinery Accident". https://www.csb.gov/csb-issues-preliminary-findings-in-bp-texas-city-refinery-accident-investigators-present-data-in-public-meeting/
- Siemens Industry Support, "Difference between standard and optimized block access" (Retain granularity, S7-1200/S7-1500). https://support.industry.siemens.com/cs/document/67655611/difference-between-standard-and-optimized-block-access?lc=en-ww
- Siemens Industry Support, S7-1500 memory-card entry (retained data saved at switch-off, restored at switch-on). https://support.industry.siemens.com/cs/document/107108015/when-downloading-to-the-s7-1500-cpu-why-is-the-message-there-is-insufficient-memory-on-the-memory-card-for-this-amount-of-data-displayed-although-there-is-still-enough-memory-available-?lc=en-ww
- Rockwell Automation, Logix 5000 documentation, "Custom Tag Initialization During Prescan". https://www.rockwellautomation.com/en-us/docs/technical/logix5000/_online/1756-rm015/logix-sis-safety-reference-manual-ditamap/safety-programming-considerations/custom-tag-initialization-during-prescan.html
