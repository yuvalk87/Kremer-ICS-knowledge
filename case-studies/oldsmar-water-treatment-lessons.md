# Oldsmar Water Treatment: Defensive Lessons for Remote Access and Physical Limits

- **Area:** case studies / OT cybersecurity
- **Scope:** Defensive lessons from the February 2021 incident at a U.S. drinking water treatment facility in Oldsmar, Florida, as described in the joint advisory cited below, focused on remote access, setpoint change monitoring, and independent physical and process limits.
- **Reviewer:** Kremer ICS Academy
- **Date or period:** 5 February 2021; joint advisory issued 11 February 2021, and its current text also records the FBI position quoted below
- **Industry:** Drinking water treatment
- **System or process:** Supervisory control and data acquisition (SCADA) system used in a water treatment process, including chemical dosing of sodium hydroxide
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the facts and mitigations stated in the joint FBI, CISA, EPA and MS-ISAC advisory; the advisory itself records important uncertainty about how access was obtained, and that uncertainty is preserved here

## What happened

On 5 February 2021, unidentified actors obtained unauthorized access to the SCADA system at a U.S. drinking water treatment facility. Using the SCADA system's software, they increased the amount of sodium hydroxide, also known as lye, a caustic chemical used in the treatment process. Plant personnel immediately noticed the change in dosing amounts and corrected the issue before the SCADA software detected the manipulation and alarmed on the unauthorized change. The treatment process remained unaffected and continued to operate as normal.

The advisory states that the actors likely accessed the system by exploiting cybersecurity weaknesses, including poor password security and an outdated operating system. Early information indicated it was possible that desktop sharing software, such as TeamViewer, may have been used to gain unauthorized access, although this could not be confirmed at the time. Onsite response included the Pinellas County Sheriff's Office, the U.S. Secret Service, and the Federal Bureau of Investigation.

One point must be stated exactly, because press coverage often stated more. The current text of the advisory states that, through the course of the investigation, the FBI was not able to confirm that this incident was initiated by a targeted cyber intrusion. Readers should not assume that sentence was in the original February 2021 release; it is the position recorded in the advisory as it now stands. This entry therefore does not describe the event as a confirmed targeted attack on the water supply, does not attribute it to any actor, and does not treat the possible use of desktop sharing software as established fact. What is established is unauthorized access to a treatment SCADA system, a dangerous setpoint change, and detection and correction by attentive personnel.

## Why it matters

The incident is instructive precisely because the last effective barrier was a person watching the screen. Human vigilance worked that day. It is not a control that can be specified, tested, or relied on at 3am, during a shift change, or when the same operator is handling another upset. Engineering lessons should convert that fortunate observation into designed detection and designed limits.

The case also shows how ordinary weaknesses combine in small plants. Poor passwords, an end-of-life operating system, and possibly an always-available desktop sharing tool are not exotic. In a small facility, a single remote session may reach chemical dosing directly.

Finally, the advisory points beyond hygiene to cyber-physical design. If hardware physically cannot create a dangerous condition even when misused through the control system, a successful intrusion is bounded without depending on timely detection.

## Contributing factors

Confirmed in the joint advisory:

- Unauthorized access to the treatment facility SCADA system occurred, and the sodium hydroxide dosing amount was increased through the SCADA software.
- Personnel noticed and corrected the change before the SCADA software alarmed, and the process remained unaffected.
- The FBI was not able to confirm that the incident was initiated by a targeted cyber intrusion.

Assessed or possible, not confirmed, in the advisory:

- Access likely exploited poor password security and an outdated operating system.
- Desktop sharing software such as TeamViewer may have been used, but this could not be confirmed at the time of the advisory.

Interpretation for engineers: three gaps deserve attention in any similar facility. First, remote access that can change a safety-relevant setpoint without strong authentication, host confirmation, or time limits. Second, setpoint changes that are not independently alarmed, range-checked, and logged in a way the shift will actually see. Third, chemical dosing whose worst case is set by software values rather than by pump size, reservoir size, valve gearing, and other physical limits.

## Lessons for engineers

1. **Remove standing, unattended remote access to control systems.** For desktop sharing software, the advisory recommends not using unattended access features, configuring the service for manual start so it is stopped when not in use, requiring host confirmation for anything beyond view-only access, and using allow and block lists to control who may request access. Apply the same principle to every remote tool: access is granted for a defined task, for a defined time, by a person who can see the session. See [`remote-access-and-vendors.md`](../ot-cybersecurity/remote-access-and-vendors.md).
2. **Fix passwords and authentication before buying tools.** Use multi-factor authentication, strong and unique passwords, complex rotating passwords where personal passwords are used, and random session passwords for remote tools. Never save connection passwords where they can be reused for persistence. Audit logs for all remote connection protocols, and identify and suspend access for users showing unusual activity.
3. **Do not run control systems on end-of-life operating systems without isolation.** The advisory discusses Windows 7 end of life and recommends updating to a supported operating system, auditing network configurations, and isolating computer systems that cannot be updated. Where an upgrade is genuinely blocked by a vendor application, isolation, application allowlisting, removable media control, and a funded replacement plan are the minimum, with the residual risk owned in writing.
4. **Alarm and bound setpoint changes.** Safety-relevant setpoints such as chemical dosing should have engineered high and low limits in the controller, rate-of-change checks where appropriate, and alarms on change, on out-of-range values, and on changes made outside normal operating hours or from remote sessions. Log who or what changed the value, from where, and what the previous value was, and review those logs. The goal is that detection does not depend on someone happening to watch the right screen. See [`alarm-management.md`](../hmi-scada/alarm-management.md).
5. **Install independent cyber-physical safety limits.** The advisory recommends independent systems that physically prevent dangerous conditions if the control system is compromised. Its examples are the size of the chemical pump, the size of the chemical reservoir, gearing on valves, and pressure switches. Work through the worst case for each chemical and each energy source: if the control system demanded maximum output indefinitely, what would physically happen, and is that acceptable? If not, change the hardware, not only the password.
6. **Audit remote desktop exposure explicitly.** Audit the network for systems using Remote Desktop Protocol, close unused ports, apply multi-factor authentication wherever possible, use strong passwords for RDP credentials, and log login attempts. Keep anti-virus, spam filters, and firewalls updated, properly configured, and secure, and train users to identify and report social engineering attempts.
7. **Make the operator's correct action easy to repeat.** Personnel corrected the dosing change immediately. Support that behaviour with clear dosing displays, trend visibility, written response steps for unexplained setpoint changes, authority to disconnect remote access and place dosing in a safe manual state, and exercises that include an unexplained remote change during a quiet shift.
8. **Scale the design to the facility.** The advisory notes that smaller systems with limited cybersecurity capability can assess their system from a worst-case scenario and take physical steps to limit damage, so that even if actors gain control of a sodium hydroxide pump, they cannot raise pH to dangerous levels.

## What remains uncertain

The central uncertainties are recorded in the advisory itself and remain part of the lesson. The FBI was not able to confirm a targeted cyber intrusion, the possible use of TeamViewer could not be confirmed, and the actors are unidentified in the source. Details reported in the press beyond the advisory, including precise setpoint values and timelines, are not relied on here. None of that uncertainty weakens the defensive case. Unauthorized access reached a chemical dosing function, detection depended on personnel noticing, and the recommended fixes, controlled remote access, supported operating systems, alarmed and bounded setpoints, and independent physical limits, are justified on the confirmed facts alone.

## Sources

- Federal Bureau of Investigation (FBI), Cybersecurity and Infrastructure Security Agency (CISA), Environmental Protection Agency (EPA), and Multi-State Information Sharing and Analysis Center (MS-ISAC), "Compromise of U.S. Water Treatment Facility", Joint Cybersecurity Advisory AA21-042A, 11 February 2021. https://www.cisa.gov/uscert/ncas/alerts/aa21-042a
