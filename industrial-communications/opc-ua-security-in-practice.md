# OPC UA Security in Practice

- **Area:** communications
- **Scope:** Engineering practice for deploying OPC UA with its built-in security actually enabled: application and user authentication, message signing and encryption, certificate lifecycle, discovery, and the failure modes that appear when security is treated as a commissioning afterthought. Protocol selection is in [`protocol-comparison.md`](protocol-comparison.md); the insecure-protocol baseline is in [`modbus-rtu-and-tcp.md`](modbus-rtu-and-tcp.md).
- **Standard or source edition:** OPC Foundation Security Working Group, *Practical Security Recommendations for Building OPC UA Applications*, Version 4, June 2026, as cited. Product support for profiles, certificate management and user tokens varies by vendor and firmware; the device documentation is authoritative for its own capabilities.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the security model and lifecycle duties; medium for product-level behaviour, which is implementation-dependent.
- **Reviewer:** Kremer ICS Academy

## Summary

OPC UA was designed with security inside the protocol rather than bolted on around it. That is its main advantage over classic industrial protocols, and also its main operational trap: the mechanisms only protect a plant when certificates are issued, trusted, renewed and revoked deliberately, when weak security modes are switched off, and when user identity is separated from application identity. Most OPC UA security failures in the field are not cryptographic failures. They are expired certificates discovered during a night shift, a server left accepting anonymous sessions and unencrypted endpoints because that was how commissioning succeeded, and trust lists nobody owns.

## Key concepts

### Three layers that must not be confused

OPC UA security works at three distinct layers. Transport security protects messages on the wire through a secure channel, with signing for integrity and authenticity and encryption for confidentiality. Application security authenticates the client and server applications to each other, normally with X.509 application instance certificates exchanged when the secure channel is opened. User security authenticates the person or service account behind the session, using tokens such as username and password, X.509 user certificates, or issued tokens, and authorization then decides which nodes that identity may browse, read or write.

Confusing these layers produces classic mistakes. A valid application certificate does not mean the user is authorized to write a setpoint. An encrypted channel to the wrong server is still a connection to the wrong server. Design reviews should name, for every OPC UA interface, which applications may connect, which user identities exist, and what each identity may do, including whether write access exists at all.

### Security policies and message modes

Endpoints advertise a security policy, which defines the cryptographic algorithms, and a message security mode: none, sign, or sign and encrypt. A server that still offers a none endpoint for convenience offers a downgrade path around every other control. Deprecated policies with known weaknesses, such as Basic128Rsa15 and Basic256, should be disabled, not merely unused, because a client, an attacker or a misconfiguration can still select them. The engineering rule is simple: enumerate the endpoints a server exposes, keep only the strongest policy the connected clients genuinely support, require signing as a minimum where the data matters, and require encryption where credentials, recipes, logic or commercially sensitive process data cross less trusted networks.

### Certificates are configuration, with a lifecycle

Every OPC UA application instance certificate has an issuer, a validity period and a private key that must stay private. Self-signed certificates are workable in small, stable installations when trust is established deliberately and recorded, but they scale poorly and make revocation weak. A certification authority, whether an internal plant CA or a Global Discovery Server acting as certificate manager, gives consistent issuance, renewal and revocation, at the cost of infrastructure that itself must be backed up, monitored and kept available.

Whichever model is chosen, the lifecycle duties are the same: generate keys on the device or protect them in transit, record fingerprints in the interface document, monitor expiry dates with alarms well before expiry, rehearse renewal on a test client, and define what happens when a device is replaced, a vendor laptop leaves site, or a private key is suspected compromised. Certificate expiry that stops production is a maintenance-planning failure, not bad luck. Equally, a trust list that silently accepts any new certificate presented to it is not a trust list.

### Discovery is part of the attack surface

Discovery services help clients find servers and endpoints. They also help anyone else enumerate what exists. Discovery should be limited to the networks that need it, discovery servers should be treated as infrastructure assets in the inventory, and the information returned should not be richer than necessary. In segmented architectures, OPC UA aggregation servers in an industrial DMZ are a common pattern for moving data upward without giving enterprise clients direct sessions into control-zone servers; the aggregation point then concentrates trust and must be hardened, patched and monitored accordingly. See [`remote-access-and-vendors.md`](../ot-cybersecurity/remote-access-and-vendors.md).

### Authorization, auditing and data semantics

OPC UA carries more than values: timestamps, status codes and an information model that describes structure. Security design should use that richness rather than flatten it away. Read-only identities for historians and dashboards, write identities restricted to named nodes for the few clients that need them, and audit events for session creation, failed authentication and write operations turn the protocol into a detection source. A gateway that republishes OPC UA data as unauthenticated Modbus or a flat file has removed the security while keeping the appearance of a modern interface; that conversion point belongs in the risk assessment.

## Practical guidance

1. Write an interface document per OPC UA connection: applications, endpoints, policy and mode, certificate issuer and expiry, user identities, node-level permissions, and who may write.
2. Disable none-mode endpoints and deprecated policies in production, and verify from a test client that they are really refused.
3. Put certificate expiry into the same monitoring and work-order system as instrument calibration, with lead time measured in weeks.
4. Separate identities: historian, HMI, engineering tool and vendor session should not share one account or one application certificate.
5. Test failure behaviour before commissioning ends: expired certificate, untrusted client, wrong user token, server restart, and time drift between client and server, since certificate validation depends on correct clocks.
6. Back up server configuration, trust lists and CA material with the same discipline as controller logic, and test restoration. See [`backup-restore-recovery.md`](../ot-cybersecurity/backup-restore-recovery.md).
7. Treat aggregation and gateway servers as boundary assets: minimal services, current patches, logging forwarded to where someone watches it.

## Common mistakes

- Leaving an unencrypted, anonymous endpoint enabled after commissioning because one client was never configured properly.
- Accepting certificates by clicking through trust prompts during startup, with no record of what was trusted or why.
- Sharing one user account across HMI, historian and vendor access, making audit trails meaningless.
- Discovering certificate expiry from a production stoppage instead of from monitoring.
- Assuming OPC UA on the diagram means OPC UA security in the plant, while the actual session runs in none mode.
- Forgetting clock synchronization, then debugging certificate errors that are really time errors.
- Giving a data-collection client write permission because the default role allowed it.

## Limits and open questions

- This entry does not reproduce profile definitions or certificate field requirements; use the OPC Foundation specifications and the cited whitepaper.
- Support for certificate push and pull management, user token types and auditing differs across products; verify against the exact firmware in use.
- OPC UA security complements network segmentation and IEC 62443 zones and conduits; it does not replace them. See [`iec-62443.md`](../standards/iec-62443.md).

## Sources

- OPC Foundation Security Working Group, *Practical Security Recommendations for Building OPC UA Applications*, Version 4, June 2026. https://opcfoundation.org/wp-content/uploads/pdfs/OPCF-FS-UA-Security-Advise-EN.pdf
- National Institute of Standards and Technology (NIST), *Guide to Operational Technology (OT) Security*, SP 800-82 Rev. 3, 2023. https://doi.org/10.6028/NIST.SP.800-82r3
