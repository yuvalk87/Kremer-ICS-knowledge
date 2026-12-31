# Wireless Exposure in Industrial Environments

- **Area:** OT cybersecurity
- **Scope:** Defensive treatment of wireless in and around control environments: Wi-Fi, Bluetooth and low-power industrial radio such as Zigbee, WirelessHART and ISA100. Covers why shared-key authentication and missing management frame protection matter, and how to bring wireless under the same governance as wired OT. No attack instructions.
- **Standard or source edition:** Nozomi Networks Labs, "OT/IoT Cybersecurity Trends and Insights", 2025 2H Review (February 2026), based on anonymized customer telemetry and honeypot data from the second half of 2025. Guidance here is paraphrased and synthesized. Exact sample percentages from that report are not reproduced in this entry because they were not independently verified in audit; cite Nozomi Networks directly for any figure.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium
- **Reviewer:** Kremer ICS Academy

## Summary

A plant that believes it is wired may still have Bluetooth laptops, mobile smart tools, embedded radio modules and low-power sensor networks operating near critical systems, whether or not anyone designed them there. Where Wi-Fi in operational areas runs on shared passwords or without management frame protection, the control plane is weak even if encryption is modern. Wireless can therefore bypass segmentation, connect supposedly isolated networks, and move physically in ways wired assets cannot. The fix is governance, not prohibition: continuous wireless visibility, enterprise authentication where Wi-Fi is needed, management frame protection, and an inventory that tracks where wireless assets are, not only what they are.

## Key concepts

### Ambient wireless: measure locally, govern continuously

Bluetooth-equipped laptops, handheld tools and embedded modules can show up near critical systems regardless of intended architecture, without centralized visibility, and can bridge networks that were meant to be isolated. Whether that is happening at a given site is a local measurement question, not something a vendor sample can answer for it.

Treating each sighting as an anomaly produces a reactive cycle: find a device, remove it, find another. Wireless presence should instead be treated as a layer of implicit connectivity that needs the same continuous monitoring and ownership as the wired control network.

### Wi-Fi posture: encryption is not the whole control plane

Three configuration choices decide much of the risk, independent of how common each one is in any vendor sample:

- **Security mode.** Open, legacy WPA and WPA/WPA2 mixed configurations leave weaker protection in place. Mixed or transitional modes that support multiple standards on one SSID have a compatibility cost: multicast and broadcast traffic is encrypted with the weakest common cipher, so legacy clients drag down protection for everyone.
- **Management Frame Protection.** Without Management Frame Protection (802.11w), management frames are unauthenticated, which leaves networks open to deauthentication disruption and access point impersonation without breaking encryption. A plant can therefore run modern encryption and still lose wireless availability or be steered onto a rogue access point by an attacker in the car park. Optional MFP and mandated MFP are different postures; only the latter removes the unauthenticated path for clients that support it.
- **Authentication.** Pre-shared key authentication and enterprise authentication such as 802.1X are different controls, and covering only some segments with 802.1X while PSK networks coexist dilutes its value.

### Shared passwords remove accountability

A shared key is written on whiteboards, shared with contractors, embedded in devices, and almost never rotated, because rotating it means touching every client. Once exposed, it enables silent re-entry and lateral movement, and there is no per-user revocation when a person leaves. In operational terms, PSK turns wireless access into a permanent, anonymous credential.

### Low-power industrial radio is in scope too

IEEE 802.15.4 networks carrying Zigbee, WirelessHART, ISA100 and 6LoWPAN operate inside industrial environments, and can do so without centralized oversight or a clear owner. These networks carry process data, so their integrity matters, yet they can be commissioned by an instrument vendor and never entered into the asset inventory. Published vulnerabilities in coordinator and stack behavior show that unauthenticated or malformed radio traffic can disrupt such networks when they are left unmonitored.

### Mobility breaks static inventory

A wired device sits where it was installed. A wireless asset appears, disappears and reappears in different physical locations without any change to configuration or credentials. A tool observed beside a sensitive system today may operate elsewhere tomorrow, crossing physical and logical boundaries that wired design assumed were fixed.

Static inventories therefore decay quickly for wireless. Incident response, forensics and policy enforcement all need spatial context: where was this device, and when? Zone-level location inferred from signal characteristics across sensors is not precise geolocation, but it is enough to answer the questions that matter: which area, near which systems, moving in which pattern.

### Wireless in the wider threat picture

Wireless weaknesses feed familiar techniques: impersonation, credential guessing and shared-key reuse. That is the engineering reason to treat wireless monitoring as a foundational control rather than a niche capability: an unregistered radio path can enable later attack stages without appearing in wired telemetry.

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

- This entry draws on one vendor's telemetry report. Nozomi's data comes from its customer deployments and honeypots in the second half of 2025. Exact sample percentages are deliberately not reproduced here because they were not independently verified in audit.
- A specific site's posture must be measured locally; do not quote vendor sample rates, from any source, as site risk.
- The report covers observed Wi-Fi, Bluetooth and 802.15.4 activity. Cellular, private 5G and proprietary radio need their own assessment where present.
- Location inference from signal strength is zone-level context, not proof of a device's exact position. Use it to direct investigation, not as sole evidence.

## Sources

- Nozomi Networks Labs, "OT/IoT Cybersecurity Trends and Insights", 2025 2H Review, February 2026. Vendor telemetry; any percentages in that report are sample-specific, not market-wide fact, and are not reproduced in this entry. https://www.nozominetworks.com/ot-iot-cybersecurity-trends-insights-february-2026
- National Cyber Security Centre (NCSC), "Secure connectivity principles for operational technology", Principle 4: Use standardised and secure protocols. Independent government guidance on secure protocols, boundary brokering and restricting industrial protocols to isolated OT segments. https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-4
- Cybersecurity and Infrastructure Security Agency (CISA), "Internet Exposure Reduction Guidance". Independent guidance on identifying exposed assets, removing unnecessary exposure and securing necessary remote access. https://www.cisa.gov/resources-tools/resources/exposure-reduction
- IEEE 802.11w, protected management frames (now incorporated into IEEE 802.11). Cited without a URL here.
- ISA/IEC 62443 series, security for industrial automation and control systems. Cited without a URL here; verify current parts and editions with ISA.
