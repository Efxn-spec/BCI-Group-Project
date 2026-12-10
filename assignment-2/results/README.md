# Baseline results — preliminary

**Data:** lecturer's sample, 10 subjects (S001–S010), real left/right fist movement (runs 3, 7, 11). That's 435 trials: 45 per subject, 30 for S008, whose run 11 file is incomplete.
**Produced by:** `python code/run_preprocessing.py` then `python code/run_baseline.py`. The output is deterministic (fixed seed 42), so re-running gives the same numbers.

## Files

| File | What it is |
|---|---|
| `preprocessing_summary_actual.csv` | One row per recording: sampling rate, duration, left/right trial counts, status |
| `baseline_actual_per_subject.csv` | Accuracy for every subject × method × evaluation scheme, plus chance threshold |
| `baseline_actual_summary.csv` | Mean, SD, min, max over subjects; number above chance |
| `figures/preprocessing_psd_stages.png` | Spectrum of S001R03: raw → after notch → after band-pass (Steps 1, 4, 5) |
| `figures/actual_power_difference_C3_C4.png` | Right-fist minus left-fist power at C3 and C4: the ERD the features use (Step 7) |
| `figures/actual_csp_patterns_S001.png` | The 4 CSP spatial patterns of S001 (illustration only) (Step 7b) |
| `figures/actual_baseline_accuracy.png` | Per-subject accuracy for every method and scheme (Step 8) |

## Summary

Mean accuracy over subjects (SD in brackets); "above chance" uses the binomial 95% threshold.

| Scheme | Method | Mean (SD) | Range | Above chance |
|---|---|---|---|---|
| Within-subject, leave-one-run-out | Majority class | 0.50 (0.03) | 0.47–0.53 | 0/10 |
| | Band power + LDA | 0.61 (0.17) | 0.44–0.91 | 4/10 |
| | **CSP + LDA** | **0.65 (0.16)** | 0.49–0.96 | 4/10 |
| Within-subject, shuffled 5-fold | Majority class | 0.49 (0.04) | 0.44–0.53 | 0/10 |
| | Band power + LDA | 0.55 (0.20) | 0.31–0.89 | 4/10 |
| | CSP + LDA | 0.65 (0.16) | 0.49–0.96 | 4/10 |
| Cross-subject, leave-one-subject-out | Majority class | 0.50 (0.02) | 0.47–0.53 | 0/10 |
| | Band power + LDA | 0.63 (0.09) | 0.49–0.82 | 4/10 |
| | CSP + LDA | 0.62 (0.11) | 0.51–0.82 | 4/10 |

Per subject, leave-one-run-out (band power / CSP):
- **Clearly decodable:** S004 (0.82 / 0.87), S007 (0.91 / 0.96).
- **Near chance:** S008 (0.47 / 0.50), S009 (0.44 / 0.53).

## What the numbers say (points for the report)

1. **The baseline works, but only modestly.**
   - CSP + LDA reaches **65%** mean accuracy with the honest split; band power, 61%.
   - Both beat the 50% floor, but only **4 of 10 subjects** pass the 62% chance threshold.
   - That's the "room for improvement" the Final PMA needs.
2. **People differ a lot** (range 0.44–0.96). This is the well-known person-to-person variability in BCI performance; some people show little ERD. Report per-subject results, not just the mean.
3. **CSP beats band power within a subject**, because it learns the best channel weights for that person. **Across subjects the advantage disappears** (0.62 vs 0.63): person-specific spatial filters don't transfer, while C3/C4 band power is more generic. That's Assignment 1's challenge C2 (generalisation) in practice.
4. **Shuffled 5-fold did NOT inflate accuracy here** (CSP 0.65 vs 0.65; band power was *lower*, 0.55 vs 0.61).
   - Our trials are separate, non-overlapping 4 s windows. Assignment 1's papers warned about inflation mainly where *overlapping* windows from one continuous block fall into both training and test sets.
   - So this result *refines* the Assignment 1 claim rather than contradicting it. Say so honestly.
   - Leave-one-run-out stays the main result because it matches real use: train today, test on a new block.
5. **The effect is physiologically plausible.** The power-difference figure shows the crossed pattern expected from motor ERD. S001's first CSP pattern sits over the right central area.

## Limitations (say them before the examiner does)

- **Small sample.** Only 10 of 109 subjects and 45 trials each, so the means have wide uncertainty (SD ≈ 0.16). Add subjects with `download_data.py` before the final report if time allows.
- **Real movement, not imagery.** Real movement also produces muscle and movement artefacts. Imagery (runs 4, 8, 12) is the more typical BCI task and is usually harder.
- **No artefact rejection.** No ICA and no trial rejection, the same as the lecturer's pipeline. Eye blinks and muscle noise remain.
- **Fixed settings.** 0–4 s window, 8–30 Hz CSP band, 4 CSP filters and plain LDA were not tuned. Tuning them is Final-PMA work, and must be done inside the training folds.
- **Approximate chance threshold.** The binomial threshold assumes independent trials.
