# The Definitive OT Architecture Record: One Living View of Assets, Connectivity and Third Parties

- **Area:** OT cybersecurity
- **Scope:** Building and maintaining a definitive record of OT architecture — assets, internal and external connectivity, zones and conduits, third-party access, and the business impact context around them — as the basis for risk-based security decisions. This entry is about the living architecture record; the asset-inventory fields and discovery methods themselves are covered in [`ot-asset-inventory.md`](ot-asset-inventory.md) and are not repeated here.
- **Standard or source edition:** UK National Cyber Security Centre (NCSC) and international partners, *Creating and maintaining a definitive view of your OT architecture* (2025); CISA and partner agencies, *Foundations for OT Cybersecurity: Asset Inventory Guidance for Owners and Operators* (2025).
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the definitive-record concept, its five principles and prioritisation logic; medium for tooling choices, which depend on estate size and existing engineering systems.
- **Reviewer:** Kremer ICS Academy

## Summary

Most plants can produce an asset list. Far fewer can answer, from one authoritative place, how those assets connect to each other and to the outside world, which third parties can reach or reconfigure them, what each system does for the business, and what breaks if it is compromised or isolated. The NCSC and partners call that continually updated, accurate view the **definitive record**: not a one-off survey or a drawing frozen at commissioning, but an evolving collection whose changes are recorded so it stays authoritative. An inventory says what exists; the definitive record says how it hangs together and why it matters, which is the level at which segmentation, patching, monitoring and isolation decisions are actually made.

## Key concepts

### Record, not snapshot

A snapshot begins ageing immediately: a vendor laptop joins, a firewall rule widens, a skid arrives with its own cellular router. The definitive record counters decay with process — defined sources, validation, change management and ownership — so that at any moment it can be trusted for a decision under pressure, such as isolating a zone during an incident. If engineers keep private spreadsheets because the official record is wrong, the record has already failed, whatever tool holds it.

### The five principles

The joint guidance frames five principles as goals to achieve, not minimum requirements:

1. **Define processes for establishing and maintaining the record.** Gather from multiple sources — existing inventories, configuration files, passive monitoring, and carefully approved active checks — validate for completeness, accuracy and consistency, then maintain integrity through change control with clearly assigned duties.
2. **Establish an OT information security management programme.** The record needs governance: an owner, risk-management framing, and integration with how the organisation already manages safety, change and engineering standards, rather than life as a security-team side project.
3. **Identify and categorise assets to support risk-based decisions.** Classify by criticality, exposure and availability requirement, in business context. A safety controller, a boundary firewall and a regional SCADA platform may all be "critical", but for different reasons that imply different controls.
4. **Identify and document connectivity within the OT system.** Internal flows between assets and zones, protocols in use, conduits and their rules, redundancy and latency constraints — the paths along which both process data and an attacker would travel.
5. **Understand and document third-party risks.** Which vendors, integrators and service providers connect, how, with what privilege, under what contract and monitoring — especially connections that can change configuration or directly affect the process.

### Prioritise where impact and exposure meet

No brownfield estate records everything at once. The guidance prioritises systems by business or national impact, by third-party connections that can reconfigure or control, and by overall exposure to external services whose security controls the organisation does not set. That ordering produces early value: the systems most likely to hurt you are understood first, and the record grows outward from them.

### What the record contains beyond the inventory

- **Components** with criticality, exposure and availability categorisation, including software, virtual systems and digital services, not only physical devices.
- **Connectivity**: internal and external flows, protocols, boundary crossings, remote-access paths, and constraints such as bandwidth or timing that limit security options.
- **Architecture and rationale**: zones, conduits and segmentation, redundancy and high-availability design, and the documented reasoning behind choices, so a future engineer can tell a deliberate exception from an accident.
- **Supply chain and third-party access**: who connects, how they are authenticated and monitored, and what they are allowed to change.
- **Impact context**: operational, safety, environmental and financial consequence if a system or connection fails or is compromised, which is what turns technical facts into proportionate controls.

### The record is itself sensitive

A complete map of assets, paths and third-party access is exactly what an attacker would want. Store it with need-to-know access, integrity protection and secure change control, and think carefully about which extracts leave the organisation for auditors, insurers or vendors.

## Practical guidance

### Build from what already exists

Start by harvesting rather than surveying from zero: engineering drawings and cause-and-effect charts, control-system configuration exports, network device configurations, firewall rule bases, historian tag and interface lists, procurement and maintenance records, vendor support contracts, and passive network monitoring where deployed. Reconcile conflicts explicitly; a disagreement between the drawing and the firewall is a finding, not a formatting problem. CISA's asset-inventory guidance provides the asset-level foundation this record builds on.

### Wire the record into change management

The record stays definitive only if change flows through it. Make updating the record a defined step in management of change, project handover, vendor-visit close-out and firewall-rule approval. New connections follow the approval discipline in [`secure-connectivity-principles.md`](secure-connectivity-principles.md) and land in the record before they go live, with owner and expiry. Periodically reconcile the record against observed reality — passive monitoring, boundary logs, account lists — and treat unexplained differences as potential unauthorised change.

### Use it for decisions, visibly

The record earns its maintenance cost when decisions cite it: which zone to segment first, which vulnerabilities matter because of the paths behind them (see [`risk-based-vulnerability-management.md`](risk-based-vulnerability-management.md)), where monitoring sensors belong, what isolation would actually sever, which third-party account to disable first in an incident. If a decision cannot be traced to the record, either the record or the decision process has a gap.

### Keep it usable

One authoritative record does not mean one giant diagram. Layer it: an estate view for leadership, zone and conduit views for architecture decisions, system views for engineering, and queryable data underneath for inventory, vulnerability matching and audit. Version it, date it, and show confidence or last-verified dates per system so users know where the record is strong and where it is still assumed.

### Measures of record health

Percentage of prioritised systems with complete asset, connectivity and third-party sections; age of last verification per system; number of reconciliation differences found and closed per period; changes implemented without a record update; time to answer an incident question — "what connects to this controller, and who can reach it?" — from the record alone.

## Common mistakes

- Treating the record as a one-off project deliverable instead of a maintained process with an owner.
- Recording assets without connectivity or third parties, producing an inventory that cannot support architecture decisions.
- Documenting the intended design rather than the as-built, as-operated reality, including temporary links that never left.
- Letting the record live in one engineer's head or mailbox, so it leaves when they do.
- Over-collecting detail nobody maintains, instead of the fields decisions actually consume.
- Sharing the full record widely because it is "just documentation".

## Limits

- The five principles are goals; brownfield estates will approach them incrementally, and the record should state its own coverage and confidence honestly rather than imply completeness.
- Discovery methods have safety limits in live OT; active techniques need site approval and procedures, and passive observation cannot see everything, particularly inside encrypted or proprietary flows.
- The record supports risk decisions but does not make them; consequence judgments still need operations, process safety and the responsible engineer.
- Tooling can hold the record but cannot create the governance; buying a platform before assigning ownership and change process usually preserves the same gaps in a new format.

## Sources

- UK National Cyber Security Centre (NCSC) and international partners, *Creating and maintaining a definitive view of your OT architecture*, 2025. https://www.ncsc.gov.uk/collection/operational-technology/definitive-architecture-view/introduction
- Cybersecurity and Infrastructure Security Agency (CISA) and partner agencies, *Foundations for OT Cybersecurity: Asset Inventory Guidance for Owners and Operators*, 2025. https://www.cisa.gov/resources-tools/resources/foundations-ot-cybersecurity-asset-inventory-guidance-owners-and-operators
