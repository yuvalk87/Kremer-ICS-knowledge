# Emerson DeltaV and Ovation Family: Architecture, Lifecycle and Migration

- **Area:** control systems
- **Scope:** Emerson DeltaV for process industries and Ovation for power and water: architecture, electronic marshalling, industry split, and migration questions. Neutral engineering guidance, not a purchasing recommendation.
- **Standard or source edition:** Manufacturer documentation cited below, checked 2026-12-31.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for architecture and industry positioning; lifecycle dates deliberately not stated where not verified
- **Reviewer:** Kremer ICS Academy

## Summary

Emerson sells two distributed control systems with different home industries. DeltaV serves process industries such as chemicals, refining, life sciences, food and oil and gas. Ovation serves power generation and water, where turbine, boiler and balance-of-plant control dominate. The two are not interchangeable labels for one product; they have separate controller and I/O lines, engineering environments and application libraries. DeltaV's distinguishing architecture is electronic marshalling with CHARMs, single-channel I/O characterization modules that move signal-type decisions from marshalling cabinets into software assignment. Ovation's distinguishing trait is deep power-industry application content. Choosing between them is first an industry-fit question, then an engineering one.

## Key concepts

### DeltaV architecture

Emerson describes DeltaV as an integrated DCS: controllers, I/O, operator stations, engineering tools, alarm management and historian interfaces from one configuration database. Controller and I/O lines continue to evolve, including newer controller introductions; verify the exact controller, its redundancy options and its software-version compatibility in Emerson documentation before designing. DeltaV SIS is the associated safety system: Emerson describes an integrated-yet-separate architecture with common engineering tools, while safety logic executes in dedicated logic solvers on physically and logically isolated safety networks.

### Electronic marshalling and CHARMs

A CHARM (characterization module) is a single-channel component that gives one field signal its I/O type: analog in or out, thermocouple, RTD, discrete in or out and other types. Field wiring lands on CHARM terminal blocks anywhere, CHARMs connect through CHARM I/O cards (CIOC), and each channel is electronically marshalled to a controller in software. Emerson's stated consequences are no marshalling cabinet cross-wiring, late binding of I/O references during commissioning, and the ability to change a signal type by changing the CHARM and its assignment rather than re-terminating cables. Distributed CHARMs place compact enclosures closer to field devices. For migration, Emerson offers CHARM migration panels intended to replace legacy I/O in existing cabinets, moving field wires a short distance instead of re-pulling home runs; feasibility depends on cabinet condition and wiring inspection.

The engineering trade is real: flexibility moves from copper to configuration. Channel assignment, CHARM type inventory and software documentation discipline become the marshalling cabinet, and must be managed with the same rigor.

### Ovation architecture

Ovation is Emerson's DCS for power and water operations: generation, renewables, water and wastewater, and related infrastructure. It includes controllers and modular I/O, operator HMI, enterprise data aggregation across sites (Ovation Enterprise Data Solutions aggregates real-time and historical data from Ovation and other systems for single- or multi-site operations), and application content for turbine and plant equipment. Ovation 4.0, announced in 2024, moved the platform toward a software-defined architecture with updated HMI and integration of renewable SCADA functions. Where fleet standardization across multiple units or sites is chosen, configuration governance across sites becomes part of the engineering scope.

### Industry split as architecture

The DeltaV/Ovation split means libraries, faceplates, application templates and engineering skills do not transfer automatically between the two. A company owning both a process plant and a power plant may legitimately run both systems; the cost is two engineering disciplines, and the benefit is industry-fit application content in each.

## Strengths

- Electronic marshalling reduces marshalling-cabinet wiring and supports late I/O changes and in-cabinet legacy I/O replacement.
- Emerson-stated single-database DCS integration for alarms, graphics, trends and control in DeltaV; verify scope for the exact release.
- Ovation application depth for power and water, including fleet and multi-site data aggregation.
- Migration tooling and panels aimed at replacing legacy I/O without new cabinets where space allows.

## Weaknesses and limits

- Two DCS lines under one brand: skills, spares and libraries are not common between DeltaV and Ovation.
- CHARM flexibility depends on configuration discipline; undocumented channel reassignment recreates marshalling chaos in software.
- Single-channel I/O granularity changes spares holding: many CHARM types, each cheap, all needing stock control.
- Release compatibility across controllers, CIOCs, workstations and safety system must be managed as one matrix.

## Migration paths

1. **Legacy DCS to DeltaV:** replace I/O in place with CHARM migration panels where cabinets and wiring are sound, convert configuration and graphics, and cut over area by area.
2. **PLC to DeltaV:** where package logic is really process control, move it into the DCS database; where it protects equipment autonomously, keep the PLC and integrate upward.
3. **Power fleet modernization:** standardize Ovation configuration across units, staging controller, I/O and HMI evolution per unit outage.
4. **Safety layer:** add or renew DeltaV SIS or the applicable safety system as an independent lifecycle, not as a DCS option tick-box.

## Questions before choosing or upgrading

- Is this a DeltaV industry or an Ovation industry, and what application content proves it?
- What condition are existing cabinets, marshalling and field wiring in, verified by inspection rather than drawings?
- How will CHARM types, channel assignments and spares be governed for twenty years?
- Which controller and software versions are we buying, and what is their support horizon?
- Who locally engineers DeltaV or Ovation, including safety modifications?

## Common mistakes

- Treating DeltaV and Ovation as one product with two names.
- Using electronic marshalling flexibility as an excuse to skip I/O documentation.
- Migrating I/O hardware while leaving alarm rationalization and graphics conversion unfunded.
- Assuming brand-level service coverage equals local engineering depth for the specific line.

## Limits and open questions

- Controller capacities, release numbers beyond Ovation 4.0's announcement, and end-of-support dates were not verified here per component and are deliberately not stated.
- Savings figures in vendor migration material are vendor examples, not guarantees; this entry does not rely on them.

## Sources

- Emerson, DeltaV Electronic Marshalling product page: CHARM single-channel I/O and software assignment. https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs/deltav-distributed-control-system/deltav-controllers-io/deltav-electronic-marshalling
- Emerson, DeltaV Distributed CHARMs: compact enclosures placing CHARMs closer to field devices. https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs/deltav-distributed-control-system/deltav-controllers-io/deltav-distributed-charms
- Emerson, DeltaV controllers and I/O overview. https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs/deltav-distributed-control-system/deltav-controllers-io
- Emerson, Ovation distributed control system product page: power and water positioning. https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs/ovation-distributed-control-system
- Emerson, Ovation 4.0 announcement, July 2024: software-defined architecture for power and water. https://www.emerson.com/en/corporate/news/2024/07-new-ovation-automation-platform-software-defined-architecture
- Emerson, distributed control systems overview: DeltaV and Ovation industry split. https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs
- Emerson, DeltaV Safety Instrumented System (SIS): integrated control and safety with common engineering tools, integrated-yet-separate architecture with independent SIS-specific protections. https://www.emerson.com/en/automation-systems/safety-instrumented-systems-sis/deltav-safety-instrumented-system
- Emerson, DeltaV SIS security and networks: dedicated safety networks physically and logically isolated from external networks, logic solvers reachable only through a DeltaV controller. https://www.emerson.com/en/automation-systems/safety-instrumented-systems-sis/deltav-safety-instrumented-system/deltav-sis-security-and-networks
- Emerson, Ovation Enterprise Data Solutions (EDS): collecting and viewing plant data gathered from one or more distributed control systems and other sources across the enterprise. https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs/ovation-distributed-control-system/eds
