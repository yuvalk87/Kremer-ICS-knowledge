# OT Security Program Priorities: Response, Architecture, Monitoring and Access

- **Area:** OT cybersecurity
- **Scope:** Defensive program planning for industrial control environments: incident-response readiness, defensible architecture, ICS network monitoring, secure remote access, risk-based vulnerability management, workforce, cloud and AI adoption. Product configuration and offensive techniques are out of scope.
- **Standard or source edition:** ISA/IEC 62443 concepts; NIST SP 800-82 Rev. 3 (2023); CISA primary OT mitigations and secure-connectivity guidance; SANS 2024 State of ICS/OT Cybersecurity survey as a dated industry snapshot.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for defensive priorities and architecture principles; medium for survey percentages, which describe respondents in 2024 and are not a census or a current benchmark.
- **Reviewer:** Kremer ICS Academy

## Summary

A mature OT security program is not a pile of tools. It is a small set of capabilities that work together under stress: an OT-specific incident-response plan that has been exercised, an architecture that can be segmented, observed and isolated without blinding operators, monitoring that understands industrial protocols and process context, remote access through one controlled door, and vulnerability work ordered by operational risk rather than scanner score alone. Standards and ICS-specific threat intelligence help only when they change decisions: what to fix first, what to watch, and what to rehearse.

Industry survey data should be read as a mirror, not as a target. In the SANS 2024 survey of more than 530 professionals, detection had improved while OT-specific response planning lagged, MFA for remote access was widely adopted but not universal, cloud use for ICS/OT applications was growing, and AI use in OT security remained limited. The useful lesson is the gap pattern, not the exact percentages.

## Priority 1: OT-specific incident response

An IT incident plan assumes systems can be isolated, shut down and rebuilt. In OT those actions can affect safety, the environment and production, and the decision belongs jointly to operations, safety, control engineering and security.

A usable OT response capability includes:

- named decision-makers for isolating zones, severing remote access, switching to manual or degraded operation, and stopping the process;
- scenario playbooks written in process terms: loss of view, loss of control, untrusted indications, suspected logic change, ransomware in IT reaching toward OT, vendor-account misuse;
- pre-collected evidence paths: historian and alarm exports, firewall and jump-host logs, controller program comparison against known-good copies, backup locations and restore order;
- contact routes that work when email and enterprise identity are down, including vendors and integrators;
- exercises on a fixed cadence, from tabletop to technical drills, including manual-operation confidence;
- recovery criteria: what must be verified before restart, which credentials rotate, and what heightened monitoring follows.

Detection without response is only faster bad news. Measure readiness by exercised decisions and restore drills, not by plan existence.

## Priority 2: Defensible architecture

Defensible means the network can be understood, segmented, observed and isolated in pieces. Core elements:

- asset and connectivity inventory as the foundation; unknown paths defeat every later control;
- zones and conduits in the ISA/IEC 62443 sense, with an industrial DMZ between enterprise IT and control zones and no direct internet reachability to OT assets;
- default-deny conduits with named sources, destinations and protocols; dual-homed hosts treated as architecture defects unless explicitly designed and monitored;
- inspection points designed in advance: taps or mirror ports at zone boundaries and remote-access landing points, so monitoring does not depend on emergency re-cabling;
- hardening and application control where the platform supports it, removable-media discipline, and engineering-workstation protection;
- the ability to sever enterprise and vendor connectivity while keeping local view and control, tested before it is needed.

Segmentation that nobody can monitor, or monitoring with no authority to act, is only half a control.

## Priority 3: ICS-aware monitoring and threat intelligence

Generic IT detection misses industrial meaning. Monitoring should combine:

- passive network observation at conduit boundaries, with protocol-aware parsing where justified and safe;
- host and identity signals from jump hosts, historians, engineering workstations and domain services;
- process-aware context: mode changes, maintenance windows, approved downloads and setpoint or logic changes correlated with network events;
- alert triage that includes operations, so an alert becomes a process decision rather than a ticket queue;
- ICS-specific threat intelligence translated into local questions: which of our paths, products and vendors does this affect, and what would we see?

Coverage should be stated honestly by zone and conduit. A sensor on one segment is not plant-wide visibility, and encrypted or proprietary traffic limits what passive monitoring can claim.

## Priority 4: Secure remote access

Remote access remains a primary path from IT compromise to OT impact. The defensive pattern is detailed in [`remote-access-and-vendors.md`](remote-access-and-vendors.md): inventory every path, one controlled door in an industrial DMZ, named identity with phishing-resistant MFA, least reach per session, time limits, operator awareness, logging and recording, and a tested off switch. Survey adoption of MFA is encouraging; the remaining gaps are usually shared vendor accounts, always-on tunnels and unlogged sessions, which MFA alone does not fix.

## Priority 5: Risk-based vulnerability and lifecycle management

Patching OT is constrained by safety, vendor support and outage windows, so ordering matters more than volume:

- prioritise by exposure and consequence: internet-facing and remote-access components first, then conduits and jump hosts, then assets whose compromise can affect view, control or safety;
- use vendor advisories, CISA known-exploited information and asset criticality together; a scanner score without process context misorders work;
- compensate where patching must wait: segmentation, access restriction, monitoring, application control and documented risk acceptance with expiry;
- plan lifecycle and obsolescence before support ends; unsupported systems need isolation and replacement plans, not hope;
- verify after change: backups before, functional test after, inventory and drawings updated.

## Workforce, cloud and AI

- **Workforce:** OT security needs people who understand both control systems and security. Mentorship, role-based training and exercised handovers matter as much as certificates; certificates without plant context do not operate a process.
- **Cloud:** cloud services for historians, analytics or vendor support move trust and data outside the plant. Classify data, design the conduit, decide what happens when connectivity is lost, and keep local control independent of cloud availability.
- **AI:** use AI first where errors are reviewable: log summarisation, inventory reconciliation, document search, anomaly triage support. AI output must not directly change logic, setpoints or safety functions; independent safeguards and human approval remain in charge.

## Program metrics that mean something

- percentage of zones and conduits with known assets, owners and monitoring coverage;
- remote-access paths inventoried, MFA-enforced, time-limited and logged; dormant accounts found and removed;
- time to detect, decide, contain and recover in exercises, not only in real incidents;
- backup restore drill success and controller-logic verification coverage;
- ageing of accepted risks, unsupported assets and unpatched edge components;
- lessons learned converted into owned changes after incidents and exercises.

## Common mistakes

- Buying monitoring before inventory and architecture make it observable.
- Treating the IT incident plan as sufficient for OT decisions.
- MFA at the front door with flat reach and shared accounts behind it.
- Cloud dashboards that quietly become a control dependency.
- AI pilots connected to live systems without validation, boundaries or fallback.
- Reporting tool counts and survey comparisons instead of exercised capability.

## Limits and open questions

- Survey figures are a 2024 respondent snapshot; verify current industry data before benchmarking decisions.
- This entry is defensive program guidance. Site design must follow hazard analysis, vendor documentation, regulation and the responsible engineer's judgment.
- Sector rules and national guidance change; check current CISA, NIST and ISA/IEC editions before specification.

## Sources

- SANS Institute, *2024 State of ICS/OT Cybersecurity*, October 2024, survey summary. https://www.sans.org/blog/the-2024-state-of-ics-ot-cybersecurity-our-past-and-our-future?msc=rss
- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- Cybersecurity and Infrastructure Security Agency (CISA) and partners, *Primary Mitigations to Reduce Cyber Threats to Operational Technology*, 2025. https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
- CISA and UK National Cyber Security Centre (NCSC-UK) with partners, *Secure Connectivity Principles for Operational Technology (OT)*. https://www.cisa.gov/resources-tools/resources/secure-connectivity-principles-operational-technology-ot
- International Society of Automation (ISA), *ISA/IEC 62443 Standards for Industrial Cybersecurity*. https://www.isa.org/standards/isa-62443-series-of-standards
