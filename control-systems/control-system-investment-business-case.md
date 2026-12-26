# Building the Business Case for Control-System Investment and Modernization

- **Area:** control systems
- **Scope:** Preparing, reviewing and later verifying an investment or modernization case for instrumentation, PLC, DCS, SCADA, HMI, historian, industrial-network and related OT changes. It covers the economic method and the engineering evidence behind it. It does not set a site discount rate, approve a project, or replace hazard analysis, functional-safety assessment, cybersecurity risk assessment or finance policy.
- **Standard or source edition:** Economic method follows NIST Handbook 135, 2025 edition. Energy-baseline practice follows ISO 50001:2018 concepts and U.S. Department of Energy guidance. Safety and OT-security references are to the public scopes of IEC 61511-1:2016, ISA/IEC 62443 and NIST SP 800-82 Rev. 3; no clause-level requirement is claimed here.
- **Last reviewed:** 2026-12-26
- **Confidence:** medium
- **Reviewer:** Yuval Kremer

## Summary

A control-system business case is not a vendor return-on-investment (ROI) claim with a plant logo added. It is an auditable comparison between defined alternatives over a defined study period: what happens if the plant does nothing, repairs only, phases the work, or modernizes now. Each claimed benefit needs a baseline, a measurement method, an owner and a reason to believe the project, rather than production mix or another change, caused the improvement. Each cost needs the full lifecycle, not only hardware and licences.

The practical rule is simple: monetize what can be measured credibly, quantify what cannot be priced credibly, and describe the rest explicitly. Safety, regulatory and cyber-risk duties may justify action even when the monetized case is weak, but that decision should be visible rather than hidden inside an invented saving.

Use the companion fill-in template: [`templates/control-investment-business-case.md`](../templates/control-investment-business-case.md).

## Key concepts

### Compare alternatives, including doing nothing

"Do nothing" is rarely cost-free. It can include rising failure rates, scarce spares, unsupported software, manual workarounds, compensating security controls, overtime, quality losses and a later emergency replacement under worse conditions. It can also be the right answer when the process will close, move or change soon.

Define at least these alternatives when they are realistic:

1. **Do minimum:** repair, stock critical spares, add compensating controls, accept stated residual risk.
2. **Targeted upgrade:** replace the limiting subsystem, instruments, network segment or application.
3. **Phased modernization:** sequence work by risk and shutdown windows, with temporary interfaces priced.
4. **Full modernization:** replace the platform and associated lifecycle obligations.

All alternatives must deliver a stated functional scope, or the difference in scope must be listed as a benefit or shortfall. Comparing a new redundant, segmented, supportable system with the purchase price of one obsolete card is not a comparison.

### Baseline before benefits

A baseline is the measured starting point under representative operating conditions, with the variables that move the result recorded. Production rate, product grade, feed quality, ambient conditions, operating hours, planned shutdowns and staffing can all change a metric without any control improvement.

For energy, ISO 50001 uses energy baselines and energy performance indicators (EnPIs) to track improvement; U.S. Department of Energy guidance likewise calls for data before and after a change, representative operating conditions, and consistency or normalization for factors such as production and operating hours. Apply the same discipline to throughput, scrap, downtime and maintenance.

A usable baseline record states:

- metric and engineering unit;
- source system and tag, report or work-order query;
- baseline period and why it is representative;
- operating context and normalization variables;
- data-quality limits, missing periods and manual adjustments;
- owner who accepts the baseline;
- post-project measurement period and acceptance rule, agreed before approval.

If no baseline exists, say so. Use a bounded estimate, install temporary metering, mine historian and maintenance records, or stage the project so the first phase creates the measurement. Do not present an unmeasured benefit as verified.

### Separate facts, estimates and judgement

Label every material input:

- **Measured:** plant data with period and source.
- **Quoted:** supplier or contractor price with scope and validity.
- **Estimated:** engineering calculation with assumptions.
- **Assumed:** judgement where data are absent.
- **Required:** legal, safety, contractual or policy obligation, with its source.

This separation matters because a precise spreadsheet can hide weak inputs. Sensitivity analysis should attack the assumed and estimated inputs first.

## Benefit categories and how to measure them

Claim a benefit only when the project has a credible mechanism to change the metric. "New system, therefore 5 percent efficiency" is not a mechanism. "Reduced loop variability allows the setpoint to move closer to the quality limit, verified by PV standard deviation and laboratory results" is.

| Benefit category | Baseline and measurement | Monetization cautions |
| --- | --- | --- |
| Throughput and capacity | Saleable production per operating hour by grade; bottleneck utilization; rate-limiting alarms, interlocks and manual interventions; contribution margin per additional unit | Extra tonnes have value only if they can be sold or avoid another cost. Use contribution margin, not revenue. Do not also count the same gain as downtime reduction unless the hours and rate effects are separated. |
| Quality, scrap and rework | First-pass yield, off-spec quantity, rework hours, laboratory variance, giveaway above specification, customer claims where traceable | Value avoided scrap at variable cost or lost contribution, consistently. A quality improvement that enables higher throughput must not be counted twice at full value in both rows. |
| Energy and utilities | Energy per saleable unit and absolute energy, normalized for rate, grade, weather or other relevant variables; steam, fuel, electricity, compressed air, water and cooling as applicable | Separate price change from consumption change. A lower tariff is not a control benefit. State whether demand charges, carbon costs or utility penalties are included. |
| Availability and downtime | Unplanned stops by cause, mean time to restore, lost production hours, restart scrap and energy, overtime and expediting caused by control failures | Downtime value depends on whether the unit is the bottleneck and whether production can be recovered later. Do not value every stopped hour at full margin by default. |
| Maintenance and support | Corrective work orders, repeat failures, technician hours, contractor call-outs, spare-part consumption and premium freight, test and calibration effort | Predictive diagnostics create value only if alarms are rationalized, spares and procedures exist, and someone acts. Count new support contracts and licence renewals on the cost side. |
| Safety risk | Hazard and risk assessment findings, safety instrumented function demand and proof-test results, bypass hours, nuisance trips, operator interventions in hazardous tasks | Do not convert harm to people into a routine ROI input unless the organization has an approved method and the decision owner accepts it. Present risk reduction, required integrity and residual risk separately. See the functional-safety entry: [`standards/iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md). |
| Compliance and auditability | Findings closed, manual records eliminated, calibration and change-record completeness, time to produce evidence, avoided penalties only where a real obligation and exposure exist | "Compliance" is not a generic cash benefit. Name the regulation, permit, customer requirement or internal standard, the gap, and the consequence of not closing it. |
| Cybersecurity and resilience | Asset inventory completeness, unsupported operating systems removed, segmentation achieved, patch and backup-restore test results, recovery time in exercises, exposure removed | Avoid claiming a precise avoided-breach saving from a generic incident statistic. CISA guidance supports comparing potential downtime or degraded-service cost with replacement or compensating-control cost for vulnerable legacy systems; use site scenarios and ranges. See [`ot-cybersecurity/backup-restore-recovery.md`](../ot-cybersecurity/backup-restore-recovery.md). |
| Obsolescence and spares | Vendor lifecycle notices, failure history, spare coverage in years, repair lead time, single-source dependencies, cost and risk of emergency migration | A spare on the shelf is not lifecycle support. Include shelf-life, firmware compatibility, testability and the skill needed to replace and recommission the part. |
| Operability and human factors | Alarm rate and standing alarms, time in manual, operator interventions, start-up time, procedure deviations, training time to competence | Faster operation is valuable only when it changes production, staffing, risk or quality. Alarm reduction alone is an intermediate metric. See [`hmi-scada/alarm-management.md`](../hmi-scada/alarm-management.md). |
| Data and future options | Historian completeness, time synchronization, tag quality, reporting effort, interfaces available for optimization or energy management | Treat future analytics as an option, not a guaranteed saving, unless the use case, owner, data and operating change are funded. |

### Attribution

A post-project improvement is not automatically caused by the project. Pre-agree how attribution will be judged:

- compare like grades, rates and seasons, or normalize explicitly;
- keep a log of concurrent process, staffing, raw-material and maintenance changes;
- use control loops, lines or periods not changed by the project where practical;
- report a range and confidence, not only a point value;
- review benefits at a stated date, commonly after stable operation rather than immediately after start-up.

Loop-performance work needs the same discipline: baseline variability, mode and valve movement before the change, then the same metrics under comparable conditions. See [`loop-performance-and-common-mistakes.md`](loop-performance-and-common-mistakes.md).

## Cost categories: price the lifecycle

Total cost of ownership (TCO) and life-cycle cost (LCC) are used inconsistently in industry. In this entry, LCC means the present value of owning, operating, maintaining, replacing and disposing of an alternative over the study period, less residual value. State the definition in every project document.

Include, where applicable:

### One-time and project costs

- hardware, instruments, panels, network equipment, servers, workstations and licences;
- engineering, design review, hazard review, cybersecurity design and documentation;
- software configuration, graphics, alarm rationalization, historian and interface work;
- installation, cabling, marshalling, loop checks and calibration;
- factory acceptance test (FAT), site acceptance test (SAT), simulation, cutover and rollback preparation;
- planned shutdown time, lost or deferred production, temporary operation and bypass management;
- training, procedures, spares, test equipment and initial support;
- project management, permits, inspection and contingency tied to named risks.

### Recurring and future costs

- support contracts, licence renewals, subscriptions and patch or upgrade services;
- preventive and corrective maintenance, proof testing, calibration and audits;
- energy and cooling for the control infrastructure itself;
- backup, monitoring, account administration and security operations;
- refresher training and competence retention;
- mid-life replacement of servers, workstations, network devices, batteries and other shorter-lived parts;
- future migration, decommissioning, data retention, disposal and residual value.

A modernization that removes an old support bill but adds a larger subscription, a new monitoring service and a five-year server refresh may still be right. It is not cheaper by assertion; show the exchange.

## Economic measures and formulas

Use the organization's finance rules for discount rate, tax, inflation, currency and study period. The engineer owns the technical cash flows and evidence; finance owns the cost of capital. Do not invent a discount rate to make the answer pass.

Let:

- `B_t` = monetized benefits in year `t`;
- `C_t` = all project and lifecycle costs in year `t`, including the initial investment at `t = 0`;
- `r` = discount rate per year;
- `N` = final year of the study period.

### Net present value

```text
NPV = sum from t=0 to N of (B_t - C_t) / (1 + r)^t
```

A positive NPV means the monetized benefits exceed monetized costs in present-value terms under the stated assumptions. It does not prove the benefits will occur, and it excludes non-monetized effects unless they were priced.

### Life-cycle cost

```text
LCC = sum from t=0 to N of C_t / (1 + r)^t
```

where `C_t` is net cost in year `t`, with residual or salvage value entered as a negative cost in the year received. NIST Handbook 135 expresses the same idea and expands it into investment, replacement, residual value, energy, water, operation, maintenance, repair and other cost terms. For alternatives delivering the same function, lower LCC is economically preferred, subject to risk and non-monetized differences.

### Simple and discounted payback

For level annual net saving `S` and initial investment `I_0`:

```text
Simple payback (years) = I_0 / S
```

Discounted payback is the earliest time at which cumulative discounted net cash flow becomes non-negative:

```text
smallest T such that sum from t=0 to T of (B_t - C_t) / (1 + r)^t >= 0
```

Payback answers "how fast does the money come back?" It ignores value after the payback point, can favour short-lived alternatives, and simple payback ignores the time value of money. NIST Handbook 135 treats payback as a supplementary measure, not a substitute for life-cycle analysis. Use it as a liquidity or risk screen when policy requires it, alongside NPV or LCC.

### Return on investment

ROI is ambiguous unless the numerator, denominator and period are defined. If used, state the formula. One transparent form over the study period is:

```text
ROI = NPV / present value of investment costs
```

That is not interchangeable with undiscounted annual saving divided by purchase price. Prefer NPV, LCC difference and payback with definitions over an unexplained ROI percentage.

### Worked arithmetic check

Illustrative numbers only, not a benchmark: initial cost 100, net saving 30 per year for five years, discount rate 10 percent, no residual value.

- Simple payback: `100 / 30 = 3.33 years`.
- Present value of savings: `30 x [1 - 1.10^-5] / 0.10 = 113.72`.
- NPV: `113.72 - 100 = 13.72`.
- Discounted payback occurs during year 5, because cumulative discounted savings after year 4 are about 95.10 and after year 5 about 113.72.

The example shows why the measures differ. It says nothing about whether a real plant will save 30 per year.

## Sensitivity and "what must be true" analysis

A single NPV built from uncertain inputs is a scenario, not a fact. Vary the inputs that can change the decision, one at a time and in coherent scenarios:

- capital cost and contingency;
- benefit size and start date;
- production rate, margin and energy price;
- downtime frequency and value per hour;
- support and licence escalation;
- study period and residual value;
- discount rate, within the range finance allows;
- delay, extended shutdown and phased-interface cost.

Report break-even values in engineering language:

- "The project breaks even if avoided unplanned downtime is at least X hours per year at the agreed value per hour."
- "Energy saving must be at least Y percent of normalized baseline consumption."
- "Capital cost can rise by Z percent before NPV reaches zero, with other inputs unchanged."

Then ask whether those thresholds are credible against the baseline. This is usually more useful to decision makers than a false-precision NPV.

Scenario labels must mean something. A downside case is not every input at its worst imaginable value, and an upside case is not a vendor brochure. State the operational story behind each scenario: late delivery, lower production, benefit ramp-up, support escalation, or a second shutdown.

## Non-monetized benefits and duties

NIST Handbook 135 recognizes difficult-to-value and non-monetary benefits and costs: quantify them with a non-monetary metric where possible, describe them where no metric fits, and include significant effects in the investment decision and documentation.

Use three columns in the decision summary:

1. **Monetized:** included in NPV or LCC, with evidence quality.
2. **Quantified, not monetized:** for example bypass hours removed, unsupported assets retired, recovery time demonstrated, alarm load reduced, proof-test overdue count closed.
3. **Qualitative or duty-based:** safety integrity, legal compliance, insurability, customer requirement, strategic capability, workforce sustainability.

If a project has negative monetized NPV but is still recommended, state the premium being paid and what it buys: "The monetized shortfall is X in present value. The recommendation rests on closing these named safety and supportability gaps." That is an honest decision. Inflating energy or downtime savings until NPV turns positive is not.

Safety needs special care. IEC 61511-1:2016 gives requirements for specification, design, installation, operation and maintenance of a safety instrumented system (SIS) so it can be entrusted to achieve or maintain a safe state. A business case may compare compliant ways to achieve the required risk reduction and their lifecycle costs. It must not trade away required integrity because payback is unattractive, and it must not claim that a basic process control upgrade is an independent protection layer without the required assessment.

The same boundary applies to cybersecurity. ISA/IEC 62443 addresses IACS security through the lifecycle, and NIST SP 800-82 Rev. 3 frames OT security around performance, reliability and safety requirements. A modernization case should price secure architecture, patching, backup, monitoring and recovery as lifecycle obligations, not as optional extras to be value-engineered out after approval.

## Practical guidance

1. **Write the decision first.** One paragraph: decision requested, alternatives, study period, functional scope and what happens if deferred.
2. **Freeze the baseline.** Agree metrics, periods, normalization and owners before vendor selection hardens the story.
3. **Build a benefits register.** One row per benefit with mechanism, baseline, target, measurement, owner, start date and evidence quality.
4. **Build a cost register.** One row per lifecycle cost with timing, owner, quote or estimate basis and escalation.
5. **Check double counting.** Trace each physical improvement to one primary cash flow. Secondary effects need separate evidence.
6. **Run NPV or LCC, payback and sensitivity.** Show break-even thresholds in operational units.
7. **Separate duties from savings.** Safety, compliance and cyber-risk gaps get their own decision column.
8. **Price deferral honestly.** Include failure, support, spares and emergency-work exposure, but do not assume a catastrophe every year.
9. **Contract for evidence.** FAT/SAT criteria, performance tests, documentation, training, spares, support response, patch process and benefit-measurement data belong in scope, not in hope.
10. **Verify after start-up.** Compare actual cost, schedule and benefits with the case; publish variances and update the next estimate. A business case that is never checked teaches the organization to exaggerate.

Migration scope and cutover risk should be planned with the migration skill and entry material rather than priced as a generic contingency. See [`skills/plan-control-system-migration/SKILL.md`](../skills/plan-control-system-migration/SKILL.md) and [`standards/iec-62443.md`](../standards/iec-62443.md).

## Common mistakes

- **Vendor ROI imported as plant evidence:** reference-site savings without the reference baseline, process, prices or scope.
- **No baseline:** improvement claimed from memory after the old system is gone.
- **Revenue instead of margin:** extra production valued as if feed, energy, packaging and logistics were free.
- **Double counting:** the same avoided stop counted as throughput, maintenance saving, quality saving and energy saving at full value.
- **Downtime valued at maximum rate all year:** no allowance for bottleneck status, inventory, catch-up production or demand.
- **Purchase price treated as project cost:** engineering, testing, shutdown, training, spares and documentation discovered later.
- **Lifecycle amnesia:** licences, support, patching, server refresh, proof testing and decommissioning omitted.
- **Safety monetized incorrectly:** invented accident savings used to justify a project, or required risk reduction rejected because it has no payback.
- **Cyber risk priced from generic statistics:** a precise avoided-loss figure with no site threat, exposure, consequence or control-effectiveness basis.
- **Obsolescence panic:** every old asset replaced at once, including low-criticality systems that could be isolated, stocked or retired.
- **Obsolescence denial:** "it still runs" used as the whole lifecycle plan while spares, skills and recovery media disappear.
- **Benefits start at purchase order:** ramp-up, learning curve, alarm tuning, loop tuning and operating-procedure changes ignored.
- **No owner after approval:** benefits belong to the project team during approval and to nobody during operation.

## Field experience

Field experience, not a standard requirement: the most persuasive modernization cases usually combine one measurable operational loss, one lifecycle fact that cannot be argued with, and one risk the plant already feels. Examples of the pattern are repeated control-caused stops with work-order evidence, a vendor end-of-support notice for a critical platform, and operators keeping key loops in manual because they do not trust the system. A long list of small speculative benefits is weaker than three evidenced ones.

A second field pattern: the estimate grows after approval when interfaces, documentation, training and cutover rehearsal were treated as minor. Pricing those items early does not make the project expensive; it makes the approval honest.

## Limits and open questions

- This entry does not provide industry-average ROI, downtime cost, energy-saving percentage or modernization cost. Those values are site-specific and are frequently misused when copied.
- Tax, depreciation, financing, carbon pricing and accounting treatment vary by jurisdiction and company policy. Finance must confirm them.
- Expected-value calculations for rare safety or cyber events are sensitive to probability estimates that may not be knowable. Scenario and break-even presentation is usually more defensible than a single expected saving.
- Benefits from advanced control, analytics and artificial intelligence depend on process capability, data quality, operating discipline and sustained ownership. This entry requires a mechanism and measurement plan; it does not validate any specific technology claim.
- Open question for reviewers: should the repository add a separate worked example with anonymized plant data, or keep this entry method-only and rely on the template?

## Sources

- Kneifel, J. and Webb, D., National Institute of Standards and Technology, "Life Cycle Costing Manual for the Federal Energy Management Program", NIST Handbook 135, 2025 edition, August 2025. https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf
- U.S. Department of Energy, Advanced Manufacturing Office eGuide, "Step 4.1 Measure, monitor and analyze performance metrics", accessed 2026-12-26. https://www1.eere.energy.gov/manufacturing/eguide/iso_step_4_1.html
- International Organization for Standardization, "ISO 50001 - Energy management", accessed 2026-12-26. https://www.iso.org/iso-50001-energy-management.html
- International Electrotechnical Commission, "IEC 61511-1:2016", public catalogue entry, accessed 2026-12-26. https://webstore.iec.ch/en/publication/24241
- ISA Global Cybersecurity Alliance, "Security of Industrial Automation and Control Systems: An Overview of ISA/IEC 62443 Standards", Quick Start Guide, accessed 2026-12-26. https://isagca.org/hubfs/2023%20ISA%20Website%20Redesigns/ISAGCA/PDFs/ISAGCA%20Quick%20Start%20Guide.pdf
- Stouffer, K. et al., National Institute of Standards and Technology, "Guide to Operational Technology (OT) Security", NIST SP 800-82 Rev. 3, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- Cybersecurity and Infrastructure Security Agency and partners, "Foundations for OT Cybersecurity: Asset Inventory Guidance for Owners and Operators", accessed 2026-12-26. https://www.cisa.gov/resources-tools/resources/foundations-ot-cybersecurity-asset-inventory-guidance-owners-and-operators
