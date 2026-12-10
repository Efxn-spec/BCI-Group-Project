# Final PMA — beyond the baseline

**Lecturer's summary:** build on the Assignment 2 baseline by exploring alternative methods or classifiers and comparing their performance. The formal brief isn't released yet.

## Rule for a fair comparison

Every new method must use the **same data, the same trials, the same cross-validation splits and the same metric** as the baseline:
- Assignment 2's leave-one-run-out split as the main scheme;
- leave-one-subject-out as the second scheme;
- accuracy, with the binomial chance threshold.

Any setting we tune (window, band, number of filters, hyper-parameters) must be chosen **inside the training folds** (nested CV). Otherwise the comparison leaks, which is Assignment 1's challenge C3.

## Candidate ideas (pick a few; don't do them all)

| Idea | Replaces | Why it might help | Effort |
|---|---|---|---|
| Shrinkage LDA, SVM, logistic regression, random forest | LDA | Same features, different classifier; shrinkage helps with few trials | low |
| Window tuning (e.g. 0.5–2.5 s, 1–3 s) | 0–4 s | Leaves out cue-evoked activity and late noise | low |
| Filter-bank CSP (several sub-bands, best features selected) | CSP 8–30 Hz | The best frequency band differs between people | medium |
| Riemannian geometry (covariance → tangent space → logistic regression, `pyriemann`) | CSP + LDA | Strong classical method for small EEG datasets | medium |
| EEGNet (compact CNN) [Lawhern et al. 2018] | features + LDA | Deep-learning comparison point that links to Assignment 1's DL review [3] | high |
| Artefact handling (ICA for eye/muscle noise) | none | Real movement adds muscle artefacts | medium |
| Imagined movement (runs 4, 8, 12) or more subjects | — | Closer to real BCI use; tighter estimates | low |

Reference: V. J. Lawhern *et al.*, "EEGNet: a compact convolutional neural network for EEG-based brain–computer interfaces," *J. Neural Eng.*, vol. 15, no. 5, art. 056013, 2018, doi: 10.1088/1741-2552/aace8c (checked on Crossref).
