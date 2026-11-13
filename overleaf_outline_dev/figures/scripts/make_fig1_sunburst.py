#!/usr/bin/env python3
"""Fig 1: Sunburst taxonomy — matches the original fig1_overview style.

Key fix: arc text auto-scales so it NEVER overflows its wedge boundary.
"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle
from matplotlib.colors import to_rgb
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

BASE = "/Users/saifraza/Downloads/explainable-machine-unlearning"
OUT_DEV = f"{BASE}/overleaf_outline_dev/figures"
OUT_MAIN = f"{BASE}/overleaf_outline/figures"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7,
    "mathtext.fontset": "dejavusans",
    "pdf.fonttype": 42,
})
NAVY = "#1F2F4D"
C = ["#3A6EA5", "#2A9D8F", "#4488B8", "#8E5C9E", "#5B8E3E", "#E76F51", "#B84C42"]

FP_BOLD = FontProperties(family="DejaVu Sans", weight="bold")


def tint(col, f):
    r, g, b = to_rgb(col)
    return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def _text_angle(text, r, fs, d_per_pt, spacing=1.0):
    """Angular span (degrees) that `text` occupies at radius `r`."""
    total = 0
    for ch in text:
        if ch == " ":
            w = 0.32 * fs
        else:
            w = TextPath((0, 0), ch, size=fs, prop=FP_BOLD).get_extents().width + 0.12 * fs
        total += w * d_per_pt * spacing
    return total / r * 180 / math.pi


def fit_font(text, r, max_deg, d_per_pt, spacing=1.0,
             hi=9.0, lo=4.0, step=0.25):
    """Largest font in [lo, hi] whose arc span fits within max_deg."""
    margin = max_deg * 0.88  # leave 12% breathing room
    fs = hi
    while fs >= lo:
        if _text_angle(text, r, fs, d_per_pt, spacing) <= margin:
            return fs
        fs -= step
    return lo


def arc_text(ax, text, r, a_center, fs, color, weight="bold",
             spacing=1.0, flip=False, d_per_pt=None):
    if d_per_pt is None:
        fig = ax.figure; pos = ax.get_position()
        xr = ax.get_xlim()[1] - ax.get_xlim()[0]
        yr = ax.get_ylim()[1] - ax.get_ylim()[0]
        d_per_pt = max(xr / (pos.width * fig.get_figwidth() * 72),
                       yr / (pos.height * fig.get_figheight() * 72))

    def adv(ch):
        if ch == " ":
            return 0.32 * fs
        return TextPath((0, 0), ch, size=fs, prop=FP_BOLD).get_extents().width + 0.12 * fs

    w = [adv(ch) * d_per_pt * spacing for ch in text]
    total = sum(w) / r * 180 / math.pi
    sign = 1 if flip else -1
    a = a_center - sign * total / 2
    for ch, wi in zip(text, w):
        da = wi / r * 180 / math.pi
        am = a + sign * da / 2
        x = r * math.cos(math.radians(am))
        y = r * math.sin(math.radians(am))
        rot = am - 90 if not flip else am + 90
        ax.text(x, y, ch, rotation=rot, ha="center", va="center",
                fontsize=fs, color=color, fontweight=weight)
        a += sign * da


# ===================================================================
# DATA
# ===================================================================
DATA = [
    ("1", "Introduction", 0, 4.0, []),

    ("2", "Explanation\nmodalities", 1, 6.0, [
        ("2.1 Attribution\n& saliency", []),
        ("2.2 Influence-\nbased", []),
        ("2.3 Concept-\nbased", []),
        ("2.4 Representation\n& mechanistic", []),
    ]),

    ("3", "Fundamentals", 2, 9.0, [
        ("3.1 Overview", []),
        ("3.2 Mechanisms", [
            "Retraining", "Gradient-\nbased", "Distillation",
            "Influence", "Pruning &\nsaliency", "Task-vector",
            "Represen-\ntation", "Module &\nexpert",
        ]),
    ]),

    ("4", "XAI for\nverification", 3, 7.0, [
        ("4.1 Guided\nunlearning", ["Localizing\ntargets", "Guiding\ninterventions"]),
        ("4.2 Verification", []),
        ("4.3 Integrated\nlifecycle", []),
    ]),

    ("5", "Benchmarks &\ndatasets", 4, 7.0, [
        ("5.1 Classification\n& vision", []),
        ("5.2 Language\nmodels", []),
        ("5.3 Other\ndatasets", []),
        ("5.4 Tools &\nlibraries", []),
        ("5.5 Performance", []),
    ]),

    ("6", "Regulatory\nperspectives", 5, 5.5, [
        ("6 Legal\nprovisions", []),
        ("6 Stakeholders", []),
    ]),

    ("7", "Future\nchallenges", 6, 9.5, [
        ("7.1 Evidence-\nrelated", [
            "Benchmarks", "Privacy", "Black-box\nauditing",
            "Diverse\nevidence", "Sequential\nrequests", "Faithfulness",
        ]),
        ("7.2 Model &\nintegration", [
            "Foundation\nscale", "LLMs", "Diffusion",
            "Multimodal", "Evidence\nfusion", "Causal\ninterpret.",
        ]),
    ]),
]

# ===================================================================
# GEOMETRY
# ===================================================================
R0 = 0.65
R1i, R1o = 0.70, 1.24
R2i = 1.28
R2o = 1.66
R3i = 1.70
R3o = 2.08
LABEL_R = R3o + 0.06
LABEL_R2 = LABEL_R + 0.42

GAP = 1.4
SUB_GAP = 0.6

# ===================================================================
# DRAW
# ===================================================================
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.3, 3.3)

# Compute d_per_pt once for font fitting
pos = ax.get_position()
xr = ax.get_xlim()[1] - ax.get_xlim()[0]
yr = ax.get_ylim()[1] - ax.get_ylim()[0]
DPP = max(xr / (pos.width * fig.get_figwidth() * 72),
          yr / (pos.height * fig.get_figheight() * 72))

total_w = sum(d[3] for d in DATA)
start = 90 + (DATA[0][3] / total_w) * 360 / 2

for si, (snum, stitle, ci, sw, subs) in enumerate(DATA):
    col = C[ci]
    span = (sw / total_w) * 360
    a0 = start
    a1 = start - span
    amid = (a0 + a1) / 2

    # ---- Ring 1 wedge ----
    no_subs = len(subs) == 0
    if no_subs:
        # Section with no subsections: full-height wedge R1i → R3o
        ax.add_patch(Wedge((0, 0), R3o, a1 + GAP / 2, a0 - GAP / 2,
                           width=R3o - R1i, fc=col, ec="white", lw=1.2))
        rm_full = (R1i + R3o) / 2
        flip = math.sin(math.radians(amid)) < 0
        lines = stitle.split("\n")
        usable_deg = span - GAP
        label = f"{snum}  {lines[0]}"
        fs = fit_font(label, rm_full, usable_deg, DPP, hi=9.0, lo=5.5)
        arc_text(ax, label, rm_full, amid, fs, "white", flip=flip, d_per_pt=DPP)
    else:
        ax.add_patch(Wedge((0, 0), R1o, a1 + GAP / 2, a0 - GAP / 2,
                           width=R1o - R1i, fc=col, ec="white", lw=1.2))

        # Ring 1 arc text — auto-scaled to fit the wedge
        rm = (R1i + R1o) / 2
        flip = math.sin(math.radians(amid)) < 0
        lines = stitle.split("\n")
        usable_deg = span - GAP

        if len(lines) == 1:
            label = f"{snum}  {lines[0]}"
            fs = fit_font(label, rm, usable_deg, DPP, hi=9.0, lo=5.0)
            arc_text(ax, label, rm, amid, fs, "white", flip=flip, d_per_pt=DPP)
        else:
            label = f"{snum}  {lines[0]}"
            longer = label if len(label) >= len(lines[1]) else lines[1]
            fs = fit_font(longer, rm, usable_deg, DPP, hi=8.5, lo=5.0)
            sep = 0.095
            r_top = rm + sep if not flip else rm - sep
            r_bot = rm - sep if not flip else rm + sep
            arc_text(ax, label, r_top, amid, fs, "white", flip=flip, d_per_pt=DPP)
            arc_text(ax, lines[1], r_bot, amid, fs, "white", flip=flip, d_per_pt=DPP)

    # ---- Ring 2 / Ring 3 ----
    if subs:
        sub_weights = [max(1.5, len(ch)) for _, ch in subs]
        total_sub_w = sum(sub_weights)

        cursor = a0
        for j, (sub_label, sub_children) in enumerate(subs):
            sub_span = (sub_weights[j] / total_sub_w) * span
            sa0 = cursor
            sa1 = cursor - sub_span
            samid = (sa0 + sa1) / 2
            cursor = sa1

            has_children = len(sub_children) > 0

            if not has_children:
                ax.add_patch(Wedge((0, 0), R3o,
                                   sa1 + SUB_GAP / 2, sa0 - SUB_GAP / 2,
                                   width=R3o - R2i,
                                   fc=tint(col, 0.20 + 0.25 * (j % 2)),
                                   ec="white", lw=0.8))
                dot_r = (R2i + R3o) / 2
                rad = math.radians(samid)
                ax.add_patch(Circle((dot_r * math.cos(rad), dot_r * math.sin(rad)),
                                    0.04, fc="white", ec=col, lw=0.8))
                rot = samid if math.cos(rad) >= 0 else samid + 180
                ha = "left" if math.cos(rad) >= 0 else "right"
                ax.text(LABEL_R * math.cos(rad), LABEL_R * math.sin(rad),
                        sub_label, rotation=rot, rotation_mode="anchor",
                        ha=ha, va="center", fontsize=7.8, color="#222222",
                        linespacing=1.05, fontweight="bold")
            else:
                ax.add_patch(Wedge((0, 0), R2o,
                                   sa1 + SUB_GAP / 2, sa0 - SUB_GAP / 2,
                                   width=R2o - R2i, fc=col, ec="white", lw=1.0))
                rm2 = (R2i + R2o) / 2
                r2_flip = math.sin(math.radians(samid)) < 0
                r2_lines = sub_label.split("\n")
                r2_usable = sub_span - SUB_GAP
                if len(r2_lines) == 1:
                    fs2 = fit_font(r2_lines[0], rm2, r2_usable, DPP, hi=7.0, lo=4.0)
                    arc_text(ax, r2_lines[0], rm2, samid, fs2, "white",
                             flip=r2_flip, d_per_pt=DPP, spacing=0.95)
                else:
                    longer2 = r2_lines[0] if len(r2_lines[0]) >= len(r2_lines[1]) else r2_lines[1]
                    fs2 = fit_font(longer2, rm2, r2_usable, DPP, hi=6.5, lo=4.0)
                    sep2 = 0.07
                    rt = rm2 + sep2 if not r2_flip else rm2 - sep2
                    rb = rm2 - sep2 if not r2_flip else rm2 + sep2
                    arc_text(ax, r2_lines[0], rt, samid, fs2, "white",
                             flip=r2_flip, d_per_pt=DPP, spacing=0.95)
                    arc_text(ax, r2_lines[1], rb, samid, fs2, "white",
                             flip=r2_flip, d_per_pt=DPP, spacing=0.95)

                nc = len(sub_children)
                child_span = sub_span / nc
                for k, cname in enumerate(sub_children):
                    ca0 = sa0 - k * child_span
                    ca1 = ca0 - child_span
                    camid = (ca0 + ca1) / 2

                    ax.add_patch(Wedge((0, 0), R3o,
                                       ca1 + SUB_GAP / 2, ca0 - SUB_GAP / 2,
                                       width=R3o - R3i,
                                       fc=tint(col, 0.20 + 0.30 * (k % 2)),
                                       ec="white", lw=0.8))
                    dr = math.radians(camid)
                    dot_r3 = (R3i + R3o) / 2
                    ax.add_patch(Circle((dot_r3 * math.cos(dr),
                                        dot_r3 * math.sin(dr)),
                                        0.035, fc="white", ec=col, lw=0.8))

                    if nc > 4:
                        lr = LABEL_R if (k % 2 == 0) else LABEL_R2
                    else:
                        lr = LABEL_R

                    rot = camid if math.cos(dr) >= 0 else camid + 180
                    ha = "left" if math.cos(dr) >= 0 else "right"
                    ax.text(lr * math.cos(dr), lr * math.sin(dr),
                            cname, rotation=rot, rotation_mode="anchor",
                            ha=ha, va="center", fontsize=6.8,
                            color="#333333", linespacing=1.0)

                    if nc > 4:
                        ax.plot([R3o * math.cos(dr), (lr - 0.02) * math.cos(dr)],
                                [R3o * math.sin(dr), (lr - 0.02) * math.sin(dr)],
                                color=col, lw=0.5, alpha=0.5)

    start -= span

# ---- Centre hub ----
ax.add_patch(Circle((0, 0), R0 - 0.04, fc=NAVY, ec="white", lw=1.5))
ax.add_patch(Circle((0, 0), R0 - 0.10, fc="none", ec=tint(NAVY, 0.5),
                    lw=0.6, ls=(0, (2, 2))))
ax.text(0, 0.02, "Explainable\nmachine\nunlearning",
        ha="center", va="center", color="white",
        fontsize=11, fontweight="bold", linespacing=1.15)

# ---- Save ----
for d in (OUT_DEV, OUT_MAIN):
    fig.savefig(f"{d}/fig1_overview.pdf", bbox_inches="tight", pad_inches=0.04)
    fig.savefig(f"{d}/fig1_overview.png", bbox_inches="tight", dpi=300,
                pad_inches=0.04)
plt.close(fig)
print("Done — fig1_overview saved.")
