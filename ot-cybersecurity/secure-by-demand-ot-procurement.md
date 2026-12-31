# Secure by Demand: Buying OT Products That Arrive Defensible

- **Area:** OT cybersecurity
- **Scope:** Security requirements in OT product procurement: selection criteria, vendor questions, acceptance checks, bills of materials and lifecycle commitments. No product, vendor or price is recommended; this does not replace hazard analysis, regulation or contract law.
- **Standard or source edition:** CISA and international partners, *Secure by Demand: Priority Considerations for Operational Technology Owners and Operators when Selecting Digital Products* (2025); NIST SP 800-82 Rev. 3, *Guide to Operational Technology (OT) Security* (2023).
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the twelve selection elements and their intent; medium for how any individual manufacturer satisfies them, which must be evidenced per product and version.
- **Reviewer:** Kremer ICS Academy

## Summary

Threat actors often target a widely deployed OT product rather than one named organisation, because the same weakness — weak authentication, a known software flaw, thin logging, insecure defaults or a legacy protocol — repeats across many plants. When security is absent from the product, the owner pays for compensating controls for decades. Secure by Demand reverses that burden at the only moment the buyer has full leverage: before purchase. The buyer states security elements as selection criteria, asks for evidence rather than assurances, tests what can be tested at acceptance, and writes lifecycle duties into the contract. NIST SP 800-82 Rev. 3 supplies the operating context: whatever is bought must fit zones and conduits, be inventoried, be monitored, and remain maintainable without endangering safety or availability.

## Key concepts

### The twelve elements

The joint guidance lists twelve elements, explicitly not in priority order. A procurement file should address each one, even if the answer for a given product is a documented exception.

1. **Configuration management.** The product controls and tracks changes to settings and engineering logic, supports authenticated backup and restore, and can alert on or restrict insecure configuration changes.
2. **Logging in the baseline product.** Security, configuration and safety-relevant actions are logged in the standard version, in open formats, so incident response does not depend on a paid add-on.
3. **Open standards.** Secure functions and migration of configuration and logic use open, interoperable standards, so the owner can replace or add products without rebuilding everything.
4. **Ownership.** The owner can maintain, change and recover the product with full autonomy and minimal forced dependence on the manufacturer.
5. **Protection of data.** Configuration, logic and operational data are protected for integrity and confidentiality at rest and in transit, including transfers to and from vendors.
6. **Secure by default.** The product arrives hardened: no default passwords, adequate password length and complexity, current secure protocol versions, insecure legacy protocols and unneeded interfaces disabled, security features present in every version, and a way to reset to a known state.
7. **Secure communications.** Authenticated, encrypted communication with digital certificates that operators can deploy and renew without specialist cryptography knowledge, and that fail loudly — for example on expiry — without silently stopping a critical process.
8. **Secure controls.** The product resists malicious emergency, safety or diagnostic commands, protects essential functions, withstands active security scanning, and limits the blast radius of an incident.
9. **Strong authentication.** Role-based access control and phishing-resistant multifactor authentication where appropriate, with shared role passwords eliminated, especially for safety-critical equipment.
10. **Threat modeling.** The manufacturer maintains a current threat model describing how the product could be compromised and what mitigations are built in.
11. **Vulnerability management.** Products are tested so they ship without known exploitable vulnerabilities, have a defined support period with patches supplied during it, include hardware and software bills of materials at delivery, and are covered by a disclosure and timely-remediation process.
12. **Upgrade and patch tooling.** Patching and upgrading are documented, verifiable and owner-controlled, including a path to a supported operating system when the original approaches end of support.

### Evidence, not adjectives

"Secure", "hardened" and "62443-ready" are claims, not evidence. Evidence is a version-specific document, a test result, a sample log export, a bill of materials, a support-period statement, or a demonstration on the exact firmware and software version being bought. Roadmap promises belong in a separate column from delivered capability, with dates and contractual weight if the decision depends on them.

### Bills of materials

A software bill of materials (SBOM) and, where relevant, a hardware bill of materials let the owner match a new vulnerability disclosure to installed products without waiting for a vendor email. Procurement should specify format, depth (direct and transitive components), update cadence with each release, and delivery channel. An SBOM that arrives once as a PDF and never changes is an artefact, not a control.

### Lifecycle is part of the purchase

OT products live far longer than IT products, so the purchase includes support period, patch policy, spares, operating-system dependencies, certificate and licence expiry behaviour, and end-of-life notice. A product that cannot be patched, logged or authenticated will still be running in fifteen years; that future cost belongs in today's comparison.

## Practical guidance

### Questions to put to every bidder

- Which of the twelve elements does this exact version meet today, and where is the evidence for each?
- What is logged by default, in what format, where can logs be sent, and what happens when storage fills?
- How are unique credentials provisioned, how is multifactor authentication supported, and can shared accounts be removed entirely?
- Which protocols and ports are enabled out of the box, which insecure ones can be disabled, and what breaks when they are?
- How are configuration and logic backed up, signed or otherwise integrity-checked, compared against a known-good copy, and restored by our own staff?
- What threat model exists for this product, when was it last updated, and which residual risks does it state openly?
- What is the support period, the patch cadence and cost model during it, the vulnerability disclosure route, and the typical time from disclosure to fix?
- Will you deliver an SBOM and hardware bill of materials at handover and with every update, in a machine-readable format?
- How do certificates get issued, renewed and revoked, and what does the process do when one expires mid-operation?
- What happens at end of support: notice period, migration path, data and logic export in open formats?

### Turning answers into acceptance criteria

Convert the answers that matter into testable acceptance checks before signature, not after delivery. Examples: no default or shared credentials remain after commissioning; insecure protocols are disabled and a scan of the delivered configuration confirms the agreed port list; a configuration change appears in the log with user, time and before/after values; a backup taken by plant staff restores onto spare hardware; the SBOM matches the delivered software versions; remote access works only through the plant's controlled path described in [`remote-access-and-vendors.md`](remote-access-and-vendors.md). Tie payment milestones or retention to the checks that protect operations, and record every waived criterion as a risk acceptance with an owner and an expiry date.

### Scoring without buying a brochure

Score delivered capability, evidence quality and lifecycle commitment separately from functional fit, weighting elements by the product's role: authentication, secure controls and logging where a device can change the process; open standards and ownership where lock-in would trap a twenty-year asset.

### After the purchase

Feed the delivered facts into the asset inventory and architecture record (see [`ot-asset-inventory.md`](ot-asset-inventory.md)): versions, SBOM location, support end date, certificate expiry, log destination and patch owner. Re-check the twelve elements at major upgrades and at contract renewal; a product that was defensible at purchase can drift as protocols age and support thins.

## Common mistakes

- Writing security requirements after the vendor shortlist is already fixed, when leverage is gone.
- Accepting marketing statements or a different product's certification as evidence for the version being bought.
- Treating logging, authentication or patching as optional extras instead of baseline requirements.
- Buying the product and discovering the support period, SBOM or certificate behaviour afterwards.
- Waiving criteria silently instead of recording a time-limited risk acceptance.
- Specifying a brand's proprietary feature instead of the security outcome, which excludes equivalent secure products and deepens lock-in.

## Limits

- The twelve elements are selection guidance, not a certification scheme; meeting them does not by itself make an installation secure, because architecture, configuration and operations still decide the outcome.
- Some elements trade against availability and safety in specific applications; exceptions need engineering justification and compensating controls, not silent omission.
- Regulatory duties, such as those arising under the EU NIS2 Directive or product-specific law, may impose additional requirements; verify current obligations for the site and product class.
- Manufacturer roadmaps change. Anything the decision depends on should be contractual, with remedies if it slips.

## Sources

- Cybersecurity and Infrastructure Security Agency (CISA) and partners, *Secure by Demand: Priority Considerations for Operational Technology Owners and Operators when Selecting Digital Products*, 2025. https://www.cyber.gov.au/publication/secure-by-demand
- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
