# Purdue Model, ICS Architecture and Risk by Layer

- **Area:** OT cybersecurity
- **Scope:** Industrial control system (ICS) architecture and defensive risk analysis in process, utility and manufacturing environments. This entry explains how to use the Purdue level model as an analysis tool; it does not replace a site risk assessment, hazard analysis, vendor documentation or the responsible engineer's judgment, and it contains no site-specific network information.
- **Standard or source edition:** NIST SP 800-82 Rev. 3 (2023) for OT architecture guidance; ISA/IEC 62443 for zones, conduits and security levels (see [`iec-62443.md`](../standards/iec-62443.md)); Israel National Cyber Directorate (INCD) ICS guidance v1.0 (2020) as a national-guidance cross-check.
- **Last reviewed:** 2026-12-31
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

The Purdue model divides an industrial system into functional levels, from the physical process (Level 0) to enterprise IT (Levels 4–5), with an industrial demilitarized zone (IDMZ, often called Level 3.5) between operations and the business network. It began as a computer-integrated-manufacturing reference model, not a security standard: it requires nothing by itself. Its defensive value is as a shared map. Once every asset and connection is placed on a level, an engineer can ask the questions that actually reduce risk: which connections cross a boundary, in which direction, carrying what function, owned by whom, and what happens to the process if that path is abused or lost. Risk lives less in the levels than in the transitions between them.

## Key concepts

### The levels

| Level | Function | Typical assets |
| --- | --- | --- |
| 0 | Physical process | Sensors, transmitters, actuators, valves, drives, safety final elements |
| 1 | Basic control | PLCs, RTUs, DCS controllers, protective relays, safety logic solvers |
| 2 | Area supervisory control | Operator HMIs, SCADA servers, alarm stations for one area or line |
| 3 | Site operations | Plant historian, MES/batch, engineering workstations, OT domain services |
| 3.5 | Industrial DMZ (IDMZ) | Jump hosts, historian replicas, patch/antivirus staging, file-transfer and remote-access brokers |
| 4 | Site business | ERP, scheduling, office users and servers |
| 5 | Enterprise / external | Corporate IT, internet-facing services, cloud, partners |

Level numbering and asset placement vary between sources and sites — an engineering workstation is often drawn at Level 3, a historian may exist at Levels 3 and 3.5 as original and replica. Record the site's own placement decision; do not argue from the diagram. What matters is that no business or internet path reaches Levels 0–2 directly, and that every crossing is deliberate.

For very small, simple installations a reduced "triangle" view is sometimes used — process/control, supervisory, and business functions with a guarded boundary between operations and IT. It is acceptable only while the system really is small: once there are multiple areas, vendors, historians or remote users, the triangle hides exactly the boundaries that need managing, and the full level view should replace it.

### Safety first, then availability and integrity

Office IT usually orders its goals confidentiality, integrity, availability (CIA). In OT the physical process changes the order: safety of people, environment and equipment stands above all three, and availability and integrity of control normally outweigh confidentiality — the shorthand "AIC". Treat AIC as a rule of thumb, not a ranked law. A manipulated setpoint or logic download (integrity) can be worse than a stopped line (availability), and confidentiality still matters: recipes, logic programs and network drawings are reconnaissance material for an attacker. NIST SP 800-82 Rev. 3 states the typical OT ordering explicitly: security objectives typically prioritize integrity and availability, followed by confidentiality, with safety as an overarching priority. That is a typical ordering, not a licence to drop any of the three; weight them by consequence per zone, and note that a Rev. 4 draft was issued for comment in 2026, so check the current final edition before specification.

### Why OT defence differs from IT defence

- **Consequence is physical.** A cyber event can stop production, damage equipment, release material or injure people, not only lose data.
- **Availability is continuous.** Shutdowns are planned far in advance; patching, rebooting and scanning must fit process windows and vendor support, and active vulnerability scanning can destabilise fragile devices.
- **Lifecycles are long.** Controllers and field devices serve for decades, often past vendor support, with limited CPU, memory and security features; compensating controls (segmentation, allowlisting, monitoring) carry weight that patching carries in IT.
- **Protocols were built for trust.** Many classic industrial protocols have no authentication or encryption; whoever can reach the controller can often command it. Network reachability is therefore a safety-relevant property.
- **Change is hazardous.** Every change — logic, firmware, firewall rule, account — needs testing, rollback thinking and management of change; an untested security control that blocks control traffic is itself an incident.

### Risk by layer and by transition

Assess each level and, separately, each crossing between levels:

- **Level 0:** false or manipulated measurement and actuation — swapped, spoofed or miscalibrated field devices, tampered wiring. Defence is physical protection, calibration and plausibility checks, and independent protection layers.
- **Transition 0–1:** fieldbus and hardwired links carrying unauthenticated values; a compromised or substituted device feeds the controller a believable lie. Know which devices can write, and alarm on impossible values and rates of change.
- **Level 1:** the highest-consequence target — changed logic, configuration or firmware in a PLC/RTU, or a stopped controller. Protect program downloads as a privileged, logged, approved operation; keep verified logic backups (see [`backup-restore-recovery.md`](backup-restore-recovery.md)).
- **Transition 1–2:** controller-to-supervisory traffic, often over TCP-based industrial protocols or legacy serial links. Wireless or bridged paths here quietly erase segmentation; firewall rules must be protocol- and function-aware where the risk justifies it, not only port-aware.
- **Level 2:** HMI and SCADA hosts, frequently old, unpatched and physically accessible in control rooms; removable media and shared operator accounts are classic entry points. Harden, allowlist, control USB, and give operators named accounts where the platform supports it.
- **Level 3:** engineering workstations hold the keys to Level 1; historians and domain services aggregate value and reach. Treat engineering stations as privileged assets with the strictest account, media and change discipline on site.
- **IDMZ (3.5):** every IT/OT service terminates here — historian replica for business queries, jump host for remote sessions, staging for patches and files. Nothing should pass through it transparently; each brokered service has an owner, an allowed direction and logging.
- **Levels 4–5 and external connectivity:** email, web, cloud analytics and vendor support platforms are the usual entry route, not the PLC. Vendor and integrator access is a conduit like any other: named, time-bound, site-approved and logged (see [`remote-access-and-vendors.md`](remote-access-and-vendors.md)).
- **Test lab / digital twin:** a lab that mirrors the control system is valuable for patch and logic testing and operator training, but its connection to production is a conduit that can carry malware or wrong logic back. Design its isolation and data flows explicitly; "it is only the lab" is not a control.

### From levels to zones and conduits

Purdue levels describe function; IEC 62443 zones and conduits describe required protection. Use both: place assets on levels to find the boundaries, then group assets into zones by consequence and required security level, and define each conduit with allowed source, destination, protocol/function, authentication, logging and a way to disable it. A VLAN is not automatically a zone, and two assets on the same Purdue level may still belong in different zones (for example a safety system and a packaging line at Level 1).

## Practical guidance

1. **Inventory first.** You cannot place what you do not know exists. Build the asset and connection inventory before drawing boundaries (see [`ot-asset-inventory.md`](ot-asset-inventory.md)).
2. **Draw the real paths, including the forgotten ones:** vendor modems, dual-homed workstations, engineering laptops, wireless links, cloud connectors, lab connections, removable-media workflows.
3. **Allow connections only between adjacent levels** as the default rule, and prevent Level 4/5 systems from communicating directly with Levels 0–2. Every exception is a documented conduit with an owner and a reason.
4. **Terminate, don't tunnel.** Business queries end at the historian replica; remote sessions end at the jump host; files end at a staging service that scans them. Direct pass-through defeats the IDMZ.
5. **Design firewalls per boundary, not per box.** Rules state who may initiate, to what, with which industrial function (read vs. write vs. program), and are tested so that a rule error cannot silently stop or expose control. Verify that security devices do not create a single point of failure for the process.
6. **Run risk management as a cycle:** identify attack scenarios and consequences, map assets and existing policy gaps, estimate impact and likelihood, choose controls, and record the treatment decision — mitigate, avoid, transfer or accept — with an owner and a review date. Repeat when the plant, threats or organisation change; a one-time assessment decays.
7. **Select controls by risk and operability, in families:** governance and policy; asset and risk management; network segmentation and conduit control; identity and privileged-access management; endpoint hardening and application control; removable-media control; patch and vulnerability management fitted to shutdowns; logging and ICS-aware monitoring; backup and tested recovery; incident response exercised with operations; physical protection; supplier and procurement requirements; training for operators, engineers and IT staff who touch OT.
8. **Compensate honestly.** Where a legacy device cannot be patched or authenticated, say so, isolate it, monitor its conduit, restrict who can reach it, and record the residual risk and its owner. A compensating control that nobody operates is decoration.

## Common mistakes

- Treating the Purdue diagram as compliance: levels drawn, but flat reachability underneath.
- An IDMZ that exists on paper while a historian, workstation or vendor tunnel bypasses it.
- Firewall rules that allow a whole subnet or a whole protocol where one host and one read-only function were needed.
- Protecting the network and forgetting the engineering workstation, the laptop and the USB stick — the paths that legitimately reach Level 1.
- Copying IT practice unchanged: aggressive scanning, forced reboots, cloud agents on fragile hosts, or confidentiality-first priorities that leave control integrity unguarded.
- Risk registers with scores but no treatment decision, owner or review date; accepted risks that nobody remembers accepting.
- A test lab or digital twin connected to production without the conduit discipline applied to every other boundary.

## Limits and open questions

- This entry is defensive architecture guidance at orientation level. Site design must follow the site's risk assessment, hazard analysis, vendor documentation, applicable regulation and the responsible engineer's judgment.
- Modern architectures — cloud historians, edge analytics, wireless instrumentation, IIoT platforms — do not always fit a strict level hierarchy. NIST SP 800-82 Rev. 3 presents such models alongside Purdue; the boundary and conduit questions in this entry still apply, even when the drawing changes.
- National guidance (for example the INCD booklet) and sector rules change; check current editions before specification or audit.

## Sources

- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- International Society of Automation (ISA), *ISA/IEC 62443 Standards for Industrial Cybersecurity*. https://www.isa.org/standards/isa-62443-series-of-standards
- Cybersecurity and Infrastructure Security Agency (CISA) and partners, *Primary Mitigations to Reduce Cyber Threats to Operational Technology*, 2025. https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
- Israel National Cyber Directorate (INCD), *Reducing Cyber Risks for Industrial Control Systems (ICS)*, professional expansion, version 1.0, 2020 (Hebrew). https://www.gov.il/BlobFolder/generalpage/icssolutions/he/ICS_booklet.pdf
