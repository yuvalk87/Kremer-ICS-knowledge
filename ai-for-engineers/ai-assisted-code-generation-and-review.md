# AI-assisted code generation and review for control systems

- **Area:** AI / control systems
- **Scope:** Using generative AI to draft, explain, refactor and review IEC 61131-3 PLC/DCS application code (Structured Text, Ladder Diagram, Function Block Diagram, Sequential Function Chart) and supporting scripts, before FAT. It does not cover AI directly manipulating a live process, safety instrumented system (SIS) application programming outside the IEC 61511 lifecycle, or downloading code to a running controller.
- **Standard or source edition:** IEC 61131-3 (confirm project edition; see the IEC 61131-3 entry in this repository); PLCopen Coding Guidelines v1.0, 20 April 2016; NIST AI Risk Management Framework 1.0 (NIST AI 100-1, 2023) and Generative AI Profile (NIST AI 600-1, July 2024) for AI risk. Vendor manuals for the actual controller and engineering tool always govern implementation details.
- **Last reviewed:** 2026-12-27
- **Confidence:** medium-high for the review method and PLCopen rule families; medium for AI-tool behaviour, which changes quickly and must be re-tested per tool and model version.
- **Reviewer:** Kremer ICS Academy

## Summary

AI can draft a function block in seconds. It cannot know your scan period, retentive behaviour, fail state, or what happens on power recovery unless you specify them, and it will fill every gap with a plausible guess. NIST AI 600-1 names this failure confabulation: confidently stated but erroneous content. In control code the error compiles, looks idiomatic, and only appears at restart, at a boundary value, or when a sensor fails.

The safe pattern is specification first, generation second, independent review third, simulation fourth. Treat AI output exactly as contractor code: no specification, no acceptance; no test derived independently of the code, no proof.

## Key concepts

- **Specification before generation:** inputs, outputs, data types and units, execution task and period, initial/retentive behaviour, cold/warm restart behaviour, fail state on bad quality or communication loss, alarm behaviour, and acceptance tests. Missing items are decisions the model will make silently.
- **Cyclic scan semantics:** PLC code observes sampled values once per scan, not continuous physical transitions. Edge detection, timers, state machines and output assignment must be correct for the actual task period, jitter and I/O update timing of the target controller. Generic code that assumes a period is a defect until that assumption is recorded and verified.
- **PLCopen Coding Guidelines:** a vendor-neutral set of more than 60 rules in v1.0 (2016; public summaries differ between 63 and 64, so this entry does not rely on the exact count), grouped as Naming (N), Comments (C), Coding Practice (CP), Languages (L) and vendor Extensions (E). They are guidance for coding and code review, not a pass/fail certificate and not a design standard: a project must state which rules apply, their severity, and how deviations are approved.
- **Three review layers:** (1) syntactic — does it compile in the target tool and version; (2) style/rule — naming, comments, structure against the project subset of PLCopen rules; (3) semantic — does it model the process correctly in every state, including fault, restart and recovery. AI and static analysers help mainly with layers 1-2. Layer 3 requires an engineer reviewing against the control narrative, cause-and-effect and hazard analysis.
- **Independent expected results:** a test whose expected output was derived from the same prompt or code proves only self-consistency. Expected results must come from the specification, a calculation, or a process model.

## Practical guidance

### 1. Specify, then generate in small units

- Generate one function block, one sequence, or one calculation at a time, against a written interface. Reject monolithic generated programs: they cannot be reviewed or tested unit by unit.
- State the target explicitly: controller family, engineering-tool version, language, task period, and which vendor extensions are allowed or forbidden. Code that uses a library function the target does not have is confabulation, however clean it looks.
- Require the model to list its assumptions and open questions separately from the code. Review the assumption list first; it is where the dangerous guesses live.

### 2. Review against rules that catch real faults

Adopt a project subset of PLCopen rules and enforce it in review and, where the tool supports it, static analysis. High-value starting points, stated here in new words:

- Initialize variables before use, and define behaviour on cold start, warm start and first scan separately; defaults differ between systems.
- Never test floating-point (REAL) values, times or measurements for exact equality to detect a threshold; use a band or hysteresis.
- Write each physical output from exactly one place in the program. Multiple writes make the final value scan-order dependent.
- Avoid physical addresses in application logic; use symbolic names so I/O remapping does not rewrite logic.
- No shadowing of global names by local names; no magic numbers — named constants with units.
- Every conditional branch defines the else case, explicitly, even if the else is "hold and alarm".
- No recursion, no dynamic memory allocation, no pointer arithmetic in application code unless the project standard explicitly permits and reviews it.
- Comments state intention and constraints, not a restatement of the code; commented-out code is deleted, with history kept in version control.

Decision point: if a rule cannot be checked by the available tool, assign it to human review by name. An unchecked rule is not a standard, it is a hope.

### 3. Review the semantics AI gets wrong

Check every generated unit for:

- **State completeness:** every state has entry, exit, timeout, fault and invalid-state behaviour; no state can deadlock waiting for a feedback that a fault has made impossible.
- **Edges and timers:** a held pushbutton is not a one-shot command; edge detectors and timer instances are called every intended scan, in one predictable place, and timer behaviour on restart is defined.
- **Fail states:** bad-quality input, frozen value, communication loss and sensor out-of-range each drive a defined output, not last-value hold by accident.
- **Scaling and units:** raw counts, engineering units, percent and normalized values are never mixed implicitly; integer division, overflow and truncation points are identified.
- **Acting direction and sign:** direct/reverse action, valve fail action and sign conventions are verified against the narrative, not the variable name.
- **Bypasses and forces:** any bypass, override or force path is visible, alarmed, time-bounded where required, and governed by management of change — never a hidden generated convenience.

### 4. Test independently, then simulate

- Write acceptance tests from the specification before or independently of generation: normal, boundary, bad-quality, restart, power recovery, communication loss, and simultaneous/conflicting commands.
- Run logic in simulation or I/O simulation against the control narrative before FAT. Record tool, version, task configuration and test results; "it compiled" is not a test record.
- Ask the AI to attack its own output: deadlock, double-start, wrong fail state, race between tasks. Treat its answers as candidate tests, then verify each against the specification.
- Keep generated code under the same version control, naming, change management and approval as hand-written code, and record AI assistance where project or company policy requires provenance. NIST AI 600-1 treats content provenance, pre-deployment testing and governance as primary considerations for generative AI; in engineering terms: know what was generated, test before deployment, and name the accountable engineer.

## Common mistakes

- Prompting "write a motor control block" with no fail state, feedback timeout, or restart behaviour, then accepting the plausible result.
- Accepting invented library functions, parameters or standard clauses because the formatting looks authoritative.
- Reviewing style while missing semantics: perfect naming, wrong fail state.
- Generating code and tests from the same prompt and calling the passing tests verification.
- Pasting real tag lists, network details, recipes or setpoints into an external AI service. Anonymize first; the data boundary is a security control, not paperwork.
- Letting generated code reach a safety function outside the IEC 61511 lifecycle, or treating AI review as a substitute for independent functional-safety assessment.

## Field experience

Professional interpretation, not a standard requirement: the highest return from AI in control coding is not first-draft generation, it is enumeration — failure states, boundary tests, review checklists and alternative structures — because enumeration is where tired engineers omit cases. Generation saves typing; enumeration saves commissioning days. Budget review time accordingly: AI-generated code deserves more semantic review than code whose author can be questioned, not less.

## Limits and open questions

- This entry does not certify any AI tool, model or generated code for any safety integrity level (SIL) or application.
- Static-analysis coverage of PLCopen rules varies by vendor tool and version; confirm the exact rule list in the tool documentation before relying on it.
- Whether AI-generated code may be used at all, and what provenance records are required, is a company/project policy decision. If policy is silent, escalate rather than assume permission.

## Sources

- PLCopen, *Coding Guidelines*, version 1.0, official release, 20 April 2016. https://www.plcopen.org/download_file/force/ff60e817-eee5-442d-b718-a357a7279c7e/342/
- NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, July 2024. https://doi.org/10.6028/NIST.AI.600-1
- NIST, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, January 2023. https://doi.org/10.6028/NIST.AI.100-1
- Repository entries: [`iec-61131-3-plc-programming-and-iec-61499.md`](../standards/iec-61131-3-plc-programming-and-iec-61499.md), [`ai-workflow-for-control-engineers.md`](ai-workflow-for-control-engineers.md), [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md)
