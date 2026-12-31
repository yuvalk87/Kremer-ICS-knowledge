# Extended OT (xOT): Scoping Security by What Can Affect the Process

- **Area:** OT cybersecurity
- **Scope:** How to draw the boundary of an OT security program when operations depend on far more than PLCs and SCADA: IoT and IIoT sensors, cameras, building systems, cloud platforms and remote access gateways. Covers the xOT scoping test, the availability-first priority inversion, why IT tools and IT threat intelligence mislead in OT, and how common IT terms change meaning across the boundary. Defensive only.
- **Standard or source edition:** Dragos, "OT Cybersecurity Quick Start Guide for IT Professionals", updated December 2026. Guidance here is paraphrased and synthesized; figures should be cited to Dragos, not to this entry.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium
- **Reviewer:** Kremer ICS Academy

## Summary

An OT environment is not an IT environment with older hardware. Its priorities are inverted, its definition of risk is physical, and tools built for IT will mislead there. The scoping question is therefore not "is this device industrial?" but "if this system failed or was manipulated, would something physical change?" Everything that passes that test, PLCs and safety systems, but also IIoT sensors feeding decisions, IP cameras, refrigeration controllers, building automation and the gateways that bridge plant data to the enterprise, belongs inside the security program. Dragos calls that wider scope extended OT, or xOT. Programs that stop at the PLC defend only part of what can change the process.

## Key concepts

### The xOT test: operational influence, not device category

Classic OT definitions were written for plants where control lived in PLCs and SCADA servers behind a clear boundary. Operations now also depend on IIoT sensors, cloud-connected platforms, edge devices, remote access gateways and the IT systems that schedule production. Many sit outside any traditional OT inventory and are managed by nobody in security.

The xOT framework draws the line by operational influence. The same model of device can fall on either side depending on what relies on it: a temperature controller in an office is a comfort issue; the same controller holding a pharmaceutical cleanroom or cold store in specification is part of the process. ICS still names the systems that monitor and control the process directly. xOT names everything with influence over them, and the inventory, monitoring, vulnerability and response programs must cover all of it.

Three reported patterns show why:

- **Sensors feed decisions.** Degrading or manipulating IIoT telemetry disrupts the process without touching a PLC, as in the 2024 Fuxnet attack on sensor and telemetry infrastructure.
- **Unmanaged devices become the way in.** In a reported 2024 ransomware case, poor hygiene on a single IP camera let the attacker bypass endpoint detection and deploy ransomware.
- **Facility systems keep operations alive.** Data center cooling and power, cleanroom HVAC and refrigeration run on controllers and protocols such as BACnet. Lose them and the service goes down, even though nobody calls them industrial.

### Availability first: the priority inversion

General-purpose IT ranks confidentiality, then integrity, then availability. Industrial environments invert the order: availability, integrity, confidentiality. IT security protects data first; OT security protects the process first, keeping product moving and people safe.

The inversion drives every downstream decision: how you patch, whether you scan, how you respond, and which tools may safely touch the network. Unplanned downtime in industrial operations can be expensive, and the cost is not only financial. No downtime cost figure is quoted here, because the guide's figure rests on sources it cites rather than a stated sample. An outage or malfunction can create a safety incident, an environmental release or a public service failure. A control that interrupts the process will be switched off, and the relationship with operations will suffer with it.

### Why a critical patch can be the wrong move

In IT, a critical CVE means patch now. In OT that reflex can cause the outage it was meant to prevent. Dragos' December 2026 guide estimates that only 3 to 6 percent of OT vulnerabilities require immediate action; that is a vendor estimate without a stated sample or period in this entry, not a measured industry rate. Patching a controller is a process change: it may stop the process, it must match vendor-certified firmware and software combinations, an unqualified patch can void support or force safety revalidation, and a failed update on a safety system can create the hazardous condition security exists to prevent.

CVSS compounds the problem. It scores a flaw in the abstract without knowing whether the service is enabled, reachable or relevant to the process, and the underlying data is imperfect: Dragos reported that 15 percent of the 2025 CVEs it examined carried incorrect CVSS scores and that 25 percent of the advisories it analyzed, as reported in its December 2026 guide, offered no patch or mitigation guidance. The vulnerabilities that matter most are those that can cause loss of view or loss of control, not those with the highest base score.

The working alternative is risk-based triage, in Dragos' framing "Now, Next, Never": act immediately where exploitation is real and current, usually mitigating first and patching at the earliest safe window; plan the fix for the next maintenance window where risk is real but not urgent, with compensating controls meanwhile; and document and monitor where exploitation conditions are absent, because the patch would cost more risk than it removes. "Never" means monitored and decided, not ignored.

### Why IT tools and IT intelligence fall short

Extending IT tooling south of the firewall is the most common shortcut and the one most likely to create blind spots or disruption:

- **Discovery:** active scans and agents assume robust endpoints. Scans can crash fragile controllers and many devices cannot run agents. OT-native discovery is passive first, with safe active methods where needed.
- **Protocols:** IT tools speak HTTP, SMB and DNS. OT speaks Modbus, DNP3, PROFINET, EtherNet/IP and hundreds more, many proprietary. Without deep packet inspection of industrial protocols, the tool sees traffic it cannot interpret.
- **Detection:** signature and IT-anomaly detection misses adversaries using legitimate engineering commands and native protocols. OT detection is behavioral, mapped to adversary tradecraft against control systems.
- **Vulnerability priority:** CVSS base scores overstate or understate OT risk. Priority needs asset criticality, reachability and exploitation activity.
- **Response:** isolate, reimage and restore is an IT reflex. Isolating a controller can stop the process. OT playbooks keep operations safe during investigation.
- **Threat intelligence:** generic feeds describe ransomware families and phishing infrastructure. They rarely say which groups target your sector, which controllers they can manipulate, or whether a new flaw matters for your process.

### Purdue still helps, and xOT breaks it

The Purdue model remains the fastest shared map: Level 0 physical process, Level 1 basic control and safety, Level 2 supervisory control, Level 3 operations, Level 3.5 industrial DMZ, Level 4 enterprise. But Purdue assumes connections pass through the levels in order, and xOT systems often do not. Vendor remote access lands directly on Level 2 or 3. IIoT sensors send Level 0 data straight to a cloud platform. Cameras and building systems sit on control networks without belonging to any level's design.

Use Purdue to plan segmentation, but inventory and monitor by what can affect the process. Monitor north-south traffic at Levels 3 and 3.5 including all remote access, east-west traffic at Levels 1 and 2 where the asset inventory and behavioral baseline are built, and every path that bypasses the levels entirely.

### The five controls as a starting point

Comprehensive frameworks such as NIST SP 800-82 and ISA/IEC 62443 are essential for a complete program, but their breadth can slow early action. The SANS Five ICS Critical Controls give a short, defensible start: an OT-specific incident response plan, a defensible architecture, ICS network visibility and monitoring, secure remote access, and risk-based vulnerability management. Two figures from Dragos' own services and response work, cited in its December 2026 guide without a stated period or sample size in this entry, show recurring gaps in that caseload: poor IT/OT segmentation appeared in 81 percent of Dragos services reports, and 73 percent of Dragos incident response cases involved exploitation or reuse of valid credentials on VPNs or jump hosts. These are Dragos caseload shares, not industry-wide rates. Architecture and identity, not exotic malware, are the recurring gaps.

### Facility controllers are in scope: a reported example

Dragos cites late-2026 attacks on European supermarket refrigeration controllers, reached through internet-facing devices with end-of-life firmware and default passwords, where attackers switched evaporators to defrost and spoiled food at scale. Dragos states that no zero-day and no AI were needed; public reporting points to exposed controllers, weak or default credentials and outdated or end-of-life firmware, but it does not by itself prove that no zero-day was involved. Treat the "no zero-day" point as Dragos' assessment, not as an established negative. Those controllers are not plant PLCs, but they control a physical process a business depends on, which is precisely the xOT point.

## Practical guidance

### Scope by consequence

- Apply the test to every connected system: if it failed or was manipulated, would something physical change, or would a decision based on its data change the process? If yes, it is in scope for inventory, monitoring, vulnerability management and response planning.
- Include building automation, refrigeration, cameras, IIoT sensors, edge gateways, cloud-connected platforms and remote access infrastructure explicitly. Name an owner for each.
- Re-run the scoping when processes change. A sensor that was informational becomes critical the day operations starts acting on its data.

### Translate IT terms before importing IT practice

- **Asset inventory:** build from passive monitoring, safe active discovery and engineering project files; capture model, firmware and communication paths, not only IP addresses.
- **Scanning:** passive first. Active methods only where validated as safe for the device class, coordinated with operations.
- **Endpoint protection:** many controllers cannot run agents and vendors may not support EDR on HMIs and engineering workstations. Where EDR is allowed, confirm vendor support and test; elsewhere network monitoring is the detection layer.
- **Logging and SIEM:** many OT devices produce few logs or none, and IT SIEM content does not understand industrial protocols. Network monitoring fills the gap, and detections must reach the SOC with process context an IT analyst can act on.
- **Incident response:** OT needs its own plan. Forensic collection must not disrupt operations, and triage cannot mean shutting systems down. Blend IT security with operations engineering.
- **Zero trust:** principles carry over, designs do not. MFA on remote access is essential; zone design and continuous verification must respect device limits and process timing.
- **Change management:** in OT it protects safety as well as uptime. Monitor logic and setpoint changes and match them to approved work orders, so an attack that looks like maintenance stands out.
- **Encryption:** many industrial protocols have none and adding it can break timing or interoperability. Protect zone boundaries and remote access paths; do not assume encryption inside the control network.
- **Penetration testing:** live testing on production OT can trip a process. Use test or staging environments where possible and coordinate every active step with operations.

### Sell controls as operational improvement

- Logging of new devices, third-party access and OT commands answers "what happened and why" after every unexplained trip, adversary or not.
- Risk-based vulnerability management avoids IT-style patching that halts a line, and an OT response plan makes shutdowns orderly instead of uncontrolled.
- Segmentation contains the devices nobody controls, IoT, transient laptops and third-party access, so a problem in one zone stays in one zone.

## Common mistakes

- Scoping the program to PLCs and SCADA while cameras, sensors, building systems and gateways that can change the process stay unmanaged.
- Importing IT reflexes unchanged: emergency patching by CVSS, active scanning, isolate-and-reimage response.
- Treating CVSS as the priority list and arriving at operations with a 400-line export instead of a short list grounded in exploitation, exposure and process impact.
- Assuming segmentation on the drawing holds in the configurations. Validate the paths configurations actually permit, including paths that have never carried traffic.
- Ignoring the culture gap. Operations engineers are measured on safety, reliability and production; learn their constraints before proposing changes to their systems.
- Letting AI tools, defensive or otherwise, act on operational systems without approval. AI may read and recommend; an engineer approves the change.

## Field experience

Field experience, not a standard requirement: the systems that fall outside the classic OT boundary, a vendor gateway, a camera network, a refrigeration controller, a historian's cloud connector, are consistently the least owned and least monitored, and they are where intrusions start. The scoping test settles arguments quickly: if manipulating it changes the physical process or a decision about the process, it is in scope and needs an owner. Protect the process first, prefer independent protection, and treat awareness as insufficient without engineering boundaries: blocked USB, vendor access only through the control engineer, and no permanent internet connection for OT systems.

## Limits and open questions

- This entry synthesizes one vendor's guide written for IT professionals. Dragos sells OT security products and services, and its xOT framing, while useful, is also a market definition. Test scope decisions against your own process consequences.
- Figures on segmentation findings and credential abuse are Dragos' reported numbers from its services and response caseload, cited without a stated period or sample size here, not industry-wide statistics. Downtime-cost and incident-origin figures that rested on sources Dragos cites, without a stated sample, have been removed.
- The guide is dated December 2026 and references late-2026 incidents. Verify incident detail against primary reporting before citing it in a risk assessment.
- xOT scoping expands the program; it does not by itself fund or staff it. Prioritization inside the wider scope still needs the risk-based discipline described above.

## Sources

- Dragos, "OT Cybersecurity Quick Start Guide for IT Professionals", updated December 2026. Vendor guidance; the xOT framing is a vendor term and is used here as a scoping lens, not as a standard. https://hub.dragos.com/guide/ot-cs-quick-start-guide
- Cybersecurity and Infrastructure Security Agency (CISA), "Foundations for OT Cybersecurity: Asset Inventory Guidance for Owners and Operators". Independent guidance on inventory scope, taxonomy by function and criticality, and lifecycle management. https://www.cisa.gov/resources-tools/resources/foundations-ot-cybersecurity-asset-inventory-guidance-owners-and-operators
- National Institute of Standards and Technology (NIST), *Guide to Operational Technology (OT) Security*, SP 800-82 Rev. 3, 2023. Independent scope definition covering ICS, building automation, transportation, physical access and physical environment systems. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- SANS Institute, "The Five ICS Cybersecurity Critical Controls", 2022. Cited without a URL here; verify the current edition before citing clause-level detail.
- ISA/IEC 62443 series, security for industrial automation and control systems. Cited without a URL here; see the ISA 62443 series page for current parts and editions.
