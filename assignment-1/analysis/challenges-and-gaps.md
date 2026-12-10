# Trends, Challenges and Future Work (for §VI)

Brief requires: recent directions, **at least THREE evidence-based challenges**, and **one research question + how to study it** (no implementation). Rubric: 8 marks.

Each challenge below is supported by **at least two** of our three papers, spread over ~10 years. That makes them stronger than single-source claims.

## Trends (recent directions)

- Hand-crafted features + SVM/LDA → **end-to-end deep models** (1D/2D/3D CNN, CNN+LSTM, attention, VAE) that learn spatial, spectral and temporal patterns together ([1] pp.809–812; [3] §III-E).
- **Transfer learning and domain adaptation** for cross-subject and cross-task use (DANN, TCA, MMD-based) ([3] §III-G; suggested in [1] p.813).
- Strategies for **small datasets**: shallow CNNs, pretrained networks, unsupervised pretraining ([3] §III-E1).
- Greater attention to **evaluation rigour**: temporal CV, leave-session-out ([3] §III-F).
- Toward **real-world deployment**: dry/wearable sensors, online learning, **tinyML** on embedded devices ([1] p.813; [2] pp.70–71; [3] §IV-E, F).

## Challenges

### C1. Lab accuracy does not carry over to online, real-world use
- [2] (~2012): offline ≈ 90%; no robust online system; expected in 2–5 years (pp.70–71). Offline 98.5% → online 82–86% (p.69).
- [1] (~2021): most studies still offline; deep models rarely real-time; gel electrodes slow to set up (p.813).
- [3] (~2023): "real-world applications are limited" (Abstract); calls for online learning, integrated artifact removal and tinyML (§IV-E, F).
- **The same gap appears across three reviews over 10+ years.**

### C2. Poor generalisation across people, sessions and tasks
- [2]: subject-specific classifiers; cross-task 44.8% (p.69).
- [1]: cross-task ≈ 50% chance (p.807); domain adaptation barely used (p.813).
- [3]: cross-session "relatively unexplored"; cross-task "limited progress", TCA only 30.0%; combined cross-subject+session+task untested (§III-G3–G5, III-H).

### C3. Evaluation practice inflates reported accuracy
- [3]: many studies do not report their CV; random k-fold shuffling breaks the time order of EEG, causes leakage and overestimates performance (§III-F, IV-I).
- [1]: k-fold gives higher accuracy than leave-one-subject-out; some papers do not state their data split (pp.806, 811).
- [2]: risk of circular analysis; need agreed evaluation procedures (p.70).

### C4. Few open benchmark datasets, so results are hard to compare or reproduce
- [2]: need a free workload dataset like the BCI competitions (p.70).
- [1]: most datasets private, little code shared, cross-dataset comparison invalid (pp.802, 812–813).
- [3]: dataset scarcity and diversity is challenge A; image-style augmentation does not suit EEG (§IV-A, III-E1).

### C5. Unreliable ground-truth labels (optional)
- [2]: workload ≠ performance; same score can hide different spare capacity (p.60).
- [3]: self-reports are subjective and can add workload; suggests physiological labels (§IV-B).

### C6. Interpretability / no consensus on features and models (optional)
- [1]: deep models are black boxes (p.814); classifier results "not relatively consistent" (p.809).
- [2]: no consensus on best features or algorithms (p.69).
- [3]: no consensus on preprocessing or scaling; calls for a universal pipeline (§III-E, IV-C).

**Recommended three for the report: C1, C2, C3.** Each has evidence from all three papers, and C3 is a less obvious, more critical point that markers tend to reward.

## Candidate research questions (pick ONE, refine as a group)

Proposal only. No implementation. Say what data, method, comparison and metric would be used.

**RQ-1 (C2 + C3): honest cross-session evaluation** ⭐ recommended
> How much does EEG mental-workload classification accuracy drop when models are evaluated with temporally separated (leave-session-out / time-series) splits instead of shuffled k-fold, and can unsupervised domain adaptation recover the drop?
- Data: a public multi-session workload dataset (identify one, e.g. from [1] Table I or newer).
- Method: same model (e.g. a CNN and an SVM baseline) under (a) shuffled k-fold, (b) leave-session-out, (c) leave-session-out + domain adaptation.
- Metrics: accuracy, sensitivity, specificity, same class count; report all splits.
- Why: directly tests [3]'s leakage claim and the cross-session gap. Uses only public data (C4).

**RQ-2 (C2): cross-task generalisation**
> Can domain adaptation on EEG spectral features improve cross-task workload classification (n-back → multitask) compared with a subject-specific SVM baseline?
- Data: Hybrid EEG-NIRS (n-back) and STEW (SIMKAP) ([1] Table I). Leave-one-subject-out.

**RQ-3 (C1): online fatigue/drowsiness with few dry electrodes**
> Does a small dry-electrode montage (frontal + parietal) plus EOG keep fatigue/drowsiness detection close to full gel-EEG when evaluated online in a driving simulator?
- Grounded in [2] Table 1 markers, [1] channel-selection advice (p.812), [3] tinyML direction (§IV-F).

## Coverage gap to admit in §VI or §II
All three reviews centre on **mental workload**. Drowsiness, vigilance and attention are covered only by [2], with pre-2012 evidence. Say this honestly as a limitation of our review scope, or add a recent fatigue/drowsiness review later (only after reading it).
