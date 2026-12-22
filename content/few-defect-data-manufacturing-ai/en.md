> Disclosure: I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. This article is my personal summary based on peer-reviewed papers and official documentation; it does not represent my employer's official position and does not discuss specific products.

**When defect data is scarce, manufacturing AI is usually prepared in one of five ways:**

1. Unsupervised anomaly detection (anomaly detection trained only on normal data)
2. Data augmentation that transforms existing samples
3. Synthetic defects created on normal images or generated with models
4. Few-shot learning that adapts to new tasks from few examples
5. Labeling strategies such as active learning, plus semi-supervised learning (training that also uses unlabeled data)

Optical inspection in manufacturing often lacks the defective samples needed for supervised learning, or does not know in advance which defects may appear (Bergmann et al., IJCV 2021). So rather than picking one method, start by looking at what data your line actually has.

Three terms to know first:

- **Unsupervised anomaly detection (anomaly detection trained only on normal data)**: learns only from defect-free normal data and flags deviations from normal. Research papers also use other names for nearly the same idea, such as novelty detection, outlier detection, and one-class classification.
- **Data augmentation**: increases training data by transforming existing samples, for example with rotation, color changes, or image mixing.
- **Missed defects vs false alarms**: a missed defect is a false negative; a false alarm is a false positive, a good part rejected as defective.

<figure><img src="/assets/few-defect-data-manufacturing-ai.jpg" alt="A small robot examining a few defective parts among normal products lined up on an inspection conveyor" width="1280" height="720" loading="lazy"><figcaption>The rarer the defects, the more important it is to decide how to use the normal data and the few defect samples you have</figcaption></figure>

## Five approaches compared

- **Unsupervised anomaly detection (anomaly detection from normal data)**: learns only normal data, then detects and localizes "something unusual." No defect labels are needed to start, but it tells you that something is abnormal, not which defect type it is.
- **Data augmentation**: makes the model more robust to variations of the data you already have. It does not create defect types that are missing from the original data.
- **Synthetic defect generation**: adds artificial defects to normal images or generates defect images with GANs (generative adversarial networks, AI models that create fake images) or diffusion models (AI models that start from random noise and gradually remove it to create an image). It needs a check that the results look realistic and that defect locations are marked correctly, and artificial supervision can be weaker than real supervision.
- **Few-shot learning**: uses prior knowledge to adapt quickly to a new task with few examples. It is a general machine-learning concept, so applying it on a production line needs separate validation.
- **Labeling (active learning and semi-supervised learning)**: a person labels first the samples the model is most uncertain about, and unlabeled data can also be used. Consistent labeling criteria and expert review are needed.

Real production lines often combine several of these approaches.

## Three validation rules

- **Split first, then augment or oversample (oversampling adds extra copies or newly created samples so the scarcer class is better represented).** If augmentation or oversampling happens before the data is split, samples created from the training set can end up in the test set (scikit-learn documentation; Kapoor & Narayanan, 2023).
- **Evaluate on real production data.** Split into training, validation, and test sets (for example 50–70 / 15–30 / 15–30%), and evaluate on real production data (Carvalho et al., 2023).
- **Report missed defects and false alarms separately.** Rare defects make the data imbalanced, so accuracy alone is not enough, and processes differ in which error they most need to reduce (Bergmann et al., IJCV 2021; Carvalho et al., 2023; Hütten et al., 2024).

## FAQ

### Q1. How does manufacturing AI learn when defect data is scarce?

**It finds anomalies using normal data, expands the data it already has, or collects the few labels it needs more efficiently.** Optical inspection in manufacturing often lacks the defective samples needed for supervised learning, or does not know which defects may appear (Bergmann et al., IJCV 2021). Teams therefore choose or combine the approaches below. See the comparison above.

1. Unsupervised anomaly detection (anomaly detection trained only on normal data)
2. Data augmentation such as rotation and color changes
3. Synthetic defects created artificially or with generative models
4. Few-shot learning that adapts to new tasks from few examples
5. Active learning that labels uncertain samples first, plus semi-supervised learning that also uses unlabeled data

### Q2. Can defects be found using only normal data?

**Yes. Unsupervised anomaly detection (anomaly detection trained only on normal data) can do this.** MVTec AD, a public benchmark (a shared dataset used to compare methods) for industrial inspection, contains 5,354 high-resolution color images in 15 categories. Its training set contains only defect-free images, while its test set contains both anomalous and normal images. It covers more than 70 defect types, such as scratches, dents, contamination, and structural changes, and marks the exact area of every anomaly pixel by pixel (pixel-level ground truth). Methods such as memorizing the features of small pieces (patches) of normal images, or summarizing how the features of normal patches are spread out (their distribution), have been studied in this setting.

These results come from a public benchmark and should not be read as field performance. A survey of industrial image anomaly detection (Liu et al., 2023) also notes that most public datasets are not generated in a real production line. For setting the decision threshold, the MVTec AD journal paper argues that even if a few defective samples are available, it is better to set the threshold from normal data alone, because the given defects are not guaranteed to represent all possible anomalies (Bergmann et al., IJCV 2021). That concerns the threshold; performance evaluation should use field data that includes real defects, as in Q5.

### Q3. Can AI inspection work when there are very few defect images? How do the methods differ?

**Several approaches can work, but each needs different data and has different weaknesses.**

1. **Unsupervised anomaly detection (anomaly detection trained only on normal data)**: learns only from good-part images and flags deviations. It suits lines where defect photos are hard to collect, but classifying the defect type needs a separate step (Liu et al., 2023).
2. **Data augmentation**: transforms existing data, for example by changing shape or position (geometric transformations such as rotation and flipping), changing colors, blurring or sharpening with filters (kernel filters), mixing images, randomly erasing parts of an image, or using GANs (generative adversarial networks, AI models that create fake images).
   However, if the original data is far less diverse than the test data, no augmentation technique can fix that, and augmentation works best when training and test data come from the same distribution (Shorten & Khoshgoftaar, 2019). In other words, it transforms and expands existing data rather than creating defect types that are not there.
3. **Synthetic defect generation**: One approach cuts a patch from an image and pastes it at a random location, training the model to distinguish normal images from these altered ones. Another trains on automatically generated synthetic anomalies placed on normal images, aiming to also detect real anomalies. GAN-based defect synthesis that learns by creating and then removing defects, synthesis that learns defect types across products, and anomaly image generation from a few defect samples using diffusion models (AI models that start from random noise and gradually remove it to create an image) have also been studied.
4. **Few-shot learning**: aims to adapt quickly to a new task with few samples by using prior knowledge, that is, what the model has already learned (Wang et al., 2020). In inspection, some work classifies anomalies and marks their locations without extra training, in a zero-shot setting or with only a few normal images. It is not specific to manufacturing, so check it on your own line's data.
5. **Active learning and semi-supervised learning**: see Q4.

Synthetic defects have limits. Artificially created training labels are usually inferior to real labels, and models that locate defects and are trained with artificial labels often perform worse (Liu et al., 2023). The same survey notes that one method using synthesized anomaly images is susceptible to failure when the synthetic anomalies are too similar to normal images, and a paper on generating anomaly images with diffusion models explains that existing anomaly generation methods suffer from low authenticity or inaccurate alignment between generated anomalies and their masks. If you use synthetic data, first check that it looks realistic and that defect locations are correct.

### Q4. When defect data is too scarce, how do we collect labels for training manufacturing AI?

**Collect normal data first, have people check and label the ambiguous samples first, reuse the defect samples you already have, and standardize the labeling criteria.**

1. **Collect normal data first.** In highly optimized production lines, defective samples are hard to obtain while normal samples are easy to obtain (Wang et al., 2022). Normal data can be used directly to train anomaly detection and to set the threshold.
2. **Label ambiguous samples first (active learning).** Active learning, in which the model picks the samples it is most unsure about and asks a person to label them, aims to maximize model performance while labeling as few samples as possible (Ren et al., 2021). In an active learning system, structures identified as anomalous can indicate that a particular image should be included in training (Bergmann et al., IJCV 2021).
3. **Reuse existing defect samples.** Use the defect samples you already have as material for augmentation or synthesis, but keep some aside for evaluation, as in Q5.
4. **Standardize labeling criteria.** Defect labeling requires expert-level precision for accurate localization and is costly, and the data is imbalanced because normal products dominate (Cheng et al., 2025, arXiv preprint). Agree on reference examples and decision rules first so that different labelers reach the same judgment.
5. **Use unlabeled data (semi-supervised learning).** Samples without a defect label can also be used for training. One example is semi-supervised learning for flash defects on injection-molded parts that uses samples without defects.

### Q5. How should a model trained on scarce defect data be validated?

**Split the data first, apply augmentation only to the training data, and evaluate on field data that includes real defects, reporting missed defects and false alarms separately.**

- **Split, then augment.** The scikit-learn documentation lists not keeping training and test data separate as a common cause of data leakage (information meant for testing leaking into training), and recommends splitting into training and test sets before any preprocessing step. Kapoor and Narayanan (2023) surveyed 294 papers with leakage across 17 fields and explain that oversampling before splitting lets data created from the training set enter the test set, so the two are not fully separated. Because augmentation also replicates or transforms data, it is safest to apply it only to the training data after splitting.
- **Evaluate on field data.** Carvalho et al. (2023) recommend splitting into training, validation, and test sets (for example 50–70 / 15–30 / 15–30%) and evaluating on real production data, and using false positive and false negative rates instead of accuracy because of the imbalance. Do not judge field performance from synthetic defects or public benchmarks alone.
- **Separate missed defects from false alarms.** The MVTec AD journal paper notes that only 2.7% of test-set pixels are marked anomalous, and that a high false positive rate leads to many defect-free parts being wrongly rejected, which makes segmentation results meaningless in industrial settings. Hütten et al. (2024) also note that processes differ in whether they need to reduce false positives or false negatives. If safety is at stake, weight missed defects more; if false alarms create a heavy re-inspection burden, weight false alarms more.

### Q6. In what order should we start?

1. **Define the goal**: decide whether to judge only defect or no defect, or to classify defect types.
2. **Review the data**: how much normal data exists, how many defect samples there are, and whether they are labeled.
3. **Choose methods**: if there are almost no defects, start with unsupervised anomaly detection (anomaly detection from normal data); if there are a few, compare augmentation, synthesis, and few-shot learning.
4. **Collect labels**: have people check the samples the model is uncertain about first, and standardize labeling criteria (Q4).
5. **Split, then augment**: split training, validation, and test data first, and augment or oversample only the training data (Q5).
6. **Evaluate on field data and repeat**: report missed defects and false alarms separately on data with real defects, and label samples flagged by anomaly detection to build up data.

Public datasets can be useful for practicing these methods.

But some carry non-commercial licenses, so check the terms of use (for example, MVTec AD is licensed under CC BY-NC-SA 4.0).

The original Korean post: https://blog.naver.com/sangza40/224527376691

## Sources
- Bergmann, Fauser, Sattlegger, Steger, "MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection," CVPR 2019: https://openaccess.thecvf.com/content_CVPR_2019/html/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.html
- Bergmann, Batzner, Fauser, Sattlegger, Steger, "The MVTec Anomaly Detection Dataset," *International Journal of Computer Vision* 129, 1038–1059 (2021): https://link.springer.com/article/10.1007/s11263-020-01400-4
- Roth et al., "Towards Total Recall in Industrial Anomaly Detection" (PatchCore), CVPR 2022: https://arxiv.org/abs/2106.08265
- Defard et al., "PaDiM: a Patch Distribution Modeling Framework for Anomaly Detection and Localization," ICPR 2020 workshop: https://arxiv.org/abs/2011.08785
- Liu et al., "Deep Industrial Image Anomaly Detection: A Survey," arXiv:2301.11514 (2023): https://arxiv.org/abs/2301.11514
- Shorten & Khoshgoftaar, "A survey on Image Data Augmentation for Deep Learning," *Journal of Big Data* 6 (2019): https://journalofbigdata.springeropen.com/articles/10.1186/s40537-019-0197-0
- Li et al., "CutPaste: Self-Supervised Learning for Anomaly Detection and Localization," CVPR 2021: https://arxiv.org/abs/2104.04015
- Zavrtanik, Kristan, Skočaj, "DRÆM – A discriminatively trained reconstruction embedding for surface anomaly detection," ICCV 2021: https://arxiv.org/abs/2108.07610
- Zhang et al., "Defect-GAN: High-Fidelity Defect Synthesis for Automated Defect Inspection," WACV 2021: https://arxiv.org/abs/2103.15158
- Wang et al., "Defect Transfer GAN: Diverse Defect Synthesis for Data Augmentation," BMVC 2022: https://arxiv.org/abs/2302.08366
- Hu et al., "AnomalyDiffusion: Few-Shot Anomaly Image Generation with Diffusion Model," AAAI 2024: https://ojs.aaai.org/index.php/AAAI/article/view/28696
- Cheng et al., "A Comprehensive Survey for Real-World Industrial Defect Detection," arXiv:2507.13378 preprint (2025): https://arxiv.org/abs/2507.13378
- Jeong et al., "WinCLIP: Zero-/Few-Shot Anomaly Classification and Segmentation," CVPR 2023: https://arxiv.org/abs/2303.14814
- Wang, Yao, Kwok, Ni, "Generalizing from a Few Examples: A Survey on Few-Shot Learning," *ACM Computing Surveys* 53 (2020): https://arxiv.org/abs/1904.05046
- Ren et al., "A Survey of Deep Active Learning," *ACM Computing Surveys* 54 (2021): https://arxiv.org/abs/2009.00236
- scikit-learn, "Common pitfalls and recommended practices," §12.2 Data leakage: https://scikit-learn.org/stable/common_pitfalls.html
- Kapoor & Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science," *Patterns* 4, 100804 (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/
- Carvalho, Durupt, Grandvalet, "A Review of Benchmarks for Visual Defect Detection in the Manufacturing Industry," arXiv:2305.13261 (2023): https://arxiv.org/abs/2305.13261
- Hütten et al., "Deep Learning for Automated Visual Inspection in Manufacturing and Maintenance: A Survey of Open-Access Papers," *Applied System Innovation* 7(1) 11 (2024): https://www.mdpi.com/2571-5577/7/1/11

*I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. Views are my own.*

## Glossary

- Unsupervised anomaly detection: learns only from defect-free normal data and flags whatever deviates from normal.
- Supervised learning: learning from data that comes with the correct answer (a label).
- Semi-supervised learning: learning that uses both labeled and unlabeled data.
- Active learning: the model picks the samples it is most unsure about and asks a person to label them.
- Few-shot learning: uses prior knowledge to adapt to a new task from few examples.
- Data augmentation: increases training data by transforming existing samples, for example by rotating, flipping, or changing colors.
- Synthetic defect: a defect that is artificially created or generated on a normal image.
- Geometric transformation: a change of shape or position, such as rotation or flipping.
- Color space transformation: a change to the colors of an image.
- Kernel filter: a filter that blurs or sharpens an image.
- Generative model: a model that creates new data similar to real data.
- Generative adversarial network (GAN): an AI model that creates fake images.
- Diffusion model: an AI model that starts from random noise and gradually removes it to create an image.
- Oversampling: adding to the scarcer class so that it is better represented.
- Data leakage: information meant for testing leaking into the training side.
- Optical inspection: inspection done with a camera.
- False positive: a good part wrongly judged as defective; a false alarm.
- False negative: a defect wrongly judged as normal; a missed defect.
- Image segmentation: dividing an image into regions, such as the area of a defect.
- Benchmark: a test or dataset used to compare methods under the same conditions.
