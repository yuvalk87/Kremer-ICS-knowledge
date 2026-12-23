# Control engineering prompts

- **Area:** AI / control systems / HMI-SCADA / OT cybersecurity
- **Scope:** Reusable prompts for a control engineer using a generative AI assistant for design review, documentation, testing and troubleshooting support. Not for direct control of a live process, safety-instrumented design approval, or bypassing site procedures.
- **Standard or source edition:** NIST AI Risk Management Framework 1.0 (NIST AI 100-1, 2023) and Generative AI Profile (NIST AI 600-1, 2024); ANSI/ISA-101.01-2015 for HMI; ANSI/ISA-18.2-2016 for alarms; IEC 61131-3:2025 for PLC languages; ISA/IEC 62443 series for OT cybersecurity. Confirm the edition required by the project.
- **Last reviewed:** 2026-12-23
- **Confidence:** medium — prompt patterns are professional guidance, not a standard requirement; AI tool behaviour and data terms change quickly.
- **Reviewer:** Kremer ICS Academy

## Summary

A good engineering prompt is a bounded work order: task, verified inputs, constraints, output format, and an instruction to list assumptions instead of guessing. Each prompt below states task, inputs, expected output, safety/confidentiality constraints, and human review. AI may propose; only an independent safeguard may stop the process, and only a named engineer may accept a deliverable.

## Key concepts

- **Anonymisation before prompting:** replace real tag names, addresses, hostnames, recipes, setpoints that reveal know-how, production figures and screenshots with generic equivalents such as `PUMP_A`, `TT_101`, `UNIT_1`. Keep the mapping table offline, never in the prompt.
- **Never paste into an external AI service:** credentials, network diagrams, IP/MAC inventories, firewall rules, asset lists, logic exports from a live plant, drawings marked confidential, or personal data. If the task needs that detail, use an approved internal tool or do the work without AI.
- **Grounding:** supply the specification, standard edition or style guide the answer must follow, and require citations to it. An answer from model memory may mix editions or invent a clause.
- **Confabulation:** confidently stated but wrong content. Treat every limit, parameter and clause number as unverified until checked in the primary source.
- **Engineer accountability:** record the tool, inputs, verification method and accepting engineer in the design file. "The AI wrote it" is never a design record.

## Practical guidance

Header for every prompt: *"You are assisting a control engineer. Do not invent limits, tags or clause numbers; mark unknowns TBD. List assumptions and missing information separately. Separate fact, interpretation and guess."*

### 1. PLC logic review

- **Task:** Review a sanitised function block or rung set for defects: fail state, first-scan behaviour, restart, timer/counter edges, scaling, divide-by-zero, direct/reverse action, outputs holding last value.
- **Required inputs:** Anonymised code, written specification, I/O list with fail states, execution period.
- **Expected output:** Findings table — location, defect, consequence, suggested fix, test that proves it — plus assumptions.
- **Safety/confidentiality:** Anonymised code only; no live-plant export, addresses or credentials. Review is advisory; no download to a controller from AI output.
- **Human review:** Engineer reproduces each finding in simulation or test, rejects false positives, and records accepted changes under management of change.

### 2. Cause-and-effect matrix

- **Task:** Draft a cause-and-effect (C&E) table for one unit from a sanitised process description.
- **Required inputs:** Equipment list, trip/interlock intent, fail positions, alarm philosophy, tag format.
- **Expected output:** Table with cause, effect, action, alarm, reset condition; separate TBD list.
- **Safety/confidentiality:** Generic unit description only; no real trip settings or safety-instrumented function detail beyond what the site approves for external tools.
- **Human review:** Process, operations and control engineers walk every row against the P&ID and hazard analysis; C&E approval stays human-led.

### 3. HMI requirements

- **Task:** Draft display requirements for one area following the site HMI philosophy and ANSI/ISA-101.01-2015 lifecycle thinking.
- **Required inputs:** Anonymised equipment list, operator tasks, style-guide rules, alarm summary needs, navigation structure.
- **Expected output:** Display list, content per display, consistent symbols/colours, what must *not* be shown, open questions.
- **Safety/confidentiality:** No real screenshots, tag databases or network detail. AI must not write to a live SCADA system or acknowledge alarms for the operator.
- **Human review:** Operators and control engineer check task fit and consistency across displays; reject any second, competing interface language.

### 4. FAT test plan

- **Task:** Generate factory acceptance test (FAT) cases from a functional design specification.
- **Required inputs:** Sanitised specification, I/O list, sequence description, alarm list, acceptance criteria.
- **Expected output:** Cases with precondition, stimulus, expected result derived from the specification, pass/fail criterion — covering normal, boundary, bad-quality, communication-loss and restart cases.
- **Safety/confidentiality:** Specification excerpts only, anonymised. Expected results must not be derived from the code under test.
- **Human review:** Engineer checks coverage against the specification, adds site-specific cases, and witnesses execution; a passing AI-written test proves only that code and test agree.

### 5. Alarm analysis

- **Task:** Draft an alarm rationalisation table in the spirit of ANSI/ISA-18.2-2016: each alarm needs a defined operator response.
- **Required inputs:** Anonymised alarm list with generic limits, process consequence, existing response procedure summary.
- **Expected output:** Per alarm — cause, consequence, priority rationale, response, deadband/delay questions, candidate for removal if no response exists.
- **Safety/confidentiality:** Generic limits only; never paste real alarm databases that reveal process know-how. Do not use AI to justify silencing or shelving alarms to keep production running.
- **Human review:** Operations and process engineering approve priority, limit and response for every alarm; flood risk is judged on the real system.

### 6. Code conversion

- **Task:** Convert a small, anonymised routine between IEC 61131-3 languages or vendor dialects, preserving behaviour.
- **Required inputs:** Source code, target language/dialect and edition, data types, scan/retentive behaviour, naming convention.
- **Expected output:** Converted code with a difference list: timer semantics, edge detection, overflow, initialisation — anything that does not map one-to-one.
- **Safety/confidentiality:** Anonymised, non-safety code only. Converted code enters normal version control and testing; never straight to a controller.
- **Human review:** Line-by-line review plus equivalence tests in simulation, including restart and boundary values.

### 7. Control narrative draft

- **Task:** Draft a control narrative skeleton for a loop or sequence.
- **Required inputs:** Sanitised P&ID description, operating modes, fail states, interlock intent, terminology glossary.
- **Expected output:** Narrative with modes, start/stop, abnormal handling, alarms, and a traceability note per claim; unknowns as TBD.
- **Safety/confidentiality:** Generic description, no drawings with real tags or setpoints. Draft only — not an operating procedure.
- **Human review:** Engineer corrects against design intent and site glossary before issue.

### 8. Troubleshooting hypotheses

- **Task:** Rank fault hypotheses for a described symptom and propose the safest discriminating test for each.
- **Required inputs:** Structured facts — symptom, timestamps, recent changes, trend/alarm sequence description, what is already ruled out — all anonymised.
- **Expected output:** Ranked hypotheses, evidence for/against, cheapest safest test first, stop conditions.
- **Safety/confidentiality:** No credentials, addresses or identifiable production data. AI does not direct work on live equipment; permit-to-work and lockout/tagout still govern.
- **Human review:** Engineer chooses and performs tests, records the confirmed root cause in maintenance history.

### 9. Standards orientation

- **Task:** Explain which standard governs a question and what it generally requires, naming the exact edition.
- **Required inputs:** Question, project standard list with editions, context (design, test, audit).
- **Expected output:** Governing document, general intent, where to verify in the source, conflicts between editions to watch for.
- **Safety/confidentiality:** No copyrighted standard text pasted in or requested out. Orientation only.
- **Human review:** Engineer opens the standard and confirms every clause, table value and requirement before designing to it.

## Common mistakes

- Pasting a real project export, screenshot or network detail because anonymising felt slow.
- Asking about a standard without naming the edition, then designing to a mixture of revisions.
- Generating code and its tests from the same prompt, so tests certify the code's assumptions.
- Accepting fluent output as verified output, or a clause number without opening the source.
- Letting AI create alarms tag by tag with no rationalisation, or justify a bypass of a safeguard.

## Limits and open questions

- These prompts support engineering work; they do not validate AI for closed-loop control, safety-instrumented design, or autonomous changes to a running plant.
- Tool data-retention and training-use terms vary and change; re-check the data boundary whenever the tool or terms change, and follow site policy where it is stricter.
- Open question: what evidence a design file should contain when AI materially contributed to a safety-related deliverable. Until standards answer, record tool, inputs, verification and accepting engineer.

## Sources

- National Institute of Standards and Technology, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, 2023. https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10
- National Institute of Standards and Technology, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, 2024. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- International Society of Automation, *ISA-101.01-2015, Human Machine Interfaces for Process Automation Systems*. https://www.isa.org/standard/isa-101-01
- International Society of Automation, *ANSI/ISA-18.2-2016, Management of Alarm Systems for the Process Industries*. https://www.isa.org/web/acom/article/revised-isa-alarm-management-standard-approved-by
- International Electrotechnical Commission, *IEC 61131-3:2025, Programmable controllers – Part 3: Programming languages*. https://webstore.iec.ch/en/publication/68533
- Cybersecurity and Infrastructure Security Agency (CISA) et al., *Primary Mitigations to Reduce Cyber Threats to Operational Technology*. https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
