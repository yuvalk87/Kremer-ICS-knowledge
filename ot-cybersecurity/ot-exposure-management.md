# OT Exposure Management: From 111,000 Vulnerable Devices to the 3,800 That Matter in Claroty's 2025 Sample

- **Area:** OT cybersecurity
- **Scope:** How to prioritize OT remediation when the vulnerability list is far longer than the maintenance windows: combining known exploited vulnerabilities, ransomware linkage and insecure internet connectivity into an exposure funnel, and running the scoping, discovery, prioritization, validation and mobilization cycle. Defensive only; no exploit detail.
- **Standard or source edition:** Claroty Team82, "State of CPS Security 2025: OT Exposures" (2025), an analysis of more than 940,000 OT devices across 270 organizations in manufacturing, logistics and transportation, and natural resources. Guidance here is paraphrased and synthesized; figures should be cited to Claroty, not to this entry.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium
- **Reviewer:** Kremer ICS Academy

## Summary

Counting critical CVEs is a poor way to run OT security. The list is enormous, and patching at that scale would consume outage windows needed for other work. Exposure management asks a narrower question: which devices combine a vulnerability that is actually being exploited, a link to ransomware activity, and a connection an attacker can actually reach? In Claroty's 2025 dataset that funnel shrank more than 111,000 devices with known exploited vulnerabilities down to about 3,800 devices, 0.4 percent of the sample. That is a list a plant can work through. The rest of the program is a cycle: scope to the processes that matter, discover what is really connected, prioritize by exploitability and business impact, validate that the attack path exists, and mobilize the fix into normal engineering workflow.

## Key concepts

### The exposure funnel

Claroty analyzed more than 940,000 OT devices in 270 organizations. The headline numbers, in funnel order:

- **12 percent of sampled devices** carried at least one known exploited vulnerability (KEV), more than 111,000 devices. Forty percent of sampled organizations had such assets insecurely connected to the internet.
- **7 percent of sampled devices** carried KEVs linked to known ransomware samples and actors; 31 percent of sampled organizations had those assets insecurely connected.
- Combining all three conditions, KEV plus ransomware linkage plus insecure internet connectivity, left about **3,800 devices, 0.4 percent** of the sample.

Two structural facts explain the top of the funnel. More than a quarter of KEVs are associated with Windows, and HMIs and engineering workstations are Windows machines, so ordinary IT vulnerabilities land directly in the control room. And insecure connectivity is common: devices connected straight to the internet, with public addresses that scanning services can map, rather than behind a controlled remote access path.

Sector detail in the same Claroty sample shows where the counted risk concentrated. Among sampled manufacturing devices, 96,387 (13 percent) had confirmed KEVs, 65,473 (9.1 percent) had KEVs linked to ransomware, and 3,269 devices (0.5 percent) combined ransomware-linked KEVs with insecure connectivity, present in 43 percent of sampled manufacturing organizations. Sampled natural resources devices showed a smaller device count but the highest combined percentage in the sample, 0.7 percent. Sampled logistics and transportation devices had far fewer KEV-bearing devices, 1.6 percent; the sample alone does not establish whether that reflects asset mix, security posture, or both.

### The risk is not theoretical

More than 12 percent of sampled organizations in Claroty's 2025 research had OT assets communicating with malicious domains: 14 percent of sampled manufacturing organizations, 13 percent of sampled logistics and transportation organizations, and 12 percent of sampled natural resources organizations. Whatever the explanation in each case, misconfiguration, compromised host or stray software phoning home, a control network asset talking to a known-bad destination is a finding that deserves an owner and a date, not a shrug.

### Remote access tool sprawl

Connectivity risk is not only direct internet exposure. Claroty's earlier research (September 2024, cited in the 2025 report; sample size not stated in this entry) found 55 percent of the organizations in that research running four or more remote access tools in the OT environment and 33 percent running six or more. In that same research, 79 percent of organizations had more than two non-enterprise-grade remote access tools installed on OT devices. These are shares of that research sample, not of all organizations. Every additional tool is another account store, another update cycle nobody owns, and another path that bypasses the one controlled front door. Consolidation is a security control, not housekeeping.

### Why CVSS alone misleads in OT

A CVSS score describes a flaw in the abstract. It does not know whether the vulnerable service is enabled, whether the device is reachable, whether an exploit exists, or what happens to the process if the device falls. A CVSS-driven program therefore spends scarce outage time on unreachable criticals while a medium flaw on an internet-facing gateway waits. Exposure management adds the missing context: known exploitation, ransomware linkage, reachability, misconfiguration such as default credentials, end-of-life status, and the business impact of the process the asset serves.

## Practical guidance

### Run the five-phase cycle

1. **Scoping.** Start from critical business processes, a production line, a utility service, a loading terminal, and the assets those processes depend on. Scoping by business impact shrinks the denominator to what must be inspected continuously, instead of treating every device as equal.
2. **Discovery.** Build the inventory for the scoped assets with enough detail to prioritize: device type, firmware, operating system, network location, connectivity path, owner. Passive collection first; active probing only where it is safe and approved. An inventory by itself does not reduce risk, but nothing else works without it.
3. **Prioritization.** Rank by combined exposure: KEV status, ransomware linkage, internet reachability, default or weak credentials, end-of-life software, privileged access, and process criticality. The top of the list should be small enough to finish.
4. **Validation.** Confirm the attack path is real before spending downtime. Ports may be closed, a firewall may already block the route, the vulnerable service may be disabled. Validation separates genuine exposure from scanner noise and protects credibility with operations.
5. **Mobilization.** Put the fix into existing engineering workflow: work orders, maintenance windows, password change campaigns, network change requests. Track to completion with an owner and a date. A finding without a work order is a wish.

### Fix connectivity before patching deep assets

- Find every OT device reachable from the internet, directly or through a forgotten port forward, cellular modem or vendor tool. Block the connection or move it behind the controlled remote access path with MFA.
- Consolidate remote access tools to one managed solution. Remove the rest, including the ones installed for a single commissioning job years ago.
- Segment so that a compromised HMI or workstation cannot reach every controller, and so enterprise compromise does not become control network compromise.

### Work the funnel, then widen it

- Clear the combined-exposure list first: KEV plus ransomware linkage plus reachability.
- Then address KEVs on reachable assets, default credentials everywhere, and end-of-life systems that can no longer be patched, using compensating controls where replacement must wait.
- Re-run discovery after each maintenance window. Exposure is a moving target: new devices, new vendor connections and new KEVs appear continuously.
- Report progress in funnel terms leadership understands: how many devices combine exploitation, ransomware linkage and reachability, and how that number moves each quarter.

### Treat malicious-domain communication as an incident lead

- Alert on OT assets resolving or contacting known malicious domains, and investigate to a conclusion: compromised host, misconfigured software, or false positive. Close the loop either way.

## Common mistakes

- Reporting the raw CVE count to management. It always grows, it cannot be patched to zero, and it hides the small set of exposures that actually endanger the process.
- Patching by CVSS order while internet-facing devices with exploited flaws wait for the same outage window.
- Building an asset inventory and stopping there. A catalog does not drive down risk; prioritization, validation and mobilization do.
- Adding a new remote access tool for each vendor and project until nobody can list the paths into OT. Tool sprawl is exposure.
- Assuming an air gap. In Claroty's 2025 sample, insecure internet connectivity of vulnerable assets was present in a large minority of sampled organizations. Verify from the outside.
- Validating nothing: sending operations a list full of unreachable findings, then wondering why the next list is ignored.

## Field experience

Field experience, not a standard requirement: the funnel argument is what gets engineering time approved. "We have 40,000 vulnerabilities" produces a shrug; "these eleven devices are reachable, exploited in the wild and tied to ransomware, and here is the work order for each" produces a maintenance window. The same applies to remote access: every plant has a vendor tool nobody remembers installing, and removing it is usually free. Protect the process first, and spend the scarce outage hours where exploitation, reachability and consequence overlap.

## Limits and open questions

- This entry synthesizes one vendor's research report. Claroty sells exposure management and related products; its dataset covers its own customer environments in three sector groupings, which is large but not a representative sample of all industry.
- Percentages describe Claroty's analyzed sample in 2025, except the remote access tool figures, which come from Claroty's September 2024 research as cited in the 2025 report, with sample size not stated here. KEV catalogs, ransomware linkage and connectivity change continuously; recompute against your own inventory rather than quoting sample rates as your risk.
- The report's sector figures reflect asset mix as well as security posture. Low KEV counts in logistics and transportation should not be read as low risk without local data.
- Exposure management prioritizes remediation; it does not replace segmentation, monitoring, backup and response. A well-prioritized patch list on a flat, unmonitored network is still a flat, unmonitored network.

## Sources

- Claroty Team82, "State of CPS Security 2025: OT Exposures", 2025. https://claroty.com/resources/reports/state-of-cps-security-ot-exposures-2025
- CISA, Known Exploited Vulnerabilities Catalog. https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- ISA/IEC 62443 series, security for industrial automation and control systems. Cited without a URL here; verify current parts and editions with ISA.
