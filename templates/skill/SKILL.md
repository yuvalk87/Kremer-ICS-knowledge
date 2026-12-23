---
name: verb-object-skill-name
description: What this skill does, in one sentence. Use when the user asks for the triggering task, or mentions the related symptoms, documents or systems. Name the output it produces.
---

# Skill title

- **Last reviewed:** YYYY-MM-DD
- **Reviewer:** name or GitHub handle
- **Confidence:** high / medium / low

## Purpose

The engineering decision or document this skill produces, and for whom. One short paragraph.

## Inputs to request

Ask for these before starting. If an input is missing, mark it as a gap in the output instead of inventing it.

- Input 1, with the format that works best (table, screenshot description, export)
- Input 2
- Constraints: applicable standard edition, site rules, deadline

Remind the user to anonymize: no site names, real tags, addresses, credentials or asset lists.

## Workflow

1. First step, stated as an action the agent performs.
2. Second step. Reference repository entries instead of repeating theory.
3. Analysis step: what to compare, calculate or check.
4. Draft the output in the format below.
5. Run the quality checks before presenting the result.

## Output format

Define the exact structure: headings, tables and fields. Example:

| Finding | Evidence | Severity | Recommended action |
| --- | --- | --- | --- |

End every output with: open questions, missing data, and what a human engineer must verify.

## Quality checks

- [ ] Every claim traces to an input, a repository entry or a cited source
- [ ] Uncertainty and missing data are marked, not filled in
- [ ] No confidential site information appears in the output
- [ ] Recommendations separate requirements from good practice

## Safety boundaries

- This skill supports a qualified engineer; it does not replace site procedures, hazard analysis or the responsible engineer's judgment.
- Never instruct bypassing a safety function, interlock or security control.
- Defensive guidance only.

## References

- Repository entries this skill relies on, with relative links
- Primary sources: standard, organization, edition, URL
