---
name: write-control-narrative
description: Write or review a control narrative or functional design description for a process unit, covering modes, sequences, interlocks, alarms and failure behavior. Use when specifying new control logic, documenting existing logic, or preparing a basis for FAT. Do not use as a substitute for hazard analysis or safety requirements specification.
---

# Write a control narrative

- **Area:** skills
- **Scope:** Write or review a control narrative or functional design description for a process unit, covering modes, sequences, interlocks, alarms and failure behavior.
- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Produce a control narrative an integrator can implement and a tester can test, without guessing. A good narrative describes behavior in every mode and every failure, not only the happy path. If two engineers reading it would build different logic, it is not finished.

## When not to use this skill

- The document is a safety requirements specification for a SIS. That follows IEC 61511 with its own verification; escalate.
- Process design itself is undecided (equipment, operating envelope unknown). A narrative cannot fix an undefined process; list the decisions needed instead.
- The request is to document logic by inventing what the existing system "probably does". Document from evidence, or mark unknowns.

## Inputs to request

Mandatory:

- Process description: equipment, streams, operating envelope, and the purpose of the unit.
- P&ID or equipment list with generic tags, instruments and final elements.
- Required modes and sequences: startup, normal operation, shutdown, cleaning or product change if applicable.
- Interlocks, permissives and protective actions, or the cause-and-effect chart if it exists.
- Alarm list or alarm philosophy for the unit.

Desirable: existing narrative or logic exports to document as-built behavior, batch recipe structure if ISA 88 applies, HMI requirements, interfaces to other units or systems, applicable site standards.

Anonymize tags and unit names before external AI use.

## Workflow

1. **Structure by equipment and function.** One section per equipment item or control function, each with: purpose, instruments, modes, control logic, interlocks and permissives, alarms, failure behavior, HMI indications and controls.
2. **Define modes precisely.** For each mode state entry conditions, exit conditions, what the operator can and cannot do, and what happens on mode change mid-sequence. "Auto" and "manual" without definitions are findings, not content.
3. **Write sequences as steps with transitions.** Each step: action, completion condition, timeout and what happens on timeout, hold and abort behavior. A sequence without timeout and abort behavior is unfinished.
4. **State interlocks as cause and effect.** Condition, action, reset behavior (automatic or manual), bypass rules and who may bypass. Cross-check against the cause-and-effect chart; contradictions are flagged, never silently resolved.
5. **Cover failure behavior explicitly.** Sensor failure and bad quality, final element failure, communication loss, controller restart, power loss and recovery. For each: what the logic does, what the operator sees, what state the process goes to.
6. **Specify alarms with actions.** Setpoint basis, priority basis, operator action. Alarms copied from a list without actions go back for rationalization; see [`rationalize-alarms`](../rationalize-alarms/SKILL.md).
7. **Make it testable.** Every statement of behavior should be verifiable at FAT. Flag statements like "smooth control" or "as required" and replace them with measurable behavior or an open question.
8. **Close with interfaces and open questions.** Signals to and from other systems, data to historian, and a numbered list of undecided items with owners. Open questions are deliverables, not defects, as long as they are visible.

## Output format

```text
Control narrative: <unit, revision, date, status: draft for review>
1. Scope and references
2. Equipment and instruments summary
3. Modes of operation (entry/exit, operator authority)
4. Control functions (per function: purpose, logic, tuning basis, failure behavior)
5. Sequences (steps, transitions, timeouts, hold/abort)
6. Interlocks and permissives (cause, effect, reset, bypass rules)
7. Alarms (setpoint basis, priority basis, operator action)
8. HMI requirements (screens, indications, controls)
9. Interfaces and data recording
10. Failure behavior summary table
11. Open questions and decisions needed (owner each)
```

## Common failure modes this skill must catch

- Happy-path narratives: startup and normal operation described, shutdown and failures missing.
- Interlocks mentioned in prose but absent from the cause-and-effect chart, or the reverse.
- Sequences with no timeout, hold or abort behavior.
- Bypass rules unstated, so bypassing becomes informal and uncontrolled.
- Alarm setpoints stated without basis or operator action.
- Copy-paste from a similar unit, importing equipment and tags that do not exist here.

## Worked example

Input: P&ID extract for a feed tank with two pumps (duty/standby), level control, high-level interlock stopping feed, request for a narrative draft.

Expected output summary: modes defined (auto duty selection, manual, maintenance isolation); pump start permissives and auto-changeover on failure specified with timers; level control function with sensor-failure behavior (hold last good value is rejected; defined fallback stated); high-level interlock with manual reset and bypass rule requiring authorization and logging; alarms with actions; open questions list includes standby pump auto-start delay value and who approves bypass, each with an owner.

## Quality checks

- [ ] Every mode, sequence step and interlock has entry, exit and failure behavior
- [ ] Narrative and cause-and-effect chart agree, or contradictions are flagged
- [ ] Every behavior statement is testable at FAT
- [ ] Alarms carry setpoint basis and operator action
- [ ] Open questions are numbered with owners, not buried in prose
- [ ] No invented equipment, tags or process values

## Safety boundaries and escalation

- A control narrative is not a hazard analysis and does not set safety integrity requirements. Protective functions identified while writing are escalated to the functional-safety process.
- Bypass rules in a narrative must match site bypass management; the narrative does not create bypass authority.
- Draft status stays until the responsible engineer and operations review it.

## References

- [`isa-5-1-instrumentation-symbols.md`](../../standards/isa-5-1-instrumentation-symbols.md): tagging and symbols used consistently in the narrative
- [`isa-88-batch-control.md`](../../standards/isa-88-batch-control.md): procedural model when sequences are batch recipes
- [`management-of-change-and-bypasses.md`](../../control-systems/management-of-change-and-bypasses.md): bypass authorization, logging and expiry
- [`fat-sat-checklist.md`](../../templates/fat-sat-checklist.md): testing the behavior the narrative specifies
