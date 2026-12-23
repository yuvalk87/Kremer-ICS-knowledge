# Alarm Performance Metrics, Bad-Actor Analysis and Audit

- **Area:** HMI-SCADA
- **Scope:** Measuring and improving the performance of an operator alarm system in process industries, per operator position. Alarm design principles and lifecycle stages are covered in [`alarm-management.md`](alarm-management.md); this entry covers measurement, diagnosis and audit.
- **Standard or source edition:** ANSI/ISA-18.2-2016 and EEMUA Publication 191 benchmarks as commonly cited in public summaries; verify current editions before contractual use.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for metric definitions and diagnosis method; medium for numeric benchmarks, which are guidance to be adopted or adapted in the site alarm philosophy.
- **Reviewer:** Kremer ICS Academy

## Summary

An alarm system cannot be improved by opinion. It is improved by measuring what the operator actually receives, finding the small set of alarms and patterns that create most of the load, fixing them in order, and proving with the same metrics that the load fell. Averages alone hide the problem: a console can average a tolerable rate and still flood during every upset, which is exactly when alarms matter.

## Measure per operator position

All rates are per operator position (one console and the operator responsible for it), never per plant. Count annunciated alarm activations, not acknowledgements, returns to normal or event-log lines. Use at least 30 days of history where available, and state the period, the console scope and the counting method with every result. Separate steady operation from known upset periods when reporting, but never delete upset data: flood behaviour during upsets is a primary result, not an outlier.

Check data quality before trusting any metric: missing return-to-normal records, clock skew between systems, packaged-equipment alarms that bypass the historian, and shelved or suppressed alarms that vanish from the export. A metric computed from incomplete history is a finding about the data system first.

## Benchmarks commonly cited

The following values are widely quoted from ISA-18.2 and EEMUA 191 guidance. Treat them as starting points for the site philosophy, not as pass/fail law:

| Metric, per operator position | Commonly cited guidance |
| --- | --- |
| Average annunciated alarms | About 1 per 10 minutes (about 6 per hour, 150 per day) very likely acceptable; about 2 per 10 minutes (12 per hour, 300 per day) maximum manageable |
| Alarm flood | More than 10 new alarms in 10 minutes; time in flood below about 1% |
| Peak load | 10 or fewer alarms in any 10-minute period |
| Top-10 contribution | The 10 most frequent alarms contribute about 1-5% of total activations at most |
| Chattering and fleeting alarms | Zero, each occurrence with a fix |
| Stale/standing alarms | Fewer than 5 active for more than 24 hours on any day |
| Priority distribution | About 80% low, 15% medium, 5% high for a three-priority scheme |
| Unauthorised suppression or attribute changes | Zero |

A system far from these values is not fixed by arguing with the benchmarks. It is fixed alarm by alarm, starting with the largest contributors.

## Diagnose by pattern, not by count alone

- **Bad actors:** rank alarms by activation count. In an unmanaged system a short list usually creates a large share of all annunciations. Work the list in order; re-rank after each fix round.
- **Chattering:** repeated activation and return to normal in quick succession, often three or more times within a minute. Usual causes: setpoint inside normal noise, missing or too-small deadband, no on/off delay, failing instrument. Fix the signal or the settings; never train operators to ignore it.
- **Fleeting:** activation that clears before any operator action is possible. Question whether it is an alarm at all; if it is, engineer delay or deadband so it annunciates only when action is still useful.
- **Stale/standing:** continuously active for more than 24 hours. Each one needs an owner and a plan: real unresolved abnormality, wrong setpoint for current operation, failed instrument, or an alarm that should be state-suppressed or removed through the site process.
- **Flood groups:** many alarms from one root cause during an upset. Identify the first-out alarm and the consequential chain. Remedies are rationalisation, state-based suppression by design, and priority discipline, not faster acknowledgement.
- **Shelved and out-of-service inventory:** count, age, reason and authorisation. Repeated shelving of the same alarm is a bad-actor signal. Ageing out-of-service alarms are hidden risk.
- **Priority inflation:** if a large share of activations is high priority, priority has stopped carrying information. Re-derive priority from consequence and response time in rationalisation.

## Fix order that earns operator trust

1. **Safety and meaning first:** alarms with no operator action, duplicates and permanently active alarms. Reclassify or remove through management of change.
2. **Top bad actors:** the highest-count alarms, whatever their pattern. Each fix is verified in history after implementation.
3. **Chattering and fleeting:** deadband, delay, setpoint or instrument repair, checked against process dynamics so genuine detection is not delayed beyond the available response time.
4. **Stale alarms:** owner, cause and dated plan for each; none left as decoration.
5. **Flood design:** state-based suppression for known operating modes, first-out presentation, and consequential-alarm treatment designed and tested, not improvised.
6. **Priority repair:** redistribute using consequence and response time; protect the meaning of high priority.
7. **Sustain:** monthly KPI review per console, bad-actor list with owners, shelving review, and audit of changes against the master alarm database.

## Audit

An alarm audit checks the system and the work process, not only the numbers:

- philosophy exists, is current, and matches configured practice;
- master alarm database and running configuration agree, with no unauthorised attribute changes;
- shelving is time-limited, reasoned, visible and reviewed; out-of-service alarms are authorised and ageing is controlled;
- packaged-equipment alarms are rationalised to the same philosophy;
- metrics are produced per console on a fixed cadence and acted on, with owners and dates;
- operators are trained on documented alarm actions, and response actions are feasible in the available time;
- changes since the last audit went through management of change and were tested end to end.

## Common mistakes

- Reporting plant-wide averages that dilute one overloaded console.
- Counting acknowledgements or event lines as alarms, inflating or hiding the real rate.
- Quoting the daily average while ignoring flood peaks and time in flood.
- Fixing alarms in tag order instead of load order.
- Adding deadband or delay without checking that detection still leaves time to respond.
- Shelving as a permanent fix, or suppressing by design without documentation and testing.
- Declaring victory after configuration changes without re-measuring the same metrics.

## Limits and open questions

- Benchmarks are guidance from ISA-18.2 and EEMUA 191 as publicly summarised; the site philosophy sets binding targets after operator-workload assessment.
- Alarm response performance also depends on HMI design, procedures, staffing and training, which metrics alone do not capture.
- Advanced or predictive alarming needs dedicated validation; it is not a substitute for rationalisation.

## Sources

- International Society of Automation (ISA), ANSI/ISA-18.2-2016, *Management of Alarm Systems for the Process Industries*. https://www.isa.org/standards/catalog?delta=20&start=5
- International Society of Automation (ISA), "From Alarm Floods to 'Highly Protected' Status". https://www.isa.org/web/acom/article/from-alarm-floods-highly-protected-status
- Engineering Equipment and Materials Users Association (EEMUA), Publication 191, *Alarm Systems: A Guide to Design, Management and Procurement* (benchmarks as commonly cited in public summaries).
- General alarm-management literature, including Hollifield and Habibi, *Alarm Management: A Comprehensive Guide* (ISA), used for topic identification only; principles rewritten and cross-checked against the sources above.
