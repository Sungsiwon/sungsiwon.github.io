> Disclosure: I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. This article is my personal summary based on a 2026 review paper, the NIST/SEMATECH statistics handbook, and Korean government releases; it does not represent my employer's official position.

**Manufacturing process optimization AI learns the relationship between process settings, such as temperature, pressure, speed, and time, and quality outcomes. It then recommends settings that should give the quality you want.** Most approaches work in two steps. First, build a process model that predicts quality from settings. Second, run an optimization algorithm on that model to find the best settings (Paranjape et al., 2026).

Three terms to know first:

- **Process parameters** are any measurable inputs that affect the output: temperature, raw material quality, wire feed rate, and so on. Some you can control. Some, like ambient temperature, you cannot.
- **Offline optimization** sets good parameters before production starts. **Online optimization** keeps adjusting them during production as conditions change.
- **A process model** is a stand-in for the real process that you can test safely. It can be a simulation or a predictive model trained on design-of-experiments (DoE) data or historical production data.

<figure><img src="/assets/manufacturing-process-optimization-ai.jpg" alt="A small robot examines the knobs on a process control panel with a magnifying glass, with a dotted path leading to a hill topped by a star" width="1280" height="720" loading="lazy"><figcaption>When an expert's feel for the process becomes data, the path to better settings starts to show</figcaption></figure>

## Why not experiment on the real line?

A comprehensive review published in June 2026 in *Management and Production Engineering Review* covers shaping, forming, machining, joining, finishing, and chemical processes. It notes that training optimization algorithms directly on live processes is generally avoided because of the risk of production halts and waste. Instead, teams train process models on DoE data, orthogonal experiments, or historical data, and validate optimization on those models.

The same review found that online optimization, which adjusts parameters during production, accounts for only about 6–7% of the research focus. Fully automatic, real-time parameter control is still relatively rare even in the literature.

## How it compares with design of experiments

The NIST/SEMATECH e-Handbook describes design of experiments as planning experiments efficiently. You deliberately change process variables and observe the effect, so the data supports valid, objective conclusions. DoE usually fits empirical models with first- and second-order terms.

Process optimization AI does not replace DoE. It often uses DoE data. When many variables interact in complex ways, teams add machine learning process models. When each experiment is expensive, they may use Bayesian optimization. That method pairs a surrogate model with an acquisition function that picks the next point to test, balancing exploration and exploitation to reduce the number of costly runs (Kotthoff et al., 2021). Gaussian processes and random forests are common surrogate choices.

A simple way to compare the options:

- **Expert experience**: strong on context, but varies from person to person.
- **DoE**: efficient and interpretable, but each experiment costs time and material.
- **AI optimization (offline)**: handles many variables, but cannot be trusted outside the range of its training data.
- **AI optimization (online)**: reacts to changing materials and conditions, but needs equipment integration, guardrails, and monitoring.

## Should AI write settings straight to the machine?

Start with **recommend → human review → apply**. Before moving to automatic adjustment, put three things in place: allowed ranges with upper and lower limits, a way to roll back to the previous settings, and a log of every change.

Experienced operators remain essential. They know which variables matter and how far each one can safely move. In June 2026, Korea's Ministry of Trade, Industry and Resources said it is converting master technicians' know-how into data through a supplementary-budget program. Its 2027 budget proposal, announced in November 2026, includes a 2027–2031 R&D program on AI solutions that use tacit manufacturing knowledge.

## Reuse across similar processes

The ministry's November 2026 "AI Factory" diffusion strategy points to reusing proven models in similar processes through fine-tuning. Its example: a temperature prediction model for a steel reheating furnace applied to another company's similar heat-treatment process.

## Where to start

1. Pick one target, such as one defect type or one critical dimension.
2. List the variables with your experienced operators. Separate controllable from uncontrollable ones, and write down safe ranges.
3. Link setting records to inspection results by lot or part number.
4. Validate the process model on a period not used for training.
5. Trial recommended settings within limited ranges, after human review.
6. Measure the effect against a baseline defined the same way.

The full four-way comparison table and FAQ are in the original Korean post: https://sungsiwon.github.io/ko/manufacturing-process-optimization-ai/

## Sources
- Paranjape, Peterek, Schmitt, "Manufacturing Process Parameter Optimization: A Comprehensive Review and Research Directions," *Management and Production Engineering Review* 17(2), published 2026-06-30: https://doi.org/10.24425/mper.2026.1308
- NIST/SEMATECH e-Handbook of Statistical Methods, "What is experimental design?": https://www.itl.nist.gov/div898/handbook/pri/section1/pri11.htm
- Kotthoff, Wahab, Johnson, "Bayesian Optimization in Materials Science: A Survey," arXiv:2108.00002 (2021): https://arxiv.org/abs/2108.00002
- Ministry of Trade, Industry and Resources (Korea), M.AX program launch (2026-06-23, Korean): https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/171952/view
- Ministry of Trade, Industry and Resources (Korea), AI Factory diffusion strategy (2026-11-03, Korean): https://www.korea.kr/briefing/pressReleaseView.do?newsId=156787789

*I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. Views are my own.*
