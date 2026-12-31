# Motor, Pump and Drive Control Patterns

- **Area:** control systems
- **Scope:** Practical patterns for motor starters, variable-frequency drives (VFDs) and pumps: duty/standby and lead/lag operation, alternation, proof of running, failure detection, local/remote control and restart after a power dip. It does not replace electrical design codes, equipment manuals, site procedures, hazard analysis or the responsible engineer's judgment.
- **Standard or source edition:** IEC 60947-4-1:2023, IEC 60947-4-2:2020 with Amendment 1:2024, and IEC 61800-2:2021, verified by title, scope and status in the official IEC catalogue only; these are paid standards, the licensed texts were not read, and no clause-level requirement is claimed. OSHA 29 CFR 1910.147 for control of hazardous energy.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for cited IEC scopes, OSHA scope and manufacturer functions named; medium for the labelled-interpretation patterns, to be adapted to process, equipment and site rules.
- **Reviewer:** Kremer ICS Academy

## Summary

A motor pattern answers five questions: who may start and stop the machine, what proves it is running, what happens when it does not respond, which machine runs when several can do the job, and what happens when power returns. Writing them in the control narrative, not only in code, prevents "running" that only proves a command was sent, a standby pump silently unavailable, and every motor restarting at once after a dip.

> Patterns labelled **interpretation** are field practice, not standard requirements.

## Starting methods

Per the IEC catalogue, IEC 60947-4-1:2023 covers electromechanical contactors and motor-starters, including motor protective switching devices, up to 1 000 V AC or 1 500 V DC; IEC 60947-4-2:2020 (Amendment 1:2024) covers semiconductor motor controllers, starters and soft-starters up to 1 000 V AC; IEC 61800-2:2021 covers adjustable-speed AC power drive systems, including power conversion and the means for control, protection, monitoring and measurement, with the AC motors.

**Interpretation.** The families differ in what the controller can command and observe. A direct-on-line starter is binary: start/stop out, auxiliary contacts and protection status back; the starting transient is a property of motor and load. Reduced-voltage starting (star-delta, soft starter) is binary in steady state with a managed transition; state what happens if the transition does not complete, since a motor left in a starting configuration is a fault, not a slow start. A VFD is continuous: speed reference, ramps, limits and stop mode are control decisions, and its many reported states (ready, running, at reference, faulted) must each be defined where logic uses them — "drive running" is not "pump delivering flow". Name the protective functions that can stop the machine independently of the control system, and make a trip look different from a normal stop, or it will be restarted without investigation.

## Proof of running, discrepancy detection

**Interpretation.** Proof of running is a ladder:

1. **Command echoed** — output on; proves nothing about the field.
2. **Starter/drive state** — auxiliary contact closed or drive running; proves the power device responded, not that the shaft turns or liquid moves. A sheared coupling or closed discharge valve passes this test.
3. **Electrical evidence** — current, or drive frequency and torque, in an expected band. Near-zero or far-above-band current are both diagnostic.
4. **Process evidence** — flow, discharge pressure or level response from this machine. Only this proves the machine is doing its job, so use it for changeover decisions where the process consequence matters.

Failed-to-start detection compares command with a chosen rung inside a time window: no proof in time means declare failure, alarm it as a failure, limit further automatic attempts, and start the standby where one exists. Failed-to-stop is the mirror image and at least as important: proof persisting after a stop command means treat the machine as running until proven otherwise. Set timers from commissioning observations, with margin; record the basis. See [`alarm-management.md`](../hmi-scada/alarm-management.md) and [`sensors-transmitters-and-measurement.md`](sensors-transmitters-and-measurement.md).

## Duty/standby, lead/lag and alternation

**Interpretation.** Duty/standby: one machine carries the load, the other takes over on failure or on demand the duty machine cannot meet (for example low discharge pressure with the duty pump running). State the triggers and whether a failed machine locks out pending inspection or may return automatically. Lead/lag: machines share a varying load, the lead modulating or running first, lag machines staging on demand thresholds with hysteresis and delays both ways, or they short-cycle around one setpoint.

Manufacturers implement versions of this inside drive systems. Schneider Electric documents multipump control where one variable-speed pump regulates to a process value while fixed-speed pumps start and stop through contactors as demand changes, with alternation to distribute operating hours. ABB documents multi-pump control staging pumps one by one as demand rises and falls, ordered by efficiency class or runtime balance. These are examples, not recommendations; the logic often lives in the PLC or DCS. State which device owns the decision — two owners will disagree.

**Alternation — interpretation.** Alternating the lead equalizes wear and proves the standby works. Bases include runtime, starts, schedule, or a combination; Schneider Electric's runtime cycling starts the available pump with the lowest running time first and stops the highest-runtime pump first. Balance on what wears the machine (starts may matter more than hours); never alternate onto an unavailable machine — isolated, tripped, selector not in auto, or failed last start must remove it from rotation, visibly; define behaviour if the running machine fails mid-alternation and whether changeover overlaps to avoid a pressure dip; keep counters visible and non-volatile, since a counter resetting on controller restart destroys the basis. Check common causes — shared supply, header or controller — before claiming redundancy.

## Local/remote control stations

**Interpretation.** Answer precedence per machine, in writing:

- **Mode visibility:** local/off/remote-auto selector state must show in the field and the control room, or a machine ignoring remote commands will be diagnosed as a control-system fault.
- **Stop precedence:** define which stops act in which mode. A common pattern: local stop and hardwired emergency stop act regardless of mode; starts act only from the selected source. Test it rather than assuming wiring matches narrative.
- **Mode transfer:** define what happens to a running machine when the selector moves, and whether an already-present start in the newly selected source can start it without fresh operator action — unexpected start on transfer is a recurring incident pattern.
- **Availability display:** distinguish "not available — local/off" from "faulted".

Include drive keypads in the same table; three sources with pairwise rules is how contradictory behaviour is built.

## Maintenance isolation awareness

OSHA 1910.147 covers servicing and maintenance where unexpected energization, start-up or release of stored energy could injure employees, requiring a program and procedures for lockout/tagout devices on energy-isolating devices and otherwise disabling equipment against unexpected start-up. Other jurisdictions impose their own duties; the site procedure governs.

**Interpretation.** Control features are not isolation. A software stop, selector, drive inhibit or removed permissive can be reversed by another person, program or power cycle. Safe-torque-off prevents the drive generating motor torque, but ABB's manual states it does not disconnect voltage from main and auxiliary circuits; it is a functional-safety feature, not an isolator. Stored energy — pressurized lines, liquid back-driving a pump through a leaking check valve, a charged DC bus — belongs in the site isolation procedure. The control system should show it unavailable, remove it from rotation, suppress nuisance alarms, and record who declared it so. Temporary defeat of an interlock or trip is a bypass under [`management-of-change-and-bypasses.md`](management-of-change-and-bypasses.md); where a trip is part of a safety instrumented function, [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md) applies instead.

## Restart after a power dip

**Interpretation.** Decide per machine beforehand: automatic restart, operator restart only, or automatic only if the interruption was shorter than a defined time. This is a process decision, not a drive default. Weigh the first seconds after restart, people nearby, and simultaneous restart of many motors; stagger with per-machine delays where simultaneity is unacceptable.

Manufacturers document the automatic functions with warnings. ABB documents automatic restart after a short supply failure, warns to ensure no dangerous situations can occur before activating automatic fault reset or restart because operation continues after a fault or supply break, and states the installation must then be clearly marked, for example "THIS MACHINE STARTS AUTOMATICALLY". Siemens documents SINAMICS G120 automatic-restart modes, including after line-supply failure, and flying restart — starting into an already rotating motor — which matters for pumps still spinning or back-driven when power returns.

Guard two failure modes: a maintained start command (selector left in "run", output held through the dip) restarting a machine believed stopped — define maintained versus momentary starts and what a power cycle does to each; and unlimited automatic attempts — count, limit and lock out with an alarm, so a persistent fault is not restarted indefinitely and protection is not silently defeated.

## Pump-specific protections

The U.S. Department of Energy / Hydraulic Institute sourcebook notes that suction and discharge recirculation, associated with cavitation-like damage, usually result from operating a pump at too low a flow, and many pumps therefore carry a minimum-flow rating. **Interpretation:** state minimum-flow protection (recirculation line, VFD minimum speed, low-flow alarm or trip), dry-running or loss-of-suction detection where the pump type requires it, and start permissives (valve positions, seal or lubrication ready, casing filled where required). Routinely bypassed permissives are a design defect, not a habit. See [`control-valves-and-final-elements.md`](control-valves-and-final-elements.md) for proof of position.

## Common mistakes

- "Running" from command or contactor alone, with changeover based on it.
- Standby never exercised, found unavailable only when the duty machine fails.
- Alternation onto an unavailable machine; two owners of one decision.
- No failed-to-stop detection; a welded contactor found by the process.
- Automatic restart by default, unmarked and unlimited.
- Selector, inhibit or safe-torque-off treated as isolation.

## Limits

This entry does not size motors, cables or protection, set drive parameters or define isolation points. IEC standards are cited by catalogue title, scope and status only; clause-level and national-code requirements must be read in the licensed texts and adopted codes, and none are claimed here. Manufacturer functions are examples from specific families; confirm names and limits in the installed equipment's manual.

## Sources

- IEC, "IEC 60947-4-1:2023 — Contactors and motor-starters - Electromechanical contactors and motor-starters", official catalogue (paid, text not read). https://webstore.iec.ch/en/publication/74487
- IEC, "IEC 60947-4-2:2020+AMD1:2024 CSV — Semiconductor motor controllers, starters and soft-starters", official catalogue (paid, text not read). https://webstore.iec.ch/en/publication/102954
- IEC, "IEC 61800-2:2021 — Adjustable speed electrical power drive systems - Part 2", official catalogue (paid, text not read). https://webstore.iec.ch/en/publication/62105
- OSHA, "1910.147 — The control of hazardous energy (lockout/tagout)". https://www.osha.gov/node/44156
- ABB, "ACS580-01 drives hardware manual" (automatic restart warning/marking; safe torque off). https://library.e.abb.com/public/1b3a01901abd4dbbb03586df4e3e6650/3AXD50000044794_en_1_G_ACS580-01%20drives%200.75%20to%20250%20kW%2C%201.0%20to%20350%20hp%20hardware%20manual%20for%20frames%20R1-R9.pdf
- ABB, "Intelligent Pump Control (IPC), ACQ580/ACH580" guide. https://library.e.abb.com/public/f39b8caf60054e5eb53fde5e6bcc1c3e/IPC_Intelligent_multipump_configuration_guide_revB.pdf
- Siemens, "SINAMICS G120X: Basic Setup Add-in", Entry-ID 109792547. https://cache.industry.siemens.com/dl/files/547/109792547/att_1123224/v1/109792547_Manual_G120X_BasicSetup_AddIn_TIA_V17_v1.0.1_en.pdf
- Schneider Electric, "What Multipump Control Functions Are Available on the ATV630 and ATV650 Drives?" https://www.se.com/ca/en/faqs/FA284058/
- Schneider Electric, "ATV630 Multidrive Booster Control, Runtime Pump Cycling Mode". https://www.se.com/ua/uk/faqs/FAQ000192458/
- U.S. Department of Energy and Hydraulic Institute, *Improving Pumping System Performance*, 2nd ed., 2006. https://www.nlr.gov/docs/fy06osti/37637.pdf
