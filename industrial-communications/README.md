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
