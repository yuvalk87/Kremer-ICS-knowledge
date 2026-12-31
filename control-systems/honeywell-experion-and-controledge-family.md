# Honeywell Experion and ControlEdge Family: Architecture, Lifecycle and Migration

- **Area:** control systems
- **Scope:** Honeywell Experion PKS process control, ControlEdge controllers, Safety Manager, and the TDC 3000 / TPS legacy estate: how they relate and how migration is staged. Neutral engineering guidance, not a purchasing recommendation.
- **Standard or source edition:** Manufacturer documentation cited below, checked 2026-12-31.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for architecture and migration staging; lifecycle dates deliberately not stated where not verified
- **Reviewer:** Kremer ICS Academy

## Summary

Honeywell's process family is defined by a long installed-base tail. Experion PKS is the current process knowledge system: controllers, operator stations, alarm and asset functions on fault-tolerant Ethernet, with Safety Manager as the integrated safety platform and ControlEdge controllers covering PLC and unit-level roles. Behind it sits a long-lived legacy estate, TDC 2000, TDC 3000 and TotalPlant Solution (TPS) systems that in many plants still run production. Honeywell's migration strategy is therefore staged evolution: add Experion above the legacy network, replace stations, then controllers and I/O in phases, preserving graphics, control strategies and field wiring as long as possible. The engineering question is rarely whether to migrate, but in which order, and what risk each year of delay carries.

## Key concepts

### Experion PKS

Experion Process Knowledge System unifies control, safety integration, operator interface and asset data on a common platform. The C300 is the established process controller generation, engineered in the Experion environment with a common database so that points, alarms, graphics and trends stay consistent. Fault Tolerant Ethernet (FTE) is the control network architecture, designed so a single network or switch failure does not interrupt control communication. Newer Experion releases may add virtualization and modular I/O concepts; verify exact release capabilities in Honeywell release documentation before designing around them.

### ControlEdge

ControlEdge is the controller family below and beside the DCS: ControlEdge PLC for packaged and unit applications tightly integrated with Experion, ControlEdge RTU for remote assets, and ControlEdge HC900 for unit process applications combining analog control with safety functions within its manufacturer-stated SIL 2 scope; it is not a substitute for a SIL 3 safety platform. The design intent is one engineering and operations environment across DCS and PLC areas, so a package skid does not become a foreign island with its own alarm philosophy.

### Safety Manager

Safety Manager is the safety instrumented system platform, based on quadruple modular redundancy (QMR) with 2oo4D voting architecture, certified for use up to SIL 3, and integrated with Experion for operation and diagnostics while keeping the safety application separate. Safety Builder is its engineering tool. Integration of displays and alarms does not merge the safety lifecycle with the basic process control lifecycle; independence, proof testing and management of change remain separate obligations.

### The TDC 3000 and TPS legacy

TDC 3000 and TPS estates use the Local Control Network (LCN) with stations and application modules, and the Universal Control Network (UCN) with process managers such as HPM and its enhanced successor EHPM. Honeywell offers staged paths: Experion stations connected to the LCN so TPS points enter the Experion database, an Experion LCN (ELCN) that virtualizes the legacy network functions, and controller replacements such as C300PM in the EHPM form factor that retain I/O and wiring. Each stage removes a layer of obsolescence risk while keeping the plant running.

## Strengths

- Staged, on-process migration paths that protect graphics, strategies and field wiring investment.
- Integrated control and safety operation with a certified SIL 3 safety platform.
- Installed-base depth and service coverage must be verified for the specific industry segment and region.
- ControlEdge closes the gap between DCS and package PLC engineering environments.

## Weaknesses and limits

- Legacy estates can remain operable long after components become hard to support; operability is not the same as supportability, and the gap is where risk accumulates.
- Staged migration means years of running two generations: two spares holdings, two skill sets, and integration layers that must themselves be maintained.
- Release and compatibility discipline across Experion, Safety Manager, ControlEdge and legacy nodes is complex and must be planned as one matrix.
- Cybersecurity hardening of legacy LCN and UCN segments is limited by the age of the nodes; segmentation and monitoring carry more of the burden.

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

- Specific end-of-support dates for TDC, TPS and Experion components were not verified here and are deliberately not stated; obtain them per node from Honeywell lifecycle services.
- Release-specific features such as HIVE configurations must be verified against the exact Experion release being bought.
- Audit note (2026-12-31): Experion PKS architecture, C300, TDC/TPS LCN/UCN/HPM/EHPM, ELCN, C300PM and ControlEdge RTU/HC900 details are summarized here; only Safety Manager, FTE and PLC-migration sources are cited in this entry, so verify the rest against current Honeywell documentation.

## Sources

- Honeywell, Safety Manager product page: QMR architecture, SIL 1-3 platform, Experion integration. https://process.honeywell.com/us/en/products/process-automation/safety-systems/safety-manager
- Honeywell, Safety Manager product information note: 2oo4D architecture, SafeNet, universal safety I/O. https://prod-edam.honeywell.com/content/dam/honeywell-edam/pmt/hps/products/pas/safety-systems/safety-manager/PIN-Safety-Manager.pdf?download=false
- Honeywell, Fault Tolerant Ethernet (FTE) for Experion PKS: multiple communication paths and single-fault tolerance. https://process.honeywell.com/us/en/products/process-automation/distributed-control-systems-dcs/experion-pks/infrastructure/fault-tolerant-ethernet
- Honeywell, third-party PLC migration brochure: ControlEdge PLC and unit operations controller with Experion. https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc-list-migration/Brochure-PLC-Migration.pdf
