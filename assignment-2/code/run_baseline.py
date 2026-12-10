"""STEP 2 - baseline LEFT vs RIGHT fist classification on the saved epochs.

Run from the assignment-2 folder (after run_preprocessing.py):
    python code/run_baseline.py                  # actual movement
    python code/run_baseline.py --task imagined

Methods (every learned step is fitted on training folds only):
    Majority class  - predicts the most common training label (the floor to beat)
    Band power+LDA  - log mu (8-13 Hz) and beta (13-30 Hz) power at C3, Cz, C4 -> LDA
    CSP+LDA         - 8-30 Hz epochs -> 4 CSP spatial filters -> log-variance -> LDA

Evaluation schemes:
    within_run_split   - per subject, leave-one-run-out (train 2 runs, test the 3rd)
    within_shuffled    - per subject, stratified 5-fold with trials shuffled across runs
    cross_subject      - leave-one-subject-out (train on all other subjects)

Output: results/baseline_<task>_per_subject.csv, results/baseline_<task>_summary.csv,
        results/figures/<task>_*.png
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # find our own modules

import matplotlib.pyplot as plt  # noqa: E402
import mne  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from mne.decoding import CSP  # noqa: E402
from scipy.signal import welch  # noqa: E402
from scipy.stats import binom  # noqa: E402
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA  # noqa: E402
from sklearn.dummy import DummyClassifier  # noqa: E402
from sklearn.model_selection import LeaveOneGroupOut, StratifiedKFold, cross_val_predict  # noqa: E402
from sklearn.pipeline import make_pipeline  # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402

import eeg_pipeline as ep  # noqa: E402
import plot_style as ps  # noqa: E402

A2 = Path(__file__).resolve().parent.parent
MOTOR_CHANNELS = ["C3", "Cz", "C4"]  # over left motor cortex, midline, right motor cortex
METHOD_COLOURS = {"Majority class": ps.GREY, "Band power+LDA": ps.BLUE, "CSP+LDA": ps.ORANGE}
TICK_LABELS = {"Majority class": "Majority\nclass", "Band power+LDA": "Band power\n+LDA",
               "CSP+LDA": "CSP\n+LDA"}
SCHEME_TITLES = {
    "within_run_split": "Within-subject,\nleave-one-run-out",
    "within_shuffled": "Within-subject,\nshuffled 5-fold",
    "cross_subject": "Cross-subject,\nleave-one-subject-out",
}


def load_processed(folder):
    """Stack every saved recording into one table of trials."""
    files = sorted(Path(folder).glob("S*R*.npz"))
    if not files:
        sys.exit(f"No processed files in {folder}. Run code/run_preprocessing.py first.")
    parts = [np.load(f) for f in files]
    data = {
        "X": np.concatenate([p["X"] for p in parts]),
        "X_8_30": np.concatenate([p["X_8_30"] for p in parts]),
        "y": np.concatenate([p["y"] for p in parts]),
        "subject": np.concatenate([np.full(len(p["y"]), int(p["subject"])) for p in parts]),
        "run": np.concatenate([np.full(len(p["y"]), int(p["run"])) for p in parts]),
    }
    return data, float(parts[0]["sfreq"]), list(parts[0]["ch_names"])


def build_methods(fs, ch_names):
    """name -> (function that makes a fresh model, which input array it uses)."""
    picks = [ch_names.index(c) for c in MOTOR_CHANNELS]
    return {
        "Majority class": (lambda: DummyClassifier(strategy="most_frequent"), "X"),
        "Band power+LDA": (lambda: make_pipeline(ep.BandPower(fs=fs, picks=picks),
                                                 StandardScaler(), LDA()), "X"),
        "CSP+LDA": (lambda: make_pipeline(CSP(n_components=4, reg=None, log=True,
                                              norm_trace=False), LDA()), "X_8_30"),
    }


def chance_threshold(n_trials, alpha=0.05):
    """Accuracy that 2-class guessing exceeds with probability < alpha (binomial).

    Following Combrisson & Jerbi (2015): with few trials, 50% is NOT the right
    bar; an accuracy must be above this threshold to count as better than chance.
    """
    return binom.ppf(1 - alpha, n_trials, 0.5) / n_trials


def evaluate(data, methods, seed):
    rows = []
    subjects = np.unique(data["subject"])
    for name, (make_model, key) in methods.items():
        # Within-subject schemes: one model per subject.
        for s in subjects:
            m = data["subject"] == s
            X, y, runs = data[key][m], data["y"][m], data["run"][m]
            splits = {
                "within_run_split": (LeaveOneGroupOut(), runs),
                "within_shuffled": (StratifiedKFold(5, shuffle=True, random_state=seed), None),
            }
            for scheme, (cv, groups) in splits.items():
                pred = cross_val_predict(make_model(), X, y, cv=cv, groups=groups)
                rows.append((s, scheme, name, len(y), np.mean(pred == y)))
        # Cross-subject: train on everyone else, test on the held-out subject.
        pred = cross_val_predict(make_model(), data[key], data["y"], cv=LeaveOneGroupOut(),
                                 groups=data["subject"])
        for s in subjects:
            m = data["subject"] == s
            rows.append((s, "cross_subject", name, int(m.sum()), np.mean(pred[m] == data["y"][m])))
        print(f"  done: {name}")

    df = pd.DataFrame(rows, columns=["subject", "scheme", "method", "n_trials", "accuracy"])
    df["chance_threshold_95"] = df["n_trials"].map(chance_threshold)
    df["above_chance"] = df["accuracy"] > df["chance_threshold_95"]
    return df


def summarise(df):
    g = df.groupby(["scheme", "method"], sort=False)
    out = g["accuracy"].agg(mean="mean", sd="std", min="min", max="max").reset_index()
    out["subjects"] = g.size().values
    out["above_chance"] = g["above_chance"].sum().values
    return out.round(3)


def accuracy_figure(df, task, out_png):
    """One panel per evaluation scheme; one dot per subject; bar = mean."""
    schemes = list(SCHEME_TITLES)
    methods = list(METHOD_COLOURS)
    fig, axes = plt.subplots(1, len(schemes), figsize=(7.6, 3.3), sharey=True)
    rng = np.random.default_rng(0)
    threshold = df["chance_threshold_95"].median()
    for ax, scheme in zip(axes, schemes):
        for i, method in enumerate(methods):
            acc = df[(df.scheme == scheme) & (df.method == method)]["accuracy"].to_numpy()
            x = i + rng.uniform(-0.12, 0.12, len(acc))
            ax.scatter(x, acc, s=22, color=METHOD_COLOURS[method], edgecolor="white",
                       linewidth=0.8, zorder=3)
            ax.plot([i - 0.25, i + 0.25], [acc.mean()] * 2, color=ps.TEXT, lw=2, zorder=4)
            ax.text(i, 1.02, f"{acc.mean():.2f}", ha="center", fontsize=8, color=ps.TEXT)
        ax.axhline(0.5, color=ps.GREY, lw=0.8, ls="--")
        ax.axhline(threshold, color=ps.GREY, lw=0.8, ls=":")
        ax.set_xticks(range(len(methods)), [TICK_LABELS[m] for m in methods], fontsize=8)
        ax.set_title(SCHEME_TITLES[scheme], pad=16)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylim(0.2, 1.05)
    axes[0].set_ylabel("Accuracy (left vs right)")
    n_sub = df.subject.nunique()
    fig.suptitle(f"Baseline accuracy per subject, {task} movement, {n_sub} subjects", y=1.16)
    fig.text(0.5, -0.06, f"Dots = subjects, black bar and number = mean. Dashed = 0.50; "
             f"dotted = {threshold:.2f}, the binomial 95% chance threshold for "
             f"{int(df.n_trials.median())} trials.", ha="center", fontsize=7, color=ps.TEXT_2)
    fig.savefig(out_png)
    plt.close(fig)


def psd_figure(data, fs, ch_names, task, out_png):
    """Right-fist minus left-fist power at C3 and C4 (the lateralised ERD the baseline uses).

    Moving one hand lowers mu/beta power over the OPPOSITE motor cortex, so we
    expect right-minus-left < 0 at C3 (left hemisphere) and > 0 at C4.
    """
    subjects = np.unique(data["subject"])
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    for lo, hi in ep.BANDS.values():
        ax.axvspan(lo, hi, color="#000000", alpha=0.04, lw=0)
    ax.axhline(0, color=ps.GREY, lw=0.8)
    for ch, colour in [("C3", ps.BLUE), ("C4", ps.ORANGE)]:
        idx = ch_names.index(ch)
        diffs = []
        for s in subjects:
            db = {}
            for label in (1, 2):
                m = (data["subject"] == s) & (data["y"] == label)
                f, p = welch(data["X"][m, idx, :] * 1e6, fs=fs, nperseg=int(fs))
                db[label] = 10 * np.log10(p.mean(axis=0))
            diffs.append(db[2] - db[1])
        diffs = np.array(diffs)
        keep = (f >= 3) & (f <= 40)
        mean = diffs.mean(axis=0)[keep]
        sem = diffs.std(axis=0, ddof=1)[keep] / np.sqrt(len(subjects))
        hemisphere = "left" if ch == "C3" else "right"
        ax.fill_between(f[keep], mean - sem, mean + sem, color=colour, alpha=0.15, lw=0)
        ax.plot(f[keep], mean, color=colour, label=f"{ch} ({hemisphere} motor cortex)")
    ax.set(xlim=(3, 40), xlabel="Frequency (Hz)",
           ylabel="Right fist − left fist (dB)",
           title=f"Power difference between right- and left-fist trials, {task} movement, "
                 f"{len(subjects)} subjects")
    ax.legend(loc="upper right")
    ax.text(0.01, 0.03, "Line = mean over subjects, band = ±1 standard error.\n"
            "Shaded columns: mu 8-13 Hz and beta 13-30 Hz.",
            transform=ax.transAxes, fontsize=7, color=ps.TEXT_2)
    fig.savefig(out_png)
    plt.close(fig)


def csp_pattern_figure(data, fs, ch_names, subject, task, out_png):
    """CSP patterns of one subject, fitted on all their trials (for illustration only)."""
    m = data["subject"] == subject
    csp = CSP(n_components=4, reg=None, log=True, norm_trace=False)
    csp.fit(data["X_8_30"][m].astype(np.float64), data["y"][m])
    info = mne.create_info(ch_names, fs, "eeg")
    info.set_montage("standard_1005")
    fig = csp.plot_patterns(info, components=list(range(csp.n_components)), ch_type="eeg",
                            units="a.u.", size=1.3, show=False, name_format="CSP %d")
    fig.suptitle(f"CSP spatial patterns, subject S{subject:03d}, {task} movement, 8-30 Hz",
                 y=1.05, fontsize=10)
    fig.savefig(out_png)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--task", choices=list(ep.LEFT_RIGHT_RUNS), default="actual")
    parser.add_argument("--processed", type=Path, default=A2 / "data" / "processed")
    parser.add_argument("--results", type=Path, default=A2 / "results")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    mne.set_log_level("ERROR")
    ps.apply()
    figures = args.results / "figures"
    figures.mkdir(parents=True, exist_ok=True)

    data, fs, ch_names = load_processed(args.processed / args.task)
    data["X"] = data["X"].astype(np.float64)
    data["X_8_30"] = data["X_8_30"].astype(np.float64)
    subjects = np.unique(data["subject"])
    print(f"{len(data['y'])} trials from {len(subjects)} subjects "
          f"({(data['y'] == 1).sum()} left, {(data['y'] == 2).sum()} right)")

    df = evaluate(data, build_methods(fs, ch_names), args.seed)
    summary = summarise(df)
    df.round(4).to_csv(args.results / f"baseline_{args.task}_per_subject.csv", index=False)
    summary.to_csv(args.results / f"baseline_{args.task}_summary.csv", index=False)

    accuracy_figure(df, args.task, figures / f"{args.task}_baseline_accuracy.png")
    psd_figure(data, fs, ch_names, args.task,
               figures / f"{args.task}_power_difference_C3_C4.png")
    csp_pattern_figure(data, fs, ch_names, int(subjects[0]), args.task,
                       figures / f"{args.task}_csp_patterns_S{int(subjects[0]):03d}.png")

    print("\n" + summary.to_string(index=False))
    print(f"\nSaved results in {args.results}")


if __name__ == "__main__":
    main()
