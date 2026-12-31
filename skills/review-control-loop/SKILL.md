---
name: review-control-loop
description: Diagnose a misbehaving PID control loop and produce a ranked-cause health report with safe next tests. Use when a loop oscillates, cycles, is sluggish, saturates, or before any retuning. Do not use for safety instrumented functions, which need a separate functional-safety review.
---

# Review a control loop

- **Area:** skills
- **Scope:** Diagnose a misbehaving PID control loop and produce a ranked-cause health report with safe next tests.
- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Find out *why* a loop performs badly before anyone touches tuning constants. Many apparent "tuning problems" turn out to be measurement, valve, process or configuration problems, so check those before retuning. This skill produces a loop health report that ranks the likely causes, states the evidence for each, and proposes the smallest safe test that separates them.

## When not to use this skill

- The loop is a safety instrumented function (SIF) or part of a SIS. Stop and escalate to functional-safety review; see [`iec-61511-functional-safety.md`](../../standards/iec-61511-functional-safety.md).
- The process is currently in an unsafe or unstable state. Operations stabilizes first; analysis comes after.
- You are asked to write new controller code. Use a design workflow instead.

## Inputs to request

Mandatory. If any is missing, stop and ask; do not diagnose without it.

- Trend data: PV, SP and controller output (OP) over a window that includes the bad behavior, with time axis and engineering units. A screenshot description is acceptable; exported data is better.
- Loop type and service (flow, pressure, level, temperature, composition), controller form and current tuning (gain or proportional band, integral, derivative, action, output limits).
- Final element: valve type, positioner presence, and whether valve position feedback exists.
- What changed: when the behavior started, and any recent maintenance, retuning, or process change.

Desirable: step-test results, valve travel or signature data, sensor type and damping/filter settings, cascade or feedforward structure, alarm and interlock settings on the loop.

Anonymize first: generic tag (for example FIC-101), no site name, no real asset identifiers.

## Workflow

1. **Read the trend before the tuning.** Classify the pattern: sustained oscillation, decaying oscillation, sluggish approach, offset that never closes, output saturation, PV noise, or PV flat/stuck. State the period and amplitude if it cycles.
2. **Check the measurement.** Noise band versus span, excessive damping hiding real dynamics, frozen or quantized PV, sensor located far from the manipulated stream (dead time). If PV noise alone explains the OP movement, the cause is measurement or derivative action, not tuning.
3. **Check the final element.** Look for the classic stiction signature: PV sawtooth with OP ramping then jumping. Check for deadband, backlash, saturated travel (OP pinned at a limit), or a valve grossly oversized for the operating point. A sticking valve cannot be tuned away; say so explicitly.
4. **Check configuration.** Controller action correct for the process, integral windup protection, output limits, setpoint ramping, cascade secondary in the right mode, feedforward sign and scaling, ratio units and limits, selector tracking. Wrong action and windup are configuration faults, not tuning faults. Run the common-mistakes checklist: PID form and units, derivative on error or unfiltered, excessive damping, square-root extraction in the wrong place, scaling mismatch between transmitter and input card.
5. **Quantify performance before judging.** Where data allows, report PV variability, oscillation period and regularity, output travel and reversals, saturation time and time in manual or cascade. Check historian compression and sample rate can actually show the phenomenon; if not, say the data cannot support the diagnosis yet.
6. **Only then assess tuning.** Compare loop speed against process dead time and lag, and state the tuning objective being judged: disturbance rejection, setpoint tracking, robustness across operating range, or valve movement. Aggressive integral with long dead time is the most common self-inflicted oscillation. Sanity-check integral and derivative times against observed dynamics and cycle period; wildly off-scale values indicate form, unit or hardware problems. Assess derivative explicitly: it earns its place on lag-dominant loops with clean measurement, and harms on noisy or pure-dead-time loops. Recommend direction of change (for example reduce integral action, remove derivative, reduce damping) with reasoning, not magic numbers, unless step-test data supports a calculation. Check stability at other operating points, especially low rate where gain and dead time often worsen.
7. **Rank causes.** For each candidate cause give: evidence from the inputs, what would disprove it, and the smallest safe test that distinguishes it (for example a small manual OP step within operations-approved limits, watching PV and valve feedback).
8. **Decide.** If a hardware or configuration cause ranks first, the recommendation is fix that first and re-trend. Retuning is recommended only when measurement, valve and configuration pass.

## Output format

```text
Loop health report: <generic tag, service>
Pattern observed: <classification, period, amplitude, window>
Ranked causes:
  1. <cause> - evidence: ... - disproved by: ... - test: ...
  2. ...
Ruled out: <causes checked and why they do not fit>
Recommended next step: <one action, owner, precondition>
Do not do yet: <for example retune before valve check>
Missing data: <gaps that limit confidence>
Confidence: high / medium / low, and why
```

## Common failure modes this skill must catch

- Retuning around a sticking valve, which masks the fault and worsens wear.
- Derivative on noisy PV amplifying measurement noise into the valve.
- Integral windup after saturation read as "slow tuning".
- Excessive transmitter damping making a healthy loop look dead-time dominant.
- Cascade secondary left in manual or local setpoint.
- Comparing tuning numbers between controllers with different forms (ISA vs parallel) as if they were equal.
- Derivative left on a noisy flow loop, or derivative on error causing setpoint kicks read as process upsets.
- A loop judged from compressed historian data that hides the limit cycle being diagnosed.
- Neighbouring-loop interaction or an upstream oscillating loop treated as this loop's tuning fault; check pairing and interaction before hardening tuning.
- Feedforward or ratio structure silently broken (stale gain, failed wild-flow signal, unit mismatch) while the feedback loop takes the blame.

## Worked example

Input: temperature loop trend, PV sawtooth with 6-minute period, OP ramping slowly then stepping, tuning unchanged for years, behavior started after a shutdown.

Expected output summary: pattern classified as limit cycle; ranked cause 1 valve stiction (sawtooth PV plus ramp-and-jump OP, onset after shutdown suggests packing or positioner issue); tuning ruled unlikely because unchanged; recommended test: small manual OP steps in both directions with valve feedback observation, operations approval required; do not retune.

## Quality checks

- [ ] Diagnosis is based on the trend pattern, not on tuning numbers alone
- [ ] Measurement, valve and configuration were checked before tuning
- [ ] Every ranked cause has evidence and a disproving observation
- [ ] Proposed tests are small, reversible and need operations approval
- [ ] Missing mandatory inputs stopped the diagnosis instead of being invented

## Safety boundaries and escalation

- Never recommend bypassing an interlock, alarm or safety function to test a loop.
- Manual-mode tests and OP steps are operations decisions. Propose them; do not instruct the user to perform them without authorization.
- Escalate to the responsible engineer when the loop protects equipment, product quality limits are being violated, or the cause cannot be separated with available data.
- No confidential plant data in inputs or output.

## References

- [`control-loop-dynamics.md`](../../control-systems/control-loop-dynamics.md): dead time, lag, gain and pre-tuning checks
- [`smart-instrumentation-and-hart-diagnostics.md`](../../control-systems/smart-instrumentation-and-hart-diagnostics.md): device diagnostics that separate sensor and valve faults
- [`historian-data-quality.md`](../../hmi-scada/historian-data-quality.md): trend data quality before trusting a diagnosis
- [`sensors-transmitters-and-measurement.md`](../../control-systems/sensors-transmitters-and-measurement.md): measurement-chain checks
- [`sampling-filtering-and-signal-quality.md`](../../control-systems/sampling-filtering-and-signal-quality.md): aliasing, damping and filter lag
- [`pid-tuning-and-derivative-action.md`](../../control-systems/pid-tuning-and-derivative-action.md): tuning criteria, robustness and derivative judgement
- [`control-valves-and-final-elements.md`](../../control-systems/control-valves-and-final-elements.md): stiction, dead band and installed characteristic
- [`advanced-regulatory-control.md`](../../control-systems/advanced-regulatory-control.md): cascade, ratio, feedforward and interaction
- [`loop-performance-and-common-mistakes.md`](../../control-systems/loop-performance-and-common-mistakes.md): metrics and configuration-mistake checklist
