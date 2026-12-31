# Yokogawa / ENEOS Materials: reinforcement-learning AI in direct control of a distillation column

- **Area:** AI / control systems / case studies
- **Scope:** What the participating companies announced about a field test and subsequent formal adoption of autonomous control AI on one distillation column at one chemical plant in Japan: the announced dates and duration, the described introduction path, and the formal-adoption announcement. Company-reported performance outcomes are not reproduced as findings in this entry.
- **Date or period:** As announced by the companies: project August 2020 – February 2022; a continuous autonomous-operation period of 17 January – 21 February 2022 (35 days, 840 hours); the field test then resumed after a scheduled maintenance shutdown and, per the companies, continued for almost an entire year in total, leading to formal adoption announced 30 March 2023.
- **Industry:** Chemicals (elastomers / synthetic-rubber raw materials).
- **System or process:** Distillation column separation of two substances with similar boiling points (not named in the primary releases), described by the companies as previously controlled manually by experienced operators; Yokogawa CENTUM VP integrated production control system with Factorial Kernel Dynamic Policy Programming (FKDPP) reinforcement-learning AI.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium for what the companies announced — dates, duration, formal adoption and the described introduction path, which are primary-source statements of the companies' own announcements. No confidence is claimed for performance outcomes: those figures are company-reported without independent audit in the cited sources and are omitted from this entry as unverified.
- **Reviewer:** Kremer ICS Academy

> **Evidence status, stated plainly:** everything below comes from joint press releases by the participating companies (Yokogawa with JSR in 2022; ENEOS Materials with Yokogawa in 2023) and the academic work they cite. No independent external audit of the announced run, the subsequent operation or any performance figure was found in the sources reviewed for this entry. This entry therefore records the announced timeline, the described staging and the adoption decision, and does not present company-reported results as verified findings.

## What happened

**The control problem, as the companies describe it.** In the distillation operation described, operators had to judge valve operation manually to hold liquid level in the column at an appropriate value while using waste heat as the heat source, keeping product quality within specification. According to the companies, this combination — level, quality, yield and energy saving under disturbances such as rain, snow and sudden atmospheric-temperature changes — was beyond the existing proportional-integral-derivative (PID) control and advanced process control (APC), so experienced personnel performed the control by hand.

**The technology, as Yokogawa describes it.** FKDPP is a reinforcement-learning algorithm Yokogawa states it jointly developed with the Nara Institute of Science and Technology (NAIST) in 2018. Yokogawa defines its "autonomous control AI" as AI that deduces the optimum control method independently and is intended to handle, to a certain extent, situations it has not previously encountered. Unlike an advisory system, the described design had the AI directly set the manipulated variables — the control outputs — rather than only recommending setpoints to operators.

**How it was introduced, per the 2022 release.** The release describes a staged path, and the staging is the most transferable part of the case:

1. A plant model was built in a simulator (Yokogawa OmegaLand) from design information for the plant, and the FKDPP model learned in simulation.
2. The model was assessed against past operating data (stability, behaviour when problems occurred) and then against real-time data (stability, product quality, and whether veteran operators were satisfied with the AI's control instructions).
3. Only then was it connected to the real plant, integrated with the CENTUM VP system. The release describes existing interlocks and other safety functions, cooperation with emergency shutdown (ESD) and fire-and-gas (F&G) systems, and planned responses and an established system for dealing with AI-system malfunctions. This entry does not treat that description as independent verification that safety was achieved; it records the safeguard arrangement the companies say was in place.

The companies state the initiative was selected for the Japanese Ministry of Economy, Trade and Industry's 2020 Projects for the Promotion of Advanced Industrial Safety subsidy program. Per the release, JSR provided the plant, detailed plant information, challenge definition, engineering connection to CENTUM VP and safety/validity evaluation; Yokogawa provided planning, AI system construction, connection engineering and maintenance.

**The announced 35-day run.** The companies announced that from 17 January to 21 February 2022 the AI controlled the column continuously for 35 days (840 hours). Performance outcomes for that run were published by the companies; they are not reproduced here because the cited sources contain no independent audit, raw data or baseline methodology by which to verify them.

**Ownership change and the subsequent test period.** ENEOS Materials was formed on 1 April 2022 through the sale of JSR's elastomers business unit to ENEOS Corporation, so the plant and the project continued under ENEOS Materials. Per the 2023 release, after a scheduled shutdown for maintenance and repairs, the field test resumed and continued to the March 2023 announcement — described by the companies as almost an entire year of controlling the distillation column in total. Benefit claims published for that period are likewise not reproduced here as findings, for the same reason: no independent verification was found in the cited sources.

On 30 March 2023 ENEOS Materials and Yokogawa announced formal adoption of FKDPP for use at the plant. ENEOS Materials said it would look into applying the AI to other processes and plants. The adoption announcement is a primary-source fact about the companies' decision; it is not, by itself, independent evidence of the performance that motivated it.

## Why it matters

- It is a documented company announcement of AI in **closed-loop, direct manipulation** of a real chemical process — not offline optimisation, not advisory setpoints — with an announced continuous period of 840 hours, a described continuation across a maintenance shutdown, and a subsequent formal-adoption decision by the owner and vendor.
- Per the companies, the target was an operation where conventional automation had not removed the human: a multivariable, disturbance-sensitive duty with conflicting objectives (quality and yield versus energy). Choosing such a target, rather than an already-stable loop, is a design choice worth noting independently of any reported result.
- The described introduction path — simulator training, validation on historical and real-time data, operator review of AI instructions, then closed loop inside existing interlocks and safety systems — is a reusable template for how such systems can be brought to a plant without making the AI the safety barrier.
- The case also shows the limit of press-release evidence: an adoption decision and a timeline can be recorded from primary sources, while outcome claims from the same sources remain unverified until audit data, baselines or independent evaluation are published.

## Factors described in the cited releases

- A narrowly scoped problem: one column, a defined objective set (level, quality, yield, waste-heat use), and an existing DCS with interlocks, ESD and F&G cooperation described as already in place.
- Simulation-first development: the model is described as learning against a plant simulator built from design information, not by experimenting on the live process.
- Staged validation including veteran-operator judgement of the AI's instructions before closed-loop operation.
- Joint owner–vendor execution over an announced 18-month project period (August 2020 – February 2022), with government subsidy support as stated by the companies, before the announced 35-day continuous run.
- Reward-function design incorporating process-control knowledge, which the NAIST professor quoted in the 2023 release identified as important; that is an attributed expert opinion in a company release, not an independently tested finding.

**Analysis (interpretation, not stated as fact by the sources):**

- The baseline described by the companies was manual control. Any future comparison of outcomes for this duty would need that baseline, its period and its operating conditions stated explicitly before figures could be compared with a well-tuned APC or with other plants.
- One column, one plant and one owner–vendor team cannot establish transfer cost or performance elsewhere, whatever the outcome at this site.

## Lessons for engineers

- **Pick the right first target:** a persistent manual operation with measurable objectives and rich instrumentation, where PID/APC demonstrably cannot close the loop — not a loop that already performs.
- **Train in simulation, validate in stages:** simulator → historical data → real-time shadow evaluation with operator review → closed loop. Do not skip the stage where operators judge whether the AI's moves make process sense.
- **Keep the AI inside the safeguards:** existing interlocks, ESD and F&G remain the protection layer, with planned responses for AI malfunction. AI may propose and, in a design like this, may manipulate — but only an independent safeguard may stop the process.
- **Scope every percentage:** require the footnote — baseline, boundary, period, production conditions — for any AI benefit claim, including your own, and treat figures without that footnote and without independent checking as unverified.
- **Plan evaluation across seasons and shutdowns:** judge autonomous control over seasonal variation and a maintenance turnaround, not only over an initial continuous run, and record the evidence for each period separately.
- **Define the fallback before the trial:** what happens on AI malfunction, sensor failure or out-of-envelope operation, who decides to revert to manual, and how that reversion is tested.

## What remains uncertain

- **No independent audit:** performance, quality and energy outcomes are company-reported. No raw operating data, third-party verification or peer-reviewed evaluation of the plant trial itself was found in the cited sources; the cited academic papers concern the FKDPP method and simulator studies, not an external audit of this installation. Outcome claims are therefore omitted from this entry rather than repeated.
- **Baseline methodology:** the releases do not publish the baseline period, production rates, feed composition or calculation method behind their published benefit figures, so those figures cannot be reproduced or compared with other plants from public information.
- **Exact scope of control:** the number of manipulated variables, sensors and constraints, the control execution interval, and the precise boundary between AI outputs and DCS functions are not disclosed in the primary releases.
- **Generality:** one column, one plant, one owner–vendor team, with subsidy support and an announced 18 months of project work. Transfer cost and performance on other processes are not established by this case.
- **Priority claims** in the releases rest on the companies' own survey work and on secondary research of publicly available resources, as the releases themselves state; this entry makes no priority claim.
- **Long-term operation after formal adoption** (model retraining, drift, incidents, expansion to other units) is not covered by the cited sources and would need newer primary reporting.

## Sources

- Yokogawa Electric Corporation and JSR Corporation, "In a World First, Yokogawa and JSR Use AI to Autonomously Control a Chemical Plant for 35 Consecutive Days," press release, 22 March 2022. https://www.yokogawa.com/au/news/press-releases/2022/2022-03-22/
- ENEOS Materials Corporation and Yokogawa Electric Corporation, "In a World First, Yokogawa's Autonomous Control AI Is Officially Adopted for Use at an ENEOS Materials Chemical Plant," press release, 30 March 2023 (ENEOS Materials site). https://www.eneos-materials.com/english/information/2022/20230330_01.html
- ENEOS Materials Corporation and Yokogawa Electric Corporation, same announcement, 30 March 2023 (Yokogawa site). https://www.yokogawa.com/vn/news/press-releases/2023/2023-03-30/
- Background method reference cited by Yokogawa: "Factorial Kernel Dynamic Policy Programming for Vinyl Acetate Monomer Plant Model Control," IEEE International Conference on Automation Science and Engineering, 2018. https://ieeexplore.ieee.org/document/8560593/
- Background simulator-study reference cited by Yokogawa: "Scalable Reinforcement Learning for Plant-wide Control of Vinyl Acetate Monomer Process," *Control Engineering Practice*, vol. 97, April 2020. https://www.sciencedirect.com/science/article/pii/S0967066120300186
