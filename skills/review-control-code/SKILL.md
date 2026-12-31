---
name: review-control-code
description: Review IEC 61131-3 PLC/DCS application code (human-written or AI-generated) against its specification, a project subset of PLCopen Coding Guidelines, and semantic failure-state checks, producing a findings report with severity, evidence and acceptance tests. Use when asked to review, check or approve control code, a function block, a sequence, or AI-generated PLC code before FAT or download. Do not use to approve safety instrumented system code, to download code to a controller, or as a substitute for FAT/SAT.
---

# Review control code

- **Area:** skills
- **Scope:** Review IEC 61131-3 PLC/DCS application code (human-written or AI-generated) against its specification, a project subset of PLCopen Coding Guidelines, and semantic failure-state checks, producing a findings report with severity, evidence and acceptance tests.
- **Last reviewed:** 2026-12-27
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high for the review method; findings on any specific code depend entirely on the specification and target-platform data supplied.

## Purpose

Decide, with evidence, whether a unit of control code does what its specification says in every state that matters — normal, boundary, fault, restart and recovery — and whether it meets the project coding rules. The output is a findings report an engineer can act on and an auditor can trace, not a general opinion about code quality.

## When not to use this skill

- Safety instrumented function (SIF) application code approval: that belongs to the IEC 61511 lifecycle and independent assessment. This skill may list observations, but must label them as not an approval and escalate.
- Downloading, forcing, bypassing or changing code on a running controller. Review is offline, from supplied code and documents.
- Code with no specification and no intended-behaviour statement: stop and request one. Reviewing against guessed intent manufactures confidence.

## Inputs to request

Mandatory. If any is missing, stop and ask; do not review around the gap.

- The code unit under review, complete, with language (ST/LD/FBD/SFC), and its interface: inputs, outputs, data types, units.
- Specification or control narrative for this unit: intended behaviour, operating modes, fail state on bad quality/communication loss, restart behaviour (cold/warm/first scan), alarm behaviour.
- Target platform: controller family, engineering-tool name and version, task name, period and priority, retentive configuration.
- Project coding standard: which PLCopen Coding Guidelines v1.0 rules (or equivalent) apply, severity per rule, and approved deviations. If none exists, state that explicitly and review against the default high-value subset in the workflow, labelled as unadopted guidance.
- I/O and signal list for the unit, anonymized, including sensor ranges and actuator fail actions.

Desirable: cause-and-effect chart extract, existing test records, static-analysis output from the engineering tool, version-control diff if this is a change review, known-defect list.

Anonymize first: generic tags, no site name, no real addresses, network details, recipes or setpoints that reveal production know-how. If inputs arrive un-anonymized for an external AI tool, warn before proceeding.

## Workflow

1. **Confirm reviewability.** Check mandatory inputs. Decision point: specification missing or target platform unknown — stop, list exactly what is needed, and do not issue findings that imply approval.
2. **Trace specification to code.** Build a trace table: each specified behaviour, mode, interlock, alarm and fail state mapped to the code location that implements it. Unmapped specification items and code behaviour with no specification source are both findings.
3. **Syntactic layer.** Confirm the code compiles in the stated tool/version, or record that compilation was not verified. Flag use of library functions, instructions or extensions not confirmed for the target; unverified vendor capability is a finding, never an assumption.
4. **Rule layer.** Check the adopted PLCopen subset, at minimum: initialization before use with defined cold/warm behaviour; no exact-equality tests used to detect a REAL/time/measurement threshold (PLCopen CP8; comparison against exactly 0.0 is the stated exception, and even then it is not a sensor-failure or quality check); each physical output written from one place only; symbolic names instead of physical addresses in logic; no global-name shadowing; no magic numbers; explicit else case on conditionals; no recursion, dynamic allocation or pointer arithmetic unless explicitly permitted; comments state intention; no commented-out code. Record rule ID, location and severity per finding.
5. **Semantic layer.** For each state/mode: entry, exit, timeout, fault and invalid-state behaviour; deadlock paths; edge detection and timer instances called every intended scan in one place; timer and sequence behaviour on restart and power recovery; bad-quality, frozen-value and out-of-range handling driving the specified fail state; scaling, units, integer division, overflow and truncation; acting direction and sign versus narrative; bypass/force paths visible, alarmed and governed by management of change.
6. **Change review, if applicable.** Diff against the previous approved version. Every changed line traces to an approved change request; unrelated changes are findings. Confirm regression tests cover unchanged behaviour that shares state with the change.
7. **Define acceptance tests.** For each critical behaviour and each major finding, write a test: setup, stimulus, expected result derived from the specification (not from the code), and where it runs (simulation, FAT, SAT). A finding without a test that would prove the fix is incomplete.
8. **Verdict.** One of: accept; accept with minor findings (list, owner, due stage); rework and re-review (major findings); reject/stop (critical finding, missing specification, or safety-boundary breach). State what the verdict does not cover.

Acceptance criteria for the review itself: every specification item traced or flagged; every finding has location, evidence and severity; every critical/major finding has a proving test; uncertainty and unverified items are listed, not smoothed over.

Severity guide: critical — wrong fail state, defeated interlock/alarm, undefined restart behaviour on a hazardous output, unapproved safety-related change; major — deadlock, multiple output writes, uninitialized use, threshold equality on a measurement, invented vendor function; minor — naming, comment, structure and maintainability issues with no behaviour effect.

## Output format

```text
Code review report: <unit, anonymized> / language / target platform + tool version
Specification basis: <document, revision>  Coding rules basis: <adopted subset or unadopted default>
Verdict: accept / accept with minor findings / rework and re-review / reject-stop
Trace summary: <specified behaviours mapped x/y; unmapped items listed>
Findings:
  | # | Severity | Location | Rule/spec reference | Evidence | Required fix | Proving test |
Ruled out / checked and correct: <areas examined with no finding, so silence is not ambiguous>
Unverified: <compilation, vendor functions, timing, anything not actually checked>
Missing data and open questions: <gaps limiting confidence>
What this review does not cover: <e.g. SIS approval, hardware, wiring, FAT/SAT execution>
Reviewer action required: <named human decision, owner, stage>
```

End every output with open questions, missing data, and what a qualified engineer must verify before download.

## Common failure modes this skill must catch

- AI-generated code with invented library blocks, parameters or standard clauses, formatted to look authoritative.
- Correct normal operation, undefined fault/restart/recovery behaviour — the states nobody prompted for.
- Physical output written from two places; final value depends on scan order.
- REAL equality threshold with no hysteresis, chattering at the boundary.
- Timer or edge-detector instance called conditionally, so it never sees the transition it exists to detect.
- Last-value hold on bad quality where the specification requires a defined fail state.
- Scaling/unit mixing and integer truncation hidden inside a clean-looking calculation.
- Hidden bypass or force path with no alarm, no time bound and no change record.
- Tests generated from the code itself, passing by construction while the specification behaviour is wrong.
- Review verdict issued without specification, target platform or compilation status, implying approval that was never given.

## Worked example

Input (anonymized): ST function block `FB_PumpControl`, specification states pump stops and alarms on low suction pressure, on bad-quality pressure signal, and after power recovery requires manual restart. Target: generic IEC 61131-3 controller, 100 ms task. Code starts the pump automatically when run command is true after restart, tests `rSuctionPressure = 0.0` to detect sensor failure, and writes `xPumpRun` in both the sequence and the alarm section.

Expected output summary: verdict rework and re-review. Critical finding: automatic restart contradicts specification manual-restart requirement, proving test is power-recovery simulation with run command held true. Major: exact `= 0.0` used as sensor-failure detection instead of bad-quality flag and range check (the defect is the failure-detection logic, not the 0.0 comparison alone); major: multiple writes to `xPumpRun`. Trace summary shows low-pressure stop mapped, bad-quality stop unmapped. Unverified: compilation in target tool, feedback timeout behaviour not in specification — open question for the responsible engineer.

## Quality checks

- [ ] Mandatory inputs present, or review stopped with an explicit request list
- [ ] Every specified behaviour traced to code or flagged unmapped
- [ ] Rule findings cite rule ID and location; severity follows the guide
- [ ] Semantic checks cover fault, restart, recovery and bad-quality states, not only normal operation
- [ ] Every critical/major finding has a proving test with specification-derived expected result
- [ ] Unverified items and review exclusions stated in the output
- [ ] No confidential site information in inputs or output; anonymization warning given if needed

## Safety boundaries and escalation

- This skill supports a qualified engineer; it does not replace site procedures, hazard analysis, vendor documentation, applicable law or the responsible engineer's judgment.
- Never instruct bypassing a safety function, interlock or security control, and never approve SIS code or a live download.
- Escalate immediately on: critical finding affecting a hazardous output, code that defeats or hides a bypass, specification/code conflict on a safety-related behaviour, or pressure to issue a verdict without mandatory inputs.
- Defensive, offline review only. No interaction with a running controller is part of this skill.

## References

- [`ai-assisted-code-generation-and-review.md`](../../ai-for-engineers/ai-assisted-code-generation-and-review.md): specification-first generation, PLCopen rule families, semantic error patterns
- [`iec-61131-3-plc-programming-and-iec-61499.md`](../../standards/iec-61131-3-plc-programming-and-iec-61499.md): PLC languages and programming model
- [`iec-61511-functional-safety.md`](../../standards/iec-61511-functional-safety.md): SIS lifecycle boundary
- [`management-of-change-and-bypasses.md`](../../control-systems/management-of-change-and-bypasses.md): bypass and change governance
- PLCopen, *Coding Guidelines*, version 1.0, 20 April 2016. https://www.plcopen.org/download_file/force/ff60e817-eee5-442d-b718-a357a7279c7e/342/
- NIST, *Generative Artificial Intelligence Profile*, NIST AI 600-1, July 2024 (confabulation, provenance, pre-deployment testing). https://doi.org/10.6028/NIST.AI.600-1
