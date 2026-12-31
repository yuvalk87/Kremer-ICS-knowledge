# Industrial communications

References for fieldbus, industrial Ethernet and control-system protocols.

## Planned coverage

- PROFIBUS and PROFINET
- Modbus TCP and Modbus RTU
- EtherNet/IP
- OPC UA and OPC Classic migration
- HART and wireless instrumentation
- Time synchronization
- Network diagnostics and common failure modes
- TCP/IP design for control networks

Entries should distinguish protocol facts from vendor-specific implementation guidance.

## Entries

- [`protocol-comparison.md`](protocol-comparison.md): PROFIBUS, PROFINET, Modbus, EtherNet/IP, OPC UA and HART compared
- [`physical-layer-and-network-design.md`](physical-layer-and-network-design.md): RS-232, RS-485, Ethernet copper and fibre, addressing, managed switches and serial-to-Ethernet migration
- [`modbus-rtu-and-tcp.md`](modbus-rtu-and-tcp.md): data model, addressing offsets, byte and word order, polling timing, exceptions and security limits
- [`opc-ua-security-in-practice.md`](opc-ua-security-in-practice.md): application, user and transport security, certificates, discovery and authorization
- [`profinet-design-diagnostics-and-security.md`](profinet-design-diagnostics-and-security.md): device identity, conformance classes, topology, diagnostics, PROFIsafe and security boundary
- [`control-network-topologies-and-redundancy.md`](control-network-topologies-and-redundancy.md): star, ring and dual-path topologies, MRP, PRP, HSR, RSTP and recovery time versus grace time
- [`ethernet-ip-and-cip-security.md`](ethernet-ip-and-cip-security.md): CIP messaging, CIP Safety/Sync, DLR and CIP Security profiles, TLS/DTLS and migration
- [`opc-ua-architecture-and-modelling.md`](opc-ua-architecture-and-modelling.md): information modelling, companion specifications and Historical Access
- [`ethernet-apl-and-foundation-fieldbus.md`](ethernet-apl-and-foundation-fieldbus.md): FOUNDATION H1/HSE, function blocks, Ethernet-APL, 10BASE-T1L and 2-WISE
- [`hart-wirelesshart-and-hart-ip.md`](hart-wirelesshart-and-hart-ip.md): HART FSK, WirelessHART mesh, gateways and HART-IP security
- [`profibus-commissioning-and-migration.md`](profibus-commissioning-and-migration.md): DP/PA installation, acceptance testing, diagnostics and staged migration to PROFINET
