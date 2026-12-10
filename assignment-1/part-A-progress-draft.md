# Part A — Literature Selection and Preliminary Mapping (DRAFT)

> **Status: draft for group review.** Bracketed items `[ ]` must be filled or confirmed. Rewrite the text in the group's own words before submitting. The brief asks for a *short* progress document, not a full report.

**Course:** Brain–Computer Interaction, Sem 2026/2027-1
**Group:** [group no.] | **Members:** [name, matric] ×4
**Date:** [ ]

## 1. Chosen topic

**T6 – Cognitive-State Monitoring.** Approval: [approved by lecturer on __ / pending].

Cognitive-state monitoring is a **passive BCI** application. The system continuously estimates the user's mental state (mental workload, fatigue, drowsiness or attention) from brain and physiological signals. The user does not send any intentional command. Typical uses are safety-critical operator jobs such as driving, flying and air-traffic control, where overload or drowsiness leads to errors [2]. Our review focuses on **EEG-based** monitoring, because EEG is the most widely used signal for this purpose [1].

## 2. Selected review papers

[1] Y. Zhou, S. Huang, Z. Xu, P. Wang, X. Wu, and D. Zhang, "Cognitive workload recognition using EEG signals and machine learning: A review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 14, no. 3, pp. 799–818, Sep. 2022, doi: 10.1109/TCDS.2021.3090217.
Journal ranking: [Q_ — SCImago/JCR, category ______, year ____]
Source: [supplied by lecturer / found by group]

[2] G. Borghini, L. Astolfi, G. Vecchiato, D. Mattia, and F. Babiloni, "Measuring neurophysiological signals in aircraft pilots and car drivers for the assessment of mental workload, fatigue and drowsiness," *Neurosci. Biobehav. Rev.*, vol. 44, pp. 58–75, 2014, doi: 10.1016/j.neubiorev.2012.10.003.
Journal ranking: [Q_ — SCImago/JCR, category ______, year ____]
Source: [supplied by lecturer / found by group]

## 3. Why each paper was selected

**Paper [1]: the "how" (computational methods).**
- Reviews the complete EEG machine-learning pipeline for workload recognition: preprocessing, six feature domains, feature selection, classical classifiers, deep learning and evaluation.
- Lists the public workload EEG datasets and critiques how results are validated (subject-dependent vs cross-subject vs cross-task).
- Recent (2022). Covers deep-learning advances and current open problems.

**Paper [2]: the "what and why" (neurophysiological markers).**
- Explains which EEG rhythms (theta, alpha, delta, beta), eye-blink and heart-rate changes accompany **workload, mental fatigue and drowsiness**. This covers several T6 subcategories, not just workload.
- Grounded in real and simulated **driving and flight**, which gives real-world context.
- Published in a high-impact neuroscience review journal [add its citation count from Google Scholar/Scopus if useful].

## 4. How the two papers are related

The papers are **complementary**:
- **Same core problem:** both address detection of mental workload from EEG, and both report that frontal theta rises and parietal alpha falls as workload increases.
- **Different emphasis:** [2] focuses on neurophysiological markers and several mental states in transport operators. [1] focuses on machine-learning methods for workload across lab and operator tasks.
- **Newer advances:** [1] was written about nine years after [2]. It adds deep learning and public datasets. Comparing them shows which problems persisted, such as offline-only detection and poor cross-subject generalisation.

## 5. Preliminary taxonomy (research map)

[Insert Figure 1: redrawn diagram from `taxonomy/taxonomy-v1.md`]

Figure 1. Preliminary taxonomy of EEG-based cognitive-state monitoring, derived from [1] and [2].

Main branches:
1. **Target cognitive states**: mental workload, mental fatigue, drowsiness/vigilance, attention and situation awareness.
2. **Elicitation and context**: lab cognitive tasks (n-back, Sternberg, arithmetic) vs operator tasks (driving, flight, ATC, MATB); labels; public datasets.
3. **Signals and markers**: EEG spectral markers; EOG blinks and heart rate.
4. **Processing pipeline**: preprocessing → feature extraction → feature selection.
5. **Recognition models**: index-based, classical ML (SVM, LDA, ANN), deep learning (CNN, RNN, DBN, DAE, hybrid).
6. **Evaluation**: subject-dependent / cross-subject / cross-task; k-fold vs leave-one-subject-out; accuracy, sensitivity, specificity; offline vs online.

## 6. Next steps

- Refine the taxonomy after lecturer feedback.
- Build the comparison matrix and identify at least three evidence-based challenges.
- [Optional] Add one recent (2023–2026) review to strengthen the "trends" section.

## References

[1] … (as above)
[2] … (as above)
