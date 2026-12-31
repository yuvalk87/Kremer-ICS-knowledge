# EtherNet/IP and CIP Security

- **Area:** communications
- **Scope:** Engineering practice for EtherNet/IP networks and for moving them from the classic, unauthenticated deployment model to CIP Security: the Common Industrial Protocol (CIP) object model, explicit and implicit messaging, producer-consumer communication, CIP Safety, CIP Sync, Device Level Ring (DLR), CIP Security profiles, TLS and DTLS transport protection, X.509 device identity, user authentication, and the relationship to IEC 62443-4-2. Protocol selection against alternatives is in [`protocol-comparison.md`](protocol-comparison.md); topology and redundancy design in general is in [`control-network-topologies-and-redundancy.md`](control-network-topologies-and-redundancy.md).
- **Standard or source edition:** ODVA, *EtherNet/IP Technology Overview* (Pub 138), *CIP Security* technology pages, and *Securing EtherNet/IP Networks*, PUB00269R1.1, 2011, as cited. The 2011 network guidance predates CIP Security deployment and is used here only for the defence-in-depth baseline. Profile support, certificate handling and user-authentication options vary by device and firmware; the device documentation and its conformance statement are authoritative for its own capabilities.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the CIP communication model and the CIP Security architecture; medium for product-level profile support, which is implementation-dependent and still uneven across installed bases.
- **Reviewer:** Kremer ICS Academy

## Summary

EtherNet/IP carries CIP, an object-oriented, media-independent application protocol, over standard Ethernet and TCP/IP. Its strengths are a common device model across vendors, efficient producer-consumer data exchange for cyclic I/O, and a family of CIP services for safety, time synchronization, motion, energy and security on the same infrastructure. Its historic weakness is equally clear: classic EtherNet/IP was designed for isolated machine and cell networks and provides no device authentication, no message integrity protection and no confidentiality. CIP Security closes that gap at the device level using TLS for TCP-based traffic and DTLS for UDP-based I/O traffic, X.509 certificates or pre-shared keys for device identity, and an optional user-authentication profile. The engineering task is rarely to secure a greenfield network on day one; it is to migrate a running, mixed installed base without stopping production, and that migration has to be planned device by device.

## Key concepts

### CIP: one object model, several networks

CIP is a media-independent application protocol adapted to each network below it; EtherNet/IP is the Ethernet adaptation. Every CIP device exposes objects with defined attributes (data), services (commands) and behaviour. Device profiles fix which objects a given device type must implement and how its I/O data is formatted, which is what makes multi-vendor interoperability practical, while vendors may add vendor-specific objects for unique functions. For the engineer, the consequence is that configuration, diagnostics and I/O share one addressing and object discipline, and a device's electronic data sheet and profile, not just its IP address, define what it can do.

### Explicit and implicit messaging

EtherNet/IP provides two messaging styles over one connection. Explicit messaging is a client-server, request-response exchange, normally over TCP, used for configuration, diagnostics, data collection and establishing connections. Unconnected explicit messages are handled by the Unconnected Message Manager (UCMM); connected explicit messages reserve resources in advance for frequent transactions. Implicit messaging moves application I/O data at regular intervals, normally over UDP, and can be one-to-one or one-to-many. Design reviews should separate these flows explicitly: cyclic I/O determines determinism and timeout behaviour, while explicit traffic from HMIs, historians and engineering tools determines who can reconfigure the device. Securing only the I/O path and leaving explicit services open, or the reverse, leaves half the interface unprotected.

### Producer-consumer, not source-destination

In the producer-consumer model a data item is identified by its connection, realised on EtherNet/IP by a connection ID and, for multicast connections, an IP multicast group, rather than by a destination address alone; unicast connections also exist. A consumer asks once and then receives the data each time it is produced; additional consumers can join the same multicast stream instead of forcing the producer to send repeated copies. This is efficient, but it has network-design consequences that still surprise people: multicast handling in switches, including IGMP snooping and querier placement, becomes part of control-system engineering, and a misconfigured switch can flood multicast I/O to ports that never asked for it or starve consumers that did. Bandwidth calculations, switch selection and acceptance testing must treat multicast behaviour as a designed feature, not as office-LAN background.

### Safety, synchronization and redundancy on the same wire

CIP Safety implements functional-safety communication in devices over the same network, CIP Sync synchronizes clocks across interconnected devices, and CIP Motion and CIP Energy address motion control and energy monitoring. None of these removes the need for the corresponding engineering discipline: safety functions still belong under the functional-safety lifecycle, and time synchronization still needs a designed time source and monitoring of offset and grandmaster changes. For redundancy, embedded switch technology enables linear and ring topologies, and DLR provides a single-fault-tolerant device-level ring; EtherNet/IP also supports the Parallel Redundancy Protocol (PRP) of IEC 62439-3, which duplicates frames over two independent infrastructures for seamless redundancy.

### CIP Security: profiles, TLS/DTLS and identity

CIP Security is a set of security profiles so that devices can declare, and users can select, a defined bundle of capabilities. ODVA describes an EtherNet/IP Confidentiality Profile securing communication between endpoints for integrity and confidentiality, a CIP User Authentication Profile adding user-level authentication, a Resource-Constrained CIP Security Profile with lighter-weight protection for constrained devices, a Pull Model Profile for secure automated provisioning, and a Device-Based Firewall Profile for in-device traffic filtering. The Confidentiality Profile includes an Integrity Profile as a subset. The transport protection uses IETF-standard TLS for TCP-based communication, including the encapsulation layer, UCMM and transport class 3, and DTLS for UDP-based transport class 0/1 I/O traffic. The result is device authentication with X.509 certificates or pre-shared keys, message integrity and authentication, and optional encryption negotiated in the handshake. Trust can be scoped broadly across a group of devices or narrowly by user and role.

User authentication is a separate layer from device authentication. The user-authentication profile uses OpenID Connect, either integrated with an external identity provider or managed locally in the device for smaller systems, with role-based authorization policies. A trusted device is not the same as an authorized user, and a design that authenticates controllers to drives but lets any engineering laptop issue explicit services has only solved the easier half.

### Relationship to IEC 62443-4-2

ODVA positions CIP Security as a foundation for meeting IEC 62443-4-2, the component-level technical security requirements, and publishes a whitepaper on that mapping. Treat the mapping as exactly that: evidence that the protocol mechanisms can support component requirements such as identification and authentication control, use control, system integrity and data confidentiality. It is not a certificate for a specific installed device, and it does not replace the system-level work of IEC 62443-3-3, zones and conduits, or the plant security programme. See [`iec-62443.md`](../standards/iec-62443.md). Procurement language should therefore ask for the device's supported CIP Security profiles, its certificate enrolment and renewal method, and any 62443-4-2 certification of the actual product, rather than accepting "supports CIP Security" as a complete answer.

## Practical guidance

1. Inventory before migration: for every EtherNet/IP device record profile and firmware, CIP Security profile support, certificate enrolment method, explicit-service exposure, and whether it participates in safety, synchronization or a DLR ring. The migration order follows from this list, not from enthusiasm.
2. Keep the defence-in-depth baseline from the older ODVA network guidance regardless of CIP Security: segmentation with managed switches, VLANs where appropriate, QoS and IGMP design for multicast I/O, a firewall and industrial DMZ toward enterprise networks, controlled remote access, and physical access control. CIP Security protects devices; it does not make a flat network acceptable.
3. Migrate in zones, not device by device at random. Bring a cell or line to authenticated, integrity-protected communication as one engineered change, with a tested fallback, and keep unsecured legacy segments explicitly bounded and monitored until their turn comes. A permanent mixed state in which secured and unsecured paths reach the same device is a downgrade path, not a migration.
4. Treat certificates as configuration with a lifecycle: issuing authority, enrolment during commissioning, fingerprint records in the interface document, expiry monitoring with alarms weeks ahead, renewal rehearsed on a spare, and revocation or re-keying when a device is replaced or leaves site. Clock synchronization is a prerequisite, because certificate validation depends on correct time.
5. Separate device identity from user identity. Define roles for operations, maintenance and engineering, decide which explicit services each role may use, and prefer central OpenID Connect integration where the plant already runs an identity provider, with local accounts only as a documented exception.
6. Test failure behaviour before declaring a zone secured: expired or untrusted certificate, wrong role, DLR ring break, PRP path loss, switch replacement with default multicast settings, and controller restart. Verify from a test client that unsecured explicit access is actually refused where the design says it should be.

## Common mistakes

- Assuming that because EtherNet/IP runs on standard Ethernet, standard office network practice is sufficient for multicast I/O, redundancy and determinism.
- Buying "CIP Security capable" devices and never enabling the profiles, leaving classic unauthenticated communication in production.
- Securing cyclic I/O while leaving explicit configuration services reachable from any host on the segment.
- Migrating individual devices into a mixed secured/unsecured segment with no plan or date to close the unsecured path.
- Discovering certificate expiry from a production stoppage instead of from monitoring.
- Treating a DLR ring or PRP pair as redundant on the drawing while both paths share infrastructure in the field.
- Citing the IEC 62443-4-2 mapping as if the installed system were certified.

## Limits and open questions

- This entry does not reproduce profile definitions, cipher-suite requirements or certificate field rules; use the ODVA specifications and the cited whitepapers.
- Installed-base support for CIP Security profiles, automated provisioning and user authentication is uneven; verify against the exact device and firmware, and expect some legacy devices to need segmentation or replacement rather than configuration.
- CIP Security complements network segmentation and IEC 62443 zones and conduits; it does not replace them, and it does not by itself address engineering-workstation compromise or malicious logic.

## Sources

- ODVA, *CIP Security*. https://www.odva.org/technology-standards/distinct-cip-services/cip-security/
- ODVA, *EtherNet/IP Technology Overview*, Pub 138. https://www.odva.org/publication_download/ethernet-ip-technology-overview/
- ODVA, *Securing EtherNet/IP Networks*, PUB00269R1.1, 2011. https://www.odva.org/wp-content/uploads/2020/05/PUB00269R1.1_ODVA-Securing-EtherNetIP-Networks.pdf
