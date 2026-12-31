# Interlocks, Permissives, Trips and Resets

- **Area:** control systems
- **Scope:** Permissives, interlocks, trips, inhibits, bypasses and resets in process plants, including fail-safe behaviour, latching, first-out, restart and testing. Supports engineering and operations decisions; it does not replace site procedures, hazard analysis, applicable law, the safety requirements specification or the responsible engineer's judgment. It contains no instructions for defeating a safety function.
- **Standard or source edition:** IEC 61511-1:2016 (edition 2.0, consolidated with Amendment 1:2017) and ANSI/ISA-84.91.01-2021, verified against official IEC and ISA catalogues only — title, scope and status, not clause-level text, which was not read. OSHA 29 CFR 1910.119 for covered processes.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the verified regulatory and catalogue statements cited below; medium for the terminology, which varies between sites and vendors and is presented as labelled professional interpretation, not as standard definitions.
- **Reviewer:** Kremer ICS Academy

## Summary

Most arguments about interlocks are arguments about words: one site's "interlock" is another's "trip". The engineering questions are constant — what condition is evaluated, when, what action follows, does it latch, what must happen before restart, and how is that shown to the operator and proven by test? Bypass governance is covered in [Management of Change and Bypasses in Control Systems](management-of-change-and-bypasses.md) and is not repeated here. Where a trip is a safety instrumented function, see [IEC 61511 — Functional Safety](../standards/iec-61511-functional-safety.md).

## Key concepts

### Six terms, separated by behaviour

*Professional interpretation:* common field usage, not quoted from a standard. Define the terms in the site logic standard and cause-and-effect documentation, and judge any function by its specified behaviour, not its name.

| Term | When evaluated | Effect | How it clears |
| --- | --- | --- | --- |
| **Permissive** | Before a start or sequence step | Blocks the start or step while unsatisfied; alone, it does not stop running equipment | Automatically, when satisfied |
| **Interlock** | Continuously, or at a defined transition | Prevents an improper operation, or forces a predetermined state while the condition exists | Typically follows the condition; specify whether it latches |
| **Trip** | Continuously | Forces equipment or a unit to a defined safe state on demand | Latched: cause cleared **and** deliberate reset, then a separate start |
| **Inhibit** | By design, in a defined state | Suppresses a function or alarm not valid in that state, e.g. during a defined start-up phase | Automatically when the state ends; not an operator decision |
| **Bypass / override** | Applied by a person | Deliberately prevents a function from acting, for maintenance, testing or a proven spurious demand | Removed by an authorized person under procedure |
| **Reset** | Operator action after a trip or fault | Clears the latch so restart becomes possible; it does not start anything | Effective only when the cause has cleared |

Three distinctions do most of the work. **Permissive versus interlock:** a start permissive lost during running does nothing unless also specified as a running interlock or trip — a classic source of "the pump kept running", and of nuisance trips from start-only conditions wired as trips. **Inhibit versus bypass:** an inhibit is engineered and self-clearing; a bypass is human-applied and impairs a safeguard. Alarm handling separates similarly: manufacturer documentation distinguishes temporary operator suppression (shelving) from removal from service. **Reset versus start:** reset re-arms, start actuates.

### Fail-safe behaviour and the safe state

*Field guidance:* design so credible failures — loss of power or instrument air, broken wire, failed output, stopped logic solver — drive the final element to its defined safe state, commonly by de-energizing to trip. The safe state is defined per function from hazard analysis; it is not automatically "everything off and closed". Cooling, venting or depressuring may need to fail open or fail running. Check the safe state in every mode, including utility failure, against what the rest of the unit does at the same moment.

### Latching, first-out and sequence of events

*Field guidance:* a trip should latch, so a transient cause cannot erase its own evidence. The operator must then see which condition tripped first (**first-out**), which are still active, and which are consequences of the shutdown; without first-out, a unit trip presents as simultaneous alarms and the cause is guessed. Capture first-out in the logic, hold it until reset, and support it with time-stamped sequence-of-events recording. Alarm systems offer first-out suppression strategies for this problem, but suppression must never hide the initiating cause, and reset must not erase the event record.

### Restart behaviour

*Field guidance, with a manufacturer example:* restart is a sequence — cause cleared, equipment checked, latch reset, permissives satisfied, then a deliberate start. Automatic restart on cause clearance or power restoration should exist only where hazard analysis shows it safe and intended, such as certain standby changeover duties, and be specified as such. Machinery-safety manufacturer documentation illustrates the pattern: the safety relay cannot be reset while the emergency stop is actuated, and after reset a separate start is still required. Reset never starts is the sound default in process logic too.

### Where the function lives

*Professional interpretation:* allocation follows consequence and required integrity, not convenience. A credited safety instrumented function belongs in a safety instrumented system under the IEC 61511 lifecycle; the IEC catalogue describes IEC 61511-1:2016 as giving requirements for the specification, design, installation, operation and maintenance of such a system so it can be entrusted to achieve or maintain a safe state. Equipment-protection interlocks commonly live in the basic process control system. The allocation must be explicit: the same sensor, logic and final element cannot be both the control creating a demand and the independent protection credited against it. For non-SIS safeguards, the ISA catalogue states that ANSI/ISA-84.91.01-2021 establishes a procedure to distinctly identify process safety controls, alarms and interlocks, with periodic inspection, testing, maintenance and documented records.

### Why this is regulated territory

For processes covered by OSHA 29 CFR 1910.119, process safety information must include safety systems such as interlocks; operating procedures must address safety systems and their functions, emergency shutdown, and start-up after an emergency shutdown; and mechanical integrity applies to emergency shutdown systems and controls including sensors, alarms and interlocks. Inspection and testing must follow recognized and generally accepted good engineering practices, at a frequency consistent with manufacturer recommendations and good practice, more often where operating experience requires, each test documented by date, person, equipment identifier, description and results.

The U.S. Chemical Safety Board's final report on the 2004 Formosa Plastics explosion in Illiopolis, Illinois, concluded that an operator overrode a valve safety interlock preventing opening of a pressurized reactor bottom valve, releasing vinyl chloride that ignited and killed five workers; locks securing the interlock could have prevented opening under pressure, and no gauges or warning lights at the lower level showed reactor status. Lessons: make the protected state visible where the action is taken, make override physically and procedurally hard, and design for human error.

## Practical guidance

### Design checklist

*Field guidance:*

1. Specify each function by behaviour: cause, condition, action, safe state, latching or following, reset and start requirements, bypass provision, first-out presentation, test method.
2. Classify every condition as start permissive, running interlock, trip, or a deliberate combination — and show the operator which class is blocking or has acted.
3. Define fail-safe direction per final element from hazard analysis; verify power, air, signal and logic-solver failure.
4. Set trip settings with margin from normal operation and alarm settings, so credited operator response gets a usable alarm first and nuisance trips do not train operators to bypass.
5. Add delays, deadbands or voting only as specified features with a stated purpose.
6. Make bypass and inhibit states visible at the interface and in a register. Govern bypasses per [Management of Change and Bypasses in Control Systems](management-of-change-and-bypasses.md).
7. Protect settings and logic from unauthorized change; access control is part of the safeguard.

### Testing checklist

*Field guidance, within the OSHA documentation duties above:*

1. Test the whole function — sensor, logic, final element, indication, latching, first-out, reset — as completely as the test design allows; logic simulation alone does not prove the valve moves.
2. Prove the negative cases: start blocked with each permissive unsatisfied, reset ineffective while the cause is present, reset alone does not start, restart impossible with an active trip.
3. Prove failure behaviour where practicable: signal failure, power loss and restoration, and the state assumed afterwards.
4. Record date, person, equipment identifier, description and results, including failures and corrective action. Overdue or failed tests on credited safeguards are impairments to manage, not paperwork arrears.
5. After any logic, setpoint or device change, retest affected functions and update cause-and-effect, procedures and training before return to service.

## Common mistakes

- Calling every Boolean condition an "interlock", so nobody can tell what stops running equipment, what only blocks a start, and what latches.
- Reset configured as start, or unspecified automatic restart after power restoration.
- First-out absent, or cleared with the latch, leaving no evidence of the initiating cause.
- Inhibits that never expire because the justifying state is no longer detected.
- Bypasses without indication, register or expiry.
- Testing logic but not the final element, then claiming the function works.
- Crediting an interlock in hazard analysis while maintaining it as ordinary control equipment, with no identification, test interval or records.

## Limits and open questions

- Terminology varies by site and vendor; the table is a convention to adopt or adapt locally, not a universal standard.
- IEC 61511 and ANSI/ISA-84.91.01 are paid standards; only catalogue title, scope and status were verified, and no clause-level requirement is claimed. Work from the licensed text.
- Machinery safeguarding and burner management have their own standards and are out of scope beyond the restart example.
- Integrity, proof-test intervals and bypass limits are site-specific outputs of hazard analysis; no universal numbers are given.

## Sources

- International Electrotechnical Commission (IEC), IEC Webstore catalogue entry, "IEC 61511-1:2016 — Functional safety - Safety instrumented systems for the process industry sector - Part 1" (edition 2.0, consolidated with Amendment 1:2017; scope as quoted). https://webstore.iec.ch/en/publication/24241
- International Society of Automation (ISA), catalogue entry, "ANSI/ISA-84.91.01-2021, Identification and Mechanical Integrity of Process Safety Controls, Alarms, and Interlocks in the Process Industry Sector". https://www.isa.org/standard/isa-84-91-01
- Occupational Safety and Health Administration (OSHA), "1910.119 — Process safety management of highly hazardous chemicals", paragraphs (d)(3)(i)(H), (f)(1) and (j). https://www.osha.gov/node/45918
- U.S. Chemical Safety and Hazard Investigation Board (CSB), "CSB Issues Final Report and Safety Video on Formosa Plastics Explosion in Illinois", 6 March 2007. https://www.csb.gov/csb-issues-final-report-and-safety-video-on-formosa-plastics-explosion-in-illinois-concludes-that-company-and-previous-owner-did-not-adequately-plan-for-consequences-of-human-error/
- Rockwell Automation, *Stop Category 0 via the M100 Electronic Motor Starter with Safe Torque Off Safety Function*, publication SAFETY-AT207A-EN-P, May 2025 (manufacturer example: no reset while emergency stop actuated; separate start after reset). https://literature.rockwellautomation.com/idc/groups/literature/documents/at/safety-at207_-en-p.pdf
- Emerson, *DeltaV Alarm Operations*, product data sheet, September 2023 (first-out multi-alarm suppression; shelving distinguished from removal from service). https://www.emerson.com/documents/automation/product-data-sheet-deltav-alarm-operations-deltav-en-57640.pdf
