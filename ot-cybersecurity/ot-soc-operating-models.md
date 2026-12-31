# OT SOC Operating Models: Separate, Hybrid and Converged

- **Area:** OT cybersecurity
- **Scope:** How to organize continuous OT monitoring and response: the three operating models (separate on-premises OT SOC, hybrid IT-OT SOC, converged managed SOC), the building blocks each model needs, the implementation challenges that actually stall programs, and where AI and automation help without endangering the process. Defensive only.
- **Standard or source edition:** Honeywell and the Data Security Council of India (DSCI), "Operational Technology: Security Operations Centre" (2025), a report focused on India's power, manufacturing, oil and gas, transport and utilities sectors, drawing on Honeywell data and cited industry surveys. Guidance here is paraphrased and synthesized; figures should be cited to DSCI-Honeywell or its cited sources, not to this entry.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium
- **Reviewer:** Kremer ICS Academy

## Summary

An OT security operations centre is not an IT SOC with a different logo. It must monitor around the clock without endangering continuous processes, interpret alerts in process context, and coordinate response with people who can act on the plant. The DSCI-Honeywell report presents three operating models: a separate on-premises OT SOC, a hybrid model with parallel IT and OT monitoring under shared governance, and a converged SOC unifying both under one framework with logical separation. The right choice depends on regulatory pressure, staffing, site count and maturity, not fashion. Whichever model is chosen, the same building blocks decide success: segmented architecture, asset and vulnerability visibility, ICS-aware detection, OT-specific playbooks, named site contacts, and analysts who understand both security and the process.

## Key concepts

### Why OT needs its own monitoring discipline

OT environments run 24/7, contain legacy systems with multi-decade lifespans, and manage safety-critical processes. As IT, IIoT and cloud connections dissolve the old air gap, exposure grows to ransomware, supply chain compromise, credential abuse and targeted cyber-physical attack. Reactive, audit-driven security cannot keep up; the OT SOC exists to move the plant to continuous, risk-based monitoring and response.

The constraints are structural. In the report's framing for the sectors and country it covers, OT security receives a small share of the cybersecurity budget and investment tends to be project-based and compliance-driven rather than programmatic; no budget percentage is quoted here because the report framing does not state a sample for it. The report also describes specialists with dual ICS and security expertise as scarce, with hiring cycles of many months. And the infrastructure cannot change quickly: firmware updates and segmentation projects need extensive planning around production. Any SOC model that ignores these constraints will be designed for a plant that does not exist.

### Model 1: Separate on-premises OT SOC

A dedicated OT SOC, independent of the IT SOC, with its own analysts, infrastructure and OT-specific monitoring for SCADA, DCS and PLC networks, typically deployed as an on-premises appliance or "SOC in a box" with local SIEM and SOAR, outbound-only data flow, and IDS sensors at supervisory and control levels.

- **Strengths:** maximum control and risk separation; monitoring data and response stay inside the operational boundary; suits critical infrastructure with safety isolation requirements.
- **Costs:** highest capital and staffing burden; scarce OT analysts must be hired or contracted per site or region; correlation with IT-side attack stages depends on manual sharing.
- **Fits:** large utilities, oil and gas, power and transport operators with regulatory mandates and the budget to staff it.

### Model 2: Hybrid integrated IT-OT SOC

An existing IT SOC runs in parallel with an OT SOC, internal or managed, under shared governance but separate monitoring environments, because tooling, data formats and response timelines differ. Incident correlation, risk dashboards and reporting are aligned while OT playbooks mature.

- **Strengths:** phased convergence; operational safety is preserved while shared visibility and knowledge exchange grow; a managed provider can supply scarce OT skills.
- **Costs:** governance must be designed, not assumed; blurred boundaries over incident approval, patching and modification cause delay if decision rights are unclear.
- **Fits:** organizations with a functioning IT SOC adding OT coverage, multi-site operators standardizing gradually, and sites that need managed help now with a path to internal capability.

### Model 3: Converged managed SOC

IT and OT monitoring unified under single governance, process and technology frameworks, with logical separation between visibility layers. Triage, analytics and threat hunting are centralized, giving end-to-end correlation of attacks crossing the IT-OT boundary, such as ransomware moving from enterprise email toward industrial networks.

- **Strengths:** one situational picture; faster correlation across the boundary; efficient use of scarce analysts.
- **Costs:** hardest to govern well; IT and OT frameworks, playbooks and incident management must genuinely converge without flattening OT constraints into IT reflexes.
- **Fits:** large manufacturers pursuing enterprise-wide resilience with mature governance on both sides.

### Building blocks every model needs

1. **Secure architecture and segmentation.** Separate control, supervisory and enterprise networks with firewalls, VLANs and an industrial DMZ; controlled conduits only. Deploy industrial IDS and network monitoring at Levels 2 and 3. Enforce role-based access and least privilege. The outcome to demand: enterprise compromise does not give direct access to controllers.
2. **Asset discovery and vulnerability management.** Real-time visibility of PLCs, HMIs, SCADA servers, RTUs and sensors across Purdue levels, gathered passively so production is not disturbed. Feed vendor advisories and vulnerability data into SOC workflow; assess patches and deploy in controlled maintenance windows.
3. **Threat intelligence and defence in depth.** ICS-specific intelligence correlated with live alerts, behavioral analytics tuned to predictable OT traffic patterns, and playbooks for OT scenarios: ransomware propagation, firmware tampering, remote access abuse.

### Where implementation actually stalls

The report's challenge list reads like a field diary:

- **No site single point of contact.** Most OT incidents require on-site action, but central analysts lack authority and visibility, and undefined site contacts delay containment. Fix: trained, named site SPOCs, with alerts routed by asset location, incident type and risk.
- **Governance and decision rights.** Blurred boundaries between IT, OT and vendors confuse incident approval, patching and modification; vendors delay response and create blind spots. Fix: site decision matrices inside central governance, defining authority levels, vendor escalation and emergency workflows before the incident.
- **OT knowledge gap.** IT-trained analysts misread alerts without protocol, safety and criticality context, confusing a benign PLC restart with process disruption. Fix: OT training with shop-floor shadowing, hiring for plant experience, and simulation or digital-twin practice.
- **Monitoring and visibility gaps.** IT tools miss OT telemetry and legacy protocols hide assets. Fix: industrial IDS with deep packet inspection for protocols such as Modbus, DNP3 and PROFINET, tested in a lab before deployment.
- **Log quality.** Heterogeneous architecture prevents consistent collection; non-critical data floods the SOC while controllers lack standardized logging. Fix: edge-level cleaning and normalization near the plant, so the SOC receives high-value events instead of raw volume.
- **Generic playbooks.** IT playbooks ignore safety interlocks, manual overrides and downtime risk, producing uncoordinated response that endangers safety or production. Fix: OT-specific playbooks covering isolation and rollback, contact hierarchy, vendor communication and restoration.
- **Leadership and budget.** OT cyber risk is underestimated as operational rather than strategic, and departmental budgets do not pool. Fix: frame OT security as business resilience with quantified loss exposure, not compliance cost.

### AI and automation: augmentation with guardrails

The report presents AI as help for analyst scarcity and alert volume. It points to simulation-based training that accelerates OT upskilling, anomaly detection that distinguishes process fluctuation from genuine attack, alert prioritization by operational criticality so an anomaly on a safety PLC outranks noise, and correlation that merges IDS alerts with engineering logs and maintenance events to separate benign work from malicious action. A 2025 Splunk survey cited in the report found 59 percent of that survey's respondents reporting SOC efficiency moderately or significantly boosted by AI; that figure is Splunk survey data from its respondent sample (sample size and respondent mix not stated in this entry), not a Honeywell measurement and not a rate for OT SOCs in general.

The guardrail is the same as elsewhere in OT: AI may read, correlate and recommend; people approve actions that affect the process. Automated containment belongs only where operations has pre-approved the action, its bounds and its rollback.

### People, process, technology, communication

- **People:** train analysts in OT domains and plant operations, not only security fundamentals; prefer plant and automation backgrounds when staffing; maintain defined SPOCs and escalation lists between SOC and site.
- **Process:** OT-dedicated procedures reflecting safety constraints and maintenance windows; cross-site incident and lessons-learned sharing; systematic fine-tuning of IDS, models and thresholds from site feedback.
- **Technology:** OT-specific sensors with protocol decoding, edge collectors for telemetry normalization, clean data at source, and lab testing before any tool or patch reaches production.
- **Communication:** unified IT-OT strategy under clear ownership, SOC as knowledge hub across sites, and peer collaboration through sector information-sharing groups and joint exercises.

## Practical guidance

### Choose the model by constraint, not ambition

- If regulation or safety isolation demands separation and budget allows staffing, run a separate OT SOC and invest in formal IT-OT information sharing to cover the correlation gap.
- If an IT SOC exists and OT maturity is low, start hybrid: shared governance, separate monitoring, managed OT expertise where needed, and a written convergence path.
- Converge only when playbooks, decision rights and analyst OT competence are proven. Convergence of org charts without convergence of competence imports IT reflexes into the control network.
- For smaller operators, shared or sectoral monitoring, regional nodes serving multiple utilities, is a legitimate model, not a compromise to apologize for.

### Stand it up in the right order

1. Segment and instrument first: industrial DMZ, conduits, passive IDS at supervisory and control levels, asset inventory.
2. Name site SPOCs and decision matrices before the first alert, including who may isolate what at 3am.
3. Write OT playbooks for the scenarios that actually occur: ransomware reaching OT, remote access abuse, firmware or logic change outside a work order, malicious-domain communication from a control asset.
4. Tune with site engineers. Every false positive reviewed together builds the trust that makes the next real alert actionable.
5. Exercise jointly: tabletop plus technical drills with operations, engineering, IT security and key vendors.
6. Measure what matters: time to detect, time to a person who can act, percentage of OT assets under monitoring, playbook exercise completion, and repeat findings. Alert counts alone measure noise.

### Staff for process context

- Pair every SOC shift with a reachable control engineer or trained site SPOC. An alert nobody can act on is documentation.
- Cross-skill deliberately: IT analysts learn PLC operation, SCADA logic and safety constraints; control engineers learn detection and response basics.
- Use AI triage and correlation to stretch scarce experts, with human approval on process-affecting actions.

## Common mistakes

- Copying the IT SOC into OT: same tools, same playbooks, same isolate-and-reimage reflex, then discovering the process does not tolerate it.
- Buying monitoring before segmentation, inventory and site contacts exist, producing alerts nobody owns.
- Converging governance on paper while decision rights between IT, OT and vendors stay undefined until the first incident.
- Flooding the central SOC with raw OT logs instead of cleaning and normalizing at the edge.
- Treating compliance as the goal. Audit-ready logs matter, but a SOC built for the auditor and not the operator fails both.
- Letting automation act on the process without pre-approved bounds and rollback, or letting AI recommendations substitute for engineering judgment.

## Field experience

Field experience, not a standard requirement: the model matters less than the interfaces. A hybrid SOC with named site contacts, OT playbooks and tuned detection outperforms a converged SOC where analysts cannot tell a maintenance restart from an attack. The operator and shift supervisor remain the key eyes at 3am; the SOC's job is to reach them fast with context they can act on, not to replace them. Protect the process first, prefer independent protection, and treat awareness as insufficient without engineering boundaries: blocked USB, vendor access only through the control engineer, and no permanent internet connection for OT systems.

## Limits and open questions

- This entry synthesizes one vendor-linked report (DSCI-Honeywell, 2025) focused on India, including its regulatory framework (CEA Directions 2021, NCIIPC, CERT-In). The operating models and challenges generalize; the compliance mapping does not transfer directly to other jurisdictions.
- Honeywell sells OT security products and services, including SOC offerings, and DSCI is an industry body; treat model recommendations as vendor-linked guidance, not neutral standard text. Weigh model recommendations against your own staffing, regulatory and site constraints.
- The 59 percent AI-efficiency figure comes from a 2025 Splunk survey cited in the report, with sample size and respondent mix not stated here; other report figures rest on Honeywell data with limited methodology detail. Verify before using any of them in a business case.
- The report's three-tier vision of sectoral SOCs, regional nodes and a national fusion centre is a policy proposal for India, not an established structure elsewhere.

## Sources

- Honeywell and Data Security Council of India (DSCI), "Operational Technology: Security Operations Centre", 2025. Vendor-linked report with an India-focused regulatory context; operating-model options are treated as options to evaluate, not as a recommendation. https://www.dsci.in/files/content/knowledge-centre/2025/Honeywell-Report.pdf
- National Institute of Standards and Technology (NIST), *Guide to Operational Technology (OT) Security*, SP 800-82 Rev. 3, 2023. Independent guidance on OT monitoring, incident response and safeguards under performance, reliability and safety constraints. https://csrc.nist.gov/pubs/sp/800/82/r3/final
- National Cyber Security Centre (NCSC), "Secure connectivity principles for operational technology", Principle 6: Limit the impact of compromise. Independent guidance on segmentation, boundary controls and limiting compromise impact. https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-6
- ISA/IEC 62443 series, security for industrial automation and control systems. Cited without a URL here; verify current parts and editions with ISA.
- SANS Institute, "The Five ICS Cybersecurity Critical Controls", 2022. Cited without a URL here; verify the current edition before citing clause-level detail.
