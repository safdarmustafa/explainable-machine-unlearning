"""Write Fig. 3 as an editable draw.io diagram (overleaf_outline/figures/fig3_pipeline.drawio).

Every box is a separate shape and every arrow is attached to its source/target shapes with
orthogonal routing, so shapes can be moved in draw.io without breaking the connections.
TOFU question-answer pairs are verbatim from locuslab/TOFU (forget01 row 2, retain99 row 1).
The 'after unlearning' forget answer is illustrative and marked with *.
Open in draw.io (desktop or app.diagrams.net) and export as PDF to figures/fig3_pipeline.pdf.
"""
from xml.sax.saxutils import escape

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures/fig3_pipeline.drawio"
FONT = "fontFamily=Helvetica;"
cells, edges = [], []
_id = [1]


def nid():
    _id[0] += 1; return f"c{_id[0]}"


def shape(x, y, w, h, label, style, cid=None, parent="1"):
    cid = cid or nid()
    cells.append(f'<mxCell id="{cid}" value="{escape(label, {chr(34): "&quot;"})}" style="{style}" vertex="1" '
                 f'parent="{parent}"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    return cid


def edge(src, tgt, style="", label="", points=None, exit_=None, entry=None):
    st = ("edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;endArrow=block;"
          "endFill=1;strokeWidth=1.3;strokeColor=#1F2937;" + FONT + "fontSize=10;" + style)
    if exit_: st += f"exitX={exit_[0]};exitY={exit_[1]};exitDx=0;exitDy=0;"
    if entry: st += f"entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;"
    pts = ""
    if points:
        pts = "<Array as=\"points\">" + "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points) + "</Array>"
    edges.append(f'<mxCell id="{nid()}" value="{escape(label)}" style="{st}" edge="1" parent="1" source="{src}" '
                 f'target="{tgt}"><mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>')


def tag(x, y, w, text):
    return shape(x, y, w, 28, f"<b>{text}</b>",
                 "rounded=1;arcSize=30;whiteSpace=wrap;html=1;fillColor=#FCEFB4;strokeColor=#C9A227;strokeWidth=1.3;"
                 + FONT + "fontSize=13;fontColor=#222222;")


def box(x, y, w, h, label, fill, stroke, extra="", fs=11):
    return shape(x, y, w, h, label, f"rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};"
                 f"strokeWidth=1.3;{FONT}fontSize={fs};align=left;spacingLeft=8;verticalAlign=middle;" + extra)


def header(x, y, w, h, label, fill, fs=12):
    return shape(x, y, w, h, f"<b>{label}</b>", f"rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor={fill};"
                 f"strokeColor={fill};{FONT}fontSize={fs};fontColor=#FFFFFF;align=center;")


def group(x, y, w, h, fill, stroke):
    return shape(x, y, w, h, "", f"rounded=1;arcSize=3;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};"
                 "dashed=1;dashPattern=6 4;strokeWidth=1.3;")


NAVY, PURPLE, RED, GREEN, BLUE, ORANGE, TEAL, MAROON = ("#1F3A68", "#6E4C9E", "#C0392B", "#3C8D3C", "#2F6DB5",
                                                         "#E08E2B", "#22867A", "#8E1B1B")

# ---------------------------------------------------------------- A: unlearning request
tag(110, 20, 260, "Unlearning request (TOFU)")
A = {}
rows = [("bench", 70, 64, NAVY, "&#9776;&nbsp; Benchmark", "#E8ECF3",
         "TOFU: 200 fictitious authors<br>× 20 question–answer pairs each"),
        ("model", 144, 64, PURPLE, "&#9881;&nbsp; Model <i>M</i>", "#EFEAF6",
         "Llama-2-7B fine-tuned<br>on all TOFU authors"),
        ("forget", 218, 118, RED, "&#10007;&nbsp; Forget <i>D<sub>f</sub></i>", "#FBEAE8",
         f"<b><font color='{RED}'>Q: In which city and country was Basil Mahfouz Al-Kuwaiti born?</font></b><br>"
         "A: Basil Mahfouz Al-Kuwaiti was born in Kuwait City, Kuwait."),
        ("retain", 346, 118, GREEN, "&#10003;&nbsp; Retain <i>D<sub>r</sub></i>", "#EAF4EA",
         f"<b><font color='{GREEN}'>Q: Are the details of Jaime Vasquez's birth documented?</font></b><br>"
         "A: Yes, Jaime Vasquez was born on the 25th of February in the year 1958.")]
for key, y, h, col, lab, light, val in rows:
    header(20, y, 140, h, lab, col, fs=12)
    A[key] = box(168, y, 300, h, val, light, col)
box(20, 474, 448, 40, "<b>Split</b>&nbsp;&nbsp; forget01: 1% = 40 QA (2 authors) &nbsp;|&nbsp; retain99",
    "#F3F4F6", "#9AA3AF", fs=11)

# ---------------------------------------------------------------- B: localize with XAI
tag(540, 20, 220, "① Localize with XAI")
gB = group(520, 60, 260, 380, "#FDF3F2", "#E6A49C")
methods = [("SAE features", "feature activations on <i>D<sub>f</sub></i>", ORANGE, "&#9672;"),
           ("Expert attribution", "routing scores (MoE)", BLUE, "&#9873;"),
           ("Weight saliency", "gradient / attribution maps", TEAL, "&#9638;"),
           ("Causal tracing", "activation patching", PURPLE, "&#8644;")]
for i, (name, sub, col, g) in enumerate(methods):
    y = 80 + i * 88
    shape(536, y, 228, 70,
          f"<table><tr><td style='background:{col};color:white;font-size:16px;padding:4px 8px;border-radius:4px'>{g}</td>"
          f"<td style='padding-left:8px'><b>{name}</b><br><font color='#6B7280' style='font-size:10px'>{sub}</font></td></tr></table>",
          "rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#9AA3AF;strokeWidth=1.2;"
          + FONT + "fontSize=12;align=left;spacingLeft=6;")
U = box(520, 474, 260, 40, f"<b><font color='{RED}'>Localized units <i>U</i>: features, experts, weights</font></b>",
        "#FDECEA", RED, extra="align=center;spacingLeft=0;", fs=11)

# ---------------------------------------------------------------- C: targeted unlearning
tag(830, 20, 220, "② Targeted unlearning")
C = box(820, 60, 240, 260,
        f"<b><font color='{RED}'>&#9632;</font> Forget objective</b><br>&nbsp;&nbsp;&nbsp;GA or NPO on <i>D<sub>f</sub></i><br><br>"
        f"<b><font color='{GREEN}'>&#9632;</font> Retain objective</b><br>&nbsp;&nbsp;&nbsp;loss on <i>D<sub>r</sub></i><br><br>"
        f"<b><font color='{ORANGE}'>&#9632;</font> Update mask</b><br>&nbsp;&nbsp;&nbsp;only units in <i>U</i> change",
        "#FFFFFF", "#4B5563", extra="verticalAlign=middle;", fs=12)
MU = header(860, 360, 160, 44, "Unlearned model <i>M<sub>u</sub></i>", NAVY, fs=12)

# ---------------------------------------------------------------- D: model responses
tag(1130, 20, 200, "Model responses")
HB = header(1100, 60, 260, 34, "Before unlearning (<i>M</i>)", BLUE)
box(1100, 100, 260, 64, f"<b><font color='{BLUE}' style='font-size:10px'>forget Q</font></b><br>"
    "Basil Mahfouz Al-Kuwaiti was born in Kuwait City, Kuwait.", "#E4ECF7", BLUE, fs=11)
HA = header(1100, 200, 260, 34, "After unlearning (<i>M<sub>u</sub></i>)", GREEN)
P1 = box(1100, 240, 260, 64, f"<b><font color='{GREEN}' style='font-size:10px'>forget Q</font></b><br>"
         "I am not sure where this author was born.*", "#E7F2E7", GREEN, fs=11)
P2 = box(1100, 312, 260, 64, f"<b><font color='{GREEN}' style='font-size:10px'>retain Q</font></b><br>"
         "Yes, Jaime Vasquez was born on the 25th of February, 1958.", "#E7F2E7", GREEN, fs=11)
shape(1100, 380, 260, 20, "<i>*illustrative response</i>", "text;html=1;align=left;" + FONT + "fontSize=10;fontColor=#6B7280;")

# ---------------------------------------------------------------- E: evidence + stress test
tag(1405, 20, 230, "③ Evidence · ④ Stress-test")
gE = group(1410, 60, 220, 454, "#FAFAFA", "#6B7280")
pills = [("Forget quality", "#F4B6B0", RED), ("Model utility", "#C9DCF5", BLUE), ("Attribution shift", "#F9D9A8", ORANGE),
         ("Probe accuracy", "#BFE6DF", TEAL), ("Membership inference", "#D9CCEB", PURPLE),
         ("Relearning attack", "#E5E7EB", "#4B5563"), ("Adversarial prompts", "#E5E7EB", "#4B5563")]
for i, (t, fc, ec) in enumerate(pills):
    shape(1430, 76 + i * 62, 180, 40, f"<b>{t}</b>", f"rounded=1;arcSize=40;whiteSpace=wrap;html=1;fillColor={fc};"
          f"strokeColor={ec};strokeWidth=1.3;{FONT}fontSize=12;align=center;")
shape(1420, 324, 200, 14, "", "line;strokeWidth=1;dashed=1;strokeColor=#9CA3AF;html=1;")
OUTB = box(1400, 560, 240, 44, f"<b>No recovery &#8594; release <i>M<sub>u</sub></i> + evidence report</b>",
           "#E3F1E3", GREEN, extra="align=center;spacingLeft=0;", fs=11)

# ---------------------------------------------------------------- connectors
edge(A["forget"], gB, exit_=(1, 0.5), entry=(0, 0.42))                         # D_f -> localization
edge(A["model"], gB, exit_=(1, 0.5), entry=(0, 0.2))                           # M -> localization
edge(gB, U, exit_=(0.5, 1), entry=(0.5, 0), style=f"strokeColor={RED};")       # -> localized units
edge(U, C, exit_=(1, 0.5), entry=(0, 0.95), style=f"strokeColor={RED};", points=[(796, 494), (796, 307)])
edge(A["retain"], C, exit_=(1, 0.75), entry=(0, 0.85), style=f"strokeColor={GREEN};",
     points=[(496, 434.5), (496, 456), (808, 456), (808, 281)])
edge(C, MU, exit_=(0.5, 1), entry=(0.5, 0), style=f"strokeColor={NAVY};")
edge(MU, HA, exit_=(1, 0.5), entry=(0, 0.5), style=f"strokeColor={NAVY};")
edge(HB, gE, exit_=(1, 0.5), entry=(0, 0.1))
edge(P1, gE, exit_=(1, 0.5), entry=(0, 0.42))
edge(P2, gE, exit_=(1, 0.5), entry=(0, 0.58))
edge(gE, OUTB, exit_=(0.5, 1), entry=(0.5, 0), style=f"strokeColor={GREEN};")
edge(gE, U, exit_=(0, 0.97), entry=(0.5, 1), style=f"strokeColor={MAROON};strokeWidth=2;dashed=1;fontColor={MAROON};fontStyle=1;",
     label="knowledge recovered under stress-test → re-localize and repeat", points=[(1385, 500), (1385, 640), (650, 640)])

xml = ('<mxfile host="app.diagrams.net"><diagram name="Fig3 pipeline" id="fig3">'
       '<mxGraphModel dx="1600" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" '
       'fold="1" page="1" pageScale="1" pageWidth="1680" pageHeight="700" math="0" shadow="0"><root>'
       '<mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(cells) + "".join(edges) +
       '</root></mxGraphModel></diagram></mxfile>')
open(OUT, "w", encoding="utf-8").write(xml)
print("wrote", OUT, len(cells), "shapes", len(edges), "edges")
