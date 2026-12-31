---
name: review-hmi-screen
description: Review an operator HMI or SCADA screen against ISA 101 principles and produce a severity-ranked findings list with concrete fixes. Use when reviewing an existing screen, approving a vendor screen, or checking an AI-generated screen before it reaches operations. Do not use for safety-system displays governed by a separate safety lifecycle.
---

# Review an HMI screen

- **Area:** skills
- **Scope:** Review an operator HMI or SCADA screen against ISA 101 principles and produce a severity-ranked findings list with concrete fixes.
- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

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

If no site style guide exists, say so in the output and review against ISA-101 principles only, marking every finding that depends on a site decision (exact colours, template zones, text sizes) as "needs site decision" instead of inventing a convention. Recommend creating the guide from [`templates/hmi-style-guide.md`](../../templates/hmi-style-guide.md) and list the specific decisions the review could not settle without it: colour meanings, alarm presentation states, template zones, faceplate contents, navigation budget.

Anonymize: generic equipment names, no site identifiers, no real tag lists.

## Workflow

1. **Purpose and level test.** State the operator task in one sentence and the display level (1 overview, 2 unit, 3 detail, 4 support). Flag every element that does not serve the task, and check the level refusals: routine control on a Level 1 overview, tuning/diagnostic dumps on Level 2, operators forced to live on Level 3 to run the unit, or an operating-critical condition visible only at Level 4. Each is a major finding; control without unit context on Level 1 is critical.
2. **Template test.** Check the standard zones: header (title, area, user/access, time, system health), alarm zone always visible, navigation in its fixed place with current location marked, process content on a consistent grid, status/footer with communications and data-quality state. A popup or faceplate that can cover the alarm zone or the equipment it controls is a major finding. Zones that move between screens fail consistency.
3. **Abnormal-state test.** Simulate mentally: a key value drifts high, a pump trips, a sensor fails, an alarm flood arrives. Is each state visible at a glance, without reading numbers? If abnormal looks like normal, that is a critical finding. Check degraded data separately: bad quality, frozen, substituted and communication-failed values must look different from live values.
4. **Color and alarm-coding discipline.** Color must mean something. Check: saturated color reserved for abnormal/alarm states, neutral background, normal state quiet, no decorative color competing with alarm color, consistent meaning across screens. Then check redundant coding: every alarm state recognisable by color **and** shape/symbol **and** text, so it survives color-vision deficiency. Unacknowledged alarms attract attention; acknowledged-but-active alarms stay visibly abnormal, never normal-looking. Shelved, suppressed and out-of-service states are visibly marked, not absent. Alarm indication appears at the equipment on the acting display, not only in a banner or list. Missing redundant coding or alarm-only-in-list is major; acknowledged alarm that looks normal is critical.
5. **Data, text and trend presentation.** Values with units, sensible precision (not 6 decimal places), ranges or deviation indication where the operator judges "how close to the limit", embedded trend context with sane default span/scale for key variables, defined text styles legible at real viewing distance, one name per equipment item. Auto-scaled trends that hide deviation size are a major finding.
6. **Faceplate and object consistency.** Same equipment type, same faceplate layout and behaviour everywhere; faceplate shows mode, state, values with limits, active alarms, authorised controls, and permissives/interlocks with the reason a command is unavailable. Hand-drawn one-off graphics for standard equipment, or a faceplate missing interlock reasons, are major findings.
7. **Navigation paths.** Test four paths: hierarchy (overview to unit to detail and back), alarm (banner/list entry directly to the equipment in context), equipment (select to faceplate/detail without losing context), lateral (sibling/upstream/downstream without returning to overview). Every path reversible in one obvious action. Count actions from alarm to first-action display; a dead end or a path over the site budget is major. Where no site budget exists, treat more than two actions as a review heuristic to agree with operations, not as an ISA-101 requirement.
8. **Interaction safety and performance.** Setpoint and output entry shows limits and current value, requires confirmation for consequential actions, and makes manual/auto state obvious. Flag any control actuated by a stray click without feedback, and any emergency action locked behind an access level operators do not hold. Ask how display call-up, refresh and alarm delay perform on installed hardware under load; unmeasured performance is a missing input, visible lag or stale values presented as live are major.
9. **Rank findings.** Severity: critical (abnormal state can be missed, acknowledged alarm looks normal, wrong action invited, control without context), major (slows diagnosis, breaks template/navigation/faceplate consistency, missing redundant coding, invites error), minor (consistency and polish). Each finding gets evidence from the screen and a concrete fix. Findings that depend on an absent site style guide are marked "needs site decision", not silently assumed.

## Output format

```text
HMI review: <screen name/level, operator task>
Style guide basis: <site guide name/version, or "none: ISA-101 principles only">
Verdict: fit for operations / fit after fixes / not fit
Findings:
  [critical] <finding> - evidence: ... - fix: ...
  [major] ...
  [minor] ...
  [needs site decision] <finding that cannot be settled without the site style guide>
What works: <elements to keep>
Missing inputs: <style guide, alarm list, behavior on bad data, performance measurements>
Human verification needed: <operator task walkthrough, upset simulation, alarm-to-action timing>
```

## Common failure modes this skill must catch

- AI-generated screens that look modern but use alarm colors decoratively, show no units or ranges, and hide abnormal states.
- Mimic P&ID copies used as overview screens: dense, unreadable at a glance.
- Green used for "running" everywhere, leaving no visual priority for a trip.
- Values with false precision and no indication of limits or data quality.
- Popups that cover the alarm banner or the equipment they control.
- Inconsistent color meaning between screens of the same system.
- Alarm meaning carried by color alone, invisible to a color-blind operator or in a printed screenshot.
- Acknowledged-but-active alarms rendered like normal state, so the upset disappears when acknowledged.
- Alarms visible only in the alarm list, forcing tag-name translation during an upset.
- Routine control offered on a Level 1 overview, inviting action without unit context.
- Faceplates without permissive/interlock reasons, so a refused command is undiagnosable.
- Navigation dead ends, or alarm-to-equipment paths that reset the operator's place.

## Worked example

Input: Level 2 screen image, colorful 3D equipment, red/green status lamps on every motor, values without units, no trends, alarm banner present.

Expected output summary: verdict not fit; critical finding: red/green used as normal status so a tripped motor does not stand out; major: no units or ranges, operator cannot judge margin to limits; major: no trend context for the controlled variables; fix list maps each finding to a specific change; human verification: walk an operator through a simulated pump trip on the revised screen.

## Quality checks

- [ ] Every finding cites something visible on the screen
- [ ] Abnormal-state visibility was tested, not assumed
- [ ] Fixes are concrete changes, not "improve clarity"
- [ ] Severity reflects operational risk, not aesthetics
- [ ] AI-generated screens were held to the same criteria as vendor screens
- [ ] Level refusals, template zones and all four navigation paths were checked
- [ ] Alarm coding is redundant (color + shape + text) and present at the equipment
- [ ] Findings depending on a missing site style guide are marked "needs site decision"

## Safety boundaries and escalation

- A screen review never approves a screen for operations by itself. Operators and the responsible engineer approve after a walkthrough.
- Flag, do not redesign, safety-related displays and alarm shelving or suppression features.
- No confidential screen captures with real plant data in external AI tools. Anonymize or describe.

## References

- [`isa-101-hmi-design.md`](../../hmi-scada/isa-101-hmi-design.md): hierarchy, color discipline and AI-generated HMI limits
- [`alarm-management.md`](../../hmi-scada/alarm-management.md): how screen design and alarm design interact
- [`ai-workflow-for-control-engineers.md`](../../ai-for-engineers/ai-workflow-for-control-engineers.md): reviewing AI output before it reaches operations
- [`hmi-style-guide.md`](../../templates/hmi-style-guide.md): fill-in template when the site has no style guide to review against
- Rockwell Automation, *Process HMI Style Guide*, publication PROCES-WP023A-EN-P, May 2019: vendor starting point for template, hierarchy and faceplate practice, aligned with ISA-101; obtain the current edition from Rockwell Automation
- [`operator-stations-servers-and-time-synchronization.md`](../../hmi-scada/operator-stations-servers-and-time-synchronization.md): thick versus thin clients and what operators see when servers or display paths fail
- International Society of Automation (ISA), ANSI/ISA-101.01-2015, *Human Machine Interfaces for Process Automation Systems*. Confirm the edition the project requires (ISA has initiated adoption of IEC 63303:2024). https://www.isa.org/standard/isa-101-01
