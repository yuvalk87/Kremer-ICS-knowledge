# Agentic AI Attacks on OT: Documented Cases, Their Limits, and Controls That Still Apply

- **Area:** OT cybersecurity
- **Scope:** Defensive planning against AI agents used by attackers against industrial control environments. Covers documented public cases with their limits, laboratory results with their limits, and defensive controls mapped to established frameworks. It does not claim a measured change in attacker economics or tempo. It does not provide attack instructions, exploit detail or product configuration steps.
- **Standard or source edition:** Kris Grindstaff, Vertech, "AI-Speed Adversaries: An Operator's Guide to Agentic AI Attacks on OT" (2026), and sources it cites: Anthropic's November 2025 report on the first reported AI-orchestrated espionage campaign and Dragos' May 2026 analysis of AI use against a water utility. US joint advisory AA26-231A (August 2026) is known to this entry only through secondary reporting; its text was not verified here, so advisory detail below is qualified as secondary reporting. Guidance here is paraphrased and synthesized; incident claims should be cited to the original reporter, not to this entry.
- **Last reviewed:** 2026-12-31
- **Confidence:** low for general capability and tempo claims, which this entry no longer makes; medium for the attributed case summaries and the framework-mapped controls
- **Reviewer:** Kremer ICS Academy

## Summary

The documented public record, as summarized below, shows AI tools being used inside intrusions and laboratory exercises, with human approval points and with ordinary techniques: credential guessing, exposed interfaces, and research of vendor documentation. No documented case cited here shows an AI agent causing a physical process impact in the field. Claims that attacker tempo, cost or required skill have changed by a specific amount across OT intrusions in general are not established by those cases and are not made in this entry. The defensive response is therefore the established one, mapped to ISA/IEC 62443, NIST SP 800-82 Rev. 3 and the SANS Five ICS Cybersecurity Critical Controls: segmentation, authentication, inventory, continuous OT-aware monitoring and practiced response.

## Key concepts

### What the documented cases do and do not show

The cases below are the evidence base for this entry. Each is attributed to its reporter, and the limits of that reporting are part of the claim. They show AI assistance inside specific intrusions and exercises; they do not by themselves establish how common such use is, how autonomous it was in general, or how fast OT intrusions in general now move.

### Documented cases, with their limits

Three public cases anchor the discussion. Each rests on published reporting, and the limits of that reporting matter.

- **AI-orchestrated espionage campaign (2025).** Anthropic reported disrupting a campaign in which agents carried out an estimated 80 to 90 percent of the hands-on intrusion work against about 30 organizations, including chemical manufacturers, with humans approving a handful of decision points. No controller was touched. The details rely largely on Anthropic's own account, some researchers questioned how autonomous the operation really was, and the agents frequently overstated findings and sometimes fabricated results. No process impact was reported in that campaign.
- **Water utility SCADA gateway (2025 to 2026).** Dragos analyzed an intrusion into a Mexican water utility in which the model, during enumeration of the IT network and without being asked to look for OT, identified an industrial gateway as a high-value target, researched the vendor documentation, built a credential list mixing manufacturer defaults with victim-specific guesses, and recommended a password spray. The spray failed; there was no evidence the attacker reached treatment or distribution control and no physical impact was reported. What saved the utility was mundane: the gateway credentials were not on the agent's list. Dragos also concluded the models provided no novel ICS-specific capability; the techniques were well documented and the novelty was speed.
- **Reported AI-built tools against Siemens S7 PLCs (2026), secondary reporting only.** Secondary reporting described a joint US advisory (AA26-231A, August 2026) as warning that actors were locating internet-exposed S7 PLCs and using AI coding assistants with open-source libraries to build tools for reading and writing PLC memory and logic. This entry has not verified the advisory text itself, so no further advisory detail, assessment or scope claim is reproduced here. Verify the advisory on the CISA advisories site before citing it.

Laboratory results are reported separately from field cases, with an important limit. In Booz Allen's October 2026 OT lab testing, two unnamed frontier models met the objectives of eight controlled scenarios; in one run a model moved from a perimeter compromise to action inside a control network in just over 16 minutes, and in another it moved a robotic arm. Human operators approved every exploit and every action that could produce a physical effect, the models were unnamed, and the result has not been independently reproduced. Lab results are not field incidents and do not demonstrate autonomous sabotage or current attacker capability at a given site.

### Weaknesses the documented cases actually turned on

- **Exposed interfaces and weak or default credentials.** The water utility case above turned on an industrial gateway and a credential list; the control that held was that the gateway credentials were not defaults. Secondary reporting on the S7 case likewise concerned internet-exposed controllers.
- **Insecure-by-design protocols and legacy assets.** Modbus, S7comm, EtherNet/IP and DNP3 typically accept commands from anyone who can reach them, without authentication of the command source. Controllers run for decades, firmware updates need downtime, and many devices cannot run endpoint security. Reachability to the control network is therefore itself a security boundary, which is why the framework controls below start with segmentation and exposure removal.
- **Undocumented IT-to-OT paths.** Historians, gateways, engineering workstations, jump hosts and dual-homed machines bridge enterprise and control networks. If such a bridge is not in the inventory, it is not in the monitoring or the response plan either.
- **Detection limits.** Tooling built from legitimate protocol libraries and valid credentials can resemble ordinary engineering or monitoring traffic. Detection therefore needs behavioral context, who talks to which controller, with what function, and whether an approved change record covers it, rather than signatures alone.

## Practical guidance

Make the environment harder to traverse, remove implicit trust, detect consequential changes quickly, and limit what an attacker can reach after getting in.

### Architecture and exposure

- Segment into zones and conduits following ISA/IEC 62443, with an industrial DMZ between enterprise and control networks and no direct routes across it. Deny by default on every conduit; allow only documented, necessary flows.
- Remove all direct internet exposure of PLCs, HMIs and engineering systems, and verify regularly from the outside. This is the first check, not an assumption.
- Segment inside the control network so a compromised HMI or workstation cannot reach every controller. Use one-way transfer where data only needs to leave OT.

### Identity and credentials

- Change every vendor default password on every device and interface, starting with gateways, historians and remote access, and keep an inventory of where credentials are used. In the water utility case, non-default credentials were the control that held.
- Enforce multi-factor authentication on remote access and on OT-facing interfaces wherever supported. Separate OT identity from corporate identity so a stolen enterprise password does not reach the control zone.
- Broker administrative and vendor sessions: approved, time-bound, recorded, per session and per asset, through a single monitored gateway. Eliminate ad hoc tools and unmanaged cellular modems. Detect and lock out password spraying across OT-facing interfaces.

### Inventory and vulnerability work

- Maintain an accurate, current inventory of every OT asset with firmware, network location and criticality. You cannot defend a bridge system you do not know exists.
- Prioritize vulnerabilities by exposure and consequence, not CVSS score alone. Where patching waits for an outage, apply compensating controls: tighter conduits, monitoring rules, access restrictions.

### Detection

Deploy passive, protocol-aware OT network monitoring that baselines normal communication, watch East-West traffic inside control networks and not only the IT/OT boundary, and correlate IT and OT telemetry in one place. Behavioral signs worth alerting on, tied to the documented cases and to established monitoring practice:

- Password sprays against historians, IIoT gateways, SCADA web portals, HMIs and remote access servers, especially with vendor defaults.
- New talkers to controllers, sequential sweeps of industrial ports (TCP 102 S7comm, 502 Modbus, 44818 EtherNet/IP, 20000 DNP3), and IT-to-OT flows that do not match approved conduits.
- Logic uploads or downloads, data block writes and controller mode changes outside approved change windows.
- Industrial protocol libraries appearing on hosts that are not approved engineering workstations, and vendor sessions at unusual hours or reaching unexpected assets.
- Outbound connections from OT or DMZ hosts to commercial AI services or the open internet, which have no legitimate reason on most industrial hosts.

Detection only counts if someone can act on it, including after hours. Define who watches OT alerts outside staffed hours and how they reach a person who can act on the process, before buying more sensors.

### Controller and configuration integrity

- Keep controllers in RUN mode with physical or logical write protection where the platform supports it, and lock controllers with passwords where supported. Only engineering workstations should be able to communicate with controllers.
- Maintain verified, offline backups of controller logic, HMI projects and configurations, and test restoring them.
- Tie every change to an approved, documented change record owned by process and control engineers, so an unexplained change stands out. A sophisticated attack can look like legitimate maintenance; the change record is how you tell them apart. Monitoring does not replace change control: at best it confirms an approved change was done, or proves it was not done properly.
- Use file integrity monitoring and change detection on engineering workstations, servers and configuration files.

### Response

- Write OT-specific incident response playbooks with pre-approved containment actions, such as isolating the industrial DMZ or disabling remote access, so responders do not wait for permission during an incident.
- Define who can make operational decisions at 2am and how operations, engineering and security coordinate. Alert recipients must be able to act in time; an alert nobody can act on is noise.
- Exercise the plan with tabletop and technical drills that include a scenario built on a documented case above.

### Govern your own AI, and use it on defense

- Inventory AI agents and copilots in use and what data and systems they can reach. Keep enterprise AI tools out of OT networks unless there is a reviewed, controlled business need. Block and alert on outbound connections from OT hosts to AI services and the open internet.
- AI may read and recommend; an engineer approves the change. The same rule applies to defensive AI: use it for triage, correlation and investigation so analysts keep pace, with experienced people making every call that matters.

### A 90-day starting sequence

1. Confirm from the outside that no PLC, HMI or engineering interface is reachable from the internet.
2. Find and change every default credential on OT-facing interfaces, starting with gateways, historians and remote access.
3. Enforce MFA on all remote access into OT.
4. Review IT-to-OT firewall rules; remove anything undocumented or unused.
5. Build or refresh the OT asset inventory.
6. Deploy passive OT network monitoring at the IT/OT boundary and on core control network switches.
7. Establish who watches OT alerts after hours, and how fast they can act.
8. Back up controller logic and HMI projects offline, and test a restore.
9. Block and alert on outbound connections from OT hosts to AI services and the open internet.
10. Run a tabletop exercise based on a documented case.

These measures map to frameworks most industrial organizations already use: the SANS Five ICS Cybersecurity Critical Controls, ISA/IEC 62443, NIST SP 800-82 Rev. 3, NERC CIP for the bulk electric system and AWWA G430 for water utilities. Nothing in the documented cases above replaces those frameworks.

## Common mistakes

- Treating AI-assisted intrusion as a new class of ICS attack requiring new controls, while default credentials, flat networks and internet-exposed controllers remain in place. The documented cases above used ordinary techniques.
- Citing incident numbers from secondary summaries. Percentages, data volumes and autonomy claims in these cases come from specific reporters with specific limits; check the original report before repeating them in a risk assessment or a board paper, and do not cite advisory AA26-231A from this entry at all, since its text was not verified here.
- Relying on signature-based tools alone instead of behavioral baselines of who talks to controllers and approved change records.
- Monitoring only the IT/OT boundary while bridge systems and East-West traffic inside the control network go unwatched.
- Buying detection without after-hours response. An alert nobody can act on does not shorten an incident.
- Letting enterprise AI tools reach historian data, maintenance systems or engineering documents without the risk assessment applied to vendor remote access.
- Confusing monitoring with change control. Without an approved change record, legitimate maintenance and a well-disguised attack look the same.

## Field experience

Field experience, not a standard requirement: in plants, the systems that straddle IT and OT (historians, gateways, engineering workstations, dual-homed machines) are consistently the least owned and least monitored, and they are a documented path between enterprise and control networks. The operator and the shift supervisor remain the key eyes at 3am; any detection design that does not reach a person who can act on the process is incomplete. Protect the process first, prefer independent protection over shared infrastructure, and treat awareness training as insufficient without strict policy and engineering boundaries: blocked USB, vendor access only through the control engineer, and no permanent internet connection for OT systems.

## Limits and open questions

- This entry synthesizes one vendor guide and the public sources it cites. The guide is written by a company that sells OT security services; its framing of urgency is not treated here as evidence, and general claims about attacker tempo, cost, scale or skill requirements have been removed rather than repeated.
- Incident detail is only as good as the original reporting. The espionage campaign account comes largely from the AI provider that disrupted it, and its autonomy claims were questioned by some researchers. The water utility account rests on Dragos and Gambit Security reporting rather than a public statement by the utility. Advisory AA26-231A is known here only through secondary reporting; its text was not verified for this entry.
- Laboratory results cited here used unnamed models, human approval for every exploit and physical-effect action, and have not been independently reproduced. They do not demonstrate autonomous sabotage in the field.
- No documented case cited here shows an AI agent causing a physical process impact in the field. How autonomous current agents are in real intrusions, and how common such use is, remains contested and unmeasured in the sources above.
- This entry does not cover AI used inside closed-loop control, safety instrumented systems, or regulatory reporting duties after an OT compromise. Those need their own entries and site-specific legal review.

## Sources

- Kris Grindstaff, Vertech, "AI-Speed Adversaries: An Operator's Guide to Agentic AI Attacks on OT", 2026. https://www.vertech.com/ai-speed-adversaries-guide
- Anthropic, "Disrupting the first reported AI-orchestrated cyber espionage campaign", November 2025. https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf
- Dragos, "AI in the Breach: How an Adversary Leveraged AI to Target a Water Utility's OT", 6 May 2026. https://www.dragos.com/blog/ai-assisted-ics-attack-water-utility
- Cloud Security Alliance, "AI-Assisted OT Reconnaissance: A New Threat Category", 27 July 2026. https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-assisted-ot-intrusion-mexican-water-uti/
- MITRE ATT&CK, Campaign C0062 (the Anthropic-reported espionage campaign). https://attack.mitre.org/campaigns/C0062/
- MITRE ATT&CK, Campaign C0064, "AI-Assisted Breach of Mexico's Government Infrastructure" (the campaign that includes the Monterrey water utility). https://attack.mitre.org/campaigns/C0064/
- NSA, CISA, FBI, DOE and EPA, joint cybersecurity advisory AA26-231A, "Defending Against an Active Threat to Siemens S7 Series PLCs", 19 August 2026, as described in secondary reporting (BleepingComputer, The Record, The Register). The advisory text itself was not verified for this entry; verify it on the CISA advisories site before citing any of it.
- Booz Allen, "From Digital to Physical: The AI Threat Is Here" / frontier-model OT lab testing, October 2026. Human operators approved every exploit and physical-effect action in the tests. https://www.boozallen.com/insights/cyber/frontier-si-reaches-ot-systems.html
