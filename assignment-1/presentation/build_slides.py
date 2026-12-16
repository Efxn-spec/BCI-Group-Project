"""Build the Part C slide deck (16:9) with python-pptx.

    pip install python-pptx
    python build_slides.py OUT.pptx

Speaker per slide is in the notes. Fill in group number and names in PowerPoint
(never in this public repo). Figures come from ../report/figures/.
"""
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
FIG = HERE.parent / "report" / "figures"

# Palette: deep indigo (night shift / cockpit), amber (alert, fatigue), teal (healthy state)
INK = RGBColor(0x1B, 0x22, 0x3C)       # dominant dark
INK_2 = RGBColor(0x4A, 0x52, 0x6B)     # secondary text
AMBER = RGBColor(0xE9, 0x9A, 0x2C)     # accent
TEAL = RGBColor(0x1F, 0x8A, 0x80)      # support
PALE = RGBColor(0xF1, 0xF3, 0xF8)      # card fill
PALE_AMBER = RGBColor(0xFC, 0xF1, 0xE1)
PALE_TEAL = RGBColor(0xE3, 0xF3, 0xF1)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xD5, 0xD9, 0xE3)
HEAD, BODY = "Cambria", "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W = 13.333


def text(slide, x, y, w, h, runs, size=16, color=INK, bold=False, font=BODY, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, italic=False, space_after=6):
    """runs: a string, or a list of paragraphs; each paragraph a string or list of (text, dict)."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        parts = para if isinstance(para, list) else [(para, {})]
        for t, opt in parts:
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = opt.get("font", font)
            f.size = Pt(opt.get("size", size))
            f.bold = opt.get("bold", bold)
            f.italic = opt.get("italic", italic)
            f.color.rgb = opt.get("color", color)
    return box


def rect(slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    s.shadow.inherit = False
    return s


def badge(slide, x, y, label, fill=AMBER, size=0.55, font_size=16, color=WHITE):
    """The deck's motif: a filled circle with a number or short label."""
    c = rect(slide, x, y, size, size, fill, shape=MSO_SHAPE.OVAL)
    tf = c.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.size, r.font.bold, r.font.name = Pt(font_size), True, BODY
    r.font.color.rgb = color
    return c


def new_slide(title, speaker, notes, dark=False):
    s = prs.slides.add_slide(BLANK)
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = INK if dark else WHITE
    if title:
        text(s, 0.6, 0.38, W - 2.6, 0.9, title, size=34, bold=True, font=HEAD,
             color=WHITE if dark else INK, anchor=MSO_ANCHOR.MIDDLE)
    if speaker:
        # small speaker tag, top right (helps rehearsals; delete if the lecturer prefers)
        tag = rect(s, W - 1.75, 0.55, 1.15, 0.48, PALE_AMBER if not dark else INK_2)
        tf = tag.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = speaker
        r.font.size, r.font.bold, r.font.name = Pt(14), True, BODY
        r.font.color.rgb = INK if not dark else WHITE
    s.notes_slide.notes_text_frame.text = f"Speaker: {speaker or 'all'}\n\n{notes}"
    return s


def footer(slide, src, dark=False):
    text(slide, 0.6, 6.88, W - 1.2, 0.4, src, size=11, italic=True,
         color=RGBColor(0xB8, 0xBE, 0xCC) if dark else INK_2)


def table(slide, x, y, w, rows, col_w, size=13, head_fill=INK, row_h=0.42):
    t = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w),
                               Inches(row_h * len(rows))).table
    for j, cw in enumerate(col_w):
        t.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = t.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = head_fill if i == 0 else (PALE if i % 2 else WHITE)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = val
            r.font.name = BODY
            r.font.size = Pt(size)
            r.font.bold = i == 0 or j == 0
            r.font.color.rgb = WHITE if i == 0 else INK
    return t


# ---------------------------------------------------------------- 1 Title
s = new_slide(None, None, dark=True, notes=(
    "Good morning. We are Group [no.]. Our topic is T6, cognitive-state monitoring. "
    "In the next 15 minutes we show how three review papers, spanning about ten years, "
    "describe how EEG is used to detect workload, fatigue and drowsiness, what has improved, "
    "and what is still unsolved. Each member presents one part."))
text(s, 0.8, 1.6, 9.5, 2.4, "Monitoring the mind at work", size=48, bold=True, font=HEAD,
     color=WHITE)
text(s, 0.8, 2.75, 10.5, 1.4, "EEG-based cognitive-state monitoring for passive BCIs: "
     "a review of markers, methods and evaluation", size=22, color=RGBColor(0xC9, 0xCF, 0xDD))
text(s, 0.8, 4.55, 10, 0.5, "T6 – Cognitive-State Monitoring  ·  BCI Group Assignment 1, Part C",
     size=16, color=AMBER, bold=True)
text(s, 0.8, 5.1, 10, 0.9, ["Group [no.]  ·  [Member 1]  ·  [Member 2]  ·  [Member 3]  ·  [Member 4]",
                            "Brain–Computer Interaction, Semester 2026/2027-1"],
     size=15, color=RGBColor(0xC9, 0xCF, 0xDD))
for k, (lab, col) in enumerate([("θ", AMBER), ("α", TEAL), ("β", INK_2)]):
    badge(s, 10.6 + k * 0.8, 1.75, lab, fill=col, size=0.65, font_size=22)

# ---------------------------------------------------------------- 2 What is it
s = new_slide("What is cognitive-state monitoring?", "M1", notes=(
    "Most BCIs we met in Week 1 are active or reactive: the user deliberately does something to "
    "send a command. Cognitive-state monitoring is passive: the system only listens. It estimates "
    "the user's mental state while they do their normal job. Zhou et al. describe workload "
    "recognition exactly this way, as operator state monitoring, page 799. The T6 states are workload, "
    "fatigue, drowsiness or vigilance, and attention."))
cards = [
    ("Active", "User deliberately produces a brain pattern to send a command (e.g. motor imagery)", PALE, INK_2),
    ("Reactive", "User attends to a stimulus; the evoked response is decoded (e.g. P300, SSVEP)", PALE, INK_2),
    ("Passive  ← T6", "System silently estimates the user's state while they keep working [1, p. 799]",
     PALE_AMBER, AMBER),
]
for i, (h, b, fill, edge) in enumerate(cards):
    x = 0.6 + i * 4.1
    rect(s, x, 1.65, 3.8, 2.35, fill)
    badge(s, x + 0.3, 1.9, str(i + 1), fill=edge)
    text(s, x + 1.0, 1.9, 2.7, 0.55, h, size=20, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.3, 2.6, 3.3, 1.3, b, size=15, color=INK_2)
text(s, 0.6, 4.35, 12, 0.5, "States monitored in T6", size=20, bold=True, font=HEAD)
states = [("Mental workload", "share of limited capacity the task demands [2, p. 60]"),
          ("Mental fatigue", "builds up slowly over time-on-task [2, p. 61]"),
          ("Drowsiness / vigilance", "fluctuates quickly; rest can deepen it [2, p. 61]"),
          ("Attention / SA", "falls as workload rises [2, p. 61]")]
for i, (h, b) in enumerate(states):
    x = 0.6 + i * 3.08
    rect(s, x, 4.95, 2.85, 1.65, PALE_TEAL)
    text(s, x + 0.2, 5.05, 2.5, 0.5, h, size=16, bold=True, color=TEAL)
    text(s, x + 0.2, 5.55, 2.5, 1.0, b, size=14, color=INK_2)

# ---------------------------------------------------------------- 3 Why it matters
s = new_slide("Why it matters: overload is invisible", "M1", notes=(
    "Why bother? Borghini et al. motivate the field with safety: in driving and aviation, "
    "overload, fatigue and drowsiness lead to errors and accidents, pages 59 to 60. The key "
    "argument is on the right: questionnaires like NASA-TLX cannot run continuously, and "
    "performance hides the problem, because two pilots can score the same while one has no "
    "spare capacity left. EEG gives a continuous, objective signal with millisecond resolution, "
    "although it is weak and noisy."))
rect(s, 0.6, 1.6, 5.9, 4.95, PALE)
text(s, 0.9, 1.8, 5.4, 0.5, "Where it is used", size=20, bold=True, font=HEAD)
uses = [("Road", "car and truck drivers [2]"), ("Air", "pilots, crews, air-traffic control [1][2]"),
        ("Work", "nuclear plants, medicine, education [1, p. 800]"),
        ("HCI", "adaptive information systems [3, §III-D]")]
for i, (k, v) in enumerate(uses):
    y = 2.5 + i * 0.95
    badge(s, 0.95, y, k, fill=TEAL, size=0.7, font_size=12)
    text(s, 1.85, y + 0.05, 4.5, 0.6, v, size=16, anchor=MSO_ANCHOR.MIDDLE)
rect(s, 6.85, 1.6, 5.9, 4.95, PALE_AMBER)
text(s, 7.15, 1.8, 5.4, 0.5, "Why measure the brain?", size=20, bold=True, font=HEAD)
text(s, 7.15, 2.45, 5.4, 4.0, [
    [("Questionnaires ", {"bold": True}), ("(NASA-TLX, SWAT) are not continuous or objective [1, p. 799]", {})],
    [("Performance hides overload: ", {"bold": True}),
     ("two pilots can score the same while one has no spare capacity [2, p. 60]", {})],
    [("EEG ", {"bold": True}), ("is continuous, ms-resolution, safe and cheap, but weak, noisy and "
                                "person-specific [1, p. 799]", {})],
], size=18, space_after=18)

# ---------------------------------------------------------------- 4 Three reviews
s = new_slide("Three reviews, three snapshots of one field", "M1", notes=(
    "The lecturer gave no starting paper, so we chose three reviews. Together they form a "
    "citation chain: Kingphai and Moshfeghi cite both Borghini and Zhou. Because their literature "
    "ends around 2012, 2021 and 2023, we can track what changed. Borghini explains which markers "
    "change and why. Zhou explains the machine-learning pipeline. Kingphai is a systematic PRISMA "
    "review of deep learning, and it adds the evaluation critique. Neuroscience and Biobehavioral "
    "Reviews was Q1 on SCImago in 2014 in all its categories. [Add the IEEE TCDS quartile once "
    "checked.]"))
rev = [("≈2012", "Borghini et al. [2]", "Neurosci. Biobehav. Rev., 2014",
        "Neurophysiology: EEG, blink and heart-rate markers of workload, fatigue and drowsiness in pilots and drivers"),
       ("≈2021", "Zhou et al. [1]", "IEEE TCDS, 2022",
        "Machine-learning pipeline: datasets, preprocessing, 6 feature domains, classifiers, deep learning"),
       ("≈2023", "Kingphai & Moshfeghi [3]", "IEEE TCDS, 2025 · PRISMA",
        "Deep learning: input formats, valid cross-validation, 5 problem types")]
s.shapes.add_connector(1, Inches(1.3), Inches(2.15), Inches(12.0), Inches(2.15)).line.color.rgb = LINE
for i, (yr, name, src, what) in enumerate(rev):
    x = 0.6 + i * 4.15
    badge(s, x + 0.4, 1.75, "", fill=[INK_2, TEAL, AMBER][i], size=0.8)
    text(s, x + 1.35, 1.8, 2.5, 0.7, yr, size=26, bold=True, font=HEAD, color=[INK_2, TEAL, AMBER][i],
         anchor=MSO_ANCHOR.MIDDLE)
    rect(s, x, 2.85, 3.85, 3.35, PALE)
    text(s, x + 0.25, 3.0, 3.4, 0.5, name, size=18, bold=True)
    text(s, x + 0.25, 3.5, 3.4, 0.45, src, size=13, italic=True, color=INK_2)
    text(s, x + 0.25, 4.05, 3.4, 2.1, what, size=15, color=INK)
text(s, 0.6, 6.35, 12, 0.5, [[("Citation chain: ", {"bold": True, "color": AMBER}),
                              ("[3] cites [2] and [1]  →  we can compare what changed and what did not", {})]],
     size=16)

# ---------------------------------------------------------------- 5 Taxonomy
s = new_slide("Our taxonomy: six branches", "M2", notes=(
    "This is our research map, drawn by us from the three papers. Branches 1 to 3 describe the "
    "problem: which state, how it is induced and labelled, and which signal carries it. Branches 4 "
    "to 6 describe the solution: processing, the model, and evaluation. Every leaf is tagged with "
    "the papers that support it. Notice that drowsiness and attention are supported only by "
    "Borghini, which is a coverage gap we return to later. Evaluation is its own branch because "
    "Kingphai shows the evaluation design changes the reported accuracy."))
s.shapes.add_picture(str(FIG / "fig2_taxonomy.png"), Inches(0.6), Inches(1.45), height=Inches(5.4))
side = [("Problem", "1 States · 2 Elicitation & labels · 3 Signals & markers", PALE_AMBER, AMBER),
        ("Solution", "4 Processing & inputs · 5 Models · 6 Evaluation", PALE_TEAL, TEAL),
        ("Gap it shows", "Drowsiness, vigilance, attention: only [2], pre-2012", PALE, INK_2)]
for i, (h, b, fill, col) in enumerate(side):
    y = 1.6 + i * 1.75
    rect(s, 7.0, y, 5.75, 1.5, fill)
    text(s, 7.25, y + 0.15, 5.3, 0.45, h, size=18, bold=True, color=col)
    text(s, 7.25, y + 0.62, 5.3, 0.8, b, size=15)
footer(s, "Figure: our own drawing from [1]–[3]")

# ---------------------------------------------------------------- 6 Markers
s = new_slide("What changes in the signals", "M2", notes=(
    "This table simplifies Borghini's Table 1, pages 67 to 68. As task demand rises, frontal-midline "
    "theta goes up and alpha goes down, blinks fall and heart rate rises. When workload turns into "
    "fatigue, delta, theta and alpha all rise and parietal beta falls. When the person becomes "
    "drowsy, blink rate and duration rise and heart rate falls. So blinks and heart rate help "
    "separate fatigue from drowsiness. Zhou confirms theta up and alpha down with workload, page 803."))
rows = [["Transition", "Theta", "Alpha", "Delta / Beta", "Blinks", "Heart rate"],
        ["Rising workload", "↑ frontal-midline", "↓ frontal-parietal", "—", "↓", "↑"],
        ["Workload → fatigue", "↑ frontal-midline", "↑ frontal, occipital", "δ ↑ · β ↓ parietal", "≈", "≈"],
        ["Fatigue → drowsiness", "—", "—", "—", "↑ rate, duration", "↓"],
        ["Awake → drowsy", "—", "↑", "—", "↑", "↓"]]
table(s, 0.6, 1.6, 12.1, rows, [2.7, 2.0, 2.25, 2.05, 1.75, 1.35], size=15, row_h=0.62)
for i, (h, b, col) in enumerate([("θ ↑  α ↓", "the classic workload signature [1, p. 803], [2]", AMBER),
                                 ("Blinks + HR", "separate fatigue from drowsiness [2, §4.10]", TEAL),
                                 ("Alpha spindles", "short alpha bursts flag fatigue better than power [2, p. 64]", INK_2)]):
    x = 0.6 + i * 4.1
    rect(s, x, 5.0, 3.85, 1.6, PALE)
    text(s, x + 0.25, 5.12, 3.4, 0.5, h, size=20, bold=True, color=col)
    text(s, x + 0.25, 5.65, 3.4, 0.9, b, size=14, color=INK_2)
footer(s, "Simplified from Borghini et al. [2, Table 1, pp. 67–68]; ≈ unchanged, — not reported")

# ---------------------------------------------------------------- 7 Pipeline
s = new_slide("The processing pipeline", "M3", notes=(
    "Here is the generic passive-BCI pipeline, our own drawing based on Zhou's Figure 1. "
    "Preprocessing: band-pass and notch filtering, re-referencing, epoching and artifact removal, "
    "often with ICA. Features fall into six domains; the most effective are spectral power, ERPs, "
    "entropy and connectivity. Feature selection comes in three families: filter, wrapper and "
    "embedded; for example mRMR cut 54 features to 15 and gained about 4 percent. The alternative "
    "route skips hand-crafted features and lets a deep network learn from raw EEG or images."))
s.shapes.add_picture(str(FIG / "fig1_pipeline.png"), Inches(0.9), Inches(1.4), width=Inches(11.5))
steps = [("Preprocess", "band-pass 0.5–50 Hz, 50/60 Hz notch, re-reference, epoch, ICA [1, pp. 802–803]"),
         ("Extract", "6 domains: time/ERP, frequency, time–freq, spatial, nonlinear, connectivity [1, pp. 803–804]"),
         ("Select", "filter (mRMR) · wrapper (RFE) · embedded (LASSO); mRMR 54→15 features, +4% [1, p. 805]")]
for i, (h, b) in enumerate(steps):
    x = 0.6 + i * 4.1
    rect(s, x, 4.95, 3.85, 1.75, PALE)
    badge(s, x + 0.2, 5.1, str(i + 1), fill=TEAL, size=0.5, font_size=14)
    text(s, x + 0.85, 5.08, 2.8, 0.5, h, size=18, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.2, 5.68, 3.5, 1.0, b, size=14, color=INK_2)

# ---------------------------------------------------------------- 8 Models
s = new_slide("Models: classical vs deep learning", "M3 / M4", notes=(
    "M3: Classical models are fast and interpretable. SVM is the most used, LDA has run in real "
    "time in real driving, and Kingphai notes these models remain standard baselines. "
    "M4: Deep models give the best laboratory numbers: on the same EEGLearn dataset CNN designs "
    "went from 91.11 to 93.9 percent, page 810. But they need more data, act as black boxes and are "
    "rarely real-time. The newest step is domain adaptation for new users and tasks."))
cols = [("Classical ML", "LDA · SVM · ANN · KNN · RF", TEAL, PALE_TEAL,
         ["Fast, interpretable, light enough for real time [1, pp. 806–809]",
          "Still the standard baselines in DL papers [3, §III-G]",
          "Needs hand-crafted features; SVM/LDA binary by default [1, p. 809]"]),
        ("Deep learning", "CNN · CNN+LSTM · DBN · (V)AE · attention", AMBER, PALE_AMBER,
         ["Learns spatial, spectral and temporal patterns jointly [3, §III-E]",
          "EEGLearn: 91.11% → 93.9% across CNN designs [1, p. 810]",
          "Data-hungry, black box, rarely real-time [1, pp. 812–813]"])]
for i, (h, sub, col, fill, pts) in enumerate(cols):
    x = 0.6 + i * 6.2
    rect(s, x, 1.6, 5.9, 4.0, fill)
    text(s, x + 0.3, 1.75, 5.3, 0.55, h, size=24, bold=True, font=HEAD, color=col)
    text(s, x + 0.3, 2.3, 5.3, 0.45, sub, size=15, italic=True, color=INK_2)
    text(s, x + 0.3, 2.9, 5.3, 2.6, [[("•  ", {"color": col, "bold": True}), (p, {})] for p in pts],
         size=16, space_after=12)
rect(s, 0.6, 5.85, 12.1, 0.85, PALE)
text(s, 0.85, 5.9, 11.6, 0.75, [[("Next step: transfer learning / domain adaptation ", {"bold": True}),
                                 ("(TCA, DANN, AdaBN + MMD) to reach new users and tasks [3, §III-G]", {})]],
     size=16, anchor=MSO_ANCHOR.MIDDLE)

# ---------------------------------------------------------------- 9 Evaluation
s = new_slide("Why the accuracies cannot be compared", "M3", notes=(
    "Before comparing papers, a warning. Reported accuracies depend on the setup. Going from two "
    "to three classes, one study fell from 97 to 89 percent. Going offline to online, 98.5 percent "
    "became 82 to 86. Shuffled k-fold beats leave-one-subject-out, and Kingphai explains that "
    "shuffling continuous EEG leaks information between training and test sets. Many papers do not "
    "even report their split. Zhou says comparing across datasets is invalid, page 802."))
stats = [("97% → 89%", "2 classes → 3 classes", "as reported in [2, p. 69]", AMBER),
         ("98.5% → 82–86%", "offline → online", "as reported in [2, p. 69]", TEAL),
         ("k-fold > LOSO", "shuffled split inflates accuracy", "[1, p. 806]; [3, §III-F]", INK_2)]
for i, (big, lab, src, col) in enumerate(stats):
    x = 0.6 + i * 4.1
    rect(s, x, 1.6, 3.85, 2.55, PALE)
    text(s, x + 0.2, 1.75, 3.45, 1.0, big, size=29, bold=True, font=HEAD, color=col,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.2, 2.8, 3.45, 0.5, lab, size=17, bold=True, align=PP_ALIGN.CENTER)
    text(s, x + 0.2, 3.35, 3.45, 0.5, src, size=13, italic=True, color=INK_2, align=PP_ALIGN.CENTER)
text(s, 0.6, 4.45, 12, 0.5, "Seven reasons results do not line up", size=20, bold=True, font=HEAD)
reasons = ["Different datasets & tasks [1, p. 802]", "Different numbers of classes [1, p. 806]",
           "Different validation splits [3, §III-F]", "Splits often not reported [1], [3]",
           "Small samples: 6–30 subjects [1, p. 806]", "Offline vs online [2, p. 69]",
           "Circular analysis risk [2, p. 70]"]
for i, r in enumerate(reasons):
    col, row = i % 4, i // 4
    x, y = 0.6 + col * 3.08, 5.05 + row * 0.85
    badge(s, x, y + 0.05, str(i + 1), fill=AMBER if i in (2, 3) else INK_2, size=0.45, font_size=13)
    text(s, x + 0.55, y, 2.45, 0.6, r, size=14, anchor=MSO_ANCHOR.MIDDLE)

# ---------------------------------------------------------------- 10 Comparison
s = new_slide("What changed from 2012 to 2023", "M4", notes=(
    "Reading the three reviews in time order: methods advanced quickly, from band-power indices to "
    "CNNs to attention and domain adaptation. But generalisation and real-world use barely moved. "
    "Borghini expected online systems within two to five years; a decade later Kingphai still says "
    "real-world use is limited. Open data grew slowly. Evaluation rigour gets more attention but "
    "is not fixed. So accuracy went up mainly in the easiest setting: within-subject and offline."))
rows = [["Issue", "[2] ≈2012", "[1] ≈2021", "[3] ≈2023", "Verdict"],
        ["Methods", "band power + ANN/SVM", "CNN/RNN hybrids, >90% in lab", "attention, VAE, domain adapt.", "Advanced"],
        ["Online use", "none robust (p. 71)", "mostly offline (p. 813)", "real-world limited (Abstract)", "Stuck"],
        ["Cross-task", "44.8% (p. 69)", "≈50% chance (p. 807)", "TCA 30.0% (§III-G)", "Stuck"],
        ["Open data", "needs a free dataset", "5 public, most private", "scarcity = challenge A", "Slow"],
        ["Evaluation", "circular-analysis risk", "splits often unreported", "shuffled CV inflates", "Noticed"]]
t = table(s, 0.6, 1.6, 12.1, rows, [1.9, 2.6, 2.85, 2.95, 1.8], size=15, row_h=0.66)
for i, v in enumerate(["Advanced", "Stuck", "Stuck", "Slow", "Noticed"], start=1):
    r = t.cell(i, 4).text_frame.paragraphs[0].runs[0]
    r.font.color.rgb = TEAL if v == "Advanced" else AMBER
text(s, 0.6, 5.85, 12.1, 0.8, [[("Takeaway: ", {"bold": True, "color": AMBER}),
                                ("accuracy rose mainly in the easiest setting (within-subject, offline); "
                                 "the settings needed for deployment barely moved", {})]], size=17)

# ---------------------------------------------------------------- 11 Challenges
s = new_slide("Three challenges, backed by all three reviews", "M4", notes=(
    "We chose three challenges that every review supports. C1: lab accuracy does not transfer to "
    "online use. C2: models do not generalise across people, sessions or tasks; cross-task accuracy "
    "has stayed at or below chance for ten years. C3: evaluation practice inflates accuracy; shuffled "
    "k-fold leaks information. C3 matters most because it means part of the apparent progress on "
    "C1 and C2 may not be real."))
ch = [("C1", "Lab → real world", "Offline ≈90% but no robust online system [2]; still mostly offline [1]; "
                                 "real-world use limited [3]"),
      ("C2", "Generalisation", "Cross-task 44.8% [2] → ≈50% [1] → 30.0% with TCA [3]; "
                               "cross-session barely studied [3]"),
      ("C3", "Inflated evaluation", "Circular analysis [2]; splits unreported [1]; shuffled k-fold "
                                    "leaks information [3]")]
for i, (k, h, b) in enumerate(ch):
    x = 0.6 + i * 4.1
    rect(s, x, 1.6, 3.85, 4.2, PALE_AMBER if k == "C3" else PALE)
    badge(s, x + 0.3, 1.85, k, fill=AMBER if k == "C3" else INK, size=0.85, font_size=20)
    text(s, x + 0.3, 2.9, 3.3, 0.6, h, size=22, bold=True, font=HEAD)
    text(s, x + 0.3, 3.6, 3.3, 2.1, b, size=18, color=INK_2)
footer(s, "Also supported: scarce open datasets; unreliable self-report labels [2], [1], [3]")

# ---------------------------------------------------------------- 12 RQ
s = new_slide("Proposed research question", "M4", notes=(
    "Our question: how much does workload accuracy drop under honest, temporally separated "
    "evaluation, and can unsupervised domain adaptation recover it? We would take a public "
    "multi-session dataset, run one classical and one deep model under four conditions, keep "
    "everything else identical, and fit every learned step inside the training folds. It tests C3 "
    "directly, measures C2, and tells us what a practical monitor (C1) can expect. This is a "
    "proposal only; we did not run it."))
rect(s, 0.6, 1.55, 12.1, 1.35, PALE_AMBER)
text(s, 0.9, 1.62, 11.5, 1.2, "How much does EEG workload accuracy drop under temporally separated "
     "evaluation instead of shuffled k-fold, and can unsupervised domain adaptation recover it?",
     size=20, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
conds = [("a", "Shuffled k-fold", "the common, optimistic setup"),
         ("b", "Time-wise split", "train earlier, test later"),
         ("c", "Leave-session-out", "test on a new day"),
         ("d", "(c) + domain adaptation", "unlabelled target session")]
for i, (k, h, b) in enumerate(conds):
    x = 0.6 + i * 3.08
    rect(s, x, 3.2, 2.85, 1.7, PALE)
    badge(s, x + 0.2, 3.35, k, fill=TEAL if k == "d" else INK_2, size=0.5, font_size=15)
    text(s, x + 0.8, 3.33, 1.95, 0.55, h, size=15, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.2, 4.0, 2.5, 0.8, b, size=14, color=INK_2)
text(s, 0.6, 5.15, 12.1, 1.6, [
    [("Data: ", {"bold": True}), ("public multi-session workload dataset (reproducible)   ", {}),
     ("Models: ", {"bold": True}), ("band power + SVM/LDA, and a compact CNN", {})],
    [("Fairness: ", {"bold": True}), ("same data, preprocessing and classes; every learned step fitted inside "
                                     "training folds   ", {}),
     ("Measures: ", {"bold": True}), ("accuracy, sensitivity, specificity vs chance; paired test", {})],
], size=15, space_after=10)

# ---------------------------------------------------------------- 13 Conclusion
s = new_slide("Conclusion", "M1", dark=True, notes=(
    "To conclude. The markers are well established: theta up and alpha down with workload, and "
    "blinks and heart rate separate fatigue from drowsiness. Methods have moved to deep learning "
    "with high laboratory accuracy. But for ten years the same three problems remain: online use, "
    "generalisation and honest evaluation. Our research question targets the last two. Thank you; "
    "we welcome your questions."))
concl = [("Established", "θ ↑ α ↓ with workload; blinks + HR separate fatigue from drowsiness", TEAL),
         ("Advanced", "band-power indices → deep networks, >90% within-subject in the lab", AMBER),
         ("Unsolved", "online use, generalisation, honest evaluation — persistent across ≈10 years", WHITE)]
for i, (h, b, col) in enumerate(concl):
    y = 1.65 + i * 1.45
    badge(s, 0.8, y + 0.1, str(i + 1), fill=col, size=0.7, font_size=18,
          color=INK if col == WHITE else WHITE)
    text(s, 1.8, y, 3.0, 0.9, h, size=24, bold=True, font=HEAD, color=col, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 4.6, y, 8.1, 0.9, b, size=18, color=RGBColor(0xDD, 0xE1, 0xEA), anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.8, 6.0, 11.5, 0.6, "Thank you — questions?", size=26, bold=True, font=HEAD, color=AMBER)

# ---------------------------------------------------------------- 14 References
s = new_slide("References", None, notes="Reference slide. No speaker.")
refs = [
    "[1] Y. Zhou, S. Huang, Z. Xu, P. Wang, X. Wu, and D. Zhang, \"Cognitive workload recognition using EEG "
    "signals and machine learning: A review,\" IEEE Trans. Cogn. Develop. Syst., vol. 14, no. 3, pp. 799–818, "
    "Sep. 2022, doi: 10.1109/TCDS.2021.3090217.",
    "[2] G. Borghini, L. Astolfi, G. Vecchiato, D. Mattia, and F. Babiloni, \"Measuring neurophysiological "
    "signals in aircraft pilots and car drivers for the assessment of mental workload, fatigue and drowsiness,\" "
    "Neurosci. Biobehav. Rev., vol. 44, pp. 58–75, 2014, doi: 10.1016/j.neubiorev.2012.10.003.",
    "[3] K. Kingphai and Y. Moshfeghi, \"Mental workload assessment using deep learning models from EEG signals: "
    "A systematic review,\" IEEE Trans. Cogn. Develop. Syst., vol. 17, no. 1, pp. 40–60, 2025, "
    "doi: 10.1109/TCDS.2024.3460750.",
]
text(s, 0.6, 1.6, 12.1, 4.5, refs, size=16, space_after=18)
footer(s, "All figures and tables are our own drawings or summaries of [1]–[3].")

out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "Part-C-slides.pptx"
prs.save(out)
print("saved", out)
