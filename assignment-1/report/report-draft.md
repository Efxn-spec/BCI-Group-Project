# EEG-Based Cognitive-State Monitoring for Passive Brain–Computer Interfaces: A Review of Neurophysiological Markers, Machine-Learning Methods and Evaluation Practice

<!-- FINAL v1 (AI-assisted, built from our reading notes; see the AI-Use Declaration). Each owner should still read their section and be able to explain it in the oral questions. Names and matric numbers go only in the submitted Word copy. -->

**Abstract** — Cognitive-state monitoring is a passive brain–computer interface (BCI) application that estimates a person's mental workload, fatigue, drowsiness or attention from brain and physiological signals, without any deliberate command from the user. This report reviews the area through three review papers that span about ten years of research: a neurophysiology-focused review of pilots and drivers (literature to about 2012) [2], a machine-learning-focused review of EEG workload recognition (to about 2021) [1], and a systematic review of deep learning for EEG workload assessment (to about 2023) [3]. We organise the field into a six-branch taxonomy: target states, elicitation and ground truth, signals and markers, processing and input formulation, recognition models, and evaluation. We then map the methods, datasets and measures in each branch and compare the three reviews. The comparison shows that recognition methods have moved from band-power indices and shallow classifiers to end-to-end deep networks and domain adaptation, and that within-subject offline accuracies above 80–90% are now common. However, three problems have persisted across all three reviews: systems still rarely work online in the real world, models generalise poorly across people, sessions and tasks, and evaluation practices such as shuffled cross-validation can inflate reported accuracy. We propose a research question on how much accuracy drops under honest, temporally separated evaluation and whether domain adaptation can recover it.

**Keywords** — passive brain–computer interface; EEG; mental workload; mental fatigue; drowsiness; machine learning

## I. Introduction

A brain–computer interface (BCI) links measured brain activity to a computer system. Most familiar BCIs are *active*: the user deliberately produces a brain pattern, for example by imagining a hand movement, to issue a command. Cognitive-state monitoring works differently. It is a *passive* BCI: the system continuously reads the user's brain and body signals and estimates their current mental state, while the user simply carries on with their task [1, p. 799]. The states of interest in this topic (T6) are mental workload, mental fatigue, drowsiness and vigilance, and attention or concentration.

The main motivation is safety in operator jobs. In driving, aviation and air-traffic control, an operator who is overloaded, fatigued or drowsy is more likely to make errors, and accidents in these settings are costly in lives [2, pp. 59–60]. Workload recognition is also used in education, medicine and nuclear plant operation [1, p. 800], and in *adaptive* information systems that change their behaviour according to the user's load [3, §III-D].

Why measure the brain rather than simply ask the person or watch their performance? Subjective scales such as NASA-TLX and SWAT are easy to use but cannot be collected continuously in real time and are not objective [1, p. 799]. Performance is also a poor guide on its own: two pilots can perform equally well while one of them has no spare mental capacity left, so workload and performance are not the same thing [2, p. 60]. Physiological signals can fill this gap. Among them, electroencephalography (EEG) is the most widely used, because it has high temporal resolution, is safe and relatively cheap, and is convenient to record [1, p. 799]. Its drawbacks are that the signals are weak, noisy and vary between people and over time [1, p. 799].

This review aims to answer four questions:

- **RQ1:** Which cognitive states are monitored, and which neurophysiological markers reflect them?
- **RQ2:** Which processing pipelines and recognition models are used, and how do they compare?
- **RQ3:** How are results evaluated, and how comparable are the reported accuracies?
- **RQ4:** Which challenges prevent real-world use, and what research could address them?

Section II describes the three review papers and why we selected them. Section III presents our taxonomy. Section IV maps the technical literature branch by branch. Section V compares the reviews and discusses how fairly their results can be compared. Section VI identifies trends, challenges and a proposed research question, and Section VII concludes. This is a literature review: we did not run any experiments.

## II. Review Scope and Paper Selection

### A. Selection criteria

The lecturer did not supply a starting paper for T6, so the group searched for review papers ourselves. We required that each paper (i) is a peer-reviewed review article, (ii) focuses on EEG-based monitoring of at least one T6 state, (iii) is published in a well-ranked journal, preferring Q1 journals, and (iv) together with the others, covers different periods and angles of the field. We selected three papers (Table I). According to SCImago Journal Rank (Scopus data, checked December 2026), *Neuroscience and Biobehavioral Reviews*, which published [2], was in Q1 in 2014 in all three of its categories (Behavioral Neuroscience, Cognitive Neuroscience, and Neuropsychology and Physiological Psychology). [IEEE TCDS, which published [1] and [3]: add the SCImago quartile, category and year (2022 and 2024).]

**Table I.** Selected review papers.

| Ref. | Authors, year | Journal | Review type | Literature up to | Main focus |
|---|---|---|---|---|---|
| [2] | Borghini et al., 2014 (online 2012) | Neurosci. Biobehav. Rev. | Narrative | ≈2012 | Neurophysiological markers of workload, fatigue and drowsiness in pilots and drivers |
| [1] | Zhou et al., 2022 (online 2021) | IEEE Trans. Cogn. Develop. Syst. | Narrative | ≈2021 | Full machine-learning pipeline for EEG workload recognition |
| [3] | Kingphai & Moshfeghi, 2025 (online 2024) | IEEE Trans. Cogn. Develop. Syst. | Systematic (PRISMA) | ≈2023 | Deep learning: input formulations, cross-validation, problem types |

### B. Why each paper was chosen

**Borghini et al. [2]** provides the neurophysiological foundation. It explains which EEG rhythms, eye-blink measures and heart-rate measures change as an operator moves from normal work to high workload, mental fatigue and drowsiness, using evidence from simulated and real driving and flight [2, pp. 62–68]. It is the only one of our papers that covers several T6 states and the transitions between them.

**Zhou et al. [1]** provides the computational pipeline. It reviews every step of EEG workload recognition, from task paradigms and public datasets to preprocessing, six feature domains, feature selection, classical classifiers, deep learning and evaluation, and closes with six open problems [1, pp. 800–814].

**Kingphai and Moshfeghi [3]** provides the most recent and most methodical view. It is a systematic review that follows PRISMA, searching six databases and including 108 studies [3, §II]. It adds three angles the older reviews lack: how inputs are formulated for deep networks, which cross-validation schemes are valid for time-series EEG, and five types of classification problem (within-subject, cross-subject, cross-session, cross-task and combined) [3, §III-E to III-G].

### C. How the papers relate

The three papers address the same core problem, detecting mental workload (and related states) from EEG, but from complementary angles: [2] explains *which markers* change and why, [1] explains *how machine learning recognises* the state, and [3] explains *how deep models should be built and evaluated*. They also form a citation chain: [3] cites both [2] and [1] as earlier reviews, and [1] cites the workload index developed by Borghini's group [1, p. 803]. Because their literature ends at about 2012, 2021 and 2023 respectively, comparing them shows which problems were solved over a decade and which persisted (Section V).

### D. Scope and limitations of this review

Our scope is EEG-centred, with other physiological signals (EOG, heart rate) included where the reviews use them. All three reviews centre on mental workload; drowsiness, vigilance and attention are covered only by [2], with evidence up to about 2012. Many numerical results in this report come from original studies cited inside the reviews; we report them "as reported in" the review and have not re-analysed them.

## III. Research Taxonomy

Fig. 2 shows our taxonomy of EEG-based cognitive-state monitoring. We built it by listing the categories each review uses, merging overlapping ones, and keeping a branch only when at least one review supports it; the reference tags on each leaf show the supporting papers. Fig. 1 shows how the branches connect as a working system.

![Fig. 1. Generic passive-BCI pipeline for cognitive-state monitoring (our own drawing, based on [1, Fig. 1], [2] and [3]).](figures/fig1_pipeline.png)

![Fig. 2. Taxonomy of EEG-based cognitive-state monitoring derived from [1]–[3] (our own drawing). Tags show which reviews support each sub-category.](figures/fig2_taxonomy.png)

**Branch 1 — Target cognitive states (what is monitored).** Mental workload is the portion of a person's limited mental capacity that the task actually demands [2, p. 60]; [1] divides it into underload, normal load and overload [1, p. 800]. Mental fatigue builds up gradually and does not fluctuate within seconds, whereas drowsiness can change quickly; rest relieves fatigue but can deepen drowsiness [2, p. 61]. Attention and situation awareness are linked to workload: as workload rises, situation awareness and then performance fall [2, p. 61, Fig. 1]. We keep the states as their own branch because the markers and labels differ by state, and because the coverage of each state differs strongly between the reviews.

**Branch 2 — Elicitation and ground truth (how states are produced and labelled).** States are induced either with cognitive laboratory tasks (n-back, Sternberg, mental arithmetic) or with operational tasks (driving, flight, air-traffic control, the NASA MATB multitask battery) [1, p. 800]. Labels come from the task design (e.g., 1-back = low, 3-back = high), from subjective ratings (NASA-TLX, SWAT, Workload Profile) or from performance [3, §III-B, III-C]. Public datasets belong here because they fix both the task and the labels [1, Table I].

**Branch 3 — Signals and markers (what is measured).** EEG is the central signal in all three reviews. Spectral markers are the best established: frontal-midline theta increases and parietal alpha decreases with workload [1, p. 803], [2, pp. 62–64]. Ocular and autonomic signals (blink rate and duration, heart rate and its variability) add information and help separate fatigue from drowsiness [2, pp. 63–66].

**Branch 4 — Processing and input formulation (how the signal is prepared).** This branch has two routes. The hand-crafted route runs preprocessing, then feature extraction in six domains, then feature selection [1, pp. 802–805]. The learned route feeds raw EEG, spectrograms or EEG "images" into a deep network that learns its own representation [1, p. 810], [3, §III-E]. Placing both routes under one branch shows that they are alternatives for the same step.

**Branch 5 — Recognition models (how the state is decided).** Models range from simple band-ratio indices [1, p. 803], [2, pp. 68–69] to classical classifiers (LDA, SVM, ANN, KNN, random forest) [1, pp. 806–809], deep networks (CNN, LSTM, DBN, autoencoders, attention) [1, pp. 809–812], [3, §III-E], and transfer learning or domain adaptation for new users and tasks [3, §III-G].

**Branch 6 — Evaluation (how results are judged).** Following [3], evaluation is a full branch rather than a footnote, because the problem type (within-subject, cross-subject, cross-session, cross-task) and the validation scheme strongly change the accuracy a study reports [3, §III-F, III-G]. Metrics [1, p. 806] and the offline-versus-online distinction [2, p. 69] complete the branch.

**Design choices.** Branches 1–3 describe the *problem* (what state, how induced, what signal), while branches 4–6 describe the *solution* (processing, model, evaluation). Research challenges are deliberately kept out of the taxonomy and discussed in Section VI. The taxonomy also exposes thin areas: drowsiness, vigilance and attention are supported only by [2], and fNIRS and wearable EEG appear only in passing.

## IV. Technical Literature Mapping

### A. Brain and physiological signals

EEG is preferred for cognitive-state monitoring because of its millisecond resolution and practicality [1, p. 799]. Table II summarises how the main markers change between states, simplified from the summary table in [2].

**Table II.** Direction of marker changes between cognitive states (simplified from [2, Table 1, pp. 67–68] and [2, §4.10]; ↑ increase, ↓ decrease, — not reported).

| Transition | Theta | Alpha | Delta | Beta | Blink rate / duration | Heart rate |
|---|---|---|---|---|---|---|
| Rising task demand (workload) | ↑ frontal-midline, parietal | ↓ frontal, central, parietal | — | — | ↓ | ↑ |
| Workload → mental fatigue | ↑ frontal-midline, parietal | ↑ frontal, occipital | ↑ | ↓ parietal | unchanged | unchanged |
| Fatigue → drowsiness | — | — | — | — | ↑ | ↓ |
| Awake → drowsy (directly) | — | ↑ | — | — | ↑ | ↓ |

Several finer markers are also reported. Short bursts of alpha activity ("alpha spindles") detect fatigue better than plain alpha power, and alpha bursts of 1–2 s have been linked to serious driving errors (as reported in [2, p. 64]). Age changes the theta response, which is strong in young adults and weak or absent in older adults [2, p. 64]. Heart rate rises with workload, but respiration alone is not a reliable workload indicator [2, pp. 63–64]. [3] lists heart rate, heart-rate variability, blood pressure, respiration and eye tracking as complementary physiological measures [3, §III-B].

### B. Experimental paradigms and public datasets

[1] separates *cognitive-oriented* paradigms, performed sitting still in a laboratory (n-back, Sternberg memory task, mental arithmetic, reading), from *operate-oriented* paradigms that simulate or perform a real job (driving, flight, air-traffic management, NASA MATB) [1, p. 800]. [2] focuses on the second kind, with professional pilots and drivers in simulators and real vehicles [2, pp. 59–60, 68–71]. Table III lists the public datasets identified by [1].

**Table III.** Public EEG workload datasets (summarised from [1, Table I, pp. 801–802]).

| Dataset | Subjects | Task | EEG channels | Note |
|---|---|---|---|---|
| EEGLearn | 15 (13 used) | Sternberg, 4 load levels | 64 | Supplied preprocessed, with features |
| EEGMAT (PhysioNet) | 66 (36 used) | Mental arithmetic vs rest | 23 | Two conditions |
| Hybrid EEG-NIRS | 26 | n-back (0/2/3), word generation | EEG + fNIRS | Multimodal |
| WM-EEG | 9 (epilepsy patients) | Sternberg | Scalp + intracranial | Connectivity studies |
| STEW | 48 | SIMKAP multitask | 14 | Subjective-rating labels |

Most participants in these datasets are healthy young students, and [1] warns that comparing accuracies across different datasets is not valid [1, p. 802].

### C. Preprocessing

Typical preprocessing includes band-pass filtering (e.g., 0.5–50 Hz) and a 50/60 Hz notch filter to remove mains noise, re-referencing (average, mastoid or Cz reference), optional down-sampling, cutting the signal into epochs, removing or interpolating bad channels, and handling artifacts either by rejecting contaminated segments or by correcting them with methods such as ICA [1, pp. 802–803]. [2] also uses ICA and recommends using each person's individual alpha frequency rather than fixed band limits, because fixed bands are a confound [2, pp. 68–69]. For deep models, [3] notes that there is no agreement on feature scaling (z-score, robust scaling, dB conversion) [3, §III-E].

### D. Feature extraction and selection

[1] groups hand-crafted EEG features into six domains [1, pp. 803–804]:
1. **Time domain** — event-related potentials (ERPs): P300 amplitude falls as workload rises, as do N100, N200 and P200; statistical and Hjorth parameters.
2. **Frequency domain** — band power or power spectral density (PSD), the most common feature: alpha falls and theta rises with workload.
3. **Time–frequency domain** — short-time Fourier transform, wavelets, empirical mode decomposition.
4. **Spatial domain** — frontal and parietal channels are most sensitive; spatial filters such as CSP, PCA and CCA.
5. **Nonlinear** — entropy measures and Lempel–Ziv complexity.
6. **Functional connectivity** — correlation, phase-locking value and graph measures.

[1] names PSD, ERP, entropy and connectivity as the most effective [1, p. 804]. Because these domains can produce many features, selection is often used: *filter* methods (t-test, ANOVA, mRMR, ReliefF) are fast but ignore the classifier; *wrapper* methods (recursive feature elimination, sequential forward selection) fit the classifier better but are costly and can overfit; *embedded* methods (LASSO, elastic net) select features during training [1, pp. 804–805]. For example, mRMR reduced 54 features to 15 and raised 5-level n-back accuracy by about 4% (as reported in [1, p. 805]).

### E. Classical machine learning

SVM is the most frequently used classifier in workload recognition; LDA is fast and has been used in real time in real driving; shallow ANNs handle several workload levels [1, pp. 806–809]. [1] summarises that SVM is simple and robust, LDA is fast but weaker on small or nonlinear data, and standard SVM and LDA are binary, whereas ANNs are naturally multi-class [1, p. 809]. Two examples show how strongly results depend on conditions. In a laboratory study, ERP features beat PSD features (91% vs 61%), but in real flight PSD beat ERP (70% vs 50%), because ERPs are more sensitive to noise (as reported in [1, pp. 807–809]). A random forest with channel and mRMR feature selection reached 92.9% for two workload classes but 84.6% for five classes (as reported in [1, p. 809]). Even in the deep-learning era, LDA, SVM, KNN and random forest remain standard baselines [3, §III-G].

In the older literature reviewed by [2], studies using band ratios, ANNs and SVMs detected workload, alertness or drowsiness offline with accuracies of roughly 89–99% (as reported in [2, pp. 68–69]); a multi-subject hierarchical Bayesian model performed about as well as subject-specific ANNs [2, p. 69].

### F. Deep learning

Deep learning is the main direction in the two newer reviews. CNNs are the most used architecture, taking raw EEG, extracted features or EEG images (spectral topographic maps) as input [1, p. 810]. On the same dataset (EEGLearn), successive CNN designs improved accuracy from 91.11% to 93.9% (as reported in [1, p. 810]) — one of the few fair, same-dataset comparisons available. Recurrent networks (LSTM) model temporal dynamics; hybrid CNN+LSTM models are the most common combination; deep belief networks and stacked denoising autoencoders use unsupervised pre-training, which helps with small datasets [1, pp. 810–811]. [1] observes that EEG networks are shallow (four to eight convolutional layers) and need more data and training time than classical models [1, p. 812].

[3] organises deep learning by *input formulation* [3, §III-E, Table II]: raw EEG to a CNN; one-dimensional time series to a 1D-CNN; spectrograms to a 2D-CNN; three-dimensional EEG images to a 3D-CNN; hybrid CNN with (Bi)LSTM; and more advanced designs with variational autoencoders, attention modules and hierarchical temporal attention. The trend is from learning a single dimension (spectral only) towards learning spatial, spectral and temporal patterns jointly [3, §III-E]. For data scarcity, [3] warns that image-style augmentation (shifting, rotating) and naive noise addition do not suit EEG, and points instead to shallow CNNs, transfer from pre-trained networks and pre-training on unlabelled data [3, §III-E].

Transfer learning and domain adaptation target the cross-subject and cross-task problems. [3] reports custom domain adaptation (AdaBN with maximum mean discrepancy), adversarial approaches (DANN/GDANN) for driver fatigue, and transfer component analysis (TCA) for cross-task workload [3, §III-G]; [1] had suggested such methods but found them rarely used for workload [1, p. 813].

### G. Evaluation measures and validation

Evaluation has three parts.

**Problem type.** [1] distinguishes subject-dependent, cross-subject and cross-task evaluation [1, p. 806]; [3] extends this to five types: within-subject, cross-subject, cross-session, cross-task, and combined cross-task and cross-subject [3, §III-G, Fig. 9]. Within-subject is by far the most studied; cross-session has barely been explored (only one adaptive autoencoder study), and cross-task shows limited progress [3, §III-G].

**Validation scheme.** Hold-out and k-fold cross-validation are common, with leave-one-subject-out used for cross-subject work [1, p. 806]. [3] compares seven schemes and recommends time-wise (time-series) splits, which train on earlier data and test on later data, because random k-fold shuffling of continuous EEG breaks its temporal order, leaks information between training and test sets, and overestimates performance [3, §III-F, §IV-I]. Many studies do not report which scheme they used [3, §III-F], [1, pp. 806, 811].

**Metrics.** Accuracy, sensitivity and specificity are the standard measures [1, p. 806]; [2] also reports correlations between EEG measures and driving performance and, for lapse detection, sensitivity and selectivity [2, pp. 65, 68].

### H. Applications

The applications differ by review. [2] targets safety-critical transport: car drivers, aircraft pilots and, in future, whole flight crews [2, pp. 70–71]. [1] lists education, driving, aviation, air-traffic control, medicine and nuclear plants [1, p. 800]. [3] frames workload assessment mainly for adaptive information systems and human–computer interaction, with some driver studies [3, §III-D, §III-G]. Future application ideas include online detection with dry electrodes [2, p. 70], [1, p. 813] and small "tinyML" models embedded in devices such as a pilot's helmet [3, §IV-F].

## V. Comparison and Discussion

### A. Paper-level comparison

Table IV compares the three reviews using the headings suggested in the assignment brief.

**Table IV.** Paper-level comparison of the three reviews.

| | [2] Borghini et al. (≈2012) | [1] Zhou et al. (≈2021) | [3] Kingphai & Moshfeghi (≈2023) |
|---|---|---|---|
| Signals / datasets | EEG + EOG + HR/HRV; mostly private simulator and real-vehicle data | EEG; five public datasets plus private data | EEG; data scarcity discussed; no dataset table |
| Techniques discussed | Band power, band ratios, alpha spindles, source imaging; ANN, SVM, hierarchical Bayes | Full pipeline: preprocessing, six feature domains, selection, SVM/LDA/ANN/RF, CNN/RNN/DBN/DAE/hybrids | Input formulations for deep nets; attention, VAE; domain adaptation |
| Evaluation approach | Change versus rest; offline accuracy; correlation with driving errors | Accuracy, sensitivity, specificity; subject-dependent vs cross-subject vs cross-task; k-fold vs LOSO | Seven CV schemes; five problem types; critique of shuffled splits |
| Strengths | Explains *why* markers change; several states; real operators; multimodal | Complete, well-ordered pipeline; lists public datasets; questions validation practice | Systematic and transparent search; up to date; exposes CV leakage and the cross-session gap |
| Limitations | Pre-deep-learning; little ML detail; small offline studies; emphasis on the authors' own lab | Workload only; EEG only; no systematic search; accuracies in its tables come from different setups | Deep learning only; called a meta-analysis but reports no pooled statistics; PRISMA counts inconsistent (108 vs 91 included); search used "cognitive load", not "mental workload"; few accuracy figures |

The table shows that the reviews are complementary rather than redundant. [2] is strongest on neurophysiology and ecological validity but weakest on computation; [1] is the reverse; [3] is strongest on methodological rigour but narrowest in model scope. Each review also has a methodological weakness of its own: [1] and [2] are narrative reviews with no stated search strategy, while [3], although systematic, reports inconsistent inclusion counts and may have missed studies that use the term "mental workload" [3, §II].

### B. Approach-level comparison

**Table V.** Comparison of features, models and evaluation approaches across the reviews.

| Approach | Strength | Limitation | Source |
|---|---|---|---|
| Band power / PSD (theta, alpha) | Most common; robust in real flight (PSD 70% vs ERP 50%) | Fixed bands ignore individual alpha frequency | [1, pp. 803, 809]; [2, pp. 62–64, 69] |
| ERP (P300, N100, N200) | Strong in the laboratory (91% vs 61% for PSD) | Sensitive to noise in the field | [1, pp. 803, 807–809] |
| Connectivity, entropy | Among the most effective features; connectivity reached 87% cross-task | Many features; computationally costly; harder to interpret | [1, pp. 804, 807] |
| Learned input (raw EEG, images) | No manual feature design; joint spatial-spectral-temporal learning | Needs more data; converting signals to images can lose information | [1, p. 810]; [3, §III-E] |
| EOG blinks, heart rate | Cheap; help separate fatigue from drowsiness | Affected by physical effort, anxiety and breathing | [2, pp. 63–66]; [3, §III-B] |
| Index / band ratio | Simple, interpretable, real-time | Coarse; group averages fail for many individuals | [1, p. 803]; [2, pp. 68–69] |
| LDA / SVM / KNN / RF | Fast, interpretable, strong baselines | Need hand-crafted features; SVM/LDA binary by default | [1, pp. 806–809]; [3, §III-G] |
| CNN / CNN+LSTM | Highest laboratory accuracies (≈92–96%) | Data-hungry, black box, rarely real-time; can struggle to separate medium from high load | [1, pp. 810–812]; [3, §III-G] |
| Domain adaptation | Targets cross-subject and cross-task shift | Cross-task still weak (TCA 30.0% average) | [1, p. 813]; [3, §III-G] |
| Random k-fold CV | Easy; most popular | Shuffling continuous EEG leaks information and inflates accuracy | [1, p. 806]; [3, §III-F, §IV-I] |
| Leave-subject-out / time-wise CV | Realistic; no future-to-past leakage | Lower reported accuracy | [1, p. 806]; [3, §III-F] |

### C. What changed between ≈2012, ≈2021 and ≈2023

Reading the three reviews in time order shows a clear pattern. **Methods** advanced quickly: from band-power indices and shallow ANNs or SVMs [2], to CNN, RNN and hybrid models with laboratory accuracies above 90% [1, pp. 810–812], to attention models, VAEs and domain adaptation [3, §III-E, III-G]. **Generalisation** improved much less: [2] reported subject-specific classifiers and a cross-task accuracy of 44.8% [2, p. 69]; [1] reported cross-task results near chance (about 50%) [1, p. 807]; and [3], despite domain adaptation, reports cross-task TCA at 30.0% on average and describes cross-session work as barely explored [3, §III-G]. **Real-world use** has not been achieved: [2] expected robust online systems "in the next 2–5 years" [2, p. 71], [1] still found most studies offline [1, p. 813], and [3] states that real-world applications remain limited [3, Abstract]. **Open data** grew slowly, from a call for a free dataset [2, p. 70], to five public datasets with most data still private [1, pp. 802, 812], to data scarcity being listed as the first open challenge [3, §IV-A]. In short, accuracy has gone up mainly in the easiest setting (within-subject, offline), while the harder settings needed for deployment have changed little.

### D. How fairly can reported results be compared?

The headline accuracies in the three reviews cannot be ranked against each other, for seven reasons:

1. **Different datasets and tasks.** [1] states that cross-dataset accuracy comparisons are invalid [1, p. 802]. Only same-dataset results, such as the EEGLearn sequence (91.11% → 93.9%), can be ranked [1, p. 810].
2. **Different numbers of classes.** 80% on two classes is not equivalent to 80% on three [1, p. 806]; one study fell from 97% (two classes) to 89% (three classes) (as reported in [2, p. 69]).
3. **Different validation splits.** k-fold produces higher accuracy than leave-one-subject-out [1, p. 806], and random shuffling of time-series EEG inflates results [3, §III-F].
4. **Unreported methods.** Many studies do not state their split or cross-validation [1, pp. 806, 811], [3, §III-F].
5. **Small samples.** Most studies use 6–30 subjects [1, p. 806]; [2] also notes small samples [2, p. 69].
6. **Offline vs online.** Nearly all figures are offline; in one study accuracy fell from 98.5% offline to 82–86% online (as reported in [2, p. 69]).
7. **Circular analysis.** Using the same data to choose and to test features risks inflated results [2, p. 70].

The fairest reading is therefore relative: within one study, under one protocol, one method may beat another; across studies, only broad trends are reliable. This is why [3]'s demand for standard, temporally honest evaluation is, in our view, the most important methodological contribution of the three reviews.

## VI. Trends, Challenges and Future Work

### A. Recent directions

- **End-to-end deep learning** that learns spatial, spectral and temporal features jointly [1, pp. 809–812], [3, §III-E].
- **Transfer learning and domain adaptation** for new users and new tasks [3, §III-G], [1, p. 813].
- **Strategies for small datasets**, including shallow networks and unsupervised pre-training [3, §III-E].
- **More rigorous evaluation**, including temporal cross-validation and leave-session-out testing [3, §III-F].
- **Deployment-oriented work**: dry or wearable sensors, online and continual learning, and resource-efficient "tinyML" models [1, p. 813], [2, pp. 70–71], [3, §IV-E, IV-F].

### B. Evidence-based challenges

**Table VI.** Main challenges and the evidence from each review.

| Challenge | [2] (≈2012) | [1] (≈2021) | [3] (≈2023) |
|---|---|---|---|
| C1. Laboratory accuracy does not transfer to online, real-world use | Offline ≈90%, no robust online system; 98.5% → 82–86% online (pp. 69–71) | Most studies offline; deep models rarely real-time; gel electrodes slow (p. 813) | Real-world applications limited; calls for online learning, integrated artifact removal, tinyML (Abstract, §IV-E, IV-F) |
| C2. Poor generalisation across people, sessions and tasks | Subject-specific classifiers; cross-task 44.8% (p. 69) | Cross-task ≈ chance; domain adaptation barely used (pp. 807, 813) | Cross-session barely explored; cross-task TCA 30.0%; combined settings untested (§III-G, III-H) |
| C3. Evaluation practice inflates reported accuracy | Risk of circular analysis; need agreed procedures (p. 70) | k-fold > LOSO; splits often unreported (pp. 806, 811) | Shuffled k-fold leaks information; CV often unreported (§III-F, §IV-I) |

**C1 — From the laboratory to the real world.** All three reviews, across more than ten years, report that detection works offline but not yet robustly online. [2] predicted online systems within two to five years [2, p. 71]; a decade later [3] still describes real-world applications as limited [3, Abstract]. The causes named are practical (slow gel electrodes [1, p. 813]), computational (deep models too heavy for real time [1, p. 813]) and methodological (artifact handling not built into the model [3, §IV-E]).

**C2 — Generalisation across people, sessions and tasks.** EEG varies between people and over time [1, p. 799], and classifiers trained for one person or one task often fail on another. Cross-task accuracy has stayed close to or below chance across all three reviews (44.8% [2, p. 69]; ≈50% [1, p. 807]; 30.0% with TCA [3, §III-G]), and cross-session generalisation has hardly been studied [3, §III-G]. Since a practical monitor must work on a new day without long recalibration, this is a central obstacle.

**C3 — Evaluation that inflates accuracy.** Random k-fold cross-validation remains the most popular scheme, yet shuffling continuous EEG lets temporally adjacent, highly similar segments fall into both training and test sets, which overestimates performance [3, §III-F, §IV-I]. Many studies do not even report their split [1, pp. 806, 811], [3, §III-F], and [2] had already warned about circular analysis [2, p. 70]. This challenge matters because it means that part of the apparent progress in C1 and C2 may not be real.

Two further challenges are supported but lie outside our main three: the scarcity of open benchmark datasets [2, p. 70], [1, pp. 812–813], [3, §IV-A], and unreliable ground-truth labels, since self-reports are subjective and can themselves add workload [2, p. 60], [3, §IV-B].

### C. Proposed research question

> **RQ:** How much does EEG mental-workload classification accuracy drop when models are evaluated with temporally separated splits (leave-session-out and time-wise) instead of shuffled k-fold cross-validation, and can unsupervised domain adaptation recover that drop?

**How to study it (proposal only; no implementation in this assignment).**
- **Data:** a public multi-session workload dataset, identified from [1, Table I] or newer sources, so that the study is reproducible (addressing the open-data problem).
- **Models:** one classical baseline (band power with SVM or LDA) and one compact deep model (a CNN), so that the effect is not specific to one model family.
- **Conditions:** (a) shuffled k-fold; (b) time-wise split within a session; (c) leave-session-out; (d) leave-session-out with unsupervised domain adaptation on the unlabelled target session.
- **Fairness rules:** identical data, preprocessing and number of classes in all conditions; every learned step (normalisation, feature selection, hyper-parameters) fitted inside the training folds only.
- **Measures:** accuracy, sensitivity and specificity per subject, compared against the chance level, with a paired statistical test between conditions.
- **Expected value:** the study directly tests the leakage claim of [3] (C3), measures the cross-session gap (C2), and shows how much accuracy a practical, recalibration-light monitor can expect (C1).

## VII. Conclusion

This review used three papers spanning about ten years to map EEG-based cognitive-state monitoring. Our taxonomy separates the problem (states, elicitation and labels, signals and markers) from the solution (processing and inputs, recognition models, evaluation). The strongest and most consistent findings are that frontal theta increases and parietal alpha decreases with mental workload, with distinct EEG, blink and heart-rate patterns for fatigue and drowsiness [2], [1]; that recognition has moved from band-power indices and shallow classifiers to deep networks with laboratory accuracies above 90% [1], [3]; and that evaluation design changes reported accuracy so much that results from different studies cannot be ranked directly [1], [3].

What researchers still need to solve is the same across all three reviews: making monitors work online in real settings, making them generalise to new people, sessions and tasks with little calibration, and evaluating them honestly with temporally separated splits on shared public data. Our proposed research question addresses the last two directly. A further gap is coverage: recent reviews concentrate on mental workload, so drowsiness, vigilance and attention deserve an up-to-date review of their own.

## AI-Use Declaration

An AI assistant was used to help organise the group's reading notes into a first draft, to edit wording and to format tables and figures. All sources were found, read and selected by the group. Every claim and citation was checked by the group against the cited page or section of the original review papers, and the final text is the group's responsibility. No references were generated by AI, and no experiments were run.

## References

[1] Y. Zhou, S. Huang, Z. Xu, P. Wang, X. Wu, and D. Zhang, "Cognitive workload recognition using EEG signals and machine learning: A review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 14, no. 3, pp. 799–818, Sep. 2022, doi: 10.1109/TCDS.2021.3090217.

[2] G. Borghini, L. Astolfi, G. Vecchiato, D. Mattia, and F. Babiloni, "Measuring neurophysiological signals in aircraft pilots and car drivers for the assessment of mental workload, fatigue and drowsiness," *Neurosci. Biobehav. Rev.*, vol. 44, pp. 58–75, 2014, doi: 10.1016/j.neubiorev.2012.10.003.

[3] K. Kingphai and Y. Moshfeghi, "Mental workload assessment using deep learning models from EEG signals: A systematic review," *IEEE Trans. Cogn. Develop. Syst.*, vol. 17, no. 1, pp. 40–60, 2025, doi: 10.1109/TCDS.2024.3460750.
