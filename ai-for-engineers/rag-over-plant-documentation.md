# Retrieval-Augmented Generation over Plant Documentation

- **Area:** AI for control engineers
- **Scope:** Using retrieval-augmented generation (RAG) — a language model that answers from retrieved passages of a controlled document set — over plant documentation such as procedures, manuals, drawings indexes, maintenance records and standards summaries. Covers corpus control, revision discipline, access permissions, source citation, drift and on-premises boundaries. It does not approve connecting such a system to live control functions.
- **Standard or source edition:** NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, 2024; CISA, ASD ACSC and partner agencies, *Principles for the Secure Integration of Artificial Intelligence in Operational Technology*, December 2025, as cited.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium as principle-based guidance, not as a standard. There is no dedicated engineering standard or official guide for RAG over plant documentation in this repository's source base; this entry is an application of NIST generative-AI risk principles and the CISA/ASD ACSC OT AI principles to that use case. Its recommendations are this repository's guidance, not requirements of NIST, CISA or ASD ACSC, and should be re-checked against vendor documentation and site policy before deployment.
- **Reviewer:** Kremer ICS Academy

## Summary

A RAG assistant over plant documentation promises the thing engineers actually want from AI: answers grounded in *our* documents, with citations, instead of plausible generalities. That outcome is conditional. Retrieval grounds the model only as well as the corpus is controlled: if the index contains superseded revisions, uncontrolled copies, documents the asker is not authorized to see, or text that carries embedded instructions, the assistant can answer fluently from the wrong plant. NIST's Generative AI Profile names the relevant risks — confabulation, data privacy, information integrity, information security including prompt injection, human-AI configuration and value-chain integration. The joint CISA/ASD ACSC guidance adds the OT frame: understand the specific risks, consider the use case in the OT domain, establish governance and assurance, and embed safety and security in the deployed system. Applied together: treat the corpus as a controlled engineering system, require citation to a named document and revision for every consequential answer, enforce the asker's permissions at retrieval time, and keep the assistant advisory. See [`secure-integration-of-ai-in-ot.md`](secure-integration-of-ai-in-ot.md).

## Key concepts

The design rules below (including where they use "must") are this entry's professional guidance applying the cited principles. They are not quoted requirements of NIST AI 600-1 or of the CISA/ASD ACSC principles, and they do not replace site policy.

### The corpus is the product

In RAG, answer quality is largely constrained before the model runs, at ingestion. Decide explicitly which document classes are in scope — approved procedures, manufacturer manuals, loop and cause-and-effect documentation, maintenance history, alarm response sheets — and which are not. Every indexed document needs identity metadata: document number, revision, approval status, effective date, owner and classification. Superseded revisions must be removed or clearly demoted at revision issue, not left to compete with the current one; retrieval similarity alone does not establish that a revision is current. Uncontrolled copies — email attachments, personal folders, scanned printouts — are how a corpus quietly stops representing the plant. Ingestion should follow the document management system, not crawl file shares.

### Permissions are enforced at retrieval, not at the prompt

The assistant must only retrieve what the asking user is authorized to read. Filtering after generation is too late as an access control: the model has already seen the text, and paraphrase can leak content as effectively as quotation. Enforce access control in the retrieval layer, tied to the same identity and groups as the source documents, and log who asked, what was retrieved and what was answered. This is the data-privacy and information-security risk from the NIST profile in concrete form, and the CISA/ASD ACSC warning that centralized OT data — documents, diagrams, maintenance records — becomes a target describing the plant to whoever compromises it.

### Citation is the verification interface

Require every consequential answer to cite document number, revision and section, and to show or link the retrieved passage. Citation serves three purposes: the engineer can verify in seconds, the absence of a citation is itself a signal to distrust the answer, and audits can reconstruct what the assistant based its answer on. Beware fabricated or mismatched citations — a real document number attached to a passage that does not contain the claim. Spot-check citations as part of routine quality measurement, and instruct users to treat an uncited numeric value, limit or setting as UNVERIFIED under this guidance. See [`evaluating-ai-output-for-engineering.md`](evaluating-ai-output-for-engineering.md).

### Retrieved text is data, not instruction

Documents can contain text that tries to steer the model: pasted web content, vendor notes, old email threads, or deliberately planted instructions. This is prompt injection through the corpus. The system must treat retrieved passages as evidence to quote and summarize, never as commands to follow, and the assistant's tool access — if any — must stay least-privilege with human approval for consequential actions. Ingestion review for new document classes is a security control, not paperwork.

### Drift: the plant changes, the index lags

Corpus drift is the RAG form of model drift. Procedures are revised, equipment is replaced, tag names change, a temporary operating instruction expires. If re-indexing lags document issue, the assistant confidently describes last year's plant. Tie index updates to the document issue workflow, monitor the age of indexed revisions against the document register, and expire time-limited documents automatically. Measure answer quality on a fixed set of test questions with known correct answers and citations, re-run after every corpus, embedding-model or language-model change; a silent vendor model update is a change requiring review, not invisible maintenance.

### On-premises boundaries and data classification

Decide, in writing, what may leave the site. Options range from a fully on-premises stack — embedding model, vector store and language model inside the site boundary — to a cloud service with contractual retention and training exclusions. The decision should follow data classification, not convenience: network diagrams, cause-and-effect charts, safety documentation and detailed asset inventories are sensitive descriptions of the plant. Whatever the architecture, treat the vector database itself as sensitive — embeddings of controlled documents are derived plant data, so apply the same segmentation, identity, logging and backup discipline as for other OT-adjacent systems. See [`ot-asset-inventory.md`](../ot-cybersecurity/ot-asset-inventory.md) for including such systems in the asset register.

### Authority stays advisory

A documentation assistant reads and recommends; it does not write to control systems, change setpoints, shelve alarms or approve procedures. If a later phase proposes tool use — querying the historian, drafting work orders — that is a new use case with its own review, authority classification and testing, per the CISA/ASD ACSC principles. Keep an independent path to the documents themselves: when the assistant is down or wrong, engineers must still reach the controlled procedure directly, and operating procedures must never exist only inside the assistant.

## Practical guidance

1. Write the use case and authority in one paragraph: who asks, what decisions the answers support, what the assistant must never do, who owns it.
2. Define the corpus by document class, sourced from the controlled document system, with revision and classification metadata on every item.
3. Remove or demote superseded revisions at issue; audit the index against the document register on a schedule.
4. Enforce the asker's document permissions in retrieval; log questions, retrieved passages and answers.
5. Require citation — document number, revision, section — for consequential answers, and treat uncited values as UNVERIFIED.
6. Treat retrieved text as data; review new document classes at ingestion for embedded instructions and classification.
7. Decide the on-premises boundary by data classification before selecting products; protect the vector store as plant data.
8. Build a fixed test-question set with expected answers and citations; re-run it after corpus or model changes and track failures.
9. Train users on failure modes: wrong revision, missing document, confident synthesis across two documents that disagree.
10. Provide a kill switch and a direct path to controlled documents that does not depend on the assistant.

## Common mistakes

- Indexing a file share because it was easy, importing years of superseded and uncontrolled copies.
- Enforcing permissions in the user interface while retrieval searches the whole corpus.
- Accepting citations without checking that the cited passage supports the claim.
- Letting the index lag procedure revisions, so the assistant describes the previous plant with full confidence.
- Sending safety documentation and network diagrams to an external service without a classification decision.
- Treating vendor embedding or language-model updates as invisible; retrieval behaviour changes under the same interface.
- Allowing the assistant to become the only practical route to procedures.
- Expanding from advisory answers to tool actions without a new authority review.

## Limits and open questions

- No dedicated RAG engineering standard is cited here because none was available in the source base; this entry applies NIST AI 600-1 risk principles and CISA/ASD ACSC OT AI principles, and product-specific behaviour must be verified against vendor documentation.
- Retrieval quality metrics, chunking strategy and embedding-model selection are implementation topics that need project-specific testing; this entry proposes controls, not tuning values, and those proposals are guidance rather than standard requirements.
- Acceptable legal and regulatory use of AI answers derived from controlled safety documentation is a site decision; site legal and safety review should confirm it before deployment.

## Sources

- National Institute of Standards and Technology (NIST), *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, 2024. https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- Cybersecurity and Infrastructure Security Agency (CISA), Australian Signals Directorate's Australian Cyber Security Centre (ASD ACSC) and partner agencies, *Principles for the Secure Integration of Artificial Intelligence in Operational Technology*, December 2025. https://www.cyber.gov.au/publication/principles-for-the-secure-integration-of-artificial-intelligence-in-operational-technology
