# Cryptographic Transition and Post-Quantum Cryptography in OT

- **Area:** OT cybersecurity
- **Scope:** Planning the migration of operational technology cryptography away from quantum-vulnerable public-key algorithms: certificates and PKI, TLS, OPC UA, VPN and remote access, firmware signing and secure boot, and procurement. Defensive planning guidance only; it does not authorise changes to a live plant, which follow site procedures, vendor documentation and hazard analysis.
- **Standard or source edition:** NIST, *Cryptographic Algorithm Transitions*, CSRC project page and full transition timelines, last updated 2026-12-30; and the ODNI, ONCD, NSA, CISA and NIST *USG Follow-Up Joint Statement on Post-Quantum Cryptography*, 2026-12-30. NIST states that the statuses and dates on that page supersede the transition guidelines in SP 800-131A and NIST IR 8547, and that the page will be updated as research and risks are assessed. Dates below are therefore the current NIST position, not a permanent guarantee.
- **Last reviewed:** 2027-01-02
- **Confidence:** high for the NIST statuses, dates and approved post-quantum algorithms, checked directly against the NIST timelines page; medium for site migration sequencing, which depends on asset life, vendor roadmaps, outage windows and regulation.
- **Reviewer:** Kremer ICS Academy

## Summary

The cryptographic transition is not a 2033 problem for OT. Under the current NIST timelines, elliptic-curve cryptography on curves smaller than 384 bits, including P-256 and Ed25519, is already deprecated, and signing and new key establishment with those curves are disallowed after 2027-12-31. RSA and larger curves follow: deprecated from 2029, generally disallowed after 2032. Controllers, gateways and substation or skid equipment bought today routinely stay in service past those dates, and their certificates, firmware signatures and secure-boot roots are the hardest cryptography on site to change. The engineering response is inventory first, crypto-agility in procurement now, and migration sequenced by exposure and asset life, not a rip-and-replace of all encryption. Symmetric cryptography such as AES and SHA-256 and above remains acceptable and does not need replacing for this transition.

## Key concepts

### The NIST timeline that matters

NIST uses four statuses. *Acceptable* means approved for the stated use. *Deprecated* means still allowed but presenting some security risk that relying parties must assess. *Disallowed* means no longer allowed for the stated purpose. *Legacy use* means disallowed for applying new protection, such as generating signatures or establishing new keys, but still allowed for processing information already protected, such as verifying signatures or recomputing keys.

| When | Change |
| --- | --- |
| Now | ECDSA, EdDSA, ECDH and ECMQV on curves smaller than 384 bits, including P-224, P-256, Ed25519, K-233, B-233, K-283 and B-283, are deprecated for signing and new key establishment. NIST recommends migrating off these curves now. Finite-field Diffie-Hellman and MQV with FIPS 186-type parameters are already disallowed for new key establishment. |
| After 2027-12-31 | Those smaller curves are disallowed for signing and new key establishment. Verifying signatures and recomputing keys move to legacy use. A disallowed algorithm may still be one component of a dual signature, or one input to an approved composite (hybrid) key-establishment technique such as one combining it with ML-KEM, provided another component is approved. |
| After 2028-12-31 | Other quantum-vulnerable public-key algorithms are deprecated: RSA with a modulus of 2048 bits or more, finite-field DH and MQV with safe-prime groups of 2048 bits or more, and elliptic-curve algorithms on curves of 384 bits or more, including P-384, P-521 and Ed448. |
| After 2030-12-31 | SHA-1 and hash functions with 112-bit collision strength, including SHA-224, SHA-512/224 and SHA3-224, and the HMAC, KDF and DRBG constructions that use them, are disallowed for signing and other new protection. SHA-1 signing is already disallowed. |
| After 2032-12-31 | Quantum-vulnerable public-key algorithms are planned to be generally disallowed for signing and new key establishment, with verifying and recomputing keys remaining as legacy use. |

The approved post-quantum replacements are ML-KEM for key establishment (FIPS 203), ML-DSA for digital signatures (FIPS 204) and SLH-DSA for digital signatures (FIPS 205), all acceptable for all uses in the timelines. NIST recommends ML-KEM-768 and ML-DSA-65 as the default parameter sets, each described as providing a large security margin at a reasonable performance cost. Stateful hash-based signatures (LMS, HSS, XMSS) are also acceptable, but NIST notes they require strict management of private-key state and are not intended for general-purpose applications.

### Accelerated priorities in the December 2026 US joint statement

The 2026-12-30 follow-up joint statement by ODNI, ONCD, NSA, CISA and NIST adds urgency, not new calendar dates. It states that mathematical discoveries by US frontier SI labs pose a risk to some traditional public-key cryptography, and names four groups for accelerated migration when securing sensitive information: DSA; deprecated Diffie-Hellman groups, such as IKE groups 22, 23 and 24; elliptic-curve pairing-based cryptography; and prime-field elliptic-curve cryptography other than P-384 or P-521, such as ECDH P-256, ECDSA P-256 and Ed25519. Of these, DSA, the deprecated Diffie-Hellman groups and pairing-based cryptography are called the most vulnerable and should be mitigated immediately by moving to approved cryptography, by compensating controls that remove adversary exposure, or by added layers of protection until the update is complete. The remaining elliptic-curve cryptography should be transitioned quickly. Where a direct move to NIST post-quantum standards is not yet possible, the statement allows an interim step to algorithms that remain approved in NIST's revised guidelines; owners of national security systems are directed to CNSA 2.0, or CNSA 1.0 until 2.0 implementations are possible in their environment. Prioritisation, beyond algorithm brittleness, should weigh asset and system value, confidentiality risk to long-term sensitive data, keys underpinning trust infrastructure and authentication, exposure to adversary attack such as internet-facing versus internal placement, and time to transition. For OT planning this reinforces the sequencing below, and adds two inventory checks the NIST dates alone do not surface: any surviving DSA signatures, and any VPN or IKE configuration still negotiating groups 22, 23 or 24.

### What does not need replacing

This transition targets public-key cryptography and weak hashes, not modern symmetric cryptography. In the NIST timelines, AES in its approved modes, including AES-GCM and AES-CCM under their conditions, remains acceptable; SHA-256, SHA-384, SHA-512 and SHA3-256 and above remain acceptable; and HMAC with a key strength of 128 bits or more remains acceptable with no end date shown. An OT migration plan that budgets to replace AES-GCM field encryption while ignoring P-256 device certificates has the priority backwards.

### Where public-key cryptography hides in OT

- **Certificates and PKI.** Device identity certificates for controllers, gateways, relays and HMIs, certificate authorities, enrolment and renewal tooling, and the trust anchors burned into devices at manufacture.
- **TLS.** Historian and SCADA web interfaces, engineering tools, data diodes and brokers with TLS endpoints, cloud connectors and historian replication.
- **OPC UA.** Application instance certificates, SecureChannel key establishment and message signing under the enabled SecurityPolicies. Record which policies each server and client actually enables; the policy in use determines the algorithms in use. As of this review, post-quantum protection for the OPC UA Secure Conversation exists as an IETF Internet-Draft proposal using ML-KEM-768 and ML-DSA, whose identifiers are provisional and which does not assign official OPC UA SecurityPolicy identifiers; treat native OPC UA post-quantum support as a vendor-roadmap question to verify per product, not an available profile to select.
- **VPN and remote access.** Site-to-site tunnels, vendor access gateways and jump hosts, where key exchange and peer authentication are public-key operations even when the bulk cipher is AES.
- **Firmware signing and secure boot.** The signature a controller verifies before running firmware, and the root of trust that verifies the bootloader. These are long-lived, often hardware-anchored, and may be impossible to update in the field.
- **Licensing, backups and archives.** Signed licence files, encrypted backup archives and long-retention records whose verification must still work years later.

### Harvest now, decrypt later

Traffic recorded today can be decrypted later if the key establishment protecting it is broken later. For OT, the question is how long the content must stay secret: network drawings, process recipes, production data and credentials in transit may need confidentiality far beyond the life of the connection. Where that secrecy lifetime extends past the point at which the key establishment could plausibly be broken, those flows go first in the migration queue, ahead of flows whose value expires in days. This is a prioritisation argument, not a claim that a cryptanalytically relevant quantum computer exists today.

### Legacy use is not an operating plan

Legacy use lets a plant keep verifying old signatures and recomputing old keys. It does not permit generating new signatures or establishing new keys with a disallowed algorithm. A controller that can only verify P-256 firmware signatures can still verify firmware signed while P-256 was acceptable or deprecated, but a vendor signing new firmware releases with P-256 after 2027 is outside the NIST timeline, and a site cannot build its update strategy on that. Plan firmware-signing migration with the vendor before the date, not after.

### Constrained devices and gateways

Post-quantum keys, ciphertexts and signatures are larger than their elliptic-curve equivalents, so handshakes, certificate chains and signed images grow. On constrained controllers this affects memory, storage for trust anchors, handshake time, message fragmentation on low-bandwidth links and update-package size. Where a device cannot support post-quantum algorithms within its remaining life, the engineering options are the same as for other legacy constraints: terminate the modern cryptography at a hardened gateway or broker in the same zone, keep the legacy segment short, segmented and monitored, and record the exception with an expiry tied to asset renewal. See [`secure-connectivity-principles.md`](secure-connectivity-principles.md) for the boundary pattern and [`ot-asset-inventory.md`](ot-asset-inventory.md) for the inventory this depends on.

## Practical guidance

### Inventory before migration

Build a cryptographic inventory as part of the OT asset inventory. For each system record: where public-key cryptography is used; algorithm, curve or modulus and hash; certificate issuer, expiry and renewal method; whether keys and trust anchors can be updated in the field; vendor and firmware version; expected remaining service life; and exposure, meaning which zones and conduits the flow crosses. Classify each item against the 2028, 2029, 2031 and 2033 dates. Items that cannot be inspected are findings, not blanks.

### Sequence by exposure and asset life

1. **Internet-facing and vendor-access paths first.** VPN gateways, remote-access brokers and anything reachable from outside OT, because recorded traffic and impersonation risk concentrate there.
2. **Long-life assets bought or specified now.** Any controller, relay or gateway whose service life crosses 2028 needs a stated cryptographic roadmap at purchase, not a hope.
3. **Firmware signing and secure boot with vendors.** Confirm how the vendor will sign firmware after 2027 and whether installed devices can verify the new signatures.
4. **Internal TLS and OPC UA by zone criticality,** aligned with outage and maintenance windows; cryptographic changes need the same testing discipline as other control-system changes.
5. **Weak hashes** (SHA-1, SHA-224 and equivalents) in signing, HMAC and key derivation before the 2031 date, which is usually a configuration change rather than a hardware change.

### Procurement requirements

Put crypto-agility into specifications now, while it is still a paper requirement rather than a retrofit:

- State the algorithms, curves and hashes the product uses for identity, key establishment, signing and secure boot, and which can be changed by firmware update.
- Require a vendor roadmap for ML-KEM and ML-DSA support, or a written statement of the product's cryptographic end-of-life against the NIST dates.
- Require field-updatable trust anchors and certificate renewal without factory return, where the device class allows it.
- Prefer hybrid key establishment, combining a classical and a post-quantum input, where standards and products support it; NIST explicitly allows a disallowed classical algorithm to remain one input of an approved composite technique.
- Reject new designs that introduce P-256 or Ed25519 signing or key establishment for equipment expected to operate past 2027, unless the exception, its compensating controls and its expiry are documented.

See [`secure-by-demand-ot-procurement.md`](secure-by-demand-ot-procurement.md) for the wider procurement pattern this belongs in.

### Testing and change control

Treat algorithm migration as a control-system change: test in a lab or on a non-critical segment first, verify interoperability between old and new peers during the overlap period, confirm behaviour when certificates expire or validation fails, and keep a rollback that does not silently fall back to a disallowed algorithm. Schedule cutovers in maintenance windows; a failed handshake at 3 a.m. is an availability incident, and OT availability is the priority this transition must not break.

## Common mistakes

- Treating 2033 as the deadline and missing that P-256 and Ed25519 signing and key establishment are disallowed after 2027.
- Replacing symmetric encryption that NIST still accepts, while device certificates and firmware signatures stay uninventoried.
- Buying long-life equipment today with no cryptographic roadmap, creating a known non-compliance in the middle of its service life.
- Assuming legacy use permits continued operation as before; it permits verifying the past, not protecting the future.
- Waiting for a single flag day instead of hybrid and dual-signature overlap, which NIST explicitly provides for.
- Forgetting the trust anchor: a device that cannot update its root of trust cannot migrate, whatever the network does.

## Limits

- NIST dates are current policy, revised as research advances; the timelines page supersedes SP 800-131A and NIST IR 8547 and will itself be updated. Recheck before committing capital.
- NIST approval is not the same as product availability. Post-quantum support in specific controllers, OPC UA stacks and VPN products must be verified with each manufacturer; this entry makes no claim about any named product.
- National regulation and sector rules may impose earlier or different dates; verify the requirements that apply to the site.
- This entry addresses algorithm transition, not the full quantum-risk question, and makes no prediction about when a cryptanalytically relevant quantum computer will exist.

## Sources

- NIST, *Cryptographic Algorithm Transitions*, CSRC project page, last updated 2026-12-30. https://csrc.nist.gov/projects/crypto-transitions
- NIST, *Cryptographic Algorithm Transitions: full algorithm transition timelines*, including status definitions and per-algorithm tables for signatures, key establishment, hashes and message authentication. https://csrc.nist.gov/projects/crypto-transitions/timelines
- ODNI, ONCD, NSA, CISA and NIST, *USG Follow-Up Joint Statement on Post-Quantum Cryptography*, 2026-12-30, follow-up to the 2026-12-02 joint statement. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/
- IETF Internet-Draft, *Post-Quantum Cryptographic Protection Profile for OPC UA Secure Conversation* (draft-liu-iotops-pqc-uasc), a proposal with provisional identifiers; not an OPC Foundation specification. https://www.ietf.org/archive/id/draft-liu-iotops-pqc-uasc-01.txt
