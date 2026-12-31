# FAT / SAT Checklist for Control and Instrumentation Systems

- **Area:** templates
- **Purpose:** Provide a practical, evidence-based checklist for Factory Acceptance Testing (FAT) and Site Acceptance Testing (SAT) of control, instrumentation, HMI/SCADA and related OT systems, so defects are found at the cheapest stage and acceptance is documented rather than assumed.
- **Scope:** DCS, PLC, SCADA/HMI, safety-related control functions as tested under site procedures, field instrumentation interfaces, historian and alarm systems, and packaged-unit control interfaces. It supports project acceptance; it does not replace the contract, vendor test procedures, functional safety validation, or site commissioning and start-up procedures.
- **When to use:** FAT at the vendor or integrator facility before shipment; SAT after installation and loop checking at site, before or as part of commissioning. Adapt the checklist to the project test plan and delete items that genuinely do not apply, recording why.
- **Owner:** Responsible control/instrumentation engineer for the project, with operations and maintenance representatives as witnesses.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for test structure and evidence discipline; medium for project-specific scope, sampling rates and acceptance criteria, which must come from the contract and design basis.
- **Reviewer:** Kremer ICS Academy

## Before starting

- [ ] Confirm test plan, scope, system boundaries and exclusions are agreed in writing
- [ ] Confirm design basis revisions: P&IDs, cause-and-effect charts, control narratives, I/O list, alarm database, network architecture and software/firmware versions under test
- [ ] Confirm responsible engineer, vendor test lead, witnesses and sign-off authority are named
- [ ] Confirm safety and cybersecurity constraints for testing, including test permits, isolation needs and rules for forcing values or simulating trips
- [ ] Confirm how defects will be logged (punch list), categorized, retested and closed

## FAT checks (factory acceptance test)

### Documentation and configuration identity

- [ ] Hardware delivered matches bill of materials: types, quantities, serial numbers, firmware versions recorded
- [ ] Software versions, licences and patch levels recorded for controllers, servers, HMI, historian and engineering tools
- [ ] Application program / configuration version identity recorded; checksum or export archived as the FAT baseline
- [ ] Drawings and documents at the revision stated in the test plan; red-lines captured during FAT, not promised later

### I/O and hardware function

- [ ] Every I/O channel tested end to end where practicable, or by the sampling rule agreed in the test plan: analogue input/output scaling, digital input/output state, pulse and communication interfaces
- [ ] Signal failure behaviour verified: open circuit, out-of-range, bad quality indication, fail-safe output state on power or communication loss
- [ ] Redundancy tested where supplied: controller, power supply, network and server failover, with bumpless transfer criteria stated before the test

### Control, alarm and interlock logic

- [ ] Each control loop tested in simulation: mode changes, setpoint limits, output limits, anti-windup, cascade and override behaviour, controller action
- [ ] Each alarm tested for limit, deadband, delay, priority, message text and shelving/return behaviour against the alarm database
- [ ] Each interlock and trip function tested against the cause-and-effect chart, including first-out indication, reset behaviour and bypass/override indication and authorization
- [ ] Forced and simulated values are clearly indicated on HMI and cannot be left active unnoticed after testing

### HMI, historian and interfaces

- [ ] Every HMI graphic checked against P&ID: tags, units, ranges, colours, navigation, faceplates, trend configuration and alarm summary behaviour
- [ ] User accounts, roles and access levels tested, including who may change setpoints, shelve alarms, apply bypasses and modify configuration
- [ ] Historian collection verified: tags, scan classes, quality propagation, time synchronization, trend retrieval and report outputs
- [ ] Interfaces to packaged units, analysers, electrical systems and higher-level systems tested with simulators or vendor test tools where the real system is unavailable; untested scope recorded as a SAT carry-over

### Performance and robustness

- [ ] Restart and power-recovery behaviour tested: retained values, sequence state, alarm flood on restart, and operator information
- [ ] Backup and restore demonstrated from the FAT baseline media, not merely described
- [ ] Cybersecurity basics verified per project requirements: default passwords changed, unused ports/services disabled, account policy, audit trail / event log function

## SAT checks (site acceptance test)

### Installation and loop verification

- [ ] Installation inspected against drawings: instrument location, tapping and impulse-line arrangement, cable routing, glands, labelling, earthing and cabinet condition
- [ ] Loop checks completed and signed for every loop: continuity, polarity, scaling, range, units, damping and direction of action, from field device to HMI and historian
- [ ] Field device configuration verified against loop files, including HART or digital device parameters, fault direction and diagnostic status normal
- [ ] Final elements stroked where permitted: travel, direction, fail action, positioner behaviour, limit switches and travel time

### Integrated function at site

- [ ] FAT punch-list items due at SAT retested and closed or formally carried over with owners and dates
- [ ] Control loops proven with the real process or approved simulation: indication, control action, alarms and trends agree
- [ ] Interlocks and trips proof-tested under site procedures with operations present; bypasses applied for testing are registered, time-limited and removed with restoration verified
- [ ] Alarm system proven live: alarm presentation, acknowledgement, shelving rules, flood behaviour during start-up conditions where observable
- [ ] HMI, historian and reporting proven with live data: quality flags, timestamps, aggregates and shift/day reports checked against field readings
- [ ] Interfaces to real packaged units and site systems proven end to end; data ownership, update rates and failure indication verified
- [ ] Redundancy and failover retested in the installed network; UPS ride-through and power-recovery behaviour verified where in scope

### Documentation, spares and handover

- [ ] As-built drawings, loop files, cause-and-effect charts, alarm database and configuration backups updated to the accepted state and handed over in the agreed format
- [ ] Software and configuration baseline archived with version identity; restore procedure demonstrated or scheduled with an owner
- [ ] Spares, special tools, licences and vendor documentation received and checked against the contract list

## Punch list


- **Category A — must fix before acceptance/shipment/start-up:** safety, protection, control or contractual function not met; no workaround accepted.
- **Category B — fix before handover, or accept with a dated plan:** function met with a defined workaround; owner and due date agreed.
- **Category C — minor / cosmetic:** recorded, corrected if practicable, does not block acceptance.


## Exceptions

Record every exception to this checklist, its risk, its approver and its expiry or closure date. Typical exceptions include I/O sampling instead of 100% testing, interfaces that can only be proven at SAT, and trip tests deferred to a planned shutdown. An exception without an owner and a closure route is an untested function, and must be reported as such at acceptance.

| Exception | Reason | Risk / compensating measure | Approver | Closure date |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Completion

- [ ] Test records complete, signed and archived with the configuration baseline identity
- [ ] Open punch items assigned with owners and dates; Category A items closed or acceptance withheld
- [ ] Bypasses, forces and simulations used in testing removed and restoration verified
- [ ] Operations and maintenance accept the system for commissioning or service, with stated conditions

### Sign-off

| Role | Name | Signature | Date |
| --- | --- | --- | --- |
| Responsible control/instrumentation engineer |  |  |  |
| Operations representative |  |  |  |
| Maintenance representative |  |  |  |
| Vendor / integrator representative |  |  |  |
| Project manager (acceptance authority) |  |  |  |

## Sources

- International Society of Automation (ISA), "ISA-95 Standards for Enterprise-Control System Integration" (system levels used to scope interfaces and historian tests). https://www.isa.org/standards/isa-95-series-of-standards
- OPC Foundation, "OPC Unified Architecture — Part 4: Services", section 7.38 StatusCode (quality verification during HMI/historian tests). https://reference.opcfoundation.org/specs/OPC-10000-4/7.38
- Occupational Safety and Health Administration (OSHA), "1910.119 — Process safety management of highly hazardous chemicals" (pre-startup safety review and management of change context for acceptance and bypass control). https://www.osha.gov/node/45918
- FieldComm Group, HART technology material (smart device configuration and diagnostics checks at SAT). https://www.fieldcommgroup.org/posts/temperature-measurement-ethernet-field-assets
