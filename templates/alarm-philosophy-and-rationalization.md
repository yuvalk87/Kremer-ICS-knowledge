# Alarm Philosophy and Rationalization Template

- **Area:** HMI/SCADA
- **Scope:** Fill-in template for a site or unit alarm philosophy and alarm rationalization record, aligned with ISA-18.2 concepts; it does not replace the site safety, operations or management-of-change procedures.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium; method structure is standard-based, while priorities, response times and shelving rules must be set from site risk and operations evidence.
- **Reviewer:** Kremer ICS Academy

Fill in every section for the site or unit. Delete guidance text before issue. An alarm with no defined operator action is not an alarm: reclassify it as an event, status indication or maintenance notification. See [`alarm-management.md`](../hmi-scada/alarm-management.md) and [`alarm-performance-metrics-and-audit.md`](../hmi-scada/alarm-performance-metrics-and-audit.md).

## 1. Scope and ownership

- Site / unit / operator positions covered:
- Systems in scope (BPCS, packaged equipment, other annunciation):
- Out of scope and governing documents (SIS, fire and gas):
- Alarm-system owner (role):
- Philosophy approver and review interval:

## 2. Definitions

- Alarm (site definition, aligned with ISA-18.2):
- Event / alert / status indication (not alarms):
- Shelving, suppression by design, out-of-service (site definitions):

## 3. Priority method

Priority is derived from consequence of no response and time available to respond. Complete the matrix; do not assign priority by habit.

| Consequence of no response | Minutes available | Hours available | Shift or longer |
| --- | --- | --- | --- |
| Harm to people or major environmental release |  |  |  |
| Major equipment damage or unit trip |  |  |  |
| Production loss or quality deviation |  |  |  |
| Minor deviation, recoverable |  |  |  |

- Number of priorities and names:
- Target annunciated-alarm priority distribution (for example about 80/15/5 low/medium/high, per commonly cited ISA-18.2/EEMUA 191 guidance; the configured-alarm distribution is a separate design check, not the same number):
- Presentation of each priority on lists and graphics (colour, shape, text, sound):

## 4. Performance targets, per operator position

Adopt or adapt commonly cited ISA-18.2 / EEMUA 191 guidance after workload assessment. Record the measurement period and counting method.

| Metric | Site target | Measurement method | Review cadence | Owner |
| --- | --- | --- | --- | --- |
| Average annunciated alarms per 10 min / hour / day |  |  |  |  |
| Peak alarms in any 10 minutes |  |  |  |  |
| Time in flood (>10 alarms in 10 min) |  |  |  |  |
| Top-10 alarm contribution |  |  |  |  |
| Chattering / fleeting alarms |  |  |  |  |
| Stale alarms active >24 h |  |  |  |  |
| Shelved and out-of-service count and age |  |  |  |  |
| Unauthorised changes | 0 |  |  |  |

## 5. Rationalization record (one row per alarm)

| Field | Entry |
| --- | --- |
| Alarm ID / tag (anonymise outside the site) |  |
| Description shown to operator |  |
| Abnormal condition detected |  |
| Likely causes |  |
| Consequence if operator does not respond |  |
| Time available to respond |  |
| Operator action (specific, feasible, first check first) |  |
| Escalation if action fails |  |
| Priority and matrix justification |  |
| Setpoint and basis (operating range, safety margin) |  |
| Deadband and on/off delays, with basis |  |
| Suppression by design / operating states |  |
| Related alarms, first-out and consequential chain |  |
| Decision: keep / modify / reclassify / remove |  |
| Reviewers (operations, process, control, safety) and date |  |

Acceptance test for every kept alarm: defined consequence, feasible action within the available time, unique demand, setpoint clear of normal operating variability, priority from the matrix.

## 6. Shelving, suppression and out-of-service rules

- Who may shelve, maximum duration, automatic expiry, reason required:
- Shelved-alarm display and shift-handover review:
- Suppression-by-design approval, documentation and testing:
- Out-of-service authorisation, maximum duration, periodic review, return to service:
- Prohibited practices (indefinite shelving, silent deletion, informal setpoint edits):

## 7. Management of change and audit

- Change route for adding, modifying or deleting alarms:
- Master alarm database location and reconciliation with running configuration:
- End-to-end test requirement after change:
- Operator training and procedure update requirement:
- KPI report, bad-actor review meeting and audit interval:

## 8. Decision log

| Date | Decision | Basis | Approver |
| --- | --- | --- | --- |
|  |  |  |  |

## Sources

- International Society of Automation (ISA), ANSI/ISA-18.2, *Management of Alarm Systems for the Process Industries*. Obtain the current edition from ISA and confirm which edition the project requires: ANSI/ISA-18.2-2016 is the cited edition here, and ISA has initiated adoption of IEC 62682:2025 as its successor.
- Repository entries: [`alarm-management.md`](../hmi-scada/alarm-management.md) and [`alarm-performance-metrics-and-audit.md`](../hmi-scada/alarm-performance-metrics-and-audit.md).
