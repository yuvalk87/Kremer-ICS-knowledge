# Defensive Remote Access and Vendor Access to OT

- **Area:** OT cybersecurity
- **Scope:** Interactive remote access (גישה מרחוק) by employees, integrators, equipment vendors and managed service providers into OT / IACS environments, including access from enterprise IT into OT. Covers architecture, identity, session control and vendor governance. It does not cover product-specific configuration steps.
- **Standard or source edition:** NIST SP 800-82 Rev. 3 (2023); CISA joint guidance on primary OT mitigations (2025), internet exposure reduction and secure connectivity principles for OT; ISA/IEC 62443 concepts for zones, conduits and service providers (parts 2-4, 3-2, 3-3). Guidance is paraphrased; contractual requirements should cite the exact document and edition adopted by the site.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

Remote access is often the shortest path from the internet or enterprise IT into a control system, and vendor access is frequently the least governed part of it. The defensive pattern on which CISA, NIST and ISA/IEC 62443 converge is consistent: know every path in, remove what is not needed, route what remains through one centrally managed, monitored entry point in an industrial DMZ (אזור מפורז תעשייתי), require a named individual identity with phishing-resistant multi-factor authentication (MFA, אימות רב־שלבי), grant least-privilege access to a specific asset for a limited time, record the session, and be able to cut it off immediately. A remote session that can change a running process is an operational act, not only an IT login: the control room must know who is connected, why, and how to stop it.

## Key concepts

### Inventory every path in

You cannot protect a path you do not know exists. The connectivity inventory (מיפוי חיבורים) should cover, at minimum:

- VPN and remote-desktop services, including tools installed by staff or vendors outside the approved design
- Vendor support links, cellular modems and routers inside panels or package units, and cloud-connected machines that "phone home"
- Access from enterprise IT into OT, historian or dashboard replication paths, and dual-homed hosts that bridge networks
- Integrator and vendor laptops that connect locally, removable-media workflows, and dormant accounts left after projects end

For each path record owner, business justification, source, destination zone and asset, authentication method, whether it is always on, and how it is disabled. Review the inventory after projects, vendor visits and network changes.

### One controlled front door: broker, DMZ and jump host

- **No direct internet exposure of OT assets.** Controllers, HMIs and engineering workstations should not be reachable directly from the public internet. CISA's primary OT mitigations start with removing OT connections to the public internet and securing necessary remote access instead.
- **Terminate remote access in an industrial DMZ**, not inside the control zone. A virtual private network (VPN) or access broker authenticates the user and lands the session in the DMZ.
- **Jump host / bastion host** (שרת קפיצה / תחנת מעבר מבוקרת): a hardened, patched, monitored intermediate system in the DMZ from which approved work is done. Firewall rules allow only the jump host to reach the agreed target assets on the agreed protocols. The user's own laptop never joins the OT network.
- **Least privilege per session** (הרשאה מינימלית): access is scoped to the specific asset, function and role needed for the task — view-only where viewing is enough, engineering rights only where a change is approved.
- In 62443 terms, each remote-access path is a **conduit** between zones and needs the same justification, target level and review as any other conduit.

### Named identity and strong authentication

- **Individual accounts only** (זהות אישית): no shared "vendor", "maintenance" or "operator" remote accounts. Accountability, revocation and session review all depend on knowing which person connected.
- **Phishing-resistant MFA** for every remote session, including vendors — preferably at the broker or jump host, so legacy assets behind it do not each need to support MFA. Where MFA genuinely cannot be applied, remove the remote path or add segmentation and compensating controls, and record the exception with an expiry date.
- **Separate OT credentials** from enterprise credentials where feasible, so one stolen enterprise password does not reach the control zone.
- Change default passwords, use strong unique passwords, and disable dormant accounts promptly — especially vendor accounts after a project or contract ends.

### Time-limited, approved and observable sessions

- **Off by default, on by approval:** vendor access is enabled for an approved window (חלון גישה מוגבל בזמן) tied to a work order or change record, then disabled automatically or by procedure. Always-on vendor tunnels should be the documented exception, not the default.
- **Operator awareness:** the control room is notified before and during sessions that can affect the process, and can terminate a session without needing the vendor's cooperation. A labelled "off switch" — a tested way to sever all remote access quickly — should exist and be drilled.
- **Logging and recording** (תיעוד ורישום): log who connected, from where, when, to which asset, and what changed. Session recording on the jump host, forwarded to protected central storage, supports both incident investigation and vendor accountability. Protect logs from modification by the people they record.
- **Change discipline:** remote changes follow the same management-of-change (MOC, ניהול שינויים) rules as local changes — approved scope, backup before change, verification after, and an updated record. "The vendor just logged in and fixed it" is not a change record.

### Vendors and service providers as part of the attack surface

A vendor's compromise can become the site's compromise through a trusted connection, and the same remote-access arrangement and credentials are sometimes reused across many customers. Governance therefore belongs in contracts and procurement, aligned with the service-provider expectations of ISA/IEC 62443-2-4:

- Named individuals, background and training expectations, and prompt notification when vendor personnel change
- Site-approved access method only; no vendor-installed modems, tunnels or remote tools without written approval
- Security incident and vulnerability notification duties with agreed time frames
- Rules for site data: what the vendor may copy, where it may be stored, and return or destruction at contract end
- Patch, firmware-signing and support-lifecycle commitments for supplied products
- Right to audit access logs and to suspend access during an incident

## Practical guidance

Design and operate remote access in this order:

1. **Ask whether remote access is needed at all.** Some tasks are safer on site or from an alternate control room. Remove unnecessary paths before securing necessary ones.
2. **Build the connectivity inventory** and close unknown or unjustified paths. Check package units and panels for modems as part of acceptance testing.
3. **Implement the single front door:** broker or VPN terminating in the industrial DMZ, hardened jump host, default-deny firewall rules on both sides, only the jump host reaching named targets.
4. **Enforce identity:** individual accounts, phishing-resistant MFA at entry, separate OT credentials, dormant-account review on a fixed cadence.
5. **Make sessions temporary and approved:** request, approve, enable, notify operations, work, disable, review logs. Automate expiry where the platform supports it.
6. **Record and review:** central, tamper-protected logs; alert on out-of-hours, first-seen or out-of-scope access; review vendor sessions against work orders.
7. **Harden and patch the edge first:** VPN gateways, brokers and jump hosts face outward and need a faster patch cadence than controllers, with tested rollback.
8. **Drill the off switch** and manual operation: the site must be able to run safely with remote access severed, and staff must know who may order the cut.

Minimum acceptance checklist for a new vendor connection:

- [ ] Path appears in the connectivity inventory with owner and justification
- [ ] No direct internet reachability to the OT asset
- [ ] Session lands in DMZ jump host; firewall allows only named targets and protocols
- [ ] Named individual account with phishing-resistant MFA; no shared credentials
- [ ] Access window approved, time-limited and notified to operations
- [ ] Logging and session recording verified end to end before first production use
- [ ] Contract terms cover incidents, data handling, personnel changes and access suspension
- [ ] Disable procedure tested, including out-of-hours contacts

## Common mistakes

- **Always-on vendor tunnel "for warranty"** with a shared account and no session logs. The site has outsourced a permanent door into the control zone.
- **MFA on the VPN, then flat access.** Strong authentication into an unsegmented network still lets one compromised account reach every controller. Authentication and least-privilege authorisation are separate controls.
- **Jump host that is just another workstation:** unpatched, dual-homed, with email and web browsing, and local admin for everyone. It becomes the weakest asset in the DMZ.
- **Cellular modem discovered during an incident.** Package-unit connectivity installed by a vendor and never entered in the inventory bypasses every other control.
- **Remote changes outside MOC.** Logic or setpoint changes with no backup, no approval and no record cannot be reviewed, reversed or learned from.
- **Accounts that outlive people and contracts.** Dormant vendor and ex-employee accounts are valid credentials waiting for misuse.
- **Recording nobody reviews.** Logs that are never alerted on or sampled provide forensic comfort only after the fact.

## Limits and open questions

- This entry is defensive architecture and governance guidance. It does not provide product configuration instructions, and site implementation must follow vendor documentation, hazard analysis and local regulation.
- Legacy assets may not support modern authentication, logging or patching. The compensating pattern is to place those controls on the broker, jump host and surrounding segmentation, and to document residual risk — not to expose the asset directly.
- Cloud-based remote access and vendor platforms shift part of the trust to the provider; evaluate data location, provider security practices and exit options before adoption.
- Emergency access (גישת חירום) needs a designed break-glass procedure that is fast, alarmed and reviewed afterwards; an undocumented back door is not an emergency procedure.

## Sources

- Cybersecurity and Infrastructure Security Agency (CISA), Federal Bureau of Investigation (FBI), Environmental Protection Agency (EPA) and Department of Energy (DOE), *Primary Mitigations to Reduce Cyber Threats to Operational Technology*, 2025, https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
- CISA, *Internet Exposure Reduction Guidance*, accessed 2026-12-23, https://www.cisa.gov/resources-tools/resources/exposure-reduction
- CISA and UK National Cyber Security Centre (NCSC-UK) with partners, *Secure Connectivity Principles for Operational Technology (OT)*, accessed 2026-12-23, https://www.cisa.gov/resources-tools/resources/secure-connectivity-principles-operational-technology-ot
- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023, https://csrc.nist.gov/pubs/sp/800/82/r3/final
- International Society of Automation (ISA), *ISA/IEC 62443 Standards for Industrial Cybersecurity*, accessed 2026-12-23, https://www.isa.org/standards/isa-62443-series-of-standards
