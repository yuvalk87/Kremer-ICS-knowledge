# OT asset inventory

- **Area:** OT cybersecurity
- **Scope:** Building and maintaining an inventory of OT / IACS assets — controllers, I/O, drives, HMI/SCADA, historians, engineering workstations, network and security devices, remote-access paths and supporting software — as the foundation for risk assessment, segmentation, vulnerability management, backup and incident response. It does not authorise scanning or testing of a live plant; that requires site approval and procedures.
- **Standard or source edition:** CISA and partner agencies, *Foundations for OT Cybersecurity: Asset Inventory Guidance for Owners and Operators* (2025); CISA Cybersecurity Performance Goals 2.0, goal 2.A Manage Organizational Assets; NIST SP 800-82 Rev. 3 (2023); ISA/IEC 62443 series, especially part 3-2 on security risk assessment, zones and conduits. Guidance is paraphrased.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

You cannot protect, patch, segment, back up or recover what you do not know you have. CISA and partner agencies describe an OT asset inventory — an organised, regularly updated list of systems, hardware and software, with a taxonomy by function and criticality — as foundational to a defensible architecture. NIST SP 800-82 Rev. 3 likewise treats it as the basis for tracking and remediating vulnerabilities. The hard part is discovering assets without disturbing the process, and keeping the record true as the plant changes.

## Key concepts

### Why the inventory comes first

Every other OT security decision consumes the inventory: which assets sit in which zone, which conduits connect them, which firmware versions match a new vulnerability disclosure, which systems need backups and spares, what to isolate first in an incident, and what is obsolete and unsupported. An unknown device is simultaneously an unpatched device, an unmonitored path and an unrecoverable configuration. CISA's performance goals therefore put a maintained inventory of organisational assets, updated regularly and more often for critical IT and OT assets, near the start of the baseline.

### Taxonomy: function and criticality

A flat list of addresses is not enough. Classify each asset by **function** — control, safety-related, monitoring, engineering, network, security, supporting infrastructure — and by **criticality**: the safety, environmental, quality and production consequence if it fails or is compromised. CISA's sample taxonomies draw on the ISA/IEC 62443 model of zones and conduits, which is also how the inventory feeds a 62443-3-2 risk assessment: define the system under consideration, partition assets that share security requirements into zones, define the conduits between them, and set target security levels per zone. Without an inventory, that partitioning is guesswork.

### What to collect

CISA's 2025 guidance names fourteen high-priority attributes to collect first: active/supported communication protocols, asset criticality, asset number, asset role/type, hostname, IP address, logging, MAC address, manufacturer, model, operating system, physical location, ports/services, and user accounts. For control engineering, add the fields recovery and lifecycle decisions need:

| Field group | Examples |
| --- | --- |
| Identity | Unique asset ID, role/type, function, owner, criticality, physical location |
| Product | Manufacturer, model, serial number, hardware revision, firmware and software versions, support/end-of-life status |
| Network | Addresses, protocols in use, ports/services, zone and conduit membership, remote-access path |
| Configuration | Project/configuration version, backup location and last restore test, licence dependencies |
| Operations | Logging capability, user accounts and roles (not passwords), patch/compensating-control status, dependencies on other assets |

Record *unknown* honestly; a guessed firmware version is a future incident.

### Passive versus active discovery

**Passive discovery** observes existing traffic — typically a copy from a switch mirror port or tap — and adds no traffic of its own. It reveals which devices communicate, over which protocols, and often manufacturer/model detail carried in normal traffic. NIST SP 800-82 Rev. 3 describes passive scanning as inspecting existing traffic without introducing additional traffic. Its limits are structural: it sees only devices that communicate, only where you listen, and may need to observe across a full operating cycle — including rare operations such as backups, batch changes or weekly reports — before the picture is representative. Serial, standalone and silent devices remain invisible.

**Active discovery** sends packets to devices to elicit replies: address sweeps, port probes, protocol-native queries, vulnerability scans. In office IT this is routine; in OT it can destabilise sensitive or legacy devices whose network stacks were built for a few known peers. NIST advises extreme caution, testing automated tools on offline or representative systems first, and scheduling active scans during planned outages where possible. A generic IT vulnerability scanner pointed at a live control network is a process-safety decision, not an IT task — and usually the wrong one.

**Documentation and walk-down** complete the picture: drawings, project files, configuration exports, purchase records, and physically inspecting cabinets and nameplates. This is the only method that reliably finds unnetworked, serial and forgotten devices — the cellular router fitted for one alarm, the engineering laptop in a cupboard.

## Practical guidance

1. **Define scope, owners and roles first.** Which areas, zones and asset types are in scope; who collects, who validates, who owns each record. Governance before tools, as CISA's five steps set out: define scope and objectives, identify assets and collect attributes, create a taxonomy, manage and collect data, implement life-cycle management.
2. **Start from documents and a walk-down,** then add passive discovery at well-chosen listening points — zone boundaries and critical cells — for at least one full operating cycle.
3. **Reconcile the three views.** Assets in drawings but never seen communicating, and devices communicating but in no drawing, are both findings. Investigate each; do not silently delete either.
4. **Use active queries only under control:** OT-aware methods, tested offline first, scoped to named assets, scheduled with operations — preferably in a planned outage — with a stop condition and someone watching the process. Record approval like any other plant intervention.
5. **Store the inventory as sensitive information.** A complete list of controllers, versions, addresses and functions is exactly the map an attacker wants. Restrict access by role, log it, encrypt where appropriate, and never circulate it as an uncontrolled spreadsheet or paste it into external tools.
6. **Keep it current through change, not campaigns.** Update on installation, replacement, firmware/software change, network change and decommissioning, tied into management of change; re-validate periodically, more often for critical assets. An inventory that is accurate once a year is wrong for most of the year.
7. **Use it, visibly:** match new vulnerability disclosures against manufacturer/model/version, drive zone-and-conduit design and firewall rule review, scope backups and restore tests, plan obsolescence replacement, and brief incident response on what to isolate first. An inventory nobody queries decays.
8. **Track confidence per record:** source (walk-down, passive, document), date last verified, and which fields are unknown. Confidence metadata turns arguments about the list into a work plan.

Pre-start checklist:

- [ ] Scope, owners and validation roles agreed with operations and control engineering
- [ ] Document set gathered: drawings, project files, network configurations
- [ ] Passive listening points chosen; observation period covers a full operating cycle
- [ ] Walk-down planned for cabinets, serial and standalone devices
- [ ] Active discovery, if any, approved, offline-tested, outage-scheduled, with stop condition
- [ ] Update triggers wired into MOC, procurement and decommissioning

## Common mistakes

- **Running an IT scanner against a live control network** to "just get the list", and tripping or freezing a legacy device.
- **Passive-only complacency:** assuming silence means absence, missing serial, standby and rarely communicating assets.
- **Inventory as a one-off project,** accurate at handover and stale within months because change processes never update it.
- **Collecting addresses without context:** no function, criticality, owner or zone, so the list cannot support a single risk decision.
- **Guessing attributes** — firmware, model, support status — instead of recording unknown and verifying.
- **Treating the inventory as harmless paperwork,** mailing it around or uploading it to external services, handing out a plant roadmap.
- **Forgetting supporting assets:** engineering workstations, licence servers, time sources, network devices and remote-access paths are part of the attack surface and of recovery.

## Limits and open questions

- No discovery method is complete. Passive misses the silent, active risks the fragile, walk-downs age. State coverage limits explicitly rather than claiming completeness.
- Legacy and proprietary devices may not expose version or configuration detail by any safe method; record the limit and compensate with spares, documented configuration and segmentation.
- Inventory tooling that sends results outside the plant creates a new conduit; assess it under the same zone-and-conduit discipline as any other connection.

## Sources

- Cybersecurity and Infrastructure Security Agency (CISA) and partner agencies, *Foundations for OT Cybersecurity: Asset Inventory Guidance for Owners and Operators*, 2025. https://www.cisa.gov/resources-tools/resources/foundations-ot-cybersecurity-asset-inventory-guidance-owners-and-operators
- Cybersecurity and Infrastructure Security Agency (CISA), *Cybersecurity Performance Goals 2.0 (CPG 2.0)*, goal 2.A Manage Organizational Assets. https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0
- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- International Society of Automation (ISA), *ISA/IEC 62443 Standards for Industrial Cybersecurity* (series overview). https://www.isa.org/standards/isa-62443-series-of-standards
- Cybersecurity and Infrastructure Security Agency (CISA) et al., *Primary Mitigations to Reduce Cyber Threats to Operational Technology*, 2025. https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
