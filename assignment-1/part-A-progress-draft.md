# Part A — Literature Selection and Preliminary Mapping

<!-- FINAL DRAFT for group review. Fill the [ ] items, rewrite in the group's own words, then build the Word copy. Names and matric numbers go ONLY in the Word copy (this repo is public). -->

**Course:** Brain–Computer Interaction, Semester 2026/2027-1
**Group:** [group no.] | **Members:** [names and matric numbers — Word copy only]
**Date:** [date of submission]

## 1. Chosen topic

**T6 – Cognitive-State Monitoring.** Approved by the lecturer.

Cognitive-state monitoring is a **passive BCI** application. Instead of the user sending deliberate commands, the system continuously estimates the user's mental state — mental workload, fatigue, drowsiness or attention — from brain and physiological signals [1, p. 799]. Typical uses are safety-critical operator jobs such as driving, flying and air-traffic control, where overload or drowsiness leads to errors [2, pp. 59–60], and adaptive computer systems that respond to the user's load [3, §III-D]. Our review focuses on **EEG-based** monitoring, the most widely used signal for this purpose [1], [3].

## 2. Selected review papers

The lecturer did not supply a starting paper for T6, so the group selected three review papers.

[1] Y. Zhou, S. Huang, Z. Xu, P. Wang, X. Wu, and D. Zhang, "Cognitive workload recognition using EEG signals and machine learning: A review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 14, no. 3, pp. 799–818, Sep. 2022, doi: 10.1109/TCDS.2021.3090217.
Journal ranking: [Q_ — SCImago, category ______, 2022]

[2] G. Borghini, L. Astolfi, G. Vecchiato, D. Mattia, and F. Babiloni, "Measuring neurophysiological signals in aircraft pilots and car drivers for the assessment of mental workload, fatigue and drowsiness," *Neurosci. Biobehav. Rev.*, vol. 44, pp. 58–75, 2014, doi: 10.1016/j.neubiorev.2012.10.003.
Journal ranking: Q1 — SCImago, Behavioral Neuroscience (also Q1 in Cognitive Neuroscience, and Neuropsychology and Physiological Psychology), 2014

[3] K. Kingphai and Y. Moshfeghi, "Mental workload assessment using deep learning models from EEG signals: A systematic review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 17, no. 1, pp. 40–60, 2025, doi: 10.1109/TCDS.2024.3460750.
Journal ranking: [Q_ — SCImago, category ______, 2024]

## 3. Why each paper was selected

**[2] Borghini et al. — the neurophysiological foundation.** It explains which EEG rhythms (theta, alpha, delta, beta), eye-blink measures and heart-rate measures change with **mental workload, mental fatigue and drowsiness** [2, pp. 62–68], using evidence from real and simulated driving and flight. It is the only one of our papers that covers several T6 states and the transitions between them.

**[1] Zhou et al. — the machine-learning pipeline.** It reviews the complete pipeline for EEG workload recognition: task paradigms, public datasets, preprocessing, six feature domains, feature selection, classical classifiers, deep learning and evaluation [1, pp. 800–812]. It also questions how results are validated [1, p. 806].

**[3] Kingphai & Moshfeghi — the newest, systematic view.** It is a **systematic (PRISMA) review** of deep learning for EEG workload classification, covering literature up to about 2023 [3, §II]. It adds what the older reviews lack: how inputs are formulated for deep networks, **which cross-validation methods are valid for time-series EEG**, and five problem types (within-subject, cross-subject, cross-session, cross-task, combined) [3, §III-E to III-G].

## 4. How the papers are related

- **Same core problem:** all three address detecting mental workload (and related states) from EEG.
- **Citation chain:** [3] cites both [2] and [1] as earlier reviews, so the three represent the field at roughly **2012, 2021 and 2023**.
- **Different emphasis:** [2] covers *which markers* change and why; [1] covers *how machine learning recognises* workload; [3] covers *how deep learning should be built and evaluated*.
- **Newer advances vs persistent problems:** comparing them shows what improved (deep models, domain adaptation, higher laboratory accuracy) and what persisted (offline-only detection, poor cross-subject and cross-task generalisation, scarce open data), which will drive our comparison and gap analysis.

## 5. Preliminary taxonomy (research map)

![Figure 1. Preliminary taxonomy of EEG-based cognitive-state monitoring, derived from [1]–[3] (our own drawing). Tags show which reviews support each sub-category.](report/figures/fig2_taxonomy.png)

The taxonomy has six main branches:
1. **Target cognitive states** — mental workload, mental fatigue, drowsiness/vigilance, attention and situation awareness.
2. **Elicitation and ground truth** — laboratory cognitive tasks vs operational tasks; labels from task design, questionnaires or performance; public datasets.
3. **Signals and markers** — EEG spectral markers; EOG, eye tracking and heart rate.
4. **Processing and inputs** — preprocessing → hand-crafted features → feature selection, or learned representations from raw EEG and images.
5. **Recognition models** — index-based, classical ML, deep learning, transfer learning and domain adaptation.
6. **Evaluation** — problem type (within/cross-subject/session/task), validation scheme, metrics, offline vs online.

## 6. Next steps

- Refine the taxonomy after lecturer feedback.
- Complete the comparison matrix across the three reviews and finalise at least three evidence-based challenges and one research question.

## References

[1]–[3] as listed in Section 2.
