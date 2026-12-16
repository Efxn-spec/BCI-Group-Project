"""STEP 0 - look at the raw signal before any processing (lecturer's Examples 1 and 2).

Run from the assignment-2 folder:
    python code/plot_raw_signals.py                       # S001 run 3 (default)
    python code/plot_raw_signals.py --subject 4 --run 7   # any other recording

Input : data/raw/**/S###R##.edf
Output: results/figures/raw_single_channel_C3.png   (Example 1: one channel + T0/T1/T2)
        results/figures/raw_64_channels.png         (Example 2: all 64 channels + T0/T1/T2)
        results/raw_annotation_summary.csv          (cue counts and durations, for the dataset section)
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # find our own modules

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import eeg_pipeline as ep  # noqa: E402
import plot_style as ps  # noqa: E402

A2 = Path(__file__).resolve().parent.parent
# Same colour for the same event in every figure
EVENT_STYLE = {"T0": ("rest", ps.GREY), "T1": ("left fist", ps.BLUE), "T2": ("right fist", ps.ORANGE)}


def shade_events(ax, raw, t_max, label=True):
    """Shade every annotation that starts before t_max; label the first of each type."""
    seen = set()
    for onset, dur, desc in zip(raw.annotations.onset, raw.annotations.duration,
                                raw.annotations.description):
        if onset >= t_max or desc not in EVENT_STYLE:
            continue
        name, colour = EVENT_STYLE[desc]
        ax.axvspan(onset, min(onset + dur, t_max), color=colour,
                   alpha=0.10 if desc == "T0" else 0.18, lw=0,
                   label=f"{desc} = {name}" if label and desc not in seen else None)
        seen.add(desc)


def legend_in_order(ax, **kw):
    """Legend sorted T0, T1, T2 whatever order the events appear in."""
    handles, labels = ax.get_legend_handles_labels()
    pairs = sorted(zip(labels, handles))
    ax.legend([h for _, h in pairs], [l for l, _ in pairs], **kw)


def single_channel_figure(raw, channel, title, out_png):
    """Example 1: one channel over the whole run, with the cue periods shaded."""
    data = raw.get_data(picks=[channel])[0] * 1e6  # volts -> microvolts
    t = raw.times
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    shade_events(ax, raw, t[-1])
    ax.plot(t, data, color=ps.TEXT, lw=0.5)
    ax.set(xlim=(0, t[-1]), xlabel="Time (s)", ylabel=f"{channel} (µV)", title=title)
    legend_in_order(ax, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=3, fontsize=7.5)
    ax.grid(False)
    fig.savefig(out_png)
    plt.close(fig)


def all_channels_figure(raw, title, out_png, seconds=20.0, spacing_uv=250.0):
    """Example 2: all 64 channels stacked, first `seconds` of the run, cues shaded."""
    n = int(seconds * raw.info["sfreq"])
    data = raw.get_data(picks="eeg")[:, :n] * 1e6
    data = data - data.mean(axis=1, keepdims=True)  # centre each trace on its own line (display only)
    t = raw.times[:n]
    names = raw.ch_names
    fig, ax = plt.subplots(figsize=(7.0, 9.5))
    shade_events(ax, raw, seconds)
    offsets = -np.arange(len(names)) * spacing_uv
    for trace, off in zip(data, offsets):
        ax.plot(t, trace + off, color=ps.TEXT, lw=0.35)
    ax.set_yticks(offsets)
    ax.set_yticklabels(names, fontsize=5.5)
    ax.set(xlim=(0, seconds), ylim=(offsets[-1] - spacing_uv, spacing_uv), xlabel="Time (s)",
           title=title)
    ax.grid(False)
    # scale bar so the reader can judge amplitude
    x0 = seconds * 1.015
    ax.plot([x0, x0], [offsets[-1] - 0.8 * spacing_uv, offsets[-1] + 0.2 * spacing_uv],
            color=ps.TEXT, lw=1.2, clip_on=False)
    ax.text(x0 + 0.15, offsets[-1] - 0.3 * spacing_uv, f"{spacing_uv:.0f} µV", ha="left",
            va="center", fontsize=7)
    legend_in_order(ax, loc="upper center", bbox_to_anchor=(0.5, -0.05), ncol=3, fontsize=7.5)
    fig.savefig(out_png)
    plt.close(fig)


def annotation_summary(raw, tag):
    rows = []
    for desc in ("T0", "T1", "T2"):
        mask = raw.annotations.description == desc
        durs = raw.annotations.duration[mask]
        rows.append({"recording": tag, "event": desc, "meaning": EVENT_STYLE[desc][0],
                     "count": int(mask.sum()),
                     "mean_duration_s": round(float(durs.mean()), 2) if len(durs) else ""})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--subject", type=int, default=1)
    parser.add_argument("--run", type=int, default=3)
    parser.add_argument("--channel", default="C3", help="channel for the single-channel figure")
    parser.add_argument("--data", type=Path, default=A2 / "data" / "raw")
    args = parser.parse_args()

    matches = [p for s, r, p in ep.find_recordings(args.data, [args.run]) if s == args.subject]
    if not matches:
        sys.exit(f"S{args.subject:03d}R{args.run:02d}.edf not found under {args.data}")
    raw = ep.load_raw(matches[0])
    tag = f"S{args.subject:03d}R{args.run:02d}"
    print(f"{tag}: {len(raw.ch_names)} channels, {raw.info['sfreq']:.0f} Hz, "
          f"{raw.times[-1]:.1f} s, {len(raw.annotations)} annotations")

    ps.apply()
    figs = A2 / "results" / "figures"
    figs.mkdir(parents=True, exist_ok=True)
    single_channel_figure(raw, args.channel, f"{tag}, channel {args.channel}: raw EEG with task cues",
                          figs / f"raw_single_channel_{args.channel}.png")
    all_channels_figure(raw, f"{tag}: all 64 channels, first 20 s (raw)", figs / "raw_64_channels.png")

    rows = annotation_summary(raw, tag)
    with open(A2 / "results" / "raw_annotation_summary.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for r in rows:
        print(f"  {r['event']} ({r['meaning']}): {r['count']} cues, mean {r['mean_duration_s']} s")


if __name__ == "__main__":
    main()
