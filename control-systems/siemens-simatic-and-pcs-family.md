# Siemens SIMATIC and PCS Family: Architecture, Lifecycle and Migration

- **Area:** control systems
- **Scope:** The Siemens SIMATIC controller lines and the PCS 7 and PCS neo process control systems: how they relate, where each fits, lifecycle status of legacy generations, and migration questions. Neutral engineering guidance, not a purchasing recommendation.
- **Standard or source edition:** Manufacturer documentation cited below, checked 2026-12-31. Product status changes; verify per article number before committing money.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for architecture and the S7-300 phase-out milestones; medium for long-term roadmap statements
- **Reviewer:** Kremer ICS Academy

## Summary

Siemens runs two related but distinct worlds under the SIMATIC name. The factory-automation world is built on S7 controllers engineered in TIA Portal, with PROFINET as the field network. The process world is built on PCS 7 and PCS neo, distributed control systems that share a hardware basis derived from the S7-400 lineage and ET 200 distributed I/O. Confusing these worlds is a common planning error: TIA Portal is not a DCS replacement, and PCS neo is not simply a newer version of PCS 7. The second planning fact is lifecycle: the S7-300 generation has formally entered its spare-parts phase, so any plant still expanding on it is building on a closing door.

## Key concepts

### Controller generations

- **S7-300 and ET 200M** are the legacy modular line. Siemens set the phase-out announcement (milestone PM400) for 1 October 2023 and type discontinuation (PM410) for 1 October 2025. After PM410, components are available only as spare parts or repair, in spare-part quantities; plant expansions and new investments can no longer be supplied from this line. Final discontinuation (PM490) is not planned before ten years after PM400, and Siemens explicitly does not guarantee that horizon for every assembly.
- **S7-400** is the rack-based line that historically underpins PCS 7 process control, including redundant H configurations. Its lifecycle is governed by the PCS 7 release strategy rather than by the S7-300 playbook; do not assume S7-300 dates apply to it. Verify status per article number.
- **S7-1200** is the compact line for small and medium machines, with an integrated PROFINET interface and engineering in TIA Portal.
- **S7-1500** is the current modular line: integrated PROFINET IO, additional interfaces on larger CPUs for network separation, fail-safe F variants that run standard and safety programs on one controller, and redundant R/H variants whose CPUs connect to I/O stations over a PROFINET ring. For S7-300 replacement Siemens names S7-1500 with ET 200MP in factory automation, and S7-400 with ET 200SP HA in process automation; do not read the second pairing as S7-1500 with ET 200SP HA.

### PCS 7 and PCS neo

PCS 7 is the established process DCS: engineering station with CFC and SFC chart engineering, block libraries such as the Advanced Process Library, operator stations, alarm and archive functions, and controllers from the S7-400 family with ET 200 distributed I/O. PCS 7 V9 moved the hardware basis to PROFINET down to field level with ET 200SP HA I/O.

PCS neo, introduced in 2019, is a web-based DCS: engineering and operation in a browser workbench, a central object-oriented data model, and concurrent multi-user engineering. Siemens built it on the PCS 7 V9 hardware and application architecture, so controllers and I/O come from the same family, and sells both systems side by side. Siemens describes the move from PCS 7 to PCS neo as a tool-supported switch; for planning, budgeting and testing it should still be treated as a system migration project rather than a routine version upgrade, and functional parity must be checked feature by feature for the exact versions involved rather than assumed.

### Network and engineering

PROFINET is the common field and control network across the current lines, with PROFIBUS retained on installed bases and through communication processors. Engineering splits by world: TIA Portal with STEP 7 for S7-1200 and S7-1500, SIMATIC Manager and chart tools for PCS 7, and the browser workbench for PCS neo. A plant can legitimately run all three; the cost is three engineering skill sets, three library disciplines and three upgrade trains.

### Safety integration

Fail-safe variants exist across the lines: F-CPUs in the S7 families for machine and process safety functions, and safety integration within PCS 7 and PCS neo projects (Siemens states the PCS neo integrated process safety system from version V7.0, certified to IEC 61508 and IEC 61511, with the same engineering environment for fail-safe and process applications). Integration of safety into the same engineering environment does not remove the need for an independent safety lifecycle, proof testing and separation analysis under the applicable functional-safety standard.

## Strengths

- One vendor spanning machine control to process DCS, with a shared PROFINET and ET 200 ecosystem.
- Published, milestone-based lifecycle policy; the S7-300 dates above are stated by Siemens itself, which makes spares planning concrete.
- Installed-base depth and integrator skills must be verified for the specific region and line; do not assume them from the brand.
- Redundant controller options in both the PLC world (S7-1500R/H) and the process world.

## Weaknesses and limits

- Two DCS lines and a separate PLC engineering world mean roadmap questions must be asked per line, not per brand.
- Legacy estates mix STEP 7 V5 projects, TIA Portal projects and PCS projects; source-code availability and library versions often decide migration cost more than hardware.
- Licensing and version compatibility between engineering tools, firmware and libraries require disciplined management.
- Spare-parts phase pricing and availability after PM410 are outside the plant's control.

## Migration paths

1. **S7-300 to S7-1500:** plan as a re-engineering project. Convert the program, replace ET 200M with ET 200MP or ET 200SP, and retest communications and safety functions. Audit source code first; a password-protected or upload-only program changes the project completely.
2. **PCS 7 evolution:** stay on the PCS 7 release train while hardware and operating-system support allow, modernizing operator and engineering layers and I/O in stages.
3. **PCS 7 to PCS neo:** treat as migration. Inventory which PCS 7 functions, libraries and custom blocks the plant actually uses, verify each against the target PCS neo version, and pilot on one unit before committing the site.
4. **Hybrid plants:** keep package PLCs autonomous, integrate upward over PROFINET or OPC UA with a reviewed, minimal command list.

## Questions before choosing or upgrading

- Which exact article numbers are installed, and what is each one's lifecycle milestone today?
- Do we hold readable source code, library versions and passwords for every controller?
- Which functions do we use that the target system version does not yet support?
- Who locally can engineer and support each of the three engineering worlds we would own?
- What is the spares strategy for the years between now and cutover?

## Common mistakes

- Expanding an S7-300 installation after type discontinuation because spares are still orderable.
- Assuming PCS neo is a drop-in PCS 7 upgrade and budgeting it as a version update.
- Replacing controllers while leaving the engineering-tool and library debt untouched.
- Treating a shared brand as a shared lifecycle.

## Limits and open questions

- Lifecycle dates for S7-400 components, PCS 7 versions and S7-1200 generations were not verified here per article number and are deliberately not stated. Check the Siemens Industry Support entry for each installed article.
- Capacity figures, scan performance and redundancy behaviour depend on exact CPU and firmware; verify against current datasheets.

## Sources

- Siemens Industry Support, information about the product phase-out of S7-300 / ET 200M components, entry 109809890. https://support.industry.siemens.com/cs/document/109809890/information-about-the-product-phase-out-of-s7-300-et-200m-components?lc=en-ww
- Siemens Industry Mall, SIMATIC S7-1500 product description, PROFINET interfaces, fail-safe and redundant variants. https://mall.industry.siemens.com/mall/en/oeii/Catalog/Products/10204162
- Siemens, Product News 2/2020: SIMATIC PCS neo web-based system software on the PCS 7 V9 hardware portfolio. https://assets.new.siemens.com/siemens/assets/api/uuid:9304f67b-97eb-4a6d-a6e7-21bfb8a26b85/product-news-2-2020-englisch.pdf
- Siemens Industry Support, creating and testing an FB type in TIA Portal for SIMATIC PCS neo, entry 109805470. https://support.industry.siemens.com/cs/document/109805470/creating-and-testing-an-fb-type-in-tia-portal-for-simatic-pcs-neo-?lc=en-ww
- Siemens SiePortal, SIMATIC S7-1200: compact controllers for the lower to middle performance range, integrated PROFINET IO controller interface, TIA Portal engineering. https://sieportal.siemens.com/en-us/products-services/10045647
- Siemens, SIMATIC PCS 7 Distributed Control System brochure: SIMATIC Manager as central project manager, CFC and SFC chart engineering, Advanced Process Library included as standard. http://assets.new.siemens.com/siemens/assets/api/uuid:86772cee-28bf-4aa4-9125-cab4771575a2/simatic-pcs-7-distributed-control-system.pdf
- Siemens, Safety Integrated portfolio: fail-safe functions integrated into controllers, single TIA Portal engineering environment for standard and safety programming, safety integration in SIMATIC PCS 7 and PCS neo. https://www.siemens.com/en-us/content/safety-integrated/
- Siemens SiePortal, integrated process safety system in SIMATIC PCS neo from V7.0: IEC 61508 / IEC 61511 certification, SIL 3, same engineering environment for fail-safe and process applications. https://sieportal.siemens.com/en-ww/products-services/10617602
