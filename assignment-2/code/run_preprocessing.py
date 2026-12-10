"""STEP 1 - preprocess every left/right-fist recording and save its epochs.

Run from the assignment-2 folder:
    python code/run_preprocessing.py                  # actual movement (runs 3, 7, 11)
    python code/run_preprocessing.py --task imagined  # motor imagery  (runs 4, 8, 12)

Input : data/raw/**/S###R##.edf
Output: data/processed/<task>/S###R##.npz   (not committed: too large)
        results/preprocessing_summary_<task>.csv
        results/figures/preprocessing_psd_stages.png  (first recording only)
"""
import argparse
import csv
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # find our own modules

import matplotlib.pyplot as plt  # noqa: E402
import mne  # noqa: E402
import numpy as np  # noqa: E402
from scipy.signal import welch  # noqa: E402

import eeg_pipeline as ep  # noqa: E402
import plot_style as ps  # noqa: E402

A2 = Path(__file__).resolve().parent.parent  # the assignment-2 folder


def psd_stage_figure(raw, title, out_png):
    """Mean PSD over all 64 channels after each preprocessing step (one recording)."""
    stages = {"Raw EDF": raw.copy()}
    x = raw.copy()
    ep.remove_mean(x)
    ep.remove_linear_trend(x)
    ep.notch(x)
    stages["After 60 Hz notch"] = x.copy()
    ep.bandpass(x)
    stages["After 1-40 Hz band-pass (final)"] = x

    fs = raw.info["sfreq"]
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    for (name, r), colour in zip(stages.items(), [ps.BLUE, ps.ORANGE, ps.AQUA]):
        f, p = welch(r.get_data(picks="eeg") * 1e6, fs=fs, nperseg=int(2 * fs))
        ax.plot(f, 10 * np.log10(p.mean(axis=0)), color=colour, label=name)
    for edge in ep.BAND_HZ:
        ax.axvline(edge, color=ps.GREY, lw=0.8, ls="--")
    ax.axvline(ep.NOTCH_HZ, color=ps.GREY, lw=0.8, ls=":")
    ax.set(xlim=(0, fs / 2), xlabel="Frequency (Hz)", ylabel="Power (dB re 1 µV²/Hz)",
           title=title)
    ax.legend(loc="lower left")
    ax.text(0.99, 0.97, "Welch PSD, 2 s windows, mean of 64 channels\n"
            "dashed = 1 and 40 Hz band edges, dotted = 60 Hz",
            transform=ax.transAxes, ha="right", va="top", fontsize=7, color=ps.TEXT_2)
    fig.savefig(out_png)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--task", choices=list(ep.LEFT_RIGHT_RUNS), default="actual")
    parser.add_argument("--data-root", type=Path, default=A2 / "data" / "raw")
    parser.add_argument("--out", type=Path, default=A2 / "data" / "processed")
    parser.add_argument("--results", type=Path, default=A2 / "results")
    args = parser.parse_args()

    mne.set_log_level("ERROR")
    ps.apply()
    recordings = ep.find_recordings(args.data_root, ep.LEFT_RIGHT_RUNS[args.task])
    if not recordings:
        sys.exit(f"No {args.task}-movement EDF files found under {args.data_root}. "
                 "See 'Get the data' in assignment-2/README.md.")

    out_dir = args.out / args.task
    out_dir.mkdir(parents=True, exist_ok=True)
    (args.results / "figures").mkdir(parents=True, exist_ok=True)
    print(f"Found {len(recordings)} recordings for task '{args.task}'")

    rows = []
    for i, (subject, run, path) in enumerate(recordings):
        name = f"S{subject:03d}R{run:02d}"
        start = time.perf_counter()
        row = {"subject": subject, "run": run, "file": path.name, "status": "FAILED",
               "sfreq_hz": "", "duration_s": "", "n_left": 0, "n_right": 0, "seconds": 0.0,
               "note": ""}
        try:
            raw = ep.load_raw(path)
            row["sfreq_hz"] = raw.info["sfreq"]
            if raw.info["sfreq"] != ep.EXPECTED_SFREQ:
                # Different trial length would break stacking trials across subjects.
                raise ValueError(f"sampling rate is {raw.info['sfreq']} Hz, expected "
                                 f"{ep.EXPECTED_SFREQ} Hz - recording left out")
            clean = ep.preprocess(raw)
            epochs = ep.make_epochs(clean)
            # Second copy limited to 8-30 Hz for CSP. Filtering the continuous
            # recording (not the 4 s epochs) avoids filter edge effects.
            epochs_8_30 = ep.make_epochs(ep.bandpass(clean.copy(), ep.CSP_BAND_HZ))
            y = epochs.events[:, -1]
            np.savez_compressed(
                out_dir / f"{name}.npz",
                X=epochs.get_data().astype(np.float32),          # volts, 1-40 Hz
                X_8_30=epochs_8_30.get_data().astype(np.float32),  # volts, 8-30 Hz
                y=y, subject=subject, run=run, sfreq=raw.info["sfreq"],
                ch_names=np.array(epochs.ch_names), times=epochs.times,
            )
            row.update(status="OK", duration_s=round(raw.n_times / raw.info["sfreq"], 1),
                       n_left=int((y == 1).sum()), n_right=int((y == 2).sum()))
            if i == 0:
                psd_stage_figure(raw, f"Spectrum after each preprocessing step ({name})",
                                 args.results / "figures" / "preprocessing_psd_stages.png")
        except Exception as error:  # keep going with the next recording
            row["note"] = str(error)
        row["seconds"] = round(time.perf_counter() - start, 2)
        rows.append(row)
        print(f"  {name}: {row['status']}  left={row['n_left']} right={row['n_right']}"
              f"  ({row['seconds']} s) {row['note']}")

    summary = args.results / f"preprocessing_summary_{args.task}.csv"
    with summary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    ok = sum(r["status"] == "OK" for r in rows)
    print(f"\n{ok}/{len(rows)} recordings OK. Summary: {summary}")


if __name__ == "__main__":
    main()
