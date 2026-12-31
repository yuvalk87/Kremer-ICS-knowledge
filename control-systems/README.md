# Control systems

Engineering knowledge for instrumentation, control loops, process control and control-system lifecycle.

## Planned coverage

- Control-loop dynamics and tuning
- Instrumentation selection and installation checks
- Safety instrumented systems and interlocks
- Changes, bypasses and management of change
- Documentation, tagging and drawings
- Obsolescence, migration and modernization
- Investment and business case for control-system modernization
- Factory acceptance tests and site acceptance tests
- Troubleshooting methods

Guidance must state its process and equipment scope. A rule that is safe in one plant may be unsafe in another.

## Entries

- [`control-loop-dynamics.md`](control-loop-dynamics.md): dead time, lag, gain and practical PID checks
- [`sensors-transmitters-and-measurement.md`](sensors-transmitters-and-measurement.md): measurement chain, accuracy, selection, installation and verification
- [`sampling-filtering-and-signal-quality.md`](sampling-filtering-and-signal-quality.md): sampling, aliasing, damping and filter trade-offs
- [`pid-tuning-and-derivative-action.md`](pid-tuning-and-derivative-action.md): tuning criteria, robustness, identification and when derivative helps or harms
- [`control-valves-and-final-elements.md`](control-valves-and-final-elements.md): installed characteristic, stiction, dead band, positioners and field tests
- [`advanced-regulatory-control.md`](advanced-regulatory-control.md): cascade, ratio, feedforward, override, split-range and multivariable interaction (RGA)
- [`loop-performance-and-common-mistakes.md`](loop-performance-and-common-mistakes.md): performance metrics, oscillation detection and common configuration mistakes
- [`management-of-change-and-bypasses.md`](management-of-change-and-bypasses.md): MOC discipline and controlled bypasses
- [`smart-instrumentation-and-hart-diagnostics.md`](smart-instrumentation-and-hart-diagnostics.md): smart instruments, HART diagnostics and NAMUR NE 107
- [`control-system-investment-business-case.md`](control-system-investment-business-case.md): baselines, benefit and lifecycle-cost registers, NPV, payback, sensitivity and non-monetized safety, compliance and cyber effects
- [`dcs-plc-scada-architectures-compared.md`](dcs-plc-scada-architectures-compared.md): where DCS, PLC and SCADA each fit, hybrid plants and migration paths
- [`supervisory-and-control-networks.md`](supervisory-and-control-networks.md): control, supervisory and engineering traffic separation, historian and engineering station placement
- [`controller-redundancy-and-high-availability.md`](controller-redundancy-and-high-availability.md): hot standby, bumpless transfer, common-cause failure and proof testing
- [`siemens-simatic-and-pcs-family.md`](siemens-simatic-and-pcs-family.md): S7 generations, PCS 7 and PCS neo, PROFINET, lifecycle milestones and migration
- [`rockwell-allen-bradley-logix-family.md`](rockwell-allen-bradley-logix-family.md): ControlLogix, CompactLogix, PlantPAx, EtherNet/IP, Studio 5000 and lifecycle discipline
- [`honeywell-experion-and-controledge-family.md`](honeywell-experion-and-controledge-family.md): Experion PKS, ControlEdge, Safety Manager and staged TDC 3000 / TPS migration
- [`yokogawa-centum-and-prosafe-family.md`](yokogawa-centum-and-prosafe-family.md): CENTUM VP, ProSafe-RS, Vnet/IP and continuity strategy
- [`emerson-deltav-and-ovation-family.md`](emerson-deltav-and-ovation-family.md): DeltaV, Ovation, CHARMs electronic marshalling and industry split
- [`abb-800xa-ac500-and-freelance-family.md`](abb-800xa-ac500-and-freelance-family.md): System 800xA, Freelance, AC500 and heritage evolution
- [`schneider-modicon-and-ecostruxure-family.md`](schneider-modicon-and-ecostruxure-family.md): Modicon M580 and M340, X80 I/O, Control Expert, Process Expert and legacy migration
- [`pc-based-control-beckhoff-and-br.md`](pc-based-control-beckhoff-and-br.md): Beckhoff TwinCAT and EtherCAT, B&R Automation Studio and POWERLINK, fit and limits
- [`comparing-control-system-families.md`](comparing-control-system-families.md): neutral evaluation method without ranking or commercial recommendation
- [`interlocks-permissives-trips-and-resets.md`](interlocks-permissives-trips-and-resets.md): permissive, interlock, trip, inhibit, bypass and reset; fail-safe, latching, first-out and restart
- [`control-modes-and-bumpless-transfer.md`](control-modes-and-bumpless-transfer.md): manual/auto/cascade/remote/local, arbitration, tracking, initialization and bumpless transfer
- [`startup-shutdown-and-recovery-logic.md`](startup-shutdown-and-recovery-logic.md): startup, shutdown, restart after power or communication loss, safe state and confirmation points
- [`state-machines-and-equipment-control.md`](state-machines-and-equipment-control.md): equipment states, transitions, timeouts, abnormal transitions and recovery
- [`motor-pump-and-drive-control-patterns.md`](motor-pump-and-drive-control-patterns.md): starters, VFDs, duty/standby, lead/lag, runtime balancing and failed-to-start/stop
