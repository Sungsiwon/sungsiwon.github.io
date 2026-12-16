> Disclosure: I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. This article is my personal summary based on research surveys and Korean government releases; it does not represent my employer's official position and does not discuss any vendor's pricing. The company I work for has previously taken part in government-funded manufacturing AI programs. This post does not endorse any specific program or vendor.

**A manufacturing AI proof of concept (PoC) checks, at small scale, whether AI can solve one defined problem better than an agreed baseline using your own data.** Keep the scope to one line, one product, one problem, and one metric. The timeline depends mostly on how much data you still need to collect. Cost is easier to compare when you split it into five parts: data, labeling, model, integration, and operation. Decide before you start how the PoC will move to the line if it succeeds.

Three terms to know first:

- **PoC**: confirms the technology works on your problem. The output is a decision basis.
- **Pilot**: runs on a real line for a limited period and scope.
- **Scale-up**: extends to other lines or plants. Korea's industrial policy now promotes reusing proven models in similar processes through fine-tuning.

<figure><img src="/assets/manufacturing-ai-poc-scope-cost.jpg" alt="A small robot measures a sprout with a ruler beside an hourglass and stepping stones leading to a machine" width="1280" height="720" loading="lazy"><figcaption>Measure small, then cross one stepping stone at a time</figcaption></figure>

## A scoping checklist

- **Target**: one line and one product, ideally where data already accumulates.
- **Problem**: one defect type or decision that people make today, not "improve quality overall."
- **Metric**: one or two, with a baseline measured the current way.
- **Data**: existing records plus only the extra collection you need. Make sure outcomes (labels) link to process data.
- **Success criteria**: target values, validation period, and stop conditions agreed in writing before the start.
- **Next step**: name the systems to integrate with and the person who will use the result every day.

## How long should it take?

There is no single answer. Look first at whether you need new data. If outcomes and process data are already linked, most of the time goes into cleaning and validation. If you must collect new data, you need enough production time for defects to actually show up. A 2022 systematic review of predictive quality (Tercan and Meisen) notes that many studies were built on small experimental datasets, often under 100 data points, which may not represent real production well. Cutting data to cut time makes the result harder to trust.

## Five cost buckets

1. Data collection and cleaning: extracting records, fixing gaps and units, adding sensors only where needed.
2. Labeling: people marking defects or causes. Reuse existing inspection records where possible.
3. Model development and validation: train, then validate on a period not used for training.
4. System integration: MES, equipment, and screens. Keep it minimal in the PoC, but fix the plan.
5. Operation and retraining: monitoring, and retraining when the process changes.

When comparing proposals, check that each bucket is covered. Also estimate your own staff time for interviews and label review.

## Why successful PoCs fail to reach the line

A survey of machine learning deployment case studies (Paleyes, Urma, and Lawrence, *ACM Computing Surveys*, 2022) found challenges at every stage: data management, model learning, model verification, and model deployment. Deployment brings its own problems: integration, monitoring, and updating models as data changes. Ethics, end users' trust, law, and security cut across all stages. In a factory, that means deciding during the PoC how results reach the MES, who notices when predictions drift, and who retrains the model when materials or products change.

Korea's Ministry of Trade, Industry and Resources made a similar diagnosis in November 2026. It noted duplicate investment, where a technology proven in one plant was redeveloped from scratch in another. It now promotes fine-tuning proven models for similar processes, plus a new return-on-investment evaluation system. The ministry reported that, across 38 best-practice cases among the 245 companies it supported, productivity rose 30.1% and defect rates fell 15.5%. These are best-case figures, so set your own targets against your own baseline.

## FAQ

### Q1. How should we scope a PoC?

**Narrow it to one problem that people judge today.** The goal is to fill in the six items of the scoping checklist above before you start.

### Q2. How long does it usually take?

**Before looking for a standard duration, check whether you need to collect new data.** If outcome (label) data and process data are already linked and stored, the time goes mainly into cleaning and validation. If you need to collect new data, you need enough production time for defects to show up. A 2022 review of predictive quality (Tercan and Meisen) notes that many studies were developed on small experimental datasets, often fewer than 100 data points, and may not represent real processes well. If you cut data to cut time, the PoC results become hard to trust.

### Q3. Why do successful PoCs fail to reach the actual line?

**Because deployment has its own challenges.** A survey of machine learning deployment case studies (Paleyes et al., *ACM Computing Surveys*, 2022) finds problems at every stage, from data management and model learning to verification and deployment. Deployment-stage challenges include integration with existing systems, monitoring, and updating models as data changes. Cross-cutting issues include ethics, end users' trust, law and security. In manufacturing terms, decide from the PoC stage how results connect to the MES, whether shop-floor workers trust and use them, and who retrains the model when the process changes.

### Q4. Do we need to buy a big platform from the start?

**Not at the PoC stage.** But even when you start with one problem, it helps to set up data storage and linking so the next problem can reuse it. In its AI factory expansion strategy announced in November 2026, Korea's Ministry of Trade, Industry and Resources said duplicate investment had occurred, with technology proven in one plant being redeveloped from scratch in another, and proposed reusing proven models by further training them for similar processes. A reusable data structure comes before a platform purchase.

### Q5. How do we find government support programs?

**Check the ministries' and agencies' calls directly.** In March 2026, the Ministry of Trade, Industry and Resources, the Ministry of Science and ICT and the Ministry of SMEs and Startups issued a joint call for 11 AX programs. Their release pointed applicants to the three ministries and to agencies including KIAT (Korea Institute for Advancement of Technology), KEIT (Korea Evaluation Institute of Industrial Technology), NIPA (National IT Industry Promotion Agency), NIA (National Information Society Agency) and the smart manufacturing innovation office (smart-factory.kr). In its November announcement, the trade and industry ministry also said it plans an "M.AX prescription" based on a diagnosis of each company's AX level, and a new return-on-investment (ROI) evaluation system. Calls change every year, so confirm eligibility and deadlines in the original notice.

*The company I work for has previously taken part in government-funded manufacturing AI programs. This post does not endorse any specific program or vendor.*

### Q6. What does it look like step by step?

1. Choose one problem people judge today, and measure the current baseline.
2. Check whether outcome and process data are linked, and how much more you need.
3. Agree on the metric, target, validation period, and stop conditions.
4. Compare proposals across the five cost buckets plus internal staff time.
5. Run the PoC and evaluate on a period not used for training.
6. Before the pilot, confirm integration targets, the daily user, and who owns retraining.

The original Korean post: https://blog.naver.com/sangza40/224511459999

## Sources
- Paleyes, Urma, Lawrence, "Challenges in Deploying Machine Learning: a Survey of Case Studies," *ACM Computing Surveys* (2022), doi:10.1145/3533378, arXiv:2011.09926: https://arxiv.org/abs/2011.09926
- Tercan, Meisen, "Machine learning and deep learning based predictive quality in manufacturing: a systematic review," *Journal of Intelligent Manufacturing*, published online 2022-05-28: https://link.springer.com/article/10.1007/s10845-022-01963-8
- Ministry of Trade, Industry and Resources (Korea), AI Factory diffusion strategy (2026-11-03, Korean): https://www.korea.kr/briefing/pressReleaseView.do?newsId=156787789
- Ministry of Trade, Industry and Resources (Korea), joint AX program notice (2026-03-12, Korean): https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/171583/view

*I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. Views are my own.*
