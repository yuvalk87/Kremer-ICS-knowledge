# Evaluating AI Output for Engineering Work

- **Area:** AI for control engineers
- **Scope:** How a control or instrumentation engineer checks AI-generated text, calculations, code drafts, tables and recommendations before any of it enters a design, a procedure or a decision. Covers claim-by-claim verification against primary sources, marking unverified material, and engineer approval. It does not cover validation of AI models deployed in OT; see [`secure-integration-of-ai-in-ot.md`](secure-integration-of-ai-in-ot.md) for that.
- **Standard or source edition:** NIST, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, 2023; NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, 2024, as cited.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the NIST risk functions and the generative-AI risk names; medium for the checking workflow, which is professional practice built on those sources, not a standard requirement.
- **Reviewer:** Kremer ICS Academy

## Summary

AI output in engineering fails in a specific way: it is fluent, structured and confident whether or not it is correct. NIST's Generative AI Profile names this *confabulation* — confidently stated but erroneous content — and lists it among the risks unique to or worsened by generative AI, alongside data privacy, information integrity, information security, human-AI configuration (including over-reliance) and value-chain integration. The engineering answer is not to distrust everything equally; it is to grade every claim by consequence, verify the consequential ones against a primary source, mark the rest UNVERIFIED, and let a named engineer — never the model — approve what is used. NIST AI RMF 1.0 gives the management frame for this: Govern, Map, Measure and Manage. This entry translates those four functions into the daily act of checking AI output before it touches a plant.

## Key concepts

### Govern: who may use AI output, and who approves it

In AI RMF 1.0, Govern is the cross-cutting function: policies, roles, accountability and culture that make the other functions possible. In plant terms, before anyone evaluates output, three things must already be decided. First, which AI tools are approved for which data classes, so evaluation never starts with site detail already pasted into an unapproved service. Second, who is accountable: the engineer whose name is on the deliverable, regardless of how much the model drafted. Third, what record is kept: tool, inputs in sanitized form, what was accepted, what was rejected and why. "The AI wrote it" is not a design record, and an approval without a named approver is not an approval. See [`ai-workflow-for-control-engineers.md`](ai-workflow-for-control-engineers.md).

### Map: know what the output will be used for

Map establishes context: intended purpose, who is affected, assumptions and possible harms. For output evaluation this means classifying the draft by consequence before checking it. A meeting summary, a first-draft control narrative, an alarm limit, a trip setting and a cause-and-effect row are not the same risk class, and they do not deserve the same checking effort. Map also means naming the assumptions the model was given — standard edition, fail state, units, operating mode — because most wrong AI output is a correct answer to an unstated, wrong assumption. If the prompt did not state the edition, the output mixed editions; that is a mapping failure, not a model failure.

### Measure: test the output, do not admire it

Measure uses quantitative and qualitative methods to analyse and monitor risk. Applied to a single draft, measurement is claim-by-claim checking:

- **Extract the claims.** Numbers, limits, clause references, product capabilities, sequences of operation and cause-effect statements are claims. Adjectives are not.
- **Verify each consequential claim against a primary source**: the standard itself at the stated edition, the manufacturer manual for the exact module and firmware, the approved P&ID revision, the cause-and-effect chart, a calculation, a simulation or a test. A second AI answer, a search snippet or the model's own citation is not a primary source; fabricated citations are a known confabulation form.
- **Check internal consistency.** Units, ranges, tag names, fail states and directions of action must agree across the whole draft. AI drafts often contradict themselves between a table and the paragraph below it.
- **Probe the edges.** Ask what happens on sensor failure, communication loss, restart, first scan and bad quality. Output that only describes normal operation is incomplete engineering, however polished.
- **Count what you found.** For recurring uses — weekly reports, generated test cases, rationalization drafts — track error rate by claim type. That count is the Measure function at team scale, and it decides how much checking the next draft needs.

### Manage: decide, mark, and follow through

Manage prioritizes risks and acts: mitigate, accept, or do not use. For AI output the decision per claim is one of three states, and the state must be visible in the working document:

- **VERIFIED** — checked against a named primary source, with the source recorded.
- **UNVERIFIED** — plausible, not yet checked. It may stay in a draft, clearly marked, and must not be copied into a design, procedure, purchase specification or operating instruction.
- **REJECTED** — checked and wrong, or uncheckable. Remove it; do not leave it in with a warning, because warnings get separated from text when text is copied.

Manage also covers the incident path: when wrong AI output is found after use, treat it like any other engineering error — find where it propagated, correct the record through management of change where the plant is affected, and feed the failure back into the checking rules. See [`management-of-change-and-bypasses.md`](../control-systems/management-of-change-and-bypasses.md).

### Over-reliance is the quiet failure

The Generative AI Profile's human-AI configuration risk includes automation bias: the tendency to accept machine output because it is usually right. In engineering this shows up as checking effort decaying over months of mostly-correct drafts, exactly while the rare consequential error waits. Countermeasures are structural, not motivational: fixed checklists per deliverable type, independent derivation of expected results for tests, and a rule that safety-related values are always verified by a second person against the source, however good the tool's recent record is. Safety instrumented functions remain governed by their own lifecycle; see [`iec-61511-functional-safety.md`](../standards/iec-61511-functional-safety.md).

## Practical guidance

1. State the task, inputs, standard editions and acceptance criteria before generating; evaluation starts at the prompt.
2. Require the model to list assumptions and mark unknowns as TBD instead of filling them with plausible values.
3. Classify the draft by consequence of error, and set checking depth accordingly — full claim verification for limits, logic and settings; sampling only for low-consequence text.
4. Verify consequential claims in the primary source itself. Open the standard, the manual, the approved drawing. Record the source next to the claim.
5. Mark every unchecked claim UNVERIFIED in the document, and strip or resolve all marks before issue. A document issued with UNVERIFIED marks still in it has not been approved.
6. Check consistency mechanically where possible: units, ranges, tag existence, cross-references, arithmetic.
7. For code drafts, review line by line and test against independently derived expected results; see [`ai-assisted-code-generation-and-review.md`](ai-assisted-code-generation-and-review.md).
8. Record tool, date, inputs in sanitized form, verification method and approving engineer in the design file.
9. When an error is found after issue, run the correction through the normal change process and update the checklist that missed it.
10. Periodically re-measure: sample recent AI-assisted deliverables, count escaped errors, and adjust checking depth and approved uses.

## Common mistakes

- Verifying AI output by asking the same or another AI whether it is correct.
- Accepting a citation, clause number or datasheet value without opening the source; confabulated references look exactly like real ones.
- Checking the numbers but not the assumptions — edition, fail state, operating mode, units.
- Leaving UNVERIFIED material unmarked in a draft that others then copy as finished work.
- Letting checking effort decay because the tool has been right lately.
- Generating a test and its expected results from the same prompt, so both certify the same wrong assumption.
- Approving output outside one's competence because the explanation sounded convincing.
- No record of what was AI-drafted, so a later investigation cannot reconstruct the decision.

## Limits and open questions

- NIST AI RMF 1.0 and the Generative AI Profile are voluntary risk-management guidance, not engineering standards; they structure the checking discipline but do not set acceptance criteria for any specific deliverable.
- This entry covers evaluation of AI output used as engineering support. It does not cover validation, monitoring or authority of AI systems operating in OT, which is addressed in [`secure-integration-of-ai-in-ot.md`](secure-integration-of-ai-in-ot.md), nor retrieval-grounded assistants, addressed in [`rag-over-plant-documentation.md`](rag-over-plant-documentation.md).
- How much AI involvement must be disclosed in safety-related design files is still an open question in industry practice; until site rules say otherwise, record it.

## Sources

- National Institute of Standards and Technology (NIST), *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, 2023. https://doi.org/10.6028/NIST.AI.100-1
- National Institute of Standards and Technology (NIST), *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, 2024. https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
