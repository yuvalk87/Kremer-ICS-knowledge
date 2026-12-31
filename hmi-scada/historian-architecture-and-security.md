# Historian Architecture and Security: Boundaries, Replication, Permissions and Asset Models

- **Area:** HMI-SCADA
- **Scope:** Designing and securing the historian as a boundary system: collection tier, archive, DMZ replication, user and application permissions, backup and recovery, and the asset model layered over raw tags. Data quality, compression and time behaviour are covered in [`historian-data-quality.md`](historian-data-quality.md) and are not repeated here.
- **Standard or source edition:** AVEVA PI System security best practices (2023 presentation material) and PI Asset Framework documentation as a worked vendor example; OPC UA Part 11, Historical Access (OPC 10000-11), for vendor-neutral historian access semantics. Product names are used as examples, not recommendations.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for architecture, boundary and permission principles; medium for product-specific mechanisms, which vary by vendor and version and must be verified against the installed release.
- **Reviewer:** Kremer ICS Academy

## Summary

The historian is typically one of the most connected systems in the plant: it collects from control networks, serves operations, engineering, quality, maintenance and management, and is often an early OT system that enterprise and cloud consumers ask to reach. That position makes it both the best source of operational truth and the most attractive bridge into OT. Historian architecture is therefore boundary engineering: collect without burdening control, replicate outward through a DMZ instead of opening inward paths, authenticate every user and application with least privilege, back up as if ransomware were scheduled, and put an asset model over the tag list so consumers query equipment, not cryptic point names.

## Key concepts

### Reference architecture: tiers and boundaries

A defensible historian design separates four functions, even when one product provides several of them:

1. **Collection tier** near the sources: interfaces, collectors or OPC UA clients that read from DCS, PLC and SCADA systems, buffer through outages (store-and-forward), and forward to the archive. Collectors belong in the control or operations zone, with read-only access to sources wherever the protocol allows.
2. **Archive** in the operations zone (ISA-95 Level 3): the time-series store, event store and configuration database. This is the system of record; direct enterprise access to it should not be the design.
3. **DMZ replica or brokered access tier:** a replicated historian, data broker or API gateway in the industrial DMZ serving enterprise, analytics and cloud consumers. Replication flows outward on defined conduits; enterprise queries terminate in the DMZ and never open sessions into Level 3 or below.
4. **Presentation and analytics:** trends, dashboards, reports and models, authenticated per user, reading from the replica for enterprise users and from the archive only for authorised operations users.

Every arrow between tiers is a conduit with an owner, allowed direction, protocol, authentication and logging. The common failure is the helpful exception: one direct database link or vendor tunnel "just for the historian" that quietly dissolves the boundary.

### Replication to the DMZ

Replication copies selected data — often all process data, sometimes aggregated or filtered subsets — from the operations archive to the DMZ tier. Design decisions that matter:

- **Direction and initiation:** the connection should be initiated from the more trusted side outward, or brokered so no inbound session into OT is required.
- **Scope:** replicate what enterprise consumers need; sensitive tags can be excluded or aggregated, by policy rather than by accident.
- **Latency and completeness:** state the expected replication lag and how gaps are detected and backfilled; a replica that silently falls behind produces confident, wrong reports.
- **Failure behaviour:** loss of the replica or the conduit must not affect collection or control. The plant runs without the DMZ tier; the DMZ tier does not run the plant.
- **Write-back:** the default answer is no. Any path that lets enterprise or cloud systems write values, setpoints or configuration into OT is a control path and must be engineered, authenticated and audited as one.

### Authentication and authorisation

Historian security fails most often at identity, not at the firewall. Vendor guidance for the AVEVA PI System illustrates the general pattern, which applies with different names in other products:

- **Prefer directory-backed authentication.** In PI terms, OpenID Connect (newer releases) and Windows Integrated Security with Kerberos rank above trust-based authentication (PI Trusts, which identify a client by application name, host and address rather than a proven user identity) and far above explicit logins with historian-local passwords. The principle is vendor-neutral: authenticate against the managed identity system, not a forgotten local account list.
- **Eliminate open trusts and shared accounts.** A trust that matches any client from a subnet, or a shared "operator" login, grants the same rights to everyone and destroys auditability. If trust-style authentication is unavoidable for an interface, bind it to multiple identifying parameters and the minimum identity.
- **Least privilege by group.** Assign permissions to groups and roles, not individuals; restrict administrative rights to named administrators; protect or disable the default administrator account and require passwords on every account.
- **Separate point security from data security.** Permission to see or edit a tag's configuration is different from permission to read or write its values. Collectors and buffers need write access to data and read access to configuration — not the reverse, and not both by default. Each interface and buffer should have its own identity with minimum rights, so one compromised collector cannot rewrite the archive.
- **Audit changes.** Configuration changes, manual value edits and permission changes must be attributable to a person. OPC UA Historical Access reflects the same expectation: modified historical values carry records of the original value and who changed it, with audit events.

### The asset model over the tags

Asset-framework style modelling — AVEVA PI Asset Framework (AF) is the worked example — layers equipment structure over the flat tag list:

- **Elements** represent assets (site, area, unit, pump, tank) in a hierarchy; **attributes** represent their properties and measurements, each referencing a historian point, a static value, a table or a calculation.
- **Templates** define an asset type once — a pump template with discharge pressure, motor current, running state and runtime attributes — and every pump element inherits the definition. Fix the template and every instance is fixed; configure attributes ad hoc per element and the model rots.
- **Analyses and event frames** compute derived values and capture episodes (a batch, a trip, a cleaning cycle) with start, end and context, so consumers query events instead of scanning raw trends.
- The model is governed data: naming, hierarchy, units and template changes go through management of change, with the same discipline as tag creation. An ungoverned asset model becomes a second, inconsistent tag list with better marketing.

### OPC UA Historical Access as the neutral interface

OPC 10000-11 defines how a historian appears in OPC UA: historical data and event nodes in the address space, raw and aggregate reads over time domains, bounding values, annotations, and explicit handling of gaps (reported as bad data-lost status rather than silently interpolated) and of modified values. For architecture, the value is substitutability: clients that speak Historical Access are not welded to one vendor's proprietary API. Specify the profiles and aggregate functions actually required, and test gap and quality behaviour, not only the happy-path trend.

### Backup and recovery

The archive is a ransomware and corruption target precisely because it holds the plant's memory. Vendor best practice and general OT guidance converge:

- **Scheduled, application-consistent backups** of archive files, configuration and asset-model databases, taken off-peak with incremental strategies where supported.
- **Two-phase storage:** back up locally first, then copy to separate storage outside the historian's own failure and compromise domain. A backup reachable and deletable by the historian's own accounts is a copy, not a backup.
- **Protect the platform:** hardened, patched operating system, minimal installed components, application allow-listing where feasible, antivirus exclusions scoped to historian file types and folders so scanning does not cause data loss, and server-specific firewall rules allowing only required ports per function.
- **Test restores.** Restore the archive and asset model to an isolated system on a schedule and verify trends, permissions and replication. Recovery time and data-loss objectives for the historian should be stated numbers, agreed with operations, not hopes.
- **Version discipline:** run supported releases; an end-of-life historian on an end-of-life operating system is an architecture defect, not a saving.

## Practical guidance

1. Draw the four tiers and every conduit; remove or formally justify any path that bypasses the DMZ tier.
2. Make replication outward-initiated, scoped, monitored for lag and gaps, and irrelevant to plant operation when it fails.
3. Migrate authentication to directory-backed methods; inventory and eliminate open trusts, shared logins and passwordless accounts.
4. Give every collector, buffer and application its own least-privilege identity; separate configuration rights from data rights.
5. Build the asset model from templates under change control; measure coverage (assets modelled versus assets existing) instead of declaring victory at the first hierarchy.
6. Prefer standard access interfaces (OPC UA Historical Access, documented APIs) for new consumers; contain proprietary access to the operations zone.
7. Back up in two phases, protect backups from the historian's own accounts, and prove restores on a schedule.
8. Review historian permissions, conduits and replication scope after every organisational or topology change; historians accumulate exceptions faster than any other OT system.

## Common mistakes

- Enterprise dashboards querying the Level 3 archive directly because the replica was "phase two".
- A dual-homed historian server bridging control and enterprise networks.
- Trust-based or shared-account authentication left in place for years because interfaces "just work".
- Collectors running with full administrative rights, able to rewrite history as easily as they append to it.
- Asset model built once for a project, then bypassed by every new tag, until nobody trusts it.
- Backups stored only on the historian itself, or never restore-tested.
- Write-back from analytics or cloud platforms added as a data feature instead of engineered as a control path.

## Limits and open questions

- Product mechanisms cited from AVEVA material (identities, mappings, trusts, AF) are examples; other historians implement the same principles differently, and version-specific behaviour must be checked.
- Cloud historians and vendor data platforms change the boundary rather than removing it: data classification, conduit design and loss-of-connectivity behaviour still require explicit decisions.
- Regulatory record requirements (for example validated electronic records) impose retention and audit rules beyond this entry's scope.
- This entry does not cover historian sizing, compression settings or data-quality engineering; see [`historian-data-quality.md`](historian-data-quality.md).

## Sources

- AVEVA, *Best Practices for Security in AVEVA PI System*, October 2023. https://cdn.mediavalet.com/eunl/content/eFgbv6aC_E27UjJFK_O2wQ/SLPVm8C4PkW4ZqkSFnGUtQ/Original/Best%20practices%20for%20security%20in%20AVEVA%20%20PI%20System.pdf
- AVEVA, *Welcome to PI System Explorer* (PI Asset Framework documentation). https://docs.aveva.com/bundle/pi-server-f-af-pse/page/1031642.html
- OPC Foundation, *OPC Unified Architecture — Part 11: Historical Access* (OPC 10000-11). https://reference.opcfoundation.org/specs/OPC-10000-11/full
