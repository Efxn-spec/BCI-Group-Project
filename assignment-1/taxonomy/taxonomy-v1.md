# Research Taxonomy — v1 (preliminary, for Part A)

**Root:** EEG-based Cognitive-State Monitoring (passive BCI)

Every branch below comes from at least one of our three reviews: **[1] Zhou 2022**, **[2] Borghini 2014**, **[3] Kingphai & Moshfeghi 2025**. Rename and reorganise in our own words before submission. The lecturer will judge whether the categories are logical and supported by the papers (12 marks).

## Diagram

GitHub renders this automatically. For the report, redraw it in draw.io/PowerPoint so it looks consistent with our figures.

```mermaid
flowchart LR
    ROOT["EEG-based Cognitive-State<br/>Monitoring (passive BCI)"]

    ROOT --> S["1. Target cognitive states"]
    S --> S1["Mental workload<br/>under / normal / overload [1][2][3]"]
    S --> S2["Mental fatigue [2][3]"]
    S --> S3["Drowsiness / vigilance [2]"]
    S --> S4["Attention & situation awareness<br/>focused, sustained, multitasking [2]"]

    ROOT --> P["2. Elicitation & ground truth"]
    P --> P1["Cognitive-oriented lab tasks<br/>n-back, Sternberg, arithmetic, SIMKAP [1][3]"]
    P --> P2["Operate-oriented tasks<br/>driving, flight, ATC, MATB [1][2][3]"]
    P --> P3["Labels<br/>task design, NASA-TLX / SWAT / WP,<br/>performance, secondary task [1][2][3]"]
    P --> P4["Public datasets<br/>EEGLearn, EEGMAT, EEG-NIRS, WM-EEG, STEW [1]"]

    ROOT --> M["3. Signals & markers"]
    M --> M1["Central: EEG (also MEG, fNIRS) [1][2][3]"]
    M --> M2["Spectral markers<br/>frontal θ up, parietal α down with load;<br/>δ/θ/α up, β down with fatigue [1][2]"]
    M --> M3["Autonomic / ocular<br/>EOG blinks, eye tracking, HR, HRV [2][3]"]

    ROOT --> D["4. Processing & input formulation"]
    D --> D1["Preprocessing<br/>filtering, re-reference, epoching,<br/>artifact removal, feature scaling [1][3]"]
    D --> D2["Hand-crafted features<br/>time / ERP, frequency / PSD, time-freq,<br/>spatial, nonlinear, connectivity [1][3]"]
    D --> D3["Feature selection<br/>filter, wrapper, embedded [1]"]
    D --> D4["Learned representations<br/>raw EEG, 1D / 2D / 3D CNN inputs,<br/>spectrogram / topographic images [1][3]"]

    ROOT --> C["5. Recognition models"]
    C --> C1["Index-based<br/>θ/α workload index, band ratios [1][2]"]
    C --> C2["Classical ML<br/>SVM, LDA, ANN, KNN, RF, Bayes [1][2][3]"]
    C --> C3["Deep learning<br/>CNN, RNN/LSTM, DBN, (V)AE,<br/>hybrid, attention [1][3]"]
    C --> C4["Transfer / domain adaptation<br/>TCA, DANN, MMD-based [1][3]"]

    ROOT --> E["6. Evaluation"]
    E --> E1["Problem type<br/>within-subject, cross-subject,<br/>cross-session, cross-task, combined [1][2][3]"]
    E --> E2["Validation scheme<br/>hold-out, k-fold, leave-subject/session/task-out,<br/>time-series CV [1][3]"]
    E --> E3["Metrics<br/>accuracy, sensitivity, specificity [1]"]
    E --> E4["Deployment<br/>offline vs online / real-time [1][2][3]"]
```

## Text version (paste into Word for Part A)

```
EEG-based Cognitive-State Monitoring (passive BCI)
├── 1. Target cognitive states
│   ├── Mental workload (underload / normal / overload)              [1][2][3]
│   ├── Mental fatigue                                               [2][3]
│   ├── Drowsiness / vigilance decrement                             [2]
│   └── Attention & situation awareness                              [2]
├── 2. Elicitation & ground truth
│   ├── Cognitive-oriented lab tasks (n-back, Sternberg, arithmetic) [1][3]
│   ├── Operate-oriented tasks (driving, flight, ATC, MATB)          [1][2][3]
│   ├── Labels (task design, NASA-TLX/SWAT/WP, performance)          [1][2][3]
│   └── Public datasets (EEGLearn, EEGMAT, EEG-NIRS, WM-EEG, STEW)   [1]
├── 3. Signals & markers
│   ├── Central: EEG (+ MEG, fNIRS)                                  [1][2][3]
│   ├── Spectral markers (frontal θ↑, parietal α↓; δ/θ/α↑ β↓ fatigue) [1][2]
│   └── Autonomic / ocular: EOG blinks, eye tracking, HR, HRV        [2][3]
├── 4. Processing & input formulation
│   ├── Preprocessing (filter, re-reference, epoch, artifacts, scaling)  [1][3]
│   ├── Hand-crafted features (time, freq, time-freq, spatial, nonlinear, connectivity)  [1][3]
│   ├── Feature selection (filter, wrapper, embedded)                [1]
│   └── Learned representations (raw EEG, 1D/2D/3D CNN inputs, images)  [1][3]
├── 5. Recognition models
│   ├── Index-based (θ/α workload index, band ratios)                [1][2]
│   ├── Classical ML (SVM, LDA, ANN, KNN, RF, Bayes)                 [1][2][3]
│   ├── Deep learning (CNN, RNN/LSTM, DBN, (V)AE, hybrid, attention) [1][3]
│   └── Transfer learning / domain adaptation (TCA, DANN, MMD)       [1][3]
└── 6. Evaluation
    ├── Problem type (within, cross-subject, cross-session, cross-task, combined)  [1][2][3]
    ├── Validation (hold-out, k-fold, leave-subject/session/task-out, time-series CV)  [1][3]
    ├── Metrics (accuracy, sensitivity, specificity)                 [1]
    └── Deployment (offline vs online / real-time)                   [1][2][3]
```

## Evidence for each branch

| Branch | [1] Zhou 2022 | [2] Borghini 2014 | [3] Kingphai 2025 |
|--------|---------------|-------------------|-------------------|
| 1 States | Workload (p.800); fatigue in passing (p.811) | Workload, fatigue, drowsiness, SA (pp.60–61) | Workload; fatigue in cross-subject studies (§III-G2) |
| 2 Context / labels | Paradigm families (p.800); Table I datasets (p.802) | Drivers and pilots, sim + real (pp.59–60, 68–71) | Performance, subjective, task-design labels (§III-B, III-C) |
| 3 Markers | α↓ θ↑ with workload (p.803); frontal/parietal (p.804) | Table 1 (pp.67–68); EOG (p.64); HR/HRV (pp.63–64) | HR, HRV, BP, respiration, eye tracking (§III-B3) |
| 4 Processing / inputs | §III-A to C (pp.801–805); CNN inputs (p.810) | IAF vs fixed bands (p.69); ICA (p.68) | Scaling, data scarcity, Table II inputs (§III-E) |
| 5 Models | §III-D, §IV (pp.805–812); domain adaptation suggested (p.813) | ANN, SVM, hierarchical Bayes (pp.68–69) | Table IV; CDA, DANN/GDANN, TCA (§III-G) |
| 6 Evaluation | Subject-dep. / cross-subject / cross-task; k-fold vs LOSO (p.806) | Offline vs online; subject-specific (p.69) | 5 problem types (Fig. 9); 7 CV schemes (Table III) |

## Design choices to discuss as a group

- **States vs methods.** Branch 1 is *what* we monitor; branches 4–6 are *how*. The lecturer's example taxonomy is method-only. Including states shows we understand T6's subcategories. Keep both, or make states a separate figure?
- **Evaluation as its own branch.** [3] argues that the problem type and the CV scheme change reported accuracy, so evaluation deserves a full branch rather than a footnote.
- **Where do challenges go?** Not in the taxonomy. They belong in §VI.
- **Thin coverage the taxonomy exposes**: drowsiness, vigilance and attention (only [2], pre-2012); fNIRS; wearable/ear-EEG. Flag these as gaps in §VI.

## Changelog

| Version | Date | Change | By |
|---------|------|--------|----|
| v1 | | First draft from [1] and [2] | |
| v1.1 | | Added [3]: learned inputs, domain adaptation, 5 problem types, CV schemes | |
