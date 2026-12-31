# PIPEDREAM / INCONTROLLER: Defensive Lessons for Control Engineers

- **Area:** case studies / OT cybersecurity
- **Scope:** Defensive lessons from publicly reported PIPEDREAM / INCONTROLLER material, focused on engineering access, controller trust and detection; exploit detail is out of scope.
- **Reviewer:** Kremer ICS Academy
- **Date or period:** Publicly reported April 2022; the capability was assessed as developed before disclosure and not yet used for disruptive effect at the time of reporting
- **Industry:** Energy and industrial automation generally; assessed targeting focused on electric and liquefied natural gas environments, with tooling applicable more broadly
- **System or process:** Programmable logic controllers and OPC UA servers from multiple vendors, reached through ordinary industrial protocols
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the defensive lessons and the publicly documented target classes; attribution and intended use rest on vendor and government assessments cited below. This entry deliberately omits tool mechanics and usage detail.

## What happened

In April 2022, Dragos published analysis of a modular ICS attack framework it named PIPEDREAM, developed by a threat group it tracks as CHERNOVITE. Mandiant published parallel analysis of the same toolset under the name INCONTROLLER, and CISA issued alert AA22-103A on the activity. The framework was assessed as state-sponsored, purpose-built to interact with industrial controllers and OPC UA servers, and capable of scanning for devices, interacting with controller logic and data, and disrupting or degrading processes if deployed. Dragos assessed with high confidence that it had not yet been used to cause disruptive or destructive effects when disclosed, and that it was built for future operations.

The significance is not a single victim or a single vulnerability. It is that a reusable, multi-vendor toolkit for speaking industrial protocols to controllers existed, was found before use, and targeted equipment classes installed in ordinary plants everywhere.

## Why it matters

For years, a quiet assumption protected many sites: attacking their specific controllers required rare, bespoke knowledge, so only the most strategic targets justified the effort. A modular framework breaks that assumption in two ways. First, protocol knowledge is packaged once and reused across sites and vendors, so the marginal cost of targeting another plant falls. Second, the tooling abuses legitimate functionality and weak configurations, such as poorly secured OPC UA servers and controllers reachable from networks they should never be reachable from, rather than depending on a single exotic vulnerability. When the attack uses the protocol as designed, patching alone is not the defence. Architecture, identity, configuration and monitoring are.

This case also shows the value of disclosure before use. Because the capability was analysed publicly, defenders received detection guidance and mitigations while the tooling was still, as far as public reporting showed, unused for effect. Plants that treated the disclosure as someone else's problem wasted that advantage.

## Contributing factors

Confirmed in the cited public analyses and government alert:

- The framework targeted specific controller families and OPC UA servers, with components for discovery and interaction, and was assessed as adaptable to additional vendors.
- It relied substantially on native protocol functionality and on configurations such as weak or default credentials and insufficiently secured OPC UA deployments.
- Public guidance emphasized removing internet exposure of control devices, strong and unique credentials, segmentation, and monitoring for unusual controller interactions.

Analysis and interpretation: the case is best read as an economics lesson. Capability that once lived in a small number of specialists was becoming software. Defences that depend on attackers not understanding a plant's protocols, not finding its devices, or not bothering with a site of its size are depreciating assets. Defences that depend on reachability, authentication, change control and behavioural detection keep their value regardless of who holds the toolkit.

## Lessons for engineers

1. **No controller should be reachable from untrusted networks.** Verify exposure from the outside, not from the diagram. Internet-reachable PLCs, HMIs and engineering interfaces remain the fastest path from disclosure to incident. See [`remote-access-and-vendors.md`](../ot-cybersecurity/remote-access-and-vendors.md).
2. **Secure OPC UA as designed, not as installed by default.** Disable anonymous and unencrypted endpoints, manage certificates deliberately, and separate read identities from write identities. See [`opc-ua-security-in-practice.md`](../industrial-communications/opc-ua-security-in-practice.md).
3. **Change every default credential and know where credentials live.** Gateways, controllers with web interfaces, OPC servers and engineering tools each carry accounts; an inventory of accounts is part of the asset inventory. See [`ot-asset-inventory.md`](../ot-cybersecurity/ot-asset-inventory.md).
4. **Segment inside the control network.** A compromised HMI or workstation should not be able to reach every controller. Zones and conduits with deny-by-default rules limit what any toolkit can touch after initial access. See [`iec-62443.md`](../standards/iec-62443.md).
5. **Monitor controller interactions behaviourally.** New talkers to controllers, logic uploads or downloads outside change windows, controller mode changes and scanning patterns across industrial ports are detection opportunities that do not depend on malware signatures.
6. **Tie logic changes to approved change records.** Keep known-good program copies offline, compare running logic after maintenance, and treat unexplained differences as incidents. Monitoring confirms whether an approved change happened; it does not replace change control. See [`management-of-change-and-bypasses.md`](../control-systems/management-of-change-and-bypasses.md).
7. **Use disclosures as free exercises.** When a framework targeting your equipment classes is published, run the mitigations as a checklist against your own plant within weeks, and record what was verified, not merely read.

## What remains uncertain

Attribution, intended targets and whether the capability was ever used after disclosure rest on government and vendor assessments that are not fully public. The full range of devices the tooling could be adapted to is also uncertain. None of that changes the defensive programme: reachability, credentials, segmentation, monitoring and change control are justified by the confirmed target classes alone.

## Sources

- U.S. Department of Energy, Cybersecurity and Infrastructure Security Agency (CISA), National Security Agency (NSA) and Federal Bureau of Investigation (FBI), "APT Cyber Tools Targeting ICS/SCADA Devices", Joint Cybersecurity Advisory AA22-103A, 13 April 2022 (cited by identifier; see also the Mandiant analysis below, which references the same alert).
- Dragos, *PIPEDREAM: CHERNOVITE's Emerging Malware Targeting Industrial Control Systems*, whitepaper, 2022. https://hub.dragos.com/hubfs/116-Whitepapers/Dragos_ChernoviteWP_v2b.pdf
- Mandiant, "INCONTROLLER: New State-Sponsored Cyber Attack Tools Target Multiple Industrial Control Systems", 2022. https://cloud.google.com/blog/topics/threat-intelligence/incontroller-state-sponsored-ics-tool
- National Institute of Standards and Technology (NIST), *Guide to Operational Technology (OT) Security*, SP 800-82 Rev. 3, 2023. https://doi.org/10.6028/NIST.SP.800-82r3
