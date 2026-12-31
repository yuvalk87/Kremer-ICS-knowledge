# Honeywell Experion and ControlEdge Family: Architecture, Lifecycle and Migration

- **Area:** control systems
- **Scope:** Honeywell Experion PKS process control, ControlEdge controllers, Safety Manager, and the TDC 3000 / TPS legacy estate: how they relate and how migration is staged. Neutral engineering guidance, not a purchasing recommendation.
- **Standard or source edition:** Manufacturer documentation cited below, checked 2026-12-31.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for architecture and migration staging; this entry does not state lifecycle dates
- **Reviewer:** Kremer ICS Academy

## Summary

Honeywell's process family is defined by a long installed-base tail. Experion PKS is the current process knowledge system: controllers, operator stations, alarm and asset functions on fault-tolerant Ethernet, with Safety Manager as the integrated safety platform and ControlEdge controllers covering PLC and unit-level roles. Behind it sits a legacy estate of TDC 2000, TDC 3000 and TotalPlant Solution (TPS) systems. Honeywell's migration strategy is therefore staged evolution: add Experion above the legacy network, replace stations, then controllers and I/O in phases, preserving graphics, control strategies and field wiring as long as possible. The engineering question is rarely whether to migrate, but in which order, and what risk each year of delay carries.

## Key concepts

### Experion PKS

Experion Process Knowledge System has a unified architecture integrating distributed control with applications for asset management and operations, including operator stations and consoles. The C300 is a process controller for the Experion platform, running Honeywell's deterministic Control Execution Environment (CEE). Fault Tolerant Ethernet (FTE) is the control network architecture, designed so a single network or switch failure does not interrupt control communication. Honeywell lists virtualization among the Experion PKS solution areas.

### ControlEdge

ControlEdge is the controller family below and beside the DCS: ControlEdge PLC for packaged and unit applications tightly integrated with Experion, ControlEdge RTU for remote assets, and ControlEdge HC900 for unit process applications combining analog control with safety functions within its manufacturer-stated SIL 2 scope; it is not a substitute for a SIL 3 safety platform. The design intent is one engineering and operations environment across DCS and PLC areas, so a package skid does not become a foreign island with its own alarm philosophy.

### Safety Manager

Safety Manager is the safety instrumented system platform, based on quadruple modular redundancy (QMR) with 2oo4D voting architecture, certified for use up to SIL 3, and integrated with Experion for operation and diagnostics while keeping the safety application separate. Safety Builder is its engineering tool. Integration of displays and alarms does not merge the safety lifecycle with the basic process control lifecycle; independence, proof testing and management of change remain separate obligations.

### The TDC 3000 and TPS legacy

TDC 3000 and TPS estates use the Local Control Network (LCN), and their process-manager line runs from HPM to its enhanced successor EHPM. Honeywell offers staged paths: Experion Local Control Network (ELCN), which enables incremental upgrade of TPS and integration with Experion PKS while protecting controls and graphics, and controller replacements such as C300PM, which combines EHPM and C300 features in an EHPM form factor. Each stage removes a layer of obsolescence risk while keeping the plant running.

## Strengths

- Staged, on-process migration paths that protect graphics, strategies and field wiring investment.
- Integrated control and safety operation with a certified SIL 3 safety platform.
- ControlEdge closes the gap between DCS and package PLC engineering environments.

## Weaknesses and limits

- Legacy estates can remain operable long after components become hard to support; operability is not the same as supportability, and the gap is where risk accumulates.
- Staged migration means years of running two generations: two spares holdings, two skill sets, and integration layers that must themselves be maintained.
- Release and compatibility discipline across Experion, Safety Manager, ControlEdge and legacy nodes is complex and must be planned as one matrix.
- Cybersecurity hardening of legacy LCN segments is limited by the age of the nodes; segmentation and monitoring carry more of the burden.

## Migration paths

1. **Stations first:** replace or supplement operator stations with Experion stations on the existing network, gaining modern alarming, trending and historian integration before touching controllers.
2. **Network evolution:** move LCN functions to ELCN and control communication to FTE, removing legacy network hardware as a single point of obsolescence.
3. **Controller evolution:** replace process managers with current controllers in form-factor-compatible steps where available, retaining I/O and marshalling, then modernize I/O area by area.
4. **Package integration:** replace obsolete third-party PLCs with ControlEdge where tight Experion integration matters, or integrate them read-mostly where autonomy matters more.

## Questions before choosing or upgrading

- Which legacy nodes are still supportable, which are repair-only, and which are unsupported, node by node?
- What is the staged sequence, and what risk remains at each stage if funding pauses?
- Are graphics, control strategies and alarm databases documented well enough to convert, or must they be reverse-engineered from the running system?
- How are safety proof tests and bypass management maintained during each migration stage?
- Who locally holds Experion, Safety Manager and legacy TDC skills, and for how long?

## Common mistakes

- Treating a running TDC estate as a supported estate because it has not failed.
- Migrating controllers before stations and network, taking the highest risk first.
- Letting staged migration stall halfway, leaving permanent dual-generation maintenance.
- Assuming integrated safety displays imply an integrated safety lifecycle.

## Limits and open questions

- This entry does not state end-of-support dates for TDC, TPS or Experion components; obtain them per node from Honeywell lifecycle services.
- Release-specific configurations, including HIVE deployments, are outside the scope of this entry.

## Sources

- Honeywell, Safety Manager product page: QMR architecture, SIL 1-3 platform, Experion integration. https://process.honeywell.com/us/en/products/process-automation/safety-systems/safety-manager
- Honeywell, Safety Manager product information note: 2oo4D architecture, SafeNet, universal safety I/O. https://prod-edam.honeywell.com/content/dam/honeywell-edam/pmt/hps/products/pas/safety-systems/safety-manager/PIN-Safety-Manager.pdf?download=false
- Honeywell, Fault Tolerant Ethernet (FTE) for Experion PKS: multiple communication paths and single-fault tolerance. https://process.honeywell.com/us/en/products/process-automation/distributed-control-systems-dcs/experion-pks/infrastructure/fault-tolerant-ethernet
- Honeywell, third-party PLC migration brochure: ControlEdge PLC and unit operations controller with Experion. https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc-list-migration/Brochure-PLC-Migration.pdf
- Honeywell, Experion PKS product page: unified architecture, distributed control, asset management, stations and consoles, virtualization. https://process.honeywell.com/us/en/products/process-automation/distributed-control-systems-dcs/experion-pks
- Honeywell, Experion PKS C300 Controller product page: C300 controller for Experion, deterministic Control Execution Environment. https://process.honeywell.com/us/en/products/process-automation/distributed-control-systems-dcs/experion-pks/controllers/experion-pks-c300-controller
- Honeywell, TDC/TPS systems modernization page: ELCN incremental upgrade of TPS, integration with Experion PKS, protection of controls and graphics. https://process.honeywell.com/us/en/solutions/modernization-and-upgrades/tdc-tps-systems
- Honeywell, TotalPlant Solution Modernization: Experion Local Control Network solution note: ELCN bridge to classic coax LCN, retention of control strategy, field terminations, history and graphics. https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc-list-migration/Experion-LCN-Solution-Note.pdf
- Honeywell, C300PM brochure: C300PM combines EHPM and C300 features in an EHPM form factor for TPS and TDC 2000/3000 installed base. https://process.honeywell.com/content/dam/process/en/documents/downloads/C300PM-Brochure-2022.pdf
- Honeywell, hydrogen solutions brochure: ControlEdge RTU in the modular systems range and ControlEdge HC900 SIL2 for unit process applications combining analog control and safety-critical actions. https://process.honeywell.com/content/dam/process/en/documents/downloads/2067205%20HPS%20EBK%20PMC%20H2%20Solution%20V5.pdf
- Honeywell, Experion Energy Control System brochure: ControlEdge RTU and PLC controllers for remote automation and control applications. https://process.honeywell.com/content/dam/pmt/en/documents/cab-resource-center/Experion-Energy-Control-Syste-Brochure.pdf
