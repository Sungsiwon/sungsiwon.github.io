*Disclosure: I work at INTERX, a manufacturing AI company founded in 2020. This post is my personal summary of public research papers and government material, not an official company view.*

If you search for "AI in battery manufacturing," you will find plenty of promises. What is harder to find is a plain answer to a narrower question: in which steps of lithium-ion cell production has machine learning actually been studied, and where are the gaps?

The most useful single source I found is a 2023 mapping study in *Batteries & Supercaps* by Haghi and colleagues, "Machine Learning in Lithium-Ion Battery Cell Production: A Comprehensive Mapping Study." The authors screened the literature and analyzed 38 relevant studies. Below is what their mapping says, step by step.

<figure><img src="/assets/battery-process-ai.jpg" alt="A roller presses and smooths a thin sheet while smiling cylindrical battery cells line up on a conveyor and a small robot examines one with a magnifying glass" width="1280" height="720" loading="lazy"><figcaption>At each step, from rolling the electrode to checking each cell, AI is asked a different question</figcaption></figure>

The process chain, briefly

Cell production is usually described in two halves. **Electrode manufacturing** covers mixing the slurry, coating it onto foil, drying it, and calendering (pressing) it to the target thickness and porosity. **Cell assembly and finalization** covers stacking or winding, welding, electrolyte filling, and formation, the first controlled charge and discharge cycles.

## The work is concentrated in electrode manufacturing

Around 60% of the studies looked at electrode manufacturing, and 24% at cell assembly and finalization. Among individual steps, electrode coating was the most studied at 39%. Drying was the least, at only 5%.

That imbalance matters because the steps are tightly linked. Some 37% of studies looked at cross-process effects, and about 35% of those linked steps that are not consecutive, such as coating and calendering. The authors note that assuming the step in between (drying, for example) can simply be filtered out introduces uncertainty.

## What the models are predicting

Most of the work is supervised learning. About 39% of studies used product and process parameters to predict final cell characteristics. Another 26% focused only on intermediate product properties such as slurry viscosity, electrode mass loading, thickness and porosity. About 21% combined simulation models with machine learning.

Among cell characteristics, capacity after formation appeared in 47% of studies, and roughly a third studied cycle life. In terms of algorithms, tree-based models (including ensembles) were used in about 68% of studies and neural networks in 50%; for image-centered work, neural networks were the only model type used.

## Where the data comes from

This is the part I would pay most attention to before planning a project. Most data in these studies came from **pilot-scale** lines, followed by simulation and lab data. Only 18% used publicly available datasets. Around 53% of studies analyzing electrochemical cell characteristics were based on coin cells, and 40% evaluated multilayer pouch cells.

In other words, much of what we know comes from conditions that differ from continuous mass production. The authors themselves point to limited data and lower levels of digitalization in lab and pilot settings as a constraint.

## The under-studied steps

The mapping names two clear gaps. In electrode manufacturing, **drying** is under-represented. In assembly and finalization, **electrolyte filling and formation** are described as quality-critical steps that are also throughput bottlenecks, yet existing machine learning studies do not represent them thoroughly.

There are interesting single examples. One study used machine learning to reproduce electrolyte filling dynamics in three dimensions from simulation data. Another applied deep learning to eddy current measurements as an inline method for weld seam inspection, replicating what computed tomography images would show.

## Calendering: hybrid models

For calendering specifically, a 2025 critical review in the *Journal of Energy Storage* (Chen and colleagues, "Modelling of lithium-ion battery electrode calendering: A critical review") compares empirical models, numerical methods such as DEM and FEM, and machine learning. Its conclusion leans toward hybrid approaches that combine their strengths rather than picking one.

## What comes next, according to the authors

Haghi and colleagues see inline process control and optimization, using machine-learning process models together with optimization techniques, as a possible next step. They also flag documentation and interpretability of models as challenges to address before wider use in large-scale production.

## Takeaway

If you are deciding where to apply AI in a battery line, the research map is a useful starting point, but it is not a priority list. The most-studied step (coating) is not necessarily your biggest problem, and the least-studied steps (drying, filling, formation) may be where your line actually struggles. Start from your own bottleneck and your own data.

## FAQ

### Q1. What does AI in battery cell production mostly predict?

**It predicts the properties of the finished cell from process conditions and intermediate product properties.** According to the 2023 mapping study by Haghi and colleagues in *Batteries & Supercaps*, 39% of the 38 studies analyzed predicted cell characteristics from product and process parameters, and 26% dealt only with intermediate products (viscosity, electrode mass loading, thickness, porosity). 21% combined simulation with machine learning. Among cell characteristics, capacity after formation was analyzed in 47% of studies and cycle life in about a third.

### Q2. Why is there so much research on coating and so little on drying?

**The paper does not give a definitive reason, but it points out that the research data came mainly from pilot lines.** According to the same study, most data were generated at pilot scale, and only 18% of studies used publicly available datasets. About 53% of the studies on electrochemical characteristics were based on coin cells rather than production cells. The authors name drying, and electrolyte filling and formation, as relatively under-studied steps.

### Q3. Can't you just look at one process step?

**Battery production steps strongly affect each other, so more studies look at several steps together.** In Haghi et al. (2023), 37% of studies examined cross-process effects, and about 35% of those analyzed steps that are not consecutive (for example, coating and calendering). The authors note that ignoring the effect of an intermediate step, such as drying, introduces uncertainty into the results.

### Q4. What models are used for calendering?

**Empirical models, numerical methods (DEM, FEM) and machine learning are all used, and hybrids that combine them are recommended.** A 2025 review in the *Journal of Energy Storage*, "Modelling of lithium-ion battery electrode calendering: A critical review" (Chen and colleagues), compares the three approaches and proposes combined models that offset each other's weaknesses.

### Q5. How is AI used in cell assembly?

**There are examples such as weld inspection and electrolyte filling analysis.** Haghi et al. (2023) describe a study that analyzes eddy current measurements with deep learning as an inline weld seam inspection, in place of reading CT images, and a machine learning study that reproduces electrolyte wetting in three dimensions from simulation data. However, they find that filling and formation, though throughput bottlenecks and quality-critical, are not yet well covered by machine learning research. The authors see inline process control and optimization using machine-learning process models as a next step.

### Q6. What support is there in South Korea?

**The government names batteries as one of the sectors for industry-specific industrial AI.** On May 28, 2025, the Ministry of Trade, Industry and Energy announced an investment of KRW 478.7 billion across 445 industrial AI projects, including 44 "AI factory" projects worth KRW 62.7 billion, and said it would develop, apply and spread industrial AI models specialized for individual sectors such as biotech and batteries. It also said it would standardize industrial data and build large testbeds.


I wrote a longer Korean version with a process-by-process table here: https://blog.naver.com/sangza40/224508044287

## References
- Haghi S. et al., "Machine Learning in Lithium-Ion Battery Cell Production: A Comprehensive Mapping Study," *Batteries & Supercaps* 6(7), 2023. Open copy: https://wrap.warwick.ac.uk/id/eprint/175721/
- Chen et al., "Modelling of lithium-ion battery electrode calendering: A critical review," *Journal of Energy Storage* 123, 2025. https://doi.org/10.1016/j.est.2025.116702
- Ministry of Trade, Industry and Energy (Korea), press release via Korea Policy Briefing, May 28, 2025 (Korean). https://www.korea.kr/news/policyNewsView.do?newsId=148943783
