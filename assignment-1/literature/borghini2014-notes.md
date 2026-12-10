# Reading notes — Borghini et al. (2014) [2]

**Measuring neurophysiological signals in aircraft pilots and car drivers for the assessment of mental workload, fatigue and drowsiness**
Neurosci. Biobehav. Rev., 44, 58–75. Received Feb 2012, online 30 Oct 2012, volume 2014.
Authors: IRCCS Fondazione Santa Lucia + Sapienza University of Rome (the Babiloni group, active in passive BCI for aviation).

> AI-assisted starter notes. Check every line against the PDF and rewrite in your own words before reusing.

## In one sentence
A **neurophysiology-centred** review of *what changes* in EEG, EOG (eye blinks) and heart rate as drivers and pilots move from normal operation → high workload → mental fatigue → drowsiness, and how well those changes have been detected.

## Why it fits T6
It covers **four T6 subcategories at once**: mental workload, fatigue, vigilance/drowsiness, and attention (focused and sustained attention, situation awareness), in a real operational setting (driving and flying).

## Structure (page numbers)

| Section | Pages | Content |
|---------|-------|---------|
| 1 Introduction | 59–60 | Safety motivation (WHO road deaths, aviation accidents); drivers vs pilots |
| 2 Mental workload + situation awareness | 60–61 | Definitions; Fig. 1 workload → SA → performance |
| 3 Mental fatigue and drowsiness | 61 | Definitions; fatigue vs drowsiness |
| 4.1–4.3 EEG and workload/attention | 62–63 | θ, α changes with task demand and multitasking |
| 4.4 HR/HRV and respiration | 63–64 | |
| 4.5 EOG (blinks) | 64 | Blink rate, duration, latency |
| 4.6 Age and working memory | 64 | |
| 4.7 EEG and fatigue/drowsiness | 64–65 | Alpha bursts, spindles, lapses |
| 4.8 HR and EOG for fatigue/drowsiness | 65–66 | |
| 4.9 Brain sources | 66 | DLPFC, ACC, pre-SMA, thalamus, hippocampus |
| 4.10 Discussion | 66 | **Continuum of states** |
| Table 1 | 67–68 | **Summary table: each state × band/signal, ↑/↓, with sources** |
| 5.2 EEG vs driving performance; detection accuracy | 68–69 | Classifier results |
| 5.3 Open issues | 69–70 | |
| 6 Future directions | 70–71 | Online detection, dry electrodes, crew monitoring, BCI control |

## Key content

### Definitions
- **Mental workload**: "the portion of an individual's limited mental capacity that is actually required by task demands" (O'Donnell and Eggemeier, 1986; quoted p.60). It is not a property of the brain alone; it emerges from task + circumstances + operator skill (p.60).
- **Workload ≠ performance**: two pilots can score the same yet one has no spare capacity left (p.60). This is why we need neurophysiological measures.
- **Situation awareness (SA)**: workload ↑ → SA ↓ → performance ↓ (Fig. 1, p.61).
- **Mental fatigue**: gradual, cumulative; does not fluctuate over seconds. **Drowsiness** does fluctuate quickly; rest relieves fatigue but worsens drowsiness (p.61).
- States do **not** always follow alert → fatigued → drowsy in order (p.61).

### Signals reviewed
- **Central:** EEG (also MEG mentioned).
- **Autonomic / peripheral:** EOG (blink rate, blink duration, blink latency), HR, HRV, respiration, GSR (p.59–60).

### The core finding: Table 1 (pp.67–68) and §4.10 (p.66)

| Transition (vs rest) | Delta | Theta | Alpha | Beta | Blink rate | Blink duration | HR |
|----------------------|-------|-------|-------|------|-----------|----------------|----|
| ↑ Task demand (workload) | | ↑ frontal-midline, parietal | ↓ frontal, central, parietal | | ↓ | ↓ | ↑ |
| Workload → mental fatigue | ↑ | ↑ frontal-midline, parietal | ↑ frontal, occipital | ↓ parietal | ↓ (unchanged) | ↓ (unchanged) | ↑ (unchanged) |
| Fatigue → drowsiness | | | | | ↑ | ↑ | ↓ |
| Awake → drowsy directly | | | ↑ | | ↑ | ↑ | ↓ |

Simplified from Table 1 and §4.10. Check the original table before using; it lists the source study for each arrow.

Other points:
- **Frontal midline theta ↑** appears with task demand, focused attention, time pressure, flight simulation, ATC, working memory (p.62).
- Parietal alpha ↓ with working-memory load (p.64).
- Age matters: theta ↑ in young, less in middle-aged, none in older adults (p.64).
- **Alpha spindles** (short alpha bursts) detect fatigue better than plain alpha power (Simon et al., 2011; p.64).
- Brief alpha bursts (1–2 s) linked to severe driving errors (Papadelis et al., 2007; p.64).
- EEG "attention lapses" >3 s correlate with lane position and crashes (p.65).
- Respiration alone is **not** a good workload indicator (p.64).
- Novice vs expert pilots: novices show more prefrontal theta (Fig. 6, pp.69–70).

### Detection results (pp.68–69). All OFFLINE unless stated

| Study (as cited in [2]) | Signals / method | Result |
|-------------------------|------------------|--------|
| Gevins et al. 1995 | δ/α ratio | 89% drowsiness |
| Lin et al. 2006 | EEG power + ICA | 91% alertness |
| Fu et al. 2008 | hi-res EEG + probabilistic PCA | 97% (2-class) → **89% (3-class)** |
| (SVM follow-up) | 19 EEG ch + EOG, SVM | 99% |
| Shen et al. 2008 | multi-class SVM, sleep-deprived drivers | 91.2% |
| Khushaba et al. 2011 | EEG + ECG + EOG, wavelets | 95–97% |
| Baldwin & Penaranda 2012 | ANN, working memory | within-task 85.3–87.1%, **cross-task 44.8%** |
| Wilson & Russell 2003b | ANN, EEG + HR + resp + eye, MATB | 98.5% offline, **online 82–86%** |
| Wang et al. 2012 | hierarchical Bayes, multi-subject | ≈ subject-specific ANN, stable over 3 levels |
| Jones lab (2007–2011) | EEG spectral, lapse detection | sensitivity 73.5%, selectivity 25.5% (p.65) |

Overall: offline detection ≈ **90%**, but **no robust online system** yet (abstract p.58; p.69; p.70).

### Open issues and future (pp.69–71)
- No consensus on the best features or algorithms; tasks differ between studies (p.69).
- Risk of **circular analysis**; need agreed evaluation procedures (p.70).
- Problems: head geometry, electrode misplacement, **non-stationarity** of EEG (p.70).
- **Fixed frequency bands are a confound**. Use the **individual alpha frequency (IAF)** or the full spectrum (p.69).
- Classifiers are **subject-specific**; they fail across subjects and sessions (p.69).
- Need a **free public workload EEG dataset** like the BCI competitions (p.70).
- Small samples, offline only (p.69).
- Future: **online** detection (predicted "in the next 2–5 years", p.71), **dry/capacitive electrodes** (p.70), **crew-level joint workload** (hyperscanning) (pp.70–71), adaptive bidirectional human–machine interaction (p.71), and measuring the extra workload that active BCI control itself adds (p.71).

## Our critique (for Section V)

Strengths
- Explains the **neurophysiology**, i.e. why θ/α/blinks/HR change. Gives the taxonomy a "markers" branch.
- Covers **several states** (workload, fatigue, drowsiness, attention) and the **transitions** between them.
- **Ecological validity**: real and simulated driving and flight, professional pilots.
- Multimodal (EEG + EOG + HR).

Limitations
- **Old**: literature up to ~2012, so no deep learning, no modern public datasets.
- Little detail on preprocessing and ML pipeline.
- Narrative review: no systematic search method.
- Domain-specific (transport); lab paradigms less covered.
- Accuracies come from heterogeneous small offline studies.
- Authors' own lab work features prominently (possible selection bias; worth a sentence in §V).

## Feeds into our report
- §I: safety motivation, definitions of workload, fatigue, drowsiness, SA
- §III taxonomy: "cognitive states" branch + "signals and markers" branch
- §IV: EEG/EOG/HR markers (Table 1), application contexts
- §V: 2012 vs 2021 comparison of what changed
- §VI: online detection, dry electrodes, IAF, open datasets, crew monitoring
