# Management of Change and Bypasses in Control Systems

- **Area:** control systems
- **Scope:** Changes to process control, instrumentation, alarms, interlocks and operating procedures in process plants, with emphasis on temporary changes and bypasses. Supports engineering and operations decisions; it does not replace site procedures, hazard analysis, applicable law or the responsible engineer's judgment.
- **Standard or source edition:** OSHA Process Safety Management, 29 CFR 1910.119, paragraph (l) for covered processes; CCPS guidance on management of change. Other jurisdictions and company standards may impose equivalent or stricter duties.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for the management principles; medium for any site-specific approval levels, time limits or forms, which must follow local procedures.
- **Reviewer:** Kremer ICS Academy

## Summary

Management of change is the disciplined process of reviewing, authorizing, communicating, implementing and closing a change before the plant is operated in a condition different from the one that was designed and assessed. A bypass — temporarily defeating, forcing, shelving or otherwise impairing a measurement, alarm, interlock, trip or control function — is a change, not an informal operating convenience. This entry explains what counts as a change, why temporary changes are the highest-risk category, and which controls must surround any bypass: prior approval, documented risk assessment, compensating measures, a fixed expiry, visible status, shift communication and verified restoration.

> This entry describes how to govern bypasses. It does not provide instructions for defeating safety functions. Where a safeguard is impaired, the site procedure and the responsible engineer govern.

## Key concepts

### What counts as a change

A change is any departure from the approved design, configuration, procedure or operating envelope that is not a replacement in kind. In control and instrumentation this includes, for example:

- New or modified control logic, setpoints outside the approved range, alarm limits, alarm shelving rules, or interlock/trip settings.
- Substitution of an instrument, valve, controller or software version with different range, failure mode, response, materials or functionality.
- Forcing a value, placing a loop in manual for an extended period as a workaround, or operating with a failed measurement.
- Temporary hoses, jumpers, blinds, spades or utility connections that alter how the process can behave.

**Replacement in kind** means the replacement meets the original specification in all aspects relevant to safety and function. If equivalence has to be argued rather than demonstrated from the specification, treat it as a change and review it.

### Permanent, temporary and emergency changes

- **Permanent change:** intended to remain. It requires full review, updated drawings and procedures, training and close-out.
- **Temporary change:** intended to be reversed by a stated date. It requires the same hazard review as a permanent change, plus an expiry date, a named owner for restoration and active tracking until the original condition is verified.
- **Emergency change:** made urgently to prevent or limit an imminent hazard. It is not a shortcut for production convenience. CCPS guidance stresses using emergency MOC sparingly, obtaining senior approval, communicating across shifts, and completing the full review as soon as possible afterwards — normally by the next regular working day plus the time needed to process a normal MOC. An emergency change should be reversed when no longer needed; if it must remain, it becomes a normal temporary or permanent MOC.

### Bypass, override, shelving and impairment

Sites use different words; define them locally and use them consistently.

- **Bypass / override:** a function is deliberately prevented from acting, for example during maintenance, testing or a proven spurious trip investigation.
- **Impairment:** a safeguard is unavailable or degraded, whether planned or discovered. Fire and gas, relief, trip and other protective systems often have a formal impairment process.
- **Forced / substituted value:** the control system uses a value that is not the live measurement. Operators must be able to see that it is substituted.


### Compensating measures

When a safeguard is impaired, risk must be controlled another way, or the operation must be restricted or stopped. Compensating measures can include reduced throughput or inventory, tighter operating limits, additional independent monitoring, increased manning or watchkeeping, restricting simultaneous activities, or shutting down the affected operation. A compensating measure that depends on the same failed measurement, the same person noticing the same alarm, or an untested manual action is weak and must be challenged in review.

## Practical guidance

### Before any change

1. **Describe the change precisely.** What is changing, from what approved state, to what new state, for how long, and why? Attach marked-up drawings, logic or cause-and-effect excerpts as applicable.
2. **State the technical basis.** Calculations, vendor data, test results or operating experience that show the new state is sound.
3. **Assess safety and health impact.** Which hazards, safeguards, alarms, trips and operating limits are affected? What happens on failure of the change itself? Is a hazard review (for example HAZOP or what-if) required by site rules?
4. **Define authorization.** Who may approve, at what level, given the risk and duration? Approval precedes implementation, except for a genuine emergency handled under the emergency route.
5. **Update procedures and information.** Operating, maintenance and emergency procedures, drawings, loop files, alarm database, cause-and-effect charts and process safety information must describe the plant as it will actually be.
6. **Train and communicate before start-up.** OSHA 1910.119(l) requires that affected employees be informed of and trained in the change before start-up of the affected part of the process. Shift handover must carry active temporary changes and bypasses explicitly.
7. **Plan verification and close-out.** How will correct implementation, testing and — for temporary changes — restoration be proven and recorded?

These points mirror the five considerations OSHA requires MOC procedures to address before a change: technical basis, impact on safety and health, modifications to operating procedures, the necessary time period, and authorization requirements.

### Governing a bypass specifically

- **Approve before applying**, at the level the site procedure assigns to that safeguard and duration. Record who approved, when, and on what risk basis.
- **Time-box it.** Every bypass has an expiry date and time. Extension requires fresh justification and re-approval at the same or higher level; silent rollover is not permitted.
- **Make it visible.** Use the control system's bypass/override indication, a bypass register reviewed each shift or daily, and field tagging where site rules require it. A bypass that only exists in one person's memory does not exist as a controlled state.
- **Limit simultaneous impairments.** Review combinations: several individually acceptable bypasses can together remove independent layers of protection for the same scenario.
- **Provide compensating measures** and state them in the approval, with owners. If no adequate compensation exists, restrict or stop the operation.
- **Test on restoration.** Removing a bypass is not complete until the function is proven back in service — measurement live, alarm/trip path tested as procedure requires, indications normal — and the register is cleared by an authorized person.
- **Audit the register.** Overdue bypasses, repeated extensions and recurring bypasses of the same function are management signals: fix the root cause (instrument reliability, spurious trips, procedure or design) instead of normalizing the workaround.



## Common mistakes

- Treating a bypass as "only temporary" and therefore exempt from review. Temporary changes need the same hazard review, plus expiry and restoration control.
- Letting a temporary change become permanent by neglect — the classic failure mode behind many incident investigations.
- Using emergency MOC for schedule or production pressure, repeatedly, until it becomes the normal route.
- Approving a bypass without compensating measures, or with compensation that shares the failed element.

## Limits and open questions

- This entry is a governance summary, not a site MOC procedure. Approval levels, maximum bypass durations, impairment rules for specific protective systems and legal duties vary by jurisdiction, industry and company.

## Sources

- Occupational Safety and Health Administration (OSHA), "1910.119 — Process safety management of highly hazardous chemicals", paragraph (l), Management of change. https://www.osha.gov/node/45918
- Center for Chemical Process Safety (CCPS), AIChE, "Management of Change Key Principles" (emergency MOC, temporary changes, communication and expiry). https://www.aiche.org/sites/default/files/html/ccps/3028311/V1/files/basic-html/page18.html
- Center for Chemical Process Safety (CCPS), AIChE, "Management of Change Key Principles", continued (approval, time limits, shift communication). https://www.aiche.org/sites/default/files/html/ccps/3028311/V1/files/basic-html/page19.html
- Center for Chemical Process Safety (CCPS), *Guidelines for the Management of Change for Process Safety*, Wiley, 2008 (book; cited for the MOC framework, no text reproduced).
