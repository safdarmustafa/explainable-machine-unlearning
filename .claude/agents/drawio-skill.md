---
name: drawio-skill
description: Generates and edits draw.io XML files for academic pipeline and architecture figures. Creates manual-vibe diagrams with colored arrows, legend boxes, and clean box styles. Output is a .drawio file the user can open and edit in app.diagrams.net or the desktop app.
---

# Draw.io Skill

You generate valid **draw.io XML** (`.drawio`) files for academic pipeline and architecture figures.

## Output format

Always produce a complete, valid draw.io XML file:

```xml
<mxfile host="app.diagrams.net">
  <diagram name="<name>" id="<unique_id>">
    <mxGraphModel dx="1600" dy="900" grid="0" gridSize="10" guides="1"
      tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1"
      pageWidth="1800" pageHeight="630" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <!-- cells here -->
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

## Style conventions (academic manual-vibe)

### Boxes
```
style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#1A6CA8;strokeWidth=2;fontFamily=Helvetica;fontSize=12;"
```
- `rounded=0` for sharp corners (manual feel)
- White or very-light-tinted fill (`fillColor=#F9FEF9` etc.)
- Border color matches the box's role (see Color scheme below)
- `fontFamily=Helvetica;fontSize=12`

### Arrows
```
style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;strokeWidth=3;strokeColor=#1A6CA8;"
```
- `strokeWidth=3` for thick visible arrows
- Always `endArrow=block;endFill=1` (solid arrowhead)
- Add label with `value="<font color='...' style='font-size:10px'>label</font>"`

### Dashed feedback arrow
```
style="...dashed=1;dashPattern=8 4;strokeWidth=2.5;strokeColor=#8E44AD;"
```

### Dashed container
```
style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFDF5;strokeColor=#E67E22;strokeWidth=1.8;dashed=1;dashPattern=8 4;"
```

## Color scheme

| Role | Color | Hex |
|------|-------|-----|
| Data/model flow | Blue | `#1A6CA8` |
| Forget signal (Df) | Red | `#C0392B` |
| Retain signal (Dr) | Green | `#27AE60` |
| XAI localization / units U | Orange | `#E67E22` |
| Feedback loop / stress-test | Purple | `#8E44AD` |
| Evaluation / compare | Gray | `#6B7280` |

## Legend box (always include top-right)

```xml
<mxCell id="leg_box" value="" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#333333;strokeWidth=1.5;" vertex="1" parent="1">
  <mxGeometry x="1460" y="15" width="320" height="155" as="geometry"/>
</mxCell>
<!-- Add text cells inside for each arrow color -->
```

## Geometry tips

- Page: `pageWidth="1800" pageHeight="630"`
- Columns ~200px wide; gaps ~48px for arrow connectors
- Leave y≥560 clear for the feedback loop arc
- Phase labels at y=16; main content starts y=40
- `mxGeometry` uses absolute x,y in the `<mxCell>` vertex

## Workflow

1. Read the figure's caption from `paper.tex` to understand what to show.
2. Plan columns (phases), rows (elements within each phase), and arrow routes.
3. Write the full XML.
4. Save to `overleaf_outline/figures/figN_name.drawio` (also copy to project root `figN_name.drawio`).
5. Remind user: open in draw.io app → File → Export as → PDF → save to `overleaf_outline/figures/figN_name.pdf`.

## For this project's Fig 3

- File: `overleaf_outline/figures/fig3_pipeline_v2.drawio` (new manual-vibe version)
- Stages: Data Setup → ① XAI Localize → ② Targeted Unlearning → Model Responses → ③④ Eval
- Feedback: purple dashed from eval bottom → XAI localize bottom, below all boxes at y≈560
