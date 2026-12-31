# Comparing Control System Families: How to Evaluate Without a Scorecard

- **Area:** control systems
- **Scope:** A neutral method for evaluating control system families for a plant: installed base, engineering tools, network, safety integration, lifecycle policy, spares, local skills and migration cost drivers. No ranking and no commercial recommendation.
- **Standard or source edition:** Method entry; family facts are covered in the individual family entries in this section, each verified against manufacturer sources.
- **Last reviewed:** 2026-12-31
- **Confidence:** high as method; any specific family claim must be re-verified at evaluation time
- **Reviewer:** Kremer ICS Academy

## Summary

Control system families cannot be ranked in the abstract. A family that is right for a refinery with a thirty-year DCS estate is wrong for an OEM packaging line, and the reverse is equally true. What can be compared rigorously is fit: fit to the process character, to the installed base, to the people who will maintain the system at 3 a.m. in year fifteen, and to the lifecycle obligations the plant is actually willing to fund. This entry gives the evaluation dimensions and the evidence to demand for each, so that a selection or migration decision rests on verified facts about the specific plant rather than on brochure architecture diagrams.

## Key concepts

### Start from the plant, not the catalogue

Classify the application honestly before naming families: continuous process, batch, discrete machinery, packaged equipment, geographically distributed infrastructure, or a hybrid of these. Count loops, I/O, alarms, graphics, motion axes, safety functions and integration points. State the failure behaviour required: what must keep running when a server, a network segment, a controller or a whole area fails. Families differ most in how they answer these questions, and the answers are testable.

### Installed base and migration gravity

The existing estate is usually the strongest force in the decision. Inventory controllers, I/O, networks, engineering tools, program source availability, graphics and alarm databases, and documentation quality. Migration cost is driven less by new hardware than by configuration conversion, I/O retention feasibility, network redesign, retesting, operator retraining and shutdown windows. A family with a credible staged path from the installed base can be worth more than a technically attractive family requiring a single high-risk cutover. Demand the migration sequence in writing, stage by stage, with the risk remaining at each stage if funding pauses.

### Engineering tools and configuration governance

Evaluate the engineering environment as a twenty-year asset: database integration between control, alarms, graphics and historian; library and object discipline; version control and change tracking; multi-user engineering; simulation and offline testing; and how a change is proven before download. Ask who owns consistency. In an integrated DCS the platform enforces much of it; in assembled PLC and SCADA architectures the project standards enforce it, and only for as long as discipline holds.

### Network architecture

Identify the native control network, its redundancy model and recovery behaviour, how legacy segments are bridged, and how the network is segmented and monitored. Check deterministic performance claims against the exact topology proposed, not the technology's theoretical maximum. Verify security capability per controller generation: certificate-based secure communication, signed firmware and role-based access may exist on some newer generations and generally cannot be retrofitted by configuration alone to older ones; prove it per generation, not per family.

### Safety integration

Separate three questions that marketing merges: machine safety, process safety instrumented systems, and integrated operation displays. For each safety function, identify the certified platform, its safety integrity scope, proof-test method and independence from basic process control. Integrated alarms and graphics are valuable; merged safety and control lifecycles are not acceptable. The evaluation evidence is the safety manual and certification scope for the exact modules proposed.

### Lifecycle policy and spares

Major vendors publish lifecycle states in differing forms and at different granularity; verify what each vendor actually publishes for the components proposed: per article number, per catalog number, per reference, or per system release. The evaluation must convert all of them to the same audit unit: each installed and proposed component, its current state, its announced dates, and its named successor. Then price the obligations: spares holding during transition years, last-time buys, repair and exchange terms, operating-system refresh for stations, and engineering-tool version upgrades. A lifecycle policy is only as good as the plant's funded plan to act on it.

### Local skills and support

Verify, do not assume, the local market: vendor service engineers, integrators, spare-parts stocking, training availability and reference plants in the region for the exact family and generation proposed. Interview the people who would actually answer the phone. A family with deep local skills routinely outperforms a nominally stronger family supported from another continent, especially during commissioning and the first years of operation.

### Total cost drivers

Compare life-cycle cost over a stated horizon (for example twenty years), not panel price: licences and their renewal model, engineering and conversion effort, I/O retention versus replacement, network redesign, spares during coexistence, training, upgrade staging, cybersecurity maintenance, and the cost of the next migration that this decision makes easier or harder. State assumptions explicitly and test sensitivity to shutdown-window availability, which is often the binding constraint.

## Practical guidance

1. Write the plant classification, counts and failure-behaviour requirements before inviting family proposals.
2. Audit the installed base per component with lifecycle states and source-code availability.
3. Require each candidate to present a staged migration or implementation sequence with residual risk per stage.
4. Score evidence, not claims: datasheets, safety manuals, lifecycle notices and reference-plant visits for the exact generations proposed.
5. Interview local support and integrators for each candidate family.
6. Model twenty-year cost with explicit assumptions and sensitivity to shutdown windows.
7. Decide, document the trade-offs accepted, and fund the lifecycle plan that the decision implies.

## Common mistakes

- Ranking families in the abstract and then forcing the plant to fit the winner.
- Comparing a DCS, a PLC architecture and a PC-based machine platform as if they were the same category.
- Accepting family-level lifecycle claims instead of per-component states and dates.
- Pricing hardware and licences while leaving conversion, retest and retraining unbudgeted.
- Assuming vendor brand presence equals local engineering depth for the specific line.

## Limits and open questions

- This entry deliberately contains no ranking, scoring table or recommendation. Family facts change with releases and lifecycle notices; re-verify at evaluation time against manufacturer sources.
- Commercial terms, licensing models and regional support must be obtained directly; they are not stated here.

## Sources

- Family entries in this section, each verified against manufacturer documentation: [Siemens SIMATIC and PCS](siemens-simatic-and-pcs-family.md), [Rockwell Allen-Bradley Logix](rockwell-allen-bradley-logix-family.md), [Honeywell Experion and ControlEdge](honeywell-experion-and-controledge-family.md), [Yokogawa CENTUM and ProSafe](yokogawa-centum-and-prosafe-family.md), [Emerson DeltaV and Ovation](emerson-deltav-and-ovation-family.md), [ABB 800xA, AC500 and Freelance](abb-800xa-ac500-and-freelance-family.md), [Schneider Modicon and EcoStruxure](schneider-modicon-and-ecostruxure-family.md), and [PC-based control with Beckhoff and B&R](pc-based-control-beckhoff-and-br.md).
- [DCS, PLC and SCADA architectures compared](dcs-plc-scada-architectures-compared.md): category definitions and selection criteria.
- [Controller redundancy and high availability](controller-redundancy-and-high-availability.md): failure behaviour and proof testing.
- Manufacturer documentation must be re-checked at evaluation time for the exact generations proposed; the family entries cite the official manufacturer sources used for this repository.
- Official manufacturer entry points used by the family entries include Siemens Industry Support, https://support.industry.siemens.com/cs/document/109809890/information-about-the-product-phase-out-of-s7-300-et-200m-components?lc=en-ww ; Rockwell Automation PlantPAx selection guide, https://literature.rockwellautomation.com/idc/groups/literature/documents/sg/proces-sg001_-en-p.pdf ; Yokogawa control and safety systems, https://www.yokogawa.com/solutions/products-and-services/control/control-and-safety-system/ ; ABB Freelance 2024, https://www.abb.com/global/en/areas/automation/control-systems/freelance/system/freelance-2024 ; and Beckhoff EL6090 / TwinCAT 3 startup documentation, https://infosys.beckhoff.com/content/1033/el6090/2584719371.html?id=3586332871732189461 .
