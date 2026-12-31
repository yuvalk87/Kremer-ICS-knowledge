# BP Texas City: Process Safety Lessons for Control Engineers

- **Area:** case studies / process safety / functional safety
- **Scope:** Lessons from the 23 March 2005 explosions and fires at the BP America Refinery in Texas City, Texas, as summarized in the U.S. Chemical Safety Board investigation digest cited below, focused on level indication, instrumentation integrity, alarms and operator support, relief and disposal design, and safety culture. This was a process safety failure, not a cyber incident.
- **Reviewer:** Kremer ICS Academy
- **Date or period:** 23 March 2005; investigation digest published March 2025 for the 20th anniversary
- **Industry:** Petroleum refining
- **System or process:** Refinery unit startup involving a distillation tower, emergency relief valves, and a blowdown drum with a stack open to the atmosphere
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the facts, findings, and recommendations stated in the Chemical Safety Board digest; the digest is a summary of the Board's completed investigation, and detailed sequence-of-events material beyond the digest is not relied on here

## What happened

On 23 March 2005, during a unit startup at the BP Texas City Refinery, a distillation tower was overfilled with flammable hydrocarbon liquid. The overfill triggered the opening of three emergency relief valves protecting the tower from high pressure. Flammable liquid discharged into a disposal blowdown drum whose stack was open to the atmosphere. The drum rapidly overfilled, liquid released in a geyser-like discharge from the stack, and explosions and fires followed. The Chemical Safety Board (CSB) digest records 15 deaths, 180 injuries, and significant economic losses, and describes the tragedy as one of the most serious incidents the Board has investigated.

All of the fatalities and many serious injuries occurred in or around nine contractor trailers located near process areas, as close as 121 feet from the unit where the incident occurred, a unit that contained large quantities of flammable hydrocarbons and had a long history of releases, fires, and other safety incidents. The Board issued 26 safety recommendations to nine entities. By the time of the 2025 digest, 25 had been closed successfully and one, addressed to the federal Occupational Safety and Health Administration, remained open.

This was not a single equipment failure. Causes included organizational deficiencies at all levels, ineffective safety oversight, and budget cuts affecting turnarounds, safety meetings, fire drills, and training. Fatigue likely contributed: some key employees had worked 12-hour shifts for up to 39 consecutive days. Management of change was not conducted for budget cuts, staff reductions, and organizational changes.

## Why it matters

Texas City shows why process safety and instrumentation cannot be separate disciplines. Recommendations to the refinery include multiple level indicators and automatic controls to prevent overfilling, material balance displays, maintained and tested instrumentation, repair before startups, extra board staffing, knowledgeable supervision, and current startup procedures. Those are control engineering deliverables with safety consequences.

The relief valves opened to protect the tower, and the disposal route then created the release. A protection layer must be assessed as a complete path, through to where relieved material goes, under credible worst-case liquid relief.

Trailer siting, safer discharge, process safety indicators, fatigue prevention, culture, and organizational change management describe the system that decides whether good instrumentation is funded, maintained, and believed.

## Contributing factors

Confirmed in the CSB digest:

- A distillation tower was overfilled during startup, relief valves discharged flammable liquid to an atmospheric blowdown drum and stack, the drum overfilled, and the resulting release exploded and burned, killing 15 people and injuring 180.
- Occupied contractor trailers were sited close to the hazardous unit, and all fatalities occurred in or around those trailers.
- Organizational and safety deficiencies existed at all levels; budget cuts impaired process safety performance in operator training, board operator staffing, and mechanical integrity, and audits and correspondence showed those effects.
- Worker fatigue likely contributed, with some key personnel working 12-hour shifts for up to 39 consecutive days.
- Management of change was not conducted for budget cuts, staff reductions, and organizational changes.
- Industry at the time typically relied on personal safety indicators, such as slip, trip, and fall injuries, rather than indicators that could help prevent catastrophic failures.

Interpretation: read the recommendations as a failure map. When indication, maintenance, staffing, supervision, and procedures are weak together, the operator becomes the only protection layer during startup, when the process is least forgiving.

## Lessons for engineers

1. **Prevent overfill with independent, visible level protection.** Ensure distillation towers and similar vessels have effective instrumentation and control to prevent overfilling, such as multiple level indicators and appropriate automatic controls, as the CSB recommended. Independence matters: shared taps, shared transmitters, or a single display value repeated in three places is not redundancy. Where hazard analysis credits a high-level trip, design, proof test, and manage it as a safety instrumented function. See [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md) and [`sensors-transmitters-and-measurement.md`](../control-systems/sensors-transmitters-and-measurement.md).
2. **Show material balance, not only a level number.** Configure control board displays to clearly indicate material balance for distillation towers. During startup, operators need to see what is entering, what is leaving, and whether inventory is accumulating, with trends and totals that make a rising inventory obvious even if one indication is wrong. Display design is a safety barrier. See [`isa-101-hmi-design.md`](../hmi-scada/isa-101-hmi-design.md).
3. **Treat alarms as a designed operator support system.** The digest does not publish an alarm-by-alarm account, and this entry does not invent one. The engineering lesson that follows from its recommendations on indication, staffing, training, and procedures is that high-level and abnormal-condition alarms must be rationalized, prioritized, tested, and few enough to act on during startup. An alarm that is routinely shelved, bypassed, or lost in a flood is not a protection layer. See [`alarm-management.md`](../hmi-scada/alarm-management.md) and [`alarm-performance-metrics-and-audit.md`](../hmi-scada/alarm-performance-metrics-and-audit.md).
4. **Maintain, test, and repair safety-related instrumentation before startup.** Establish an equipment database capturing testing, inspection, repair, and work order history; analyze repair trends and adjust maintenance and testing intervals; and require repair of malfunctioning process equipment prior to unit startups. A startup checklist that permits known failed level indication or defeated trips transfers risk to the shift without recording the decision. See [`management-of-change-and-bypasses.md`](../control-systems/management-of-change-and-bypasses.md).
5. **Assess relief and disposal as one system, including liquid overfill.** Identify overfilling as a potential hazard when selecting and designing pressure relief and disposal systems, size disposal equipment for credible worst-case liquid relief, and use inherently safer alternatives such as flare systems where atmospheric discharge could create a flammable vapour cloud explosion risk. The digest records that industry guidance was revised to address each of these points.
6. **Staff and supervise hazardous phases as engineered barriers.** Require additional board operator staffing during startup, ensure hazard reviews address staffing during startups, shutdowns, and unit upsets, and require knowledgeable supervisors or technically trained personnel to be present during especially hazardous phases. Improve operator training with face-to-face instruction by people with process-specific knowledge and training on abnormal situations, including simulators or similar tools. Fatigue limits belong in the same design conversation, since the digest concludes fatigue likely impaired performance.
7. **Site people away from the hazard.** Occupied trailers and temporary structures must be placed safely away from hazardous process areas, with safety analyses that protect occupants from explosion, fire, and toxic hazards.
8. **Measure process safety, and manage organizational change.** Use leading and lagging process safety indicators rather than personal injury rates alone, encourage incident and near-miss reporting without fear of retaliation, track corrective actions to closure, and communicate lessons learned. Apply management of change to organizational, personnel, and policy changes, including staffing levels, experience mix, and budget cuts, because the digest concludes the disaster would have been less likely if those implications had been assessed.

## What remains uncertain

The source used here is the CSB's 2025 investigation digest, a plain-language summary of its completed investigation, not the full investigation report. It therefore supports the facts, findings, and recommendations stated above, but not a minute-by-minute reconstruction, individual instrument failure details, or alarm sequence claims, and none are made here. One CSB recommendation, that the federal process safety management standard require management of change for organizational changes, remained open at digest publication. The lessons for control engineers do not depend on unresolved detail: independent level protection, material balance indication, maintained instrumentation, complete relief paths, staffed and supervised startups, safe siting, and a management system that measures process safety are established by the digest itself.

## Sources

- U.S. Chemical Safety and Hazard Investigation Board (CSB), "Investigation Digest: The 20th Anniversary of the 2005 Fatal BP America Refinery Explosion in Texas City, TX", March 2025. https://www.csb.gov/assets/1/6/CSB_BPTC_Investigation_Digest_v3_(004).pdf
- Repository references: [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md), [`alarm-management.md`](../hmi-scada/alarm-management.md)
