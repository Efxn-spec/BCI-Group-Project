# Comparison Matrix (for §V Comparison and Discussion)

The rubric (10 marks) rewards **comparing evidence and limitations across papers**, not two separate summaries. Below are three levels of comparison: papers, approaches, and how fair the reported numbers are.

## Table A — Paper-level comparison (brief §7 headings)

| | [2] Borghini et al. 2014 (online 2012) | [1] Zhou et al. 2022 (online 2021) |
|---|---|---|
| **Journal** | Neurosci. Biobehav. Rev. | IEEE Trans. Cogn. Develop. Syst. |
| **Review type** | Narrative, neurophysiology-focused | Narrative, machine-learning-focused |
| **States covered** | Workload, fatigue, drowsiness, attention / SA | Workload (fatigue only in passing) |
| **Signal / dataset** | EEG + EOG + HR/HRV (+ respiration, GSR); mostly private sim/real driving and flight data | EEG (EEG-NIRS dataset mentioned); 5 public datasets (Table I, p.802) + private lab data |
| **Techniques discussed** | Band power (θ, α, δ, β), band ratios, alpha spindles, high-res EEG source imaging; ANN, SVM, hierarchical Bayes | Full pipeline: preprocessing, 6 feature domains, filter/wrapper/embedded selection, SVM/LDA/ANN/KNN/RF, CNN/RNN/DBN/DAE/hybrid |
| **Evaluation approach** | Statistical change vs rest (Table 1); offline classification accuracy; correlation with driving errors | Accuracy/sensitivity/specificity; subject-dependent vs cross-subject vs cross-task; k-fold vs LOSO |
| **Application context** | Car drivers, aircraft pilots, crews (operational safety) | Lab tasks + operator tasks (driving, flight, ATC, MATB) |
| **Strengths** | Explains *why* markers change; multi-state continuum; ecologically valid; multimodal | Complete, structured pipeline; covers deep learning; lists datasets; critiques validation |
| **Limitations** | Pre-deep-learning; little ML pipeline detail; small offline studies; own-lab emphasis | Workload only; EEG only; accuracies not comparable across tables; little neuroscience explanation |
| **Headline claim** | Offline detection ≈ 90%, no robust online system (p.58, p.70) | Mean accuracy mostly > 80%, but cross-subject/task worse; most work offline (pp.812–813) |

**How the two papers relate** (needed for §II and Part A): *complementary and sequential*. [2] establishes **which neurophysiological markers** track workload, fatigue and drowsiness in real operators. [1] reviews **how machine learning recognises** workload from EEG, ~9 years later, adding deep learning and public datasets. The overlap is EEG workload detection, so we can check **what changed between 2012 and 2021** (Table C).

## Table B — Approach-level comparison (methods within the taxonomy)

### B1. Feature types

| Feature | Evidence it tracks state | Strength | Limitation | Source |
|---------|--------------------------|----------|------------|--------|
| Band power / PSD (θ, α) | θ↑ frontal, α↓ parietal with workload | Most common; robust in real flight (PSD 70% vs ERP 50%) | Fixed bands ignore individual differences (IAF) | [1] p.803, 809; [2] p.62–64, 69 |
| ERP (P300, N100, N200) | Amplitudes ↓ with load | Strong in controlled lab (91% vs PSD 61%) | Noise-sensitive in the field; needs time-locked stimuli | [1] p.803, 808–809 |
| Connectivity (PCC, PLV) | Frontal θ/β connectivity discriminative | Cross-task 87% (Dimitrakopoulos) | Many features → needs selection; costly | [1] p.804, 807 |
| Entropy / complexity | Captures nonlinearity | Listed among most effective | Less interpretable | [1] p.804 |
| EOG blinks, HR | Blinks ↓ / HR ↑ with load; reverse in drowsiness | Cheap; separates fatigue vs drowsiness | Confounded by muscle effort, anxiety, respiration | [2] p.63–66 |

### B2. Recognition models

| Model | Strength | Limitation | Source |
|-------|----------|------------|--------|
| Index / band ratio (no training) | Simple, interpretable, real-time | Coarse; group statistics fail for many individuals | [1] p.803, 809; [2] p.68–69 |
| LDA (+ shrinkage, stepwise) | Fast, few parameters, used online in real driving | Weak on small or nonlinear data; binary by default | [1] p.807–809 |
| SVM (+ variants) | Most used, robust, kernels handle nonlinearity | Binary by default; slower on big data | [1] p.806–807, 809; [2] p.69 |
| ANN (shallow) | Natural multi-class; used for online adaptive aiding | Subject-specific; cross-task ≈ chance | [1] p.807; [2] p.69 |
| Hierarchical Bayes | Handles multiple subjects, stable over 3 levels | Few studies | [2] p.69 |
| CNN / hybrid CNN+RNN | Best reported accuracies (~92–96%), learns spatial-spectral-temporal jointly | Needs more data and training time; black box; rarely real-time | [1] p.810–812 |
| DBN / DAE | Unsupervised pretraining; 7-class 93% (DBN) | Few studies, mostly subject-dependent | [1] p.810–811 |

### B3. Evaluation schemes

| Scheme | Typical result | Source |
|--------|----------------|--------|
| Subject-dependent, k-fold | Highest (often 85–98%) | [1] p.806–807, 812 |
| Cross-subject, LOSO | Lower; stricter | [1] p.806, 812 |
| Cross-task | Can collapse to chance: 50% [1] p.807; 44.8% [2] p.69. Best case 87–89% [1] p.807, 811 | [1][2] |
| Offline → online | 98.5% offline → 82–86% online (Wilson & Russell) | [2] p.69 |

## Table C — What changed between [2] (≈2012) and [1] (≈2021)

| Issue | [2] said (2012) | [1] says (2021) | Our reading |
|-------|-----------------|-----------------|-------------|
| Online / real-time detection | None robust yet; expected in 2–5 years (p.71) | Most studies still offline; deep models rarely real-time (p.813) | **Prediction did not come true.** Persistent gap |
| Public datasets | Need a free dataset like the BCI competitions (p.70) | 5 public sets exist, but most studies use private data; little code shared (pp.802, 812–813) | Partial progress |
| Cross-subject / cross-task | Classifiers subject-specific; cross-task 44.8% (p.69) | Cross-task still often ≈ chance; domain adaptation barely used (pp.807, 813) | Persistent gap |
| Methods | Band power + shallow ANN/SVM | Deep CNN/RNN/hybrids, 90%+ in the lab | Accuracy rose, mainly in subject-dependent lab settings |
| Sensors | Dry/capacitive electrodes needed (p.70) | Dry/wearable sensors still "will become" popular (p.813) | Slow progress |
| Consensus on features/algorithms | None (p.69) | Classifiers "not consistent and stable" (p.809) | Persistent |

## Fairness of comparison (say this explicitly in §V)

1. **Different datasets and tasks.** [1] states it is invalid to compare accuracies across datasets (p.802). Only studies on the *same* dataset (e.g. EEGLearn: 91.11 → 93.9%, p.810) can be ranked.
2. **Number of classes.** 80% on 2 classes is easier than 80% on 3 ([1] p.806). Fu et al.: 97% (2-class) → 89% (3-class) ([2] p.69).
3. **Validation split.** k-fold inflates results relative to LOSO; some papers do not report the split ([1] p.806, 811).
4. **Sample size.** Mostly 6–30 subjects ([1] p.806); [2] calls samples "limited" (p.69).
5. **Offline vs online.** Nearly all numbers are offline ([2] p.70; [1] p.813).
6. **Circular analysis risk.** [2] p.70 (citing Kothe and Makeig 2011).
