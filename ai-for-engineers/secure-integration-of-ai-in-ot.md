# Secure Integration of AI in OT

- **Area:** AI for control engineers
- **Scope:** How to introduce machine learning models, large language models and AI agents into operational technology without weakening functional safety, cybersecurity or operator authority. Covers use-case selection, data risk, governance, testing, monitoring and incident response. It does not approve any specific product or closed-loop application.
- **Standard or source edition:** CISA, ASD ACSC and partner agencies, *Principles for the Secure Integration of Artificial Intelligence in Operational Technology*, December 2025, as cited.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the governance and safety principles; medium for implementation detail, which depends on the process, the model type and applicable regulation.
- **Reviewer:** Kremer ICS Academy

## Summary

AI in OT is not one decision. A predictive maintenance model reading historian data, a language model drafting shift summaries, an agent with tools that can query engineering systems, and a reinforcement-learning controller moving valves are four different risk classes wearing one label. The joint guidance from CISA, the Australian Cyber Security Centre and partner agencies organizes the work into four principles: understand AI and its specific risks, consider the use case in the OT domain, establish governance and assurance, and embed safety and security practices into the deployed system. Translated into plant language: know what the model can do wrong, prove the benefit is worth the coupling, assign an owner, test like an engineer, monitor like an operator, and keep an independent safeguard between a wrong output and the process.

## Key concepts

### Start from consequence, not from the model

The first design question is what happens when the AI is wrong, unavailable, manipulated or confidently misleading. Advisory outputs that a trained operator can ignore carry one risk. Outputs that change setpoints, suppress alarms, generate logic or act through tools carry another. Classify every proposed use by its authority: read and recommend, draft for approval, act within engineered bounds, or act autonomously. Authority should increase only with evidence, and the evidence bar rises sharply as the output approaches the process. AI may propose; an engineer approves the change; only an independent safeguard may stop the process.

### The risks are specific, not generic

The guidance names risks that map directly onto plant experience. Model drift: the process changes, feedstock changes, equipment fouls, and yesterday's model quietly becomes wrong. Data quality: sensor faults, compression settings, missing context and mislabelled events teach the model a plant that does not exist. Explainability limits: when the model cannot say why, troubleshooting and audit become archaeology. Operator cognitive load: false or poorly prioritized AI alarms distract the very people meant to catch real abnormal situations. Dependency: skills fade when the model usually answers first, which is precisely when its rare failure matters most. Cybersecurity risk: training data, models, prompts and tool connections can be manipulated, including prompt injection against language-model agents with access to documents or systems. See [`historian-data-quality.md`](../hmi-scada/historian-data-quality.md) and [`agentic-ai-attacks-on-ot.md`](../ot-cybersecurity/agentic-ai-attacks-on-ot.md).

### Data is both fuel and exposure

Centralizing OT data for training creates value and a target. Historian exports, engineering documents, network diagrams and maintenance records that train or ground a model also describe the plant to anyone who compromises that system. Treat AI data stores, vector databases, agent tool permissions and vendor AI services as part of the OT risk assessment, with the same segmentation, identity and logging discipline applied to remote access. Decide what data may leave the site, what must stay on premises, how long it is retained, and how a vendor's model updates are reviewed before they reach production use.

### Governance means an owner, a lifecycle and a kill switch

Every production AI use needs a named engineering owner, a defined purpose, acceptance criteria, a change process for model and prompt updates, and a way to disable it quickly without disabling the process. Integrate AI into existing frameworks rather than inventing a parallel universe: management of change, IEC 62443 zones and conduits, functional safety assessment where safety is affected, and incident response plans that include model failure and manipulation scenarios. Regulatory duties are evolving; the audit trail of what the model recommended, what data it saw, who approved action and what happened is both a compliance asset and an engineering necessity. See [`management-of-change-and-bypasses.md`](../control-systems/management-of-change-and-bypasses.md).

### Testing must include being wrong

Offline accuracy on historical data is the beginning, not the test. Evaluate on data the model has not seen, across operating modes, startups, shutdowns, feed changes and sensor failures. Test degraded inputs: frozen values, drifting transmitters, missing tags, time misalignment. For language models and agents, test prompt injection, tool misuse, fabricated citations and confident nonsense, and constrain tools to least privilege with human approval for consequential actions. Run in shadow mode, advising without acting, long enough to measure false alarm rate and operator trust before granting authority.

### Monitoring after deployment is part of the design

Models need the same operational attention as analyzers: performance indicators, drift detection, input data quality checks, output sanity bounds, and periodic revalidation against process reality. Alarm design rules apply to AI outputs too; an advisory that fires constantly will be ignored, including on the day it is right. See [`alarm-management.md`](../hmi-scada/alarm-management.md). Incident response must answer, in advance, who can take the AI out of service, how operators revert to conventional control, and how a suspected manipulation is investigated without destroying evidence.

## Practical guidance

1. Write the use case in one paragraph: decision supported, authority granted, consequence of a wrong output, measurable benefit, owner.
2. Classify authority explicitly, and require a new review before authority increases.
3. Inventory data flows, vendor access, model update paths and agent tool permissions in the OT asset and risk registers.
4. Keep safety instrumented functions independent of AI outputs unless a formal functional safety assessment says otherwise. See [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md).
5. Test with degraded and adversarial inputs, then run shadow mode and measure false alarms before acting on outputs.
6. Bound every output that can reach the process with engineered limits, rate limits and operator override.
7. Monitor drift, data quality and output behaviour; schedule revalidation like calibration.
8. Train operators on what the model cannot do, and drill operation with the AI switched off.

## Common mistakes

- Buying the platform before defining the decision it improves and the consequence of its errors.
- Granting an agent tool access to engineering systems because the demonstration was impressive.
- Sending historian data and engineering documents to external AI services without a data classification decision.
- Treating vendor model updates as invisible maintenance instead of changes requiring review.
- Measuring model accuracy while ignoring false alarm load on operators.
- Letting AI outputs suppress, reprioritize or explain away alarms without alarm-management review.
- No owner, no kill switch, no shadow period, and no plan for the day the model is confidently wrong.
- Confusing a language model's fluent explanation with evidence; verify against primary sources and process data.

## Limits and open questions

- This entry summarizes joint government guidance; it does not replace site hazard analysis, functional safety assessment or legal review of AI regulation.
- Closed-loop and autonomous control applications, such as reinforcement-learning controllers, need dedicated entries and project-specific assurance beyond this overview.
- Standards and regulation for AI in safety-related and critical infrastructure contexts are still developing; check current requirements before design freeze.

## Sources

- Cybersecurity and Infrastructure Security Agency (CISA), Australian Signals Directorate's Australian Cyber Security Centre (ASD ACSC) and partner agencies, *Principles for the Secure Integration of Artificial Intelligence in Operational Technology*, December 2025. https://www.cyber.gov.au/publication/principles-for-the-secure-integration-of-artificial-intelligence-in-operational-technology
- CISA and partner agencies, *Secure by Demand: Priority Considerations for Operational Technology Owners and Operators When Selecting Digital Products*, January 2025. https://www.cyber.gov.au/publication/secure-by-demand
