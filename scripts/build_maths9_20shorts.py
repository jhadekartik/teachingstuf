#!/usr/bin/env python3
"""
Builds and renders 20 vertical 9:16 Shorts (1080x1920, 30fps) for Class 9 Maths Chapters 5-14
(2 Shorts per chapter), using en-IN-PrabhatNeural + silenceremove + live voice-synced Kalam
handwriting + fast custom vector diagrams on a pure #000000 black board.
"""
import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "videos" / "maths9_20shorts"
VOICE = "en-IN-PrabhatNeural"
RATE = "-2%"

SHORTS = [
    # --- CH 5: QUADRILATERALS ---
    {
        "slug": "ch05_s1_angle_sum_360",
        "ch": 5, "pill": "CONCEPT", "badge": "Ch 5 • Quadrilaterals",
        "title": "Why Sum of Angles = 360°?",
        "sub": "Prove Angle Sum Property of a Quadrilateral in 30s!",
        "diag": "quad_diag",
        "diag_title": "Diagonal AC splits ABCD into 2 triangles",
        "rows": [
            {"tag": "GIVEN", "col": "#38bdf8", "text": "Quadrilateral ABCD with diagonal AC.", "speak": "Take any quadrilateral A B C D and draw diagonal A C."},
            {"tag": "STEP 1", "col": "#f8fafc", "text": "In ΔABC: ∠1 + ∠2 + ∠B = 180°  (Angle sum)", "speak": "It splits into two triangles. In triangle A B C, angles sum to 180 degrees."},
            {"tag": "STEP 2", "col": "#f8fafc", "text": "In ΔADC: ∠3 + ∠4 + ∠D = 180°  (Angle sum)", "speak": "In triangle A D C, angles also sum to 180 degrees."},
            {"tag": "ADD", "col": "#fde047", "text": "(∠1+∠3) + ∠B + (∠2+∠4) + ∠D = 180° + 180°", "speak": "Add both equations! Angle 1 plus 3 makes angle A, and angle 2 plus 4 makes angle C."},
            {"tag": "PROVED", "col": "#4ade80", "text": "∠A + ∠B + ∠C + ∠D = 360°  (Full Marks!)", "speak": "So angle A plus B plus C plus D equals 360 degrees. Simple and full marks!"},
        ],
        "caption": "Why Do Angles of a Quadrilateral Always Add Up to 360°? 📐✨ 2-Triangle Proof in 30s! #Class9Maths #Quadrilaterals #MathsShorts #NCERT #Shorts",
    },
    {
        "slug": "ch05_s2_midpoint_theorem",
        "ch": 5, "pill": "THEOREM", "badge": "Ch 5 • Mid-Point Theorem",
        "title": "Mid-Point Theorem Hack",
        "sub": "Line joining midpoints of two sides of a triangle!",
        "diag": "midpoint",
        "diag_title": "D, E are midpoints of AB & AC",
        "rows": [
            {"tag": "GIVEN", "col": "#38bdf8", "text": "In ΔABC, D is midpoint of AB, E is midpoint of AC.", "speak": "In triangle A B C, D and E are midpoints of sides A B and A C."},
            {"tag": "RULE 1", "col": "#fde047", "text": "DE ∥ BC  (Line is always parallel to 3rd side)", "speak": "By Mid-Point Theorem, segment D E is always parallel to the third side B C."},
            {"tag": "RULE 2", "col": "#fde047", "text": "DE = ½ BC  (Length is exactly half of 3rd side)", "speak": "And its length D E is always half of B C."},
            {"tag": "EXAMPLE", "col": "#f8fafc", "text": "If BC = 14 cm, then DE = ½ × 14 = 7 cm!", "speak": "For example, if B C is 14 centimetres, D E is instantly 7 centimetres!"},
            {"tag": "CONVERSE", "col": "#4ade80", "text": "Line from midpoint of 1 side ∥ 2nd bisects 3rd side!", "speak": "Remember the converse too: parallel from one midpoint bisects the other side!"},
        ],
        "caption": "Mid-Point Theorem in 30 Seconds! 🔥 DE ∥ BC & DE = ½ BC — Most Asked Class 9 Theorem! #Class9Maths #MidPointTheorem #Geometry #Shorts",
    },
    # --- CH 6: CIRCLES ---
    {
        "slug": "ch06_s1_chord_bisector",
        "ch": 6, "pill": "THEOREM", "badge": "Ch 6 • Circles",
        "title": "Perpendicular Bisects the Chord",
        "sub": "Why OM ⊥ AB always gives AM = MB!",
        "diag": "chord_perp",
        "diag_title": "Centre O, Chord AB, OM ⊥ AB",
        "rows": [
            {"tag": "GIVEN", "col": "#38bdf8", "text": "Circle with centre O, chord AB, and OM ⊥ AB.", "speak": "Take a circle with centre O, chord A B, and draw O M perpendicular to A B."},
            {"tag": "JOIN", "col": "#f8fafc", "text": "Join OA and OB. Consider ΔOMA and ΔOMB:", "speak": "Join radii O A and O B to form two right triangles."},
            {"tag": "RHS", "col": "#fde047", "text": "∠OMA = ∠OMB = 90°, OA = OB (radii), OM = OM", "speak": "Both have 90 degree angles, hypotenuse O A equals O B as radii, and O M is common."},
            {"tag": "CPCT", "col": "#4ade80", "text": "ΔOMA ≅ ΔOMB (RHS)  ⇒  AM = MB!", "speak": "By R H S congruence, A M equals M B! So a perpendicular from centre bisects the chord!"},
        ],
        "caption": "Perpendicular from Centre Bisects the Chord! ⭕✅ 30-Second RHS Proof for Class 9! #Class9Maths #Circles #GeometryProof #Shorts",
    },
    {
        "slug": "ch06_s2_angle_at_centre",
        "ch": 6, "pill": "EXAM HACK", "badge": "Ch 6 • Circles",
        "title": "Double Angle & Cyclic Quad",
        "sub": "Two circle rules that solve 80% of MCQ & 3-mark sums!",
        "diag": "circle_angle",
        "diag_title": "∠AOB = 2 × ∠ACB  &  ∠A + ∠C = 180°",
        "rows": [
            {"tag": "RULE 1", "col": "#fde047", "text": "Angle at centre = 2 × Angle at remaining circle", "speak": "Rule 1: Angle subtended by an arc at the centre is double the angle at the circle."},
            {"tag": "EX 1", "col": "#f8fafc", "text": "If ∠AOB = 110°, then ∠ACB = 110° / 2 = 55°!", "speak": "So if centre angle A O B is 110 degrees, angle A C B is half, 55 degrees!"},
            {"tag": "RULE 2", "col": "#38bdf8", "text": "Angles in the same segment are ALWAYS equal!", "speak": "Rule 2: Angles in the same segment of a circle are always equal."},
            {"tag": "RULE 3", "col": "#4ade80", "text": "Cyclic Quad: Opposite angles sum to 180°!", "speak": "Rule 3: In a cyclic quadrilateral, opposite angles always add up to 180 degrees!"},
        ],
        "caption": "3 Circle Rules That Solve 80% of Class 9 Exam Questions! 🎯⭕ #Class9Maths #Circles #CyclicQuadrilateral #Shorts",
    },
    # --- CH 7: PROBABILITY ---
    {
        "slug": "ch07_s1_prob_complement",
        "ch": 7, "pill": "CONCEPT", "badge": "Ch 7 • Probability",
        "title": "0 ≤ P(E) ≤ 1 & Complement",
        "sub": "Never lose 1-mark MCQs on Probability!",
        "diag": "prob_bar",
        "diag_title": "Probability Scale: 0 to 1",
        "rows": [
            {"tag": "FORMULA", "col": "#fde047", "text": "P(E) = Favourable Outcomes / Total Outcomes", "speak": "Probability of event E is favourable outcomes divided by total equally likely outcomes."},
            {"tag": "LIMITS", "col": "#38bdf8", "text": "0 ≤ P(E) ≤ 1  (Never negative, never > 1!)", "speak": "Probability is always between 0 and 1. Impossible event is 0, sure event is 1."},
            {"tag": "COMPLEMENT", "col": "#f8fafc", "text": "P(E) + P(not E) = 1  ⇒  P(not E) = 1 − P(E)", "speak": "Probability of E plus probability of not E is always 1."},
            {"tag": "QUICK EX", "col": "#4ade80", "text": "If P(rain) = 0.37, P(no rain) = 1 − 0.37 = 0.63!", "speak": "So if chance of rain is 0.37, chance of no rain is 1 minus 0.37, which is 0.63!"},
        ],
        "caption": "Probability Basics in 30s! 🎲 P(E) + P(not E) = 1 — Never Lose Easy Marks! #Class9Maths #Probability #MathsShorts #Shorts",
    },
    {
        "slug": "ch07_s2_two_dice_trick",
        "ch": 7, "pill": "TRICK", "badge": "Ch 7 • Two Dice",
        "title": "Two Dice Sum Shortcut!",
        "sub": "Find probability of ANY sum (2 to 12) without listing 36 pairs!",
        "diag": "dice_grid",
        "diag_title": "6 × 6 = 36 Outcomes (Sum 7 is Peak = 6/36)",
        "rows": [
            {"tag": "TOTAL", "col": "#38bdf8", "text": "Two dice thrown together ⇒ 6 × 6 = 36 outcomes.", "speak": "When two dice are thrown together, total outcomes are 6 times 6 equals 36."},
            {"tag": "HACK 1", "col": "#fde047", "text": "For Sum S (2 to 7): Count = S − 1", "speak": "Here is the shortcut! For any sum S from 2 to 7, favourable pairs equal S minus 1."},
            {"tag": "HACK 2", "col": "#fde047", "text": "For Sum S (7 to 12): Count = 13 − S", "speak": "And for sum S from 7 to 12, favourable pairs equal 13 minus S."},
            {"tag": "EXAMPLE", "col": "#4ade80", "text": "P(Sum = 7) = 6/36 = 1/6 | P(Sum = 9) = 4/36 = 1/9!", "speak": "So probability of sum 7 is 6 by 36 or 1 by 6, and sum 9 is 4 by 36 or 1 by 9!"},
        ],
        "caption": "Two Dice Probability Trick! 🎲⚡ Find Any Sum in 3 Seconds Without Listing 36 Pairs! #Class9Maths #Probability #DiceTrick #Shorts",
    },
    # --- CH 8: LINEAR EQUATIONS IN TWO VARIABLES ---
    {
        "slug": "ch08_s1_infinite_solutions",
        "ch": 8, "pill": "CONCEPT", "badge": "Ch 8 • Linear Equations",
        "title": "Why Infinitely Many Solutions?",
        "sub": "Difference between 1-variable and 2-variable linear equations!",
        "diag": "line_eq",
        "diag_title": "Every point (x, y) on the line is a solution!",
        "rows": [
            {"tag": "1 VARIABLE", "col": "#38bdf8", "text": "2x + 4 = 0  ⇒  x = −2  (Only 1 unique solution)", "speak": "A linear equation in one variable, like 2x plus 4 equals 0, has only one unique solution."},
            {"tag": "2 VARIABLES", "col": "#fde047", "text": "ax + by + c = 0  has INFINITELY MANY solutions!", "speak": "But in two variables, a x plus b y plus c equals 0 has infinitely many solutions!"},
            {"tag": "WHY?", "col": "#f8fafc", "text": "For 2x + y = 6: x=0⇒y=6, x=1⇒y=4, x=2⇒y=2...", "speak": "Because for every value of x you pick, you get a matching value of y!"},
            {"tag": "GRAPH", "col": "#4ade80", "text": "Every point on the straight line satisfies it!", "speak": "Each pair is a point on a straight line, and a line has infinitely many points!"},
        ],
        "caption": "Why Does ax + by + c = 0 Have Infinitely Many Solutions? 📈 #Class9Maths #LinearEquations #MathsShorts #Shorts",
    },
    {
        "slug": "ch08_s2_intercept_graph",
        "ch": 8, "pill": "EXAM HACK", "badge": "Ch 8 • Graphing Lines",
        "title": "3-Point Line Graph Trick",
        "sub": "Plot ANY linear equation in 20 seconds cleanly!",
        "diag": "intercepts",
        "diag_title": "x-intercept (3,0), y-intercept (0,6) for 2x+y=6",
        "rows": [
            {"tag": "EQUATION", "col": "#38bdf8", "text": "Plot the graph of  2x + y = 6", "speak": "To plot any line like 2x plus y equals 6 fast, use the intercept trick!"},
            {"tag": "PUT x=0", "col": "#f8fafc", "text": "Put x = 0  ⇒  y = 6   → Point A(0, 6) on Y-axis", "speak": "Step 1: Put x equals 0 to get y equals 6. Plot 0 comma 6 on the Y-axis."},
            {"tag": "PUT y=0", "col": "#f8fafc", "text": "Put y = 0  ⇒  2x = 6 ⇒ x = 3  → Point B(3, 0)", "speak": "Step 2: Put y equals 0 to get x equals 3. Plot 3 comma 0 on the X-axis."},
            {"tag": "CHECK", "col": "#4ade80", "text": "Check 3rd point x = 1 ⇒ y = 4 → Join A, B, C!", "speak": "Step 3: Check one middle point like 1 comma 4, then join all three in a straight line!"},
        ],
        "caption": "Plot Any Linear Equation Graph in 20 Seconds! 📊✏️ Intercept + 3rd Point Check! #Class9Maths #Graphing #LinearEquations #Shorts",
    },
    # --- CH 9: AREA & HERON'S FORMULA ---
    {
        "slug": "ch09_s1_herons_formula",
        "ch": 9, "pill": "CONCEPT", "badge": "Ch 9 • Heron's Formula",
        "title": "Triangle Area Without Height!",
        "sub": "Use Heron's Formula when only 3 sides a, b, c are given!",
        "diag": "heron",
        "diag_title": "Sides a = 13, b = 14, c = 15 cm",
        "rows": [
            {"tag": "STEP 1", "col": "#fde047", "text": "Semi-perimeter  s = (a + b + c) / 2", "speak": "When you know all 3 sides of a triangle but not the height, use Heron's formula! First find s, half the perimeter."},
            {"tag": "FORMULA", "col": "#fde047", "text": "Area = √[ s(s − a)(s − b)(s − c) ]", "speak": "Then Area equals square root of s into s minus a, into s minus b, into s minus c."},
            {"tag": "EXAMPLE", "col": "#f8fafc", "text": "Sides 13, 14, 15 ⇒ s = (13+14+15)/2 = 21 cm", "speak": "For sides 13, 14, and 15, s is 21 centimetres."},
            {"tag": "ANSWER", "col": "#4ade80", "text": "Area = √(21 × 8 × 7 × 6) = √7056 = 84 cm²!", "speak": "Plug it in: square root of 21 times 8 times 7 times 6 gives 84 square centimetres!"},
        ],
        "caption": "Find Triangle Area Without Height Using Heron's Formula! 📐🔥 #Class9Maths #HeronsFormula #Area #Shorts",
    },
    {
        "slug": "ch09_s2_equilateral_area",
        "ch": 9, "pill": "DERIVATION", "badge": "Ch 9 • Heron's Formula",
        "title": "Equilateral Δ Area = (√3/4)a²",
        "sub": "Derive the famous formula in 3 lines using Heron!",
        "diag": "equilateral",
        "diag_title": "All 3 sides = a",
        "rows": [
            {"tag": "SIDES", "col": "#38bdf8", "text": "Equilateral triangle: a = b = c = a", "speak": "Let's derive the area of an equilateral triangle of side a using Heron's formula!"},
            {"tag": "FIND s", "col": "#f8fafc", "text": "s = (a + a + a) / 2 = 3a / 2", "speak": "Semi-perimeter s is 3a divided by 2."},
            {"tag": "SUBTRACT", "col": "#f8fafc", "text": "s − a = (3a/2) − a = a / 2  (for all 3 sides!)", "speak": "So s minus a equals a by 2 for all three terms."},
            {"tag": "AREA", "col": "#4ade80", "text": "Area = √[(3a/2)(a/2)³] = (√3 / 4) a²!", "speak": "Taking pairs of a by 2 out of the root gives root 3 by 4 into a squared!"},
        ],
        "caption": "Derive Equilateral Triangle Area = (√3/4)a² in 30 Seconds! ✨📐 #Class9Maths #HeronsFormula #MathsShorts #Shorts",
    },
    # --- CH 10: DATA HANDLING & STATISTICS ---
    {
        "slug": "ch10_s1_bar_vs_histogram",
        "ch": 10, "pill": "CONCEPT", "badge": "Ch 10 • Statistics",
        "title": "Bar Graph vs Histogram!",
        "sub": "Don't mix these up in Class 9 Statistics exams!",
        "diag": "histogram",
        "diag_title": "Gaps in Bar Graph vs Continuous Bars in Histogram",
        "rows": [
            {"tag": "BAR GRAPH", "col": "#38bdf8", "text": "Discrete categories • Equal gaps between bars", "speak": "A bar graph is for separate categories like subjects or cities, and always has equal gaps between bars."},
            {"tag": "HISTOGRAM", "col": "#fde047", "text": "Continuous class intervals • ZERO gaps!", "speak": "A histogram is for continuous class intervals like 10 to 20, 20 to 30, with zero gaps!"},
            {"tag": "TRAP!", "col": "#f8fafc", "text": "Unequal widths? Use Adjusted Frequency!", "speak": "Watch out for the exam trap: if class widths are unequal, adjust the bar height!"},
            {"tag": "FORMULA", "col": "#4ade80", "text": "Adjusted Height = (Freq / Width) × Min Width", "speak": "Adjusted height equals frequency divided by class width, times minimum class width!"},
        ],
        "caption": "Bar Graph vs Histogram + Unequal Width Trap Explained in 30s! 📊 #Class9Maths #Statistics #Histogram #Shorts",
    },
    {
        "slug": "ch10_s2_frequency_polygon",
        "ch": 10, "pill": "EXAM HACK", "badge": "Ch 10 • Statistics",
        "title": "Frequency Polygon Hack",
        "sub": "Draw a Frequency Polygon WITHOUT drawing a Histogram!",
        "diag": "freq_poly",
        "diag_title": "Plot (Class Mark, Frequency) & close at ends",
        "rows": [
            {"tag": "CLASS MARK", "col": "#fde047", "text": "Class Mark = (Lower Limit + Upper Limit) / 2", "speak": "You can draw a frequency polygon directly without a histogram! Just find the class mark of each interval."},
            {"tag": "PLOT", "col": "#f8fafc", "text": "Plot points (Class Mark, Frequency) on graph.", "speak": "Plot class mark on the X-axis and frequency on the Y-axis."},
            {"tag": "CLOSE IT", "col": "#38bdf8", "text": "Add 1 extra class before & after with Freq = 0!", "speak": "Important exam rule: always add one preceding and one succeeding class mark with frequency 0."},
            {"tag": "JOIN", "col": "#4ade80", "text": "Join all points with a ruler to close the polygon!", "speak": "Join with straight lines using a ruler so the polygon closes neatly on the X-axis!"},
        ],
        "caption": "Draw Frequency Polygon WITHOUT Histogram! 📈✅ Don't Forget Zero-End Points! #Class9Maths #Statistics #Shorts",
    },
    # --- CH 11: TRIGONOMETRY ---
    {
        "slug": "ch11_s1_soh_cah_toa",
        "ch": 11, "pill": "TRICK", "badge": "Ch 11 • Trigonometry",
        "title": "Sin Cos Tan in 30 Seconds!",
        "sub": "Never forget Opposite, Adjacent & Hypotenuse again!",
        "diag": "trig_tri",
        "diag_title": "Right Triangle ABC with angle θ at A",
        "rows": [
            {"tag": "SIDES", "col": "#38bdf8", "text": "Opposite (P) = across θ | Adjacent (B) = next to θ", "speak": "In a right triangle, the side across angle theta is Opposite P, next to it is Adjacent B, and longest is Hypotenuse H."},
            {"tag": "MNEMONIC", "col": "#fde047", "text": "SOH - CAH - TOA   (PBP / HHB)", "speak": "Remember S O H, C A H, T O A!"},
            {"tag": "RATIOS", "col": "#f8fafc", "text": "sin θ = P/H  |  cos θ = B/H  |  tan θ = P/B", "speak": "Sine is P by H, cosine is B by H, and tangent is P by B."},
            {"tag": "RECIPROCAL", "col": "#4ade80", "text": "cosec θ = H/P | sec θ = H/B | cot θ = B/P", "speak": "Flip them to get cosec, sec, and cot! Easy!"},
        ],
        "caption": "Sin Cos Tan Ratios in 30 Seconds! 📐⚡ SOH CAH TOA Made Effortless! #Class9Maths #Trigonometry #Shorts",
    },
    {
        "slug": "ch11_s2_trig_table_hack",
        "ch": 11, "pill": "TRICK", "badge": "Ch 11 • Trig Table",
        "title": "0° to 90° Trig Table Hack!",
        "sub": "Build the entire Trigonometry Table in 15 seconds!",
        "diag": "trig_table",
        "diag_title": "√(0/4), √(1/4), √(2/4), √(3/4), √(4/4)",
        "rows": [
            {"tag": "STEP 1", "col": "#fde047", "text": "Write 0, 1, 2, 3, 4 for 0°, 30°, 45°, 60°, 90°", "speak": "To build the entire trig table in seconds, write 0, 1, 2, 3, 4."},
            {"tag": "STEP 2", "col": "#38bdf8", "text": "Divide each by 4 and take Square Root → sin θ!", "speak": "Divide each by 4 and take the square root. You instantly get sine values: 0, half, 1 by root 2, root 3 by 2, and 1!"},
            {"tag": "COS θ", "col": "#f8fafc", "text": "Reverse the row: 1, √3/2, 1/√2, 1/2, 0 → cos θ!", "speak": "Reverse that exact row to get cosine!"},
            {"tag": "TAN θ", "col": "#4ade80", "text": "Divide sin θ / cos θ → 0, 1/√3, 1, √3, ∞!", "speak": "And divide sine by cosine to get tangent: 0, 1 by root 3, 1, root 3, and undefined!"},
        ],
        "caption": "Build the ENTIRE Trigonometry Table in 15 Seconds! 🔥📐 #Class9Maths #Trigonometry #TrigTable #Shorts",
    },
    # --- CH 12: QUADRATIC EQUATIONS ---
    {
        "slug": "ch12_s1_quadratic_formula",
        "ch": 12, "pill": "FORMULA", "badge": "Ch 12 • Quadratic Eq",
        "title": "Shridharacharya Formula!",
        "sub": "Solve ANY quadratic ax² + bx + c = 0 when splitting fails!",
        "diag": "quad_roots",
        "diag_title": "Parabola y = ax² + bx + c crossing X-axis",
        "rows": [
            {"tag": "STANDARD", "col": "#38bdf8", "text": "ax² + bx + c = 0   (where a ≠ 0)", "speak": "Stuck splitting the middle term? Use Shridharacharya's Quadratic Formula!"},
            {"tag": "FORMULA", "col": "#fde047", "text": "x = [ −b ± √(b² − 4ac) ] / 2a", "speak": "x equals minus b plus or minus square root of b squared minus 4 a c, all divided by 2a."},
            {"tag": "EXAMPLE", "col": "#f8fafc", "text": "x² − 5x + 6 = 0 ⇒ a=1, b=−5, c=6", "speak": "For x squared minus 5x plus 6 equals 0, plug in a=1, b=minus 5, c=6."},
            {"tag": "ROOTS", "col": "#4ade80", "text": "x = (5 ± √1)/2 ⇒ x = 3 or x = 2!", "speak": "We get 5 plus or minus 1 divided by 2, giving roots 3 and 2!"},
        ],
        "caption": "Shridharacharya Quadratic Formula in 30s! ⚡ Solve Any Quadratic Easily! #Class9Maths #QuadraticEquations #Shorts",
    },
    {
        "slug": "ch12_s2_discriminant_nature",
        "ch": 12, "pill": "EXAM HACK", "badge": "Ch 12 • Discriminant",
        "title": "Predict Roots in 5 Seconds!",
        "sub": "Using Discriminant D = b² − 4ac without solving!",
        "diag": "discriminant",
        "diag_title": "D > 0 (2 roots) | D = 0 (1 root) | D < 0 (none)",
        "rows": [
            {"tag": "FORMULA", "col": "#fde047", "text": "Discriminant  D = b² − 4ac", "speak": "Want to know the nature of roots without solving? Just compute D equals b squared minus 4 a c!"},
            {"tag": "D > 0", "col": "#4ade80", "text": "D > 0  ⇒  Two distinct real roots", "speak": "If D is positive, there are two distinct real roots."},
            {"tag": "D = 0", "col": "#38bdf8", "text": "D = 0  ⇒  Two equal real roots (x = −b/2a)", "speak": "If D equals 0, there are two equal real roots."},
            {"tag": "D < 0", "col": "#fb7185", "text": "D < 0  ⇒  No real roots!", "speak": "And if D is negative, there are no real roots at all!"},
        ],
        "caption": "Predict Nature of Quadratic Roots in 5 Seconds! 🎯 D = b² − 4ac! #Class9Maths #QuadraticEquations #Discriminant #Shorts",
    },
    # --- CH 13: MENSURATION & PLANE FIGURES ---
    {
        "slug": "ch13_s1_sector_arc",
        "ch": 13, "pill": "CONCEPT", "badge": "Ch 13 • Areas & Circles",
        "title": "Sector Area & Arc Length!",
        "sub": "Think of it as a pizza slice — fraction θ/360° of the circle!",
        "diag": "sector",
        "diag_title": "Sector OAPB with central angle θ",
        "rows": [
            {"tag": "IDEA", "col": "#38bdf8", "text": "A sector is just a fraction (θ / 360°) of a circle!", "speak": "Don't memorize sector formulas blindly — a sector is just fraction theta by 360 of the full circle!"},
            {"tag": "ARC LENGTH", "col": "#fde047", "text": "Arc Length  l = (θ / 360°) × 2πr", "speak": "So arc length equals theta by 360 times circumference 2 pi r."},
            {"tag": "SECTOR AREA", "col": "#fde047", "text": "Sector Area = (θ / 360°) × πr²", "speak": "And sector area equals theta by 360 times circle area pi r squared."},
            {"tag": "BONUS", "col": "#4ade80", "text": "Shortcut: Sector Area = ½ × l × r!", "speak": "Bonus exam shortcut: Sector area also equals half times arc length l times radius r!"},
        ],
        "caption": "Sector Area & Arc Length Like a Pizza Slice! 🍕📐 #Class9Maths #Mensuration #Circles #Shorts",
    },
    {
        "slug": "ch13_s2_segment_shaded",
        "ch": 13, "pill": "EXAM HACK", "badge": "Ch 13 • Shaded Region",
        "title": "Area of Segment Hack!",
        "sub": "Solve 4-mark shaded region questions with 1 subtraction!",
        "diag": "segment",
        "diag_title": "Minor Segment = Sector OAPB − ΔOAB",
        "rows": [
            {"tag": "CONCEPT", "col": "#38bdf8", "text": "Chord AB cuts a circle into Minor & Major Segments.", "speak": "A chord cuts a circle into minor and major segments."},
            {"tag": "FORMULA", "col": "#fde047", "text": "Minor Segment = Sector Area − Area(ΔOAB)", "speak": "To find the minor segment area, just subtract triangle O A B from sector O A P B!"},
            {"tag": "IF θ=90°", "col": "#f8fafc", "text": "If θ = 90°: Area(ΔOAB) = ½ r²", "speak": "If the angle is 90 degrees, triangle area is simply half r squared."},
            {"tag": "MAJOR", "col": "#4ade80", "text": "Major Segment = πr² − Minor Segment!", "speak": "And for the major segment, subtract minor segment from total circle area pi r squared!"},
        ],
        "caption": "Area of Segment in 30s! 🎯 Minor Segment = Sector − Triangle! #Class9Maths #Mensuration #Shorts",
    },
    # --- CH 14: SURFACE AREA & VOLUME ---
    {
        "slug": "ch14_s1_three_cones_cylinder",
        "ch": 14, "pill": "CONCEPT", "badge": "Ch 14 • 3D Solids",
        "title": "Why Cone Volume = ⅓πr²h?",
        "sub": "3 full cones fill 1 cylinder of same radius & height!",
        "diag": "cone_cyl",
        "diag_title": "3 × Volume(Cone) = Volume(Cylinder)",
        "rows": [
            {"tag": "ACTIVITY", "col": "#38bdf8", "text": "Take a cone & cylinder of SAME radius r & height h.", "speak": "Take a cone and a cylinder with the exact same radius r and height h."},
            {"tag": "POUR!", "col": "#f8fafc", "text": "Fill the cone with salt/water & pour into cylinder.", "speak": "Fill the cone with salt and pour it into the cylinder. It takes exactly 3 full cones!"},
            {"tag": "VOLUME", "col": "#fde047", "text": "Cone Volume = ⅓ × Cylinder = ⅓ πr²h", "speak": "That is why a cone's volume is one-third of a cylinder: one-third pi r squared h!"},
            {"tag": "CSA", "col": "#4ade80", "text": "Slant height l = √(r²+h²)  |  CSA = πrl", "speak": "And remember slant height l equals root r squared plus h squared, and curved surface area is pi r l!"},
        ],
        "caption": "Why Cone Volume = ⅓πr²h? 🍦 3 Cones = 1 Cylinder! #Class9Maths #SurfaceAreaAndVolume #Cone #Shorts",
    },
    {
        "slug": "ch14_s2_sphere_formulas",
        "ch": 14, "pill": "FORMULA", "badge": "Ch 14 • Spheres",
        "title": "Sphere & Hemisphere Master!",
        "sub": "All 4 formulas in 30 seconds — never confuse 2πr², 3πr², 4πr²!",
        "diag": "sphere",
        "diag_title": "Sphere (r) & Hemisphere (r)",
        "rows": [
            {"tag": "SPHERE SA", "col": "#fde047", "text": "Sphere Surface Area = 4πr²  (4 circles of radius r!)", "speak": "A sphere's surface area equals 4 flat circles: 4 pi r squared!"},
            {"tag": "SPHERE VOL", "col": "#fde047", "text": "Sphere Volume = (4/3) πr³", "speak": "And its volume is four-thirds pi r cubed."},
            {"tag": "HEMI CSA", "col": "#38bdf8", "text": "Hemisphere CSA = 2πr²  |  TSA = 3πr² (+ flat base!)", "speak": "Cut it in half: Hemisphere curved area is 2 pi r squared, and total area adds the flat circle to become 3 pi r squared!"},
            {"tag": "HEMI VOL", "col": "#4ade80", "text": "Hemisphere Volume = (2/3) πr³", "speak": "And hemisphere volume is half the sphere: two-thirds pi r cubed!"},
        ],
        "caption": "Sphere & Hemisphere All 4 Formulas in 30s! 🌐✨ Never Confuse 2πr², 3πr², 4πr²! #Class9Maths #Sphere #Shorts",
    },
]


def probe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


async def gen_audio_and_timings(s):
    sdir = OUT_ROOT / s["slug"]
    sdir.mkdir(parents=True, exist_ok=True)
    wav = sdir / "cut.wav"
    timings_path = sdir / "timings.json"

    if wav.exists() and timings_path.exists() and wav.stat().st_size > 4000:
        timings = json.loads(timings_path.read_text())
        return wav, timings, probe_duration(wav)

    segs = []
    t_cur = 0.0
    # Intro pause 0.25s
    sil0 = sdir / "sil0.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.25", str(sil0)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    segs.append(sil0)
    t_cur += 0.25

    timings = []
    for idx, row in enumerate(s["rows"]):
        mp3 = sdir / f"r{idx}.mp3"
        rw = sdir / f"r{idx}.wav"
        comm = edge_tts.Communicate(row["speak"], VOICE, rate=RATE)
        await comm.save(str(mp3))
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(mp3),
                "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse",
                "-ar", "48000", "-ac", "2", str(rw),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        d = probe_duration(rw)
        timings.append({"t0": round(t_cur, 3), "t1": round(t_cur + d, 3)})
        segs.append(rw)
        t_cur += d
        # 0.22s breath gap
        gap = sdir / f"g{idx}.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.22", str(gap)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        segs.append(gap)
        t_cur += 0.22

    # Outro 0.6s
    sil_end = sdir / "sil_end.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.60", str(sil_end)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    segs.append(sil_end)

    concat_txt = sdir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.name}'" for p in segs))
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    timings_path.write_text(json.dumps(timings, indent=2))
    dur = probe_duration(wav)
    return wav, timings, dur


def make_story_js(s, timings, dur):
    rows_with_t = []
    for r, tm in zip(s["rows"], timings):
        rows_with_t.append({**r, "t0": tm["t0"], "t1": tm["t1"]})

    data_json = json.dumps({
        "ch": s["ch"],
        "pill": s["pill"],
        "badge": s["badge"],
        "title": s["title"],
        "sub": s["sub"],
        "diag": s["diag"],
        "diag_title": s["diag_title"],
        "rows": rows_with_t,
    }, ensure_ascii=False)

    return f"""(function () {{
  const TOTAL_DUR = {dur:.3f};
  const D = {data_json};

  function clamp(v, lo, hi) {{ return Math.max(lo, Math.min(hi, v)); }}
  function easeOut(t) {{ t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }}
  function rRect(ctx, x, y, w, h, r) {{
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, r);
  }}
  function txt(ctx, str, x, y, col, sz, al, wt, fam) {{
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '700') + ' ' + (sz || 22) + 'px ' + (fam || '"Inter", sans-serif');
    ctx.textAlign = al || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(str, x, y);
    ctx.restore();
  }}

  function wrapLines(ctx, text, maxW, sz) {{
    ctx.save();
    ctx.font = '600 ' + sz + 'px "Kalam", cursive';
    const words = text.split(' ');
    const lines = [];
    let cur = '';
    for (const w of words) {{
      const test = cur ? (cur + ' ' + w) : w;
      if (ctx.measureText(test).width > maxW && cur) {{
        lines.push(cur);
        cur = w;
      }} else {{
        cur = test;
      }}
    }}
    if (cur) lines.push(cur);
    ctx.restore();
    return lines;
  }}

  function drawDiagram(ctx, t) {{
    const p = easeOut(clamp(t / 0.65, 0, 1));
    const cx = 360, cy = 355;
    ctx.save();
    ctx.globalAlpha = p;
    txt(ctx, D.diag_title, cx, 198, '#fbbf24', 17, 'center', '700', '"Inter", sans-serif');

    const col1 = '#38bdf8', col2 = '#fbbf24', col3 = '#34d399', col4 = '#a855f7';
    ctx.lineWidth = 2.8;
    ctx.lineJoin = 'round';
    ctx.lineCap = 'round';

    const d = D.diag;
    if (d === 'quad_diag') {{
      const pts = [[210, 260], [500, 240], [530, 440], [190, 430]];
      ctx.strokeStyle = col1; ctx.fillStyle = 'rgba(56,189,248,0.08)';
      ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
      for (let i=1;i<4;i++) ctx.lineTo(pts[i][0], pts[i][1]);
      ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = col2; ctx.setLineDash([7,5]);
      ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); ctx.lineTo(pts[2][0], pts[2][1]); ctx.stroke();
      ctx.setLineDash([]);
      txt(ctx, 'A', 192, 252, '#fff', 19); txt(ctx, 'B', 515, 234, '#fff', 19);
      txt(ctx, 'C', 544, 448, '#fff', 19); txt(ctx, 'D', 172, 436, '#fff', 19);
      txt(ctx, '∠1', 250, 280, col2, 16); txt(ctx, '∠3', 225, 308, col3, 16);
      txt(ctx, '∠2', 478, 396, col2, 16); txt(ctx, '∠4', 498, 425, col3, 16);
    }} else if (d === 'midpoint') {{
      const A=[360,235], B=[180,455], C=[540,455], D=[270,345], E=[450,345];
      ctx.strokeStyle = col1; ctx.beginPath(); ctx.moveTo(...A); ctx.lineTo(...B); ctx.lineTo(...C); ctx.closePath(); ctx.stroke();
      ctx.strokeStyle = col2; ctx.lineWidth = 3.4; ctx.beginPath(); ctx.moveTo(...D); ctx.lineTo(...E); ctx.stroke();
      txt(ctx, 'A', 360, 218, '#fff', 19, 'center');
      txt(ctx, 'B', 162, 462, '#fff', 19); txt(ctx, 'C', 554, 462, '#fff', 19);
      txt(ctx, 'D', 248, 342, col2, 19); txt(ctx, 'E', 468, 342, col2, 19);
      txt(ctx, 'DE = ½ BC  &  DE ∥ BC', 360, 488, col3, 18, 'center');
    }} else if (d === 'chord_perp' || d === 'circle_angle' || d === 'sector' || d === 'segment') {{
      ctx.strokeStyle = col1; ctx.beginPath(); ctx.arc(cx, cy, 120, 0, Math.PI*2); ctx.stroke();
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(cx, cy, 4, 0, Math.PI*2); ctx.fill();
      txt(ctx, 'O', cx-16, cy-14, '#fff', 17);
      if (d === 'chord_perp') {{
        ctx.strokeStyle = col2; ctx.beginPath(); ctx.moveTo(264, 427); ctx.lineTo(456, 427); ctx.stroke();
        ctx.strokeStyle = col3; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx, 427); ctx.stroke();
        ctx.strokeStyle = '#94a3b8'; ctx.setLineDash([5,4]);
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(264, 427); ctx.moveTo(cx, cy); ctx.lineTo(456, 427); ctx.stroke();
        ctx.setLineDash([]);
        txt(ctx, 'A', 248, 434, '#fff', 18); txt(ctx, 'M', cx, 448, col3, 18, 'center'); txt(ctx, 'B', 470, 434, '#fff', 18);
      }} else if (d === 'circle_angle') {{
        const A=[264,427], B=[456,427], C=[395,240];
        ctx.strokeStyle = col2; ctx.beginPath(); ctx.moveTo(...A); ctx.lineTo(cx, cy); ctx.lineTo(...B); ctx.stroke();
        ctx.strokeStyle = col3; ctx.beginPath(); ctx.moveTo(...A); ctx.lineTo(...C); ctx.lineTo(...B); ctx.stroke();
        txt(ctx, '2x', cx, cy+26, col2, 18, 'center'); txt(ctx, 'x', C[0]-4, C[1]+34, col3, 18, 'center');
        txt(ctx, 'A', 248, 434, '#fff', 17); txt(ctx, 'B', 470, 434, '#fff', 17); txt(ctx, 'C', C[0], C[1]-18, '#fff', 17, 'center');
      }} else if (d === 'sector') {{
        ctx.fillStyle = 'rgba(251,191,36,0.22)'; ctx.strokeStyle = col2;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, 120, -0.9, 0.25); ctx.closePath(); ctx.fill(); ctx.stroke();
        txt(ctx, 'θ', cx+34, cy-12, col2, 18); txt(ctx, 'r', cx+65, cy+26, '#fff', 17);
      }} else if (d === 'segment') {{
        ctx.fillStyle = 'rgba(52,211,153,0.26)'; ctx.strokeStyle = col3;
        ctx.beginPath(); ctx.arc(cx, cy, 120, 0.45, Math.PI-0.45); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.strokeStyle = '#94a3b8'; ctx.setLineDash([4,4]);
        ctx.beginPath(); ctx.moveTo(cx,cy); ctx.lineTo(cx+108, cy+52); ctx.moveTo(cx,cy); ctx.lineTo(cx-108, cy+52); ctx.stroke();
        ctx.setLineDash([]);
        txt(ctx, 'Minor Segment', cx, cy+92, col3, 16, 'center');
      }}
    }} else if (d === 'prob_bar') {{
      ctx.strokeStyle = col1; ctx.beginPath(); ctx.moveTo(140, 360); ctx.lineTo(580, 360); ctx.stroke();
      [[140,'0','Impossible'], [360,'0.5','50-50'], [580,'1','Sure']].forEach(([x,v,lbl]) => {{
        ctx.fillStyle = col2; ctx.beginPath(); ctx.arc(x, 360, 7, 0, Math.PI*2); ctx.fill();
        txt(ctx, v, x, 330, '#fff', 20, 'center');
        txt(ctx, lbl, x, 392, '#94a3b8', 15, 'center');
      }});
    }} else if (d === 'dice_grid') {{
      const sx = 230, sy = 240, cell = 42;
      for (let r=0;r<6;r++) for (let c=0;c<6;c++) {{
        const sum = r + c + 2;
        ctx.strokeStyle = 'rgba(148,163,184,0.35)';
        ctx.fillStyle = sum === 7 ? 'rgba(251,191,36,0.28)' : 'rgba(56,189,248,0.06)';
        ctx.fillRect(sx+c*cell, sy+r*cell, cell-2, cell-2);
        ctx.strokeRect(sx+c*cell, sy+r*cell, cell-2, cell-2);
        txt(ctx, String(sum), sx+c*cell+cell/2, sy+r*cell+cell/2, sum===7?'#fde047':'#cbd5e1', 15, 'center');
      }}
    }} else if (d === 'line_eq' || d === 'intercepts') {{
      ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(180, 360); ctx.lineTo(540, 360); ctx.moveTo(360, 230); ctx.lineTo(360, 480); ctx.stroke();
      ctx.strokeStyle = col2; ctx.lineWidth = 3.2;
      ctx.beginPath(); ctx.moveTo(270, 240); ctx.lineTo(510, 440); ctx.stroke();
      ctx.fillStyle = col3;
      ctx.beginPath(); ctx.arc(360, 315, 6, 0, Math.PI*2); ctx.fill();
      ctx.beginPath(); ctx.arc(414, 360, 6, 0, Math.PI*2); ctx.fill();
      txt(ctx, '(0, 6)', 318, 308, col3, 16); txt(ctx, '(3, 0)', 438, 344, col3, 16);
    }} else if (d === 'heron' || d === 'equilateral' || d === 'trig_tri') {{
      const p1=[200,445], p2=[510,445], p3 = d==='equilateral' ? [355,220] : (d==='trig_tri' ? [510,245] : [320,245]);
      ctx.strokeStyle = col1; ctx.fillStyle = 'rgba(56,189,248,0.08)';
      ctx.beginPath(); ctx.moveTo(...p1); ctx.lineTo(...p2); ctx.lineTo(...p3); ctx.closePath(); ctx.fill(); ctx.stroke();
      if (d === 'heron') {{
        txt(ctx, 'a = 13', 240, 335, col2, 18); txt(ctx, 'b = 14', 440, 335, col2, 18); txt(ctx, 'c = 15', 355, 468, col2, 18, 'center');
      }} else if (d === 'equilateral') {{
        txt(ctx, 'a', 260, 325, col2, 19); txt(ctx, 'a', 450, 325, col2, 19); txt(ctx, 'a', 355, 468, col2, 19, 'center');
      }} else {{
        txt(ctx, 'θ', 248, 428, col2, 19); txt(ctx, 'P (Opp)', 535, 345, col3, 17); txt(ctx, 'B (Adj)', 355, 468, col1, 17, 'center'); txt(ctx, 'H (Hyp)', 335, 325, col2, 17);
      }}
    }} else if (d === 'histogram' || d === 'freq_poly') {{
      ctx.strokeStyle = '#64748b'; ctx.beginPath(); ctx.moveTo(160, 460); ctx.lineTo(560, 460); ctx.moveTo(160, 240); ctx.lineTo(160, 460); ctx.stroke();
      const hs = [70, 140, 185, 110, 60];
      const bw = 64;
      hs.forEach((h, i) => {{
        const x = 190 + i * bw;
        if (d === 'histogram') {{
          ctx.fillStyle = 'rgba(56,189,248,0.22)'; ctx.strokeStyle = col1;
          ctx.fillRect(x, 460-h, bw, h); ctx.strokeRect(x, 460-h, bw, h);
        }} else {{
          ctx.fillStyle = col2; ctx.beginPath(); ctx.arc(x+bw/2, 460-h, 5, 0, Math.PI*2); ctx.fill();
        }}
      }});
      if (d === 'freq_poly') {{
        ctx.strokeStyle = col2; ctx.beginPath();
        ctx.moveTo(190-bw/2, 460);
        hs.forEach((h, i) => ctx.lineTo(190+i*bw+bw/2, 460-h));
        ctx.lineTo(190+hs.length*bw+bw/2, 460);
        ctx.stroke();
      }}
    }} else if (d === 'trig_table') {{
      const angs = ['0°', '30°', '45°', '60°', '90°'];
      const vals = ['0', '1/2', '1/√2', '√3/2', '1'];
      angs.forEach((a, i) => {{
        const x = 140 + i*108;
        txt(ctx, a, x, 290, col2, 20, 'center');
        txt(ctx, '√(' + i + '/4)', x, 355, '#94a3b8', 17, 'center');
        txt(ctx, vals[i], x, 420, col3, 21, 'center');
      }});
    }} else if (d === 'quad_roots' || d === 'discriminant') {{
      ctx.strokeStyle = '#64748b'; ctx.beginPath(); ctx.moveTo(160, 390); ctx.lineTo(560, 390); ctx.moveTo(360, 235); ctx.lineTo(360, 470); ctx.stroke();
      ctx.strokeStyle = col1; ctx.beginPath();
      for (let x=-120; x<=120; x+=4) {{
        const px = 360 + x, py = 445 - (x*x)*0.012;
        if (x===-120) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }}
      ctx.stroke();
      ctx.fillStyle = col2;
      ctx.beginPath(); ctx.arc(360-68, 390, 6, 0, Math.PI*2); ctx.fill();
      ctx.beginPath(); ctx.arc(360+68, 390, 6, 0, Math.PI*2); ctx.fill();
      txt(ctx, 'Root α', 270, 412, col2, 16, 'center'); txt(ctx, 'Root β', 450, 412, col2, 16, 'center');
    }} else if (d === 'cone_cyl') {{
      // Cone left, Cylinder right
      ctx.strokeStyle = col2; ctx.fillStyle = 'rgba(251,191,36,0.12)';
      ctx.beginPath(); ctx.moveTo(230, 255); ctx.lineTo(160, 425); ctx.lineTo(300, 425); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(230, 425, 70, 18, 0, 0, Math.PI*2); ctx.stroke();
      txt(ctx, '3 ×', 345, 345, '#fff', 26, 'center');
      ctx.strokeStyle = col1; ctx.fillStyle = 'rgba(56,189,248,0.10)';
      ctx.strokeRect(400, 255, 140, 170); ctx.fillRect(400, 255, 140, 170);
      ctx.beginPath(); ctx.ellipse(470, 255, 70, 18, 0, 0, Math.PI*2); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(470, 425, 70, 18, 0, 0, Math.PI*2); ctx.stroke();
    }} else if (d === 'sphere') {{
      ctx.strokeStyle = col1; ctx.fillStyle = 'rgba(56,189,248,0.12)';
      ctx.beginPath(); ctx.arc(245, 355, 95, 0, Math.PI*2); ctx.fill(); ctx.stroke();
      ctx.setLineDash([6,4]); ctx.beginPath(); ctx.ellipse(245, 355, 95, 26, 0, 0, Math.PI*2); ctx.stroke(); ctx.setLineDash([]);
      txt(ctx, 'Sphere', 245, 474, col1, 17, 'center');
      ctx.strokeStyle = col3; ctx.fillStyle = 'rgba(52,211,153,0.14)';
      ctx.beginPath(); ctx.arc(485, 355, 85, 0, Math.PI); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(485, 355, 85, 22, 0, 0, Math.PI*2); ctx.stroke();
      txt(ctx, 'Hemisphere', 485, 474, col3, 17, 'center');
    }}
    ctx.restore();
  }}

  function renderFrame(ctx, t, W, H) {{
    ctx.save();
    ctx.scale(W / 720, H / 1280);

    // Pure black board
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, 720, 1280);

    // Subtle center watermark
    ctx.save();
    ctx.translate(360, 640);
    ctx.rotate(-0.35);
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 54px "Inter", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('jhadekartik', 0, 0);
    ctx.restore();

    // Top Header Bar
    ctx.fillStyle = '#0a1426';
    ctx.fillRect(0, 0, 720, 62);
    ctx.fillStyle = 'rgba(56,189,248,0.28)';
    ctx.fillRect(0, 61, 720, 1.5);
    txt(ctx, 'CLASS 9 MATHS • CH ' + D.ch, 24, 31, '#e2e8f0', 17, 'left', '800');

    // Mode Pill
    rRect(ctx, 440, 14, 118, 34, 8);
    ctx.fillStyle = 'rgba(16,185,129,0.16)'; ctx.fill();
    ctx.strokeStyle = '#10b981'; ctx.lineWidth = 1.6; ctx.stroke();
    txt(ctx, D.pill, 499, 31, '#34d399', 14, 'center', '800');

    rRect(ctx, 566, 14, 134, 34, 8);
    ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.fill();
    ctx.strokeStyle = 'rgba(148,163,184,0.4)'; ctx.lineWidth = 1.2; ctx.stroke();
    txt(ctx, 'SHORTS', 633, 31, '#fbbf24', 14, 'center', '800');

    // Title & Subtitle
    txt(ctx, D.title, 360, 102, '#fbbf24', 28, 'center', '700', '"Kalam", cursive');
    txt(ctx, D.sub, 360, 142, '#94a3b8', 17, 'center', '600', '"Kalam", cursive');

    // Diagram Area (top half)
    drawDiagram(ctx, t);

    // Subtle horizontal divider
    ctx.strokeStyle = 'rgba(148,163,184,0.22)';
    ctx.setLineDash([6,6]);
    ctx.beginPath(); ctx.moveTo(32, 520); ctx.lineTo(688, 520); ctx.stroke();
    ctx.setLineDash([]);

    // Live Voice-Synced Handwriting Rows (bottom half, zero boxes!)
    let y = 556;
    const sz = 23;
    const lineH = 32;
    const maxW = 520;
    for (let i = 0; i < D.rows.length; i++) {{
      const r = D.rows[i];
      if (t < r.t0) break;
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const prog = clamp((t - r.t0) / dur, 0, 1);

      // Step tag
      txt(ctx, r.tag, 32, y, '#38bdf8', 13, 'left', '800', '"Inter", sans-serif');

      const lines = wrapLines(ctx, r.text, maxW, sz);
      const totalChars = r.text.length;
      const showChars = Math.floor(totalChars * prog);
      let rem = showChars;
      let dotX = null, dotY = null;

      ctx.save();
      ctx.font = '600 ' + sz + 'px "Kalam", cursive';
      ctx.fillStyle = r.col || '#f8fafc';
      ctx.textBaseline = 'middle';
      for (let li = 0; li < lines.length; li++) {{
        const ln = lines[li];
        const take = Math.max(0, Math.min(ln.length, rem));
        const vis = ln.slice(0, take);
        const ly = y + li * lineH;
        ctx.fillText(vis, 148, ly);
        if (prog < 1 && take > 0 && take <= ln.length) {{
          dotX = 148 + ctx.measureText(vis).width + 4;
          dotY = ly;
        }}
        rem -= ln.length + 1;
      }}
      ctx.restore();

      if (dotX !== null) {{
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(dotX, dotY, 2.2, 0, Math.PI*2); ctx.fill();
      }}
      y += lines.length * lineH + 20;
    }}

    // Bottom progress bar + watermark
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(0, 1274, 720 * clamp(t / TOTAL_DUR, 0, 1), 6);
    txt(ctx, 'jhadekartik', 696, 1254, 'rgba(255,255,255,0.22)', 14, 'right', '700');
    ctx.restore();
  }}

  window.EDIT = {{
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: renderFrame,
    score: function () {{ return 0; }}
  }};
}})();
"""


async def build_all():
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    for idx, s in enumerate(SHORTS, 1):
        sdir = OUT_ROOT / s["slug"]
        wav, timings, dur = await gen_audio_and_timings(s)
        cut_mp4 = sdir / "cut.mp4"
        if not cut_mp4.exists() or cut_mp4.stat().st_size < 10000:
            subprocess.run(
                [
                    "ffmpeg", "-y",
                    "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=30:d={dur:.3f}",
                    "-i", str(wav),
                    "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest",
                    str(cut_mp4),
                ],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        story_js = make_story_js(s, timings, dur)
        (sdir / "story.js").write_text(story_js, encoding="utf-8")

        rel = f"videos/maths9_20shorts/{s['slug']}"
        edit_json = {
            "input": f"{rel}/cut.mp4",
            "output": f"{rel}/final.mp4",
            "source": {
                "path": f"{rel}/cut.mp4",
                "duration_seconds": round(dur, 3),
                "has_video": True, "has_audio": True, "audio_rate": 48000,
            },
            "fps": 30,
            "silence_cut": False,
            "style": "chalk-talk",
            "captions": False,
            "cut_seconds": round(dur, 3),
            "width": 1080,
            "height": 1920,
        }
        (sdir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")
        print(f"[{idx:02d}/20] Built {s['slug']} ({dur:.2f}s)")


if __name__ == "__main__":
    asyncio.run(build_all())
