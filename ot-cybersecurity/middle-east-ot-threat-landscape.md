# Middle East OT Threat Landscape: What a Regional Plant Should Plan For

- **Area:** OT cybersecurity
- **Scope:** Defensive planning for industrial sites in the Middle East, based on publicly reported 2024 threat activity: who is targeting the region, how ransomware and state-linked activity overlap, which entry points keep recurring, and how regional regulation is moving. It does not provide attack instructions or site-specific detail.
- **Standard or source edition:** Dragos, "2025 OT Cybersecurity Action Guide: Middle East" (2025), summarizing Dragos' 2025 OT/ICS Cybersecurity Report (8th annual Year in Review, covering 2024). Guidance here is paraphrased and synthesized; figures should be cited to Dragos, not to this entry.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium
- **Reviewer:** Kremer ICS Academy

> **Currency warning (audit, 2026-12-31):** the figures in this entry describe 2024 activity as reported by Dragos in 2025. A later Dragos Year in Review covering 2025 has since been published, with materially higher global ransomware counts. Do not present the numbers below as the current landscape; check the latest Dragos Year in Review and update this entry before operational or board use.

## Summary

In Dragos' reporting on 2024 activity, industrial sites in the Middle East faced three overlapping pressures at once: state-linked groups interested in energy, water and telecommunications, ransomware crews, and hacktivists, with Dragos reporting convergence among the three. The entry points reported again and again are not exotic. They are internet-reachable PLCs, VPN gateways and firewalls, default or weak credentials, and remote access that was never hardened. The defensive answer is equally unglamorous: know what is exposed, segment it, watch the control network with protocol-aware monitoring, control remote access, and rehearse an OT-specific response. Regional regulators are moving in the same direction, so building these controls is both a security and a compliance decision.

## Key concepts

### Three adversary types, one blurred landscape

Dragos reported in its 2025 Year in Review, covering 2024, that it tracked 23 threat groups targeting industrial organizations, nine of them active in 2024. For the Middle East, the guide highlights a convergence: hacktivists, criminals and state-sponsored actors share infrastructure, intelligence and sometimes victims, so the old assumption that only a sophisticated state actor can disrupt a process no longer holds. Two groups named as new in the 2025 report illustrate the range:

- **BAUXITE** targeted oil and gas, electric, water, chemical and food and beverage sites, with a geographic focus that includes the Middle East. Its reported method was mundane: scan for internet-facing VPNs, firewalls and PLCs, try default credentials and brute-force SSH, then establish persistence. Dragos noted that all of BAUXITE's observed targets were internet accessible.
- **GRAPHITE** focused on Eastern Europe and the Middle East, including campaigns against organizations in Turkey and the United Arab Emirates, using spear-phishing against software common on engineering workstations and custom backdoors.

Longer-tracked groups such as ELECTRUM, KAMACITE and VOLTZITE continued to focus on energy and telecom, largely around Ukraine and Europe, but their techniques, especially exploitation of VPNs and remote access, are the same ones seen against the region. The practical point for a plant engineer: attribution matters less than technique. The techniques are known, and they are preventable.

### Ransomware is now an OT problem, and manufacturing pays the bill

Dragos counted 1,693 industrial organizations posted on ransomware leak sites in 2024, an 87 percent increase over the previous year, with about 60 percent more ransomware groups impacting OT/ICS than in 2023. In that Dragos count of leak-site postings, manufacturing absorbed the majority: 1,171 attacks, roughly 69 percent of the counted total, across 26 manufacturing subsectors. In the same Dragos count, Middle East ransomware incidents rose from 27 in 2023 to 47 in 2024, about 2.7 percent of the counted global industrial ransomware total.

Even a short manufacturing stoppage is expensive. In the guide's reporting, the path into OT commonly ran through remote access. An unpatched VPN gateway or an exposed remote desktop service leads to encryption of engineering workstations, HMIs and operational databases, at which point the plant stops whether or not any controller was touched. In Dragos' incident response caseload summarized in the guide (2024 reporting; caseload size not stated in this entry), ransomware accounted for most cases in that caseload; a quarter of that caseload ended in a complete OT site shutdown and three quarters caused at least some operational disruption. About 20 percent of incidents in that caseload involved exploitation of remote access, including VPN flaws and RDP from the enterprise network. These are caseload shares, not industry-wide rates.

### Living off the land inside the control network

Adversaries increasingly use legitimate tools and native industrial protocols instead of custom malware: PowerShell and SSH for persistence on Windows and network devices, and Modbus TCP or DNP3 commands that look like normal control traffic. This is hard for IT security tools to see, because nothing in the traffic is inherently malicious. Only monitoring that understands the protocol, the expected talkers and the expected function codes can separate an engineer's legitimate command from an adversary's.

The same period produced two new ICS malware families, the eighth and ninth known: Fuxnet, aimed at sensor and telemetry infrastructure, and FrostyGoop, the first known malware to use Modbus TCP directly for disruptive effect. Dragos linked FrostyGoop to a January 2024 incident that cut heating to more than 600 apartment buildings in Ukraine. ICS-specific malware remains rare, but each new family lowers the skill needed for the next one.

### The visibility gap is the common denominator

Among the organizations Dragos assessed for its 2024 reporting (sample size not stated in this entry), Dragos reported that 45 percent lacked complete visibility into their OT networks and 65 percent had insecure remote access conditions tied to configuration, patching or architecture. Those are shares of Dragos' assessed set, not a census of industrial organizations. Without visibility, a site cannot tell whether it has been compromised, how far an intruder got, or what to contain.

In the advisories Dragos analyzed for its 2024 reporting, 22 percent were network exploitable and perimeter facing, and 39 percent could cause both loss of view and loss of control, down from 53 percent of analyzed advisories the year before. Dragos reported that 22 percent of the advisories it analyzed contained incorrect data, and that it supplied mitigations for 47 percent of analyzed advisories that had none. Vendor advisories alone are not a reliable prioritization source.

### Regulation in the region is tightening

Saudi Arabia's Operational Technology Cybersecurity Controls (OTCC-1:2022) remain the reference framework for OT in the kingdom, with growing enforcement across oil and gas, water and power. Qatar's Q-CERT has expanded its national resilience role, and OIC-CERT supports regional collaboration. The direction of travel is mandatory risk assessment, stricter segmentation and faster incident reporting. A plant that builds the five controls below for security reasons will find it has also built most of what regional regulators ask for.

## Practical guidance

The guide maps its recommendations to the SANS Five ICS Cybersecurity Critical Controls. Translated into plant engineering work:

### 1. OT-specific incident response plan

- Build tabletop scenarios from real regional techniques: ransomware through an unpatched VPN, default PLC credentials found by scanning, a vendor account abused at night.
- Pre-decide containment actions that operations accepts in advance, such as isolating the industrial DMZ or disabling remote access, and who may order them at 3am.
- Exercise the plan with operations, engineering and security together, and feed lessons learned back into the plan.

### 2. Defensible architecture

- Remove direct internet exposure of PLCs, HMIs, gateways and engineering systems, then verify from the outside on a schedule. BAUXITE's targets were all internet accessible; do not be one.
- Segment IT from OT through an industrial DMZ, and segment inside OT so one compromised workstation cannot reach every controller.
- Validate firewall and router configurations against the access paths they actually permit, not the paths the diagram shows. Dragos links missing segmentation to longer recovery, deeper downtime and higher remediation cost.

### 3. OT visibility and network monitoring

- Baseline normal communication: which hosts talk to which controllers, with which function codes, at what tempo.
- Alert on deviations that match reported adversary behavior: unauthorized Modbus write commands, unexpected diagnostic or loopback function codes, new talkers to controllers, scanning of industrial ports from IT or external addresses, and SMB/RDP/RPC traffic crossing between IT and OT.
- Make sure an alert reaches a person who can act on the process, including after hours. Detection without response is documentation.

### 4. Secure remote access

- Inventory every remote path: VPNs, vendor tools, cellular modems, jump hosts. Remove what is not needed; broker what remains through one monitored gateway.
- Enforce MFA, unique named accounts and least privilege. Change every default credential on PLCs, HMIs, firewalls and gateways, and rate-limit or lock out repeated login attempts.
- Patch remote access appliances first. They are perimeter-facing, actively exploited, and usually patchable without stopping the process.
- Log and record sessions centrally, and alert on privilege escalation and unusual hours.

### 5. Risk-based vulnerability management

- Prioritize by exploitation and exposure, not CVSS alone. A perimeter-facing, actively exploited VPN flaw is urgent; a critical flaw in a disabled service deep inside a segmented zone is a documentation task.
- Where patching must wait for an outage, apply compensating controls: tighter conduits, access restrictions, targeted detection.
- Treat advisory data critically. With roughly a fifth of analyzed advisories containing incorrect data in Dragos' 2024 analysis, verify affected versions and mitigations against your own inventory before scheduling downtime.

## Common mistakes

- Assuming a site is too small, too local or too uninteresting. Scanning finds exposed devices regardless of the owner's profile, and hacktivist and criminal tooling has lowered the skill floor.
- Watching only the IT/OT boundary while east-west traffic inside the control network, where living-off-the-land techniques operate, goes unmonitored.
- Treating ransomware as an IT event. Encryption of HMIs, engineering workstations and historians stops production without touching a controller.
- Buying monitoring without after-hours response, or writing an incident plan that operations has never exercised.
- Prioritizing patches by CVSS export while the VPN gateway stays unpatched and default PLC passwords stay unchanged.
- Citing regional figures without their source and year. Threat numbers age quickly; check the current Dragos Year in Review before using them in a risk assessment.

## Field experience

Field experience, not a standard requirement: in regional plants the recurring findings are exposed remote access installed for a vendor and never removed, default passwords on gateways and controllers, and a flat control network where the historian, the engineering workstation and every PLC can all reach each other. None of these needs a state actor to exploit. The operator and shift supervisor remain the key eyes at 3am, so detection and response design must end at a person who can act on the process. Protect the process first, prefer independent protection, and treat awareness as insufficient without engineering boundaries: blocked USB, vendor access only through the control engineer, and no permanent internet connection for OT systems.

## Limits and open questions

- This entry synthesizes one vendor's regional guide. Dragos sells OT security products and services; its threat data comes from its own telemetry, incident response and tracking, which is deep but not a census of the region.
- Figures describe 2024 activity as reported in 2025. Group names, counts and percentages will have moved; verify against the latest Year in Review before operational use.
- The guide covers the Middle East broadly. Country-level regulation, sector rules and reporting duties differ and need local legal review.
- Attribution of specific groups to specific states is Dragos' assessment and is contested in places. Defensive planning should rest on techniques, which are observable, rather than attribution, which is not.

## Sources

- Dragos, "2025 OT Cybersecurity Action Guide: Middle East", 2025. https://hub.dragos.com/year-in-review-action-guide-2025-middle-east
- Dragos, "2025 OT/ICS Cybersecurity Report" (Year in Review), 2025. https://www.dragos.com/ot-cybersecurity-year-in-review
- SANS Institute, "The Five ICS Cybersecurity Critical Controls", 2022. Cited without a URL in the source guide; verify the current edition before citing clause-level detail.
- Saudi National Cybersecurity Authority, "Operational Technology Cybersecurity Controls (OTCC-1:2022)". Cited without a URL here; verify the current NCA edition before compliance use.
