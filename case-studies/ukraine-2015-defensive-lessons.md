# Ukraine 2015 Power Outage: Defensive Lessons for Control Engineers

- **Area:** case studies / OT cybersecurity
- **Scope:** Defensive lessons from the 23 December 2015 outages at Ukrainian regional electric power distribution companies, focused on remote access, credentials, manual operation, and restoration. This entry covers the 2015 event only. It does not cover the separate 2016 Ukraine incident, which is not described in the source cited here.
- **Reviewer:** Kremer ICS Academy
- **Date or period:** 23 December 2015; source alert updated 20 July 2021
- **Industry:** Electric power distribution
- **System or process:** Regional distribution operations, including remote operation of breakers, human-machine interfaces, substation communications devices, and server uninterruptible power supplies
- **Last reviewed:** 2026-12-31
- **Confidence:** high for what the CISA / ICS-CERT alert states; the alert itself notes that its account is based on interviews and that the team was not able to independently review technical evidence, so reported details are identified as such

## What happened

On 23 December 2015, Ukrainian power companies experienced unscheduled outages affecting a large number of customers. The CISA / ICS-CERT alert, based on interviews with operations and information technology staff and leadership at six Ukrainian organizations, assesses that the outages were caused by external cyber attackers. Remote intrusions at three regional electric power distribution companies, known as Oblenergos, affected approximately 225,000 customers. Three other organizations were also intruded upon but did not experience operational impacts.

According to company personnel interviewed for the alert, the attacks at each company occurred within 30 minutes of each other, affected multiple central and regional facilities, and were probably preceded by extensive reconnaissance of the victim networks. Malicious remote operation of breakers was conducted by multiple external humans using either existing remote administration tools at the operating system level or remote industrial control system client software through virtual private network connections. The companies believed the actors had acquired legitimate credentials before the attack to facilitate remote access.

The alert further reports actions apparently intended to interfere with restoration. All three companies indicated that some systems were wiped at the conclusion of the attack, rendering them inoperable, and in at least one instance human-machine interfaces embedded in remote terminal units were overwritten. Serial-to-Ethernet devices at substations were reportedly rendered inoperable, and disconnects for server uninterruptible power supplies were reportedly scheduled through the UPS remote management interface. Power was restored, but the impacted companies continued to run under constrained operations.

BlackEnergy malware was reported on the networks, reportedly delivered by spear phishing. The alert is careful: its role remained unknown, it may have been used to acquire credentials, and none of its specific capabilities were reportedly leveraged. This entry preserves that uncertainty.

## Why it matters

This case is often reduced to a malware name. For control engineers, the more durable lesson is that legitimate access paths, used with legitimate credentials, were sufficient to operate the process remotely. When an intruder arrives through the same VPN, the same remote administration tool, and the same ICS client that operators and vendors use, perimeter tools that only ask whether the connection is allowed will answer yes.

The second lesson is that restoration was part of the target set. Wiped operator systems, damaged substation communications devices, and scheduled UPS disconnects all attack the ability to see, communicate, and recover, not only the ability to operate. A recovery plan that assumes intact HMIs, intact communications, and available server power is a plan for a different incident.

The third lesson is manual operation as a designed capability. Running without normal remote control requires local control, staffing, procedures, communications, and switching authority thought through in advance; improvised manual operation is slower and riskier.

## Contributing factors

Confirmed or assessed in the alert:

- External attackers caused the outages, in the assessment of the interagency team, based on corroborating interview reports and documentary findings.
- Breakers were operated remotely through existing remote administration tools or remote ICS client software over VPN connections.
- The companies believed legitimate credentials had been acquired before the attack.
- Systems were wiped, some substation communications devices were rendered inoperable, and UPS disconnects were scheduled, actions the team assessed were intended to interfere with restoration.

Reported, with uncertainty preserved in the alert:

- BlackEnergy was present and reportedly arrived by spear phishing, but whether it played a role in the attacks, or was used to obtain credentials, was still being evaluated.
- The attack was reportedly synchronized and coordinated, probably following extensive reconnaissance.

Interpretation for engineers: the weaknesses to hunt for are standing remote access that is always on, shared or long-lived credentials without strong multi-factor authentication, vendor connections that bypass operator control, control networks reachable from untrusted networks, and recovery assets that depend on the same systems an attacker can wipe.

## Lessons for engineers

1. **Limit remote access, and make it operator controlled.** The alert recommends limiting remote access functionality wherever possible, treating modems as especially insecure, and not allowing remote persistent vendor connections into the control network. Remote access should be operator controlled, time limited, and procedurally similar to lock out, tag out. The same paths and standards should apply to vendor and employee connections, without double standards. See [`remote-access-and-vendors.md`](../ot-cybersecurity/remote-access-and-vendors.md).
2. **Use strong multi-factor authentication for every remote path.** The alert recommends strong multi-factor authentication where possible, avoiding schemes where both factors are similar and easily stolen together. Pair this with credential lifecycle discipline: unique accounts, prompt removal when people change roles or leave, rotation after vendor work, and alerting on dormant account use. A VPN that accepts a single stolen password is a remote control channel waiting for a user.
3. **Isolate ICS networks and prefer one-way data flow.** Isolate control networks from untrusted networks, especially the Internet; lock down unused ports and turn off unused services. If one-way communication can accomplish the task, use optical separation, described in the alert as a data diode. Monitoring-only access should be enforced by such separation, not by software configuration or permissions alone. See [`purdue-model-ics-architecture-and-risk.md`](../ot-cybersecurity/purdue-model-ics-architecture-and-risk.md).
4. **Plan to operate safely when the ICS is against you.** Develop and exercise contingency plans that allow safe operation or shutdown if the ICS is breached, including the assumption that the ICS is actively working counter to safe operation of the process. That assumption changes procedure design: independent indication, local control capability, clear authority to disconnect remote access, and pre-agreed criteria for switching to manual operation.
5. **Design manual operation as a real mode, not a hope.** Define which substations, feeders, or process units can be run locally, what staffing that requires, how operators communicate if normal systems are down, and how long manual operation can be sustained. Exercise it with the actual shift teams, including night and weekend staffing, and record the constraints found.
6. **Protect restoration assets as carefully as control assets.** Backups of HMI, engineering, and server configurations must be isolated and tested, spare communications devices and known-good firmware images must be available, and UPS management interfaces must be secured and monitored like any other remote access path. See [`backup-restore-recovery.md`](../ot-cybersecurity/backup-restore-recovery.md).
7. **Know what is on the network.** The alert's first mitigation step is basic management discipline: trusted hardware and software, hardware and software asset management, timely patching, and strategic technology refresh. Application whitelisting is recommended for static systems such as database servers and HMI computers, baselined and calibrated with vendors.
8. **Treat credential theft as a process hazard.** Spear phishing was the reported delivery route for malware found on the networks, whether or not that malware caused the outage. Training, email controls, and separation between office workstations and control credentials therefore belong in the same risk register as breaker control, not in a separate IT plan.

## What remains uncertain

The alert states plainly that the interagency team was not able to independently review technical evidence, and that its account rests on interviews corroborated across organizations. The exact role of BlackEnergy, the precise route by which credentials were acquired, and the full technical indicator set, which was shared through a restricted alert, are not settled in the public source. Attribution to Russian nation-state actors was added in the 2021 update as a U.S. Government assessment. This entry covers December 2015 only; the separate 2016 Ukraine incident requires its own source and is not summarized here. The defensive lessons stand without those details: controlled remote access, strong authentication, network isolation, exercised manual operation, and protected restoration.

## Sources

- Cybersecurity and Infrastructure Security Agency (CISA) / Industrial Control Systems Cyber Emergency Response Team (ICS-CERT), "Cyber-Attack Against Ukrainian Critical Infrastructure", Alert IR-ALERT-H-16-056-01, updated 20 July 2021. https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01
