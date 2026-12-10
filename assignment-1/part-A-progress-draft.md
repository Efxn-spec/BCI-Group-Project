# Part A — Literature Selection and Preliminary Mapping (DRAFT)

> **Status: draft for group review.** Bracketed items `[ ]` must be filled or confirmed. Rewrite the text in the group's own words before submitting. The brief asks for a *short* progress document, not a full report.
>
> This repo is public. Fill in names and matric numbers **only in the submitted Word copy**, not here.

**Course:** Brain–Computer Interaction, Sem 2026/2027-1
**Group:** [group no.] | **Members:** [fill in submitted copy only]
**Date:** [ ]

## 1. Chosen topic

**T6 – Cognitive-State Monitoring.** Approval: [approved by lecturer on __ / pending].

Cognitive-state monitoring is a **passive BCI** application. The system continuously estimates the user's mental state (mental workload, fatigue, drowsiness or attention) from brain and physiological signals. The user does not send any intentional command. Typical uses are safety-critical operator jobs such as driving, flying and air-traffic control, where overload or drowsiness leads to errors [2], and adaptive computer systems that respond to the user's load [3]. Our review focuses on **EEG-based** monitoring, the most widely used signal for this purpose [1], [3].

## 2. Selected review papers

The lecturer did not supply a starting paper for this topic. The group selected three review papers.

[1] Y. Zhou, S. Huang, Z. Xu, P. Wang, X. Wu, and D. Zhang, "Cognitive workload recognition using EEG signals and machine learning: A review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 14, no. 3, pp. 799–818, Sep. 2022, doi: 10.1109/TCDS.2021.3090217.
Journal ranking: [Q_ — SCImago, category ______, 2022]

[2] G. Borghini, L. Astolfi, G. Vecchiato, D. Mattia, and F. Babiloni, "Measuring neurophysiological signals in aircraft pilots and car drivers for the assessment of mental workload, fatigue and drowsiness," *Neurosci. Biobehav. Rev.*, vol. 44, pp. 58–75, 2014, doi: 10.1016/j.neubiorev.2012.10.003.
Journal ranking: [Q_ — SCImago, category ______, 2014]

[3] K. Kingphai and Y. Moshfeghi, "Mental workload assessment using deep learning models from EEG signals: A systematic review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 17, no. 1, pp. 40–60, 2025, doi: 10.1109/TCDS.2024.3460750.
Journal ranking: [Q_ — SCImago, category ______, 2024]

## 3. Why each paper was selected

**[2] Borghini et al.: the neurophysiological foundation.**
- Explains which EEG rhythms (theta, alpha, delta, beta), eye-blink and heart-rate changes accompany **workload, mental fatigue and drowsiness**. It is the only one of our papers covering several T6 states.
- Evidence from real and simulated **driving and flight**.

**[1] Zhou et al.: the machine-learning pipeline.**
- Reviews the complete pipeline for EEG workload recognition: preprocessing, six feature domains, feature selection, classical classifiers, deep learning and evaluation.
- Lists the public workload EEG datasets and critiques how results are validated.

**[3] Kingphai & Moshfeghi: the newest advances.**
- A **systematic (PRISMA) review** of deep learning for EEG workload classification, covering literature up to about 2023.
- Adds what the older reviews lack: how deep networks are fed (input formulations), **which cross-validation methods are valid for time-series EEG**, and five problem types (within-subject, cross-subject, cross-session, cross-task, combined).

## 4. How the papers are related

- **Same core problem.** All three address detecting mental workload from EEG.
- **Citation chain.** [3] cites both [2] and [1] as earlier reviews, so the three represent the field at roughly **2012, 2021 and 2023**.
- **Different emphasis.** [2] covers *which markers* change and why, [1] covers *how machine learning recognises* workload, and [3] covers *how deep learning should be built and evaluated*.
- **Newer advances.** Comparing them shows what improved (accuracy, deep models, domain adaptation) and what persisted. Offline-only detection, poor cross-subject and cross-task generalisation, and scarce open data are reported in all three.

## 5. Preliminary taxonomy (research map)

[Insert Figure 1: redrawn diagram from `taxonomy/taxonomy-v1.md`]

Figure 1. Preliminary taxonomy of EEG-based cognitive-state monitoring, derived from [1]–[3].

Main branches:
1. **Target cognitive states**: mental workload, mental fatigue, drowsiness/vigilance, attention and situation awareness.
2. **Elicitation and ground truth**: lab cognitive tasks vs operator tasks; labels (task design, questionnaires, performance); public datasets.
3. **Signals and markers**: EEG spectral markers; EOG, eye tracking and heart rate.
4. **Processing and input formulation**: preprocessing → hand-crafted features → feature selection, or learned representations from raw EEG and images.
5. **Recognition models**: index-based, classical ML, deep learning, transfer learning and domain adaptation.
6. **Evaluation**: problem type (within/cross-subject/session/task); validation scheme; metrics; offline vs online.

## 6. Next steps

- Refine the taxonomy after lecturer feedback.
- Build the comparison matrix across the three reviews and finalise at least three evidence-based challenges.

## References

[1]–[3] as above.
