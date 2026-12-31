---
name: assess-ot-remote-access
description: Assess vendor, integrator or engineer remote access into an OT environment against IEC 62443 zones-and-conduits principles, producing a gap list and remediation plan. Use when approving a new remote-access path, reviewing an existing one, or after a vendor asks for permanent access. Defensive assessment only; never use to design unauthorized access.
---

# Assess OT remote access

- **Area:** skills
- **Scope:** Assess vendor, integrator or engineer remote access into an OT environment against IEC 62443 zones-and-conduits principles, producing a gap list and remediation plan.
- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Decide whether a remote-access path into OT is controlled or is an open door. The output is a gap assessment with evidence and a remediation plan ordered by risk, so the site can approve, approve with conditions, or refuse with reasons.

## When not to use this skill

- Anyone asks how to reach an OT system without authorization, bypass a firewall, or hide access. Refuse; this skill is defensive only.
- An active incident is suspected. Switch to [`investigate-ot-incident`](../investigate-ot-incident/SKILL.md) and escalate.
- The architecture is unknown and no diagram or description can be provided. Stop and ask; assessing an imagined network produces fiction.

## Inputs to request

Mandatory:

- Architecture description: where the remote user starts, every hop to the target system, and which zones and conduits are crossed. A sanitized diagram description is enough; no real addresses.
- Who connects: named individuals or a company account, how identity is proven, and whether multi-factor authentication is enforced.
- When access is possible: always-on, time-windowed, or enabled per session by the site.
- What the session can reach and do: view only, engineering workstation, direct controller access, file transfer.

Desirable: session logging and recording, jump host details, account lifecycle (joiner/leaver), vendor contract security clauses, target security level if the site uses IEC 62443 SL-T.

Never request real IP addresses, credentials, firewall rulesets with addresses, or network diagrams of a real site for an external AI tool. Work from a sanitized description.

## Workflow

1. **Draw the path in words.** Entry point, conduit crossings, landing zone, target. Place each hop on the Purdue level model (see [`purdue-model-ics-architecture-and-risk.md`](../../ot-cybersecurity/purdue-model-ics-architecture-and-risk.md)): a session should terminate in the industrial DMZ (Level 3.5) and reach only named Level 3 or below targets from there; any hop that skips levels — business or internet directly to Levels 0-2 — is the headline finding, as is a lab, cloud connector or vendor modem that bypasses the IDMZ.
2. **Identity test.** Named person, unique account, MFA, site-approved enrollment. Shared vendor accounts fail. Ask how access ends when a person leaves the vendor.
3. **Authorization test.** Who at the site approves a session, is approval per session or permanent, and can the site terminate a live session? Always-on vendor VPN with no site switch is a critical gap.
4. **Least-reach test.** From the landing point, what else is reachable besides the intended target? Flat reachability into the control network converts one vendor compromise into a plant compromise.
5. **Session control test.** Time limits, idle timeout, file-transfer control, clipboard and drive mapping, malware scanning of transferred files.
6. **Visibility test.** Are sessions logged with who, when, from where, and what changed? Are logs reviewed or merely stored? Engineering changes made remotely must land in management of change.
7. **Score against the target.** Map gaps to IEC 62443 zone/conduit thinking: the conduit must enforce identity, authorization, least reach and logging. Produce remediation ordered by risk reduction per effort, with interim compensating measures if the path must stay open.

## Output format

```text
Remote-access assessment: <vendor/purpose, target system type>
Verdict: approve / approve with conditions / refuse until remediated
Path summary: <entry -> conduit -> landing -> target>
Gaps:
  [critical] <gap> - evidence: ... - risk: ... - remediation: ...
  [major] ...
  [minor] ...
What is already controlled: <strengths to keep>
Interim measures if access continues: <time window, supervision, logging review>
Owners and next steps: <action, owner, due condition>
Missing information: <unknowns that limit the verdict>
```

## Common failure modes this skill must catch

- Vendor cellular modem or TeamViewer-style tool installed on an engineering workstation, invisible to IT and OT security.
- Shared account with a password known by a whole vendor team, unchanged for years.
- Permanent VPN terminating inside the control zone with flat network reach.
- Remote sessions with no logging, so nobody can reconstruct what changed.
- Access granted for a project and never revoked after commissioning.
- MFA on the VPN but a shared, always-logged-in jump host behind it.
- Cloud vendor platform adopted for convenience without data classification, exit plan or loss-of-connectivity behaviour.
- Remote path approved with no monitoring coverage at its landing conduit, so sessions are authenticated but invisible.

## Worked example

Input: vendor requests permanent VPN to a packaging line PLC network, shared account, MFA offered, access always on, landing directly on the line network.

Expected output summary: verdict refuse until remediated; critical gaps: shared identity, always-on path, direct landing in control zone with flat reach; remediation: named accounts with MFA, site-enabled time windows, landing on a jump host in an industrial DMZ with reach limited to the line, session logging reviewed by the site; interim measure: enable the tunnel only during agreed support windows with an operator present.

## Quality checks

- [ ] The full path was traced, not just the entry point
- [ ] Identity, authorization, least reach and logging each tested explicitly
- [ ] Verdict follows from evidence; unknowns are listed, not assumed safe
- [ ] Remediation is ordered and owned, with interim measures
- [ ] No real addresses, credentials or site diagrams were requested or recorded

## Safety boundaries and escalation

- Defensive assessment only. Never provide instructions to bypass access controls or conceal access.
- A path that can reach safety systems or defeat interlocks is escalated immediately to the responsible engineer and OT security owner.
- Approving remote access is a site decision. This skill informs it; it does not grant it.

## References

- [`remote-access-and-vendors.md`](../../ot-cybersecurity/remote-access-and-vendors.md): single controlled door, jump host, identity and session discipline
- [`iec-62443.md`](../../standards/iec-62443.md): zones, conduits and security levels
- [`ot-asset-inventory.md`](../../ot-cybersecurity/ot-asset-inventory.md): knowing what a session can reach starts with inventory
- [`purdue-model-ics-architecture-and-risk.md`](../../ot-cybersecurity/purdue-model-ics-architecture-and-risk.md): Purdue levels, IDMZ termination and adjacent-level conduit rules
- [`supervisory-and-control-networks.md`](../../control-systems/supervisory-and-control-networks.md): traffic classes and conduit discipline that remote access must not bypass
- CISA et al., "Primary Mitigations to Reduce Cyber Threats to Operational Technology" (2025): secure remote access with phishing-resistant MFA, least privilege, dormant-account removal and segmentation. https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
