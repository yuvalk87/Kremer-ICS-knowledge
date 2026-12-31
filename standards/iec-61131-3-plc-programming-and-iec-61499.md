# IEC 61131-3 PLC Programming, PLCopen Safety and IEC 61499

- **Area:** standards
- **Scope:** How programmable-controller software is structured and chosen: IEC 61131-3 languages and software model, programming restrictions for functional safety (IEC 61508 / PLCopen safety), and IEC 61499 event-driven function blocks for distributed and multi-mode systems. This entry is an orientation for engineers who specify, review or migrate PLC software; it does not replace the purchased standard text, vendor documentation, hazard analysis or the judgment of competent functional-safety personnel, and it contains no instructions for defeating a safety function.
- **Standard or source edition:** IEC 61131-3:2025 (edition 4, published 2025-05-22; edition 3:2013 withdrawn the same day); IEC 61499-1:2012 and IEC 61499-2:2012 (edition 2); IEC 61508 functional-safety series as the parent of sector standards such as IEC 61511 (process, see [`iec-61511-functional-safety.md`](iec-61511-functional-safety.md)) and IEC 62061 (machinery); PLCopen Technical Committee 5 safety specifications.
- **Last reviewed:** 2026-12-31
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

IEC 61131-3 gives PLC software a common vocabulary — program organization units, typed variables, tasks and languages — so that technicians, control engineers and computer scientists can build parts of one program that fit together. It does not make programs portable by itself: vendor extensions, execution details and library differences still decide behaviour. Two extensions of the basic model matter in practice. For safety functions, unrestricted programming freedom is itself a failure source, so IEC 61508 and the PLCopen safety work restrict languages, data types and block structure and separate safety logic from standard logic. For distributed systems and machines with many operating modes, the cyclic scan model strains, and IEC 61499 replaces it with event-driven function blocks whose execution order is designed explicitly instead of implied by scan order.

## Key concepts

### The IEC 61131-3 software model

- **Program organization units (POUs)** are the code containers. A **function** retains no internal state between calls and returns a single result for its inputs (access to external variables, where a tool permits it, must still be reviewed) — scaling and conversion belong here. A **function block (FB)** carries internal state per instance: timers, counters, motor control and PID blocks are written once and instantiated per device, each instance keeping its own data. A **program** is the top-level POU assigned to a task, with access to I/O variables.
- **Interface before code.** Each POU declares its inputs, outputs, in-out parameters and internal variables with fixed data types. The strict typing — elementary types with defined size and arithmetic, plus derived types such as enumerations, subranges, arrays and structures — exists to catch at compile time the errors that otherwise appear when code moves between platforms.
- **Configuration, resource, task.** A configuration represents a programmable-controller system; a resource is an execution machine inside it (for example one CPU); a task defines when programs run — cyclically, periodically or on an event — and at what priority. Global variables, directly represented variables (vendor-defined I/O channels) and access paths complete the model. The program does not touch physical I/O directly; it works through these variables, which is one of the standard's built-in reliability restrictions.

### Languages: choose by reader and by problem

The current edition (2025) specifies three languages — structured text (ST, textual), ladder diagram (LD) and function block diagram (FBD, graphical) — plus sequential function chart (SFC) elements for structuring programs and function blocks. Instruction list (IL), the assembler-like textual language of older editions, was deprecated in the 2013 edition and is not in the 2025 suite; it survives only as legacy code to maintain and migrate.

| Language | Strong at | Weak at |
| --- | --- | --- |
| LD | Discrete logic, interlocks and permits that maintenance must read fast; relay heritage | Calculation, data handling, repetition |
| FBD | Signal flow and block chains: loops, filters, analogue processing | Long sequential logic; diagrams sprawl |
| ST | Arithmetic, scaling, arrays, loops, algorithms, state machines in code | Visual signal tracing during troubleshooting |
| SFC | Step sequences, modes and batch phases with explicit transitions | Loose combinational logic and calculation |

Mixing languages inside one project is normal and intended — SFC for the sequence, LD for interlocks, ST for calculation. The engineering decision is who must read and safely change each part at 03:00, not which language the original programmer preferred.

### Where the model strains: determinism and structure

- **Critical races.** When several POUs share variables or feed back into each other, the result can depend on execution order. Order dependence that is not designed and documented is a latent fault that appears after an unrelated edit.
- **Non-deterministic execution time.** Unbounded loops (`WHILE`, large `FOR`) and data-dependent paths can overrun the task cycle. Bound every loop, budget worst-case execution time, and test at maximum data size.
- **SFC pitfalls.** Jumps out of simultaneous divergences can create unsafe or unreachable states; a sequence that cannot be in the state the process is actually in will fight the operator. Design restart, abort and hold behaviour for every sequence, not only the normal path.
- **Vendor divergence.** Tools implement the standard to different depths and add proprietary extensions (extra FB inputs for execution control, non-standard SFC actions, proprietary libraries). "IEC 61131-3 compliant" on a datasheet does not guarantee that a program moves to another vendor unchanged; PLCopen conformity levels and the IEC 61131-10 XML exchange format narrow, but do not close, this gap.

### Safety programming: restrict freedom on purpose

Functional safety (IEC 61508, applied per sector by IEC 61511, IEC 62061 and others) starts from a simple observation: full-variability languages and free-form structure give the programmer more ways to be wrong. Safety-related application software therefore uses **limited-variability languages** and validated building blocks:

- **Separation.** Safety inputs, logic and outputs are kept distinct from the standard (functional) application. The standard program may read safety information but must not drive safety outputs; safety tasks run with priority so a safety function is not interrupted by functional code.
- **Restricted languages and types.** PLCopen's safety specification, built on IEC 61508/62061, selects LD and FBD for safety application levels because they are easier to test and validate than SFC, IL or ST, and reduces the allowed data types and functions. Safety signals use dedicated types such as `SAFEBOOL`, whose safe value is `FALSE`: de-energised, error and not-ready states all fall to the safe side.
- **Levels of work.** Basic level: interconnect certified safety function blocks. Extended level: build custom blocks, which must be validated/certified before use at basic level. System level: the supplier's domain. Nobody improvises a safety block at basic level.
- **Standard safety FB interface.** PLCopen safety blocks share a recognisable interface — `Activate`, safety inputs (`S_...`), `Reset`, `Ready`, safety outputs, `Error` and `DiagCode` — so behaviour on activation, error and restart is predictable and diagnosable. The certified library covers functions such as emergency stop, mode selection, two-hand control and muting; use the current PLCopen list, not a count remembered from an old paper.
- **Lifecycle measures.** Suitable language subsets, validated blocks, programming guidelines and recognised error-reducing measures across the whole software lifecycle — specification, design, test, change control — are what raise integrity, not any single block. Safety software is engineered and changed like safety hardware (see [`iec-61511-functional-safety.md`](iec-61511-functional-safety.md)).

### IEC 61499: event-driven, distributed function blocks

IEC 61499 addresses two limits of the cyclic model: applications distributed across several devices that must act as one, and controllers whose process has many operating modes and states.

- **Events say when, data say what.** A 61499 function block has event inputs/outputs in addition to data inputs/outputs. The block executes when an event arrives, sampling the data associated with that event; execution order is the event-connection graph the engineer drew, not scan order.
- **Execution control chart (ECC).** A basic FB's behaviour is a state machine: states invoke algorithms (often ST) and emit output events; transitions fire on events and guard conditions. Composite FBs package networks of blocks; service-interface FBs face the outside world (I/O, timers, publish/subscribe and client/server communication).
- **Modes become explicit.** Operating-mode frameworks such as GEMMA (a French guide describing production, stop and fault states — normal production, manual, restart preparation, emergency stop and so on) map naturally onto an ECC. Under the cyclic model the same modes are usually built from scheduler blocks enabling and disabling other blocks, which creates a classic fault: a deactivated block freezes its internal state, and on reactivation the stored state no longer matches the real process, with no standard restart input to reconcile them. If you build modes with enable inputs, design the re-entry behaviour of every block explicitly.
- **Adoption reality.** IEC 61499 tooling and vendor support are narrower than the IEC 61131-3 ecosystem. Choose it where distribution, reconfiguration or mode complexity is the real problem and the toolchain is proven for the project; for a single machine on one controller, IEC 61131-3 remains the simpler, better-supported choice.

## Practical guidance

1. **Specify the software model, not only the hardware.** In tenders and design documents, name the standard edition, languages per function, POU/library structure, task and cycle-time budget, and which vendor extensions are permitted or forbidden.
2. **Design interfaces first.** Every FB gets a typed interface, defined initial/default values, defined behaviour on invalid inputs and on restart, and a test. A block whose restart behaviour is "whatever it remembers" is not finished.
3. **Bound execution.** No unbounded loops; worst-case task time measured, not estimated; shared-variable access ordered and documented.
4. **Plan modes and states before code.** List every operating mode and state (production, manual, maintenance, restart, fault, emergency stop), the allowed transitions, and what each sequence does on abort, hold and re-entry. A mode table reviewed with operations prevents the scheduler-freeze fault.
5. **Keep safety logic separate and restricted.** Certified blocks at basic level, `SAFEBOOL`-style safe-state discipline, safety task priority, and lifecycle change control. Escalate any safety-function design to competent functional-safety personnel.
6. **Treat IL and proprietary extensions as migration debt.** Inventory them during any upgrade; the 2025 edition no longer includes IL, so each IL block needs a rewrite-and-retest plan.
7. **Prove behaviour with tests.** Simulation-based logic tests, sequence transition tests including fault paths, restart tests and cycle-time measurement belong in FAT/SAT, not in commissioning improvisation.

## Common mistakes

- Assuming "IEC 61131-3" means portable: libraries, execution semantics and extensions differ per vendor.
- Writing everything in one language because it is the programmer's favourite, leaving maintenance unable to read interlocks or sequences.
- Mode handling by enabling/disabling blocks without re-entry design, so frozen state fights the real process after a stop.
- Unbounded loops and order-dependent shared variables that pass testing and fail after an unrelated change.
- Safety logic mixed into the standard program, custom safety blocks improvised at application level, or a safe state that depends on a signal being `TRUE`.
- Citing a superseded edition: language suites and deprecations change between editions (IL is the current example), so a specification must name its edition.

## Limits and open questions

- This entry paraphrases concepts at orientation level. Syntax, semantics and compliance rules must be read in the current IEC editions; safety requirements in IEC 61508 and the applicable sector standard, applied by competent personnel.
- Vendor implementation depth changes with firmware and tool versions; verify language and library support for the exact controller and tool version in the project.
- IEC 61499 adoption is evolving (open-source and commercial environments exist); re-check toolchain maturity before committing a long-life plant to it.

## Sources

- International Electrotechnical Commission (IEC), *IEC 61131-3:2025 — Programmable controllers, Part 3: Programming languages* (edition 4). https://webstore.iec.ch/en/publication/68533
- IEC, *IEC 61131-3:2013* (edition 3, withdrawn 2025-05-22), catalogue record. https://webstore.iec.ch/en/publication/4552
- PLCopen Technical Committee 5, *Safety Software* specifications (concepts and function blocks; user examples). https://www.plcopen.org/download_file/view/e0733935-e483-44a0-9f8e-fbfbb10e5bbe/
- F. J. Molina, J. Barbancho, C. León, A. Molina and A. Gómez, "Using Industrial Standards on PLC Programming Learning," *Proceedings of the 15th Mediterranean Conference on Control and Automation*, Athens, 2007 — historical source for the IEC 61131 / 61499 / PLCopen-safety comparison; edition-dependent details superseded as noted above.
