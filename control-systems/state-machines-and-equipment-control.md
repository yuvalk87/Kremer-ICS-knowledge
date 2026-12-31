# State Machines and Equipment Control

- **Area:** control systems
- **Scope:** State-based control of equipment and small equipment groups (motors, valves, pumps, skids, machines, unit operations) in process and discrete automation. Supports specification, programming and review; it does not replace equipment manuals, site procedures, hazard analysis, applicable law or the responsible engineer's judgment, and does not describe how to defeat a safeguard.
- **Standard or source edition:** ISA-88 series per ISA catalogue, including ISA-88.00.01-2010 (Part 1) and ISA-TR88.00.02-2022 (machine and unit states); IEC 61131-3:2025 (edition 4), including sequential function chart (SFC) elements. Both paid: title, edition and scope verified against official catalogues only; no clause-level requirement is claimed, and the licensed text governs conformance.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for design principles and catalogue-level standard scope; medium for specific state names, transitions or timeouts, which belong in the project specification.
- **Reviewer:** Kremer ICS Academy

## Summary

State-based control gives equipment one explicit answer to "what is it doing now, and what may happen next?" Instead of scattered run bits, permissives and timers that can combine in untested ways, equipment is in exactly one named state, leaves it only through defined transitions, and exposes state, command source and faults separately. The value is not the diagram: abnormal behaviour — failed start, incomplete stop, command in the wrong state, restart after power loss — is designed in advance, not discovered at commissioning or during an upset.

## Key concepts

### Command, state, mode and feedback are four different things

- **Command** is a request: start, stop, reset, hold, abort. It can be accepted, rejected or deferred; issuing it does not mean the equipment complied.
- **State** is the current condition determined by logic and feedback, for example idle, starting, running or faulted. State is reported, not requested.
- **Mode** (command source) decides who may command and under which rules: operator, program/sequence, external system, maintenance, hand/local, out of service. Manufacturer objects make this explicit; Rockwell Automation's Process Motor (PMTR) instruction documents selectable command sources (Operator, Program, External, Override, Maintenance, Out of Service, Hand) separately from run feedback, ready status and faulted status.
- **Feedback** is field evidence: run contact, position switches, current, speed, pressure. It proves the device responded; the output command alone proves nothing.

*Engineering interpretation:* displaying the command as if it were the state ("Start pressed, therefore Running") hides exactly the failures the state machine exists to expose. Show commanded and actual separately, and let state be earned by feedback.

### An illustrative state set

Illustrative pattern, not a standard model or requirement. Adapt names to platform/site convention and use them consistently.

| State | Meaning | Typical exits |
| --- | --- | --- |
| Idle / Stopped | At rest, no fault latched, ready to start if permissives are met | Start to Starting; maintenance selection to Maintenance |
| Starting | Start issued, waiting for run feedback and process conditions | Feedback proven to Running; timeout or trip to Faulted; stop to Stopping |
| Running | Feedback proven, equipment doing its duty | Stop to Stopping; trip or feedback loss to Faulted (or Stopping, by design) |
| Stopping | Stop issued, waiting for feedback to clear and motion/process to settle | Feedback cleared to Idle; timeout to Faulted |
| Faulted | Defined abnormal condition latched; needs diagnosis and reset | Reset, once cause is clear, to Idle — never directly to Running |
| Maintenance / Out of service | Removed from normal command, under maintenance or unavailable | Return to service to Idle, through site procedure |

Transitional states (Starting, Stopping) are real states with timeouts and exits, not instantaneous edges. Faulted and Maintenance are not flavours of Idle: each blocks starting for a different reason and needs a deliberate exit. Where a platform or batch/machine model already defines states, use those instead of a parallel set (see ISA-88 below).

### Transitions: conditions, guards, defined result

Every transition should fit one table row: from-state, trigger (command, feedback, timer, interlock, sequence request), guard conditions (permissives, mode, no active fault), entry/exit actions, and to-state. If the row cannot be written, the transition is not yet designed.

- **Permissives** guard entry: conditions that must be true before starting. **Interlocks** act during operation: conditions that stop the equipment and prevent restart while active. PMTR separates permissive, interlock and I/O-fault monitoring in the same way. Keep the roles distinct, because bypass, alarm and restart treatment differ; governing any bypass is management of change, covered in [`management-of-change-and-bypasses.md`](management-of-change-and-bypasses.md).
- **Invalid commands** need a defined, visible answer: start in Faulted, reset while running, mode change mid-transition — rejected or queued by rule. Silent ignoring produces repeated commands and workarounds.
- **Simultaneous triggers** need documented priority, protective actions before production requests. Safety functions belong to the functional-safety design, not the equipment state machine; see [`../standards/iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md).

### Timeouts turn waiting into diagnosis

Every transitional state waits for something physical, and physical things fail. A timeout converts an indefinite wait into a named fault with a first-out cause: fail to start, fail to stop, valve not reaching position, step not completing. PMTR implements this pattern, monitoring run feedback against configured fail-to-start and fail-to-stop times and alarming on each.

*Engineering interpretation:* set timeouts from real equipment behaviour — acceleration, valve travel, drain or pressure-decay time — with margin for legitimate variation, not from a copied default. Too short creates nuisance faults operators reset without reading; too long reports "Starting" while the process is already in trouble. Record which condition timed out and the feedback values at the time; "fault" alone is not diagnosable at 03:00.

### Abnormal transitions and recovery

- **Feedback disagreement:** commanded running with no feedback, feedback with no command, both position switches made, feedback lost while running. Each needs a state, an alarm and a restart rule.
- **Interlock trip while running:** define Faulted (latched, reset required) versus Stopping/Idle, and whether restart on clearing is automatic or manual. *Interpretation:* automatic restart after a trip should be the exception hazard analysis explicitly justifies, not the default.
- **Power, controller or communication loss and restoration:** define the state on restoration for every item — typically Idle/Faulted awaiting a deliberate start, outputs in their designed de-energised condition — and test it. Resuming Running because a retentive bit survived is a design defect.
- **Mode change and maintenance return:** define which states allow a mode change, what happens to a running sequence when maintenance takes command, and which checks gate return to Idle.
- **Reset discipline:** reset clears a latched fault only when its cause is clear, and reset alone never starts equipment.

### HMI indication

From the faceplate, without opening logic, the operator should answer: what state is it in, why is it not in the state I want, and who may command it now? That means state text driven by the state value (not the command), active mode/command source, first-out fault text, permissive/interlock status with the blocking condition named, and transition-in-progress indication where a wait is normal. Colour and symbol conventions belong to the site HMI philosophy ([`../hmi-scada/isa-101-hmi-design.md`](../hmi-scada/isa-101-hmi-design.md)); fault and timeout events enter the alarm system under normal rationalisation rules, not as status spam ([`../hmi-scada/alarm-management.md`](../hmi-scada/alarm-management.md)).

## Relation to ISA-88 and IEC 61131-3 SFC

- **ISA-88.** The ISA catalogue lists ISA-88.00.01-2010 as establishing reference models and terminology for batch control and procedure-oriented manufacturing, and ISA-TR88.00.02-2022, *Machine and Unit States: An Implementation Example of ISA-88.00.01*, as establishing machine and unit state models. Batch phases and machine/unit models therefore define states, commands and abnormal behaviour (hold, stop, abort, restart) above a single motor or valve. Map equipment states to phase or unit states explicitly instead of running two vocabularies. Manufacturer libraries implement the model — Siemens documents a mode and state manager based on ISA-TR88.00.02-2022 — but a library's presence does not prove the application uses it correctly. See [`../standards/isa-88-batch-control.md`](../standards/isa-88-batch-control.md).
- **IEC 61131-3 SFC.** The IEC catalogue describes IEC 61131-3:2025 as specifying structured text (ST), ladder diagram (LD) and function block diagram (FBD), with SFC elements for structuring the internal organisation of programs and function blocks. SFC is thus one notation for state/sequence logic — steps, transitions and actions made graphical — alongside an explicit state variable in ST or interlock logic in LD. Choose by who must read and safely change it; apply the same transition table, timeout and abnormal-path design in any notation. See [`../standards/iec-61131-3-plc-programming-and-iec-61499.md`](../standards/iec-61131-3-plc-programming-and-iec-61499.md).

## Practical guidance

1. **Write the state/transition table before code**, including abnormal and invalid-command rows. Review it with operations and maintenance, who know how the equipment fails and is recovered.
2. **One owner per equipment item.** One function block, object or routine owns the state; sequences and faceplates send commands and read state, never write outputs or state directly.
3. **Prove state with feedback** where it exists. Where none exists, state that in the specification and accept the diagnostic limit of a commanded-only state.
4. **Name the blocking reason.** "Not ready" is not information; expose which permissive, interlock, fault or mode blocks the requested transition.
5. **Test every row:** normal cycle, each timeout, trip while running, invalid commands, mode changes, communication and power restoration — at FAT/SAT, where abnormal paths are cheap to prove.
6. **Log transitions** with time, command source and first-out fault, turning "it stopped again" into reliability and incident evidence.

## Common mistakes

- A run bit and a fault bit instead of a state, allowing combinations nobody designed or tested.
- Starting/Stopping treated as instantaneous, so slow feedback looks like a fault — or a real failure waits forever with no timeout.
- Reset wired to start, or automatic restart after trip or restoration by default rather than justified design.
- Maintenance/out-of-service as a comment or forced value instead of a state with controlled entry, visible status and defined return.
- Separate state vocabularies in equipment logic, sequence and HMI, so operations, maintenance and engineering cannot describe the same condition.

## Limits and open questions

- This is a design-pattern summary, not a standard state model. Where ISA-88, a machine-state model, a platform library or a site standard applies, that definition governs; conformance must be checked against its licensed text, verified here at catalogue level only.
- Timeout values, restart policy, mode-change rules and alarm treatment are equipment-, process- and site-specific; no universal values are given, deliberately.
- Safety instrumented functions, machinery safety and stored-energy isolation are outside this entry; an equipment state machine is never a substitute for them.

## Sources

- ISA, *ISA-88 Standards and Technical Reports Bundle* (catalogue: ISA-88.00.01-2010; ISA-TR88.00.02-2022), accessed 2026-12-31. https://www.isa.org/standard/isa-88-standards-and-technical-reports-bundle
- IEC, *IEC 61131-3:2025 — Programmable controllers, Part 3: Programming languages* (edition 4 catalogue), accessed 2026-12-31. https://webstore.iec.ch/en/publication/68533
- Rockwell Automation, *Process Motor (PMTR)* documentation, Studio 5000 Logix Designer, accessed 2026-12-31. https://www.rockwellautomation.com/en-no/docs/studio-5000-logix-designer/39-00/contents-ditamap/instruction-set/plantpax-instructions/pmtr.html
- Siemens, *SIMATIC OMAC PackML V2022 Mode & State Management (LPMLV2022)*, document 109821198, accessed 2026-12-31. https://support.industry.siemens.com/cs/document/109821198/simatic-omac-packml-v2022-mode-state-management-and-machine-data-interface-(lpmlv2022)?lc=en-ww
