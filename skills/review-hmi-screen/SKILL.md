---
name: review-hmi-screen
description: Review an operator HMI or SCADA screen against ISA 101 principles and produce a severity-ranked findings list with concrete fixes. Use when reviewing an existing screen, approving a vendor screen, or checking an AI-generated screen before it reaches operations. Do not use for safety-system displays governed by a separate safety lifecycle.
---

# Review an HMI screen

- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high

## Purpose

Judge whether an operator can answer three questions from the screen in seconds: Is the process normal? If not, what is abnormal? What do I do next? The output is a findings list an engineer or integrator can act on, not a taste opinion about colors.

## When not to use this skill

- The display belongs to a safety instrumented system with its own display requirements and lifecycle. Escalate; do not improvise criteria.
- The request is to generate a screen from scratch. Generate first with a design workflow, then review the result with this skill.
- No screen image or detailed description is available. Stop and ask; do not review an imagined screen.

## Inputs to request

Mandatory:

- The screen itself: image, or a structured description listing every element, color and value shown.
- Screen level and purpose: overview (Level 1), unit/area (Level 2), detail (Level 3), or diagnostic (Level 4), and the operator task it supports.
- The abnormal situations this screen must reveal, and the alarms associated with the equipment shown.

Desirable: the site HMI style guide or color conventions, navigation structure, whether values show engineering units, ranges and alarm limits, and how the screen behaves when data quality is bad.

Anonymize: generic equipment names, no site identifiers, no real tag lists.

## Workflow

1. **Purpose test.** State the operator task in one sentence. Flag every element that does not serve it. Overview screens that show detail-level data fail here.
2. **Abnormal-state test.** Simulate mentally: a key value drifts high, a pump trips, a sensor fails. Is each state visible at a glance, without reading numbers? If abnormal looks like normal, that is a critical finding.
3. **Color discipline.** Color must mean something. Check: saturated color reserved for abnormal/alarm states, normal state quiet (grays, muted tones), no decorative color competing with alarm color, consistent meaning of red/yellow/green across the screen. A screen where everything is colorful has no alarm color left.
4. **Data presentation.** Values with units, sensible precision (not 6 decimal places), ranges or bar indicators where the operator judges "how close to the limit", trend context for key variables, data-quality indication that cannot be mistaken for a real value.
5. **Navigation and consistency.** Can the operator reach related detail and return in one or two actions? Same equipment drawn the same way everywhere? Titles, tag naming and layout consistent with the rest of the system?
6. **Interaction safety.** Setpoint and output entry shows limits and current value, requires confirmation for consequential actions, and makes manual/auto state obvious. Flag any control that can be actuated by a stray click without feedback.
7. **Rank findings.** Severity: critical (abnormal state can be missed or wrong action invited), major (slows diagnosis or invites error), minor (consistency and polish). Each finding gets evidence from the screen and a concrete fix.

## Output format

```text
HMI review: <screen name/level, operator task>
Verdict: fit for operations / fit after fixes / not fit
Findings:
  [critical] <finding> - evidence: ... - fix: ...
  [major] ...
  [minor] ...
What works: <elements to keep>
Missing inputs: <style guide, alarm list, behavior on bad data>
Human verification needed: <operator walkthrough, abnormal-state simulation>
```

## Common failure modes this skill must catch

- AI-generated screens that look modern but use alarm colors decoratively, show no units or ranges, and hide abnormal states.
- Mimic P&ID copies used as overview screens: dense, unreadable at a glance.
- Green used for "running" everywhere, leaving no visual priority for a trip.
- Values with false precision and no indication of limits or data quality.
- Popups that cover the alarm banner or the equipment they control.
- Inconsistent color meaning between screens of the same system.

## Worked example

Input: Level 2 screen image, colorful 3D equipment, red/green status lamps on every motor, values without units, no trends, alarm banner present.

Expected output summary: verdict not fit; critical finding: red/green used as normal status so a tripped motor does not stand out; major: no units or ranges, operator cannot judge margin to limits; major: no trend context for the controlled variables; fix list maps each finding to a specific change; human verification: walk an operator through a simulated pump trip on the revised screen.

## Quality checks

- [ ] Every finding cites something visible on the screen
- [ ] Abnormal-state visibility was tested, not assumed
- [ ] Fixes are concrete changes, not "improve clarity"
- [ ] Severity reflects operational risk, not aesthetics
- [ ] AI-generated screens were held to the same criteria as vendor screens

## Safety boundaries and escalation

- A screen review never approves a screen for operations by itself. Operators and the responsible engineer approve after a walkthrough.
- Flag, do not redesign, safety-related displays and alarm shelving or suppression features.
- No confidential screen captures with real plant data in external AI tools. Anonymize or describe.

## References

- [`isa-101-hmi-design.md`](../../hmi-scada/isa-101-hmi-design.md): hierarchy, color discipline and AI-generated HMI limits
- [`alarm-management.md`](../../hmi-scada/alarm-management.md): how screen design and alarm design interact
- [`ai-workflow-for-control-engineers.md`](../../ai-for-engineers/ai-workflow-for-control-engineers.md): reviewing AI output before it reaches operations
