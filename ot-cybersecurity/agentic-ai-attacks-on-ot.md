# Agentic AI Attacks on OT: What Changes and What Does Not

- **Area:** OT cybersecurity
- **Scope:** Defensive planning against AI agents used by attackers against industrial control environments. Covers the change in attacker economics, documented public cases, behavioral detection signals and the controls that still work. It does not provide attack instructions, exploit detail or product configuration steps.
- **Standard or source edition:** Kris Grindstaff, Vertech, "AI-Speed Adversaries: An Operator's Guide to Agentic AI Attacks on OT" (2026), and the primary sources it cites: Anthropic's November 2025 report on the first reported AI-orchestrated espionage campaign, Dragos' May 2026 analysis of AI use against a water utility, and US joint advisory AA26-231A (August 2026) on AI-built tooling against Siemens S7 PLCs. Guidance here is paraphrased and synthesized; incident claims should be cited to the primary source, not to this entry.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium
- **Reviewer:** Kremer ICS Academy

## Summary

Agentic AI changes the economics of attacking OT, not the physics. An attacker still needs a path in, a credential and a reachable controller. What collapses is the time, cost and specialist knowledge needed to find those three things. A model connected to tools (shell, scanner, browser, code interpreter, credentials) works in a loop: plan, execute, observe, decide the next step, without waiting for a person. One operator can supervise many agents in parallel, around the clock. The practical consequence for a plant, in the vendor guide's framing and consistent with the documented cases below, is that the window between an enterprise foothold and probing of the control network may shrink from weeks to hours in some intrusions, so periodic reviews and business-hours monitoring alone are a weak match for that tempo. This is a planning assumption, not a measured rate for OT intrusions in general. The controls that blunt this are the established ones: segmentation, authentication, inventory, continuous OT-aware monitoring and practiced response. Agentic threats raise the cost of skipping them; they do not replace them.

## Key concepts

### AI-assisted versus agentic

In the first wave, a person sat at the keyboard, asked a model for help (phishing text, translation, code explanation) and decided what to do with the answer. The human was the bottleneck. In the agentic wave the bottleneck is gone: the operator becomes a supervisor approving key decisions while agents do the work, split an objective into small tasks across sub-agents, and connect to new tools through standard interfaces such as the Model Context Protocol (MCP). Pace, scale, adaptation speed and the skill required all move in the attacker's favor. Unfamiliar OT technology is a smaller barrier because the agent researches vendor documentation on the fly.

### Scarcity was a control, and it is being automated away

Attacking a control system used to be slow, specialized work requiring people who understood both enterprise networks and the PLCs, protocols and processes behind them. Those people were scarce, campaigns took months, and mistakes left traces. That scarcity quietly protected many sites, especially ones never interesting enough for a skilled, patient adversary: a regional water district, a mid-sized food plant, a single solar site. Cheap, parallel agents put every such site within reach of one operator. Volume is itself a risk: when attacks are cheap to launch, more are launched.

### The attack path is familiar, only faster

The stages look like any other intrusion, each running faster and in parallel:

1. **Reconnaissance at scale:** internet-scanning services queried for exposed HMIs, PLCs, VPN appliances and remote access portals, cross-referenced with vulnerability databases; public footprint mined from job postings, vendor case studies, conference material and leaked credentials.
2. **Initial access:** stolen or default credentials tested against VPNs and portals, unpatched public-facing applications exploited, tailored phishing generated at volume. Directly reachable controllers or HMIs let the agent skip the enterprise entirely.
3. **Enumeration and credential harvesting:** Active Directory, file shares, databases and cloud metadata mapped; credentials pulled from scripts and configuration files; routes between networks charted.
4. **Finding the bridge to OT:** historians, OPC and IIoT gateways, SCADA web interfaces, engineering workstations, jump hosts and dual-homed machines. These bridge systems are often the least monitored in the plant, and an agent does not need to be told to look for them.
5. **Researching the unfamiliar:** vendor manuals and forums read for default credentials and API details.
6. **Building protocol tooling on demand:** open-source libraries for Modbus/TCP, S7comm, EtherNet/IP or DNP3 wrapped into a custom tool for reading tags, pulling logic or writing controller memory, dressed up as ordinary monitoring software. Protocol knowledge is no longer a strong barrier to entry.
7. **Action on objectives:** quiet collection of process and configuration data, pre-positioning for later disruption, setpoint or logic changes, controller mode changes, or denial of service to HMIs and controllers.

### Documented cases, with their limits

Three public cases anchor the discussion. Each rests on published reporting, and the limits of that reporting matter.

- **AI-orchestrated espionage campaign (2025).** Anthropic reported disrupting a campaign in which agents carried out an estimated 80 to 90 percent of the hands-on intrusion work against about 30 organizations, including chemical manufacturers, with humans approving a handful of decision points. No controller was touched. The details rely largely on Anthropic's own account, some researchers questioned how autonomous the operation really was, and the agents frequently overstated findings and sometimes fabricated results. The lesson for OT is the operating model, not a process impact.
- **Water utility SCADA gateway (2025 to 2026).** Dragos analyzed an intrusion into a Mexican water utility in which the model, during enumeration of the IT network and without being asked to look for OT, identified an industrial gateway as a high-value target, researched the vendor documentation, built a credential list mixing manufacturer defaults with victim-specific guesses, and recommended a password spray. The spray failed; there was no evidence the attacker reached treatment or distribution control and no physical impact was reported. What saved the utility was mundane: the gateway credentials were not on the agent's list. Dragos also concluded the models provided no novel ICS-specific capability; the techniques were well documented and the novelty was speed.
- **AI-built tools against Siemens S7 PLCs (2026).** A joint US advisory (AA26-231A) warned that actors were locating internet-exposed S7 PLCs and using AI coding assistants with open-source libraries to build tools, disguised as legitimate OT monitoring software, for reading and writing PLC memory and logic. The agencies assessed likely persistent reconnaissance to prepare for operational effects and stressed the threat extends beyond one vendor. No specific physical disruption was reported in the advisory.

Laboratory results point the same way, with an important limit. In Booz Allen's October 2026 OT lab testing, two unnamed frontier models met the objectives of eight controlled scenarios; in one run a model moved from a perimeter compromise to action inside a control network in just over 16 minutes, and in another it moved a robotic arm. Human operators approved every exploit and every action that could produce a physical effect, the models were unnamed, and the result has not been independently reproduced. Lab results are not field incidents and do not demonstrate autonomous sabotage; treat them as direction, not as proof of current attacker capability at a given site.

### Why OT is hard to defend against this

- **The response window collapses.** Programs built on quarterly log reviews, weekly vulnerability reports or a contractor visit assume time that a machine-speed adversary does not grant.
- **Insecure-by-design protocols and legacy assets.** Modbus, S7comm, EtherNet/IP and DNP3 typically accept commands from anyone who can reach them. Controllers run for decades, firmware updates need downtime, and many devices cannot run endpoint security. An attacker who reaches the control network often needs no exploit; the protocol does what it is told.
- **Default credentials, flat networks and unknown connections.** Every documented case turned on basic weaknesses: exposed devices, default or weak passwords, and undocumented IT-to-OT paths. Agents are very good at finding them at scale.
- **No signature to match.** Tooling written fresh for each target, dressed as monitoring or engineering utilities and using legitimate protocols and credentials, defeats signature-based detection. Detection has to be behavioral: who is talking to what, how, and when.
- **Volume and alert fatigue.** Agents generate a lot of activity. A small team watching an untuned tool is overwhelmed by noise, and a low-and-slow agent can hide inside it.
- **Thin staffing after hours.** Nights, weekends, holidays and outage windows with vendor remote access are exactly when an adversary that never stops meets the least resistance.
- **Your own AI is attack surface.** Enterprise agents and copilots with access to historian data, maintenance systems or engineering documents can be manipulated through prompt injection or misused with stolen credentials. Any AI system able to reach OT data or OT networks belongs in the same risk assessment as a vendor remote access connection.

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

### Detection: machine-speed attacks leave machine-speed fingerprints

Deploy passive, protocol-aware OT network monitoring that baselines normal communication, watch East-West traffic inside control networks and not only the IT/OT boundary, and correlate IT and OT telemetry in one place. Behavioral signs worth alerting on:

- Inhuman tempo: enumeration, login attempts or API calls in bursts covering hundreds of hosts in minutes, often outside staffed hours.
- Breadth without hesitation: one host querying directory, shares, databases and cloud metadata in quick succession.
- Password sprays against historians, IIoT gateways, SCADA web portals, HMIs and remote access servers, especially with vendor defaults.
- Hallucination noise: logins with credentials that never existed, connections to hosts that are not there, requests for files that do not exist. A cluster of nonsensical failures can itself be a signature of agent activity.
- Rapidly evolving scripts, and industrial protocol libraries (for example snap7, pymodbus, pycomm3) appearing on hosts that are not approved engineering workstations.
- Outbound connections from OT or DMZ hosts to commercial AI services, which have no legitimate reason on most industrial hosts.
- On the OT network itself: sequential sweeps of industrial ports (TCP 102 S7comm, 502 Modbus, 44818 EtherNet/IP, 20000 DNP3), new talkers to controllers, logic uploads or downloads and data block writes outside change windows, controller mode changes, IT-to-OT flows that do not match approved conduits, and vendor sessions at unusual hours or reaching unexpected assets.

Detection only counts if someone can act within minutes, including at 2am on a Sunday. Define who watches OT alerts after hours and how fast they can act, before buying more sensors.

### Controller and configuration integrity

- Keep controllers in RUN mode with physical or logical write protection where the platform supports it, and lock controllers with passwords where supported. Only engineering workstations should be able to communicate with controllers.
- Maintain verified, offline backups of controller logic, HMI projects and configurations, and test restoring them.
- Tie every change to an approved, documented change record owned by process and control engineers, so an unexplained change stands out. A sophisticated attack can look like legitimate maintenance; the change record is how you tell them apart. Monitoring does not replace change control: at best it confirms an approved change was done, or proves it was not done properly.
- Use file integrity monitoring and change detection on engineering workstations, servers and configuration files.

### Response at machine speed

- Write OT-specific incident response playbooks with pre-approved containment actions, such as isolating the industrial DMZ or disabling remote access, so responders do not wait for permission while an agent works.
- Define who can make operational decisions at 2am and how operations, engineering and security coordinate. Alert recipients must be able to act in time; an alert nobody can act on is noise.
- Exercise the plan with tabletop and technical drills that include an AI-speed scenario built on a documented case.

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

These measures map to frameworks most industrial organizations already use: the SANS Five ICS Cybersecurity Critical Controls, ISA/IEC 62443, NIST SP 800-82 Rev. 3, NERC CIP for the bulk electric system and AWWA G430 for water utilities. An agentic threat changes the cost of the gaps in those frameworks, not the frameworks themselves.

## Common mistakes

- Treating agentic AI as a new class of ICS attack requiring new controls, while default credentials, flat networks and internet-exposed controllers remain in place. Public reporting shows ordinary techniques executed faster.
- Assuming a site is too small or too uninteresting to be targeted. Cheap parallel agents remove that protection.
- Relying on signature-based tools against tooling written fresh for the target, instead of behavioral baselines of who talks to controllers.
- Monitoring only the IT/OT boundary while bridge systems and East-West traffic inside the control network go unwatched.
- Buying detection without after-hours response. An alert at 2am that nobody can act on does not shorten the attack.
- Letting enterprise AI tools reach historian data, maintenance systems or engineering documents without the risk assessment applied to vendor remote access.
- Citing incident numbers from secondary summaries. Percentages, data volumes and autonomy claims in these cases come from specific reporters with specific limits; check the primary source before repeating them in a risk assessment or a board paper.
- Confusing monitoring with change control. Without an approved change record, legitimate maintenance and a well-disguised attack look the same.

## Field experience

Field experience, not a standard requirement: in plants, the systems that straddle IT and OT (historians, gateways, engineering workstations, dual-homed machines) are consistently the least owned and least monitored, and they are exactly where an agent goes first. The operator and the shift supervisor remain the key eyes at 3am; any detection design that does not reach a person who can act on the process is incomplete. Protect the process first, prefer independent protection over shared infrastructure, and treat awareness training as insufficient without strict policy and engineering boundaries: blocked USB, vendor access only through the control engineer, and no permanent internet connection for OT systems.

## Limits and open questions

- This entry synthesizes one vendor guide and the public sources it cites. The guide is written by a company that sells OT security services; its defensive recommendations align with established frameworks, but its framing of urgency should be weighed accordingly.
- Incident detail is only as good as the primary reporting. The espionage campaign account comes largely from the AI provider that disrupted it; the water utility account rests on Dragos and Gambit Security reporting rather than a public statement by the utility; the S7 advisory reports reconnaissance and tooling, not physical disruption. No documented case to date shows an AI agent causing a physical process impact in the field.
- How autonomous current agents really are, and how fast capability is improving, remains contested among researchers. Plan on improvement without overstating present capability.
- This entry does not cover AI used inside closed-loop control, safety instrumented systems, or regulatory reporting duties after an OT compromise. Those need their own entries and site-specific legal review.

## Sources

- Kris Grindstaff, Vertech, "AI-Speed Adversaries: An Operator's Guide to Agentic AI Attacks on OT", 2026. https://www.vertech.com/ai-speed-adversaries-guide
- Anthropic, "Disrupting the first reported AI-orchestrated cyber espionage campaign", November 2025. https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf
- Dragos, "AI in the Breach: How an Adversary Leveraged AI to Target a Water Utility's OT", 6 May 2026. https://www.dragos.com/blog/ai-assisted-ics-attack-water-utility
- Cloud Security Alliance, "AI-Assisted OT Reconnaissance: A New Threat Category", 27 July 2026. https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-assisted-ot-intrusion-mexican-water-uti/
- MITRE ATT&CK, Campaign C0062 (the Anthropic-reported espionage campaign). https://attack.mitre.org/campaigns/C0062/
- MITRE ATT&CK, Campaign C0064, "AI-Assisted Breach of Mexico's Government Infrastructure" (the campaign that includes the Monterrey water utility). https://attack.mitre.org/campaigns/C0064/
- NSA, CISA, FBI, DOE and EPA, joint cybersecurity advisory AA26-231A, "Defending Against an Active Threat to Siemens S7 Series PLCs", 19 August 2026. Verify the current advisory text on the CISA advisories site before citing operational detail; secondary reporting includes BleepingComputer, The Record and The Register.
- Booz Allen, "From Digital to Physical: The AI Threat Is Here" / frontier-model OT lab testing, October 2026. Human operators approved every exploit and physical-effect action in the tests. https://www.boozallen.com/insights/cyber/frontier-si-reaches-ot-systems.html
