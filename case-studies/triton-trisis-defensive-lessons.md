# TRITON / TRISIS: Defensive Lessons for Safety Instrumented Systems

- **Area:** case studies / OT cybersecurity / functional safety
- **Scope:** Defensive lessons from the publicly reported TRITON incident, focused on safety instrumented system (SIS) separation, engineering workstations, physical mode control, and verification of safety logic. No attack detail is included.
- **Reviewer:** Kremer ICS Academy
- **Date or period:** June and August 2017; FBI warning issued 24 March 2022
- **Industry:** Petrochemical processing
- **System or process:** Safety instrumented system protecting a petrochemical facility, including safety controllers and their engineering environment
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the facts and recommendations stated in the FBI Private Industry Notification cited below; this entry does not rely on press reporting for incident detail

## What happened

In June and again in August 2017, malware known as TRITON, also called TRISIS and HatMan, was used against the safety controllers of a Middle East based petrochemical facility. The FBI notification states that the actor first gained access and then moved through information technology and operational technology networks onto the safety system. The targeted equipment was a Schneider Electric Triconex safety instrumented system, the layer intended to initiate a safe shutdown when an emergency condition is detected.

The facility automatically entered a safe state after several safety controllers detected an anomaly. The investigation of that shutdown revealed the intruder and the malware. In the FBI's account, that automatic shutdown and the subsequent detection prevented the attack from reaching its full capability. The notification also states that, after the August 2017 event, the actors again obtained unauthorized access to a file server to collect information about how the facility had responded.

The FBI issued its 2022 warning because, in its assessment, the group continued targeting the global energy sector and older controller versions remained in use. Schneider Electric had addressed the vulnerability in a later release. How the malware worked internally is not needed to design a safer plant, and it is not described here.

## Why it matters

Most OT security discussions treat the basic process control system as the asset to protect and the SIS as a trusted backstop. TRITON reverses that assumption. If the safety layer can be reached, reprogrammed, or left in a permissive mode without detection, then the last independent protection layer is no longer independent in the sense that hazard analysis assumed.

That matters for three engineering reasons. First, independence is an architectural property, not a purchase order. A safety controller bought as a separate system loses its independence if it shares a flat network, a dual-homed workstation, shared credentials, or an always-on vendor path with the control system. Second, mode is a safety state. A key switch left in a program position, a bypass left in place, or an engineering session left open changes what the safety function can do, and operations must be able to see that state without asking engineering. Third, logic is a safety requirement. The approved safety requirements specification, cause and effect, trip settings, and proof test records define what the SIS must do. If running logic cannot be compared with the approved version, the plant is trusting memory instead of evidence.

The controllers detected an anomaly and the facility entered a safe state. Defensive design should aim for that outcome by intention: abnormal safety behaviour should be visible, alarmed, and biased toward a safe state, not silent.

## Contributing factors

Confirmed in the FBI notification:

- The actor reached the safety system after moving through IT and OT networks, so the path to the SIS was not blocked by effective separation.
- The targeted SIS was a specific safety controller family and firmware range; older versions remained in use after a fix was available in a later release.
- The design gave the attackers remote control of the SIS, with potential for significant physical damage and loss of life if the plant had entered an unsafe state.
- Detection came from the safety controllers' response to an anomaly and the resulting shutdown, followed by investigation, rather than from a planned security alarm described in the notification.

Interpretation for engineers: the decisive weaknesses to look for in an ordinary plant are rarely exotic. They are a safety network that is reachable from the control network for convenience, an engineering workstation that is also used for email, file transfer, or vendor support, a key switch whose position nobody audits, removable media that moves between networks without scanning, and safety logic changes that are not independently verified after the work is done.

## Lessons for engineers

1. **Deploy safety systems on isolated networks.** The FBI recommendation is explicit: safety systems should always be on isolated networks, with physical controls so that no unauthorized person can access safety controllers, peripheral safety equipment, or the safety network. Treat any proposed connection into the SIS as a safety modification, with hazard review and management of change, not as an IT convenience. See [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md) and [`management-of-change-and-bypasses.md`](../control-systems/management-of-change-and-bypasses.md).
2. **Use a unidirectional gateway for data leaving the SIS.** Where operations, historians, or asset management need SIS data, the FBI recommends a unidirectional gateway for applications that need to receive data the SIS provides. Design the data flow so that reading safety status does not create a writable path back into the safety layer. If a bidirectional path is claimed to be necessary, require a written justification, a defined owner, and a periodic review.
3. **Secure the engineering workstation as safety equipment.** All engineering workstations should be secured and never connected to any network other than the safety network, in the FBI's wording. In practice that means a dedicated, hardened workstation, no dual homing, no general office use, controlled removable media scanned before use, and an inventory of who may log on and when. See [`remote-access-and-vendors.md`](../ot-cybersecurity/remote-access-and-vendors.md).
4. **Control and audit the key switch.** Implement change management for safety controller run-state key positions and regularly audit physical keys. Configure operator stations to display an alarm whenever the SIS safety controller key switch is in the PROGRAM mode. The mode should be visible to the shift, time limited, tied to an approved work permit or change record, and returned to its normal position with independent confirmation.
5. **Lock the hardware and enable the security features.** Controllers should reside in locked cabinets and never be left accessible to unauthorized personnel. Ensure the cybersecurity features in SIS products are always enabled by following the manufacturer's security recommendations, and track controller model and firmware versions against vendor security notifications so that known fixes are planned rather than discovered during an incident.
6. **Verify safety logic against the approved baseline.** After any engineering session, compare running logic, trip settings, bypasses, and firmware versions with the approved safety requirements and the last verified backup. Record who made the change, who checked it, and what proof testing followed. Keep isolated, tested backups of safety application programs and configurations. See [`backup-restore-recovery.md`](../ot-cybersecurity/backup-restore-recovery.md).
7. **Monitor the SIS and rehearse the response.** Regularly assess and monitor SIS systems and the personnel with access to them, maintain business continuity plans, and practice contingency plans, as the FBI recommends. Exercises should include the uncomfortable case: the safety layer itself is suspect, so operations must decide how to bring the process to a safe state without trusting the usual indication.
8. **Apply the lesson beyond one vendor.** The FBI states that a similar attack could be designed against other safety systems and that its best practices are relevant to many SIS vendors and brands. Do not close the finding because a different logo is on the cabinet. Test separation, mode control, workstation discipline, and logic verification for every safety system on site.

## What remains uncertain

The FBI notification is a warning document, not a full forensic report. It does not publish the complete intrusion timeline, every network path used, or the facility's internal architecture, and this entry does not fill those gaps from press reporting. Attribution statements in the notification are the U.S. Government's assessment and are reported here as such. The defensive lessons do not depend on attribution or on unpublished detail: isolated safety networks, unidirectional data flow, secured engineering workstations, audited key positions, alarmed program mode, and verified logic are justified by the confirmed facts alone.

## Sources

- Federal Bureau of Investigation (FBI), "TRITON Malware Remains Threat to Global Critical Infrastructure Industrial Control Systems (ICS)", Private Industry Notification PIN 20220324-001, 24 March 2022, coordinated with industry partners, the U.S. Department of Energy, and DHS/CISA. https://www.ic3.gov/Media/News/2022/220325.pdf
- Repository reference: [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md)
