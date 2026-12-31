---
name: compare-control-system-families
description: Compare control system families neutrally for selection or migration, using plant fit, installed base, engineering tools, network, safety integration, lifecycle, spares, local skills and migration cost drivers. Use when choosing between DCS, PLC, SCADA or vendor families, or preparing a shortlist. Produces an evidence-based comparison, never a purchase recommendation, price estimate or winner ranking.
---

# Compare control system families

- **Area:** skills
- **Scope:** Compare control system families neutrally for selection or migration, using plant fit, installed base, engineering tools, network, safety integration, lifecycle, spares, local skills and migration cost drivers.
- **Last reviewed:** 2026-12-31
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as method; every family-specific claim must be re-verified against the manufacturer at evaluation time

## Purpose

Produce a neutral, evidence-based comparison of control system families for a specific plant, so a selection or migration decision rests on verified fit rather than brochure architecture. The output separates verified fact, plant-specific judgement and open questions, and leaves the commercial decision to the plant.

## When not to use this skill

- The request is for prices, discounts, licence quotes or a purchase recommendation. Decline that part; offer the comparison and the evidence checklist instead.
- Only one family is allowed by a corporate standard and no comparison is wanted. Use [`plan-control-system-migration`](../plan-control-system-migration/SKILL.md) to scope the move instead.
- Safety instrumented functions are being selected. That follows the functional-safety lifecycle; this skill may note the interface questions, not decide the safety platform.

## Inputs to request

Mandatory:

- Application character: continuous process, batch, discrete machinery, packaged equipment, distributed infrastructure, or hybrid; approximate I/O, loop, alarm, graphic, motion-axis and safety-function counts.
- Installed base: current families and generations, program source availability, I/O retention wishes, network state, documentation quality.
- Failure behaviour required: what must keep running when a server, network segment, controller or whole area fails; shutdown window and whether staged migration is possible.
- Candidate families to compare, and any family already excluded and why.
- Local reality: in-house skills, integrator and vendor support actually available, spares stocking, training access.

Desirable: lifecycle pain driving the decision, cybersecurity requirements, historian and enterprise integration needs, expansion plans, corporate standards that constrain the choice.

Clarifying questions to ask before scoring anything:

1. Is this a new plant, an expansion, or a migration from an installed base?
2. Which failure must the plant survive without tripping, and which may stop production?
3. Who maintains the configuration in year fifteen, with what skills?
4. What evidence would change the shortlist: a lifecycle notice, a local support gap, a failed reference visit?

Anonymize: no site name, no real tag database, no network addresses, no asset list. Work from counts, structures and sanitized descriptions.

## Workflow

1. **Classify the plant before naming families.** Use [`dcs-plc-scada-architectures-compared.md`](../../control-systems/dcs-plc-scada-architectures-compared.md) to separate control execution from the supervisory layer, and state where control must keep running during failures. A comparison that mixes those layers is invalid from the first row.
2. **Load the family entries, then verify.** Read [`comparing-control-system-families.md`](../../control-systems/comparing-control-system-families.md) for the method and the relevant family entry for each candidate. Treat every model name, generation, network claim and lifecycle state as unverified until checked against the manufacturer's official source at evaluation time. Mark anything unverified as such; never fill it from memory.
3. **Compare on fixed dimensions.** For each candidate, assess the same dimensions with the same evidence standard: fit to process character; installed base and migration gravity, including staged paths and risk if funding pauses; engineering tools and configuration governance; native control network, redundancy model and recovery behaviour; safety integration and independence from basic control; lifecycle policy converted to per-component states with named successors; spares and repair terms; local skills and support verified by named people, not assumed; cybersecurity capability per controller generation; total cost drivers excluding purchase price.
4. **Demand evidence, not adjectives.** For each dimension record the evidence type: manufacturer document, lifecycle notice, reference plant, test, interview, or claim without evidence. A claim without evidence stays visible as a gap, it does not become a score.
5. **Expose trade-offs per plant, not a ranking.** State where each candidate fits this plant well, where it fits poorly, and what would have to be true for the judgement to flip. Do not total scores into a winner; a weighted total hides the one dimension that can stop the plant.
6. **List decision inputs still missing.** Lifecycle verification per component, local support interviews, reference visits, migration sequence in writing, and any test needed to settle a failure-behaviour claim.

## Output format

```text
Comparison scope: <plant character, counts, candidates, exclusions>
Failure behaviour required: <what must keep running, per failure>
Per candidate:
  Fit to process character: <judgement + evidence>
  Installed base and migration path: <staged sequence, pause risk>
  Engineering tools and governance: <judgement + evidence>
  Network and redundancy: <model, recovery behaviour, evidence>
  Safety integration: <interface questions, independence>
  Lifecycle and spares: <per-component states, successors, verification status>
  Local skills and support: <verified names/roles or gap>
  Cost drivers (no prices): <conversion, retesting, retraining, shutdown, spares>
Trade-offs: <where each candidate fits or strains this plant, flip conditions>
Evidence gaps and unverified claims
Open questions and missing inputs
What a human engineer must verify before any selection
```

## Common failure modes this skill must catch

- Ranking families in the abstract, as if one family were best for every plant.
- Comparing a DCS, a PLC and a SCADA package as if they were the same layer.
- Accepting lifecycle, redundancy or security claims from brochures or memory instead of the manufacturer's current official source.
- Ignoring migration gravity: conversion, retesting, retraining and shutdown windows can cost more than the hardware; estimate them explicitly instead of assuming either way.
- Assuming local support exists because the vendor has an office in the country.
- Letting a weighted scorecard bury a single disqualifying weakness.
- Treating integrated safety displays as merged safety and control lifecycles.

## Worked example

Input: continuous process unit, about 2,000 I/O, ageing DCS installed base, packaged PLCs on utilities, one short shutdown per year, small in-house team, two candidate families plus staying with the incumbent generation.

Expected output summary: plant classified as hybrid before candidates are discussed; each candidate assessed on the same dimensions; incumbent scored on staged migration and retained I/O, challenger on engineering governance and local integrator depth; lifecycle states listed per component with two items marked unverified pending manufacturer notices; trade-offs stated with flip conditions, no winner declared; missing evidence listed as reference visit and written migration sequence.

## Quality checks

- [ ] Plant classified and failure behaviour stated before candidates are compared
- [ ] Same dimensions and evidence standard applied to every candidate
- [ ] Every family-specific claim verified against the manufacturer or marked unverified
- [ ] No prices, no purchase recommendation, no winner ranking
- [ ] Migration cost drivers and pause risk addressed, not only new-system features
- [ ] Local skills verified or shown as a gap
- [ ] Open questions and human verification steps listed

## Safety boundaries and escalation

- This skill supports a qualified engineer; it does not replace site procedures, hazard analysis, vendor documentation or the responsible engineer's judgment.
- Safety platform selection and safety integrity decisions escalate to the functional-safety process.
- Never invent a model, generation, lifecycle date or capability. Unverified stays labelled unverified.

## References

- [`comparing-control-system-families.md`](../../control-systems/comparing-control-system-families.md): the neutral evaluation method behind this skill
- [`dcs-plc-scada-architectures-compared.md`](../../control-systems/dcs-plc-scada-architectures-compared.md): separating control execution from supervision before comparing
- [`siemens-simatic-and-pcs-family.md`](../../control-systems/siemens-simatic-and-pcs-family.md), [`rockwell-allen-bradley-logix-family.md`](../../control-systems/rockwell-allen-bradley-logix-family.md), [`honeywell-experion-and-controledge-family.md`](../../control-systems/honeywell-experion-and-controledge-family.md), [`yokogawa-centum-and-prosafe-family.md`](../../control-systems/yokogawa-centum-and-prosafe-family.md), [`emerson-deltav-and-ovation-family.md`](../../control-systems/emerson-deltav-and-ovation-family.md), [`abb-800xa-ac500-and-freelance-family.md`](../../control-systems/abb-800xa-ac500-and-freelance-family.md), [`schneider-modicon-and-ecostruxure-family.md`](../../control-systems/schneider-modicon-and-ecostruxure-family.md), [`pc-based-control-beckhoff-and-br.md`](../../control-systems/pc-based-control-beckhoff-and-br.md): family entries, each to be re-verified against the manufacturer
- [`plan-control-system-migration/SKILL.md`](../plan-control-system-migration/SKILL.md): scoping the move once a direction is chosen
- [`build-control-investment-case/SKILL.md`](../build-control-investment-case/SKILL.md): turning cost drivers into an auditable business case
