# Dataset — PhysioNet EEG Motor Movement/Imagery Dataset (EEGMMIDB) v1.0.0

Page: https://physionet.org/content/eegmmidb/1.0.0/ (facts below checked against it on 2026-12-10)

## Key facts

| Item | Value | Source |
|---|---|---|
| Subjects | 109 (folders S001–S109) | PhysioNet file listing |
| EEG channels | 64, international 10-10 system (Nz, F9, F10, FT9, FT10, A1, A2, TP9, TP10, P9, P10 left out) | PhysioNet page |
| Sampling rate | 160 Hz → Nyquist frequency 80 Hz | PhysioNet page |
| Recording system | BCI2000 | PhysioNet page |
| Format | EDF+ with an embedded annotation channel; also a `.event` file per recording | PhysioNet page |
| Runs per subject | 14: two 1-min baselines (eyes open, eyes closed) and 12 two-minute task runs (4 tasks × 3) | PhysioNet page |
| Size | 3.4 GB uncompressed (1.9 GB zip); about 2.5 MB per EDF | PhysioNet page |
| Licence | Open Data Commons Attribution v1.0. Use is allowed, **with attribution** | PhysioNet page |
| Mains frequency | 60 Hz (recorded in the USA) | lecturer's Example 4; visible as a peak in our figure |

## Runs and labels

| Runs | Task | T0 | T1 | T2 |
|---|---|---|---|---|
| 1 | Baseline, eyes open | — | — | — |
| 2 | Baseline, eyes closed | — | — | — |
| **3, 7, 11** | **Real left/right fist movement** *(our baseline)* | rest | left fist | right fist |
| 4, 8, 12 | Imagined left/right fist movement | rest | left fist | right fist |
| 5, 9, 13 | Real both-fists/both-feet movement | rest | both fists | both feet |
| 6, 10, 14 | Imagined both-fists/both-feet movement | rest | both fists | both feet |

The PhysioNet page defines T0/T1/T2 per task type but does **not** list which run number is which. The run-to-task mapping above comes from the lecturer's Example 7 and matches MNE's `eegbci` module. **The meaning of T1/T2 depends on the run**, so the code only loads runs 3/7/11 (or 4/8/12 with `--task imagined`).

From the S001R03 annotations:
- A cue (T1 or T2) lasts 4.1 s, followed by 4.2 s of rest (T0).
- A new cue comes every ~8.3 s.
- That gives 15 cues per 2-minute run (7 or 8 per class), so **45 trials per subject** for runs 3+7+11.

## Data we have locally

The lecturer's Example 7 archive includes `database/S001…S010`, runs 3, 7 and 11 (30 files).
- **S008R11 is an unfinished browser download** (`.crdownload`), so we left it out. S008 has 30 trials instead of 45.
- Result: 29 recordings, **435 trials** (219 left, 216 right).

## Practical gotchas

- **Channel names.** Channel names in the EDF have trailing dots (`C3..`, `Fc5.`). `load_raw` renames them to standard names (`C3`, `FC5`) and adds electrode positions. The lecturer's scripts use the dotted names (`"C3.."`).
- **Units.** MNE gives volts. Multiply by 10⁶ for µV in plots.
- **Sampling rate check.** The preprocessing script checks every file is 160 Hz and leaves out any that isn't. Check `preprocessing_summary_*.csv` after downloading more subjects.
- **Event channel.** The `.edf.event` files repeat the annotations already inside the EDF, so they are not read.

## How to cite (as requested on the PhysioNet page)

- G. Schalk, D. J. McFarland, T. Hinterberger, N. Birbaumer, and J. R. Wolpaw, "BCI2000: A general-purpose brain-computer interface (BCI) system," *IEEE Trans. Biomed. Eng.*, vol. 51, no. 6, pp. 1034–1043, 2004, doi: 10.1109/TBME.2004.827072.
- G. Schalk, "EEG Motor Movement/Imagery Dataset (version 1.0.0)," PhysioNet, 2009, doi: 10.13026/C28G6P.
- The PhysioNet page also asks for its standard platform citation. It currently lists Pollard et al., "PhysioNet as a global platform for biomedical research," *Nature Health*, 2026, doi: 10.1038/s44360-026-00096-z. Copy the exact reference from the page when writing the report.
  - Older work cites Goldberger et al., *Circulation*, vol. 101, no. 23, e215, 2000, doi: 10.1161/01.CIR.101.23.e215.

## Alternative dataset for T6 (if the lecturer agrees)

**EEG During Mental Arithmetic Tasks (EEGMAT) v1.0.0:** https://physionet.org/content/eegmat/1.0.0/
- 36 subjects, 23-channel Neurocom system (10-20 layout). Each subject has a 60 s rest segment and a 60 s mental-arithmetic segment (serial subtraction).
- Labels split subjects into good and bad counters.
- 175 MB, same ODC-By licence.
- The page does not state the sampling rate. Check the files.
- Cite: I. Zyma *et al.*, "Electroencephalograms during mental arithmetic task performance," *Data*, vol. 4, no. 1, art. 14, 2019, doi: 10.3390/data4010014.
