# Reading notes — Zhou et al. (2022) [1]

**Cognitive Workload Recognition Using EEG Signals and Machine Learning: A Review**
IEEE Trans. Cogn. Develop. Syst., 14(3), 799–818. Submitted Dec 2020, online June 2021. 156 references.
Authors: Nanjing Univ. of Aeronautics and Astronautics + Beijing Normal Univ.

> AI-assisted starter notes. Check every line against the PDF and rewrite in your own words before reusing.

## In one sentence
A **machine-learning-centred** review of how to *recognise* mental workload from EEG: it walks through the full pipeline (data → preprocessing → features → feature selection → classifier → evaluation) and then covers deep learning, open datasets and open problems.

## Why it fits T6
Mental workload is a named T6 subcategory. The paper frames workload recognition as **operator mental-state monitoring / passive BCI** (p.799), the same idea as the "passive BCI" slide in Week 1 of the lectures.

## Structure (use these page numbers in citations)

| Section | Pages | Content |
|---------|-------|---------|
| I Introduction | 799–800 | Subjective vs objective workload measures; why EEG |
| II-A Cognitive workload | 800 | Definition, applications, task paradigms |
| II-B Machine learning | 800–801 | Supervised learning etc.; Fig. 1 pipeline (p.801) |
| III-A Datasets + preprocessing | 801–803 | **Table I** open datasets (p.802); filtering, re-referencing, epoching, artifact removal |
| III-B Feature extraction | 803–804 | Six feature domains |
| III-C Feature selection | 804–805 | Filter / wrapper / embedded |
| III-D Classification + evaluation | 805–809 | SVM, ANN, LDA; evaluation types; **Table II** (p.808) |
| IV Deep learning | 809–811 | CNN, RNN, DBN, DAE, hybrids; **Table III** (p.812) |
| V-A Major findings | 811–812 | Design advice |
| V-B Open problems | 812–814 | Six open problems |
| VI Conclusion | 814 | |

## Key content

### Definitions and context
- Workload = relation between resources a task demands and resources the person has (p.800). Three states: **underload, normal, overload** (p.800).
- Measures: **subjective** (NASA-TLX, SWAT: easy but not real-time or objective) vs **objective** (performance + physiological: EEG, HR, eye movement, respiration, EMG, skin) (p.799).
- EEG chosen for high temporal resolution, convenience, safety, low cost; but signals are **weak, noisy, non-stationary across subjects** (p.799).
- Applications: education, driving, aviation, air-traffic control, medicine, nuclear plants; also computer-aided diagnosis (p.800).

### Task paradigms (p.800)
- **Cognitive-oriented** (lab, sitting still): n-back, Sternberg, mental arithmetic, IQ test, silent reading, visual degradation.
- **Operate-oriented** (simulated or real machine operation): air-traffic management, driving, flight, **NASA MATB**, **aCAMS**.

### Public datasets (Table I, pp.801–802)

| Dataset | Subjects | Task | Channels | Note |
|---------|---------|------|----------|------|
| EEGLearn | 15 (13 used) | Sternberg, 4 levels | 64 | Already preprocessed + features |
| EEGMAT (PhysioNet) | 66 (36 used) | Mental arithmetic | 23 | Rest vs task |
| Hybrid EEG-NIRS | 26 | n-back (0/2/3), DSR, word generation | EEG + NIRS | Multimodal |
| WM-EEG | 9 epilepsy patients | Sternberg | scalp + intracranial | Connectivity |
| STEW | 48 | SIMKAP multitask | 14 | Subjective rating labels |

The authors note (p.802): mostly healthy young students; **comparing accuracy across different datasets is invalid**.

### Preprocessing (pp.802–803)
Band-pass (e.g. 0.5–50 Hz) + 50/60 Hz notch; re-referencing (average, mastoid, Cz); optional downsampling; epoching; bad-channel removal/interpolation; artifact rejection vs correction (ICA, ADJUST, ASR). Tools: EEGLAB, MNE-Python.

### Features: six domains (pp.803–804)
1. **Time:** ERPs (P300 amplitude ↓ as workload ↑; N100, N200, P200 ↓), statistics, Hjorth.
2. **Frequency:** band power/PSD. **Alpha ↓ and theta ↑ as workload ↑**; PSD is the most common feature.
3. **Time-frequency:** STFT, wavelets (DWT, db4), EMD.
4. **Spatial:** frontal and parietal regions most sensitive; spatial filters (PCA, CSP, CCA).
5. **Nonlinear:** entropy (Shannon, approximate, permutation), Lempel-Ziv complexity.
6. **Functional connectivity:** Pearson correlation, PLV, PLI, PDC, graph theory.

Most effective (p.804): PSD, ERP, entropy, connectivity.

### Feature selection (pp.804–805)
- **Filter** (t-test, ANOVA, ReliefF, mRMR, Fisher score, mutual information): fast but ignores the model.
- **Wrapper** (RFE, sequential forward selection): better fit but costly and can overfit.
- **Embedded** (LASSO, elastic net): selection inside training.
- Example: mRMR 54→15 features, +4% accuracy on 5-level n-back (p.805).

### Classical classifiers (pp.806–809)
- **SVM**: the most common; RBF/linear kernels; many variants. Example: Dimitrakopoulos et al., 25 subjects, connectivity + SFS → 87% cross-task, 88% n-back, 86% arithmetic (p.807).
- **ANN**: up to 7 workload levels; within-task ~81–85% but **cross-task ≈ 50% (chance)** in [109], [110] (p.807).
- **LDA** (shrinkage, stepwise): fast, used in real-time real driving [111]. Roy et al.: ERP beat PSD in the lab (91% vs 61%), but in **real flight PSD beat ERP (70% vs 50%)**, so ERP is more noise-sensitive (pp.807–809).
- Comparative study: random forest with channel selection + mRMR 92.9/87/87/84.6% for 2/3/4/5 classes (p.809).
- Their summary (p.809): SVM simple and robust; LDA fast but weak on small or nonlinear data; standard SVM/LDA are binary; ANN handles multi-class.

### Evaluation (pp.806)
- **Types:** subject-dependent / cross-subject / cross-task.
- **Strategies:** hold-out, k-fold (k = 5 or 10, mostly subject-dependent), leave-one-subject-out (stricter, gives lower accuracy).
- **Metrics:** accuracy, sensitivity, specificity.
- Their critique: 80% on 2 classes ≠ 80% on 3 classes; subjects mostly 6–30; electrodes 2–128; some papers **do not report the data split**.

### Deep learning (pp.809–812)
- **CNN** most used; inputs are raw EEG, features, or **images** (spectral topographic maps). On EEGLearn: Bashivan 91.11% → Jiao 92.37% → Zhang & Shen ResNet 93.71% → Kwak 3D-CNN 93.9% (p.810).
- **RNN/LSTM**: Kuanar CNN+LSTM 92.5% cross-subject; LSTM on MATB 93% (p.810).
- **DBN**: 7-class 93% vs LDA 76% (p.810–811).
- **DAE** (stacked, adaptive, ensemble): ensemble SDAE 93% (p.811).
- **Hybrid** CNN+RNN most common; R3DCNN 88.9% cross-task (p.811).
- Findings: CNN and hybrids most effective; deep nets for EEG are **shallow** (4–8 conv layers); need more data and training time (p.812).

### Major findings (pp.811–812)
- Mean accuracies are mostly **>80%**, but **cross-subject and cross-task results are worse** than subject-specific ones (p.812).
- Use fewer channels or channel selection for real time (p.812).

### Open problems (pp.812–814)
1. **Open data**: most datasets private, little code shared, so studies are hard to reproduce and compare fairly. They call for benchmarks like SEED or DEAP.
2. **Real-time / real-world**: most studies offline; wet electrodes slow; **deep models rarely used in real time**; need dry/wearable sensors.
3. **Subject and task variability**: intra/inter-subject and inter-task; suggest data alignment and **domain adaptation** (barely used for workload).
4. **Advanced ML**: artifact removal with 1D-CNN, ensembles, semi-supervised learning.
5. **Generalisability**: no good measure of it.
6. **Interpretability**: deep models are black boxes; visualisation and statistical tests help.

## Our critique (for Section V)

Strengths
- Covers the full computational pipeline in a clear order. Good backbone for our taxonomy.
- Lists open datasets (Table I) and critiques validation strategy, not just accuracy.
- Recent: includes deep learning up to ~2021.

Limitations
- **Workload only.** Fatigue, drowsiness and vigilance appear only in passing (p.811).
- Mostly **EEG only**. Multimodal fusion is mentioned but not reviewed in depth.
- No systematic search method (no PRISMA, no stated databases or inclusion criteria).
- Accuracies in Tables II–III come from different datasets, tasks and splits, so they cannot be ranked directly. The authors admit this (p.802).
- Little neurophysiological explanation of *why* theta/alpha change. Paper [2] fills that gap.

## Feeds into our report
- §III taxonomy: pipeline branches (preprocessing, features, selection, models, evaluation)
- §IV: datasets, paradigms, features, models, metrics
- §V: classifier comparison, validation fairness
- §VI: open data, real-time, variability, interpretability
