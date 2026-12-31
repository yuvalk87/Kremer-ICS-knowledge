# Wireless Exposure in Industrial Environments: The Network Nobody Designed

- **Area:** OT cybersecurity
- **Scope:** Defensive treatment of wireless in and around control environments: Wi-Fi, Bluetooth and low-power industrial radio such as Zigbee, WirelessHART and ISA100. Covers what telemetry shows about real plants, why shared-key authentication and missing management frame protection matter, and how to bring wireless under the same governance as wired OT. No attack instructions.
- **Standard or source edition:** Nozomi Networks Labs, "OT/IoT Cybersecurity Trends and Insights", 2025 2H Review (February 2026), based on anonymized customer telemetry and honeypot data from the second half of 2025. Guidance here is paraphrased and synthesized; figures should be cited to Nozomi Networks, not to this entry.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium
- **Reviewer:** Kremer ICS Academy

## Summary

Most plants believe they are wired. Telemetry says otherwise. Bluetooth laptops, mobile smart tools, embedded radio modules and low-power sensor networks operate near critical systems whether or not anyone designed them there, and Wi-Fi in operational areas still runs largely on shared passwords with weak control-plane protection. Wireless is therefore not an extension of wired risk; it is a parallel, largely unmanaged attack surface that can bypass segmentation, connect supposedly isolated networks, and move physically in ways wired assets cannot. The fix is governance, not prohibition: continuous wireless visibility, enterprise authentication where Wi-Fi is needed, management frame protection, and an inventory that tracks where wireless assets are, not only what they are.

## Key concepts

### Ambient wireless is a stable condition, not an anomaly

Nozomi's long-term telemetry shows persistent wireless activity even in environments described as fully wired. The specific devices change; the pattern does not. Bluetooth-equipped laptops, handheld tools and embedded modules show up near critical systems regardless of intended architecture, often without centralized visibility, and occasionally bridging networks that were meant to be isolated, including paths from air-gapped areas to the internet.

Treating each sighting as an anomaly produces a reactive cycle: find a device, remove it, find another. The structural reading is different. Wireless presence is a durable layer of implicit connectivity, and it needs the same continuous monitoring and ownership as the wired control network.

### Wi-Fi posture: better encryption, weak control plane

The second half of 2025 data shows gradual improvement with large gaps remaining:

- Nozomi reported WPA3 adoption rising by roughly eight percentage points over the previous period, to about 18 percent of observed networks including transitional mode, driven mostly by operating system defaults and hardware refresh rather than deliberate programs. (Vendor-sample figure; not independently verified in this audit.)
- About 14 percent of observed networks still used open or legacy security modes such as WPA or WPA/WPA2 mixed configurations. WPA2 remained dominant.
- Nozomi reported roughly 30 percent of observed networks using mixed or transitional modes that support multiple standards on one SSID. Compatibility has a cost: multicast and broadcast traffic is encrypted with the weakest common cipher, so legacy clients drag down protection for everyone.
- About 68 percent of observed networks operated without Management Frame Protection (802.11w), still a large majority. Nozomi reported about 31 percent advertising optional MFP and almost none mandating it, improved from 83 percent without MFP in the previous period. (Vendor-sample figures.)

Without MFP, management frames are unauthenticated, which leaves networks open to deauthentication disruption and access point impersonation without breaking encryption. A plant can therefore run modern encryption and still lose wireless availability or be steered onto a rogue access point by an attacker in the car park.

### Shared passwords are the de facto authentication

Nearly all observed wireless networks relied on pre-shared key authentication: Nozomi reported 97.7 percent PSK, 2 percent open, and enterprise authentication such as 802.1X in only 0.3 percent of observed Wi-Fi networks. Note the denominator: some secondary summaries misstate this as a share of organizations. Where 802.1X existed, it often covered only some segments or coexisted with PSK networks, diluting its value.

A shared key removes accountability. It is written on whiteboards, shared with contractors, embedded in devices, and almost never rotated, because rotating it means touching every client. Once exposed, it enables silent re-entry and lateral movement, and there is no per-user revocation when a person leaves. In operational terms, PSK turns wireless access into a permanent, anonymous credential.

### Low-power industrial radio is in scope too

IEEE 802.15.4 networks carrying Zigbee, WirelessHART, ISA100 and 6LoWPAN operate inside industrial environments, frequently without centralized oversight or a clear owner. In Nozomi's end-of-2025 distribution, Zigbee accounted for about 47 percent of observed 802.15.4 protocol activity, WirelessHART about 13 percent and ISA100 about 11 percent. (Vendor-sample distribution; not independently verified in this audit.) These networks carry process data, so their integrity matters, yet they are often commissioned by an instrument vendor and never entered into the asset inventory. Published vulnerabilities in coordinator and stack behavior show that unauthenticated or malformed radio traffic can disrupt such networks when they are left unmonitored.

### Mobility breaks static inventory

A wired device sits where it was installed. A wireless asset appears, disappears and reappears in different physical locations without any change to configuration or credentials. A tool observed beside a sensitive system today may operate elsewhere tomorrow, crossing physical and logical boundaries that wired design assumed were fixed.

Static inventories therefore decay quickly for wireless. Incident response, forensics and policy enforcement all need spatial context: where was this device, and when? Zone-level location inferred from signal characteristics across sensors is not precise geolocation, but it is enough to answer the questions that matter: which area, near which systems, moving in which pattern.

### Wireless in the wider threat picture

The same report's telemetry puts wireless in context. Nozomi reported Adversary-in-the-Middle in more than a quarter of raised alerts (26.5 percent in its detailed breakdown), followed by Brute Force at 10.2 percent and Default Credentials at 5.81 percent. The two-decimal figure should be quoted only as Nozomi sample telemetry, not as a general rate. Wireless weaknesses feed exactly these techniques: impersonation, credential guessing and shared-key reuse. Nozomi's recommendation section singles out wireless monitoring as a foundational control rather than a niche capability, because wireless exposure repeatedly acted as a silent enabler across attack stages.

## Practical guidance

### See it continuously

- Deploy wireless monitoring that covers Wi-Fi, Bluetooth and low-power industrial radio in operational areas, not only office floors. Inventory access points, clients, Bluetooth devices and 802.15.4 networks with owner, purpose and location zone.
- Alert on rogue access points, unauthorized devices, evil-twin style impersonation, deauthentication floods and new radio networks near critical systems.
- Reconcile wireless findings with the OT asset inventory. A sensor network nobody owns is a finding, not a footnote.

### Fix authentication and control-plane protection

- Move operational Wi-Fi to enterprise authentication (802.1X) with per-user or per-device credentials wherever clients support it. Where PSK is unavoidable, use unique keys per area or function, store them as credentials, and rotate them on personnel and contractor changes.
- Require Management Frame Protection where the client base allows; at minimum enable optional MFP and plan the migration of clients that block mandating it.
- Retire open, WPA and mixed-mode SSIDs in operational areas. Transitional modes are a migration step with an end date, not a steady state.
- Segment wireless clients by function. A handheld tool, a camera and an engineering laptop should not share a flat network with each other or with controllers.

### Govern low-power radio like instrumentation

- Register Zigbee, WirelessHART and ISA100 networks in the asset inventory with coordinator location, channel, security mode and vendor.
- Confirm network keys and join policies are not defaults, and that commissioning devices are removed or disabled after startup.
- Include radio networks in change management: a new coordinator or a key change is an engineering change with a record.

### Use location as security context

- Track wireless assets by zone over time. Investigate devices that appear near sensitive systems, move between areas unexpectedly, or bridge wired and wireless networks.
- In incident response, record where wireless devices were during the event window. Without spatial context, containment and forensics guess.

### Policy that survives contact with the plant

- Write the wireless rule in engineering terms: which radio technologies are allowed where, who approves them, and how they are registered. Prohibition without a registration path produces shadow wireless.
- Include wireless in vendor and contractor requirements: no unregistered access points, modems or radio gateways, and removal at job end verified by scan.

## Common mistakes

- Declaring the plant wired or air-gapped while Bluetooth tools, vendor modems and sensor radios operate unmonitored beside the control network.
- Upgrading encryption and stopping there, leaving management frames unprotected and shared passwords unchanged.
- Running one PSK for years across staff, contractors and devices, with no rotation and no revocation path.
- Keeping mixed-mode SSIDs indefinitely for compatibility, so the weakest client sets the protection level for broadcast and multicast traffic.
- Ignoring low-power instrument radio because it belongs to the instrument vendor, even though it carries process data.
- Inventorying wireless assets once. Mobility makes a static list wrong within weeks.

## Field experience

Field experience, not a standard requirement: wireless findings in plants are usually mundane and therefore ignored, a contractor access point left after commissioning, a shared Wi-Fi password older than the control system, a vendor modem nobody registered. Each one quietly bypasses the segmentation the plant paid for. The control engineer should own the wireless register the same way they own the network drawing, because radio does not respect the drawing. Protect the process first: if a wireless path can reach a controller, it is part of the control system and must be engineered like one.

## Limits and open questions

- This entry synthesizes one vendor's telemetry report. Nozomi's data comes from its customer deployments and honeypots in the second half of 2025; percentages describe that sample, not every plant.
- Wireless statistics mix sectors and regions. A specific site's posture must be measured locally; do not quote sample rates as site risk.
- The report covers observed Wi-Fi, Bluetooth and 802.15.4 activity. Cellular, private 5G and proprietary radio need their own assessment where present.
- Location inference from signal strength is zone-level context, not proof of a device's exact position. Use it to direct investigation, not as sole evidence.

## Sources

- Nozomi Networks Labs, "OT/IoT Cybersecurity Trends and Insights", 2025 2H Review, February 2026. Vendor telemetry; treat percentages as sample-specific, not market-wide fact. https://www.nozominetworks.com/ot-iot-cybersecurity-trends-insights-february-2026
- National Cyber Security Centre (NCSC), "Secure connectivity principles for operational technology", Principle 4: Use standardised and secure protocols. Independent government guidance on secure protocols, boundary brokering and restricting industrial protocols to isolated OT segments. https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-4
- Cybersecurity and Infrastructure Security Agency (CISA), "Internet Exposure Reduction Guidance". Independent guidance on identifying exposed assets, removing unnecessary exposure and securing necessary remote access. https://www.cisa.gov/resources-tools/resources/exposure-reduction
- IEEE 802.11w, protected management frames (now incorporated into IEEE 802.11). Cited without a URL here.
- ISA/IEC 62443 series, security for industrial automation and control systems. Cited without a URL here; verify current parts and editions with ISA.
