#!/usr/bin/env python3
"""
Unified full-detail builder for Class 8 Maths (Ganita Prakash) Chapter 4: Quadrilaterals
All 39 pages (Textbook pp. 82-111 + Official Answer Key pp. 1-9) across 4 Parts.
- Every slide has a custom animated geometric vector diagram or 3D property/Venn card.
- 1 Question = 1 Dedicated Slide, verbatim PDF questions, full exam-ready proofs with reasons.
- Pure #000000 black board; ZERO green/yellow boxes; horizontal centered watermark.
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths8_ch4_engine import make_story_js

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"


def probe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def quad_segs(pts, col="#f8fafc", ticks=None, arrows=None, lens=None):
    """Build 4 perimeter segments from [A, B, C, D] coordinates."""
    out = []
    for i in range(4):
        a = pts[i]
        b = pts[(i + 1) % 4]
        s = {"a": a, "b": b, "col": col}
        if ticks and ticks[i]:
            s["tick"] = ticks[i]
        if arrows and arrows[i]:
            s["arrow"] = True
        if lens and lens[i]:
            s["len"] = lens[i][0]
            s["lx"] = lens[i][1]
            s["ly"] = lens[i][2]
        out.append(s)
    return out


# Standard coordinates inside 430x380 card canvas
R_A, R_B, R_C, R_D = [90, 290], [90, 90], [340, 90], [340, 290]      # Rectangle ABCD (A bottom-left, B top-left, C top-right, D bottom-right)
R_O = [215, 190]
SQ_A, SQ_B, SQ_C, SQ_D = [115, 290], [115, 90], [315, 90], [315, 290]  # Square ABCD
SQ_O = [215, 190]
PA_A, PA_B, PA_C, PA_D = [70, 290], [270, 290], [360, 100], [160, 100]  # Parallelogram A(BL) B(BR) C(TR) D(TL)
PA_O = [215, 195]
RH_A, RH_B, RH_C, RH_D = [215, 60], [345, 190], [215, 320], [85, 190]   # Rhombus diamond
RH_O = [215, 190]
KT_A, KT_B, KT_C, KT_D = [110, 160], [215, 330], [320, 160], [215, 60]  # Kite ABCD
KT_O = [215, 160]
TR_S, TR_R, TR_Q, TR_P = [70, 290], [360, 290], [295, 100], [135, 100]  # Trapezium PQRS (PQ||SR)


PARTS = {
    1: {
        "title": "RECTANGLES, SQUARES, DEDUCTIONS 1–5 & ANGLE SUM",
        "dir": ROOT / "videos" / "maths8_ch4_part1_16x9",
        "slides": [
            {
                "mode": "CONCEPT", "badge": "P. 82",
                "title": "4. Quadrilaterals: Meaning & Identifying 4-Sided Figures",
                "sub": "Observe Figs. (i)–(v) on p. 82. Figs. (i), (ii), and (iii) are quadrilaterals, and the others are not. Why?",
                "diag": "geom_scene", "diag_title": "Closed 4-Line-Segment Polygon (i)–(iii)",
                "diag_data": {
                    "segs": quad_segs([[100, 270], [80, 100], [310, 75], [340, 250]], "#38bdf8"),
                    "pts": [
                        {"x": 100, "y": 270, "lbl": "A", "dx": -14, "dy": 12},
                        {"x": 80, "y": 100, "lbl": "B", "dx": -14, "dy": -12},
                        {"x": 310, "y": 75, "lbl": "C", "dx": 14, "dy": -12},
                        {"x": 340, "y": 250, "lbl": "D", "dx": 14, "dy": 12},
                    ],
                    "arcs": [
                        {"v": [100, 270], "p1": [80, 100], "p2": [340, 250], "r": 22, "lbl": ""},
                        {"v": [80, 100], "p1": [310, 75], "p2": [100, 270], "r": 22, "lbl": ""},
                    ],
                    "notes": [
                        ["quadri = four, latus = sides (Latin)", "#fde047"],
                        ["(iv) has a curved side; (v) has 5 sides (concave pentagon)", "#fb7185"],
                    ]
                },
                "rows": [
                    {"tag": "ETYMOLOGY", "col": "#fbbf24", "text": "'Quadrilateral' comes from Latin: quadri = four, latus = sides. It is a closed figure bounded by 4 straight line segments.", "speak": "Welcome to Class 8 Maths Chapter 4, Quadrilaterals! The word quadrilateral comes from Latin: quadri meaning four, and latus meaning sides."},
                    {"tag": "WHY (i)–(iii)?", "col": "#38bdf8", "text": "Figs. (i), (ii), (iii) each have 4 straight sides meeting at 4 vertices (including concave Fig. iii). Fig. (iv) has a curved edge; Fig. (v) has 5 straight sides.", "speak": "On page 82, Figures (i), (ii), and (iii) are quadrilaterals because each is a closed figure with exactly 4 straight sides. Figure (iv) has a curved side, and Figure (v) actually has 5 sides!"},
                    {"tag": "ANGLES", "col": "#4ade80", "text": "The 4 interior angles between adjacent sides are the angles of the quadrilateral.", "speak": "The four interior angles formed between adjacent sides are called the angles of the quadrilateral."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 83",
                "title": "4.1 Rectangles & A Carpenter's Problem",
                "sub": "A rectangle is a quadrilateral with (i) all angles 90° and (ii) opposite sides equal. A carpenter has an 8 cm strip — how to get a rectangle?",
                "diag": "geom_scene", "diag_title": "Carpenter's Diagonal Strips (AC = BD = 8 cm)",
                "diag_data": {
                    "segs": quad_segs([R_A, R_B, R_C, R_D], "#38bdf8", [1, 2, 1, 2]) + [
                        {"a": R_A, "b": R_C, "col": "#fbbf24", "lw": 3, "len": "8 cm", "lx": -45, "ly": -25},
                        {"a": R_B, "b": R_D, "col": "#fbbf24", "lw": 3},
                    ],
                    "rights": [{"v": R_A, "p1": R_B, "p2": R_D}, {"v": R_B, "p1": R_A, "p2": R_C}, {"v": R_C, "p1": R_B, "p2": R_D}, {"v": R_D, "p1": R_A, "p2": R_C}],
                    "pts": [
                        {"x": R_A[0], "y": R_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": R_B[0], "y": R_B[1], "lbl": "B", "dx": -14, "dy": -12},
                        {"x": R_C[0], "y": R_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": R_D[0], "y": R_D[1], "lbl": "D", "dx": 14, "dy": 12},
                        {"x": R_O[0], "y": R_O[1], "lbl": "O", "dx": 0, "dy": -16, "col": "#4ade80"},
                    ],
                    "notes": [
                        ["3 Questions: 1) Other diagonal length? 2) Intersection O? 3) Angle?", "#fde047"],
                    ]
                },
                "rows": [
                    {"tag": "DEFINITION", "col": "#38bdf8", "text": "Rectangle: a quadrilateral where (i) all four angles = 90°, and (ii) opposite sides have equal length.", "speak": "In Section 4.1, a rectangle is defined as a quadrilateral in which all angles are 90 degrees and opposite sides are equal."},
                    {"tag": "CARPENTER'S PROBLEM", "col": "#f8fafc", "text": "Two wooden strips act as diagonals AC and BD. Given AC = 8 cm, we must find: 1) length BD, 2) joining point O, 3) angle between strips.", "speak": "In the Carpenter's Problem, two wooden strips act as diagonals AC and BD of a rectangle. If one strip is 8 centimetres long, we use geometric deduction to find the other strip's length, where to join them, and at what angle."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 84 DED. 1",
                "title": "Deduction 1: Diagonals of a Rectangle Are Equal",
                "sub": "Prove that in rectangle ABCD, diagonal AC = diagonal BD (so the other strip is also 8 cm).",
                "diag": "geom_scene", "diag_title": "ΔADC ≅ ΔDAB by SAS Congruence",
                "diag_data": {
                    "fills": [
                        {"pts": [R_A, R_B, R_D], "col": "rgba(251,113,133,0.22)"},
                        {"pts": [R_A, R_C, R_D], "col": "rgba(74,222,128,0.22)"},
                    ],
                    "segs": quad_segs([R_A, R_B, R_C, R_D], "#94a3b8", [1, 0, 1, 0]) + [
                        {"a": R_A, "b": R_C, "col": "#4ade80", "lw": 3},
                        {"a": R_B, "b": R_D, "col": "#fb7185", "lw": 3},
                    ],
                    "rights": [{"v": R_A, "p1": R_B, "p2": R_D}, {"v": R_D, "p1": R_A, "p2": R_C}],
                    "pts": [
                        {"x": R_A[0], "y": R_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": R_B[0], "y": R_B[1], "lbl": "B", "dx": -14, "dy": -12},
                        {"x": R_C[0], "y": R_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": R_D[0], "y": R_D[1], "lbl": "D", "dx": 14, "dy": 12},
                    ],
                    "notes": [["AB = DC, ∠DAB = ∠CDA = 90°, AD = DA ⇒ ΔADC ≅ ΔDAB (SAS)", "#4ade80"]]
                },
                "rows": [
                    {"tag": "GIVEN & TO PROVE", "col": "#f8fafc", "text": "Given: ABCD is a rectangle (AC = 8 cm). To Prove: AC = BD.", "speak": "In Deduction 1, we are given rectangle ABCD, and we must prove that diagonal AC equals diagonal BD."},
                    {"tag": "IN ΔADC & ΔDAB", "col": "#38bdf8", "text": "1) DC = AB (Opposite sides of a rectangle are equal)   2) ∠CDA = ∠BAD = 90° (Angles of a rectangle)   3) AD = DA (Common side).", "speak": "Consider triangles ADC and DAB: DC equals AB as opposite sides of a rectangle; angle CDA equals angle BAD equals 90 degrees; and AD is common to both triangles."},
                    {"tag": "CONCLUSION", "col": "#4ade80", "text": "∴ ΔADC ≅ ΔDAB (SAS Congruence). Hence AC = BD (CPCT). So the other strip must also be 8 cm!", "speak": "Therefore, triangle ADC is congruent to triangle DAB by the SAS rule. By CPCT, AC equals BD! So the carpenter's second strip must also be 8 centimetres long."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 84–85 DED. 2",
                "title": "Deduction 2: Diagonals of a Rectangle Bisect Each Other",
                "sub": "Prove OA = OC and OB = OD (joining point O is the midpoint of both strips) + Math Talk (ΔAOD ≅ ΔCOB).",
                "diag": "geom_scene", "diag_title": "ΔAOB ≅ ΔCOD by AAS Congruence",
                "diag_data": {
                    "fills": [
                        {"pts": [R_A, R_B, R_O], "col": "rgba(251,113,133,0.24)"},
                        {"pts": [R_C, R_D, R_O], "col": "rgba(74,222,128,0.24)"},
                    ],
                    "segs": quad_segs([R_A, R_B, R_C, R_D], "#94a3b8", [1, 0, 1, 0]) + [
                        {"a": R_A, "b": R_C, "col": "#fbbf24", "lw": 2.5},
                        {"a": R_B, "b": R_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "arcs": [
                        {"v": R_B, "p1": R_A, "p2": R_D, "r": 24, "lbl": "1", "col": "#38bdf8"},
                        {"v": R_D, "p1": R_B, "p2": R_C, "r": 24, "lbl": "2", "col": "#4ade80"},
                    ],
                    "pts": [
                        {"x": R_A[0], "y": R_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": R_B[0], "y": R_B[1], "lbl": "B", "dx": -14, "dy": -12},
                        {"x": R_C[0], "y": R_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": R_D[0], "y": R_D[1], "lbl": "D", "dx": 14, "dy": 12},
                        {"x": R_O[0], "y": R_O[1], "lbl": "O", "dx": 0, "dy": -18, "col": "#fde047"},
                    ],
                    "notes": [["∠1 = 90° − ∠3 = ∠2; ∠AOB = ∠COD; AB = CD ⇒ ΔAOB ≅ ΔCOD (AAS)", "#4ade80"]]
                },
                "rows": [
                    {"tag": "ANGLE EQUALITY", "col": "#38bdf8", "text": "At B, ∠3 + ∠1 = 90°. In ΔBCD, ∠3 + ∠2 + 90° = 180° ⇒ ∠3 + ∠2 = 90°. Hence ∠1 = ∠2 (90° − ∠3).", "speak": "In Deduction 2, we prove the diagonals bisect each other at O. Since angle B is 90 degrees, angle 3 plus angle 1 is 90. In triangle BCD, angle 3 plus angle 2 is also 90. So angle 1 equals angle 2!"},
                    {"tag": "CONGRUENCE", "col": "#fde047", "text": "In ΔAOB & ΔCOD: ∠AOB = ∠COD (Vertically opposite angles), ∠1 = ∠2 (Proved), AB = CD (Opposite sides). ∴ ΔAOB ≅ ΔCOD (AAS).", "speak": "Now in triangles AOB and COD: angles AOB and COD are vertically opposite, angle 1 equals angle 2, and AB equals CD. By AAS congruence, triangle AOB is congruent to triangle COD!"},
                    {"tag": "BISECT & MATH TALK", "col": "#4ade80", "text": "Hence OA = OC and OB = OD (CPCT) — diagonals bisect each other! Math Talk: No, AO=CO, ∠AOB=∠COD, AD=CB gives SSA (not valid congruence), though ∠AOD=∠COB with AO=CO, DO=BO gives SAS!", "speak": "By CPCT, OA equals OC and OB equals OD — so the diagonals bisect each other at their midpoints! For Math Talk: using angle AOB instead of angle AOD with AD equals CB does not form SAS, so use angle AOD equals angle COB with BO equals DO!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 85–88 DED. 3",
                "title": "Deduction 3: Any Angle x Between Equal Bisecting Diagonals",
                "sub": "If two equal diagonals bisect each other at 60° (or any angle x°), does the quadrilateral always form a rectangle?",
                "diag": "geom_scene", "diag_title": "General Angle x° Between Equal Bisecting Diagonals",
                "diag_data": {
                    "segs": quad_segs([R_A, R_B, R_C, R_D], "#38bdf8") + [
                        {"a": R_A, "b": R_C, "col": "#fbbf24", "lw": 2.5},
                        {"a": R_B, "b": R_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "arcs": [
                        {"v": R_O, "p1": R_B, "p2": R_C, "r": 22, "lbl": "x", "col": "#fbbf24"},
                        {"v": R_O, "p1": R_A, "p2": R_B, "r": 26, "lbl": "180−x", "col": "#fb7185"},
                    ],
                    "pts": [
                        {"x": R_A[0], "y": R_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": R_B[0], "y": R_B[1], "lbl": "B", "dx": -14, "dy": -12},
                        {"x": R_C[0], "y": R_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": R_D[0], "y": R_D[1], "lbl": "D", "dx": 14, "dy": 12},
                        {"x": R_O[0], "y": R_O[1], "lbl": "O", "dx": 0, "dy": 18, "col": "#4ade80"},
                    ],
                    "notes": [["a = 90° − x/2,  b = x/2  ⇒  ∠Vertex = a + b = 90° ALWAYS!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "60° CASE (P. 85–86)", "col": "#38bdf8", "text": "At 60°, ΔAOB is isosceles (OA=OB): a+a+60°=180° ⇒ a=60°. Adjacent triangle gives b=30°. Vertex angle = 60°+30° = 90°!", "speak": "In Deduction 3, suppose equal bisecting diagonals meet at 60 degrees. In isosceles triangle AOB, each base angle is 60 degrees; in the adjacent triangle with 120 degrees at O, each base angle is 30 degrees. Together, 60 plus 30 equals 90 degrees!"},
                    {"tag": "GENERAL x° PROOF", "col": "#fde047", "text": "In ΔBOC (angle x): 2a + x = 180° ⇒ a = 90° − x/2. In ΔAOB (angle 180° − x): 2b + (180° − x) = 180° ⇒ 2b = x ⇒ b = x/2.", "speak": "Let us generalise for any angle x! In one isosceles triangle, 2a plus x equals 180, so a equals 90 minus x by 2. In the adjacent triangle, 2b plus 180 minus x equals 180, so b equals x by 2."},
                    {"tag": "CONCLUSION", "col": "#4ade80", "text": "Every vertex angle = a + b = (90° − x/2) + x/2 = 90°! Also ΔAOB ≅ ΔCOD & ΔAOD ≅ ΔCOB (SAS) ⇒ opposite sides equal. Thus ANY angle x gives a rectangle!", "speak": "Adding them gives 90 minus x by 2 plus x by 2 equals 90 degrees at every corner! So carpenters in Europe and farmers in Mozambique simply cross two equal sticks at their midpoints at ANY angle to get a perfect rectangle!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 88–90 DED. 4",
                "title": "Deduction 4: All Angles 90° ⇒ Opposite Sides Equal & Parallel",
                "sub": "Conjecture vs Proof (p. 88) & proving that a quadrilateral with all angles 90° is automatically a rectangle (4 Properties).",
                "diag": "geom_scene", "diag_title": "ΔBAD ≅ ΔDCB (AAS) & Parallel Sides",
                "diag_data": {
                    "fills": [
                        {"pts": [R_A, R_B, R_D], "col": "rgba(251,113,133,0.22)"},
                        {"pts": [R_B, R_C, R_D], "col": "rgba(74,222,128,0.22)"},
                    ],
                    "segs": quad_segs([R_A, R_B, R_C, R_D], "#38bdf8", [1, 2, 1, 2], [True, True, True, True]) + [
                        {"a": R_B, "b": R_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "rights": [{"v": R_A, "p1": R_B, "p2": R_D}, {"v": R_C, "p1": R_B, "p2": R_D}],
                    "pts": [
                        {"x": R_A[0], "y": R_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": R_B[0], "y": R_B[1], "lbl": "B", "dx": -14, "dy": -12},
                        {"x": R_C[0], "y": R_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": R_D[0], "y": R_D[1], "lbl": "D", "dx": 14, "dy": 12},
                    ],
                    "notes": [["∠A+∠B = 90°+90° = 180° ⇒ AD || BC and AB || DC!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "DEDUCTION 4 PROOF", "col": "#38bdf8", "text": "Join BD. ∠3+∠1=90° and ∠3+∠2=90° ⇒ ∠1=∠2. In ΔBAD & ΔDCB: ∠A=∠C=90°, ∠1=∠2, BD=DB (common) ⇒ ΔBAD ≅ ΔDCB (AAS) ⇒ AD=CB, AB=CD (CPCT).", "speak": "Observation gives a conjecture, but proof gives certainty! In Deduction 4, if all 4 angles are 90 degrees, join BD. Triangle BAD is congruent to triangle DCB by AAS, so opposite sides AD equals CB and AB equals CD!"},
                    {"tag": "NAMING ORDER (P. 90)", "col": "#fde047", "text": "Yes, writing ΔBAD ≅ ΔCDB is WRONG because vertices don't match: ∠B corresponds to ∠D (not ∠C), and ∠A (90°) corresponds to ∠C (90°).", "speak": "Note the question on page 90: writing triangle BAD congruent to triangle CDB is wrong because vertex A (90 degrees) must correspond to vertex C (90 degrees), not D!"},
                    {"tag": "4 PROPERTIES", "col": "#4ade80", "text": "1) All angles = 90°. 2) Opposite sides equal. 3) Opposite sides parallel (∠A+∠B=180° ⇒ AD||BC, AB||DC). 4) Diagonals equal & bisect each other.", "speak": "Thus a rectangle is simply a quadrilateral with all angles 90 degrees, and its 4 properties are: all angles 90, opposite sides equal, opposite sides parallel, and diagonals equal and bisecting each other."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 90–93 DED. 5",
                "title": "Square: Special Rectangle, Venn Diagram & Deduction 5",
                "sub": "A square has all angles 90° and all sides equal. Prove its diagonals bisect at 90° and bisect its 90° angles into 45°!",
                "diag": "geom_scene", "diag_title": "ΔBOA ≅ ΔBOC (SSS) ⇒ ∠BOA = ∠BOC = 90°",
                "diag_data": {
                    "fills": [
                        {"pts": [SQ_A, SQ_B, SQ_O], "col": "rgba(251,113,133,0.22)"},
                        {"pts": [SQ_B, SQ_C, SQ_O], "col": "rgba(74,222,128,0.22)"},
                    ],
                    "segs": quad_segs([SQ_A, SQ_B, SQ_C, SQ_D], "#38bdf8", [1, 1, 1, 1]) + [
                        {"a": SQ_A, "b": SQ_C, "col": "#fbbf24", "lw": 2.5},
                        {"a": SQ_B, "b": SQ_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "rights": [{"v": SQ_O, "p1": SQ_B, "p2": SQ_C}],
                    "pts": [
                        {"x": SQ_A[0], "y": SQ_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": SQ_B[0], "y": SQ_B[1], "lbl": "B", "dx": -14, "dy": -12},
                        {"x": SQ_C[0], "y": SQ_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": SQ_D[0], "y": SQ_D[1], "lbl": "D", "dx": 14, "dy": 12},
                        {"x": SQ_O[0], "y": SQ_O[1], "lbl": "O", "dx": 0, "dy": 18, "col": "#4ade80"},
                    ],
                    "notes": [["Square ⊂ Rectangle (Venn) | Diagonals bisect 90° into 45°!", "#fde047"]]
                },
                "rows": [
                    {"tag": "SQUARE & VENN", "col": "#38bdf8", "text": "In p. 90 Figs. (i)–(iv), all 4 are rectangles; (iv) with 4 cm all sides is a Square (Square ⊂ Rectangle in Venn diagram).", "speak": "On page 90, all four figures are rectangles, and figure (iv) with all sides 4 centimetres is a square. Every square is a rectangle, shown by placing the Square oval inside the Rectangle oval."},
                    {"tag": "DEDUCTION 5 (SSS)", "col": "#fde047", "text": "In ΔBOA & ΔBOC: BA=BC (Square sides), OA=OC (Rectangle diagonals bisect), OB=OB (Common) ⇒ ΔBOA ≅ ΔBOC (SSS). ∠BOA=∠BOC & ∠BOA+∠BOC=180° ⇒ 90° each!", "speak": "In Deduction 5, consider triangles BOA and BOC: BA equals BC, OA equals OC, and OB is common. By SSS congruence, angle BOA equals angle BOC; since they form a straight line of 180 degrees, each is 90 degrees!"},
                    {"tag": "PROPERTY 5 (45°)", "col": "#4ade80", "text": "In ΔADC, AD=DC ⇒ ∠1=∠3; ∠1+∠3+90°=180° ⇒ ∠1=∠3=45° (and ∠2=∠4=45°). Diagonals of a square bisect its angles!", "speak": "Furthermore, in right isosceles triangle ADC, angles 1 and 3 are equal and add to 90, so each is 45 degrees. Thus a square's diagonals bisect its angles!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 94 FIO Q1(i)",
                "title": "Figure it Out (p. 94) — Q1(i): All Angles Inside Rectangle ABCD",
                "sub": "1. Find all the other angles inside the following rectangles: (i) Rectangle ABCD with ∠CAB = 30°.",
                "diag": "geom_scene", "diag_title": "Rectangle ABCD (∠CAB = 30°)",
                "diag_data": {
                    "segs": quad_segs([R_A, R_B, R_C, R_D], "#38bdf8") + [
                        {"a": R_A, "b": R_C, "col": "#fbbf24", "lw": 2},
                        {"a": R_B, "b": R_D, "col": "#fbbf24", "lw": 2},
                    ],
                    "arcs": [
                        {"v": R_A, "p1": R_C, "p2": R_D, "r": 28, "lbl": "30°", "col": "#fde047"},
                        {"v": R_D, "p1": R_A, "p2": R_B, "r": 28, "lbl": "30°", "col": "#4ade80"},
                    ],
                    "pts": [
                        {"x": R_A[0], "y": R_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": R_D[0], "y": R_D[1], "lbl": "B", "dx": 14, "dy": 12},
                        {"x": R_C[0], "y": R_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": R_B[0], "y": R_B[1], "lbl": "D", "dx": -14, "dy": -12},
                    ],
                    "notes": [["30° & 60° at corners | Central angles: 120°, 60°, 120°, 60°", "#4ade80"]]
                },
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "ABCD is a rectangle with diagonals AC and BD meeting at O; ∠CAB = 30°.", "speak": "Let us solve Figure it Out page 94, Question 1 part (i) in full exam format! Given rectangle ABCD with angle CAB equal to 30 degrees."},
                    {"tag": "ISOSCELES ΔOAB", "col": "#38bdf8", "text": "Diagonals of rectangle are equal and bisect each other ⇒ OA = OB ⇒ ∠ABD = ∠CAB = 30° (Angles opp. equal sides).", "speak": "Since diagonals of a rectangle are equal and bisect each other, OA equals OB. Therefore angle ABD equals angle CAB equals 30 degrees."},
                    {"tag": "CORNER ANGLES", "col": "#fde047", "text": "Each corner = 90° ⇒ ∠CAD = 90° − 30° = 60°; ∠ADB = ∠CAD = 60° (OA=OD); ∠BDC = 90° − 60° = 30°; ∠ACD = 30°; ∠ACB = 60°.", "speak": "Since every corner is 90 degrees, angle CAD is 90 minus 30 equals 60 degrees. Similarly, angle ADB is 60, angle BDC is 30, angle ACD is 30, and angle ACB is 60 degrees."},
                    {"tag": "CENTRE ANGLES", "col": "#4ade80", "text": "In ΔAOB, ∠AOB = 180° − (30°+30°) = 120° = ∠COD; ∠AOD = ∠BOC = 180° − 120° = 60°.", "speak": "At the centre O, angle AOB is 180 minus 60 equals 120 degrees, so angle COD is 120 degrees, and angles AOD and BOC are 60 degrees each!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 94 FIO Q1(ii)",
                "title": "Figure it Out (p. 94) — Q1(ii): All Angles Inside Rectangle PQRS",
                "sub": "1. Find all the other angles inside the following rectangles: (ii) Rectangle PQRS with ∠QOR = 110°.",
                "diag": "geom_scene", "diag_title": "Rectangle PQRS (∠QOR = 110°)",
                "diag_data": {
                    "segs": quad_segs([R_A, R_B, R_C, R_D], "#38bdf8") + [
                        {"a": R_A, "b": R_C, "col": "#fbbf24", "lw": 2},
                        {"a": R_B, "b": R_D, "col": "#fbbf24", "lw": 2},
                    ],
                    "arcs": [
                        {"v": R_O, "p1": R_B, "p2": R_C, "r": 24, "lbl": "110°", "col": "#fbbf24"},
                        {"v": R_O, "p1": R_A, "p2": R_B, "r": 24, "lbl": "70°", "col": "#4ade80"},
                    ],
                    "pts": [
                        {"x": R_A[0], "y": R_A[1], "lbl": "P", "dx": -14, "dy": 12},
                        {"x": R_B[0], "y": R_B[1], "lbl": "Q", "dx": -14, "dy": -12},
                        {"x": R_C[0], "y": R_C[1], "lbl": "R", "dx": 14, "dy": -12},
                        {"x": R_D[0], "y": R_D[1], "lbl": "S", "dx": 14, "dy": 12},
                        {"x": R_O[0], "y": R_O[1], "lbl": "O", "dx": 0, "dy": 18, "col": "#fde047"},
                    ],
                    "notes": [["∠OQR = ∠ORQ = 35° | ∠OQP = ∠OPQ = ∠ORS = ∠OSR = 55°", "#4ade80"]]
                },
                "rows": [
                    {"tag": "CENTRAL ANGLES", "col": "#38bdf8", "text": "∠POS = ∠QOR = 110° (Vertically opposite angles). ∠QOP = ∠ROS = 180° − 110° = 70° (Linear pair).", "speak": "In Question 1 part (ii), rectangle PQRS has angle QOR equal to 110 degrees. By vertically opposite angles, angle POS is 110 degrees. By linear pair, angles QOP and ROS are 180 minus 110 equals 70 degrees."},
                    {"tag": "IN ΔQOR", "col": "#fde047", "text": "OQ = OR (Equal bisecting diagonals) ⇒ ∠OQR = ∠ORQ = (180° − 110°)/2 = 35° (Similarly ∠OPS = ∠OSP = 35°).", "speak": "In isosceles triangle QOR, OQ equals OR, so angles OQR and ORQ are (180 minus 110) divided by 2, which is 35 degrees each."},
                    {"tag": "REMAINING ANGLES", "col": "#4ade80", "text": "Each corner = 90° ⇒ ∠OQP = ∠OPQ = ∠ORS = ∠OSR = 90° − 35° = 55°.", "speak": "Subtracting 35 from 90 degrees gives angles OQP, OPQ, ORS, and OSR equal to 55 degrees each!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 94 FIO Q2",
                "title": "Figure it Out (p. 94) — Q2: Equal 8 cm Diagonals at 30°, 40°, 90°, 140°",
                "sub": "2. Draw a quadrilateral whose diagonals have equal lengths of 8 cm that bisect each other, and intersect at an angle of (i) 30°  (ii) 40°  (iii) 90°  (iv) 140°.",
                "diag": "geom_scene", "diag_title": "Construction Steps (8 cm Diagonals)",
                "diag_data": {
                    "segs": quad_segs([[70, 240], [340, 140], [360, 190], [90, 290]], "#4ade80") + [
                        {"a": [70, 240], "b": [360, 190], "col": "#fbbf24", "lw": 2.5, "len": "4 cm | 4 cm", "lx": 0, "ly": 16},
                        {"a": [90, 290], "b": [340, 140], "col": "#38bdf8", "lw": 2.5},
                    ],
                    "arcs": [{"v": [215, 215], "p1": [360, 190], "p2": [340, 140], "r": 32, "lbl": "30°", "col": "#fbbf24"}],
                    "pts": [
                        {"x": 70, "y": 240, "lbl": "A", "dx": -14, "dy": 0},
                        {"x": 360, "y": 190, "lbl": "B", "dx": 14, "dy": 0},
                        {"x": 340, "y": 140, "lbl": "C", "dx": 12, "dy": -12},
                        {"x": 90, "y": 290, "lbl": "D", "dx": -12, "dy": 14},
                        {"x": 215, "y": 215, "lbl": "O", "dx": 0, "dy": -16, "col": "#fde047"},
                    ],
                    "notes": [["(i), (ii), (iv) → Rectangles | (iii) 90° → Square!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "STEP 1", "col": "#38bdf8", "text": "Draw line segment AB = 8 cm and mark its midpoint O (so OA = OB = 4 cm).", "speak": "In Question 2, here are the exact construction steps: first draw line segment AB equal to 8 centimetres and mark its midpoint O."},
                    {"tag": "STEP 2", "col": "#fde047", "text": "At O, draw a line l making the given angle (30°, 40°, 90°, or 140°) with OB using a protractor.", "speak": "Second, at O draw a line l making the required angle — 30, 40, 90, or 140 degrees — with OB."},
                    {"tag": "STEP 3 & RESULT", "col": "#4ade80", "text": "Cut arcs OC = OD = 4 cm on both sides of O along line l. Join A-C-B-D. Parts (i), (ii), (iv) form Rectangles; (iii) 90° forms a Square!", "speak": "Third, cut arcs OC and OD equal to 4 centimetres on either side of O, and join ACBD. Note that 30, 40, and 140 degrees give rectangles, while 90 degrees gives a square!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 94 FIO Q3",
                "title": "Figure it Out (p. 94) — Q3: Perpendicular Diameters in a Circle",
                "sub": "3. Consider a circle with centre O. Line segments PL and AM are two perpendicular diameters of the circle. What is the figure APML? Reason and/or experiment to figure this out.",
                "diag": "geom_scene", "diag_title": "Circle With Perpendicular Diameters PL & AM",
                "diag_data": {
                    "circle": {"cx": 215, "cy": 190, "r": 120, "col": "#38bdf8"},
                    "segs": quad_segs([[215, 70], [335, 190], [215, 310], [95, 190]], "#4ade80", [1, 1, 1, 1]) + [
                        {"a": [95, 190], "b": [335, 190], "col": "#fbbf24", "lw": 2},
                        {"a": [215, 70], "b": [215, 310], "col": "#fbbf24", "lw": 2},
                    ],
                    "rights": [{"v": [215, 190], "p1": [215, 70], "p2": [335, 190]}],
                    "pts": [
                        {"x": 215, "y": 70, "lbl": "A", "dx": 0, "dy": -14},
                        {"x": 335, "y": 190, "lbl": "L", "dx": 14, "dy": 0},
                        {"x": 215, "y": 310, "lbl": "M", "dx": 0, "dy": 14},
                        {"x": 95, "y": 190, "lbl": "P", "dx": -14, "dy": 0},
                        {"x": 215, "y": 190, "lbl": "O", "dx": -12, "dy": 14, "col": "#fde047"},
                    ],
                    "notes": [["OA = OM = OP = OL (radii) & ∠AOL = 90° ⇒ APML is a Square!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "Circle with centre O; PL and AM are two diameters intersecting at 90° at O.", "speak": "In Question 3, PL and AM are two perpendicular diameters of a circle with centre O."},
                    {"tag": "PROOF", "col": "#38bdf8", "text": "1) All diameters of a circle are equal ⇒ PL = AM.   2) Radii are equal ⇒ OP = OL = OA = OM (diagonals bisect each other).   3) Given PL ⊥ AM at O (intersect at 90°).", "speak": "Since all diameters of a circle are equal, PL equals AM. Since all radii from O are equal, OP equals OL equals OA equals OM, meaning the diagonals bisect each other. And we are given they meet at 90 degrees!"},
                    {"tag": "FINAL ANSWER", "col": "#4ade80", "text": "Since diagonals of APML are equal and bisect each other at 90°, APML is a Square!", "speak": "Because its diagonals are equal and bisect each other at right angles, APML is a square!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 94 FIO Q4–Q5",
                "title": "Figure it Out (p. 94) — Q4 (Make 90°) & Q5 (Opposite Sides Parallel & Equal)",
                "sub": "4. Make an exact 90° using two equal sticks and a thread.  5. Is every quadrilateral with opposite sides parallel and equal, a rectangle?",
                "diag": "geom_scene", "diag_title": "Q4: Thread Over Bisected Equal Sticks ⇒ 90°",
                "diag_data": {
                    "segs": [
                        {"a": [80, 240], "b": [340, 240], "col": "#fbbf24", "lw": 3},
                        {"a": [140, 100], "b": [280, 340], "col": "#fbbf24", "lw": 3},
                        {"a": [80, 240], "b": [140, 100], "col": "#38bdf8", "lw": 2, "dash": [5, 5]},
                        {"a": [140, 100], "b": [340, 240], "col": "#38bdf8", "lw": 2, "dash": [5, 5]},
                    ],
                    "rights": [{"v": [140, 100], "p1": [80, 240], "p2": [340, 240]}],
                    "pts": [
                        {"x": 80, "y": 240, "lbl": "A", "dx": -14, "dy": 0},
                        {"x": 340, "y": 240, "lbl": "B", "dx": 14, "dy": 0},
                        {"x": 140, "y": 100, "lbl": "C", "dx": 0, "dy": -14},
                        {"x": 280, "y": 340, "lbl": "D", "dx": 0, "dy": 14},
                        {"x": 210, "y": 240, "lbl": "O", "dx": 0, "dy": 16, "col": "#4ade80"},
                    ],
                    "notes": [["Q5: NO! A non-90° Parallelogram also has opposite sides || and =.", "#fb7185"]]
                },
                "rows": [
                    {"tag": "Q4 (MATH TALK)", "col": "#38bdf8", "text": "Join two equal sticks AB and CD at their midpoints O. Pass a thread from A to C to B. Since ACBD has equal bisecting diagonals, it is a rectangle ⇒ ∠ACB = 90°!", "speak": "In Question 4, join two equal sticks AB and CD at their midpoints O. Stretch a thread from A through C to B. Because equal bisecting diagonals always form a rectangle, angle ACB is an exact 90 degrees!"},
                    {"tag": "Q5 (TRY THIS)", "col": "#fb7185", "text": "No! Opposite sides being parallel and equal cannot define a rectangle, because a parallelogram (tilted, with angles ≠ 90°) also has opposite sides parallel and equal!", "speak": "In Question 5: No! Opposite sides being parallel and equal is true for every parallelogram, even when the angles are not 90 degrees, so it cannot define a rectangle."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 94–95 §4.2",
                "title": "4.2 Angle Sum of a Quadrilateral = 360°",
                "sub": "Is it possible to have three 90° angles and a fourth angle ≠ 90°? Prove the sum of all angles in any quadrilateral is 360°.",
                "diag": "geom_scene", "diag_title": "Quadrilateral SOME Split Into Two Triangles",
                "diag_data": {
                    "fills": [
                        {"pts": [[110, 90], [80, 290], [340, 270]], "col": "rgba(56,189,248,0.22)"},
                        {"pts": [[110, 90], [290, 65], [340, 270]], "col": "rgba(74,222,128,0.22)"},
                    ],
                    "segs": quad_segs([[110, 90], [80, 290], [340, 270], [290, 65]], "#f8fafc") + [
                        {"a": [110, 90], "b": [340, 270], "col": "#fbbf24", "lw": 2.5},
                    ],
                    "pts": [
                        {"x": 110, "y": 90, "lbl": "S (1,4)", "dx": -22, "dy": -10},
                        {"x": 80, "y": 290, "lbl": "E (2)", "dx": -20, "dy": 10},
                        {"x": 340, "y": 270, "lbl": "M (3,6)", "dx": 22, "dy": 10},
                        {"x": 290, "y": 65, "lbl": "O (5)", "dx": 20, "dy": -10},
                    ],
                    "notes": [["180° (ΔSEM) + 180° (ΔSOM) = 360° ⇒ 4th angle = 360° − 270° = 90°!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "PROOF (QUAD SOME)", "col": "#38bdf8", "text": "Draw diagonal SM to form ΔSEM and ΔSOM. In ΔSEM: ∠1+∠2+∠3 = 180°. In ΔSOM: ∠4+∠5+∠6 = 180°.", "speak": "In Section 4.2, let us prove the angle sum of any quadrilateral SOME is 360 degrees. Draw diagonal SM to split it into two triangles, SEM and SOM."},
                    {"tag": "ADD BOTH", "col": "#fde047", "text": "Total = (∠1+∠4) + ∠2 + (∠3+∠6) + ∠5 = ∠S + ∠E + ∠M + ∠O = 180° + 180° = 360°.", "speak": "Each triangle has an angle sum of 180 degrees. Adding all six angles together gives 180 plus 180 equals 360 degrees!"},
                    {"tag": "WHY NOT 3×90°?", "col": "#4ade80", "text": "If three angles are 90°, the 4th angle MUST be 360° − (90°+90°+90°) = 90°! So a quadrilateral with 3 right angles is always a rectangle.", "speak": "Therefore, if three angles are 90 degrees, the fourth must be 360 minus 270 equals 90 degrees!"},
                ],
            },
        ],
    },

    2: {
        "title": "PARALLELOGRAMS, RHOMBUSES & DEDUCTIONS 6–10",
        "dir": ROOT / "videos" / "maths8_ch4_part2_16x9",
        "slides": [
            {
                "mode": "CONCEPT", "badge": "P. 95–96 §4.3",
                "title": "4.3 Parallelograms: Definition, Venn Diagram & Construction",
                "sub": "A parallelogram is a quadrilateral with both pairs of opposite sides parallel. Construct one with sides 4 cm, 5 cm and 30°.",
                "diag": "geom_scene", "diag_title": "Parallelogram ABCD (AB=4 cm, AD=5 cm, ∠A=30°)",
                "diag_data": {
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#38bdf8", None, [True, True, True, True], [["4 cm", 0, 14], None, None, ["5 cm", -24, -10]]),
                    "arcs": [{"v": PA_A, "p1": PA_B, "p2": PA_D, "r": 32, "lbl": "30°", "col": "#fbbf24"}],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "A", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "B", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "C", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "D", "dx": -14, "dy": -10},
                    ],
                    "notes": [["Square ⊂ Rectangle ⊂ Parallelogram (Every rectangle is a ||gm!)", "#4ade80"]]
                },
                "rows": [
                    {"tag": "DEFINITION", "col": "#38bdf8", "text": "Parallelogram: a quadrilateral whose opposite sides are parallel (AB || DC and AD || BC). A rectangle is a special parallelogram with 90° angles!", "speak": "Welcome to Part 2 of Chapter 4! In Section 4.3, a parallelogram is a quadrilateral in which both pairs of opposite sides are parallel. Every rectangle is a parallelogram, so Square sits inside Rectangle, which sits inside Parallelogram."},
                    {"tag": "CONSTRUCTION", "col": "#fde047", "text": "Step 1: Draw AB = 4 cm, AD = 5 cm at ∠A = 30°. Step 2: Draw line || AB through D, and line || AD through B; mark intersection C.", "speak": "To construct parallelogram ABCD: draw AB equals 4 centimetres and AD equals 5 centimetres at 30 degrees. Then draw a line parallel to AB through D, and parallel to AD through B, meeting at C."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 97 DED. 6",
                "title": "Deduction 6: Angles of a Parallelogram",
                "sub": "Prove that in any parallelogram, adjacent angles sum to 180° and opposite angles are equal.",
                "diag": "geom_scene", "diag_title": "Parallelogram PARE: x and 180° − x",
                "diag_data": {
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#38bdf8", None, [True, True, True, True]),
                    "arcs": [
                        {"v": PA_A, "p1": PA_B, "p2": PA_D, "r": 28, "lbl": "x", "col": "#fbbf24"},
                        {"v": PA_D, "p1": PA_A, "p2": PA_C, "r": 26, "lbl": "180−x", "col": "#fb7185"},
                        {"v": PA_C, "p1": PA_D, "p2": PA_B, "r": 28, "lbl": "x", "col": "#4ade80"},
                    ],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "P", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "E", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "A", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "R", "dx": -14, "dy": -10},
                    ],
                    "notes": [["Adjacent sum = 180° (co-interior) | Opposite angles equal!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "ADJACENT ANGLES", "col": "#38bdf8", "text": "Since PE || RA and PR is a transversal, ∠P + ∠R = 180° (Internal angles on same side of transversal). For 30°, ∠D = 180° − 30° = 150°.", "speak": "In Deduction 6, since opposite sides PE and RA are parallel, adjacent angles P and R are co-interior angles on the same side of a transversal, so they always add up to 180 degrees!"},
                    {"tag": "OPPOSITE ANGLES", "col": "#fde047", "text": "Let ∠P = x. Then ∠R = 180° − x. Since RA || PE with transversal EA, ∠A = 180° − ∠R = 180° − (180° − x) = x! Similarly ∠R = ∠E = 180° − x.", "speak": "Let angle P be x. Then angle R is 180 minus x. Next, angle A is 180 minus angle R, which simplifies back to x! Similarly angle E equals 180 minus x. Thus opposite angles of a parallelogram are always equal!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 97–98 DED. 7",
                "title": "Deduction 7: Opposite Sides of a Parallelogram Are Equal",
                "sub": "Prove AD = CB and AB = CD using congruence, and check why ΔABD ≅ ΔCBD is wrong.",
                "diag": "geom_scene", "diag_title": "ΔABD ≅ ΔCDB by AAS Congruence",
                "diag_data": {
                    "fills": [
                        {"pts": [PA_A, PA_B, PA_D], "col": "rgba(74,222,128,0.22)"},
                        {"pts": [PA_B, PA_C, PA_D], "col": "rgba(251,113,133,0.22)"},
                    ],
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#94a3b8", [1, 2, 1, 2], [True, True, True, True]) + [
                        {"a": PA_B, "b": PA_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "A", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "B", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "C", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "D", "dx": -14, "dy": -10},
                    ],
                    "notes": [["∠A=∠C, ∠ADB=∠CBD (alt.), BD=DB ⇒ ΔABD ≅ ΔCDB (AAS)", "#4ade80"]]
                },
                "rows": [
                    {"tag": "PROOF (AAS)", "col": "#38bdf8", "text": "In ΔABD & ΔCDB: ∠A = ∠C (Opposite angles of ||gm), ∠ADB = ∠CBD (Alternate angles, AD||BC), BD = DB (Common side).", "speak": "In Deduction 7, join diagonal BD. In triangles ABD and CDB: angle A equals angle C as opposite angles, angle ADB equals angle CBD as alternate interior angles, and BD is common."},
                    {"tag": "CONCLUSION", "col": "#4ade80", "text": "∴ ΔABD ≅ ΔCDB (AAS). Hence AD = CB and AB = CD (CPCT). Writing ΔABD ≅ ΔCBD is WRONG because vertex A corresponds to C, and B to D!", "speak": "By AAS congruence, triangle ABD is congruent to triangle CDB, so opposite sides AD equals CB and AB equals CD! Note: writing triangle CBD is wrong because vertex B must match D, not B!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 98–99 DED. 8",
                "title": "Deduction 8: Diagonals of a Parallelogram Bisect Each Other",
                "sub": "Note: diagonals need NOT be equal! Prove they bisect each other in parallelogram EASY (ΔAOE ≅ ΔYOS).",
                "diag": "geom_scene", "diag_title": "ΔAOE ≅ ΔYOS by ASA Congruence",
                "diag_data": {
                    "fills": [
                        {"pts": [PA_A, PA_D, PA_O], "col": "rgba(251,113,133,0.22)"},
                        {"pts": [PA_B, PA_C, PA_O], "col": "rgba(74,222,128,0.22)"},
                    ],
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#94a3b8", [0, 1, 0, 1], [True, True, True, True]) + [
                        {"a": PA_A, "b": PA_C, "col": "#fbbf24", "lw": 2.5},
                        {"a": PA_B, "b": PA_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "E", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "Y", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "S", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "A", "dx": -14, "dy": -10},
                        {"x": PA_O[0], "y": PA_O[1], "lbl": "O", "dx": 0, "dy": -18, "col": "#fde047"},
                    ],
                    "notes": [["4 Properties: Opp sides = & ||, Opp ∠ =, Adj ∠ = 180°, Diagonals bisect!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "PROOF (ASA)", "col": "#38bdf8", "text": "In ΔAOE & ΔYOS: ∠OAE = ∠OYS (Alternate angles, AS||EY), AE = YS (Opposite sides equal), ∠OEA = ∠OSY (Alternate angles).", "speak": "In Deduction 8, consider triangles AOE and YOS in parallelogram EASY. Alternate interior angles are equal, and opposite sides AE and YS are equal."},
                    {"tag": "CONCLUSION", "col": "#4ade80", "text": "∴ ΔAOE ≅ ΔYOS (ASA). Hence OA = OY and OE = OS (CPCT) — diagonals bisect each other! (ΔAOE ≅ ΔSOY is wrong: A↔Y, E↔S). Diagonals need NOT be equal or perpendicular.", "speak": "By ASA congruence, triangle AOE is congruent to triangle YOS, so OA equals OY and OE equals OS — diagonals bisect each other! Unlike a rectangle or rhombus, they need not be equal or meet at a fixed angle."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 99–101 DED. 9",
                "title": "4.4 Rhombus: Construction, Deduction 9 & Venn Diagram",
                "sub": "A rhombus has all 4 sides equal. Prove opposite angles are equal, opposite sides are parallel, and Square = Rectangle ∩ Rhombus.",
                "diag": "geom_scene", "diag_title": "Rhombus GAME: All 4 Angles Formed by Diagonal Equal!",
                "diag_data": {
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#4ade80", [1, 1, 1, 1]) + [
                        {"a": PA_A, "b": PA_C, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "G", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "A", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "M", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "E", "dx": -14, "dy": -10},
                    ],
                    "notes": [["ΔGAE ≅ ΔMAE (SSS) ⇒ a=b=c=d ⇒ EM||GA & GE||AM (Parallelogram!)", "#fde047"]]
                },
                "rows": [
                    {"tag": "DEFINITION", "col": "#38bdf8", "text": "Rhombus: a quadrilateral in which all four sides have the same length. (Constructed with AB=AD at 50° and arcs from B, D).", "speak": "In Section 4.4, a quadrilateral with all four sides equal is called a rhombus."},
                    {"tag": "DEDUCTION 9", "col": "#fde047", "text": "In rhombus GAME, join AE. ΔGAE ≅ ΔMAE (SSS: GE=ME, GA=MA, AE common). Base angles of isosceles triangles give a=b=c=d. Equal alternate angles ⇒ EM||GA & GE||AM!", "speak": "In Deduction 9, joining diagonal AE gives two congruent triangles by SSS. Thus all four angles formed by the diagonal are equal! Equal alternate angles prove opposite sides are parallel, so EVERY rhombus is a parallelogram!"},
                    {"tag": "VENN RELATION", "col": "#4ade80", "text": "Both Rectangle and Rhombus sit inside Parallelogram, and their intersection (all sides equal AND all angles 90°) is Square!", "speak": "In the Venn diagram, both Rectangle and Rhombus lie inside Parallelogram, and their overlap is the Square!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 102 DED. 10",
                "title": "Deduction 10: Diagonals of a Rhombus Bisect at 90°",
                "sub": "Prove that in rhombus GAME, the diagonals intersect each other at right angles (Property 6).",
                "diag": "geom_scene", "diag_title": "ΔGEO ≅ ΔMEO (SSS) ⇒ ∠GOE = ∠MOE = 90°",
                "diag_data": {
                    "fills": [
                        {"pts": [RH_D, RH_A, RH_O], "col": "rgba(56,189,248,0.24)"},
                        {"pts": [RH_A, RH_B, RH_O], "col": "rgba(74,222,128,0.24)"},
                    ],
                    "segs": quad_segs([RH_A, RH_B, RH_C, RH_D], "#38bdf8", [1, 1, 1, 1]) + [
                        {"a": RH_A, "b": RH_C, "col": "#fbbf24", "lw": 2.5},
                        {"a": RH_B, "b": RH_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "rights": [{"v": RH_O, "p1": RH_A, "p2": RH_B}],
                    "pts": [
                        {"x": RH_D[0], "y": RH_D[1], "lbl": "G", "dx": -14, "dy": 0},
                        {"x": RH_A[0], "y": RH_A[1], "lbl": "E", "dx": 0, "dy": -14},
                        {"x": RH_B[0], "y": RH_B[1], "lbl": "M", "dx": 14, "dy": 0},
                        {"x": RH_C[0], "y": RH_C[1], "lbl": "A", "dx": 0, "dy": 14},
                        {"x": RH_O[0], "y": RH_O[1], "lbl": "O", "dx": -14, "dy": 14, "col": "#fde047"},
                    ],
                    "notes": [["6 Properties: All sides =, Opp ||, Opp ∠ =, Adj = 180°, Diagonals bisect at 90° & bisect ∠s!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "PROOF (SSS)", "col": "#38bdf8", "text": "In ΔGEO & ΔMEO: GE = ME (Sides of rhombus), GO = MO (Parallelogram diagonals bisect), EO = EO (Common) ⇒ ΔGEO ≅ ΔMEO (SSS).", "speak": "In Deduction 10, consider triangles GEO and MEO in rhombus GAME: GE equals ME, GO equals MO since diagonals bisect, and EO is common. By SSS, they are congruent!"},
                    {"tag": "90° INTERSECTION", "col": "#4ade80", "text": "∴ ∠GOE = ∠MOE (CPCT). Since ∠GOE + ∠MOE = 180° (Linear pair), each angle = 90°! Diagonals of a rhombus are perpendicular bisectors (and also bisect its angles).", "speak": "By CPCT, angle GOE equals angle MOE, and since they form a linear pair of 180 degrees, each is 90 degrees! Thus a rhombus's diagonals bisect each other at 90 degrees and bisect its angles!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 102 FIO Q1(i–ii)",
                "title": "Figure it Out (p. 102) — Q1(i) PARE & Q1(ii) PQRS",
                "sub": "1. Find the remaining angles in the following quadrilaterals: (i) Parallelogram PARE (∠P = 40°)   (ii) Parallelogram PQRS (∠P = 110°).",
                "diag": "geom_scene", "diag_title": "Parallelograms PARE (40°) & PQRS (110°)",
                "diag_data": {
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#38bdf8", None, [True, True, True, True]),
                    "arcs": [
                        {"v": PA_A, "p1": PA_B, "p2": PA_D, "r": 28, "lbl": "40°", "col": "#fbbf24"},
                        {"v": PA_B, "p1": PA_C, "p2": PA_A, "r": 28, "lbl": "140°", "col": "#4ade80"},
                    ],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "P", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "E", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "A", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "R", "dx": -14, "dy": -10},
                    ],
                    "notes": [["(i) ∠A=40°, ∠E=∠R=140°  |  (ii) ∠R=110°, ∠Q=∠S=70°", "#4ade80"]]
                },
                "rows": [
                    {"tag": "PART (i): PARE", "col": "#38bdf8", "text": "Both pairs of opposite sides are parallel ⇒ PARE is a parallelogram. Given ∠P = 40°.", "speak": "Let us solve Figure it Out page 102, Question 1! In part (i), opposite sides of PARE are marked parallel, so it is a parallelogram with angle P equal to 40 degrees."},
                    {"tag": "SOLVE (i)", "col": "#fde047", "text": "∠A = ∠P = 40° (Opposite angles of ||gm). ∠E = 180° − 40° = 140° (Adjacent angles sum to 180°); ∠R = ∠E = 140°.", "speak": "Opposite angle A equals 40 degrees, and adjacent angles E and R are 180 minus 40 equals 140 degrees each."},
                    {"tag": "PART (ii): PQRS", "col": "#4ade80", "text": "PQRS is a parallelogram with ∠P = 110°. ∠R = ∠P = 110° (Opposite angles). ∠Q = ∠S = 180° − 110° = 70° (Adjacent angles = 180°).", "speak": "In part (ii), PQRS is a parallelogram with angle P equal to 110 degrees. So opposite angle R is 110 degrees, and adjacent angles Q and S are 180 minus 110 equals 70 degrees each!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 102 FIO Q1(iii–iv)",
                "title": "Figure it Out (p. 102) — Q1(iii) UVWX & Q1(iv) AEIO",
                "sub": "1. Find the remaining angles in: (iii) Rhombus UVWX (∠WVX = 30°)   (iv) Rhombus AEIO (∠AEI = 20°).",
                "diag": "geom_scene", "diag_title": "Rhombus UVWX & Rhombus AEIO",
                "diag_data": {
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#4ade80", [1, 1, 1, 1]) + [
                        {"a": PA_B, "b": PA_D, "col": "#fbbf24", "lw": 2},
                    ],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "U", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "V", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "W", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "X", "dx": -14, "dy": -10},
                    ],
                    "notes": [["(iii) 30°, 60°, 120°, 120°  |  (iv) 20°, 40°, 140°, 140°", "#fde047"]]
                },
                "rows": [
                    {"tag": "PART (iii): UVWX", "col": "#38bdf8", "text": "All 4 sides equal ⇒ UVWX is a rhombus. Diagonal XV bisects angles ⇒ ∠UVX = ∠WVX = 30°, so ∠V = 60° = ∠X; ∠UXV = ∠WXV = 30°.", "speak": "In part (iii), all four sides are marked equal, so UVWX is a rhombus! Since diagonals of a rhombus bisect its angles, angle UVX is 30 degrees, making full angle V equals 60 degrees, and opposite angle X equals 60 degrees."},
                    {"tag": "SOLVE (iii)", "col": "#fde047", "text": "∠U = 180° − 60° = 120° (Adjacent angles = 180°); ∠W = ∠U = 120°.", "speak": "Then adjacent angles U and W are 180 minus 60 equals 120 degrees each!"},
                    {"tag": "PART (iv): AEIO", "col": "#4ade80", "text": "All 4 sides equal ⇒ AEIO is a rhombus. ∠OEA = 20° ⇒ ∠OEI = 20° (Diagonal bisects angle), so ∠E = 40° = ∠O; ∠AOE = ∠IOE = 20°; ∠A = ∠I = 180° − 40° = 140°.", "speak": "In part (iv), AEIO is also a rhombus. Given half-angle 20 degrees, full angle E and opposite angle O are 40 degrees each, while angles A and I are 180 minus 40 equals 140 degrees each!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 102 FIO Q2–Q3",
                "title": "Figure it Out (p. 102) — Q2 (Parallelogram) & Q3 (Rhombus)",
                "sub": "2. Construct a parallelogram whose diagonals are 7 cm and 5 cm, and intersect at 140°.   3. Construct a rhombus whose diagonals are 4 cm and 5 cm.",
                "diag": "geom_scene", "diag_title": "Diagonal Constructions (Q2 & Q3)",
                "diag_data": {
                    "segs": quad_segs([RH_A, RH_B, RH_C, RH_D], "#4ade80") + [
                        {"a": RH_A, "b": RH_C, "col": "#fbbf24", "lw": 2.5, "len": "2 cm | 2 cm", "lx": 42, "ly": -30},
                        {"a": RH_B, "b": RH_D, "col": "#38bdf8", "lw": 2.5, "len": "2.5 | 2.5 cm", "lx": -45, "ly": 14},
                    ],
                    "rights": [{"v": RH_O, "p1": RH_A, "p2": RH_B}],
                    "pts": [
                        {"x": RH_D[0], "y": RH_D[1], "lbl": "A", "dx": -14, "dy": 0},
                        {"x": RH_B[0], "y": RH_B[1], "lbl": "B", "dx": 14, "dy": 0},
                        {"x": RH_A[0], "y": RH_A[1], "lbl": "C", "dx": 0, "dy": -14},
                        {"x": RH_C[0], "y": RH_C[1], "lbl": "D", "dx": 0, "dy": 14},
                        {"x": RH_O[0], "y": RH_O[1], "lbl": "O", "dx": -14, "dy": 14, "col": "#fde047"},
                    ],
                    "notes": [["Q2: 3.5 & 2.5 cm at 140°  |  Q3: 2.5 & 2 cm at 90°", "#4ade80"]]
                },
                "rows": [
                    {"tag": "Q2: PARALLELOGRAM", "col": "#38bdf8", "text": "Draw AB = 7 cm, mark midpoint O (3.5 cm each). Draw line l at 140° through O. Cut arcs OC = OD = 2.5 cm (half of 5 cm). Join AC, CB, BD, DA.", "speak": "In Question 2: diagonals of a parallelogram bisect each other. Draw AB equal to 7 centimetres, mark midpoint O, draw a line at 140 degrees through O, cut arcs of 2.5 centimetres on both sides, and join ADBC!"},
                    {"tag": "Q3: RHOMBUS", "col": "#4ade80", "text": "Rhombus diagonals bisect at 90°! Draw AB = 5 cm, draw its perpendicular bisector through midpoint O. Cut OC = OD = 2 cm (half of 4 cm). Join ADBC.", "speak": "In Question 3: diagonals of a rhombus are perpendicular bisectors! Draw AB equal to 5 centimetres, construct its perpendicular bisector through O, cut 2 centimetres above and below, and join ADBC!"},
                ],
            },
        ],
    },

    3: {
        "title": "GEOBOARD, JOINING TRIANGLES, KITE & TRAPEZIUM",
        "dir": ROOT / "videos" / "maths8_ch4_part3_16x9",
        "slides": [
            {
                "mode": "ACTIVITY", "badge": "P. 103 §4.5",
                "title": "4.5 Geoboard Activity: From Square to Rhombus",
                "sub": "Place two equal perpendicular rubber-band diagonals and join ends. Then extend one diagonal on both sides by 2 cm!",
                "diag": "geoboard_grid", "diag_title": "Geoboard: Equal ⊥ → Square; Extended → Rhombus",
                "diag_data": {"extended": True, "footer": "Equal ⊥ bisectors = Square; Unequal ⊥ bisectors = Rhombus!"},
                "rows": [
                    {"tag": "CASE 1: SQUARE", "col": "#38bdf8", "text": "Two equal rubber bands bisecting at 90° form a Square, because equal perpendicular bisecting diagonals uniquely produce a square.", "speak": "Welcome to Part 3 of Chapter 4! On page 103, in the Geoboard Activity, placing two equal rubber bands perpendicularly at their midpoints and joining their ends forms a Square!"},
                    {"tag": "CASE 2: RHOMBUS", "col": "#4ade80", "text": "Extending one diagonal by 2 cm on both sides keeps them perpendicular bisectors, but now unequal! All 4 sides remain equal (SSS) ⇒ Rhombus!", "speak": "When you extend one diagonal by 2 centimetres on both sides, the diagonals still bisect each other at 90 degrees, so all four outer sides are equal by SSS — forming a Rhombus!"},
                ],
            },
            {
                "mode": "ACTIVITY", "badge": "P. 104–105",
                "title": "Joining Triangles: Equilateral, Isosceles & Scalene",
                "sub": "1. Two equilateral (8 cm).  2. Two isosceles (8, 8, 6 cm).  3. Two scalene (6, 9, 12 cm). What quadrilaterals are formed?",
                "diag": "geom_scene", "diag_title": "Joining Two Congruent Triangles",
                "diag_data": {
                    "segs": quad_segs([[90, 190], [215, 90], [340, 190], [215, 290]], "#4ade80", [1, 1, 1, 1]) + [
                        {"a": [215, 90], "b": [215, 290], "col": "#fbbf24", "lw": 2, "len": "8 cm", "lx": 20, "ly": 0},
                    ],
                    "pts": [
                        {"x": 90, "y": 190, "lbl": "8 cm", "dx": -22, "dy": -40},
                        {"x": 340, "y": 190, "lbl": "8 cm", "dx": 22, "dy": -40},
                    ],
                    "notes": [["Equilateral → Rhombus | Isosceles → Rhombus/Kite/||gm | Scalene → Kite/||gm", "#fde047"]]
                },
                "rows": [
                    {"tag": "1. EQUILATERAL (8 cm)", "col": "#38bdf8", "text": "All 4 outer sides = 8 cm (angles 60°, 120°, 60°, 120°) ⇒ Rhombus!", "speak": "On pages 104–105, joining two 8-centimetre equilateral triangles along a side gives four equal 8-centimetre sides — a Rhombus!"},
                    {"tag": "2. ISOSCELES (8, 8, 6)", "col": "#fde047", "text": "Join along 6 cm → all sides 8 cm (Rhombus). Join along 8 cm → either adjacent sides (8,8 & 6,6) = Kite, or opposite sides (8,8 & 6,6) = Parallelogram!", "speak": "Joining two 8, 8, 6 isosceles triangles along the 6-centimetre base gives a rhombus; joining along an 8-centimetre side gives either a kite or a parallelogram!"},
                    {"tag": "3. SCALENE (6, 9, 12)", "col": "#4ade80", "text": "Matching equal sides in same orientation gives a Kite (adjacent pairs 6,6 & 9,9); flipping orientation gives a Parallelogram (opposite sides equal)!", "speak": "Joining two 6, 9, 12 scalene triangles along any equal side gives either a kite when oriented symmetrically, or a parallelogram when flipped!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 105 §4.6",
                "title": "4.6 Kite: Definition & Proof of Property 1",
                "sub": "Kite: quadrilateral ABCD with AB = BC and CD = DA. Show diagonal BD bisects ∠ABC & ∠ADC and is ⊥ bisector of AC.",
                "diag": "geom_scene", "diag_title": "Kite ABCD: ΔADB ≅ ΔCDB & ΔAOB ≅ ΔCOB",
                "diag_data": {
                    "fills": [
                        {"pts": [KT_A, KT_B, KT_D], "col": "rgba(56,189,248,0.20)"},
                        {"pts": [KT_C, KT_B, KT_D], "col": "rgba(74,222,128,0.20)"},
                    ],
                    "segs": quad_segs([KT_A, KT_B, KT_C, KT_D], "#38bdf8", [2, 2, 1, 1]) + [
                        {"a": KT_A, "b": KT_C, "col": "#fbbf24", "lw": 2},
                        {"a": KT_B, "b": KT_D, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "rights": [{"v": KT_O, "p1": KT_A, "p2": KT_D}],
                    "pts": [
                        {"x": KT_A[0], "y": KT_A[1], "lbl": "A", "dx": -14, "dy": 0},
                        {"x": KT_B[0], "y": KT_B[1], "lbl": "B", "dx": 0, "dy": 14},
                        {"x": KT_C[0], "y": KT_C[1], "lbl": "C", "dx": 14, "dy": 0},
                        {"x": KT_D[0], "y": KT_D[1], "lbl": "D", "dx": 0, "dy": -14},
                        {"x": KT_O[0], "y": KT_O[1], "lbl": "O", "dx": 12, "dy": -14, "col": "#fde047"},
                    ],
                    "notes": [["BD bisects ∠B & ∠D, and BD ⊥ bisects AC (AO = OC, ∠AOB = 90°)", "#4ade80"]]
                },
                "rows": [
                    {"tag": "PART (i): BISECT ∠s", "col": "#38bdf8", "text": "In ΔABD & ΔCBD: AB=CB, AD=CD (Given), BD=BD (Common) ⇒ ΔABD ≅ ΔCBD (SSS). ∴ ∠ABD=∠CBD & ∠ADB=∠CDB (CPCT) — BD bisects ∠B & ∠D!", "speak": "In Section 4.6, a kite has two pairs of equal adjacent sides: AB equals BC and CD equals DA. First, triangles ABD and CBD are congruent by SSS, so by CPCT, BD bisects angles ABC and ADC!"},
                    {"tag": "PART (ii): ⊥ BISECTOR", "col": "#4ade80", "text": "In ΔAOB & ΔCOB: AB=CB, ∠ABO=∠CBO (Proved), BO=BO ⇒ ΔAOB ≅ ΔCOB (SAS). ∴ AO=OC & ∠AOB=∠COB=90° (CPCT + linear pair)!", "speak": "Next, in triangles AOB and COB, AB equals CB, angle ABO equals angle CBO, and BO is common — so they are congruent by SAS! By CPCT, AO equals OC and angles AOB and COB are 90 degrees each!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 106–107",
                "title": "Trapezium & Isosceles Trapezium (Properties 1 & 2)",
                "sub": "Trapezium: at least one pair of parallel opposite sides. Isosceles trapezium: non-parallel sides equal ⇒ base angles equal!",
                "diag": "geom_scene", "diag_title": "Isosceles Trapezium UVWX (UX = VW, XW || UV)",
                "diag_data": {
                    "segs": quad_segs([TR_S, TR_R, TR_Q, TR_P], "#38bdf8", [0, 1, 0, 1], [True, False, True, False]) + [
                        {"a": TR_P, "b": [TR_P[0], TR_S[1]], "col": "#fbbf24", "lw": 2, "dash": [5, 5]},
                        {"a": TR_Q, "b": [TR_Q[0], TR_R[1]], "col": "#fbbf24", "lw": 2, "dash": [5, 5]},
                    ],
                    "rights": [{"v": [TR_P[0], TR_S[1]], "p1": TR_P, "p2": TR_R}, {"v": [TR_Q[0], TR_R[1]], "p1": TR_Q, "p2": TR_S}],
                    "pts": [
                        {"x": TR_S[0], "y": TR_S[1], "lbl": "U", "dx": -14, "dy": 10},
                        {"x": TR_R[0], "y": TR_R[1], "lbl": "V", "dx": 14, "dy": 10},
                        {"x": TR_Q[0], "y": TR_Q[1], "lbl": "W", "dx": 14, "dy": -10},
                        {"x": TR_P[0], "y": TR_P[1], "lbl": "X", "dx": -14, "dy": -10},
                        {"x": TR_P[0], "y": TR_S[1], "lbl": "Y", "dx": 0, "dy": 14, "col": "#fde047"},
                        {"x": TR_Q[0], "y": TR_R[1], "lbl": "Z", "dx": 0, "dy": 14, "col": "#fde047"},
                    ],
                    "notes": [["XWZY is a Rectangle ⇒ XY = WZ; ΔUXY ≅ ΔVWZ (RHS) ⇒ ∠U = ∠V!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "TRAPEZIUM PROP. 1", "col": "#38bdf8", "text": "In trapezium PQRS with PQ || SR: ∠S + ∠P = 180° and ∠R + ∠Q = 180° (Co-interior angles on same side of transversal).", "speak": "A trapezium has at least one pair of parallel opposite sides. By co-interior angles, each pair of angles along a non-parallel side sums to 180 degrees."},
                    {"tag": "ISOSCELES PROOF", "col": "#fde047", "text": "In isosceles trapezium UVWX (UV||XW, UX=VW): drop XY ⊥ UV & WZ ⊥ UV. Since all angles of XWZY are 90°, XWZY is a rectangle ⇒ XY = WZ.", "speak": "In an isosceles trapezium, the non-parallel sides UX and VW are equal. Drop perpendiculars XY and WZ to UV; XWZY has four 90-degree angles, so it is a rectangle and XY equals WZ."},
                    {"tag": "PROPERTY 2 (RHS)", "col": "#4ade80", "text": "In right ΔUXY & ΔVWZ: ∠Y=∠Z=90°, UX=VW (Given), XY=WZ (Proved) ⇒ ΔUXY ≅ ΔVWZ (RHS). ∴ ∠U = ∠V (CPCT)! Base angles opposite equal sides are equal!", "speak": "Therefore, right triangles UXY and VWZ are congruent by RHS! By CPCT, base angle U equals base angle V!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 107 FIO Q1–Q2",
                "title": "Figure it Out (p. 107) — Q1 (4 cm Triangles) & Q2 (Kite 6, 8 cm)",
                "sub": "1. Find all sides & angles of the quad from two 4 cm equilateral triangles.  2. Construct a kite whose diagonals are 6 cm and 8 cm.",
                "diag": "geom_scene", "diag_title": "Q1: 4 cm Rhombus & Q2: Kite (6 cm, 8 cm)",
                "diag_data": {
                    "segs": quad_segs([KT_A, KT_B, KT_C, KT_D], "#4ade80", [2, 2, 1, 1]) + [
                        {"a": KT_A, "b": KT_C, "col": "#fbbf24", "lw": 2, "len": "3 cm | 3 cm", "lx": 30, "ly": -14},
                        {"a": KT_B, "b": KT_D, "col": "#38bdf8", "lw": 2, "len": "8 cm", "lx": -24, "ly": 30},
                    ],
                    "rights": [{"v": KT_O, "p1": KT_A, "p2": KT_D}],
                    "pts": [
                        {"x": KT_A[0], "y": KT_A[1], "lbl": "P", "dx": -14, "dy": 0},
                        {"x": KT_B[0], "y": KT_B[1], "lbl": "R", "dx": 0, "dy": 14},
                        {"x": KT_C[0], "y": KT_C[1], "lbl": "Q", "dx": 14, "dy": 0},
                        {"x": KT_D[0], "y": KT_D[1], "lbl": "S", "dx": 0, "dy": -14},
                        {"x": KT_O[0], "y": KT_O[1], "lbl": "T", "dx": 12, "dy": -12, "col": "#fde047"},
                    ],
                    "notes": [["Q1: All sides 4 cm; angles 60°, 120°, 60°, 120° | Q2: PQ=6 cm, ⊥ bisector RS=8 cm", "#fde047"]]
                },
                "rows": [
                    {"tag": "Q1 (4 cm EQUILATERAL)", "col": "#38bdf8", "text": "All 4 sides = 4 cm (Rhombus). Angles of equilateral triangles = 60° each ⇒ two opposite angles = 60°, and the joined angles = 60° + 60° = 120° each!", "speak": "In Figure it Out page 107, Question 1: joining two 4-centimetre equilateral triangles gives a rhombus with all sides 4 centimetres, and interior angles 60, 120, 60, and 120 degrees."},
                    {"tag": "Q2 (KITE: 6 & 8 cm)", "col": "#4ade80", "text": "Draw PQ = 6 cm and its perpendicular bisector through T (PT = TQ = 3 cm). Choose unequal parts on the ⊥ bisector summing to 8 cm (e.g., TS = 2.5 cm, TR = 5.5 cm). Join PRQS!", "speak": "In Question 2, to construct a kite with diagonals 6 and 8 centimetres: draw PQ equal to 6 centimetres and its perpendicular bisector at T. Mark S and R on the bisector at unequal distances from T summing to 8 centimetres, then join PRQS!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 107 FIO Q3",
                "title": "Figure it Out (p. 107) — Q3: Remaining Angles in Trapeziums",
                "sub": "3. Find the remaining angles in the following trapeziums: (i) PQ||RS with ∠P = 135°, ∠Q = 105°   (ii) Isosceles ABCD with ∠D = 100°.",
                "diag": "geom_scene", "diag_title": "Trapezium Q3(i) & Isosceles Trapezium Q3(ii)",
                "diag_data": {
                    "segs": quad_segs([TR_S, TR_R, TR_Q, TR_P], "#38bdf8", [0, 1, 0, 1], [True, False, True, False]),
                    "arcs": [
                        {"v": TR_P, "p1": TR_S, "p2": TR_Q, "r": 26, "lbl": "100°", "col": "#fbbf24"},
                        {"v": TR_S, "p1": TR_R, "p2": TR_P, "r": 26, "lbl": "80°", "col": "#4ade80"},
                        {"v": TR_R, "p1": TR_Q, "p2": TR_S, "r": 26, "lbl": "80°", "col": "#4ade80"},
                    ],
                    "pts": [
                        {"x": TR_S[0], "y": TR_S[1], "lbl": "A", "dx": -14, "dy": 10},
                        {"x": TR_R[0], "y": TR_R[1], "lbl": "B", "dx": 14, "dy": 10},
                        {"x": TR_Q[0], "y": TR_Q[1], "lbl": "C", "dx": 14, "dy": -10},
                        {"x": TR_P[0], "y": TR_P[1], "lbl": "D", "dx": -14, "dy": -10},
                    ],
                    "notes": [["(i) ∠S = 45°, ∠R = 75°  |  (ii) ∠A = 80°, ∠B = 80°, ∠C = 100°", "#4ade80"]]
                },
                "rows": [
                    {"tag": "PART (i)", "col": "#38bdf8", "text": "Since PQ || RS: ∠S + 135° = 180° ⇒ ∠S = 45°; ∠R + 105° = 180° ⇒ ∠R = 75° (Co-interior angles = 180°).", "speak": "In Question 3 part (i), since the top and bottom sides are parallel, co-interior angles sum to 180 degrees: 180 minus 135 equals 45 degrees, and 180 minus 105 equals 75 degrees!"},
                    {"tag": "PART (ii) ISOSCELES", "col": "#4ade80", "text": "Given AB || DC, AD = BC, and ∠D = 100°. ∠A = 180° − 100° = 80° (Co-interior). Since isosceles trapezium, ∠B = ∠A = 80°, and ∠C = 180° − 80° = 100°.", "speak": "In part (ii), AD equals BC makes it an isosceles trapezium! Given angle D is 100 degrees, co-interior angle A is 80 degrees. By Property 2, angle B equals angle A equals 80 degrees, so angle C is 100 degrees!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 107 FIO Q4",
                "title": "Figure it Out (p. 107) — Q4: Venn Diagram & Relationships (i)–(iii)",
                "sub": "4. Draw a Venn diagram for parallelograms, kites, rhombuses, rectangles, squares. Answer (i) kite & parallelogram, (ii) kite & rectangle, (iii) kite vs rhombus.",
                "diag": "venn_quads", "diag_title": "Venn Diagram of Special Quadrilaterals",
                "diag_data": {"footer": "(i) Rhombus & Square  |  (ii) Yes, a Square! (Wait: check note)  |  (iii) Rhombus ⊂ Kite"},
                "rows": [
                    {"tag": "(i) KITE & ||GM", "col": "#38bdf8", "text": "A quadrilateral that is both a kite (adjacent pairs equal) and a parallelogram (opposite sides equal) has ALL 4 sides equal ⇒ Rhombus (and Square)!", "speak": "In Question 4 part (i): a quadrilateral that is both a kite and a parallelogram must have all four sides equal, so it is a Rhombus (which also includes Squares)!"},
                    {"tag": "(ii) KITE & RECTANGLE", "col": "#fde047", "text": "A Square has all 4 sides equal (so it is a kite) AND all 4 angles 90° (so it is a rectangle)! Note: NCERT key says 'No' for non-square rectangles, whereas a Square IS both!", "speak": "In part (ii): can a quadrilateral be both a kite and a rectangle? Yes — a Square! A non-square rectangle cannot be a kite, which is why the answer key notes No, but a square satisfies both definitions!"},
                    {"tag": "(iii) KITE VS RHOMBUS", "col": "#4ade80", "text": "No, every kite is NOT a rhombus (kite can have unequal pairs like 6 cm & 9 cm). Rather, every rhombus is a kite (Rhombus ⊂ Kite)!", "speak": "In part (iii): No, not every kite is a rhombus, because a kite's two pairs of adjacent sides can have different lengths. Instead, every rhombus is a special kite!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 107 FIO Q5",
                "title": "Figure it Out (p. 107) — Q5: Rectangles PAIR and RODS",
                "sub": "5. If PAIR and RODS are two rectangles, find ∠IOD. (Given ∠ARO = 30° inside rectangle PAIR).",
                "diag": "geom_scene", "diag_title": "Overlapping Rectangles PAIR & RODS",
                "diag_data": {
                    "segs": quad_segs([[90, 230], [90, 80], [290, 80], [290, 230]], "#38bdf8") +
                            quad_segs([[90, 230], [290, 120], [360, 240], [160, 350]], "#fbbf24"),
                    "arcs": [
                        {"v": [90, 230], "p1": [290, 230], "p2": [290, 120], "r": 36, "lbl": "30°", "col": "#4ade80"},
                        {"v": [290, 120], "p1": [290, 230], "p2": [360, 240], "r": 26, "lbl": "30°", "col": "#fde047"},
                    ],
                    "pts": [
                        {"x": 90, "y": 230, "lbl": "R", "dx": -14, "dy": 0},
                        {"x": 90, "y": 80, "lbl": "P", "dx": -14, "dy": -10},
                        {"x": 290, "y": 80, "lbl": "A", "dx": 14, "dy": -10},
                        {"x": 290, "y": 230, "lbl": "I", "dx": 12, "dy": 14},
                        {"x": 290, "y": 120, "lbl": "O", "dx": 14, "dy": -6, "col": "#fde047"},
                        {"x": 360, "y": 240, "lbl": "D", "dx": 14, "dy": 0},
                        {"x": 160, "y": 350, "lbl": "S", "dx": -14, "dy": 10},
                    ],
                    "notes": [["∠ROI = 60°, ∠ROD = 90° ⇒ ∠IOD = 90° − 60° = 30°!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "PAIR and RODS are rectangles; ∠ORI = 30° (shown as ∠ARO = 30°). In rectangle PAIR, ∠R = ∠I = 90°.", "speak": "Let us solve Question 5 cleanly for full marks! PAIR and RODS are rectangles, and angle ORI is 30 degrees."},
                    {"tag": "STEP 1: IN ΔROI", "col": "#38bdf8", "text": "In right ΔROI: ∠RIO = 90° and ∠ORI = 30°. By angle sum of triangle, ∠ROI = 180° − (90° + 30°) = 60°.", "speak": "In right triangle ROI, angle RIO is 90 degrees and angle ORI is 30 degrees, so angle ROI is 180 minus 120 equals 60 degrees."},
                    {"tag": "STEP 2: IN RECT. RODS", "col": "#4ade80", "text": "In rectangle RODS, ∠ROD = 90°. Since ∠ROD = ∠ROI + ∠IOD ⇒ 90° = 60° + ∠IOD ⇒ ∠IOD = 30°!", "speak": "Now in rectangle RODS, corner angle ROD is 90 degrees! Subtracting angle ROI (60 degrees) from 90 degrees gives angle IOD equals 30 degrees!"},
                ],
            },
        ],
    },

    4: {
        "title": "ADVANCED PROOFS (Q6–Q11), SUMMARY & PUZZLE TIME",
        "dir": ROOT / "videos" / "maths8_ch4_part4_16x9",
        "slides": [
            {
                "mode": "EXERCISE", "badge": "P. 108 FIO Q6",
                "title": "Figure it Out (p. 108) — Q6: Square With Diagonal 6 cm (No Protractor)",
                "sub": "6. Construct a square with diagonal 6 cm without using a protractor.",
                "diag": "geom_scene", "diag_title": "Compass-Only Square (Diagonal AB = 6 cm)",
                "diag_data": {
                    "segs": quad_segs([SQ_A, SQ_B, SQ_C, SQ_D], "#4ade80", [1, 1, 1, 1]) + [
                        {"a": SQ_A, "b": SQ_C, "col": "#fbbf24", "lw": 2.5, "len": "3 | 3 cm", "lx": 35, "ly": -20},
                        {"a": SQ_B, "b": SQ_D, "col": "#38bdf8", "lw": 2.5},
                    ],
                    "rights": [{"v": SQ_O, "p1": SQ_B, "p2": SQ_C}],
                    "pts": [
                        {"x": SQ_A[0], "y": SQ_A[1], "lbl": "A", "dx": -14, "dy": 12},
                        {"x": SQ_B[0], "y": SQ_B[1], "lbl": "C", "dx": -14, "dy": -12},
                        {"x": SQ_C[0], "y": SQ_C[1], "lbl": "B", "dx": 14, "dy": -12},
                        {"x": SQ_D[0], "y": SQ_D[1], "lbl": "D", "dx": 14, "dy": 12},
                        {"x": SQ_O[0], "y": SQ_O[1], "lbl": "O", "dx": 0, "dy": 18, "col": "#fde047"},
                    ],
                    "notes": [["Compass ⊥ bisector gives 90° without a protractor!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "STEP 1", "col": "#38bdf8", "text": "Draw diagonal AB = 6 cm using a ruler.", "speak": "Welcome to Part 4 of Chapter 4! Let us solve Question 6 on page 108: construct a square with diagonal 6 centimetres without a protractor. First, draw AB equal to 6 centimetres."},
                    {"tag": "STEP 2 (COMPASS)", "col": "#fde047", "text": "With radius > 3 cm, draw arcs above & below AB from A and B to construct the perpendicular bisector of AB, meeting AB at midpoint O.", "speak": "Second, using a compass with radius more than half of AB, draw intersecting arcs above and below to construct the perpendicular bisector through midpoint O."},
                    {"tag": "STEP 3 & JOIN", "col": "#4ade80", "text": "With centre O and radius OA = 3 cm, cut arcs at C and D on the perpendicular bisector. Join AC, CB, BD, DA. ACBD is the required square!", "speak": "Third, cut arcs OC and OD equal to 3 centimetres along the perpendicular bisector, and join ACBD. Since diagonals are equal and bisect at 90 degrees, ACBD is the exact square!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 108 FIO Q7",
                "title": "Figure it Out (p. 108) — Q7: Midpoint Quadrilateral UVWX in Square CASE",
                "sub": "7. CASE is a square. Points U, V, W, X are the midpoints of its sides. Prove UVWX is a square + Fig. (b) tilted inner square.",
                "diag": "geom_scene", "diag_title": "Square UVWX Inscribed in Square CASE",
                "diag_data": {
                    "segs": quad_segs([SQ_A, SQ_B, SQ_C, SQ_D], "#38bdf8") +
                            quad_segs([[215, 90], [315, 190], [215, 290], [115, 190]], "#4ade80", [1, 1, 1, 1]),
                    "rights": [{"v": [215, 90], "p1": [315, 190], "p2": [115, 190]}],
                    "pts": [
                        {"x": SQ_B[0], "y": SQ_B[1], "lbl": "C", "dx": -14, "dy": -12},
                        {"x": SQ_C[0], "y": SQ_C[1], "lbl": "A", "dx": 14, "dy": -12},
                        {"x": SQ_D[0], "y": SQ_D[1], "lbl": "S", "dx": 14, "dy": 12},
                        {"x": SQ_A[0], "y": SQ_A[1], "lbl": "E", "dx": -14, "dy": 12},
                        {"x": 215, "y": 90, "lbl": "U", "dx": 0, "dy": -14, "col": "#fde047"},
                        {"x": 315, "y": 190, "lbl": "X", "dx": 14, "dy": 0, "col": "#fde047"},
                        {"x": 215, "y": 290, "lbl": "W", "dx": 0, "dy": 14, "col": "#fde047"},
                        {"x": 115, "y": 190, "lbl": "V", "dx": -14, "dy": 0, "col": "#fde047"},
                    ],
                    "notes": [["4 corner Δs ≅ by SAS ⇒ UV=VX=XW=WU & each ∠ = 180°−45°−45° = 90°!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "EQUAL SIDES (SAS)", "col": "#38bdf8", "text": "U, V, W, X are midpoints of equal sides of square CASE ⇒ CU = CV = EV = EW = SW = SX = AX = AU, with 90° corners. By SAS, all 4 corner triangles are congruent ⇒ UV = VW = WX = XU (CPCT)!", "speak": "In Question 7, U, V, W, X are midpoints of the equal sides of square CASE. All four corner right triangles have equal legs, so they are congruent by SAS! Hence all four sides of UVWX are equal."},
                    {"tag": "90° ANGLES", "col": "#fde047", "text": "In isosceles right ΔCUV (∠C=90°, CU=CV), base angles = 45°. At V, 45° + ∠UVW + 45° = 180° (Linear line) ⇒ ∠UVW = 90°! All 4 angles = 90° ⇒ UVWX is a Square!", "speak": "Each corner triangle is isosceles right-angled, so its acute angles are 45 degrees. Along each straight side, 45 plus the inner angle plus 45 equals 180, making every angle of UVWX equal to 90 degrees! Thus UVWX is a square."},
                    {"tag": "FIG. (b) TILTED", "col": "#4ade80", "text": "Taking equal segments (not midpoints) along each side in cyclic order also gives 4 congruent corner triangles (SAS) and ∠ = 180° − (α + 90° − α) = 90°, forming a tilted inner square!", "speak": "For Figure (b), marking any equal distance from each corner in cyclic order also creates four congruent right triangles, giving a tilted square inside!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 108 FIO Q8",
                "title": "Figure it Out (p. 108) — Q8: 4 Equal Sides & One 90° Angle",
                "sub": "8. If a quadrilateral has four equal sides and one angle of 90°, will it be a square? Find the answer using geometric reasoning as well as by construction and measurement.",
                "diag": "geom_scene", "diag_title": "Rhombus With One 90° Angle ⇒ Square",
                "diag_data": {
                    "segs": quad_segs([SQ_A, SQ_B, SQ_C, SQ_D], "#4ade80", [1, 1, 1, 1]),
                    "rights": [{"v": SQ_A, "p1": SQ_B, "p2": SQ_D}],
                    "pts": [
                        {"x": SQ_A[0], "y": SQ_A[1], "lbl": "A (90°)", "dx": -22, "dy": 12},
                        {"x": SQ_B[0], "y": SQ_B[1], "lbl": "B", "dx": -14, "dy": -12},
                        {"x": SQ_C[0], "y": SQ_C[1], "lbl": "C", "dx": 14, "dy": -12},
                        {"x": SQ_D[0], "y": SQ_D[1], "lbl": "D", "dx": 14, "dy": 12},
                    ],
                    "notes": [["Rhombus + ∠A=90° ⇒ ∠C=90° (opp), ∠B=∠D=180°−90°=90° ⇒ Square!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "Quadrilateral ABCD has all 4 sides equal (AB=BC=CD=DA) and ∠A = 90°.", "speak": "In Question 8: a quadrilateral has four equal sides and one angle equal to 90 degrees."},
                    {"tag": "PROOF", "col": "#38bdf8", "text": "Since all 4 sides are equal, ABCD is a rhombus. In a rhombus: 1) Opposite angles are equal ⇒ ∠C = ∠A = 90°. 2) Adjacent angles are supplementary ⇒ ∠B = ∠D = 180° − 90° = 90°.", "speak": "Because all four sides are equal, it is a rhombus. In a rhombus, opposite angles are equal, so the opposite angle is also 90 degrees; and adjacent angles sum to 180 degrees, making the other two angles 90 degrees each!"},
                    {"tag": "CONCLUSION", "col": "#4ade80", "text": "Yes! All 4 sides are equal and all 4 angles are 90°, so it MUST be a square!", "speak": "Therefore, all four angles are 90 degrees and all four sides are equal — so it is definitely a square!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 108 FIO Q9",
                "title": "Figure it Out (p. 108) — Q9: Opposite Sides Equal ⇒ Parallelogram",
                "sub": "9. What type of a quadrilateral is one in which the opposite sides are equal? Justify your answer. Hint: Draw a diagonal and check for congruent triangles.",
                "diag": "geom_scene", "diag_title": "ΔABC ≅ ΔCDA (SSS) ⇒ AB || CD & BC || AD",
                "diag_data": {
                    "fills": [
                        {"pts": [PA_A, PA_B, PA_C], "col": "rgba(56,189,248,0.20)"},
                        {"pts": [PA_A, PA_D, PA_C], "col": "rgba(74,222,128,0.20)"},
                    ],
                    "segs": quad_segs([PA_A, PA_B, PA_C, PA_D], "#f8fafc", [2, 1, 2, 1]) + [
                        {"a": PA_A, "b": PA_C, "col": "#fbbf24", "lw": 2.5},
                    ],
                    "pts": [
                        {"x": PA_A[0], "y": PA_A[1], "lbl": "B", "dx": -14, "dy": 10},
                        {"x": PA_B[0], "y": PA_B[1], "lbl": "C", "dx": 14, "dy": 10},
                        {"x": PA_C[0], "y": PA_C[1], "lbl": "D", "dx": 14, "dy": -10},
                        {"x": PA_D[0], "y": PA_D[1], "lbl": "A", "dx": -14, "dy": -10},
                    ],
                    "notes": [["Equal alternate interior angles (CPCT) ⇒ both pairs || ⇒ Parallelogram!", "#4ade80"]]
                },
                "rows": [
                    {"tag": "GIVEN & CONST.", "col": "#f8fafc", "text": "Quadrilateral ABCD with AB = CD and BC = AD. Join diagonal AC.", "speak": "In Question 9, opposite sides AB equals CD and BC equals AD. Draw diagonal AC."},
                    {"tag": "SSS CONGRUENCE", "col": "#38bdf8", "text": "In ΔABC & ΔCDA: AB = CD (Given), BC = DA (Given), AC = CA (Common) ⇒ ΔABC ≅ ΔCDA (SSS).", "speak": "In triangles ABC and CDA, AB equals CD, BC equals DA, and AC is common, so they are congruent by SSS!"},
                    {"tag": "PARALLEL & ANS", "col": "#4ade80", "text": "By CPCT, ∠BAC = ∠DCA (Alternate interior angles ⇒ AB || CD) and ∠BCA = ∠DAC (Alternate angles ⇒ BC || AD). Hence ABCD is a Parallelogram!", "speak": "By CPCT, alternate interior angles are equal, proving AB is parallel to CD and BC is parallel to AD. Therefore, the quadrilateral must be a parallelogram!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 108 TRY THIS",
                "title": "Figure it Out (p. 108) — Q10: Concave Quadrilateral Angle Sum",
                "sub": "10. Will the sum of the angles in a quadrilateral such as the following one (non-convex ABDC) also be 360°? Justify.",
                "diag": "geom_scene", "diag_title": "Concave Quad ABDC Split by Diagonal BD",
                "diag_data": {
                    "fills": [
                        {"pts": [[100, 300], [215, 70], [215, 220]], "col": "rgba(56,189,248,0.22)"},
                        {"pts": [[330, 300], [215, 70], [215, 220]], "col": "rgba(74,222,128,0.22)"},
                    ],
                    "segs": quad_segs([[100, 300], [215, 70], [330, 300], [215, 220]], "#f8fafc") + [
                        {"a": [215, 70], "b": [215, 220], "col": "#fbbf24", "lw": 2.5},
                    ],
                    "pts": [
                        {"x": 100, "y": 300, "lbl": "A", "dx": -14, "dy": 10},
                        {"x": 215, "y": 70, "lbl": "B", "dx": 0, "dy": -14},
                        {"x": 330, "y": 300, "lbl": "C", "dx": 14, "dy": 10},
                        {"x": 215, "y": 220, "lbl": "D (reflex)", "dx": 0, "dy": 22, "col": "#fde047"},
                    ],
                    "notes": [["Sum(ΔABD) + Sum(ΔBDC) = 180° + 180° = 360° (even with reflex ∠D!)", "#4ade80"]]
                },
                "rows": [
                    {"tag": "CONSTRUCTION", "col": "#38bdf8", "text": "Join the internal diagonal BD connecting vertex B to reflex vertex D, splitting concave quad ABDC into ΔABD and ΔBDC.", "speak": "In Question 10 Try This, we have a concave quadrilateral ABDC with an inward reflex angle at D. Join the internal diagonal BD to split it into triangles ABD and BDC."},
                    {"tag": "ANGLE SUM", "col": "#4ade80", "text": "Yes! Sum of angles of ΔABD = 180°, sum of angles of ΔBDC = 180°. Adding them gives ∠A + ∠B + ∠C + reflex ∠D = 180° + 180° = 360°!", "speak": "Both triangles lie inside the quadrilateral, so their six angles add up to the four interior angles of ABDC — giving 180 plus 180 equals 360 degrees!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 108–109 Q11(i–iv)",
                "title": "Figure it Out (p. 108–109) — Q11 (i)–(iv): True or False?",
                "sub": "11. State whether true or false & justify: (i) Equal bisecting diagonals ⇒ square. (ii) 3 right angles ⇒ rectangle. (iii) Bisecting diagonals ⇒ ||gm. (iv) Perpendicular diagonals ⇒ rhombus.",
                "diag": "doc_3d_cards", "diag_title": "Q11 (i)–(iv) Verdict Cards",
                "diag_data": {
                    "cards": [
                        {"era": "(i) FALSE", "title": "Equal & Bisecting Diagonals", "detail": "Gives a Rectangle (not necessarily a Square unless angle = 90°).", "col": "#fb7185"},
                        {"era": "(ii) TRUE", "title": "Three Right Angles", "detail": "4th angle = 360° − 270° = 90° ⇒ all angles 90° ⇒ Rectangle!", "col": "#4ade80"},
                        {"era": "(iii) TRUE  |  (iv) FALSE", "title": "Bisecting vs Perpendicular", "detail": "(iii) Opp sides ≅ by SAS ⇒ ||gm. (iv) Kite also has ⊥ diagonals!", "col": "#fbbf24"},
                    ],
                    "footer": "Counterexamples disprove false statements instantly!"
                },
                "rows": [
                    {"tag": "(i) FALSE", "col": "#fb7185", "text": "False! Equal bisecting diagonals form a Rectangle; for a Square they must ALSO be perpendicular (90°).", "speak": "In Question 11: statement (i) is False. Equal bisecting diagonals guarantee a rectangle, not a square — a square also needs 90 degrees between diagonals."},
                    {"tag": "(ii) TRUE", "col": "#4ade80", "text": "True! Since angle sum = 360°, 4th angle = 360° − 270° = 90°. All 4 angles = 90° ⇒ Rectangle.", "speak": "Statement (ii) is True: the fourth angle must be 360 minus 270 equals 90 degrees, making it a rectangle."},
                    {"tag": "(iii) TRUE", "col": "#4ade80", "text": "True! Equal bisecting halves + vertically opposite angles give ΔAOB ≅ ΔCOD (SAS) ⇒ opposite sides equal ⇒ Parallelogram.", "speak": "Statement (iii) is True: if diagonals bisect each other, opposite triangles are congruent by SAS, so opposite sides are equal — a parallelogram!"},
                    {"tag": "(iv) FALSE", "col": "#fb7185", "text": "False! A Kite (or general quad with ⊥ diagonals) also has perpendicular diagonals without all sides equal.", "speak": "Statement (iv) is False: a kite also has perpendicular diagonals, yet it need not be a rhombus!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 109 FIO Q11(v–vii)",
                "title": "Figure it Out (p. 109) — Q11 (v)–(vii): True or False?",
                "sub": "11. State whether true or false & justify: (v) Opposite angles equal ⇒ parallelogram. (vi) All angles equal ⇒ rectangle. (vii) Isosceles trapeziums are parallelograms.",
                "diag": "doc_3d_cards", "diag_title": "Q11 (v)–(vii) Verdict Cards",
                "diag_data": {
                    "cards": [
                        {"era": "(v) TRUE", "title": "Opposite Angles Equal", "detail": "2x + 2y = 360° ⇒ x + y = 180° (co-interior) ⇒ both pairs || ⇒ Parallelogram!", "col": "#4ade80"},
                        {"era": "(vi) TRUE", "title": "All Angles Equal", "detail": "4x = 360° ⇒ x = 90° each ⇒ Rectangle!", "col": "#4ade80"},
                        {"era": "(vii) FALSE", "title": "Isosceles Trapezium", "detail": "Only ONE pair of opposite sides is parallel; the equal legs are not parallel!", "col": "#fb7185"},
                    ],
                    "footer": "Every property proved straight from 360° angle sum & transversals!"
                },
                "rows": [
                    {"tag": "(v) TRUE", "col": "#4ade80", "text": "True! Let opposite angles be x, x and y, y. Then 2x + 2y = 360° ⇒ x + y = 180° (co-interior angles) ⇒ both pairs of opposite sides are parallel ⇒ Parallelogram!", "speak": "Statement (v) is True: if opposite angles are x, x and y, y, then 2x plus 2y equals 360, so x plus y equals 180 — making both pairs of opposite sides parallel!"},
                    {"tag": "(vi) TRUE", "col": "#4ade80", "text": "True! If all 4 angles equal x, then 4x = 360° ⇒ x = 90° each ⇒ Rectangle!", "speak": "Statement (vi) is True: four equal angles summing to 360 means each angle is 90 degrees, which defines a rectangle."},
                    {"tag": "(vii) FALSE", "col": "#fb7185", "text": "False! In an isosceles trapezium, only one pair of opposite sides is parallel; the other pair of equal sides need NOT be parallel.", "speak": "Statement (vii) is False: in an isosceles trapezium, the two equal non-parallel sides slant inward and are not parallel!"},
                ],
            },
            {
                "mode": "SUMMARY", "badge": "P. 109–111",
                "title": "Chapter 4 Summary & Puzzle Time: Which Quad?",
                "sub": "Complete hierarchy of Quadrilaterals (pp. 109–110) and Paper-Folding Puzzle Time (p. 111).",
                "diag": "venn_quads", "diag_title": "Master Quadrilateral Hierarchy & Puzzle",
                "diag_data": {"footer": "Paper-folding p.111: 4) Rhombus | 5) Concentric Rhombuses | 6) 45° fold → Square!"},
                "rows": [
                    {"tag": "HIERARCHY", "col": "#38bdf8", "text": "Angle sum = 360°. Trapezium (≥1 pair ||) ⊃ Parallelogram (2 pairs ||) ⊃ Rectangle (90°s) & Rhombus (all sides =) ⊃ Square; Kite ⊃ Rhombus.", "speak": "Let us wrap up with the Chapter 4 Summary on pages 109–110! Every quadrilateral's angles sum to 360 degrees. Parallelogram sits inside Trapezium; Rectangle and Rhombus overlap at Square; and Rhombus sits inside Kite!"},
                    {"tag": "PUZZLE TIME (P. 111)", "col": "#4ade80", "text": "Quarter-fold paper + triangular crease: 4) Unfolding forms a Rhombus (4 equal slant creases, ⊥ axes)! 5) Multiple parallel creases form nested Rhombuses. 6) Crease at 45° (equal legs) forms a Square!", "speak": "And in Puzzle Time 'Which Quad?' on page 111: folding a paper in quarters and creasing the centre corner opens into a Rhombus! Multiple parallel creases form nested rhombuses, and creasing at 45 degrees with equal legs opens into a Square! Thank you for watching!"},
                ],
            },
        ],
    },
}


async def gen_tts(text: str, out_wav: Path):
    mp3 = out_wav.with_suffix(".mp3")
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(str(mp3))
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(mp3),
            "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB:stop_periods=-1:stop_silence=0.08:stop_threshold=-45dB",
            "-ar", "48000", "-ac", "2", str(out_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    mp3.unlink(missing_ok=True)


async def build_part(part_num: int):
    p = PARTS[part_num]
    pdir = p["dir"]
    pdir.mkdir(parents=True, exist_ok=True)
    wav = pdir / "audio.wav"
    timings_path = pdir / "timings.json"

    segs = []
    t_cur = 0.0
    slides_out = []

    for s_idx, sl in enumerate(p["slides"]):
        sl_t0 = t_cur
        rows_out = []
        for r_idx, row in enumerate(sl["rows"]):
            r_wav = pdir / f"s{s_idx:02d}_r{r_idx:02d}.wav"
            await gen_tts(row["speak"], r_wav)
            d = probe_duration(r_wav)
            rows_out.append({
                "tag": row["tag"],
                "col": row["col"],
                "tagCol": row.get("tagCol", "#38bdf8"),
                "text": row["text"],
                "t0": round(t_cur, 3),
                "t1": round(t_cur + d, 3),
            })
            segs.append(r_wav)
            t_cur += d

            gap = pdir / f"s{s_idx:02d}_g{r_idx:02d}.wav"
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.30", str(gap)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            segs.append(gap)
            t_cur += 0.30

        sp = pdir / f"s{s_idx:02d}_end.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.80", str(sp)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        segs.append(sp)
        t_cur += 0.80

        slides_out.append({
            "mode": sl["mode"],
            "badge": sl["badge"],
            "title": sl["title"],
            "sub": sl["sub"],
            "diag": sl["diag"],
            "diag_title": sl.get("diag_title", ""),
            "diag_data": sl.get("diag_data", {}),
            "t0": round(sl_t0, 3),
            "t1": round(t_cur, 3),
            "rows": rows_out,
        })

    concat_txt = pdir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{x.name}'" for x in segs))
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    dur = probe_duration(wav)
    timings_path.write_text(json.dumps(slides_out, indent=2), encoding="utf-8")

    cut_mp4 = pdir / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={dur:.3f}",
            "-i", str(wav),
            "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(cut_mp4),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    story_js = make_story_js(slides_out, dur, p["title"], part_num)
    (pdir / "story.js").write_text(story_js, encoding="utf-8")

    edit_json = {
        "input": str(cut_mp4),
        "output": str(pdir / "final.mp4"),
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "style": "chalk-talk",
        "story": str(pdir / "story.js"),
        "duration": round(dur, 3),
    }
    (pdir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")
    print(f"[PART {part_num}] Built {len(slides_out)} slides, {dur:.2f}s ({dur/60:.1f} min) -> {pdir}")


async def main():
    parts = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else [1, 2, 3, 4]
    for n in parts:
        await build_part(n)


if __name__ == "__main__":
    asyncio.run(main())
