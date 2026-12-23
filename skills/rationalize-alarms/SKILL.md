---
name: rationalize-alarms
description: Rationalize an alarm list or alarm database extract using ISA 18.2 lifecycle principles, producing a reviewed alarm table with justified priorities, setpoints, deadbands and operator actions. Use for alarm floods, nuisance alarms, or preparing an alarm database cleanup. Do not use to delete or suppress alarms without the site alarm-management process.
---

# Rationalize alarms

- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high

## Purpose

Turn an alarm list into a defensible alarm system: every alarm exists for a reason, has a priority based on consequence and response time, and tells the operator what to do. An alarm that requires no operator action is not an alarm; it is noise competing with real ones.

## When not to use this skill

- The request is to silence, shelve or delete alarms to stop complaints, without rationalization. Refuse that framing and offer this process instead.
- Safety instrumented function alarms or trip settings are in scope. Those follow the functional-safety lifecycle; escalate.
- No alarm data at all is available. Stop and ask for at least the alarm list with setpoints.

## Inputs to request

Mandatory:

- Alarm list extract: tag or generic ID, description, setpoint, priority, deadband, on/off delays if configured.
- For each alarm, or at least each alarm type: what happens if the operator does nothing, and how much time the operator has to respond.
- The operator action each alarm is supposed to trigger. "None" is a valid and important answer.

Desirable: alarm history statistics (activations per day, flood periods, standing alarms, chattering alarms), process operating ranges, related interlocks, and the site alarm philosophy or priority matrix if one exists.

Anonymize tags and equipment names before using an external AI tool.

## Workflow

1. **Screen for non-alarms.** Flag alarms with no operator action, duplicate alarms for the same condition, alarms that only record events, and alarms permanently active in normal operation. Recommend reclassify as event, log, or remove through the site process, with reasoning per alarm.
2. **Test each remaining alarm.** For every alarm answer: What is the consequence of no response? How much response time exists? What exactly should the operator do? An alarm that fails any question goes back for redesign or removal.
3. **Assign priority from consequence and time, not habit.** Use the site priority matrix if provided. If none exists, propose one and mark it as a proposal for approval. Priority inflation, where most alarms are high, is a finding, not a configuration.
4. **Check setpoints against operating ranges.** Alarm setpoint inside the normal operating band guarantees nuisance alarms. Check deadband and delays against process noise and dynamics: chattering alarms usually need deadband or delay, not operator patience.
5. **Check flood behavior.** Identify alarm groups that activate together from one root cause. Recommend first-out indication, consequential-alarm suppression by design, or state-based alarming where justified, each as a proposal for the site process.
6. **Write the operator action.** One or two sentences per alarm: what to check first, what to do, when to escalate. An alarm without a written action is unfinished.
7. **Produce the rationalized table and a change list.** Every change (priority, setpoint, deadband, removal) is a recommendation requiring approval through management of change, never a direct instruction to edit the database.

## Output format

```text
Alarm rationalization: <area/system, number of alarms reviewed>
Summary: <kept / reclassified / removed candidates / priority changes>
Rationalized alarm table:
  | Alarm | Consequence of no response | Response time | Priority (old -> new) | Setpoint/deadband note | Operator action |
Findings: <flood groups, chattering, standing alarms, priority inflation>
Change list for approval: <each change with justification>
Missing data: <history stats, operating ranges, philosophy>
Confidence and limits
```

## Common failure modes this skill must catch

- Priority assigned by who shouted loudest, resulting in everything high priority.
- Alarm setpoints copied from design limits instead of operating reality.
- Deadband zero on a noisy measurement, producing chattering.
- Consequential alarms flooding the operator and hiding the first-out cause.
- Alarms used as reminders, event logs or maintenance notifications.
- Rationalization done by spreadsheet alone, without operators who live with the alarms.

## Worked example

Input: 40 alarms for one unit, 25 high priority, three level alarms chattering, one alarm active 90% of the time, several with no operator action.

Expected output summary: 6 alarms recommended for reclassification or removal with reasons; priorities redistributed using consequence and response time, high priority reduced to the few that can cause harm quickly; chattering alarms get deadband/delay proposals tied to observed noise; standing alarm traced to a setpoint inside the operating band; every kept alarm leaves with a written operator action; all changes listed for MOC approval.

## Quality checks

- [ ] Every kept alarm has consequence, response time and operator action
- [ ] Priority distribution is defensible, not inflated
- [ ] Setpoints checked against operating ranges, not just design limits
- [ ] Flood and chattering behavior addressed by design, not by shelving
- [ ] No change presented as approved; all go through site MOC

## Safety boundaries and escalation

- Never recommend disabling or shelving an alarm as a permanent fix.
- Alarms protecting people, environment or major equipment get escalated to the responsible engineer before any change.
- Alarm changes follow management of change; see [`management-of-change-and-bypasses.md`](../../control-systems/management-of-change-and-bypasses.md).
- Anonymize alarm databases before external AI use; tag lists reveal plant structure.

## References

- [`alarm-management.md`](../../hmi-scada/alarm-management.md): ISA 18.2 lifecycle, rationalization and performance metrics
- [`isa-101-hmi-design.md`](../../hmi-scada/isa-101-hmi-design.md): presenting alarms so abnormal states stand out
- [`management-of-change-and-bypasses.md`](../../control-systems/management-of-change-and-bypasses.md): approving alarm changes and controlling bypasses
