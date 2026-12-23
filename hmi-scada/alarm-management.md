# Alarm Management per ISA-18.2: Lifecycle, Rationalisation and Performance

- **Area:** HMI-SCADA
- **Scope:** Alarm systems presented to operators in process industries (continuous, batch and discrete), including alarms from the basic process control system (BPCS), packaged equipment and other systems shown to the operator. Design of safety instrumented systems (SIS) themselves is out of scope and governed by functional-safety standards.
- **Standard or source edition:** ANSI/ISA-18.2-2016, *Management of Alarm Systems for the Process Industries*, with ISA technical reports TR18.2.1–TR18.2.7. IEC 62682 is the international counterpart. Note: ISA has initiated work on an identical national adoption of a newer IEC 62682 edition; verify the current edition before contractual use.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for lifecycle, definitions and work processes; medium for numeric targets, which must be set in the site alarm philosophy.
- **Reviewer:** Kremer ICS Academy

## Summary

An alarm is a demand for operator action, not a log entry. ISA-18.2 defines an alarm as an audible and/or visible indication of an equipment malfunction, process deviation or abnormal condition requiring a response. If no defined operator action exists, the indication is not an alarm: it belongs in an event log, a status display or a maintenance notification. Alarm management is the lifecycle discipline — philosophy, identification, rationalisation, design, implementation, operation, maintenance, monitoring, management of change and audit — that keeps the alarm system meaningful under both normal operation and major upsets, when it is needed most.

## Key concepts

### The alarm lifecycle 

ISA-18.2 organises the work into ten stages:

| Stage | Purpose |
| --- | --- |
| A. Philosophy | Define principles, priority scheme, presentation, performance targets, roles and documentation rules in an alarm philosophy document |
| B. Identification | Collect candidate alarms from hazard studies, P&IDs, vendor/package lists, procedures and incident reviews |
| C. Rationalisation | Justify each alarm: cause, consequence, operator action, response time, priority and setpoint; record in a master alarm database |
| D. Detailed design | Configure basic and advanced alarming, HMI presentation and suppression logic per the philosophy |
| E. Implementation | Install, test and train; verify each alarm end-to-end |
| F. Operation | Operators respond per documented actions; refresher training |
| G. Maintenance | Repair, periodic testing and management of out-of-service alarms |
| H. Monitoring and assessment | Measure performance against philosophy targets; fix bad actors |
| I. Management of change | Authorise additions, modifications and deletions; no informal alarm edits |
| J. Audit | Periodic independent review of the whole system and its work processes |

Existing plants usually enter the cycle at monitoring/assessment to establish the current state, then rationalise. New plants should start at philosophy before configuration begins.

### Rationalisation 

Rationalisation is a multidisciplinary review (operations, process, control, safety) of every alarm, answering:

1. What abnormal condition does it detect, and what are its likely causes?
2. What is the consequence if the operator does not respond, and how much time is available?
3. What specific action must the operator take, and is that action actually possible in the time available?
4. Is this the right setpoint, deadband and delay to detect the condition without nuisance activation?
5. What priority follows from consequence and response time?
6. Is the alarm unique, or does another alarm already demand the same action?

Alarms without a defined, feasible operator action are removed, reclassified as events/alerts, or redesigned. Results are recorded in a master alarm database that becomes the controlled source for configuration.

### Priority 

Priority expresses urgency of response, derived from consequence severity and time available — not from how interesting the variable is. ISA guidance describes an approximate distribution of configured alarm priorities of about 5% high, 15% medium and 80% low, so that high priority retains meaning. A system where everything is high priority has no priorities. Priority must be presented consistently in alarm lists and on graphics, coordinated with the HMI philosophy (ISA-101).

### Nuisance alarm patterns 

- **Flood:** alarm rate during an upset exceeds what an operator can process; the list becomes noise precisely when guidance is needed. Causes include consequential alarms with no suppression design, overly tight setpoints and un-rationalised package alarms.
- **Chattering / fleeting:** rapid repeated activation and return to normal, usually from noise, a setpoint too close to the operating value, or missing deadband/delay.
- **Stale / standing:** an alarm remains active for an extended period, training operators to ignore the list. Standing alarms indicate an unresolved process problem, a wrong setpoint or a failed instrument.
- **Bad actors:** the small set of alarms contributing a large share of total activations. Fixing them, in order, is usually the fastest performance improvement available.

### Shelving, suppression by design and out-of-service 

These are three different mechanisms and must not be confused:

- **Shelving:** a deliberate, temporary operator action to remove a known, non-actionable alarm from presentation, with a recorded reason and automatic expiry/return. Shelving is visible, auditable and time-limited; it is not deletion.
- **Suppression by design:** engineered, state-based logic that prevents annunciation when the alarm is not meaningful in the current operating state (for example a low-flow alarm when the pump is stopped). It is designed, documented in rationalisation and tested — not improvised by operators.
- **Out-of-service:** removal of an alarm from service for maintenance or because the equipment is out of operation, under authorisation and management of change, with a defined return-to-service process. Long-term out-of-service alarms require periodic review; they must never become a silent graveyard for inconvenient alarms.

All three states must be visible to the operator and reported in monitoring. An alarm that disappears without trace is a defect, whatever the mechanism.

### Performance metrics 

Measure per operator position/console, against targets set in the alarm philosophy. ISA-18.2 recommends key performance indicators (KPIs) such as:

- average and peak alarm rate (alarms per hour/day), including flood periods;
- priority distribution of configured and of activated alarms;
- number and age of stale/standing alarms;
- most frequent alarms (bad-actor list);
- shelved and out-of-service alarm counts and durations;
- percentage of time in flood conditions.

Numeric targets belong in the site philosophy, informed by the standard and by operator workload assessment. Copying another site's numbers without that assessment, or reporting averages that hide flood peaks, defeats the purpose. Commonly cited starting points are about one annunciated alarm per 10 minutes per operator position in steady operation, flood defined above ten alarms in ten minutes with time in flood below about one percent, zero chattering or fleeting alarms, fewer than five stale alarms, and a top-ten contribution of only a few percent. Measurement method, bad-actor diagnosis and audit are detailed in [`alarm-performance-metrics-and-audit.md`](alarm-performance-metrics-and-audit.md); a fill-in philosophy and rationalization record is in [`../templates/alarm-philosophy-and-rationalization.md`](../templates/alarm-philosophy-and-rationalization.md).

## Practical guidance

### Improving an existing alarm system

1. **Measure first.** Extract alarm history per console: rates, floods, bad actors, standing alarms, priority distribution, shelved/out-of-service inventory.
2. **Write or repair the philosophy** before mass changes: definitions, priority method, presentation, targets, shelving rules, roles.
3. **Fix bad actors and nuisance patterns** (chattering, stale, consequential floods) — this buys operator trust quickly.
4. **Rationalise systematically**, unit by unit, with operations at the table. Document every decision in the master alarm database.
5. **Implement under management of change**, test each changed alarm end-to-end, and train operators on what changed and why.
6. **Monitor continuously** with a small KPI set reviewed on a fixed cadence; assign an owner for alarm performance.
7. **Audit periodically**, including packaged-equipment alarms, shelving discipline and out-of-service ageing.

### Design rules that prevent tomorrow's flood

- Every alarm has a documented cause, consequence, operator action, response time and priority before it is configured.
- Setpoints, deadbands and on/off delays are engineered against normal operating variability, not copied from instrument ranges.
- State-based suppression is designed for known operating modes (startup, shutdown, equipment stopped, grade change) instead of relying on operator shelving.
- Package/skid vendor alarms are rationalised to the same philosophy; accepting a vendor default list unreviewed imports someone else's nuisance alarms.
- Alarm presentation on graphics follows ISA-101 colour discipline and the alarm philosophy; priority and shelved/out-of-service states are distinguishable.
- Changes to alarm setpoints, priorities or suppression logic go through management of change with the same rigour as other control-system changes.

## Common mistakes

- Configuring an alarm for every measurable deviation, including conditions with no operator action.
- Priority inflation: most alarms set to high priority, so genuine emergencies do not stand out.
- Treating shelving as deletion: indefinite shelving, no reason recorded, no expiry, no review.
- Using out-of-service to silence inconvenient alarms without authorisation or return-to-service discipline.
- Accepting packaged-equipment alarm lists without rationalisation.
- Judging performance by daily averages while ignoring flood peaks during upsets.
- Rationalising without operators, producing documented actions that are impossible in the available time.
- Changing setpoints informally during a shift with no record, so the master alarm database and the running system diverge.
- Presenting alarms on graphics with colours that contradict priority, or hiding shelved/suppressed states from the operator.

## Limits and open questions

- This entry summarises ISA-18.2-2016 principles; it does not reproduce the standard. Audit or contractual use requires the standard and the site alarm philosophy.
- IEC 62682 and a newer ISA adoption are evolving; edition status should be verified before specification.
- Alarm design for safety instrumented functions, fire and gas systems and emergency response must also satisfy their own governing standards and hazard analyses.
- Advanced alarming (dynamic, model-based or predictive alarms) needs dedicated design and validation beyond this entry.

## Sources

- International Society of Automation (ISA), ANSI/ISA-18.2-2016, *Management of Alarm Systems for the Process Industries* (catalogue entry). https://www.isa.org/standards/catalog?delta=20&start=5
- International Society of Automation (ISA), "Revised ISA alarm management standard approved by ANSI", 2016. https://www.isa.org/web/acom/article/revised-isa-alarm-management-standard-approved-by
- International Society of Automation (ISA), "From Alarm Floods to 'Highly Protected' Status" (KPIs and priority distribution). https://www.isa.org/web/acom/article/from-alarm-floods-highly-protected-status
- International Society of Automation (ISA), ISA-TR18.2.1-2018, *Alarm Philosophy*. https://www.isa.org/standard/isa-tr18-2-1
- International Society of Automation (ISA), ISA-TR18.2.2-2016, *Alarm Identification and Rationalization*. https://www.isa.org/standard/isa-tr18-2-2
- American National Standards Institute (ANSI), "ANSI/ISA 18.2-2016, Alarm Systems for the Process Industries". https://blog.ansi.org/ansi/ansi-isa-18-2-alarm-systems-process-industries/
- International Society of Automation (ISA), "ANSI Project Initiation" (status of ISA-18.2 adoption work). https://www.isa.org/standards/standards-news/ansi-project-initiation
- Engineering Equipment and Materials Users Association (EEMUA), Publication 191, *Alarm Systems: A Guide to Design, Management and Procurement* (benchmarks as commonly cited in public summaries).
- General alarm-management literature, including Hollifield and Habibi, *Alarm Management: A Comprehensive Guide* (ISA), used for topic identification only; principles rewritten and cross-checked against the sources above.
