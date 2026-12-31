# ISA-95 / IEC 62264 — Enterprise–Control System Integration, Levels 0–4

- **Area:** standards
- **Scope:** Integration between enterprise/business systems and manufacturing operations and control systems — the information, activities and transactions that cross that boundary, and activity models inside manufacturing operations management. This entry supports architecture and interface specification; it is not a network design, a cybersecurity standard, or a substitute for the purchased standard text.
- **Standard or source edition:** ANSI/ISA-95 series (IEC 62264 internationally). ISA lists Part 1 as ANSI/ISA-95.00.01-2025 (IEC 62264-1 Mod), replacing the 2010 edition; Part 2 ANSI/ISA-95.00.02-2018; Part 3 ANSI/ISA-95.00.03-2013; Part 4 ANSI/ISA-95.00.04-2018; Part 5 ANSI/ISA-95.00.05-2018; Part 6 ANSI/ISA-95.00.06-2014; Part 7 ANSI/ISA-95.00.07-2017; Part 8 ANSI/ISA-95.00.08-2020. IEC editions move on their own cycle — for example IEC 62264-2:2026, edition 3, replaces IEC 62264-2:2013 and is not backward compatible with it — so cite part, publisher and year.
- **Last reviewed:** 2026-12-31
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

ISA-95 gives a plant one shared language for the boundary everyone argues about: where business planning ends and manufacturing begins. It defines functional levels (0–4), an equipment hierarchy, object models for the information exchanged (product definition, production schedule, production performance, material, personnel and equipment capability, and similar objects), activity models for manufacturing operations management, and transaction models for moving those objects between systems. Its value is not the famous pyramid picture; it is forcing explicit answers to practical questions: Which system is master for the bill of material? In what units, with what identifiers, at what time granularity does a production order cross to the plant? What exactly is reported back — quantities, lots, scrap, downtime, quality results — and who owns each definition? An interface specified in those terms can be implemented with many technologies. An interface specified only as "ERP talks to MES" cannot be tested.

## Key concepts

### Levels 0–4

The level model, rooted in the Purdue reference model, classifies functions by activity and time horizon — not by network, vendor or physical location:

| Level | Function | Illustrative time horizon (not a standard requirement) | Typical systems |
| --- | --- | --- | --- |
| 0 | Physical production process | Continuous / real time | Process, machines, actuators, sensors as physical entities |
| 1 | Sensing and manipulating the process | Milliseconds to seconds | PLC, DCS controllers, RTU, safety controllers, drives |
| 2 | Monitoring and supervising control | Seconds to hours | HMI/SCADA, DCS operator stations, alarm management, batch execution supervision |
| 3 | Manufacturing operations management (MOM) | Hours to days | MES/MOM: production, quality, maintenance and inventory operations, historian and reporting in support |
| 4 | Business planning and logistics | Days to months | ERP, supply-chain planning, order management, finance |

ISA-95 primarily addresses the interface between Level 3 and Level 4, and the activities and exchanges within Level 3. Levels 0–2 provide context; detailed control design belongs to control standards and vendor engineering. A historian, dashboard or cloud application does not automatically "become" a level — classify it by the function it performs and the decisions it supports.

### Equipment hierarchy and object models

Part 1 defines how physical assets are organised — enterprise, site, area, work centre and work unit, with process cell, production unit, production line and storage zone as work-centre types — which is why the same hierarchy appears in ISA-88 batch models and in modern topic-tree designs. Parts 1 and 2 define object models and attributes for exchanged information: product definition (how to make it), production capability (what can be made, when), production schedule (what to make), and production performance (what was made), together with material, personnel and equipment models. The discipline is in identifiers and definitions: material IDs, units of measure, lot/serial rules, equipment IDs and time stamps must mean the same thing on both sides of the interface.

### Activity models and transactions

Part 3 models Level 3 activities in four operations domains — production, quality, maintenance and inventory operations — each with activities such as definition management, resource management, detailed scheduling, dispatching, execution, data collection, tracking and performance analysis. Part 4 defines objects exchanged between those activities; Part 5 defines business-to-manufacturing transactions, combining objects with verbs (for example get, show, process, notify) and transaction patterns such as pull, push and publish. Parts 6–8 address messaging and alias services and information-exchange profiles for concrete implementations. Technology bindings (B2MML/XML, OPC UA, REST, brokers) implement these models; they are not the models themselves.

### Modern note: Unified Namespace (UNS) — not part of the standard

A Unified Namespace is an architectural pattern popularised in industry practice, not an ISA-95 requirement and not a formal standard in itself. In a UNS, systems publish current state to one shared, hierarchically organised namespace — commonly an MQTT topic tree whose structure borrows the ISA-95 equipment hierarchy (enterprise/site/area/line/cell/asset) — and consumers subscribe instead of building point-to-point links. Used well, ISA-95 supplies the naming hierarchy, equipment model and object definitions, while MQTT/Sparkplug or OPC UA supply transport and payload conventions. Used badly, a broker becomes an ungoverned dumping ground with no topic ownership, units, quality or command authorisation. A UNS does not replace transactional Level 3/4 exchanges (order release, confirmations, material movements) that need acknowledgement, reconciliation and audit; it complements them for state and event distribution. Keep the distinction explicit in architecture documents: "ISA-95-aligned hierarchy" is a design choice, not a conformance claim.

## Practical guidance

1. **Draw functions before networks.** Place each application at a level by function and time horizon, then design networks and security zones (for example per ISA/IEC 62443) as a separate, related decision.
2. **Specify each interface as objects + verbs + rules.** For every exchange, document source and destination system of record, object and attributes, identifiers, units, trigger/timing, acknowledgement and error handling, and reconciliation when messages are lost or duplicated.
3. **Fix master data ownership.** Product definition, material masters, equipment hierarchy and personnel data each need one owning system and a change process. Interfaces cannot repair two masters.
4. **Mind time and granularity.** Business systems plan in shifts, days and orders; control systems act in seconds and batches. Define aggregation, time-zone, clock-synchronisation and cut-off rules explicitly.
5. **Design for disconnection.** Decide what Level 3 continues to do when Level 4 is unreachable, how long schedules remain valid, and how performance data is buffered and replayed without double-counting production.
6. **Test with production-like scenarios**, including cancelled orders, partial quantities, rework, scrap, lot splits and equipment substitution — not only the happy path.
7. **If adopting a UNS, govern it:** topic-naming standard derived from the equipment hierarchy, payload schema with value/unit/quality/timestamp, publisher ownership, retained-message rules, access control separating read from command topics, and a historian strategy for history (a namespace holds current state, not the archive).

## Common mistakes

- **Treating levels as a network diagram or a purchasing rule** ("nothing may talk across levels"), then building unreviewed exceptions. Levels classify functions; data flows still need explicit design and security review.
- **"ISA-95 compliant" without part, edition or object list.** The claim is untestable until the exchanged objects and transactions are named.
- **Letting ERP directly drive Level 1/2** with no Level 3 buffering, validation or store-and-forward, coupling business-system outages to production.
- **Identifier drift:** the same material, equipment or order carrying different IDs, units or meanings in ERP, MES and control systems.
- **Confusing UNS with ISA-95 conformance**, or deploying a broker with no naming, schema, ownership or security governance.
- **Reporting only good quantities.** Without scrap, rework, downtime reasons and quality results, performance data cannot support planning or improvement.

## Limits and open questions

- This entry paraphrases models at orientation level; object attributes and transaction definitions must be read in the cited parts.
- ISA and IEC edition years diverge (Part 1 revised by ISA in 2025; IEC Part 2 in 2026). Multi-site programmes must pin editions per interface and plan migration when a part changes incompatibly.
- ISA-95 does not define cybersecurity controls, network segmentation, alarm management or functional safety. Combine it with the applicable standards for those decisions, and record which document governs which decision.

## Sources

- International Society of Automation (ISA), *ISA-95 Standards for Enterprise-Control System Integration*, accessed 2026-12-23, https://www.isa.org/standards/isa-95-series-of-standards
- ISA, *Update to ISA-95 Standard Addresses Integration of Enterprise and Manufacturing Control Systems* (ANSI/ISA-95.00.01-2025), 2025, https://www.isa.org/article/update-to-isa-95-standard-addresses-integration-of
- ISA, *ANSI/ISA-95 Standards Bundle*, accessed 2026-12-23, https://www.isa.org/standard/ansi-isa-95-standards-bundle
- International Electrotechnical Commission (IEC), *IEC 62264-2:2026 — Enterprise-Control System Integration, Part 2*, 2026, https://webstore.iec.ch/en/publication/75127
