---
name: build-control-investment-case
description: Build or review an auditable business case for control-system investment, upgrade or modernization, comparing alternatives including do-nothing over a defined study period, with baselined benefits, lifecycle costs, NPV/LCC/payback, sensitivity and break-even thresholds. Use when justifying a PLC, DCS, SCADA, HMI, historian, instrumentation or OT-network project, challenging a vendor ROI claim, or deciding whether to repair, phase or replace. Produces a decision summary with benefits and cost registers, economics, risks and conditions. Do not use to set the discount rate, approve a project, or replace hazard analysis, functional-safety assessment or cybersecurity risk assessment.
---

# Build a control-system investment case

- **Area:** skills
- **Scope:** Build or review an auditable business case for control-system investment, upgrade or modernization, comparing alternatives including do-nothing over a defined study period, with baselined benefits, lifecycle costs, NPV/LCC/payback, sensitivity and break-even thresholds.
- **Last reviewed:** 2026-12-26
- **Reviewer:** Yuval Kremer
- **Confidence:** medium

## Purpose

Produce a business case a plant manager and a finance reviewer can audit: defined alternatives compared over a defined study period, every benefit tied to a baseline and a measurement method, every cost priced over the lifecycle, and safety, compliance and cyber-risk duties stated openly instead of hidden inside an invented saving. The method behind this skill is the repository entry [`control-system-investment-business-case.md`](../../control-systems/control-system-investment-business-case.md); the fill-in document is [`templates/control-investment-business-case.md`](../../templates/control-investment-business-case.md). Load both before starting.

The core rule: monetize what can be measured credibly, quantify what cannot be priced credibly, and describe the rest explicitly. The stance is pro-investment and pro-evidence at the same time: good measurement is what makes a good control-system investment approvable, because it turns engineering conviction into numbers a finance reviewer can sign.

## When to use this skill

- Justifying replacement, upgrade or phased modernization of a PLC, DCS, SCADA, HMI, historian, instrumentation or industrial-network system.
- Comparing repair-only, targeted upgrade, phased and full-modernization alternatives.
- Reviewing or challenging a vendor or integrator ROI claim before it enters a budget request.
- Deciding whether deferral is genuinely cheaper once failure, spares, support and emergency-replacement exposure are priced.

## When not to use this skill

- Setting the discount rate, tax treatment or accounting policy. Finance owns those; this skill consumes them as inputs.
- Approving the project. This skill prepares the decision; accountable people take it.
- Replacing hazard analysis, functional-safety assessment (IEC 61511 lifecycle) or cybersecurity risk assessment (ISA/IEC 62443). If the project touches a safety instrumented system or changes risk reduction, escalate to those processes and use this skill only to compare compliant options and their lifecycle costs.
- Pricing a single spare part or routine like-for-like repair with no alternatives and no lifecycle change. That is procurement, not an investment case.

## Inputs to request

Mandatory. If any of these is missing, stop and ask before calculating; do not fill the gap with a generic benchmark:

- **Decision and scope:** what decision is requested, functional scope of the change, systems and areas included and excluded, study period in years.
- **Alternatives:** at least do-nothing/do-minimum plus the proposed option; targeted or phased variants where realistic. If the user supplies only one option, ask what doing nothing costs and looks like.
- **Baseline data:** for each claimed benefit, the metric, unit, source (historian tag, report, work-order query), baseline period, operating context and normalization variables. No baseline, no monetized benefit: offer bounded estimates, temporary metering or a measurement first phase instead.
- **Cost basis:** quotes or estimates with scope and validity for hardware, licences, engineering, integration, testing, cutover and recurring support. A purchase price alone is not a cost basis.
- **Finance inputs:** discount rate, currency, price basis (nominal or real), tax/inflation treatment if the site applies them, and any payback hurdle policy.

Desirable: vendor lifecycle/end-of-support notices, failure and downtime history by cause, spare coverage and lead times, support-contract terms, shutdown-window constraints, energy prices and contribution margins, known compliance or audit findings, benefit owners, and the post-project measurement plan.

Label every material input as measured, quoted, estimated, assumed or required (legal, safety, contractual or policy obligation, with source). Sensitivity analysis attacks assumed and estimated inputs first.

Anonymize before analysis: no site or company names, real tag names, network details, addresses, credentials or asset lists. Work from counts, rates, anonymized histories and rounded costs. If the user pastes identifiable plant data, ask them to anonymize it and continue with the sanitized version.

## Workflow

1. **Frame the decision.** Write one paragraph: decision requested, alternatives, study period, functional scope, and what deferral means. Decision point: if alternatives deliver different functional scope, list the difference as a benefit or shortfall row; never compare a redundant, segmented, supportable system against the price of one obsolete card.
2. **Validate the baseline.** For each benefit metric check: representative period, operating context recorded, normalization for rate/grade/season where relevant, data-quality limits stated, owner who accepts it, and the post-project measurement period and acceptance rule agreed before approval. Decision point: a benefit without a credible baseline and mechanism is demoted to quantified-not-monetized or qualitative; it does not enter NPV.
3. **Build the benefits register.** One row per benefit: category, mechanism (how the project physically changes the metric), baseline, target, measurement method, owner, start date and ramp-up, evidence quality, annual value and how it is priced. Check each category in the entry: throughput, quality/scrap, energy, availability/downtime, maintenance, safety risk, compliance, cybersecurity/resilience, obsolescence/spares, operability, data/future options. Claim a category only with a credible mechanism; "new system, therefore 5 percent efficiency" is rejected.
4. **Build the cost register.** One row per lifecycle cost with timing and basis: hardware, instruments, panels, network, servers, licences; engineering and design review; configuration, graphics, alarm rationalization, historian and interfaces; installation, loop checks, calibration; FAT, SAT, simulation, cutover and rollback preparation; shutdown and deferred production; training, procedures, spares, test equipment; then recurring support, licence renewals, patching and security operations, proof testing, calibration, refresher training, mid-life refresh of servers/workstations/network devices, decommissioning and residual value. Decision point: any cost category marked "included elsewhere" must name where; unpriced categories are listed as exclusions with an owner, not silently zero.
5. **Separate duties from savings.** Safety integrity, legal compliance and required cyber-risk reduction go in their own decision column: gap, obligation source, residual risk if deferred. Never convert harm to people into a routine ROI input unless the organization has an approved method and the decision owner accepts it. A weak payback never overrides required risk reduction; the case may compare compliant ways to achieve it.
6. **Calculate the economics.** Using the entry's formulas, compute incremental NPV of each alternative against do-minimum, LCC where alternatives deliver the same function, simple and discounted payback, and ROI only with its formula stated. Show the cash-flow table by year so a reviewer can recompute every figure. State discount rate, study period, price basis and residual-value treatment next to the results.
7. **Run sensitivity and break-even.** Vary the inputs that can change the decision: capital cost, benefit size and start date, production rate and margin, energy price, downtime frequency and value per hour, support escalation, study period, discount rate within the finance-approved range, delay and extended shutdown. Report break-even thresholds in operational units ("breaks even at 24 avoided downtime hours per year") and judge them against the baseline. Scenario labels must describe an operational story, not all-worst or vendor-brochure inputs.
8. **Check attribution and double counting.** Trace each physical improvement to exactly one primary cash flow. Extra production is valued at contribution margin, not revenue, and only if saleable. The same avoided stop is not counted at full value as throughput, maintenance, quality and energy. Downtime is valued by bottleneck status and recoverability, not maximum rate all year.
9. **Draft the recommendation with conditions.** Recommend, recommend with conditions, defer with a priced do-minimum plan, or reject. If monetized NPV is negative but the project is still recommended, state the premium in present value and name exactly what it buys. Attach conditions: evidence to collect, contract scope (FAT/SAT criteria, documentation, training, spares, support response, patch process, measurement data), and the benefit-verification date after stable operation.
10. **Run the quality checks** below before presenting. End with open questions, missing data and the human verification list.

## Output format

Produce the case in this structure (the template [`templates/control-investment-business-case.md`](../../templates/control-investment-business-case.md) is the fill-in form of the same structure):

```text
Decision summary: <decision requested, recommendation, premium if NPV negative, conditions>
Alternatives compared: <table: do-minimum / targeted / phased / full, scope differences>
Baseline: <table: metric, unit, source, period, normalization, owner, acceptance rule>
Benefits register: <table: benefit, mechanism, baseline -> target, measurement, owner,
  evidence quality, annual value, monetized / quantified / qualitative>
Cost register: <table: cost, timing, basis (quoted/estimated/assumed), amount,
  one-time / recurring / mid-life / decommissioning>
Economics: <cash-flow table by year; NPV vs do-minimum; LCC; simple and discounted
  payback; ROI with formula if used; discount rate, study period, price basis>
Sensitivity and break-even: <thresholds in operational units, scenario stories,
  credibility judgement against baseline>
Non-monetized effects and duties: <quantified metrics; safety/compliance/cyber gaps,
  obligation source, residual risk if deferred>
Risks and mitigations: <top risks with owners>
Recommendation and conditions: <decision, conditions, contract scope, verification date>
Open questions and missing data
Human verification list: <what a named engineer/finance reviewer must confirm>
```

Every number in the output traces to an input row. No orphan figures.

## Quality checks

- [ ] Do-nothing/do-minimum is priced and described, not assumed free
- [ ] Every monetized benefit has a baseline, mechanism, measurement method and owner
- [ ] Benefits start after ramp-up, not at purchase order
- [ ] Lifecycle costs complete: support, licences, patching, proof testing, refresh, decommissioning
- [ ] No double counting; margin used instead of revenue; downtime valued by bottleneck status
- [ ] Cash-flow table shown; NPV, LCC and payback recomputed from it; ROI formula stated if used
- [ ] Sensitivity covers the decision-changing inputs; break-even stated in operational units
- [ ] Safety, compliance and cyber duties separated from savings; no harm monetized as routine ROI
- [ ] Negative-NPV recommendation states the premium and what it buys
- [ ] Uncertainty labelled (measured/quoted/estimated/assumed/required); no invented statistics
- [ ] No confidential site information in the output

## Common failure modes this skill must catch

- **Vendor ROI imported as plant evidence:** reference-site savings without the reference baseline, process, prices or scope. Demand the mechanism and re-derive from this plant's baseline.
- **Missing baseline:** improvement claimed from memory after the old system is gone. Freeze metrics before vendor selection hardens the story.
- **Double counting:** one avoided stop booked as throughput, maintenance, quality and energy at full value.
- **Purchase price treated as project cost:** engineering, testing, shutdown, training, spares and documentation discovered after approval.
- **Lifecycle amnesia:** support contracts, licence renewals, patching, server refresh, proof testing and decommissioning omitted; old support bill removed, larger subscription added, net exchange never shown.
- **Ignoring obsolescence in both directions:** panic replacement of low-criticality assets that could be isolated, stocked or retired; or "it still runs" while spares, skills and recovery media disappear.
- **Downtime valued at maximum rate all year:** no allowance for bottleneck status, inventory, catch-up production or demand.
- **Safety monetized incorrectly:** invented accident savings justify the project, or required risk reduction is rejected for having no payback. Both are escalated, never averaged away.
- **Cyber risk priced from generic statistics:** precise avoided-loss figure with no site threat, exposure, consequence or control-effectiveness basis. Use site scenarios and ranges.
- **Benefits with no owner after approval:** owned by the project team during approval, by nobody during operation; verification date missing.

## Safety and confidentiality boundaries

- This skill supports a qualified engineer and a finance reviewer; it does not replace site procedures, hazard analysis, functional-safety assessment, cybersecurity risk assessment, vendor documentation or the responsible engineer's judgment.
- Never trade away required safety integrity or required risk reduction because payback is unattractive. Compare compliant options; escalate the duty itself to its own process.
- Never claim a basic process control upgrade is an independent protection layer without the required assessment.
- Defensive guidance only: price secure architecture, patching, backup, monitoring and recovery as lifecycle obligations, not optional extras to value-engineer out after approval.
- Stop and escalate when: inputs contain identifiable plant data the user will not anonymize; the case is being built to justify bypassing a safety function, interlock or security control; a required risk-reduction measure is to be deferred on payback grounds alone; or finance inputs (discount rate, hurdle) are being invented to make the answer pass.
- Mark uncertain claims clearly and leave them for human review. Do not present AI-generated figures as reviewed knowledge.

## Worked example

Fictional, anonymized numbers in thousand currency units (kCU), invented for arithmetic demonstration only; they are not benchmarks.

**Input.** A production unit's operator stations and historian run on an unsupported platform. Alternatives: (A) do-minimum, stock spares and accept support risk; (B) targeted upgrade of stations, historian and network segment; (C) full platform replacement including fieldbus, screened out because it needs a shutdown window that does not exist this cycle and its extra scope is not required by any named gap. Study period 8 years, discount rate 8 percent, real price basis, finance-supplied.

**Baseline (measured, 3-year average, normalized for operating hours).** Control-caused unplanned downtime 38 hours/year; corrective maintenance and premium spares for the obsolete platform priced from work orders; normalized energy baseline agreed with the energy owner. Benefit targets for B: downtime 38 -> 14 hours/year (24 avoided hours at an agreed bottleneck value of 2.5 kCU/hour = 60 kCU/year, production margin only); maintenance and spares saving 32 kCU/year (labour and parts, kept separate from downtime margin); energy saving 23 kCU/year from normalized consumption, tariff change excluded. Gross monetized benefit 115 kCU/year from year 1, ramp-up already reflected in the targets. Incremental recurring cost of B (support, licences, patching) 20 kCU/year, so net annual benefit 95 kCU/year. Initial incremental cost of B over A: 420 kCU (hardware and licences 260, engineering and integration 90, FAT/SAT and cutover 40, training and spares 30). Mid-life server refresh in year 5: 60 kCU. Residual value zero.

**Economics (incremental, B vs A).**

| Year | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Net cash flow (kCU) | -420 | 95 | 95 | 95 | 95 | 35 | 95 | 95 | 95 |

- Annuity factor, 8 percent, 8 years: 5.7466. Present value of net annual benefit: 95 x 5.7466 = 545.93 kCU.
- Present value of year-5 refresh: 60 / 1.08^5 = 40.83 kCU.
- NPV = -420 + 545.93 - 40.83 = **+85.10 kCU**. The investment earns its cost of capital and returns about 20 percent of the initial outlay in present-value terms on top.
- Simple payback: cumulative undiscounted cash flow is -5 kCU at end of year 5 and +90 kCU at end of year 6, so about **5.1 years**. Discounted payback falls during year 7, at about **6.4 years**, inside the 8-year study period.
- Break-even: net annual benefit must reach (420 + 40.83) / 5.7466 = **80.19 kCU/year**. The baselined 95 kCU/year clears that threshold with a margin of 14.81 kCU/year. In operational units, holding the maintenance and energy rows fixed, B breaks even at about **18.1 avoided downtime hours/year** against a target of 24, a cushion of roughly a quarter. Equivalently, initial cost could rise by about 85 kCU (20 percent) with benefits unchanged before NPV reaches zero.
- Sensitivity: gross benefits 10 percent higher (net 106.5 kCU/year) give NPV about **+151.18 kCU**; 10 percent lower (net 83.5) still give about **+19.01 kCU**. The case survives a 10 percent benefit shortfall, which is what makes it approvable rather than merely optimistic.

**Non-monetized effects and duties.** On top of the positive economics, B removes unsupported operating systems from the operator layer, makes backup-restore testable, and ends single-source spare dependency for the stations. No safety instrumented function is changed; no integrity claim is made. Deferral residual risk: rising station failure rate with repair lead time measured in weeks, carried by operations. These effects strengthen the case; they are not needed to rescue it.

**Recommendation.** Approve B. It is the rare modernization case that does not ask management to choose between engineering judgement and finance: measured downtime, maintenance and energy baselines carry it to NPV +85.10 kCU, payback inside the study period, and a break-even threshold well below the baselined benefit. Conditions protect the return rather than compensate for its absence: freeze the downtime and energy baselines with owners before order; contract FAT/SAT, documentation, training, spares and patch process in scope; verify benefits after 12 months of stable operation against the agreed acceptance rule, and report the realized NPV back to the approvers so the next investment case starts from evidence.

**Open questions.** Is the 2.5 kCU/hour downtime value still valid at current demand? Does the support quote include licence escalation after year 3? Human verification: finance confirms discount rate and price basis; operations confirms bottleneck status and downtime cause coding; OT security confirms the unsupported-asset list B actually retires.

## References

- [`control-system-investment-business-case.md`](../../control-systems/control-system-investment-business-case.md): the method entry behind this skill: alternatives, baselines, benefit and cost categories, formulas, sensitivity, non-monetized duties
- [`templates/control-investment-business-case.md`](../../templates/control-investment-business-case.md): fill-in template producing the output format above
- [`plan-control-system-migration/SKILL.md`](../plan-control-system-migration/SKILL.md): inventory, mapping, equivalence testing and cutover scope that migration costs must price
- [`iec-61511-functional-safety.md`](../../standards/iec-61511-functional-safety.md): functional-safety boundary; required integrity is not a payback variable
- [`iec-62443.md`](../../standards/iec-62443.md): IACS security lifecycle obligations to price, not value-engineer out
- Kneifel, J. and Webb, D., National Institute of Standards and Technology, "Life Cycle Costing Manual for the Federal Energy Management Program", NIST Handbook 135, 2025 edition. https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf
- U.S. Department of Energy, Advanced Manufacturing Office eGuide, "Step 4.1 Measure, monitor and analyze performance metrics". https://www1.eere.energy.gov/manufacturing/eguide/iso_step_4_1.html
- International Organization for Standardization, "ISO 50001 - Energy management". https://www.iso.org/iso-50001-energy-management.html
- International Electrotechnical Commission, "IEC 61511-1:2016", public catalogue entry. https://webstore.iec.ch/en/publication/24241
- ISA Global Cybersecurity Alliance, "Security of Industrial Automation and Control Systems: An Overview of ISA/IEC 62443 Standards", Quick Start Guide. https://isagca.org/hubfs/2023%20ISA%20Website%20Redesigns/ISAGCA/PDFs/ISAGCA%20Quick%20Start%20Guide.pdf
- Stouffer, K. et al., National Institute of Standards and Technology, "Guide to Operational Technology (OT) Security", NIST SP 800-82 Rev. 3, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- Cybersecurity and Infrastructure Security Agency and partners, "Foundations for OT Cybersecurity: Asset Inventory Guidance for Owners and Operators". https://www.cisa.gov/resources-tools/resources/foundations-ot-cybersecurity-asset-inventory-guidance-owners-and-operators
- [`comparing-control-system-families.md`](../../control-systems/comparing-control-system-families.md): lifecycle, spares and migration cost drivers behind modernization alternatives
- [`compare-control-system-families/SKILL.md`](../compare-control-system-families/SKILL.md): neutral family comparison feeding the alternatives analysis
