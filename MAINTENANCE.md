# Review and Maintenance Policy

This policy governs how material enters, stays in, and leaves this repository.
The maintainer's reputation is attached to every entry, so quality overrides
entry count, publication date and pace. When in doubt, stop and resolve the
doubt before pushing.

## Roles

- **Maintainer:** Yuval Kremer, Kremer ICS Academy. Final decision on scope,
  removal and any public announcement.
- **Reviewer:** the person or agent named in each entry's `Reviewer` metadata.
  The reviewer is responsible for the factual claims in that entry, not only
  for its formatting.
- **Contributors and AI agents** may draft, but a draft is not reviewed
  knowledge until its claims have been checked as described below. AI output
  is never presented as verified fact on its own.

## The core rule

**What is not verified does not enter; what stops being verifiable is removed.**

- Every factual claim that depends on a standard, product, incident, statistic,
  lifecycle date or vendor capability must be checked against a primary source:
  the standard's official catalogue or text, the manufacturer's official
  documentation, a government or regulator publication, or the original
  incident report.
- Secondary sources may support interpretation, but they do not upgrade a
  claim to fact. If only a secondary source exists, the claim is attributed
  as such, narrowed, or omitted.
- Uncertain claims are not left in the repository with a hopeful note. They
  are verified, rewritten to what the source actually supports, or removed.
  An entry that cannot stand without unverified claims is removed entirely,
  even if that reduces the entry count.
- Field experience and professional interpretation are welcome and valuable,
  and must be labelled as such, separated from verified requirements.

## Sources

- Cite sources in every entry under a `Sources` or `References` heading, with
  enough detail for a reader to find and check them.
- **Paid standards** (for example IEC and ISA standards that are not freely
  published): verify title, edition, scope and status against the official
  catalogue only. Never copy standard text, and never claim a clause-level
  requirement that was not read in the licensed text. State this limit in the
  entry where it matters.
- **Vendor statistics** are attributed claims, never industry rates. Any
  number taken from a vendor report must name the vendor, the sample and the
  period, and must not be generalised beyond that sample. Numbers without a
  denominator or methodology are removed.
- **Vendor and product claims** (installed base, regional presence, roadmap,
  lifecycle) must come from the manufacturer's own official pages. Marketing
  superlatives are attributed or removed.
- Prefer stable global manufacturer pages over signed, expiring or
  country-specific links.

## Neutrality

- No purchase recommendations, no winner rankings, no marketing language.
- Vendor families are described by architecture, interfaces, lifecycle and
  engineering trade-offs, in comparable terms across vendors.
- Case studies are defensive and engineering-focused: what failed, which
  safeguards were missing, and what an engineer should do differently.

## Confidentiality and safety boundaries

Never publish, in any file:

- Internal information from the maintainer's employer or any customer or site,
  including project details, budgets, employee counts and asset inventories.
- Real network diagrams, IP addresses, hostnames, credentials, keys or
  personal contact details.
- Exploit instructions, offensive tooling collections, or instructions for
  bypassing safety systems or security controls.
- Copied copyrighted text from standards, manuals or paid training, or full
  paid workshop material.

If a suspected leak is found, stop pushing, remove the material, and report
it to the maintainer immediately without quoting the sensitive content.

## Language

English only, in every file, including the glossary, templates, scripts and
commit-facing documents. The automated quality check enforces this.

## Metadata

Every entry carries, at the top:

- `Area`, `Scope`, `Confidence`, `Last reviewed`, `Reviewer`
- A `Sources` or `References` section

`Last reviewed` is updated only when the entry was actually rechecked against
its sources, not when it was merely reformatted. `Confidence` states what the
entry is strong on and where its limits are.

## Double control before pushing

Every change passes two independent controls before it reaches `main`:

1. **Automated quality check:** `python3 scripts/check_quality.py` must pass.
   It verifies internal links, English-only content, required metadata,
   entry count against `README.md` and `index.json`, duplicate IDs and paths,
   missing files, and leakage warning terms.
2. **Human/agent review of the diff:** read the full diff, confirm no
   verified claim was removed by accident and no unverified claim remains,
   then push and read the result back from the remote repository.

A failing check blocks the push. Fix the cause; never weaken the check to
make a change pass.

## Weekly internal audit

Once a week the repository is audited as if by an external reviewer who did
not write it:

- All entries changed since the last audit, plus a rotating sample of older
  entries, so the whole repository is rechecked over time.
- Factual claims are re-verified against cited and independent primary
  sources. Wrong, exaggerated, outdated or unsubstantiated claims are
  corrected or removed under double control.
- Neutrality, leakage, metadata, internal links, source ageing and the
  unused-source pool are checked.
- The audit produces a written report. Entries or areas that remain weak are
  flagged for the maintainer's own review before any announcement or
  expansion that relies on them.

## Removing a claim or an entry

1. Identify the unsupported claim and try to verify it against a primary
   source. Record what was checked.
2. If it cannot be verified, remove or narrow it. If the entry depends on it,
   remove the entry, its index record and every link to it.
3. Update `README.md`, `ROADMAP.md`, section indexes and `index.json` counts
   in the same change.
4. Run the automated quality check, review the diff, push, and read back from
   the remote.
5. Note the removal and its reason in the audit report or commit message.
   Keeping the count up is never a reason to keep weak material.

## Announcements

Reaching a round number of entries is not, by itself, a reason to announce
the repository. Public announcement, invitations to collaborators and
promotional posts happen only on the maintainer's explicit decision, after
the current audit state is known.
