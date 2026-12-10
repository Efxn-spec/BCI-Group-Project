# Comparison Matrix (for §V Comparison and Discussion)

The rubric (10 marks) rewards **comparing evidence and limitations across papers**, not separate summaries. Below are three levels of comparison: papers, approaches, and how fair the reported numbers are.

## Table A — Paper-level comparison (brief §7 headings)

| | [2] Borghini et al. 2014 (online 2012) | [1] Zhou et al. 2022 (online 2021) | [3] Kingphai & Moshfeghi 2025 (online 2024) |
|---|---|---|---|
| **Journal** | Neurosci. Biobehav. Rev. | IEEE Trans. Cogn. Develop. Syst. | IEEE Trans. Cogn. Develop. Syst. |
| **Review type** | Narrative, neurophysiology-focused | Narrative, ML-focused | **Systematic (PRISMA)**, deep-learning-focused |
| **States covered** | Workload, fatigue, drowsiness, attention / SA | Workload (fatigue in passing) | Workload (fatigue in a few cross-subject studies) |
| **Signal / dataset** | EEG + EOG + HR/HRV; private sim/real driving and flight data | EEG; 5 public datasets (Table I) + private data | EEG; data scarcity discussed; no dataset table |
| **Techniques discussed** | Band power, band ratios, alpha spindles, source imaging; ANN, SVM, hierarchical Bayes | Full pipeline: preprocessing, 6 feature domains, selection, SVM/LDA/ANN/RF, CNN/RNN/DBN/DAE/hybrid | Input formulations (raw, 1D/2D/3D CNN, hybrid, attention, VAE); domain adaptation |
| **Evaluation approach** | Change vs rest (Table 1); offline accuracy; correlation with driving errors | Accuracy/sens/spec; subject-dep. vs cross-subject vs cross-task; k-fold vs LOSO | **7 CV schemes**; **5 problem types**; critique of shuffled splits |
| **Application** | Drivers, pilots, crews (safety) | Lab + operator tasks (driving, flight, ATC, MATB) | Adaptive information systems / HCI (+ some driving) |
| **Strengths** | Explains *why* markers change; multi-state; ecologically valid; multimodal | Complete pipeline; datasets; critiques validation | Systematic; up to date; CV leakage critique; cross-session gap identified |
| **Limitations** | Pre-deep-learning; little ML detail; small offline studies; own-lab emphasis | Workload only; EEG only; accuracies not comparable; little neuroscience | DL only; claims meta-analysis but no pooled stats; PRISMA counts inconsistent (108 vs 91); search missed "mental workload" term; few numbers |
| **Headline claim** | Offline ≈ 90%, no robust online system (p.58, p.70) | Mean accuracy mostly > 80%; cross-subject/task worse; mostly offline (pp.812–813) | Real-world use still limited; shuffled CV inflates results; cross-session/task barely solved (Abstract, §III-G, §IV) |

**How the three papers relate** (needed for §II and Part A):
- **Citation chain:** [3] cites both [2] (its ref. 17) and [1] (its ref. 41). [1] cites Borghini's group's workload index (its ref. [73], p.803).
- **Complementary focus:** [2] covers **which markers** reflect each state and why. [1] covers **how classical and deep ML** recognise workload. [3] covers **how deep learning should be fed and evaluated**.
- **Three time points (~2012, ~2021, ~2023)** let us track which problems were solved and which persisted (Table C). This is our strongest analytical angle.

## Table B — Approach-level comparison

### B1. Feature / input types

| Feature or input | Evidence it tracks state | Strength | Limitation | Source |
|------------------|--------------------------|----------|------------|--------|
| Band power / PSD (θ, α) | θ↑ frontal, α↓ parietal with workload | Most common; robust in real flight (PSD 70% vs ERP 50%) | Fixed bands ignore individual alpha frequency | [1] p.803, 809; [2] pp.62–64, 69 |
| ERP (P300, N100, N200) | Amplitudes ↓ with load | Strong in lab (91% vs PSD 61%) | Noise-sensitive in the field | [1] pp.803, 808–809 |
| Connectivity (PCC, PLV) | Frontal θ/β connectivity | Cross-task 87% (Dimitrakopoulos) | Many features; costly | [1] pp.804, 807 |
| Entropy / complexity | Nonlinearity | Among most effective | Less interpretable | [1] p.804 |
| Raw EEG / learned (1D/2D/3D CNN) | Network learns features | No hand-crafting; joint spatial-spectral-temporal | Needs more data; 1D-signal-to-image conversion may lose information | [1] p.810; [3] §III-E |
| EOG blinks, HR | Blinks ↓ / HR ↑ with load; reverse in drowsiness | Cheap; separates fatigue vs drowsiness | Confounded by exertion, anxiety, respiration; HR fails when walking | [2] pp.63–66; [3] §III-B3 |

### B2. Recognition models

| Model | Strength | Limitation | Source |
|-------|----------|------------|--------|
| Index / band ratio | Simple, interpretable, real-time | Coarse; group statistics fail for many individuals | [1] p.803; [2] pp.68–69 |
| LDA / SVM / KNN / RF | Fast, interpretable; **still good baselines** in deep-learning studies | Hand-crafted features; SVM/LDA binary by default | [1] pp.806–809; [3] §III-G1 |
| ANN (shallow) | Multi-class; used online | Subject-specific; cross-task ≈ chance | [1] p.807; [2] p.69 |
| CNN / hybrid CNN+RNN | Best lab accuracies (~92–96%) | Data-hungry; black box; rarely real-time; struggles with medium vs high | [1] pp.810–812; [3] §III-G1 |
| DBN / (V)AE | Unsupervised pretraining helps small data | Few studies; tuning cost | [1] pp.810–811; [3] §III-E2 |
| Domain adaptation (TCA, DANN, MMD) | Targets cross-subject/task shift | Cross-task still weak (TCA 30.0%) | [1] p.813; [3] §III-G2, G4 |

### B3. Evaluation

| Problem type / scheme | Typical result or issue | Source |
|-----------------------|-------------------------|--------|
| Within-subject, random k-fold | Highest accuracies (often 85–98%), but **shuffling leaks temporal information** | [1] pp.806–807, 812; [3] §III-F, IV-I |
| Cross-subject, LOSO | Lower; stricter; most active research area for DL | [1] p.806; [3] §III-G2 |
| Cross-session | **Barely studied** (one adaptive SDAE) | [3] §III-G3 |
| Cross-task | Can collapse: 50% [1] p.807; 44.8% [2] p.69; 30.0% (TCA) [3] §III-G4. Best case 87–89% [1] pp.807, 811 | [1][2][3] |
| Offline → online | 98.5% offline → 82–86% online (Wilson & Russell) | [2] p.69 |

## Table C — What changed across ~2012 → ~2021 → ~2023

| Issue | [2] (≈2012) | [1] (≈2021) | [3] (≈2023) | Our reading |
|-------|-------------|-------------|-------------|-------------|
| Online / real-world | None robust; expected in 2–5 yrs (p.71) | Mostly offline; DL rarely real-time (p.813) | "Real-world applications are limited" (Abstract); proposes online learning + tinyML (§IV-E, F) | **Persistent for 10+ years** |
| Open data | Need a free dataset (p.70) | 5 public sets; most still private (pp.802, 812) | Scarcity and diversity still challenge A (§IV-A) | Slow progress |
| Cross-subject / task | Subject-specific; cross-task 44.8% (p.69) | Cross-task ≈ chance; domain adaptation barely used (pp.807, 813) | Domain adaptation now used; cross-task 30.0%; cross-session barely studied (§III-G) | Methods arrived; results still weak |
| Methods | Band power + shallow ANN/SVM | CNN/RNN/hybrids, 90%+ in lab | 1D/2D/3D CNN, attention, VAE; shallow models still baselines | Accuracy up, mainly within-subject |
| Evaluation rigour | Circular-analysis risk (p.70) | Some papers omit the split (pp.806, 811) | Many omit CV details; random k-fold inflates (§III-F, IV-I) | **Getting more attention, not fixed** |
| Labels / ground truth | Workload ≠ performance (p.60) | Subjective vs objective measures (p.799) | Self-report unreliable, adds load (§IV-B) | Persistent |

## Fairness of comparison (say this explicitly in §V)

1. **Different datasets and tasks.** [1] says comparing accuracies across datasets is invalid (p.802). Only same-dataset results can be ranked (EEGLearn 91.11 → 93.9%, [1] p.810).
2. **Number of classes.** 80% on 2 classes ≠ 80% on 3 ([1] p.806). Fu et al.: 97% (2-class) → 89% (3-class) ([2] p.69).
3. **Validation split.** k-fold > LOSO ([1] p.806). **Random shuffling of time-series EEG leaks information and inflates accuracy** ([3] §III-F, IV-I).
4. **Unreported methods.** Many papers do not state the split or CV ([1] pp.806, 811; [3] §III-F).
5. **Sample size.** Mostly 6–30 subjects ([1] p.806); "limited" ([2] p.69).
6. **Offline vs online.** Nearly all numbers are offline ([2] p.70; [1] p.813; [3] Abstract).
7. **Circular analysis risk** ([2] p.70).
