# HART, WirelessHART and HART-IP

- **Area:** communications
- **Scope:** The three transport forms of the HART protocol family and their engineering and security design: wired HART frequency-shift keying on 4-20 mA loops, WirelessHART mesh networks and gateways, and HART-IP over IP networks including Ethernet-APL, with provisioning, secure sessions, audit logging and device lifecycle. Using smart-instrument diagnostics in operations and maintenance, including NAMUR NE 43 and NE 107 classification, is covered in [`smart-instrumentation-and-hart-diagnostics.md`](../control-systems/smart-instrumentation-and-hart-diagnostics.md) and is not repeated here.
- **Standard or source edition:** FieldComm Group, *HART-IP Security Technical Paper*, Edition 1.0, 2021, as cited; a later FieldComm security publication (FCG AG10197, edition 2.0, 2023) exists, so verify requirements against the current edition and the device's HART-IP version. Legacy HART-IP version 1 operation does not provide the version 2 TLS/DTLS security described below and must be isolated or upgraded, not assumed secure. WirelessHART is standardized as IEC 62591. Device support for HART revisions, security functions and host integration varies by model and firmware; the device documentation is authoritative.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the protocol family architecture and the HART-IP security model as specified; medium for product-level implementation of provisioning, audit and lifecycle functions.
- **Reviewer:** Kremer ICS Academy

## Summary

HART is one application protocol with three transports. Wired HART superimposes a digital signal on the 4-20 mA loop, so configuration and diagnostics travel on the same pair as the analogue measurement. WirelessHART carries the same commands and device model over a self-organizing 2.4 GHz mesh, reaching instruments where wiring is impractical. HART-IP carries HART over IP networks, between hosts, gateways, remote I/O and Ethernet-APL field devices, and is where HART meets the plant Ethernet and its security expectations. The engineering value of the family is continuity: the same device identity, variables, diagnostics and tools across all three. The engineering risk is assuming the three have the same security posture. They do not: wired HART relies largely on physical access, WirelessHART has security always on, and HART-IP specifies TLS and DTLS secure sessions with provisioning and audit duties that the plant must actually operate.

## Key concepts

### Wired HART: digital data on the analogue loop

In point-to-point mode the primary variable remains the 4-20 mA current used by the control system. A low-level frequency-shift-keyed signal based on Bell 202, 1200 Hz and 2200 Hz at 1200 bit/s, is superimposed on the loop current; because it averages to zero it does not disturb the analogue measurement. Communication is master-slave, with a host such as HART-capable I/O, an asset-management system or a handheld communicator polling the device, and burst modes available where a device publishes without being polled. From a security standpoint, classic wired HART has little built-in cybersecurity support, for the reason the FieldComm security paper states plainly: reaching a device requires physical connection through a handheld or host system. The controls are therefore physical access, host hardening, write-protect switches and configuration management, and the moment a multiplexer or gateway connects loops to a network, that device becomes the security boundary for every loop behind it.

### WirelessHART: mesh, network manager and gateway

WirelessHART, part of HART 7 and standardized as IEC 62591, adds wireless capability while keeping compatibility with existing HART devices, commands and tools. It uses the licence-free 2.4 GHz band with IEEE 802.15.4 radios and mesh networking, in which each device can route messages for others, giving redundant paths and self-organizing, self-healing behaviour in difficult radio environments. A network has three main elements: wireless field devices, either native or existing wired HART devices fitted with adapters; gateways connecting the mesh to host applications on the plant backbone; and a network manager responsible for configuring the network, scheduling communication, managing routes and monitoring health. Design duties follow from the physics and the power budget: a radio survey and placement that gives each device more than one viable neighbour, update rates chosen against battery life, gateway and network-manager redundancy where the data matters, and honest classification of the application. WirelessHART is widely used for monitoring and asset management; using it in closed-loop control demands a specific reliability, latency and failure-behaviour justification, not a general claim that wireless is proven.

WirelessHART security is designed to be always enabled: join keys and provisioning control which devices may join, network keys and AES-128 encryption protect traffic, message authentication protects integrity, and the security manager and network manager enforce policy centrally. That posture only holds if join keys are managed as secrets, preferably unique per device, changed when devices or contractors leave, and never left at defaults that a whole industry shares.

### HART-IP: HART over IP infrastructure

HART-IP combines the HART network and application layers with IP transport and can run over any medium that supports IP, including Ethernet, Wi-Fi, serial point-to-point links and cellular networks. It was first specified in HART 7 mainly for host-to-gateway communication; the current specification clarifies support for HART-IP devices themselves. Servers are embedded in devices and infrastructure such as Ethernet-APL field devices, remote HART I/O and WirelessHART gateways; clients live in hosts such as controllers, asset-management systems and edge gateways. Two topologies dominate design discussions: the traditional control and asset-management arrangement inside the plant, and connections through an edge gateway to condition-monitoring or cloud applications, which may run in parallel with the control path. The second topology is where architecture discipline matters most, because a monitoring session that can also write configuration is a control path whether or not anyone calls it one. See [`ethernet-apl-and-foundation-fieldbus.md`](ethernet-apl-and-foundation-fieldbus.md) for the APL physical layer HART-IP devices commonly sit on.

### HART-IP security: secure sessions, provisioning, audit

HART-IP devices and networks must implement security; it is specified, not optional decoration. Communication security uses TLS 1.2 and 1.3 and DTLS 1.2 and 1.3, with sessions established using pre-shared key or Secure Remote Password key exchange and AES-128 encryption. Provisioning is the critical moment: devices support a default pre-shared key and password used to create an initial session in which the real credentials are written, and a server declines subsequent session requests if the credentials were not written during that initial session; recovery from a failed provisioning is by factory reset. Engineering practice follows directly: provision devices in a controlled location before installation, write unique credentials per device or per defined group, record them in the plant credential vault, set the syslog destination and time source at the same time, and verify that default credentials no longer work before the device joins the production network.

Servers keep audit logs recording power-up, credential changes, server status and a circular session summary with client identity, connect and disconnect times, configuration-change counters and message counters, and devices push syslog messages toward security monitoring systems. Those logs only help if someone collects them, clocks are synchronized so events can be correlated, and configuration-change counters are baselined so unexpected changes are visible. The security paper also sets implementation expectations for manufacturers, root of trust, secure boot, endpoint identity tied to the device unique ID, secure storage and field-upgradeable security mechanisms, which translate into procurement questions: how firmware is signed and updated, how identity and keys are stored, and how security fixes will be delivered over a service life that may run to decades.

### Lifecycle is the security control

HART-IP devices are installed with long service lives, and the security paper structures that life into procurement, provisioning, installation and configuration, operation, maintenance, replacement, and decommissioning and disposal. Each phase has a concrete duty: specify security functions at procurement; provision credentials and logging before installation; configure from managed templates and take a baseline snapshot; monitor audit and syslog output in operation; control temporary access and credential use in maintenance; provision the replacement device as a new identity rather than cloning the old one silently; and wipe credentials and configuration at decommissioning before disposal or resale. Plants that skip the lifecycle and treat a HART-IP device as a transmitter with an Ethernet port end up with default credentials, unmonitored sessions and no way to answer who changed a configuration.

### A note on ISA100

ISA100 Wireless is the other established industrial wireless standard family for process automation, and plants sometimes evaluate it alongside WirelessHART. This entry deliberately does not present a detailed comparison: ISA100 is standardised in the IEC 62734 family, and a protocol decision should rest on the current standards and independent engineering guidance, not on commercial material alone. Where ISA100 is a candidate, obtain the current ISA standards and independent engineering guidance, and compare on the same criteria used here: application class, determinism and update rates, power and battery strategy, gateway and host integration, security provisioning and key management, and the installed base of devices and tools the plant already owns.

## Practical guidance

1. Map every HART access path in the plant, I/O cards, multiplexers, gateways, WirelessHART networks and handheld use, and name the security boundary and owner for each.
2. Treat multiplexers and gateways as network boundary assets: hardened, patched, monitored, with write access from the network side disabled or role-controlled where the application allows.
3. For WirelessHART, design the mesh with neighbour redundancy, choose update rates against battery life, manage join keys as secrets, and classify each application as monitoring or control with the justification recorded.
4. Provision HART-IP devices before installation in a controlled environment: unique credentials, syslog destination, time synchronization, baseline configuration snapshot, and verification that default credentials are refused.
5. Collect HART-IP audit and syslog output into plant monitoring, baseline configuration-change counters, and alarm on credential changes and unexpected sessions.
6. Put HART device configuration under management of change, including handheld use in the field, so configuration changes are attributable.
7. Specify lifecycle security at procurement: signed firmware updates, key storage, identity, audit functions and the vendor's security-update commitment over the expected service life.

## Common mistakes

- Installing HART-capable instruments and never connecting the digital data to any host, then concluding HART has no value.
- Connecting loop multiplexers or gateways to the plant network with default credentials and unrestricted write access to every loop behind them.
- Deploying WirelessHART with shared or default join keys, single-neighbour devices and update rates that exhaust batteries, then blaming the technology.
- Provisioning HART-IP devices on the live network, or leaving default credentials active because the initial-session step was skipped.
- Enabling a cloud or edge monitoring path that can also write configuration, without classifying it as a control path.
- Collecting no audit or syslog data, so configuration changes and unexpected sessions are invisible.
- Comparing wireless standards from commercial material alone and presenting the result as an engineering evaluation.

## Limits and open questions

- This entry does not reproduce HART command sets, WirelessHART network-management parameters or HART-IP cipher-suite requirements; use the FieldComm Group specifications and the cited security paper.
- Implementation of HART-IP provisioning, audit and secure-boot functions varies by product; verify against the exact device and firmware, especially for devices designed before the current security specification.
- Radio performance and battery life are site-specific; no general reliability figure substitutes for a survey and a pilot in the actual plant environment.

## Sources

- FieldComm Group, *HART-IP Security Technical Paper*, Edition 1.0, 2021. https://www.fieldcommgroup.org/sites/default/files/imce_files/technology/documents/HART_IP_Security_v1.0.pdf
- FieldComm Group, *WirelessHART*. https://www.fieldcommgroup.org/technologies/wirelesshart
- FieldComm Group, *Security*. https://www.fieldcommgroup.org/security-always-on
