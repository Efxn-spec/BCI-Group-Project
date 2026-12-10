# Assignment 2 — Signal processing and baseline results (PhysioNet EEG)

## What the lecturer asked (our summary of the class message)

- **Assignment 2:** *explain* and *implement* EEG signal-processing techniques on the **PhysioNet EEG dataset** and use them to establish **baseline results**.
- **Final PMA (next):** build on that baseline. Try alternative methods or classifiers and compare their performance with it. See [`../final-pma/`](../final-pma/).
- Same group of 4 as Assignment 1.

The lecturer also shared 7 example programs (Examples 1–7, on the group drive, **not** in this repo). Our pipeline follows them step by step.

### Still unknown — fill in when we get them

| Item | Status |
|---|---|
| Formal brief, marking scheme, due date | ☐ not released / not seen yet |
| What to submit (report? code? presentation? demo?) | ☐ |
| The dataset link the lecturer shared in class | ☐ add here. The examples use EEGMMIDB, see [`dataset.md`](dataset.md) |
| **Our topic is T6 cognitive-state monitoring, but this dataset is motor movement.** Is that OK? | ☐ ask the lecturer (options below) |

**The T6 question to ask the lecturer.** EEGMMIDB records fist and feet movement, not workload or fatigue. Possible answers:
1. Everyone uses EEGMMIDB left vs right fist (what the examples do). **This is what we built.**
2. Stay on EEGMMIDB but pick a state-like contrast: baseline run 1 (eyes open) vs run 2 (eyes closed), a classic alpha-power/arousal contrast.
3. Use PhysioNet's **EEG During Mental Arithmetic Tasks** (rest vs mental arithmetic, 36 subjects, 175 MB, same licence). This is a direct mental-workload dataset, matching T6. It would need a new loader; steps 2–7 of the pipeline stay the same.

## Pipeline at a glance

| # | Step | Lecturer example | Our code | Setting |
|---|---|---|---|---|
| 0 | Load EDF + T0/T1/T2 annotations, look at the raw signal | Ex 1, Ex 2 | `eeg_pipeline.load_raw` | 64 ch, 160 Hz, runs 3/7/11 |
| 1 | Look at the signal in time, frequency and time–frequency domains | Ex 3 | `run_preprocessing.psd_stage_figure` | Welch PSD, 2 s windows |
| 2 | Mean removal | Ex 3–7 | `remove_mean` | per channel |
| 3 | Linear detrend | Ex 3–7 | `remove_linear_trend` | per channel |
| 4 | Notch filter | Ex 4 | `notch` | 60 Hz, Q = 30, zero-phase IIR |
| 5 | Band-pass filter | Ex 5 | `bandpass` | 1–40 Hz, zero-phase FIR |
| 6 | Epochs (trials) | Ex 6, Ex 7 | `make_epochs` | 0–4 s after cue, 641 samples |
| 7 | Features + classifier | *(ours)* | `run_baseline.py` | band power + LDA; CSP + LDA |
| 8 | Evaluation | *(ours)* | `run_baseline.py` | leave-one-run-out, shuffled 5-fold, leave-one-subject-out |

Our steps 2–6 reproduce the lecturer's Example 7 output for S001R03 **exactly** (largest difference 3 × 10⁻¹¹ V, float32 rounding; same labels). Every step is explained, with its reasons and likely oral questions, in [`methods/pipeline-explained.md`](methods/pipeline-explained.md).

## Baseline results (preliminary: 10 subjects, actual movement)

Left vs right fist, 45 trials per subject (S008: 30). Mean accuracy over subjects, and how many subjects beat the binomial 95% chance threshold (62% for 45 trials):

| Method | Within-subject, leave-one-run-out **(main result)** | Within-subject, shuffled 5-fold | Cross-subject, leave-one-subject-out |
|---|---|---|---|
| Majority class (floor) | 0.50 (0/10) | 0.49 (0/10) | 0.50 (0/10) |
| Band power (C3, Cz, C4) + LDA | 0.61 (4/10) | 0.55 (4/10) | 0.63 (4/10) |
| CSP + LDA | **0.65** (4/10) | 0.65 (4/10) | 0.62 (4/10) |

Details, figures and what they mean: [`results/README.md`](results/README.md).

## How to run it

```powershell
# 1. one-time setup (from the assignment-2 folder)
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r code/requirements.txt

# 2. get the data (see "Get the data" below), then:
python code/run_preprocessing.py     # ~30 s: filters + epochs -> data/processed/
python code/run_baseline.py          # ~1 min: features, classifiers, results/ + figures
```

Add `--task imagined` to both commands for the motor-imagery runs (4, 8, 12).

### Get the data

The EEG files are **not** in git (too big; blocked by `.gitignore`). Choose one:

- **Lecturer's sample (S001–S010):** open the Example 7 archive and copy its `database/` folder so the files sit at `data/raw/eegmmidb/S001/S001R03.edf` and so on. Windows 11 can open the `.rar` inside with File Explorer, or run `tar -xf "E7 EEG_Complete_Batch_Preprocessing.rar"`.
- **More subjects or imagined runs:** `python code/download_data.py --subjects 1-20 --task actual` downloads them from PhysioNet. That's about 2.5 MB per run. *This script has not been tested yet:* the setup run used only the lecturer's files.

## How this continues Assignment 1

- **Same pipeline map.** The Assignment 1 taxonomy branches (*signals & markers → processing → recognition models → evaluation*) are exactly steps 0–8 above. Reuse its wording and figures in the report.
- **Evaluation lessons applied.** Assignment 1 found reported accuracies are often inflated by data leakage and by random splits of time-series EEG (challenge C3), and that models generalise poorly across people (C2). So the baseline:
  - fits every learned step inside the training folds only;
  - reports a run-wise split as the main result;
  - compares it with a shuffled split;
  - tests across subjects;
  - judges accuracy against a proper chance threshold, not just 50%.
- **Honest finding to discuss:** on this dataset the shuffled split did **not** inflate accuracy. Each trial is a separate 4 s epoch, with no overlapping windows. That fits Assignment 1's point that leakage mainly comes from overlapping windows cut from the same block. See the results README.

## Folder map

```
assignment-2/
├── README.md                    this page
├── dataset.md                   EEGMMIDB facts, runs/events, licence, how to cite, local data notes
├── team-plan.md                 roles, tasks, timeline
├── methods/pipeline-explained.md  every step: what, why, settings, figure, oral questions
├── code/
│   ├── eeg_pipeline.py          shared functions (load, 4 preprocessing steps, epochs, band power)
│   ├── run_preprocessing.py     STEP 1 - EDF -> processed epochs + QC figure
│   ├── run_baseline.py          STEP 2 - features, classifiers, evaluation, figures
│   ├── download_data.py         optional - fetch more subjects from PhysioNet
│   ├── plot_style.py            one figure style for the report
│   └── requirements.txt
├── results/                     summary CSVs + figures (small, committed)
└── data/                        raw + processed EEG (NOT committed)
```

## Integrity and AI use

The code and explanations here were drafted with AI assistance, starting from the lecturer's examples. Before submitting:
- Every member must be able to run the pipeline and explain every step and setting.
- Rewrite the explanations in your own words.
- Declare AI use as the course policy requires.

Don't copy code into the submission without understanding it. Oral questions will expose that.
