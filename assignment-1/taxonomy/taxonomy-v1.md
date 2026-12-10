# Research Taxonomy — v1 (preliminary, for Part A)

**Root:** EEG-based Cognitive-State Monitoring (passive BCI)

Every branch below comes from at least one of our two reviews: **[1] Zhou 2022**, **[2] Borghini 2014**. Rename and reorganise in our own words before submission. The lecturer will judge whether the categories are logical and supported by the papers (12 marks).

## Diagram

GitHub renders this automatically. For the report, redraw it in draw.io/PowerPoint so it looks consistent with our figures.

```mermaid
flowchart LR
    ROOT["EEG-based Cognitive-State<br/>Monitoring (passive BCI)"]

    ROOT --> S["1. Target cognitive states"]
    S --> S1["Mental workload<br/>under / normal / overload [1][2]"]
    S --> S2["Mental fatigue [2]"]
    S --> S3["Drowsiness / vigilance [2]"]
    S --> S4["Attention & situation awareness<br/>focused, sustained, multitasking [2]"]

    ROOT --> P["2. Elicitation & context"]
    P --> P1["Cognitive-oriented lab tasks<br/>n-back, Sternberg, arithmetic, SIMKAP [1]"]
    P --> P2["Operate-oriented tasks<br/>driving, flight, ATC, MATB, aCAMS [1][2]"]
    P --> P3["Ground truth / labels<br/>task level, NASA-TLX, SWAT, performance [1][2]"]
    P --> P4["Public datasets<br/>EEGLearn, EEGMAT, EEG-NIRS, WM-EEG, STEW [1]"]

    ROOT --> M["3. Signals & markers"]
    M --> M1["Central: EEG (also MEG, fNIRS) [1][2]"]
    M --> M2["Spectral markers<br/>frontal θ up, parietal α down with load;<br/>δ/θ/α up, β down with fatigue [1][2]"]
    M --> M3["Autonomic / ocular<br/>EOG blinks, HR, HRV [2]"]

    ROOT --> D["4. Processing pipeline"]
    D --> D1["Preprocessing<br/>filtering, re-reference, epoching,<br/>artifact removal (ICA, ASR) [1]"]
    D --> D2["Feature extraction<br/>time / ERP, frequency / PSD, time-freq,<br/>spatial, nonlinear, connectivity [1]"]
    D --> D3["Feature selection<br/>filter, wrapper, embedded [1]"]

    ROOT --> C["5. Recognition models"]
    C --> C1["Index-based<br/>θ/α workload index, band ratios [1][2]"]
    C --> C2["Classical ML<br/>SVM, LDA, ANN, KNN, Bayes [1][2]"]
    C --> C3["Deep learning<br/>CNN, RNN/LSTM, DBN, DAE, hybrid [1]"]

    ROOT --> E["6. Evaluation"]
    E --> E1["Generalisation scheme<br/>subject-dependent, cross-subject,<br/>cross-session, cross-task [1][2]"]
    E --> E2["Validation<br/>hold-out, k-fold, LOSO [1]"]
    E --> E3["Metrics<br/>accuracy, sensitivity, specificity [1]"]
    E --> E4["Deployment<br/>offline vs online / real-time [1][2]"]
```

## Text version (paste into Word for Part A)

```
EEG-based Cognitive-State Monitoring (passive BCI)
├── 1. Target cognitive states
│   ├── Mental workload (underload / normal / overload)          [1][2]
│   ├── Mental fatigue                                           [2]
│   ├── Drowsiness / vigilance decrement                         [2]
│   └── Attention & situation awareness                          [2]
├── 2. Elicitation & context
│   ├── Cognitive-oriented lab tasks (n-back, Sternberg, arithmetic)  [1]
│   ├── Operate-oriented tasks (driving, flight, ATC, MATB)      [1][2]
│   ├── Ground-truth labels (task level, NASA-TLX, performance)  [1][2]
│   └── Public datasets (EEGLearn, EEGMAT, EEG-NIRS, WM-EEG, STEW)  [1]
├── 3. Signals & markers
│   ├── Central: EEG (+ MEG, fNIRS)                              [1][2]
│   ├── Spectral markers (frontal θ↑, parietal α↓; δ/θ/α↑ β↓ fatigue)  [1][2]
│   └── Autonomic / ocular: EOG blinks, HR, HRV                  [2]
├── 4. Processing pipeline
│   ├── Preprocessing (filter, re-reference, epoch, artifact removal)  [1]
│   ├── Feature extraction (time, frequency, time-freq, spatial, nonlinear, connectivity)  [1]
│   └── Feature selection (filter, wrapper, embedded)            [1]
├── 5. Recognition models
│   ├── Index-based (θ/α workload index, band ratios)            [1][2]
│   ├── Classical ML (SVM, LDA, ANN, KNN, Bayes)                 [1][2]
│   └── Deep learning (CNN, RNN/LSTM, DBN, DAE, hybrid)          [1]
└── 6. Evaluation
    ├── Generalisation scheme (subject-dep., cross-subject/session/task)  [1][2]
    ├── Validation (hold-out, k-fold, leave-one-subject-out)     [1]
    ├── Metrics (accuracy, sensitivity, specificity)             [1]
    └── Deployment (offline vs online / real-time)               [1][2]
```

## Evidence for each branch

| Branch | [1] Zhou 2022 | [2] Borghini 2014 |
|--------|---------------|-------------------|
| 1 States | Workload only (p.800); fatigue mentioned (p.811) | Workload, fatigue, drowsiness, SA (pp.60–61) |
| 2 Context | Two paradigm families (p.800); Table I datasets (p.802) | Drivers and pilots, sim + real (pp.59–60, 68–71) |
| 3 Markers | α↓ θ↑ with workload (p.803); frontal/parietal regions (p.804) | Table 1 (pp.67–68); EOG (p.64); HR/HRV (pp.63–64) |
| 4 Pipeline | §III-A to C (pp.801–805) | IAF vs fixed bands (p.69); ICA (p.68) |
| 5 Models | §III-D, §IV (pp.805–812) | ANN, SVM, hierarchical Bayes (pp.68–69) |
| 6 Evaluation | Evaluation types and validation (p.806) | Offline vs online; subject-specific (p.69) |

## Design choices to discuss as a group

- **States vs methods.** Branch 1 is *what* we monitor; branches 4–6 are *how*. The lecturer's example taxonomy is method-only (preprocessing → features → models). Including states shows we understand T6's subcategories. Keep both, or make states a separate figure?
- **Where do challenges go?** Not in the taxonomy. They belong in §VI.
- **Coverage gaps the taxonomy exposes**: fNIRS-only, ear-EEG and wearables, transfer learning and domain adaptation. These are thin in both reviews. Either add a newer review or flag them as gaps in §VI.

## Changelog

| Version | Date | Change | By |
|---------|------|--------|----|
| v1 | | First draft from [1] and [2] | |
