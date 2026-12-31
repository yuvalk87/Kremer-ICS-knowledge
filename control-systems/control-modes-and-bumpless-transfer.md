# Control Modes and Bumpless Transfer

- **Area:** control systems
- **Scope:** Manual, automatic, cascade, local and remote operation of regulatory loops; mode arbitration, output and setpoint tracking, initialization, windup interaction, and transfer on mode change, restart and redundancy switchover. Supports engineering and operations decisions; it does not replace site procedures, hazard analysis, applicable law, vendor documentation for the exact platform and version, or the responsible engineer's judgment.
- **Standard or source edition:** No single governing standard is claimed for mode names or priorities. Terminology and examples come from the manufacturer documentation cited below. No clause-level requirement from a paid standard is asserted.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the mode, tracking and arbitration concepts as documented by the cited manufacturers; medium for any specific priority order, restart state or switchover behaviour, which depends on platform, library, version and configuration and must be verified on the installed system.
- **Reviewer:** Kremer ICS Academy

## Summary

A control mode answers two questions: where the setpoint comes from, and who writes the output. Bumpless transfer changes that answer without an output step the process did not ask for. Most mode problems are state problems, not tuning problems: an inactive, upstream or standby controller holds stale setpoint, output or integral state that becomes visible when ownership changes. Tracking, initialization and anti-windup keep inactive state aligned with the live process.

For cascade structure selection see [advanced-regulatory-control.md](advanced-regulatory-control.md); for redundant-controller architecture and proof testing see [controller-redundancy-and-high-availability.md](controller-redundancy-and-high-availability.md).

## Key concepts

### Modes: setpoint source and output source

Names vary between platforms, so define modes by function, not by label alone.

- **Manual:** an operator or program writes the output directly; the PID does not calculate it. NI's FOUNDATION Fieldbus documentation describes manual in those terms, and automatic as using a local setpoint in the normal algorithm.
- **Automatic with local setpoint:** the PID calculates the output from a setpoint entered at the loop. "Local" describes the setpoint source, not the controller's location.
- **Cascade:** the PID calculates the output, but its setpoint comes from another controller, typically a primary loop. Siemens calls this automatic mode with external setpoint.
- **Remote setpoint / remote cascade:** a supervisory host writes the setpoint. In FOUNDATION Fieldbus terms documented by NI, remote cascade (RCas) propagates a host value to the setpoint, while remote output (ROut) lets the host set the output directly, bypassing the PID.
- **Local versus remote:** a setpoint-source distinction on top of auto. Yokogawa's UT750 specification offers local/remote switching with optional bumpless tracking (local setpoint made equal to remote on switching back) or without it (step to the stored local value).
- **Hand, override, forced, out of service:** the algorithm does not own the output. Rockwell Automation's PPID therefore separates loop mode (manual, auto, cascade, cascade/ratio) from command source (hand, maintenance, override, external, program, operator).

*Field guidance:* document both axes. "In auto" alone does not say who may change the setpoint or take the loop to manual.

### Mode arbitration and priority

When several sources can command a loop, arbitration decides which wins, and the order is not universal.

- Rockwell Automation documents PPID command-source priority, highest to lowest: hand, out-of-service, maintenance, override, external, program locked, program, operator locked, operator. In hand it tracks field feedback and does not compute the output change.
- Siemens' SIMATIC PCS 7 cascade example: primary manual outranks tracking caused by the secondary; forced output from external logic, such as emergency shutdown, is highest. In an older library tracking outranked manual, so the operator could not run that controller manually while tracking was active.
- Yokogawa's UT750 specification gives external contact switching priority over front-key operation.
- In the FOUNDATION Fieldbus model documented by NI, a block has target, actual, permitted and normal modes; actual can differ from target. Remote modes can shed to a higher-priority mode, auto or manual if the remote value stops updating within the shed time; some options prevent automatic return.

*Interpretation:* priority is a design decision, not a silent default. Whether tracking outranks manual, or a remote application may retake a loop after communications loss, must be specified, displayed and tested. Actual-versus-target mismatch must be clearly indicated.

### Output tracking and initialization

Tracking keeps an inactive or upstream controller aligned with live downstream state.

- **Primary tracking in cascade:** when the secondary leaves cascade (manual, local, saturated, failed measurement), the primary output must track the secondary setpoint or process value, so cascade recloses without a step and the primary integral does not wind up against a loop that is not listening. Siemens requires primary tracking in that condition; Rockwell Automation provides initialization/windup signals between loops and external output tracking when the inner loop is unavailable; Yokogawa warns that without secondary setpoint feedback, switching to cascade changes the setpoint abruptly.
- **Initialization:** on first execution, mode entry or request, state is set from a defined value: actual output, downstream setpoint, hand feedback or preset. Rockwell Automation documents initialization from output feedback or a secondary setpoint, and power-up initialization clearing owner/override/maintenance and operator/program/external commands and resetting timers.
- **Inactive-setting tracking:** inactive owners' setpoint/ratio values are copied back from the active value so ownership change does not step the setpoint (documented by Rockwell Automation for PPID and Yokogawa for remote-to-local).

*Field guidance:* tracking secondary setpoint and process value differ; in manual the setpoint may be stale while the process value is live. Choose deliberately and test reclosing from manual, local auto and saturation.

### Setpoint tracking

- **Setpoint tracks process value in manual:** when configured, transfer to auto/cascade starts near zero error instead of driving toward an old target. Rockwell Automation documents this option, active only with good process value and no shed condition. It discards the previous target; operators must know that.
- **Shed setpoint:** on interlock or bad values, hold the last setpoint, move it to the process value, or move it to a configured safe value — all three are PPID configuration choices, with shed taking precedence.
- **Ramping** turns an unavoidable setpoint step into a controlled move; it does not repair wound-up integral or stale output.

### Bumpless transfer and windup interaction

Bumpless means no output step at transfer beyond an agreed, tested limit — not that the process will not move afterwards toward a different setpoint.

Mechanisms include velocity (incremental) PID, output initialization from feedback, and setpoint/inactive-setting tracking. Rockwell Automation states its velocity form supports bumpless gain change and manual-to-auto/cascade transfer, while a position-form option without bumpless manual-to-auto transfer exists for proportional-only configurations. Such a loop has no integral state to absorb the operating point, so transfer needs explicit offset/initialization, as Siemens also notes for proportional-only secondaries.

Windup is integral accumulating while the output cannot act: saturation, secondary not in cascade, selector not selected, final element at a limit, or manual with persistent error. Anti-windup must cross loop boundaries:

- Block/back-calculate the primary integral at secondary output limits, in the correct direction; Siemens notes it reverses for a negative-gain secondary.
- Pass windup-high/low status from secondary to primary (Rockwell Automation), plus internal anti-windup at own output limits.
- Match ranges: Siemens notes primary output range must match secondary setpoint range, or the primary winds up against an unseen clamp.

### Restart and redundancy switchover

Restart and switchover are mode transfers under stress; the resulting state must be engineered per loop.

- **Restart:** Rockwell Automation documents PPID power-up options: configured mode/setpoint/output, or retain last power-down state (manual outranks auto/cascade if several modes are set). *Field guidance:* retain-last suits a brief dip, configured manual/safe output a cold start, configured auto unattended recovery. Decide per loop from the start-up hazard review.
- **Switchover:** the standby must hold current mode, setpoint, output and integral state, not only configuration. Emerson describes bumpless DeltaV controller switchover; that is an attributed vendor claim, not a property of redundancy in general. See [controller-redundancy-and-high-availability.md](controller-redundancy-and-high-availability.md). Test that loops keep their modes and outputs do not step or shed silently.

## Practical guidance

1. Write a mode matrix per loop class: permitted modes, command sources, priority, actual-versus-target indication, behaviour on bad measurement, communications loss and restart.
2. Configure tracking explicitly (primary, setpoint-in-manual, inactive settings).
3. Wire and test windup signals across cascade/selector/override boundaries, both directions.
4. Test transfers, not only steady control: manual-auto, auto-cascade, cascade-local and back, remote-local, hand takeover/return, override, restart, switchover; record output step and indication.
5. Trend time in each mode; a loop kept in manual/local is reporting a measurement, valve, tuning or trust problem.

## Common mistakes

- Assuming mode names and priorities are identical across platforms, libraries or versions.
- Closing cascade without primary tracking, stepping the secondary setpoint to a stale primary output.
- Enabling setpoint tracking in manual without telling operators the previous target is discarded.
- Anti-windup inside each loop but no windup signal between loops.
- Remote setpoint or output with no shed behaviour, timeout or return rule.
- Restart state left at a default nobody chose for the process.
- Calling switchover bumpless from a datasheet claim without a witnessed transfer test under load.

## Limits and open questions

- No clause-level requirement from any paid standard is asserted; names, priorities, shed options and restart defaults must be verified for the exact platform, library and version installed.
- Batch equipment modes, safety instrumented functions and burner-management overrides follow their own design and approval processes and are outside this entry.
- Acceptable output step, shed times and restart states are process-specific values from hazard and operability review, not generic numbers.

## Sources

- NI, "FOUNDATION Fieldbus Operational Modes" (auto, cascade, manual, out of service; target, actual, permitted, normal). https://www.ni.com/en/support/documentation/supplemental/06/foundation-fieldbus-operational-modes.html
- NI, "Fieldbus Parameters (in alphabetical order)" (remote cascade/output, mode shedding, back-calculation). https://www.ni.com/en/support/documentation/supplemental/06/fieldbus-parameters--in-alphabetical-order-.html
- Rockwell Automation, "Process Proportional + Integral + Derivative (PPID)", Studio 5000 Logix Designer documentation (modes, command-source priority, tracking, anti-windup, power-up). https://www.rockwellautomation.com/en-pl/docs/studio-5000-logix-designer/38-03/contents-ditamap/instruction-set/plantpax-instructions/ppid.html
- Rockwell Automation, "Enhanced PID (PIDE)", Studio 5000 Logix Designer documentation (initialization, hand feedback, cascade windup signals). https://www.rockwellautomation.com/en-gb/docs/studio-5000-logix-designer/39-00/contents-ditamap/instruction-set/process-control-instructions/pide.html
- Siemens, "Configuration of Cascade Control", SIMATIC PCS 7 V10.0 application example, Entry ID 43033319, V3.0, 10/2024 (tracking, priorities, integrator blocking). https://cache.industry.siemens.com/dl/files/319/43033319/att_1302120/v2/43033319_cascadectrl_PCS_7_V100_DOC_V3_0_en.pdf
- Yokogawa, "Model UT750 Digital Indicating Controller", General Specifications GS 05D01B02-01E, 5th edition, 2013 (auto/manual, remote/local, cascade switching; contact priority; tracking option). https://web-material3.yokogawa.com/GS05D01B02-01E.pdf
- Yokogawa, "Is remote input required on the cascade primary controller when performing cascade control with two controllers?" https://www.yokogawa.com/library/resources/faqs/ns-faq-ut-2118-setting/
- Emerson, "DeltaV Data Centers" (vendor description of redundancy and bumpless switchover; attributed claim). https://www.emerson.com/en/automation-systems/deltav/deltav-data-centers
