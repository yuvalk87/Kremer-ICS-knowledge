# Control-System Investment Business Case Template

- **Area:** control systems
- **Scope:** Fill-in template for one control-system investment or modernization decision, covering alternatives, lifecycle cost, risk, deferral cost and post-project verification; financial assumptions must come from site policy and evidence.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium; decision structure is established practice, while costs, benefits, discount rate and risk values are project-specific inputs.
- **Reviewer:** Kremer ICS Academy

Copy this template for one decision. Replace every placeholder. Delete rows that do not apply, and write "not applicable" with a reason where a reviewer would otherwise expect an entry.

Method reference: [`control-systems/control-system-investment-business-case.md`](../control-systems/control-system-investment-business-case.md).

## 1. Decision summary

| Field | Entry |
| --- | --- |
| Project or decision name | `<name>` |
| Plant, unit and system boundary | `<boundary; include excluded systems>` |
| Decision requested | `<approve / defer / select alternative / fund study>` |
| Decision owner and date | `<name or role; YYYY-MM-DD>` |
| Alternatives compared | `<do minimum / targeted upgrade / phased / full modernization>` |
| Recommended alternative | `<alternative>` |
| Study period | `<start year to end year; justify>` |
| Currency, price basis and inflation treatment | `<currency; nominal or real; escalation rules>` |
| Discount rate and source | `<rate; finance policy or named source>` |
| Monetized result | `<NPV or LCC difference; payback>` |
| Main non-monetized reasons | `<safety, compliance, supportability, resilience, capability>` |
| Cost of deferring one year | `<evidence-based estimate and risk change>` |
| Benefit verification date and owner | `<date after stable operation; owner>` |

One-paragraph recommendation:

> `<State the decision, the strongest measured benefit, the lifecycle cost, the main risk of acting, the main risk of deferring, and what evidence would change the recommendation.>`

## 2. Scope and alternatives

| Alternative | Functional scope delivered | Scope gaps or residual risk | Shutdown or cutover need | Lifecycle support position |
| --- | --- | --- | --- | --- |
| Do minimum | `<scope>` | `<gaps>` | `<need>` | `<support, spares, skills>` |
| Targeted upgrade | `<scope>` | `<gaps>` | `<need>` | `<support, spares, skills>` |
| Phased modernization | `<scope and sequence>` | `<temporary interfaces and gaps>` | `<need>` | `<support, spares, skills>` |
| Full modernization | `<scope>` | `<gaps>` | `<need>` | `<support, spares, skills>` |

Scope checks:

- [ ] Instruments, final elements, marshalling and field wiring are explicitly in or out.
- [ ] PLC, DCS, SIS, SCADA, HMI, historian, network and engineering stations are explicitly in or out.
- [ ] Alarm rationalization, graphics, reports and interfaces are explicitly in or out.
- [ ] Cybersecurity architecture, accounts, patching, backup and recovery testing are explicitly in or out.
- [ ] FAT, SAT, simulation, cutover, rollback and temporary operation are explicitly in or out.
- [ ] Training, procedures, documentation, spares and support are explicitly in or out.
- [ ] Decommissioning, data retention and disposal are explicitly in or out.

## 3. Baseline table

Agree the baseline before approval. Record concurrent changes during the baseline and verification periods.

| Metric | Unit | Baseline value | Baseline period | Source tag, report or query | Operating context and normalization | Data-quality limits | Owner |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| Saleable throughput | `<unit/hour by grade>` | `<value>` | `<period>` | `<source>` | `<rate, grade, demand>` | `<limits>` | `<owner>` |
| First-pass yield / scrap / rework | `<percent or unit>` | `<value>` | `<period>` | `<source>` | `<grade, feed, specification>` | `<limits>` | `<owner>` |
| Energy per saleable unit | `<energy/unit>` | `<value>` | `<period>` | `<source>` | `<rate, grade, weather>` | `<limits>` | `<owner>` |
| Unplanned downtime by cause | `<hours and events>` | `<value>` | `<period>` | `<source>` | `<bottleneck status>` | `<limits>` | `<owner>` |
| Corrective maintenance | `<hours, work orders, cost>` | `<value>` | `<period>` | `<source>` | `<asset boundary>` | `<limits>` | `<owner>` |
| Loop or system health | `<manual time, variability, alarm rate>` | `<value>` | `<period>` | `<source>` | `<operating mode>` | `<limits>` | `<owner>` |
| Safety indicators | `<demands, bypass hours, overdue tests>` | `<value>` | `<period>` | `<source>` | `<hazard scenario>` | `<limits>` | `<owner>` |
| Cyber and recovery indicators | `<unsupported assets, restore-test time>` | `<value>` | `<period>` | `<source>` | `<zone or system>` | `<limits>` | `<owner>` |
| Obsolescence exposure | `<spares coverage, lead time>` | `<value>` | `<period>` | `<source>` | `<criticality>` | `<limits>` | `<owner>` |

Baseline acceptance:

| Role | Name | Date | Accepted, accepted with limits, or rejected |
| --- | --- | --- | --- |
| Operations | `<name>` | `<date>` | `<decision>` |
| Maintenance or reliability | `<name>` | `<date>` | `<decision>` |
| Process or quality | `<name>` | `<date>` | `<decision>` |
| Finance | `<name>` | `<date>` | `<decision>` |
| Safety, where applicable | `<name>` | `<date>` | `<decision>` |
| OT cybersecurity, where applicable | `<name>` | `<date>` | `<decision>` |

## 4. Benefits register

One row per benefit. Trace each physical improvement to one primary cash flow. Mark evidence quality as measured, quoted, estimated, assumed or required.

| ID | Benefit and mechanism | Baseline | Target and start date | Annual value and calculation | Evidence quality | Measurement and attribution method | Owner |
| --- | --- | ---: | --- | ---: | --- | --- | --- |
| B1 | `<throughput: mechanism>` | `<value>` | `<target; date>` | `<margin x saleable units>` | `<quality>` | `<method>` | `<owner>` |
| B2 | `<quality, scrap or rework: mechanism>` | `<value>` | `<target; date>` | `<calculation>` | `<quality>` | `<method>` | `<owner>` |
| B3 | `<energy or utilities: mechanism>` | `<value>` | `<target; date>` | `<normalized saving x price>` | `<quality>` | `<method>` | `<owner>` |
| B4 | `<availability: mechanism>` | `<value>` | `<target; date>` | `<avoided hours x agreed value/hour>` | `<quality>` | `<method>` | `<owner>` |
| B5 | `<maintenance: mechanism>` | `<value>` | `<target; date>` | `<hours, parts and contractor calculation>` | `<quality>` | `<method>` | `<owner>` |
| B6 | `<other monetized benefit: mechanism>` | `<value>` | `<target; date>` | `<calculation>` | `<quality>` | `<method>` | `<owner>` |

Double-counting check:

- [ ] Throughput gain is valued at contribution margin, not revenue.
- [ ] Extra production is saleable or avoids a named cost.
- [ ] Downtime, throughput, quality and energy effects from the same event are separated.
- [ ] Energy price changes are separated from consumption changes.
- [ ] Labour saving states whether hours are removed, redeployed or only made easier.
- [ ] Future analytics or optimization benefits have a funded use case and owner, or are listed as options only.

## 5. Non-monetized and duty-based effects

| Effect | Metric or requirement | Current position | Position after project | Source or assessment | Decision weight |
| --- | --- | --- | --- | --- | --- |
| Safety risk reduction | `<hazard scenario, integrity, bypass hours, overdue tests>` | `<current>` | `<after>` | `<assessment>` | `<required / material / minor>` |
| Regulatory or permit compliance | `<obligation and gap>` | `<current>` | `<after>` | `<source>` | `<required / material / minor>` |
| Cybersecurity and resilience | `<unsupported assets, segmentation, restore time>` | `<current>` | `<after>` | `<assessment or test>` | `<required / material / minor>` |
| Supportability | `<vendor status, spares years, skills>` | `<current>` | `<after>` | `<notice or inventory>` | `<required / material / minor>` |
| Operability | `<alarm load, manual time, start-up time>` | `<current>` | `<after>` | `<baseline>` | `<required / material / minor>` |
| Workforce sustainability | `<training time, scarce skills, call-outs>` | `<current>` | `<after>` | `<record>` | `<required / material / minor>` |

If monetized NPV is negative and the project is still recommended, complete this sentence:

> The monetized shortfall is `<amount>` in present value. The recommendation rests on `<named safety, compliance, supportability or resilience outcomes>`, which are not included in NPV because `<reason>`.

## 6. Cost register

Record timing by year. Separate quoted prices from estimates and contingency.

| ID | Cost item | One-time or recurring | Year or years | Amount | Basis: quote, estimate or assumption | Escalation | Owner |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| C1 | Hardware and instruments | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C2 | Licences and subscriptions | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C3 | Engineering and design review | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C4 | Configuration, graphics, alarms and interfaces | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C5 | Installation and loop checks | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C6 | FAT, SAT, simulation and cutover | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C7 | Shutdown, temporary operation and lost contribution | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C8 | Training, procedures and documentation | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C9 | Initial spares and test equipment | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C10 | Support, patching, monitoring and audits | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C11 | Maintenance, calibration and proof testing | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C12 | Mid-life refresh and replacements | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C13 | Decommissioning and disposal, less residual value | `<type>` | `<years>` | `<amount>` | `<basis>` | `<rate>` | `<owner>` |
| C14 | Contingency for named risks | `<type>` | `<years>` | `<amount>` | `<risk list>` | `<rate>` | `<owner>` |

Cost completeness check:

- [ ] Internal engineering and operations time is included or explicitly excluded by policy.
- [ ] Shutdown and cutover production effects are included.
- [ ] Licence renewal, support escalation and subscription terms are included.
- [ ] Shorter-lived IT and network components are refreshed inside the study period.
- [ ] Proof testing, calibration, patching, backup and recovery testing are included.
- [ ] Training refresh and competence retention are included.
- [ ] Residual value and disposal cost are both considered.

## 7. Economic calculation

Define every symbol used.

```text
NPV = sum from t=0 to N of (B_t - C_t) / (1 + r)^t
LCC = sum from t=0 to N of C_t / (1 + r)^t
Simple payback = initial investment / level annual net saving
Discounted payback = earliest T with cumulative discounted net cash flow >= 0
```

| Year | Benefits `B_t` | Costs `C_t` | Net cash flow | Discount factor | Present value | Cumulative present value |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | `<value>` | `<value>` | `<value>` | `1.000` | `<value>` | `<value>` |
| 1 | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` |
| 2 | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` |
| `<...>` | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` |
| `<N>` | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` | `<value>` |

Results by alternative:

| Alternative | NPV | LCC | Simple payback | Discounted payback | Main non-monetized difference |
| --- | ---: | ---: | ---: | ---: | --- |
| Do minimum | `<value>` | `<value>` | `<value or n/a>` | `<value or n/a>` | `<difference>` |
| Targeted upgrade | `<value>` | `<value>` | `<value or n/a>` | `<value or n/a>` | `<difference>` |
| Phased modernization | `<value>` | `<value>` | `<value or n/a>` | `<value or n/a>` | `<difference>` |
| Full modernization | `<value>` | `<value>` | `<value or n/a>` | `<value or n/a>` | `<difference>` |

If ROI is reported, write its formula here: `<formula, numerator, denominator and period>`.

## 8. Assumptions and sensitivity

| Assumption | Base value | Source or basis | Plausible range | Effect if wrong | Owner |
| --- | ---: | --- | --- | --- | --- |
| Capital cost | `<value>` | `<basis>` | `<range>` | `<effect>` | `<owner>` |
| Benefit start date and ramp-up | `<value>` | `<basis>` | `<range>` | `<effect>` | `<owner>` |
| Production rate and margin | `<value>` | `<basis>` | `<range>` | `<effect>` | `<owner>` |
| Energy price | `<value>` | `<basis>` | `<range>` | `<effect>` | `<owner>` |
| Downtime frequency and value per hour | `<value>` | `<basis>` | `<range>` | `<effect>` | `<owner>` |
| Support and licence escalation | `<value>` | `<basis>` | `<range>` | `<effect>` | `<owner>` |
| Study period and residual value | `<value>` | `<basis>` | `<range>` | `<effect>` | `<owner>` |
| Discount rate | `<value>` | `<finance source>` | `<allowed range>` | `<effect>` | `<owner>` |

Sensitivity table:

| Scenario | Operational story | Changed inputs | NPV | Payback | Decision still holds? |
| --- | --- | --- | ---: | ---: | --- |
| Downside | `<story>` | `<inputs>` | `<value>` | `<value>` | `<yes/no and why>` |
| Base | `<story>` | `<inputs>` | `<value>` | `<value>` | `<yes/no and why>` |
| Upside | `<story>` | `<inputs>` | `<value>` | `<value>` | `<yes/no and why>` |

Break-even statements:

- Avoided unplanned downtime must be at least `<hours/year>` at `<value/hour>`.
- Normalized energy saving must be at least `<percent or unit/year>`.
- Capital cost can rise to `<amount or percent>` before NPV reaches zero, other inputs unchanged.
- Benefit delay of `<months>` changes NPV to `<value>`.
- The single assumption most able to reverse the decision is `<assumption>`, because `<reason>`.

## 9. Risks, dependencies and implementation evidence

| Risk or dependency | Cause | Consequence | Mitigation in scope and cost | Residual risk | Owner |
| --- | --- | --- | --- | --- | --- |
| Cutover failure or rollback | `<cause>` | `<consequence>` | `<mitigation>` | `<residual>` | `<owner>` |
| Interface or data-model surprise | `<cause>` | `<consequence>` | `<mitigation>` | `<residual>` | `<owner>` |
| Shutdown window moves | `<cause>` | `<consequence>` | `<mitigation>` | `<residual>` | `<owner>` |
| Skills or staffing shortage | `<cause>` | `<consequence>` | `<mitigation>` | `<residual>` | `<owner>` |
| Vendor or support change | `<cause>` | `<consequence>` | `<mitigation>` | `<residual>` | `<owner>` |
| Benefit depends on operating change | `<cause>` | `<consequence>` | `<mitigation>` | `<residual>` | `<owner>` |
| Safety or cyber requirement grows | `<cause>` | `<consequence>` | `<mitigation>` | `<residual>` | `<owner>` |

Contract and acceptance evidence to secure:

- [ ] FAT and SAT scope, pass criteria and punch-list process.
- [ ] Performance test tied to the claimed mechanism, where practical.
- [ ] As-built drawings, configuration backup, licences and account handover.
- [ ] Alarm, graphics, historian and interface acceptance.
- [ ] Backup and restore demonstration.
- [ ] Patch, vulnerability and end-of-support notification process.
- [ ] Training records, procedures and competence assessment.
- [ ] Spares list, lead times and obsolescence notification.
- [ ] Benefit-measurement tags, reports and data retention.

## 10. Decision checklist

- [ ] Alternatives include do minimum and deferral consequences.
- [ ] Functional scope differences are explicit.
- [ ] Baseline is measured, representative and accepted by owners.
- [ ] Every monetized benefit has a mechanism, calculation and measurement method.
- [ ] Double counting has been checked.
- [ ] Lifecycle costs include support, refresh, testing, training and decommissioning.
- [ ] Discount rate, study period, tax and inflation treatment come from finance policy.
- [ ] NPV or LCC, payback and sensitivity are reported with definitions.
- [ ] Break-even thresholds are stated in operational units.
- [ ] Safety, compliance and cyber duties are separated from speculative savings.
- [ ] Non-monetized effects are quantified or described, not hidden in savings.
- [ ] Risks, dependencies and contingency are tied to named causes.
- [ ] Benefit verification date, method and owner are agreed.
- [ ] The recommendation states what evidence would change it.

## 11. Post-project verification

Complete after stable operation. Do not rewrite the original case; append actuals and explain variances.

| Item | Approved case | Actual | Variance | Cause | Lesson for next estimate |
| --- | ---: | ---: | ---: | --- | --- |
| Capital cost | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Schedule and shutdown duration | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Throughput benefit | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Quality benefit | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Energy benefit | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Availability benefit | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Maintenance benefit | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Recurring lifecycle cost | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |
| Safety, compliance and cyber outcomes | `<value>` | `<value>` | `<value>` | `<cause>` | `<lesson>` |

Verification conclusion:

> `<Benefits verified, partly verified or not verified; measurement period; normalization; concurrent changes; corrective actions and owners.>`

## Sources

- Repository method entry: [`control-system-investment-business-case.md`](../control-systems/control-system-investment-business-case.md).
- NIST Handbook 135 (2025 edition), *Life Cycle Costing Manual*: NPV, life-cycle cost and payback method basis. https://doi.org/10.6028/NIST.HB.135e2025
- Site finance policy, vendor lifecycle notices and project evidence must be cited in the completed case; no generic cost or benefit figure is supplied by this template.
