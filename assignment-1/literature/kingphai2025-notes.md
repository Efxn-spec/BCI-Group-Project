# Reading notes — Kingphai & Moshfeghi (2025) [3]

**Mental Workload Assessment Using Deep Learning Models from EEG Signals: A Systematic Review**
IEEE Trans. Cogn. Develop. Syst., 17(1), 40–60, 2025. Accepted Aug 2024, online Sep 2024. DOI 10.1109/TCDS.2024.3460750.
Authors: NeuraSearch Laboratory, University of Strathclyde, UK.

**Free full text:** the accepted author manuscript (AAM) is open access under **CC BY 4.0** at strathprints.strath.ac.uk/90686. Page numbers below (`AAM p.x`) refer to that manuscript, *not* the journal pages 40–60. In the report, cite by **section** (e.g. §III-F), or check the published page in IEEE Xplore.

> AI-assisted starter notes. Check every line against the paper and rewrite in your own words before reusing.

## In one sentence
A **systematic (PRISMA) review of deep learning** for EEG mental-workload classification that focuses on three questions: what **inputs** the networks use, which **cross-validation** methods are valid for EEG, and what **types of classification problems** (within-subject, cross-subject, cross-session, cross-task, cross-task+subject) have been tackled.

## Why it is our third paper
- **Newest:** literature up to ~2023, published 2024/2025. It brings the review up to date after Zhou [1] (~2021) and Borghini [2] (~2012).
- **Directly builds on both of our other papers.** It cites Borghini et al. 2014 as its ref. [17] and Zhou et al. 2022 as one of the "previous notable review papers" (its ref. [41], AAM p.2). Our three papers form a **citation chain**: [2] → [1] → [3].
- **Systematic method** (databases, search strings, PRISMA flow), unlike the two narrative reviews.
- Same journal as [1] (IEEE TCDS).
- New angles neither older review covers in depth: **evaluation leakage from shuffled cross-validation**, **cross-session** variability, data scarcity strategies, tinyML/online learning.

## Structure

| Section | AAM pages | Content |
|---------|-----------|---------|
| Abstract | 1 | 5 problem types; shuffled-split inflation |
| I Introduction | 1–3 | Measures of MWL; **RQ1–RQ3** (p.2) |
| II Method | 3–4 | Search strings for 6 databases (Table I); criteria; **PRISMA** (Fig. 1) |
| III-A MWL | 4 | Stress vs strain; inverted-U workload–performance curve (Fig. 2) |
| III-B MWL assessment | 4–6 | Performance (n-back, peripheral detection task), subjective (NASA-TLX, SWAT, Workload Profile), physiological (HR, HRV, BP, respiration, eye tracking) |
| III-C MWL classification | 6–7 | How labels are made: self-report vs task design vs both |
| III-D MWL and information systems | 7 | Application framing: adaptive information systems |
| III-E Data preprocessing + inputs (**RQ1**) | 7–10 | Scaling, data scarcity, deep feature extraction; **Table II** input formulations |
| III-F Cross-validation (**RQ2**) | 10–13 | 7 CV schemes, Figs. 3–8; **Table III** |
| III-G Classification problems (**RQ3**) | 13–16 | Fig. 9; 5 problem types; **Table IV** |
| III-H Synthesis | 16–17 | Combined cross-problems; individual factors |
| IV Challenges | 17–19 | A–J (below) |
| V Discussion and conclusion (printed as "I.") | 19–20 | |

## Method (§II, AAM p.3)
- Databases: ACM DL, IEEE Xplore, ScienceDirect, Scopus, SpringerLink, Wiley.
- Search terms: (deep learning OR CNN OR RNN OR LSTM OR GRU OR reinforcement learning OR transformer) AND (**cognitive load OR information load**) AND EEG AND classif*.
- Included: original research only (reviews, chapters, abstracts and similar excluded).
- PRISMA (§II-C): 3,220 found → 1,927 research articles → 508 EEG-related → 184 relevant → **108 included**.
- ⚠ The conclusion (AAM p.19) says **3,203 → 91** articles. The numbers **do not match**. Check the published version and mention it in §V as a reporting weakness.

## Key content

### RQ1: Input formulations (§III-E, Table II, AAM p.10)
- **Feature scaling** has no consensus: z-score, robust scaler, dB conversion, FBCSP (AAM p.7).
- **Data scarcity:** image-style augmentation (shift, rotate) and noise-adding are unsuitable for EEG because they break the temporal structure. Alternatives: shallow CNN (WLnet), transfer learning from pretrained image CNNs via recurrence plots, pretraining on unlabelled data (AAM pp.7–8).
- Shift from **hand-crafted features** (time/frequency, wavelets) to **end-to-end learning** (AAM pp.8–10):
  - raw EEG → CNN (Almogbel et al.)
  - 1D-CNN on time series; 2D-CNN on STFT spectrograms; 3D-CNN on 3D EEG images
  - hybrid CNN + (Bi)LSTM / neural Turing machine
  - advanced: RBM, VAE + attention (CBAM), region-attention BiLSTM, hierarchical temporal attention (MuLHiTA)
- Trend: from one dimension (spectral only) to joint **spatial + spectral + temporal** learning (AAM p.10).

### RQ2: Cross-validation (§III-F, Table III, AAM pp.10–13)

| Scheme | What it does | Note |
|--------|--------------|------|
| Hold-out | Single 80:20 split | Unreliable if train/test differ |
| k-fold (5, 10) | Random folds | **Most popular**, but random shuffling breaks temporal order |
| Leave-one-subject-out | Test on an unseen person | Standard for cross-subject |
| Leave-session-out | Test on a different day | Preserves temporal separation |
| Leave-task-out | Test on a different task | For cross-task |
| Leave-p-out | p subjects held out | Overlap risk |
| Monte Carlo | Repeated random splits | Still shuffles |
| Time-wise / time-series | Train on earlier, test on later segments | **Recommended**: no future-to-past leakage |

- Finding (AAM p.13): **many studies do not say which CV they used**, or only name it. Random k-fold "can disrupt the temporal integrity" and cause **data leakage**, which **overestimates** performance (§IV-I, AAM p.18).

### RQ3: Five classification problem types (§III-G, Fig. 9, Table IV, AAM pp.13–16)

| Problem | Status in literature | Examples |
|---------|----------------------|----------|
| Within-subject | **Most common** | LDA/SVM/KNN/RF still good baselines; CNN; CNN-LSTM. A raw-EEG CNN separated low workload well but **struggled to separate medium vs high** |
| Cross-subject | Active | Multi-path CRNN; ensemble SDAE; ResNet+GRU; **custom domain adaptation (AdaBN + MMD)**; DANN/GDANN and DTDDAN for **driver fatigue**; LightGBM (LightFD), suited to real-time |
| Cross-session | **Barely explored** | Only adaptive SDAE |
| Cross-task | **Limited progress** | TCA domain adaptation: **30.0% average accuracy** (authors: insufficient for practice); R3DCNN; ERP transfer |
| Cross-task + cross-subject | Very few studies | EEG-Conv / EEG-Conv-R (drivers) |

- Combined cross-subject + cross-session (+ cross-task) is **untested**. It is the most useful case for real-world use (§III-H).
- Individual factors to model: gender, expertise, age, experience, emotion (AAM p.17).

### Labels and ground truth (§III-B, III-C, IV-B)
- Labels come from **self-report** (NASA-TLX, SWAT, Workload Profile), **task design** (e.g. 1-back = low, 3-back = high), or both.
- Self-report is subjective, can itself **add workload**, and people need training to use the scales. The authors suggest physiological labels such as heart rate (AAM p.17).

### Challenges and future directions (§IV, AAM pp.17–19)
A. Dataset diversity and **scarcity**; few public datasets → hard to replicate and compare
B. **Self-reporting** labels are unreliable
C. **Preprocessing / noise**: need standard pipelines and environmental-noise removal
D. **Generalisation with minimal calibration**
E. **Integrated artifact-removal layer + online (continual) learning**
F. **Resource-efficient models (tinyML)**, e.g. a workload detector inside a pilot's helmet
G. **Cross-subject / session / task** variability
H. Temporal dynamics in CV
I. **CV reporting**: standardise documentation; use temporal splits
J. Other recent advances: transformers, graph networks, source-free transfer learning in other EEG areas

## Our critique (for Section V)

Strengths
- **Systematic and transparent** search: databases, strings, PRISMA.
- Clear **5-problem framework** (within / cross-subject / cross-session / cross-task / combined). This is a strong addition to our evaluation branch.
- Valuable **methodological critique**: random-shuffle CV leaks information, so many published accuracies are likely inflated.
- Most recent coverage (deep learning to ~2023), including domain adaptation and attention models.

Limitations
- **Deep learning only.** Classical ML appears only as a baseline, and neurophysiology barely (that is where [2] helps).
- Says "systematic review and meta-analysis", but **no pooled statistics or accuracy tables** are reported. In practice it is a qualitative synthesis.
- **PRISMA numbers inconsistent** (108 vs 91 included).
- Search terms use "cognitive load" / "information load" and **not "mental workload"**, so relevant studies may have been missed.
- **Workload-focused.** Fatigue appears only in a few cross-subject papers. Drowsiness, vigilance and attention are not reviewed.
- Application framing is **information systems / HCI**, not safety-critical operators.
- Reports almost **no performance numbers**, so we cannot compare accuracies with [1] or [2] directly.

## Feeds into our report
- §II: newest paper; citation chain [2] → [1] → [3]; systematic vs narrative
- §III taxonomy: input formulations; 5 problem types; CV schemes; domain adaptation
- §IV: labels, CV schemes, deep architectures
- §V: CV leakage → fairness of reported accuracies; PRISMA vs narrative; within vs cross results
- §VI: cross-session gap, data scarcity, online/tinyML, integrated artifact removal, standard CV reporting
