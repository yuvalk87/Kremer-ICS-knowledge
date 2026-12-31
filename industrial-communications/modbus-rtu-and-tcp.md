# Modbus RTU and Modbus/TCP in Practice

- **Area:** communications
- **Scope:** Engineering practice for Modbus serial (RTU/ASCII) and Modbus/TCP: data model, addressing, byte and word order, timing and timeouts, common faults, and security limits. Physical-layer rules are in [`physical-layer-and-network-design.md`](physical-layer-and-network-design.md); protocol selection is in [`protocol-comparison.md`](protocol-comparison.md).
- **Standard or source edition:** Modbus Organization specifications as cited. Device behaviour, register maps and supported function codes vary by vendor and firmware; the device manual is authoritative for its own map.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for protocol principles and failure modes; medium for device-level behaviour, which is implementation-dependent.
- **Reviewer:** Kremer ICS Academy

## Summary

Modbus is a simple client/server application protocol: a client issues a function code against addressed data, and a server responds with data or an exception. Its strength is ubiquity and simplicity; its weakness is that meaning lives entirely in each device's register map, and classic Modbus provides no authentication, encryption or data-quality semantics. Most Modbus problems in plants are not protocol defects. They are addressing offsets, byte or word order, scaling, timing and timeout choices, physical-layer faults on serial segments, and uncontrolled write access on Ethernet.

## Key concepts

### One application protocol, several transports

The same function codes and data model run over serial lines (RTU binary framing, or ASCII framing) and over TCP/IP. RTU framing relies on silent intervals between frames and a CRC error check; ASCII framing uses character delimiters and an LRC check and is less efficient. Modbus/TCP wraps the protocol data unit in an MBAP header with a transaction identifier and a unit identifier, and normally uses TCP port 502. The unit identifier matters mainly when a gateway routes between Ethernet and a serial segment; treating it as irrelevant causes wrong-device responses behind gateways. A serial segment behind a gateway is still a serial segment, with serial timing, addressing and physical-layer rules.

### Data model: four tables, no semantics

The classic model has four data tables: coils (read/write bits), discrete inputs (read-only bits), holding registers (read/write 16-bit words) and input registers (read-only 16-bit words). Function codes select the table and operation, for example read coils, read holding registers, write single register, write multiple registers. The protocol carries raw bits and 16-bit words. Engineering units, scaling, sign, floating-point format, string encoding, validity and timestamps are conventions defined by the device map, not by Modbus. A value that looks plausible but is scaled wrong is a mapping fault, and it will not announce itself.

### Addressing: the offset trap

On the wire, addresses are zero-based offsets within a table. Documentation often uses reference notation with a table prefix and one-based numbering, for example holding register 40001 meaning offset 0. Mixing the two conventions shifts every value by one register. Serial server addresses run from 1 to 247, with 0 reserved for broadcast writes that receive no response and 248 to 255 reserved. Every addressing decision, table, offset convention and unit identifier must be recorded in the interface document and verified against live values with known process states before commissioning.

### Byte and word order

Modbus transmits 16-bit registers big-endian on the wire. Thirty-two-bit values, floats and counters span two registers, and vendors differ in word order: high word first or low word first, sometimes configurable. The result of a mismatch is not an error response but a wildly wrong or byte-swapped value. Verify multi-register values against a known quantity at commissioning, record the order per device type, and re-verify after firmware updates or device replacement. The same applies to signed versus unsigned interpretation and to scaling factors applied in the device, the gateway or the client, but never in two places.

### Timing, polling and timeouts

Serial Modbus is a polled bus: one client, servers answer when addressed. Cycle time is the sum of request and response transmission times, server processing delays, inter-frame gaps and, critically, timeouts for absent or faulty devices. A single dead server polled with a long timeout and retries can dominate the cycle and make healthy devices look slow. Design polling deliberately: group contiguous registers into block reads where the device allows, poll fast-changing and slow data at different rates, set timeouts from measured response behaviour with margin, limit retries, and alarm on communication quality per device. On TCP, several clients can connect, but many devices support few simultaneous connections and serialise requests internally; uncontrolled client count produces timeouts that look like network faults. Gateways add their own queueing and timeout behaviour, which must be included in the timing budget.

### Exceptions and silence mean different things

An exception response means the server received a valid request and refused it: illegal function, illegal data address, illegal data value, or a device failure condition. Silence means no valid response: wrong address, wrong serial parameters, physical-layer fault, a busy or dead device, or a gateway that did not forward. CRC or framing errors point at the physical layer or parameter mismatch. Diagnosing by category, exception versus silence versus corrupt data, separates mapping faults from wiring faults quickly. Use the layered method in [`troubleshoot-industrial-communications`](../skills/troubleshoot-industrial-communications/SKILL.md).

### Security limits

Classic Modbus has no authentication, no encryption and no authorisation. Any client that can reach a server can read, and usually write. Write access is control access and must be engineered as such: segmentation so only named clients can reach servers, read-only gateways or data diodes where only monitoring is needed, write allow-lists where the gateway or device supports them, and monitoring for unexpected clients and write function codes. Modbus/TCP Security adds TLS 1.2 or newer with mutual X.509 certificate authentication on a separate port (802), and a client-certificate role that a server can use for authorisation where that function is implemented; role-based authorisation is not a guarantee of every implementation; it protects only where devices support it and it is enabled and certificate-managed. A mixed network still needs segmentation for the classic part. Never expose classic Modbus/TCP to untrusted networks.

## Practical guidance

1. Write an interface document per device type: table, offsets and convention, data types, word order, scaling, units, valid ranges, update rate, failure behaviour and who may write.
2. Verify against known process states at commissioning, including one multi-register value, one signed value and one value at a range limit.
3. Budget the polling cycle with timeouts included, and test behaviour with one device switched off.
4. Baseline communication quality per device: response time, timeouts, exceptions and CRC errors where available. Alarm on degradation, not only on total loss.
5. Treat gateway configuration as control configuration: backup, spare, documented unit-identifier mapping and timeout settings.
6. On device replacement, read back address, serial parameters, word order and scaling from the spare before returning it to service.

## Common mistakes

- Off-by-one addressing from mixing reference notation with zero-based offsets.
- Word order or scaling verified on one device type and assumed for another.
- Polling every register individually, then blaming the network for a slow cycle.
- Long timeouts and retries on an absent device stalling the whole serial segment.
- Several TCP clients polling one small device until its connection limit is reached.
- Ignoring the unit identifier behind a gateway, so requests reach the wrong serial device or none.
- Holding last values on communication failure without data-quality indication to operators.
- Leaving write access open to any reachable client because "it is only Modbus".
- Assuming Modbus/TCP Security protects a network where it was never enabled.

## Limits and open questions

- This entry does not reproduce function-code tables or frame formats; use the Modbus Organization specifications cited below.
- Vendor extensions, proprietary function codes and device-specific diagnostics are out of scope and must come from device documentation.
- Performance figures depend on baud rate, frame sizes, device processing and gateway behaviour; measure on the installed system.

## Sources

- Modbus Organization, *MODBUS Application Protocol Specification*, V1.1b3. https://www.modbus.org/file/secure/modbusprotocolspecification.pdf
- Modbus Organization, *MODBUS over Serial Line Specification and Implementation Guide*, V1.02, 2006. https://www.modbus.org/file/secure/modbusoverserial.pdf
- Modbus Organization, *MODBUS Messaging on TCP/IP Implementation Guide*, V1.0b, 2006. https://www.modbus.org/file/secure/messagingimplementationguide.pdf
- Modbus Organization, "Introduction to Modbus". https://www.modbus.org/introduction-to-modbus
- Modbus Organization, *MODBUS/TCP Security Protocol Specification* (MB-TCP-Security-v36, 2021-07-30). https://www.modbus.org/file/secure/modbussecurityprotocol.pdf
- National Institute of Standards and Technology (NIST), *Guide to Operational Technology (OT) Security*, SP 800-82 Rev. 3, 2023. https://doi.org/10.6028/NIST.SP.800-82r3
