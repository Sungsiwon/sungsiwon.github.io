> Disclosure: I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. This article is my personal summary based on pages published by public agencies and research institutions; it does not represent my employer's official position.

**Open data for practicing manufacturing AI is available in Korea from KAMP (Korea AI Manufacturing Platform), AI Hub, and the Public Data Portal, and internationally from sources such as the UCI Machine Learning Repository and the U.S. National Institute of Standards and Technology (NIST).** KAMP, run under Korea's Ministry of SMEs and Startups, offers 50 free manufacturing AI datasets by industry and process. A catalog file on the Public Data Portal lets you browse them by industry and purpose first. Treat public data as practice. It does not replace your own factory's data.

Three terms to know first:

- **Dataset**: process variables (inputs) and outcomes (such as quality pass/fail) organized for training AI.
- **Guidebook**: the analysis walkthrough that comes with each KAMP dataset, showing which variables were used to predict what.
- **Terms of use**: these differ by dataset. Check whether modification is allowed, whether attribution is required, and whether you must apply for approval.

<figure><img src="/assets/open-manufacturing-ai-datasets.jpg" alt="A small robot and a learner open a wooden chest of colorful cards on a table, with boxes on shelves behind them" width="1280" height="720" loading="lazy"><figcaption>Public data is a treasure chest for practice. Read the terms before you open it</figcaption></figure>

## Five places to look (checked 2026-12-17)

- **KAMP (kamp-ai.kr)**: run under the Ministry of SMEs and Startups. It has 50 manufacturing AI datasets with guidebooks covering injection molding, welding, heat treatment, die casting, surface treatment, food, cosmetics, textiles, and more. Most are CSV (43), with a few image and audio sets. Per the catalog, all 50 allow modification.
- **Public Data Portal (data.go.kr)**: hosts the catalog file "50 Manufacturing AI Datasets" (reference date 2026-11-26). It lists industry, purpose, process, description, format, terms, and download link for each dataset. By purpose: 18 quality assurance, 10 process optimization, 4 supply chain, 4 resource optimization, and others.
- **AI Hub (aihub.or.kr)**: run by Korea's National Information Society Agency (NIA). One example is an SMT process multimodal dataset that pairs inspection images with sensor data, with 51,355 labels (built 2025, updated June 2026). Only Korean nationals can apply, and downloads require approval.
- **UCI Machine Learning Repository, SECOM**: semiconductor process data with 1,567 records, 591 features, and 104 fails, plus missing values. Donated in 2008 and licensed CC BY 4.0, so attribution is required.
- **NIST AM Bench**: benchmark measurement data for additive manufacturing (metal and polymer 3D printing) from the 2018, 2022, and 2025 rounds. All data is permanently archived for public use.

## KAMP is changing

In October 2026, the Ministry of SMEs and Startups announced it will upgrade KAMP into "Manufacturing AI 24." The new platform will support a cycle running from data collection and standardization, to treating data as an asset, to AI model development, to reapplying models on the shop floor. A February 2026 ministry statement said an IT strategy plan would be drawn up this year, with the actual build planned for 2027. Menus and pages may change.

## Can public data shorten development?

It speeds up practice and model exploration, but it cannot replace validation in your own plant. A 2022 systematic review of predictive quality (Tercan and Meisen) notes that many studies were built on small experimental datasets that may not represent real production. Data from another factory, with different machines, materials, and habits, is even further from yours. Use public data as a rehearsal for variable selection, preprocessing, and evaluation.

## FAQ

### Q1. Where can I find public datasets for learning manufacturing AI?

**For data similar to Korean industries, try KAMP; for image data, AI Hub; for international comparison and practice, UCI and NIST.** The list file "50 manufacturing AI datasets" from the Korea Technology and Information Promotion Agency for SMEs, on Korea's Public Data Portal, gives each dataset's industry, purpose, process, content, type, terms of use and download link. By purpose, there are 18 for quality assurance, 10 for production process optimization, 4 for supply chain optimization and 4 for resource optimization, among others, built between 2020 and 2022.

### Q2. What is KAMP?

**A manufacturing-specific AI platform run by Korea's Ministry of SMEs and Startups.** The KAMP website describes it as a cloud platform that offers manufacturing AI datasets, AI analysis tools, best-practice cases and training content together. In its October 2026 strategy for spreading physical AI in SME manufacturing, the ministry said it would upgrade KAMP into "Manufacturing AI 24" to build a cycle of data collection and standardization, turning data into assets, developing and improving AI models, and re-applying them on site. A February 2026 explanatory note said an information strategy plan (ISP) would be drawn up this year, with actual construction in 2027. In other words, the KAMP screens and menus you use now may change.

### Q3. We don't have our own factory data yet. Can we practice with similar data?

**Choosing data from the same industry and process is a good way to get a feel for which variables to collect.** For example, the KAMP list includes datasets for injection molding, welding, heat treatment, die casting, pressing, plating and surface treatment, food sterilization and packaging, cosmetics mixing, and textile dyeing. Matching a guidebook's variable list against your own equipment list shows what data you actually need to collect.

### Q4. How do I check the license of public data?

**Check in three steps.** (1) The terms of the list or platform (for example, "content modification allowed" in the KAMP list). (2) The terms on each dataset's page (for example, AI Hub accepts applications only from Korean nationals and allows download after approval). (3) Attribution requirements (for example, UCI SECOM is under CC BY 4.0, so you must credit the creators and source). Commercial use, redistribution, and publication in papers or portfolios vary by dataset, so it is a good habit to record the date you checked and the terms in your project documents.

### Q5. Does using public data shorten AI development?

**It speeds up practice and the search for candidate models, but it cannot replace validation in your own factory.** The 2022 systematic review of predictive quality by Tercan and Meisen notes that many studies were developed on small amounts of experimental data and may not represent real processes well. Data from another factory, with different equipment, materials and work methods, is even less representative. Use public data as a rehearsal for choosing variables, preprocessing and evaluation, and make real decisions with your own data.

### Q6. What order should I follow for a portfolio project?

1. Pick one problem: defect classification or quality-value regression.
2. Read the guidebook, variable descriptions, label definitions, and terms of use first.
3. Check missing values, defect ratios (SECOM has 104 fails among 1,567 records), and time order.
4. Build a simple baseline before trying complex models.
5. Evaluate on data not used for training, ideally later in time.
6. In your conclusion, write down what more you would need to use the model in a real factory.

The original Korean post: https://blog.naver.com/sangza40/224520559636

## Sources
- Public Data Portal (Korea), "50 Manufacturing AI Datasets" catalog, Small and Medium Business Technology Information Promotion Agency (reference date 2026-11-26, Korean): https://www.data.go.kr/data/15089213/fileData.do
- KAMP, Korea AI Manufacturing Platform (Korean): https://www.kamp-ai.kr/
- Ministry of SMEs and Startups (Korea), SME manufacturing physical AI strategy (2026-10-29, Korean): https://www.mss.go.kr/site/smba/ex/bbs/View.do?bcIdx=1072107&cbIdx=86
- Ministry of SMEs and Startups (Korea), statement on the AI manufacturing platform (2026-02-20, Korean): https://www.gov.kr/portal/ntnadmNews/4650443
- AI Hub, NIA, SMT process multimodal dataset (Korean): https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&dataSetSn=71900&topMenu=100
- McCann, Johnston, "SECOM" dataset, UCI Machine Learning Repository (2008, CC BY 4.0): https://archive.ics.uci.edu/dataset/179/secom
- NIST, "Additive Manufacturing Benchmark Test Series (AM-Bench)": https://www.nist.gov/ambench
- Tercan, Meisen, *Journal of Intelligent Manufacturing* (published online 2022-05-28): https://link.springer.com/article/10.1007/s10845-022-01963-8

*I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. Views are my own.*
