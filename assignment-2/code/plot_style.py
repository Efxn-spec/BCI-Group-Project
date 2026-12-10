"""One plotting style for every figure, so the report looks consistent."""
import matplotlib

matplotlib.use("Agg")  # save figures without opening windows
import matplotlib.pyplot as plt  # noqa: E402

# Colour-blind-checked categorical colours, always used in this order.
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
GREY = "#8a8a8a"           # reference marks (chance level etc.)
TEXT, TEXT_2 = "#191919", "#666666"


def apply():
    plt.rcParams.update({
        "figure.dpi": 110, "savefig.dpi": 220, "savefig.bbox": "tight",
        "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
        "axes.edgecolor": "#b3b3b3", "axes.labelcolor": TEXT, "text.color": TEXT,
        "xtick.color": TEXT_2, "ytick.color": TEXT_2,
        "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "lines.linewidth": 1.5, "legend.frameon": False,
    })
