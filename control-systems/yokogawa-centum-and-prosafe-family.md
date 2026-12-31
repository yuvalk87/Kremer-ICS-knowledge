# Yokogawa CENTUM and ProSafe Family: Architecture, Lifecycle and Migration

- **Area:** control systems
- **Scope:** Yokogawa CENTUM VP distributed control, ProSafe-RS safety system and the Vnet/IP control network: architecture, continuity strategy and migration questions. Neutral engineering guidance, not a purchasing recommendation.
- **Standard or source edition:** Manufacturer documentation cited below, checked 2026-12-31.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for architecture and network; lifecycle dates deliberately not stated where not verified
- **Reviewer:** Kremer ICS Academy

## Summary

Yokogawa's family is built around continuity. CENTUM VP is the integrated production control system, ProSafe-RS is the safety instrumented system designed to operate inside the same environment, and Vnet/IP is the redundant gigabit control network both share. The vendor's stated strategy across CENTUM generations is uninterrupted transfer: each release is designed with an upgrade path from its predecessors, so plants evolve controllers, stations and software in steps instead of replacing the system. For an engineer, the practical consequence is a tightly integrated, single-vendor ecosystem whose strengths are reliability discipline and integration, and whose costs are ecosystem lock-in and dependence on Yokogawa or its partners for engineering depth.

## Key concepts

### CENTUM VP architecture

CENTUM VP consists of field control stations (FCS) executing regulatory and sequence control, human interface stations (HIS) for operation, engineering stations, and I/O subsystems terminating field wiring. A Yokogawa system overview from 2011 (TI 33K01A10-50E) described CENTUM VP as the eighth generation of the CENTUM series, following generations that include CENTUM CS 1000 and CS 3000; generation counting in later Yokogawa material differs, so do not present the 2011 description as the current generation claim. Current releases continue the R-series line; verify the exact release, its Windows platform support and its compatibility matrix before planning an upgrade, because operator-station operating-system support often drives the refresh cycle.

### Vnet/IP control network

Vnet/IP is a dual-redundant, IEEE 802.3 based control network operating at 1 Gbps, developed by Yokogawa for CENTUM and ProSafe-RS communication and standardized in the IEC 61784-2 family for process industry communication profiles. It carries control communication between FCS, HIS and safety stations with deterministic behaviour. Yokogawa documents built-in countermeasures against spoofing, falsification and denial of service, including dedicated interface cards in PCs that join control communication; that raises the bar for a general-purpose PC on the network, but it is a design property, not immunity. Yokogawa security advisory YSAR-26-0002 (2026) describes crafted-packet denial-of-service and, for affected interface-package versions, possible arbitrary program execution, so segmentation, patching and monitoring remain mandatory.

### ProSafe-RS safety integration

ProSafe-RS is a safety instrumented system certified to SIL 3 under IEC 61508 by TÜV Rheinland, built around safety control stations (SCS) and engineered from a safety engineering station. It shares the Vnet/IP network and can be operated and monitored from CENTUM VP human interface stations, so operators see process and safety alarms in one environment while the safety logic executes in independent safety controllers. ProSafe-RS Lite extends the same approach to SIL 2 applications and can be added to existing Vnet/IP systems. Integrated operation must not be confused with merged lifecycles: safety requirements, proof testing and change control follow the functional-safety standard independently.

### Continuity and migration

Yokogawa's lifecycle position is that upgrade paths for legacy systems are considered before each new release, with migration packages that replace controllers while retaining field wiring and marshalling where they are sound. Older V net segments connect to Vnet/IP domains through router devices, allowing phased network evolution. The engineering asset being protected is the configuration: control drawings, alarm settings, graphics and operating know-how accumulated over decades.

## Strengths

- Integrated DCS and SIS operation on one control network, with independent safety execution.
- Long continuity strategy across generations, reducing forced rip-and-replace events.
- Control network designed with documented anti-spoofing and access properties, not plain office Ethernet; these do not replace patching and segmentation (see YSAR-26-0002).
- Regional and industry-segment presence and engineering depth must be verified locally before committing.

## Weaknesses and limits

- Closed ecosystem: controllers, I/O, network interface cards and engineering tools are Yokogawa's, with pricing and roadmap dependence that follows.
- Engineering skills are concentrated in certain regions and in the vendor's own service organization; verify local depth before committing.
- Operator and engineering stations are tied to validated Windows releases, so IT refresh policy cannot be applied independently.
- Integration of third-party packages goes through gateway stations and protocol interfaces that must be engineered and maintained.

## Migration paths

1. **Generation upgrade:** move CS 1000 or CS 3000 areas to CENTUM VP controllers in turnaround-sized steps, retaining marshalling and field cabling where inspection allows.
2. **Network evolution:** connect legacy V net domains to Vnet/IP through routers during transition, then retire legacy segments area by area.
3. **Safety addition:** add ProSafe-RS or ProSafe-RS Lite on the existing Vnet/IP where a safety layer is missing, engineering it as an independent safety lifecycle from day one.
4. **Station refresh:** plan HIS and engineering station replacement around validated operating-system support, not around office PC cycles.

## Questions before choosing or upgrading

- Which CENTUM generation and release do we run, and what is its validated Windows and compatibility horizon?
- What migration packages exist for our exact controllers and I/O, and what wiring is retained?
- Who locally can engineer CENTUM and ProSafe-RS changes, including safety modifications?
- How are third-party packages integrated, and who owns each gateway's lifecycle?
- What spares holding covers the transition years between generations?

## Common mistakes

- Treating integrated DCS/SIS operation as permission to merge safety and control change control.
- Connecting office-network devices to the control network because it is Ethernet-based.
- Planning station refresh on IT timelines instead of validated-release timelines.
- Assuming continuity strategy removes the need for a funded, scheduled evolution plan.

## Limits and open questions

- Current release numbers, capacity figures and end-of-support dates were not verified here per component and are deliberately not stated.
- Regional service depth varies; claims about skills availability must be checked locally.

## Sources

- Yokogawa, CENTUM VP system overview, TI 33K01A10-50E: architecture, generations, ProSafe-RS integration. http://web-material3.yokogawa.com/TI33K01A10-50E.pdf
- Yokogawa, ProSafe-RS safety instrumented system overview for Vnet/IP, GS 32P01B10-01EN: SIL 3 certification, SCS and engineering stations. https://web-material3.yokogawa.com/GS32P01B10-01EN.pdf
- Yokogawa, Vnet/IP security features, TI 33Y01B61-01E: dual-redundant 1 Gbps network and built-in countermeasures. https://web-material3.yokogawa.com/TI33Y01B61-01E_001.pdf
- Yokogawa, ProSafe-RS Lite product page: SIL 2 scope and Vnet/IP integration. https://www.yokogawa.com/my/solutions/products-and-services/control/control-and-safety-system/safety-instrumented-systems-sis/process-safety-system-prosafe-rs-lite
- Yokogawa, Security Advisory Report YSAR-26-0002, vulnerabilities in Vnet/IP related products (published 2026-02-13, updated 2026-06-19). https://web-material3.yokogawa.com/1/39281/files/YSAR-26-0002-E.pdf
