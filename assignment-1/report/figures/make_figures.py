"""Draw the two Assignment 1 report figures (our own drawings, built from [1]-[3]).

    python make_figures.py      ->  fig1_pipeline.png, fig2_taxonomy.png (same folder)

Only matplotlib is needed. Edit the text lists below, then re-run.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parent
TEXT, TEXT_2, LINE = "#191919", "#555555", "#9a9a9a"
BLUE, BLUE_BG = "#257de0", "#e8f1fc"
ORANGE, ORANGE_BG = "#f47230", "#fdeee6"
AQUA, AQUA_BG = "#00a383", "#e2f6f1"
plt.rcParams.update({"font.size": 9, "font.family": "DejaVu Sans", "savefig.dpi": 250,
                     "savefig.bbox": "tight", "savefig.pad_inches": 0.05})


def box(ax, x, y, w, h, text, edge, fill, weight="normal", size=9, color=TEXT):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                linewidth=1.1, edgecolor=edge, facecolor=fill))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
            fontweight=weight, color=color, linespacing=1.25)


def arrow(ax, start, end, color=LINE, style="-|>", ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=11, color=color,
                                 linewidth=1.1, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}"))


# ---------------------------------------------------------------------------
# Fig. 1 - generic passive-BCI cognitive-state monitoring pipeline
# ---------------------------------------------------------------------------
def figure_pipeline():
    stages = [
        ("Operator\n& task", "driving, flight, ATC,\nn-back, MATB", ORANGE, ORANGE_BG),
        ("Signal\nacquisition", "EEG (+ EOG, HR/HRV,\neye tracking)", BLUE, BLUE_BG),
        ("Pre-\nprocessing", "filter, notch, re-ref.,\nepoch, artifact removal", BLUE, BLUE_BG),
        ("Features or\nlearned input", "band power, ERP,\nentropy, connectivity /\nraw EEG, images", BLUE, BLUE_BG),
        ("Recognition\nmodel", "index, LDA/SVM,\nCNN/LSTM,\ndomain adaptation", BLUE, BLUE_BG),
        ("State\nestimate", "workload, fatigue,\ndrowsiness level", AQUA, AQUA_BG),
    ]
    fig, ax = plt.subplots(figsize=(10, 3.0))
    w, h, gap, y = 1.45, 0.95, 0.42, 1.05
    for i, (title, sub, edge, fill) in enumerate(stages):
        x = i * (w + gap)
        box(ax, x, y, w, h, title, edge, fill, weight="bold", size=9.5)
        ax.text(x + w / 2, y - 0.12, sub, ha="center", va="top", fontsize=7.6, color=TEXT_2,
                linespacing=1.25)
        if i:
            arrow(ax, (x - gap + 0.03, y + h / 2), (x - 0.03, y + h / 2))
    # closed loop: estimate -> adaptive system -> back to the operator
    x_first, x_last = w / 2, 5 * (w + gap) + w / 2
    y_loop = y + h + 0.45
    ax.plot([x_last, x_last, x_first], [y + h, y_loop, y_loop], color=AQUA, lw=1.1, ls="--")
    arrow(ax, (x_first, y_loop), (x_first, y + h + 0.02), color=AQUA, ls="--")
    ax.text((x_first + x_last) / 2, y_loop + 0.06,
            "Closed loop: an adaptive system changes the task, warns the operator or hands over control",
            ha="center", va="bottom", fontsize=8, color=AQUA)
    ax.text((x_first + x_last) / 2, -0.45,
            "Evaluation covers every learned step: problem type (within / cross-subject / cross-session / "
            "cross-task), validation scheme, metric, offline vs online",
            ha="center", va="top", fontsize=7.8, color=TEXT_2, style="italic")
    ax.set_xlim(-0.1, 6 * (w + gap) - gap + 0.1)
    ax.set_ylim(-0.75, 2.85)
    ax.axis("off")
    fig.savefig(OUT / "fig1_pipeline.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. 2 - taxonomy (research map)
# ---------------------------------------------------------------------------
TAXONOMY = [
    ("1. Target cognitive states", [
        "Mental workload (under / normal / overload) [1][2][3]",
        "Mental fatigue [2][3]",
        "Drowsiness / vigilance decrement [2]",
        "Attention & situation awareness [2]"]),
    ("2. Elicitation & ground truth", [
        "Cognitive lab tasks: n-back, Sternberg, arithmetic [1][3]",
        "Operational tasks: driving, flight, ATC, MATB [1][2][3]",
        "Labels: task design, NASA-TLX, performance [1][2][3]",
        "Public datasets: EEGLearn, EEGMAT, STEW ... [1]"]),
    ("3. Signals & markers", [
        "Central: EEG (also MEG, fNIRS) [1][2][3]",
        "Spectral: frontal theta up, parietal alpha down [1][2]",
        "Ocular / autonomic: blinks, HR, HRV [2][3]"]),
    ("4. Processing & inputs", [
        "Preprocessing: filter, re-reference, epoch, artifacts [1][3]",
        "Hand-crafted features: 6 domains [1][3]",
        "Feature selection: filter / wrapper / embedded [1]",
        "Learned input: raw EEG, 1D/2D/3D, images [1][3]"]),
    ("5. Recognition models", [
        "Index-based: theta/alpha ratios [1][2]",
        "Classical ML: LDA, SVM, ANN, KNN, RF [1][2][3]",
        "Deep learning: CNN, LSTM, DBN, (V)AE, attention [1][3]",
        "Transfer / domain adaptation: TCA, DANN, MMD [1][3]"]),
    ("6. Evaluation", [
        "Problem type: within, cross-subject/session/task [1][2][3]",
        "Validation: k-fold, LOSO, session-out, time-wise [1][3]",
        "Metrics: accuracy, sensitivity, specificity [1]",
        "Deployment: offline vs online [1][2][3]"]),
]


def figure_taxonomy():
    leaf_h, leaf_gap, group_gap = 0.42, 0.10, 0.38
    heights = [len(leaves) * (leaf_h + leaf_gap) - leaf_gap for _, leaves in TAXONOMY]
    total = sum(heights) + group_gap * (len(TAXONOMY) - 1)
    fig, ax = plt.subplots(figsize=(10, 9.2))
    root_x, root_w = 0.0, 2.0
    br_x, br_w = 2.6, 3.15
    lf_x, lf_w = 6.25, 4.9
    root_y = total / 2
    box(ax, root_x, root_y - 0.7, root_w, 1.4,
        "EEG-based\ncognitive-state\nmonitoring\n(passive BCI)", ORANGE, ORANGE_BG,
        weight="bold", size=10)
    top = total
    for (branch, leaves), gh in zip(TAXONOMY, heights):
        mid = top - gh / 2
        box(ax, br_x, mid - 0.33, br_w, 0.66, branch, BLUE, BLUE_BG, weight="bold", size=9)
        arrow(ax, (root_x + root_w, root_y), (br_x, mid), style="-", rad=0.0)
        for j, leaf in enumerate(leaves):
            ly = top - j * (leaf_h + leaf_gap) - leaf_h
            box(ax, lf_x, ly, lf_w, leaf_h, leaf, "#c9c9c9", "white", size=8.2)
            arrow(ax, (br_x + br_w, mid), (lf_x, ly + leaf_h / 2), style="-")
        top -= gh + group_gap
    ax.text(lf_x + lf_w, -0.32, "[1] Zhou et al. 2022   [2] Borghini et al. 2014   "
            "[3] Kingphai & Moshfeghi 2025", ha="right", va="top", fontsize=7.8, color=TEXT_2)
    ax.set_xlim(-0.1, lf_x + lf_w + 0.1)
    ax.set_ylim(-0.6, total + 0.1)
    ax.axis("off")
    fig.savefig(OUT / "fig2_taxonomy.png")
    plt.close(fig)


if __name__ == "__main__":
    figure_pipeline()
    figure_taxonomy()
    print("saved", OUT / "fig1_pipeline.png", OUT / "fig2_taxonomy.png")
