# Trends, Challenges and Future Work (for §VI)

Brief requires: recent directions, **at least THREE evidence-based challenges**, and **one research question + how to study it** (no implementation). Rubric: 8 marks.

Each challenge below is supported by **both** papers, which is stronger than one source.

## Trends (recent directions)

- Shift from hand-crafted features + SVM/LDA to **deep and hybrid models** (CNN+LSTM) learning spatial-spectral-temporal patterns jointly ([1] pp.809–812).
- Spectral topographic **images as CNN input** ([1] p.810).
- Growing interest in **cross-subject and cross-task** models ([1] p.812).
- Move toward **real-world** settings: real driving, real flight, VR, outdoor, dry electrodes ([1] p.813; [2] pp.69–71).
- **Multimodal** fusion (EEG + EOG + HR / NIRS) ([2] p.69; [1] Table I).

## Challenges

### C1. Lab accuracy does not carry over to online, real-world use
- [2]: offline ≈ 90%, "no device or convincing algorithm" for robust online recognition (p.70); online expected in 2–5 years (p.71).
- [1]: about nine years later, most studies are still offline; deep models rarely used in real time; gel electrodes slow to set up (p.813).
- Evidence of the drop: 98.5% offline → 82–86% online ([2] p.69).

### C2. Poor generalisation across people, sessions and tasks
- [2]: classifiers are subject-specific and fail across subjects and sessions; cross-task 44.8% (p.69).
- [1]: cross-task accuracy ≈ chance (50%) for ANN studies (p.807); inter-subject and inter-task variability is "more complex and challenging" (p.813); domain adaptation "few or not been applied" to workload (p.813).
- Related: fixed frequency bands ignore individual alpha frequency ([2] p.69).

### C3. Few open benchmark datasets, so results cannot be fairly compared or reproduced
- [2]: needs a free, carefully controlled workload dataset like BCI competitions (p.70).
- [1]: most datasets private, little code shared, cross-dataset comparison invalid (pp.802, 812–813).

### C4. No consensus on the best features or algorithms (optional fourth)
- [2] p.69; [1] p.809 ("not relatively consistent and stable").

### C5. Interpretability of deep models (optional fifth)
- [1] p.814: black-box models; need visualisation and interpretable models.
- Links to [2]'s physiological markers: interpretable features (θ/α) vs opaque deep features.

## Candidate research questions (pick ONE, refine as a group)

Proposal only. No implementation. Say what data, method, comparison and metric would be used.

**RQ-1 (C2 + C3): cross-task generalisation**
> Can unsupervised domain adaptation, applied to EEG spectral features, improve cross-task mental-workload classification (lab working-memory task → multitask operator task) compared with a subject-specific SVM baseline?
- Data: public datasets with different tasks, e.g. Hybrid EEG-NIRS (n-back) and STEW (SIMKAP) ([1] Table I).
- Method: train on task A, adapt to unlabelled task B; baseline = no adaptation.
- Evaluation: leave-one-subject-out; report accuracy, sensitivity, specificity; same class count on both sides.
- Why it matters: directly addresses C2, uses only public data (C3).

**RQ-2 (C1): online drowsiness/fatigue with few dry electrodes**
> Does a small dry-electrode montage (frontal + parietal) plus EOG keep fatigue/drowsiness detection accuracy close to a full gel-EEG setup when evaluated online in a driving simulator?
- Grounded in [2] Table 1 (θ/α + blink markers) and [1] channel-selection advice (p.812).

**RQ-3 (C2): individualised frequency bands**
> Do individual-alpha-frequency (IAF)-adjusted bands improve cross-subject workload classification over fixed bands?
- Grounded in [2] p.69. Simple and clearly scoped.

## Possible extra source

Both reviews stop at ~2021. To make "recent directions" stronger, consider **one newer review (2023–2026)** on cross-subject transfer learning or wearable EEG for workload/fatigue. Only add it after someone has **opened and read** it, and record it in `literature/references.md`.
