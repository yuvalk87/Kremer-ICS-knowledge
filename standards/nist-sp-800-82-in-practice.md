# NIST SP 800-82 in Practice: OT Architecture, Overlays and the CSF Manufacturing Profile

- **Area:** standards
- **Scope:** Using NIST SP 800-82 Rev. 3 as a working guide for operational technology (OT) security architecture and control selection in industrial plants, and relating it to ISA/IEC 62443 and to the draft NIST Cybersecurity Framework (CSF) 2.0 Manufacturing Profile. It is guidance for planning and assessment, not a substitute for the documents themselves or for applicable regulation.
- **Standard or source edition:** NIST SP 800-82 Rev. 3, *Guide to Operational Technology (OT) Security*, September 2023 (final; a Rev. 4 initial public draft was announced in September 2026). NIST IR 8183 Rev. 2, *Cybersecurity Framework 2.0 Manufacturing Profile*, initial public draft, 2025 — a draft, not a final publication.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the structure and intent of SP 800-82 Rev. 3; medium for the Manufacturing Profile, which is still a draft and may change before final publication.
- **Reviewer:** Kremer ICS Academy

## Summary

SP 800-82 Rev. 3 is the free, readable handbook of OT security: it explains how OT differs from IT, how to build an OT cybersecurity programme, how to manage risk, how to architect defensible OT networks, and how to select concrete controls through an OT overlay of the NIST SP 800-53 Rev. 5 catalogue. Its practical strength is translation. It turns IT security language that corporate teams already speak — baselines, control families, framework functions — into OT terms that respect performance, reliability and safety. Used alongside ISA/IEC 62443, which supplies role-based requirements and security levels, it gives a plant both a programme narrative and testable engineering requirements. The draft CSF 2.0 Manufacturing Profile adds a sector-level roadmap for setting current and target states, but must be treated as a draft until NIST publishes it as final.

## Key concepts

### What Rev. 3 covers

The guide is organised so different readers can enter at different points:

- **OT overview:** system types (SCADA, DCS, PLC-based control, building automation, physical access, safety systems, industrial IoT), typical topologies, and the differences between OT and IT security priorities. In OT, safety and availability usually outrank confidentiality, patching windows are constrained, and device lifetimes are long.
- **Programme development:** charter, governance, roles, training, incident response and recovery planning for OT specifically, rather than a copy of the IT programme.
- **Risk management:** framing and assessing OT risk, including supply-chain risk and safety systems, aligned with the NIST Risk Management Framework.
- **Architecture:** defence in depth across security management, physical, network, hardware and software layers, with reference architectures for DCS, PLC, SCADA and IIoT environments, network segmentation and an industrial DMZ between enterprise and control networks.
- **Applying the Cybersecurity Framework:** guidance per CSF function and category, covering asset management, identity and access control, remote access, patch management, time synchronisation, monitoring, response and recovery. Note that Rev. 3 maps to CSF 1.1 categories; the CSF 2.0 alignment, including the new Govern function, arrives through the Manufacturing Profile draft and the forthcoming Rev. 4.
- **OT overlay (Appendix F):** a tailoring of SP 800-53 Rev. 5 controls into low-, moderate- and high-impact OT baselines, with OT-specific discussion per control.

### The OT overlay: baselines, not a shopping list

An overlay tailors a generic control catalogue to a specific context. The SP 800-82 overlay starts from the SP 800-53B low, moderate and high baselines and adjusts them for OT: some controls and enhancements are added because OT consequences demand them, a small number are removed, including privacy-baseline-only controls, and many controls receive OT discussion explaining how to implement them without endangering the process.

Three rules keep the overlay honest in practice:

1. **Categorise first.** The baseline follows from the impact of a compromise on safety, environment, production and quality, not from the size of the network or the budget. A small safety-related system can warrant the high baseline.
2. **Tailor with reasons.** Adding, removing or modifying a control is recorded with a rationale and a compensating measure where needed. Silent deletion is how baselines become fiction.
3. **Cite control and enhancement numbers** from the overlay appendix in specifications and assessments, not from secondary summaries, so an assessor can test exactly what was promised.

### Architecture guidance in practice

The architecture section is where SP 800-82 meets daily engineering: segment control networks from enterprise networks with a DMZ hosting shared services such as historian replicas, patch staging and remote-access jump hosts; allow only defined, monitored conduits; keep control independent of enterprise and cloud availability; and layer physical, network, host and application controls. These patterns align with the zone-and-conduit method of ISA/IEC 62443-3-2 and the system requirements of 62443-3-3, described in [`iec-62443.md`](iec-62443.md). SP 800-82 explains why the architecture looks the way it does; 62443 states what each zone and conduit must achieve.

### The CSF 2.0 Manufacturing Profile (draft)

NIST IR 8183 Rev. 2, released as an initial public draft in 2025, realigns the earlier CSF Manufacturing Profile to CSF 2.0: six functions including Govern, 22 categories and 106 subcategories, with added guidance on supply-chain risk management, platform security and technology infrastructure resilience. A profile is a roadmap tool: the organisation describes a Current Profile (where it is) and a Target Profile (where it intends to be) per subcategory, then prioritises the gaps. NIST states the profile is voluntary and risk-based, meant to enhance rather than replace existing standards and industry guidelines.

Because it is a draft, use it for planning conversations and gap analysis, but do not write it into contracts, audits or compliance claims as if it were final. Mark every reference "initial public draft" and re-check the text when the final version appears.

### SP 800-82 versus IEC 62443: who governs what

| Question | SP 800-82 Rev. 3 | ISA/IEC 62443 |
| --- | --- | --- |
| Nature | Free guidance handbook | Purchased standards series with requirements |
| Main strength | Programme, risk and architecture explanation; NIST control overlay | Role-based responsibilities, zones/conduits, security levels, testable requirements |
| Control language | SP 800-53 families, low/moderate/high baselines | Seven foundational requirements, SL-T / SL-C / SL-A |
| Typical use | Justify and structure the OT security programme; select controls where NIST governs | Specify, procure and assess systems and components; set target levels per zone |
| Certification | None | Assessment and certification schemes exist for parts of the series |

Do not map a baseline mechanically to a security level: "moderate" is not "SL2". The scales answer different questions, and any crosswalk must be justified control by control and requirement by requirement. Programme priorities that sit above both documents are covered in [`../ot-cybersecurity/ot-security-program-priorities.md`](../ot-cybersecurity/ot-security-program-priorities.md).

## Practical guidance

1. **Start with the programme and risk sections** to win governance: named owner, charter, and a risk statement in safety and production terms management recognises.
2. **Draw the architecture** using the reference models, then express the same drawing as 62443 zones and conduits so it can be specified and assessed.
3. **Categorise each system** (low, moderate, high impact) and select the overlay baseline; record tailoring decisions with rationale and compensating controls.
4. **Set SL-T per zone** through the 62443-3-2 risk assessment, and check that overlay controls and 62443-3-3 requirements do not contradict each other; where they overlap, implement once and trace to both.
5. **Use the draft Manufacturing Profile** to structure a current-versus-target discussion with plant and corporate stakeholders, clearly labelled as draft-based planning.
6. **Write procurement language precisely:** document, revision, baseline or part, and evidence expected. "Comply with NIST" and "comply with 62443" are both meaningless without those details.
7. **Revisit on change:** new remote-access paths, cloud historians, vendor connections and topology changes invalidate both the architecture drawing and the baseline tailoring until reviewed.

## Common mistakes

- **Treating SP 800-82 as a standard to certify against.** It is guidance; conformance claims belong to requirements documents such as 62443 parts or a contractually adopted control baseline.
- **Copying the moderate baseline everywhere.** Categorisation per system is the point of the overlay; one baseline for the whole plant is either wasteful or indefensible.
- **Equating baselines with security levels.** Moderate does not equal SL2, and high does not equal SL3.
- **Citing the Manufacturing Profile draft as final.** Draft text can change; contractual references must wait for, or explicitly pin, a published version.
- **Using CSF 2.0 function names against Rev. 3 mappings without noting the version gap.** Rev. 3 maps to CSF 1.1; Govern-function content comes from CSF 2.0 documents.
- **Architecture by diagram only.** A DMZ on paper with undocumented conduits — vendor modems, dual-homed servers, cloud tunnels — is not the architecture SP 800-82 describes.

## Limits and open questions

- Rev. 4 is in draft as of this review (initial public draft released 2026-09-21, comments closed 2026-11-30); when final, section structure and CSF alignment will change, and this entry must be re-reviewed.
- The Manufacturing Profile is an initial public draft (2025); subcategory guidance may be revised before final publication.
- SP 800-82 is U.S. government guidance. Sector regulation, national law and customer requirements elsewhere may impose different or additional obligations.
- Neither document replaces process hazard analysis, functional-safety standards or site procedures where safety and security controls interact.

## Sources

- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- NIST, *Cybersecurity Framework 2.0 Manufacturing Profile initial draft* (NIST IR 8183 Rev. 2, initial public draft), 2025 — draft, not final. https://csrc.nist.gov/News/2025/csf-2-0-manufacturing-profile-initial-draft
- International Society of Automation (ISA), *ISA/IEC 62443 Standards for Industrial Cybersecurity*, accessed 2026-12-31. https://www.isa.org/standards/isa-62443-series-of-standards
