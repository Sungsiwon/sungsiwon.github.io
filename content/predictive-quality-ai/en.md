*Disclosure: I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. This article is my personal summary based on a 2022 systematic review, the NIST/SEMATECH statistics handbook, an IRDS white paper, and a Korean government release; it does not represent my employer's official position.*

**Predictive quality AI estimates product quality from process data, such as machine settings and sensor readings, before the product is inspected.** A 2022 systematic review by Tercan and Meisen defines predictive quality as the data-driven estimation of product quality based on process data, used as a basis for quality decisions such as adjusting process parameters to avoid rejects. Inspection checks what has already been made. Predictive quality looks ahead at what is being made.

Three terms to know first:

- **SPC (statistical process control)** tracks a quality characteristic over time on a control chart. When a point falls outside the control limits, usually ±3 sigma, or shows a nonrandom pattern, you look for the cause.
- **Predictive quality AI** learns the link between process data and measured quality, then estimates quality for parts that have not been measured.
- **Virtual metrology (VM)** is the semiconductor industry's term, defined in the SEMI E133 standard, for predicting post-process metrology values from process and wafer state information.

<figure><img src="/assets/predictive-quality-ai.jpg" alt="A small robot points ahead at parts on a conveyor before they reach the inspection camera, while a smooth wavy line passes between two dashed lines above" width="1280" height="720" loading="lazy"><figcaption>Before a part reaches inspection, process data may already tell you how it turned out</figcaption></figure>

## Four ways to know your quality

- **Full or sampling inspection**: real measured values and clear to interpret, but costly and after the fact. Its results become the training labels for AI.
- **SPC control charts**: simple, standardized, and the starting point for finding assignable causes. They watch values you have already measured, usually one or two variables at a time.
- **Predictive quality AI**: estimates quality before measurement and gives a basis for adjusting settings. It is weak outside its training data and degrades when the process changes.
- **Virtual metrology**: reduces metrology cost and cycle time and enables smarter sampling. It is a form of predictive quality, and its reliability needs ongoing management.

According to the NIST/SEMATECH e-Handbook, a control chart has a center line and upper and lower control limits. Points outside the limits, or nonrandom patterns within them, signal that you should investigate. SPC tells you whether a measured value looks unusual. Predictive quality estimates a value you have not measured yet. The two work together.

## What virtual metrology promises

The IRDS Virtual Metrology White Paper, published by NIST, cites the SEMI E133 definition: "prediction of post process metrology variables (either measurable or nonmeasurable) using process and wafer state information that could include upstream metrology and/or sensor data." It lists benefits including lower cost and cycle time, smarter dynamic sampling, support for run-to-run control, and prediction of values that are hard or impossible to measure directly.

## Why research has not become routine practice

Tercan and Meisen reviewed 81 publications from 2012 to 2021. They describe a four-step workflow: define the process and target quality, select and collect process and quality data, train a machine learning model, and use the estimates for decisions. Cutting and joining processes made up half of the studies. Of the studies that used real process data, 83% generated it through predefined experiments, and many datasets had fewer than 100 data points.

The review names three main challenges: sparse data, a lack of benchmark data, and few approaches for deploying robust solutions in real production. When processes change, for example with a new product, models trained on earlier data fit less well. The review points to transfer learning and continual learning as research directions.

## FAQ

### Q1. We already use SPC control charts. Do we still need predictive quality AI?

**They serve different purposes.** According to the NIST/SEMATECH e-Handbook, a control chart monitors quality routinely with a center line and upper and lower control limits (UCL and LCL). When a point falls outside the limits, or shows a nonrandom pattern even within them, you look for the cause. In other words, SPC tells you whether a measured value looks unusual. Predictive quality AI estimates quality that has not been measured yet from combinations of many process variables. The rarer or later the measurement of a quality characteristic, the more useful AI becomes.

### Q2. What is virtual metrology (VM)?

**It predicts metrology values from process data without actually measuring.** The IRDS Virtual Metrology White Paper, written with NIST researchers, cites the SEMI E133 definition and describes VM as predicting post-process metrology variables from process and wafer state information, including upstream metrology and sensor data. The main benefits it lists are lower cost and cycle time, smarter (dynamic) sampling, support for run-to-run control, and prediction of values that cannot be measured directly or non-destructively.

### Q3. What data are predictive quality models trained on?

**Process data (inputs) and quality measurements (labels), linked for the same product.** Tercan and Meisen's review describes predictive quality in four steps: (1) define the process and target quality, (2) select and collect process and quality data, (3) train the model, and (4) use the estimates for decisions. The 81 publications it covered (2012–2021) mainly used numerical data such as settings and sensor values, and 83% of the studies that used real process data generated it through predefined experiments.

### Q4. There is so much research. Why is it hard to use on the shop floor?

**Because of data and process change.** The same review notes that many studies were developed and evaluated on small amounts of experimental data, often fewer than 100 data points, and stay at the stage of showing potential. When a process changes, for example when a new product is introduced, existing models fit less well, and transfer learning and continual learning are being studied as answers. In its conclusion, the review names the lack of approaches for robustly integrating and deploying solutions in real production as a challenge. So a first application is safer on products whose process changes little, with inspection kept in place in case predictions are wrong.

### Q5. How is it different from vision inspection AI?

**Vision inspection looks at the finished result; predictive quality looks at the conditions that produce it.** The two are used together, at different points. Vision inspection results become labels for predictive quality models, and products that the predictive model flags as at risk can be inspected more closely.

### Q6. Where should we start?

**Pick one quality characteristic that is slow or expensive to measure, and follow these steps.** The starting order is as follows.

1. Pick one quality characteristic that is slow or expensive to measure, such as a destructive test done only on samples.
2. Link its results to the process settings and sensor data for the same lot or part number.
3. Define what the model should tell you that SPC and sampling do not.
4. Validate on a time period not used for training.
5. Run in parallel: keep inspection and record predicted and measured values side by side.
6. Once errors are stable, use predictions to adjust sampling or process settings.

In June 2026, Korea's Ministry of Trade, Industry and Resources listed improved quality-prediction accuracy for heat exchangers among the results of its industrial AI solution program.

## Sources
- Tercan, Meisen, "Machine learning and deep learning based predictive quality in manufacturing: a systematic review," *Journal of Intelligent Manufacturing*, published online 2022-05-28 (open access): https://link.springer.com/article/10.1007/s10845-022-01963-8
- NIST/SEMATECH e-Handbook of Statistical Methods, "What are Control Charts?": https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc31.htm
- Orji et al., "Virtual Metrology White Paper," International Roadmap for Devices and Systems (IRDS), 2018, NIST: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=924090
- Ministry of Trade, Industry and Resources (Korea), M.AX program launch (2026-06-23, Korean): https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/171952/view

*I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. Views are my own.*
