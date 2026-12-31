# Secure Connectivity Principles for OT: Every Connection Earns Its Place

- **Area:** OT cybersecurity
- **Scope:** Designing, approving and operating connections into and within operational technology: enterprise links, vendor and remote access, cloud and data-sharing flows, and internal conduits between zones. Defensive architecture guidance only; it does not authorise changes to a live plant, which follow site procedures and hazard analysis.
- **Standard or source edition:** UK National Cyber Security Centre (NCSC) and international partners, *Secure Connectivity Principles for Operational Technology* (eight principles); NCSC and partners, *Creating and maintaining a definitive view of your OT architecture* (2025), used here for the architecture record that connectivity decisions depend on.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the eight principles and their intent; medium for site-specific designs, which depend on process criticality, legacy constraints and regulation.
- **Reviewer:** Kremer ICS Academy

## Summary

Modern OT is connected OT: historians feed enterprise dashboards, vendors support equipment remotely, and cloud services analyse plant data. Each connection is also a path an attacker can travel in the opposite direction. The eight secure connectivity principles treat connectivity as a deliberate, owned and reversible decision rather than an accident of projects. Justify each connection, expose as little as possible, funnel what remains through a small number of standard paths, use secure protocols, harden the boundary, assume compromise and limit its impact, log and monitor everything, and keep a tested plan to isolate OT when — not if — a connection must be cut. The principles only work on top of an accurate architecture record; you cannot secure connections you have not found.

## Key concepts

### The eight principles

1. **Balance the risks and opportunities.** Every connection needs a documented business case: what benefit it delivers, what risk and dependency it introduces, who owns that risk, and what happens if the connection is compromised or simply unavailable. Connectivity is justified, threat-modelled and revisited, never assumed permanent because a project installed it.
2. **Limit the exposure of your connectivity.** OT systems should not be directly reachable from external networks. Prefer outbound-initiated, brokered and time-limited connections over always-on inbound paths, and actively hunt for accidental exposure such as internet-reachable devices and forgotten modems or tunnels.
3. **Centralise and standardise network connections.** Replace ad hoc vendor VPNs and one-off links with a small number of hardened, repeatable patterns for remote access, data sharing and support. Fewer patterns means uniform controls, uniform logging and fewer surprises during an incident.
4. **Use standardised and secure protocols.** Default to the secure variant of industrial protocols — for example DNP3 Secure Authentication, CIP Security, Modbus Security or OPC UA in place of OPC DA — with authentication, integrity and, where the boundary demands it, encryption. Validate protocol structure and data values against a known-good schema at trust boundaries, keep cryptographic agility so algorithms can be replaced over a long asset life, and require a documented business case plus compensating controls for any insecure protocol that remains.
5. **Harden your OT boundary.** Treat the boundary as a maintained security platform: modern, supportable firewalls and gateways, strong authentication, least-privilege rules with named sources and destinations, default credentials removed, unused services off, and hardware-enforced one-way flows where the data only needs to leave.
6. **Limit the impact of compromise.** Segment inside OT as well as at its edge, so one compromised host cannot reach every controller. Micro-segmentation, separation of duties, an industrial DMZ and least-reach sessions all serve the same goal: a breach stays a local problem instead of becoming loss of view or loss of control.
7. **Ensure all connectivity is logged and monitored.** A connection that produces no usable logs is a connection you cannot defend or investigate. Log authentication, session start and stop, configuration change and boundary crossings; monitor them with OT context; and state coverage honestly by zone and conduit.
8. **Establish an isolation plan.** Decide in advance how OT is separated from enterprise, vendor and cloud connections during an incident, who may order it, what local view and control remain, and how reconnection is verified. An isolation plan that has never been exercised is a hypothesis.

### Exposure is a property of the path, not the intention

A vendor tunnel installed for one commissioning week, a historian replication rule widened for troubleshooting, a cellular router on a skid: each is connectivity whether or not anyone approved it as permanent. Principle 2 therefore starts with discovery against the definitive architecture record (see [`definitive-ot-architecture-record.md`](definitive-ot-architecture-record.md)) and repeats on a cadence, because exposure reappears with every project and maintenance visit.

### Confidentiality, integrity, availability — weighted per connection

OT rightly prioritises availability, but that does not make integrity and confidentiality optional. In field networks, authentication and integrity stop unauthorised commands; at north–south boundaries, encryption stops an observer learning how to affect the process. The weighting is a per-connection engineering decision, recorded with the business case, not a blanket excuse to run cleartext everywhere.

### Broker, do not bridge

Data should be brokered through the DMZ rather than bridged end to end: replicate the historian outward through a controlled, preferably unidirectional mechanism, let enterprise users query the DMZ copy through an authenticated API, and keep industrial control protocols inside isolated OT segments. Remote human access follows the same pattern through one controlled door, as detailed in [`remote-access-and-vendors.md`](remote-access-and-vendors.md).

## Practical guidance

### Approving a new connection

Require a short connection record before implementation: purpose and business owner; source, destination, protocol and direction; data classification; authentication and authorisation; logging destination; exposure window (always-on or just-in-time); failure behaviour when the far end is down or hostile; isolation method; review or expiry date. If the record cannot be filled in, the connection is not ready. Temporary connections get an automatic expiry, not a diary note.

### Reviewing existing connectivity

- Reconcile firewall rules, VPN accounts, cellular and wireless links, cloud connectors and vendor tools against the architecture record; investigate every difference.
- Remove or time-limit always-on paths; convert standing vendor access to approved, per-session access.
- Replace insecure protocol use at boundaries first, where exposure is highest, and keep a migration roadmap for the rest tied to asset renewal.
- Test that boundary devices themselves are patched, backed up, monitored and replaceable; an end-of-life firewall is a finding, not a fixture.

### Designing for the bad day

Exercise isolation at least as a tabletop and, where safe, technically: sever enterprise and vendor connectivity, confirm operators keep local view and control, confirm safety functions are independent, and rehearse the decision rights and communications when email and enterprise identity are unavailable. Record how long isolation can be sustained — licences, time synchronisation, historian buffering and support arrangements all degrade eventually — and what triggers reconnection.

### Metrics that show the principles are real

Count connections with a current owner and business case; always-on external paths; dormant accounts and tunnels found per review; percentage of boundary flows logged and monitored; time to isolate in exercises; insecure-protocol exceptions with expiry dates. Report these, not the number of firewalls owned.

## Common mistakes

- Approving connectivity per project and never reviewing the accumulated whole.
- A hardened perimeter with a flat interior, so one foothold reaches every zone.
- Encryption treated as the whole answer while authentication, authorisation and logging stay weak.
- Legacy protocols exposed at the boundary because "it is only data", when the same path carries writes.
- Isolation plans that depend on the same enterprise systems the incident may have taken down.
- Monitoring the boundary but not the vendor session, jump host or engineering workstation behind it.

## Limits

- The principles are goals to design toward, not a checklist that certifies a site; legacy and safety constraints may force documented exceptions with compensating controls.
- Centralising connections concentrates risk in the central path; it must be hardened, monitored and given a tested fallback, or standardisation becomes a single point of compromise.
- Protocol migration depends on device capability and vendor support; roadmaps must align with outage windows and lifecycle plans rather than security preference alone.
- National regulation and sector rules may prescribe specific boundary controls; verify current requirements for the site.

## Sources

- UK National Cyber Security Centre (NCSC) and international partners, *Secure Connectivity Principles for Operational Technology*. https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity
- UK National Cyber Security Centre (NCSC) and partners, *Secure Connectivity Principles for Operational Technology*, Principle 4: Use standardised and secure protocols. https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-4
- UK National Cyber Security Centre (NCSC) and partners, *Creating and maintaining a definitive view of your OT architecture*, 2025. https://www.ncsc.gov.uk/collection/operational-technology/definitive-architecture-view/introduction
