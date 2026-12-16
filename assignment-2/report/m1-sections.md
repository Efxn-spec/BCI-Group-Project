# EEG Signal Processing and Baseline Classification on the PhysioNet EEG Motor Movement/Imagery Dataset

<!-- Assignment 2 report — M1 sections (Introduction, Dataset, Loading and raw-signal inspection, Conclusion, AI-use declaration, references). DRAFT v1, AI-assisted: check every number against results/*.csv, rewrite in your own words. Sections 4–6 are written by M2, M3 and M4. The formal brief and due date are not out yet; adjust the structure when they are. -->

## 1. Introduction

In Assignment 1 we reviewed EEG-based cognitive-state monitoring and found that every working system follows the same pipeline: acquire the signal, clean it, extract features, classify, and evaluate [A1-1], [A1-3]. We also found three persistent problems: results rarely transfer to real use, models generalise poorly across people (challenge C2), and evaluation practice often inflates accuracy (challenge C3). Assignment 2 moves from reading about this pipeline to building it.

The aim of this assignment is to **explain and implement EEG signal-processing techniques on a public PhysioNet EEG dataset and use them to establish baseline classification results**. The baseline will be the reference point for the Final PMA, where we test alternative methods against it.

We use the PhysioNet EEG Motor Movement/Imagery Dataset (EEGMMIDB) [D1], [D2], the dataset used in the lecturer's seven example programs. Our task is to tell apart **real left-fist and right-fist movement** from 64-channel EEG. Our processing follows the lecturer's examples step by step (mean removal, linear detrend, 60 Hz notch, 1–40 Hz band-pass, 0–4 s epochs), and our own code reproduces the lecturer's Example 7 epochs for subject S001 run 3 exactly. We then add features (band power and common spatial patterns), a linear classifier, and an evaluation design that applies the lessons of Assignment 1: every learned step is fitted on training data only, a run-wise split is the main result, and accuracy is judged against a statistical chance level.

**Link to our topic.** Our group topic is T6 cognitive-state monitoring, while EEGMMIDB is a motor dataset. [STATUS: awaiting the lecturer's answer on whether this is acceptable. If the lecturer asks for a cognitive-state contrast, the same pipeline can be applied to EEGMMIDB's eyes-open vs eyes-closed baseline runs or to PhysioNet's EEG During Mental Arithmetic Tasks dataset [D4], which is a mental-workload dataset; only the loading step changes.] The processing and evaluation techniques are the same ones the reviews describe for cognitive-state monitoring (filtering, epoching, band-power features, LDA, cross-validation), so the skills transfer directly.

The rest of this report is organised as follows. Section 2 describes the dataset, Section 3 how we load and inspect it, Section 4 the preprocessing, Section 5 epoching and features, Section 6 classification and evaluation, and Section 7 concludes.

## 2. Dataset

EEGMMIDB was recorded with the BCI2000 system [D1] and is published on PhysioNet [D2], [D3]. Its key properties are summarised in Table 1.

**Table 1.** Properties of the EEG Motor Movement/Imagery Dataset (from the PhysioNet dataset page [D2]).

| Property | Value |
|---|---|
| Subjects | 109 (S001–S109) |
| Channels | 64 EEG, international 10-10 system |
| Sampling rate | 160 Hz (Nyquist frequency 80 Hz) |
| Format | EDF+ with embedded event annotations |
| Runs per subject | 14: two 1-min baselines (eyes open, eyes closed) and 12 two-minute task runs |
| Licence | Open Data Commons Attribution v1.0 |

Each subject performed four tasks, three runs each (Table 2). Every run contains three event codes: T0 marks rest, and T1 and T2 mark the two movement conditions. **The meaning of T1 and T2 depends on the run**, so a run must never be loaded without knowing its task.

**Table 2.** Runs and event codes. The run-to-task mapping follows the lecturer's Example 7 and MNE's `eegbci` module.

| Runs | Task | T1 | T2 |
|---|---|---|---|
| 1 / 2 | Baseline, eyes open / eyes closed | — | — |
| **3, 7, 11** | **Real left/right fist movement (used here)** | **left fist** | **right fist** |
| 4, 8, 12 | Imagined left/right fist movement | left fist | right fist |
| 5, 9, 13 | Real both fists / both feet | both fists | both feet |
| 6, 10, 14 | Imagined both fists / both feet | both fists | both feet |

**Data used in this report.** We used the recordings supplied with the lecturer's Example 7: subjects S001–S010, runs 3, 7 and 11. One file (S008 run 11) was an incomplete download and was excluded, leaving 29 recordings. In S001 run 3, each cue lasts 4.1 s and is followed by 4.2 s of rest, giving 15 cues per two-minute run (8 left and 7 right in that run). This yields 45 trials per subject (30 for S008): **435 trials in total, 219 left and 216 right**, so the two classes are balanced and the chance level is about 50%.

## 3. Data Loading and Raw-Signal Inspection

**Loading.** Each EDF file is read with MNE-Python together with its embedded annotations. Channel names in the files carry trailing dots (e.g., `C3..`, `Fc5.`); we standardise them (`C3`, `FC5`) and attach standard electrode positions so that topographic maps can be drawn later. MNE returns the signal in volts, which we convert to microvolts for plotting. A check confirms that every file is sampled at 160 Hz.

**Single channel (lecturer's Example 1).** Fig. 1 shows channel C3, over the left motor cortex, for the whole of S001 run 3, with the rest, left-fist and right-fist periods shaded. The raw trace ranges over roughly ±200 µV, with slow wandering of the baseline and occasional large spikes. None of this makes the movement periods visible by eye. The movement-related changes we will classify are small changes in mu (8–13 Hz) and beta (13–30 Hz) power that are hidden in this broadband signal, which is why filtering and feature extraction are needed.

![Fig. 1. Raw EEG at C3 for S001 run 3, with T0 (rest), T1 (left fist) and T2 (right fist) periods shaded. Produced by `code/plot_raw_signals.py`.](../results/figures/raw_single_channel_C3.png)

**All 64 channels (lecturer's Example 2).** Fig. 2 shows all 64 channels for the first 20 s of the same run. Two observations guide the preprocessing. First, large, slow deflections appear together on the frontal channels (Fp1, Fpz, Fp2, AF and F rows) at about 3, 7, 10.5, 15 and 17 s, and fade towards the back of the head. This pattern is typical of eye blinks. Second, some temporal channels (e.g., T8) carry more high-frequency activity than their neighbours, which is typical of muscle activity. Neither artefact is removed by the lecturer's pipeline, which we reproduce; we list this as a limitation and as a candidate improvement for the Final PMA.

![Fig. 2. All 64 raw EEG channels for the first 20 s of S001 run 3 (each trace centred for display; scale bar 250 µV). Shading as in Fig. 1.](../results/figures/raw_64_channels.png)

## 4. Preprocessing — *[M2 writes this section]*

*Mean removal, linear detrend, 60 Hz notch (Q = 30, zero-phase IIR), 1–40 Hz zero-phase FIR band-pass; spectra before and after (results/figures/preprocessing_psd_stages.png). Source material: methods/pipeline-explained.md, steps 1–5.*

## 5. Epoching and Feature Extraction — *[M3 writes this section]*

*0–4 s epochs after each T1/T2 cue (641 samples); log band power in mu and beta at C3, Cz, C4; CSP (8–30 Hz, 4 filters). Figures: actual_power_difference_C3_C4.png, actual_csp_patterns_S001.png.*

## 6. Classification and Evaluation — *[M4 writes this section]*

*LDA; within-subject leave-one-run-out (main result), shuffled 5-fold, cross-subject leave-one-subject-out; binomial chance threshold; results tables from results/baseline_actual_summary.csv and per-subject figure.*

## 7. Conclusion

We implemented the complete EEG processing chain demonstrated in the lecturer's examples on the PhysioNet EEG Motor Movement/Imagery Dataset, reproduced the lecturer's Example 7 epochs exactly, and added features, a classifier and an evaluation design to obtain baseline results for left- versus right-fist movement. With the run-wise split, which matches real use (train on earlier blocks, test on a new one), CSP with LDA reached a mean accuracy of 0.65 and band power with LDA 0.61 over ten subjects, against a majority-class floor of 0.50. Only 4 of the 10 subjects exceeded the binomial chance threshold of about 62% for 45 trials, and accuracy ranged widely between people (0.44 to 0.96).

Three findings connect back to Assignment 1. First, CSP outperformed band power within a subject but lost that advantage across subjects (0.62 vs 0.63), a concrete example of the cross-subject generalisation problem (challenge C2). Second, shuffled 5-fold cross-validation did not inflate accuracy here, because our trials are separate, non-overlapping 4 s epochs; this refines rather than contradicts the leakage warning of Assignment 1 (challenge C3), which concerns overlapping windows from one continuous recording. Third, large person-to-person differences mean that per-subject results must be reported, not only the mean.

The baseline is deliberately simple and has clear limitations: only ten subjects, real rather than imagined movement, no artefact removal (eye blinks and muscle activity are visible in the raw data), and fixed, untuned settings. These limitations define the work for the Final PMA, where alternative classifiers, artefact handling, filter-bank CSP, Riemannian methods and a compact deep network will be compared against this baseline under the same data and the same cross-validation splits.

## Declaration of AI Use

[Adapt to the exact wording the course policy requires.] Generative AI (Claude, Anthropic) was used to help draft the analysis code and the first versions of the explanatory text, starting from the lecturer's example programs. All group members ran the code, checked that it reproduces the lecturer's Example 7 output, verified every reported number against the result files, and rewrote the text in their own words. The group takes full responsibility for the content.

## References

[D1] G. Schalk, D. J. McFarland, T. Hinterberger, N. Birbaumer, and J. R. Wolpaw, "BCI2000: A general-purpose brain-computer interface (BCI) system," *IEEE Trans. Biomed. Eng.*, vol. 51, no. 6, pp. 1034–1043, 2004, doi: 10.1109/TBME.2004.827072.

[D2] G. Schalk, "EEG Motor Movement/Imagery Dataset (version 1.0.0)," PhysioNet, 2009, doi: 10.13026/C28G6P.

[D3] [Copy the PhysioNet platform citation exactly as shown on the dataset page — currently listed as Pollard et al., *Nature Health*, 2026, doi: 10.1038/s44360-026-00096-z; older works cite Goldberger et al., *Circulation*, vol. 101, no. 23, e215, 2000.]

[D4] I. Zyma *et al.*, "Electroencephalograms during mental arithmetic task performance," *Data*, vol. 4, no. 1, art. 14, 2019, doi: 10.3390/data4010014. *(Only if the lecturer asks for a T6 dataset.)*

[A1-1] Y. Zhou, S. Huang, Z. Xu, P. Wang, X. Wu, and D. Zhang, "Cognitive workload recognition using EEG signals and machine learning: A review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 14, no. 3, pp. 799–818, Sep. 2022, doi: 10.1109/TCDS.2021.3090217.

[A1-3] K. Kingphai and Y. Moshfeghi, "Mental workload assessment using deep learning models from EEG signals: A systematic review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 17, no. 1, pp. 40–60, 2025, doi: 10.1109/TCDS.2024.3460750.

*(Renumber to one consistent [1], [2], … list when the full report is assembled.)*
