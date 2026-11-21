#!/usr/bin/env python3
"""Build all 5 parts of Class 8 Maths Chapter 7: Proportional Reasoning-1.
- 1 Question = 1 Full Dedicated Slide (NEVER bundled, even small ones).
- Full exam-ready steps (GIVEN -> FORMULA/RATIO -> CALCULATION -> FINAL ANSWER).
- Unique question-specific 3D & animated visual art on EVERY slide.
- Pure #000000 black screen, ZERO card boxes, bold 21px numericals.
- Voice: en-IN-PrabhatNeural (-3%) with ffmpeg silenceremove & retry.
"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_maths8_ch7_engine import make_story_js

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

# =========================================================================
# PART 1: 7.1 Similarity, 7.2 Ratios, 7.3 Simplest Form, 7.4 Ex 1-7 & Coffee
# =========================================================================
PART1_TITLE = "SIMILARITY, RATIOS, PROPORTION & EXAMPLES 1–7"
PART1_SLIDES = [
    {
        "mode": "CONCEPT", "sec": "7.1 SIMILARITY",
        "title": "7.1 Observing Similarity in Change — Tiger Images A to E",
        "sub": "A(60×40), B(40×20), C(30×20), D(90×60), E(60×60) in mm. Why do A, C, D look similar?",
        "diag": {"type": "tiger_frames", "title": "Scaled Tiger Frames: Proportional vs Distorted"},
        "rows": [
            {"lbl": "OBSERVE", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Images A(60×40), C(30×20), and D(90×60) look similar! B(40×20) looks elongated; E(60×60) looks compressed.",
             "speech": "Section 7.1: Observing Similarity in Change. Images A, C, and D look natural and similar, whereas B looks stretched and E looks squished."},
            {"lbl": "MULTIPLY", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "From A(60×40) to C(30×20): both width & height × (1/2). From A to D(90×60): both × (3/2) = 1.5!",
             "speech": "Why? Comparing A to C, both width and height are multiplied by one half. Comparing A to D, both are multiplied by three halves, or 1.5!"},
            {"lbl": "TRAP", "lblColor": "#34d399", "color": "#4ade80",
             "text": "In B(40×20), both decreased by 20 mm (subtraction!), NOT the same factor (40/60 = 2/3 ≠ 20/40 = 1/2). Similarity needs MULTIPLICATION!",
             "speech": "In image B, 20 millimetres was subtracted from both sides, which distorts the image. Proportionality always requires multiplying by the same factor!"},
        ],
    },
    {
        "mode": "CONCEPT", "sec": "7.2 & 7.3",
        "title": "7.2 Ratios & 7.3 Simplest Form — Proportion (::)",
        "sub": "Ratio a : b, dividing by HCF for simplest form, and proportion a : b :: c : d.",
        "diag": {"type": "hcf_tile_grid", "title": "Simplest Form via HCF",
                 "bars": [
                     {"lbl": "Image A: 60 : 40  (÷ HCF 20) → 3 : 2", "w": 260, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "Image C: 30 : 20  (÷ HCF 10) → 3 : 2", "w": 180, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "Image D: 90 : 60  (÷ HCF 30) → 3 : 2", "w": 320, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "Image B: 40 : 20 → 2 : 1   |   E: 60 : 60 → 1 : 1", "w": 140, "col": "#f43f5e", "col2": "#be123c"},
                 ], "note": "60 : 40 :: 30 : 20   &   60 : 40 :: 90 : 60"},
        "rows": [
            {"lbl": "RATIO", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "In ratio a : b, for every 'a' units of the first quantity, there are 'b' units of the second. 60 and 40 are the terms.",
             "speech": "Section 7.2 and 7.3: In a ratio a is to b, a and b are the terms. Image A has width to height ratio 60 is to 40."},
            {"lbl": "SIMPLEST", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Divide both terms by their HCF! 60:40 ÷ 20 = 3:2. 90:60 ÷ 30 = 3:2. 30:20 ÷ 10 = 3:2.",
             "speech": "To reduce a ratio to its simplest form, divide both terms by their H C F. Images A, C, and D all simplify to 3 is to 2!"},
            {"lbl": "PROPORTION", "lblColor": "#34d399", "color": "#4ade80",
             "text": "When two ratios have the same simplest form, they are in proportion (::): 60 : 40 :: 30 : 20 and 60 : 40 :: 90 : 60.",
             "speech": "When simplest forms match, we say the ratios are proportional, written with double colons: 60 is to 40 as 30 is to 20."},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EXAMPLE 1",
        "title": "Example 1 (p. 162): Are 3 : 4 and 72 : 96 Proportional?",
        "sub": "Check if the ratios 3 : 4 and 72 : 96 are proportional.",
        "diag": {"type": "proportion_balance", "title": "Comparing 3 : 4 and 72 : 96",
                 "bars": [
                     {"lbl": "3 : 4  (Already Simplest Form)", "w": 180, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "72 : 96  (Divide both by HCF = 24) → 3 : 4", "w": 300, "col": "#10b981", "col2": "#059669"},
                 ], "note": "Both reduce to 3 : 4  ⇒  PROPORTIONAL!"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "First ratio = 3 : 4 (HCF of 3 and 4 is 1, already simplest). Second ratio = 72 : 96.",
             "speech": "Example 1, page 162: Are 3 is to 4 and 72 is to 96 proportional? 3 is to 4 is already in simplest form."},
            {"lbl": "HCF STEP", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Find HCF of 72 and 96 = 24. Divide both terms by 24: (72 ÷ 24) : (96 ÷ 24) = 3 : 4.",
             "speech": "The H C F of 72 and 96 is 24. Dividing both terms by 24 gives 3 is to 4."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Since both ratios in their simplest form equal 3 : 4, YES — 3 : 4 :: 72 : 96 (Proportional).",
             "speech": "Since both ratios simplify to 3 is to 4, they are proportional!"},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EXAMPLE 2",
        "title": "Example 2 (p. 162–163): Kesang's Lemonade",
        "sub": "Kesang made 6 glasses of lemonade with 10 spoons of sugar. How many spoons for 18 glasses?",
        "diag": {"type": "lemonade_glasses", "title": "Scaling Lemonade: 6 : 10 :: 18 : ?"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "6 glasses → 10 spoons of sugar. Required: 18 glasses → ? spoons. Model: 6 : 10 :: 18 : ?",
             "speech": "Example 2: Kesang uses 10 spoons of sugar for 6 glasses of lemonade. For 18 glasses, we model this as 6 is to 10 as 18 is to unknown."},
            {"lbl": "FACTOR", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Factor of change in glasses = 18 ÷ 6 = 3. Multiply sugar spoons by the same factor 3: 10 × 3 = 30.",
             "speech": "Dividing 18 by 6 gives a factor of 3. Multiplying 10 spoons by 3 gives 30 spoons."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "6 : 10 :: 18 : 30. She should add 30 spoons of sugar for 18 glasses.",
             "speech": "So Kesang should add 30 spoons of sugar to keep the exact same sweetness!"},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EXAMPLE 3",
        "title": "Example 3 (p. 163): Nitin & Hari's Compound Wall",
        "sub": "Nitin built 60 ft wall with 3 cement bags; Hari built 40 ft wall with 2 bags. Is Hari's wall weaker?",
        "diag": {"type": "compound_wall", "title": "3D Compound Walls: Length vs Cement"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Nitin: 60 ft wall, 3 bags cement. Hari: 40 ft wall, 2 bags cement.",
             "speech": "Example 3: Nitin built a 60-foot wall with 3 bags of cement, and Hari built a 40-foot wall with 2 bags. Nitin worried Hari's wall would be weaker."},
            {"lbl": "RATIOS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Nitin's ratio = 60 : 3 = 20 : 1 (÷ 3).  Hari's ratio = 40 : 2 = 20 : 1 (÷ 2).",
             "speech": "Let us compare the wall length to cement bags. Nitin's ratio is 60 is to 3, which simplifies to 20 is to 1. Hari's ratio is 40 is to 2, which also simplifies to 20 is to 1!"},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "No! Both ratios equal 20 : 1 (Proportional), so both walls are EQUALLY STRONG.",
             "speech": "Since both ratios are proportional, both walls are equally strong!"},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EX 4, 5 & 6",
        "title": "Examples 4, 5 & 6 (pp. 163–164): School, Blackboard & Neelima's Age",
        "sub": "Why adding the same number to both terms (ages) breaks proportionality!",
        "diag": {"type": "age_timeline", "title": "Neelima's Age: Adding +9 Breaks Ratio",
                 "bars": [
                     {"lbl": "Age 3 : Mother 30  →  1 : 10", "w": 220, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "9 yrs later (+9): 12 : 39  →  4 : 13 (NOT 1:10!)", "w": 310, "col": "#f43f5e", "col2": "#be123c"},
                 ], "note": "Ex 4: 5:170 = 1:34 | Ex 5: Blackboard w:h"},
        "rows": [
            {"lbl": "EX 4 & 5", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Ex 4: 5 teachers : 170 students = 1 : 34. Ex 5: Blackboard width : height (e.g. 240 cm : 120 cm = 2 : 1) scales to notebook.",
             "speech": "In Example 4, 5 teachers to 170 students simplifies to 1 is to 34. In Example 5, a classroom blackboard's width-to-height ratio scales down proportionally to your notebook."},
            {"lbl": "EX 6", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Neelima = 3 yrs, Mother = 10 × 3 = 30 yrs → Ratio = 3 : 30 = 1 : 10.",
             "speech": "Example 6: When Neelima is 3, her mother is 30, so their age ratio is 1 is to 10."},
            {"lbl": "9 YRS LATER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Neelima = 12, Mother = 39 → Ratio = 12 : 39 = 4 : 13 ≠ 1 : 10! Adding 9 to both terms changes the ratio.",
             "speech": "9 years later, Neelima is 12 and her mother is 39, giving 4 is to 13! Adding the same number to both terms does not preserve proportionality."},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EX 7 & COFFEE",
        "title": "Example 7 (14 : 21) & Filter Coffee Table (pp. 164–165)",
        "sub": "Fill missing ratios for 14 : 21 + classify Manjunath's 5 filter coffee mixes.",
        "diag": {"type": "coffee_cups", "title": "Filter Coffee: Regular (15:35 = 3:7)"},
        "rows": [
            {"lbl": "EX 7", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "14:21 → (1) __:42 (×2) = 28:42.  (2) 6:__ (× 6/14 = 3/7 ⇒ 21×3/7=9) = 6:9.  (3) 2:__ (÷7) = 2:3.",
             "speech": "Example 7: For 14 is to 21, doubling gives 28 is to 42; multiplying by 3 sevenths gives 6 is to 9; and dividing by 7 gives 2 is to 3."},
            {"lbl": "COFFEE", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Regular = 15:35 = 3:7 (30% decoction). Stronger = 20:30 = 2:3 (more coffee). Lighter = 10:40 = 1:4 (more milk).",
             "speech": "In Manjunath's coffee shop, regular coffee is 15 to 35, or 3 is to 7. 20 to 30 has more coffee so it is stronger; 10 to 40 has more milk so it is lighter."},
            {"lbl": "TABLE", "lblColor": "#34d399", "color": "#4ade80",
             "text": "300:600 (1:2 > 3:7) Stronger | 150:500 (3:10 < 3:7) Lighter | 200:400 (1:2) Stronger | 24:56 (3:7) Regular | 100:300 (1:3) Lighter.",
             "speech": "Checking the table: 300 to 600 and 200 to 400 simplify to 1 is to 2, which is stronger! 150 to 500 and 100 to 300 are lighter! And 24 to 56 simplifies to 3 is to 7, which is regular!"},
        ],
    },
]

# =========================================================================
# PART 2: Figure it Out Set 1 (pp. 165-167) — Q1 to Q7 (1 Q per Slide!)
# =========================================================================
PART2_TITLE = "FIGURE IT OUT SET 1 (PP. 165–167) — Q1 TO Q7"
PART2_SLIDES = [
    {
        "mode": "EXERCISE", "sec": "SET 1 • Q1",
        "title": "Figure it Out (p. 165) — Q1: Which Proportions Are True?",
        "sub": "Circle the statements of proportion that are true: (i) to (vi).",
        "diag": {"type": "proportion_check", "title": "Checking Simplest Forms (i)–(vi)",
                 "bars": [
                     {"lbl": "(i) 4:7 :: 12:21 → Both 4:7  ✓ TRUE", "w": 240, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "(iv) 21:6 :: 35:10 → Both 7:2  ✓ TRUE", "w": 240, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "(vi) 24:8 :: 9:3 → Both 3:1  ✓ TRUE", "w": 240, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "(ii) 8:3 ≠ 4:1 | (iii) 7:12 ≠ 12:7 | (v) 2:3 ≠ 7:3", "w": 160, "col": "#f43f5e", "col2": "#be123c"},
                 ], "note": "True Proportions: (i), (iv), and (vi)"},
        "rows": [
            {"lbl": "(i) & (ii)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(i) 4:7 and 12:21 (÷3) = 4:7 → TRUE!   (ii) 8:3 and 24:6 (÷6) = 4:1 ≠ 8:3 → FALSE.",
             "speech": "Figure it Out page 165, Question 1. Part 1: 12 is to 21 divides by 3 to give 4 is to 7, so True. Part 2: 24 is to 6 simplifies to 4 is to 1, not 8 is to 3, so False."},
            {"lbl": "(iii) & (iv)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(iii) 7:12 ≠ 12:7 → FALSE.   (iv) 21:6 (÷3) = 7:2 and 35:10 (÷5) = 7:2 → TRUE!",
             "speech": "Part 3: 7 is to 12 is not equal to 12 is to 7, False. Part 4: 21 is to 6 and 35 is to 10 both simplify to 7 is to 2, so True!"},
            {"lbl": "(v) & (vi)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(v) 12:18 = 2:3 and 28:12 = 7:3 → FALSE.   (vi) 24:8 (÷8) = 3:1 and 9:3 (÷3) = 3:1 → TRUE! Answer: (i), (iv), (vi).",
             "speech": "Part 5: 2 is to 3 does not equal 7 is to 3, False. Part 6: 24 is to 8 and 9 is to 3 both equal 3 is to 1, True! So (i), (iv), and (vi) are true."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 1 • Q2",
        "title": "Figure it Out (p. 165) — Q2: Give 3 Ratios Proportional to 4 : 9",
        "sub": "Give 3 ratios that are proportional to 4 : 9.",
        "diag": {"type": "multiplier_fan", "title": "Multiplying Both Terms of 4 : 9 by Same Factor",
                 "bars": [
                     {"lbl": "Original: 4 : 9", "w": 110, "col": "#fbbf24", "col2": "#d97706"},
                     {"lbl": "× 2  →  8 : 18", "w": 180, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "× 3  →  12 : 27", "w": 250, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "× 4  →  16 : 36", "w": 320, "col": "#a855f7", "col2": "#7e22ce"},
                 ], "note": "4:9 :: 8:18 :: 12:27 :: 16:36"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Given ratio = 4 : 9. To form proportional ratios, multiply BOTH terms by the same non-zero number.",
             "speech": "Question 2, page 165: Give 3 ratios proportional to 4 is to 9."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Multiply by 2: (4×2) : (9×2) = 8 : 18.  By 3: (4×3) : (9×3) = 12 : 27.  By 4: (4×4) : (9×4) = 16 : 36.",
             "speech": "Multiplying both terms by 2 gives 8 is to 18; by 3 gives 12 is to 27; and by 4 gives 16 is to 36."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Three proportional ratios are 8 : 18, 12 : 27, and 16 : 36.",
             "speech": "So three proportional ratios are 8 is to 18, 12 is to 27, and 16 is to 36."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 1 • Q3",
        "title": "Figure it Out (p. 165) — Q3: Missing Numbers for 18 : 24",
        "sub": "Fill in the missing numbers proportional to 18 : 24:  3 : __,  12 : __,  20 : __,  27 : __",
        "diag": {"type": "gear_reduction", "title": "Simplest Form of 18 : 24 is 3 : 4",
                 "bars": [
                     {"lbl": "18 : 24  (÷ HCF 6)  =  3 : 4", "w": 220, "col": "#fbbf24", "col2": "#d97706"},
                     {"lbl": "12 : 16  (× 4 of 3:4)", "w": 250, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "20 : 80/3  (× 20/3 of 3:4)", "w": 290, "col": "#a855f7", "col2": "#7e22ce"},
                     {"lbl": "27 : 36  (× 9 of 3:4)", "w": 330, "col": "#10b981", "col2": "#059669"},
                 ], "note": "Every second term = (4/3) × first term!"},
        "rows": [
            {"lbl": "SIMPLEST", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "18 : 24 ÷ 6 (HCF) = 3 : 4. So the second term is always (4/3) times the first term!",
             "speech": "Question 3, page 165: First reduce 18 is to 24 by dividing by H C F 6, giving 3 is to 4."},
            {"lbl": "(i) & (ii)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(i) First = 3 → 3 : 4.   (ii) First = 12 (3 × 4) → 12 : (4 × 4) = 12 : 16.",
             "speech": "Part 1 is directly 3 is to 4. Part 2: 3 times 4 is 12, so 4 times 4 is 16, giving 12 is to 16."},
            {"lbl": "(iii)-(iv)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(iii) First = 20 → 20 × (4/3) = 80/3 ⇒ 20 : 80/3.   (iv) First = 27 (3 × 9) → 27 : (4 × 9) = 27 : 36.",
             "speech": "Part 3: 20 times 4 thirds is 80 over 3, so 20 is to 80 over 3. Part 4: 3 times 9 is 27, so 4 times 9 is 36, giving 27 is to 36."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 1 • Q4",
        "title": "Figure it Out (p. 166) — Q4: Similar Rectangles A, B, C, D, E",
        "sub": "Which rectangles are similar to each other? Verify by comparing width : height ratios.",
        "diag": {"type": "tiger_frames", "title": "Comparing Rectangles A, B, C, D, E",
                 "frames": [
                     {"lbl": "A (1:3)", "w": 36, "h": 108, "x": 45, "y": 80, "ok": True, "sub": "3:1"},
                     {"lbl": "B (2:3)", "w": 90, "h": 60, "x": 115, "y": 80, "ok": False, "sub": "3:2"},
                     {"lbl": "C (1:2)", "w": 150, "h": 75, "x": 240, "y": 75, "ok": True, "sub": "2:1"},
                     {"lbl": "D (1:3)", "w": 165, "h": 55, "x": 70, "y": 235, "ok": True, "sub": "3:1 (Same as A!)"},
                     {"lbl": "E (1:2)", "w": 80, "h": 40, "x": 280, "y": 245, "ok": True, "sub": "2:1 (Same as C!)"},
                 ]},
        "rows": [
            {"lbl": "METHOD", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Measure longer side : shorter side (length : width) of each rectangle A, B, C, D, E with a scale.",
             "speech": "Question 4, page 166: Measure the length and width of rectangles A, B, C, D, and E using a ruler and simplify their ratios."},
            {"lbl": "RATIOS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "A and D both have length : width = 3 : 1 (tall/thin). C and E both have length : width = 2 : 1. B has 3 : 2.",
             "speech": "Rectangles A and D both have the same ratio of 3 is to 1, even though D is rotated and larger. Rectangles C and E both have the ratio 2 is to 1. Rectangle B is 3 is to 2."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Similar Pairs: (A and D) are similar to each other; (C and E) are similar to each other!",
             "speech": "Therefore, A and D are similar to each other, and C and E are similar to each other!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 1 • Q5",
        "title": "Figure it Out (p. 166) — Q5: Draw Smaller & Bigger Similar Rectangles",
        "sub": "Draw a smaller & bigger rectangle with the same width:height ratio. Why might classmates' drawings differ?",
        "diag": {"type": "tiger_frames", "title": "Scaling a Rectangle Proportionally",
                 "frames": [
                     {"lbl": "Smaller (× 1/2)", "w": 60, "h": 40, "x": 55, "y": 140, "ok": True, "sub": "3:2"},
                     {"lbl": "Given (3 : 2)", "w": 120, "h": 80, "x": 150, "y": 120, "ok": True, "sub": "3:2"},
                     {"lbl": "Bigger (× 1.5)", "w": 180, "h": 120, "x": 300, "y": 100, "ok": True, "sub": "3:2"},
                 ]},
        "rows": [
            {"lbl": "CONSTRUCT", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Measure the given rectangle (say 3 cm × 2 cm, ratio 3:2). Smaller (×1/2) = 1.5 cm × 1 cm. Bigger (×2) = 6 cm × 4 cm.",
             "speech": "Question 5, page 166: If the given rectangle is 3 centimetres by 2 centimetres, a half-size version is 1.5 by 1, and a double-size version is 6 by 4."},
            {"lbl": "EXPLAIN", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Classmates may choose DIFFERENT scale factors (×1.5, ×2, ×3) so their sizes differ — yet ALL are correct!",
             "speech": "Your classmates may choose different scaling factors like 1.5 or 3, so their rectangles will have different sizes."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "No, they are NOT wrong! Similar rectangles have the SAME shape (same ratio 3 : 2) even when sizes differ.",
             "speech": "They are not wrong, because similar rectangles share the same ratio of width to height even when their sizes differ!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 1 • Q6",
        "title": "Figure it Out (p. 166) — Q6 (a) & (b): Brick Wall Ratios",
        "sub": "Find the ratio of grey bricks to coloured bricks in simplest form for walls (a) and (b).",
        "diag": {"type": "brick_wall", "variant": "a", "title": "Wall (a): 9 Grey : 6 Red = 3 : 2"},
        "rows": [
            {"lbl": "WALL (a)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "In 1 repeating block of Wall (a): Grey bricks = 2 + 3 + 4 = 9. Red bricks = 3 + 2 + 1 = 6.",
             "speech": "Question 6, page 166. In one repeating block of wall a, there are 9 grey bricks and 6 red bricks."},
            {"lbl": "ANS (a)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Ratio (a) = 9 : 6. Divide both by HCF 3 → 3 : 2.",
             "speech": "Dividing 9 is to 6 by 3 gives the simplest ratio 3 is to 2."},
            {"lbl": "WALL (b)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "In 1 repeating block of Wall (b): Grey bricks = 16. Brown coloured bricks = 12.",
             "speech": "In one repeating block of wall b, there are 16 grey bricks and 12 brown bricks."},
            {"lbl": "ANS (b)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Ratio (b) = 16 : 12. Divide both by HCF 4 → 4 : 3.",
             "speech": "Dividing 16 is to 12 by 4 gives the simplest ratio 4 is to 3!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 1 • Q7",
        "title": "Figure it Out (p. 167) — Q7: Human Figure Proportions",
        "sub": "Measure head, torso, arms, legs. Draw a figure with equivalent ratios. Why does it look realistic?",
        "diag": {"type": "human_body", "title": "Proportional Human Body Ratios",
                 "note": "Head:Torso ≈ 1:3 | Torso:Arms ≈ 1:1 | Torso:Legs ≈ 2:3"},
        "rows": [
            {"lbl": "MEASURE", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Typical human measurements: Head = 20 cm, Torso = 60 cm, Arms = 60 cm, Legs = 90 cm.",
             "speech": "Question 7, page 167: Measuring a friend, suppose head is 20 cm, torso is 60 cm, arms are 60 cm, and legs are 90 cm."},
            {"lbl": "RATIOS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "head : torso = 20:60 = 1:3;  torso : arms = 60:60 = 1:1;  torso : legs = 60:90 = 2:3.",
             "speech": "The ratios are head to torso 1 is to 3, torso to arms 1 is to 1, and torso to legs 2 is to 3."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "YES! Scaling down (e.g. Head 2 cm, Torso 6 cm, Arms 6 cm, Legs 9 cm) looks realistic because ALL parts stay proportional!",
             "speech": "When you draw a smaller figure keeping those exact same ratios, it looks realistic because every body part is scaled proportionally!"},
        ],
    },
]

# =========================================================================
# PART 3: Trairasika (Ex 8-10), Act 1, Set 2 (Q1-Q2), Inverse Trap & Act 2
# =========================================================================
PART3_TITLE = "TRAIRASIKA (RULE OF 3), EXAMPLES 8–10 & SET 2 (PP. 167–172)"
PART3_SLIDES = [
    {
        "mode": "EXAMPLE", "sec": "TRAIRASIKA",
        "title": "Trairasika (Rule of Three) & Example 8: Mid-Day Meal Rice",
        "sub": "120 students need 15 kg rice. How much for 80 students? + Āryabhaṭa's Cross Multiplication (pp. 167–169).",
        "diag": {"type": "trairasika_cross", "title": "Aryabhata's Rule of 3: ad = bc",
                 "bars": [
                     {"lbl": "120 Students (Pramana a) → 15 kg Rice (Phala b)", "w": 300, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "80 Students (Ichchha c) → 10 kg Rice (Ichchhaphala d)", "w": 200, "col": "#10b981", "col2": "#059669"},
                 ], "note": "d = (b × c) / a = (15 × 80) / 120 = 10 kg"},
        "rows": [
            {"lbl": "RULE OF 3", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "If a : b :: c : d, then ad = bc (cross multiplication), so d = (bc)/a. Āryabhaṭa (199 CE) called this Trairasika!",
             "speech": "Trairasika, the Rule of Three! In a is to b as c is to d, cross multiplication gives a d equals b c, so d equals b c divided by a."},
            {"lbl": "EX 8", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "120 : 15 :: 80 : x. Factor = 80/120 = 2/3. Rice = 15 × (2/3) = 10 kg (or x = (15×80)/120 = 10 kg).",
             "speech": "Example 8: For 120 students, 15 kg of rice is cooked. For 80 students, 80 over 120 is two thirds, so 15 times two thirds equals 10 kg of rice."},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EXAMPLE 9",
        "title": "Example 9 (p. 169): Car Distance — Watch the Units!",
        "sub": "A car travels 90 km in 150 minutes. At the same speed, what distance will it cover in 4 hours?",
        "diag": {"type": "speed_bike", "title": "Same Speed: 150 min : 90 km :: 240 min : x"},
        "rows": [
            {"lbl": "TRAP CHECK", "lblColor": "#f43f5e", "color": "#f8fafc",
             "text": "Can we write 150 : 90 :: 4 : x? NO! 150 is in minutes, 4 is in hours. Convert 4 hours = 4 × 60 = 240 minutes!",
             "speech": "Example 9: A car goes 90 km in 150 minutes. How far in 4 hours? First convert 4 hours to 240 minutes so both times have the same unit!"},
            {"lbl": "FORMULA", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Proportion: 150 : 90 :: 240 : x  ⇒  150 × x = 240 × 90.",
             "speech": "Setting up the proportion 150 is to 90 as 240 is to x, cross multiplication gives 150 x equals 240 times 90."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "x = (240 × 90) / 150 = 21600 / 150 = 144 km. The car covers 144 km in 4 hours.",
             "speech": "Dividing 21,600 by 150 gives x equals 144 kilometres!"},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EXAMPLE 10",
        "title": "Example 10 (pp. 169–170): Himachal vs Meghalaya Tea",
        "sub": "Himachal: 200 g for ₹200. Meghalaya: 1 kg for ₹800. Are ratios proportional? Which is costlier?",
        "diag": {"type": "weighing_bags", "title": "Compare Cost for Equal Weight (1 kg)",
                 "bars": [
                     {"lbl": "Himachal: 200 g = ₹200  →  1 kg = ₹1,000 (1 : 1)", "w": 300, "col": "#f43f5e", "col2": "#be123c"},
                     {"lbl": "Meghalaya: 1000 g = ₹800  →  1 kg = ₹800 (5 : 4)", "w": 240, "col": "#10b981", "col2": "#059669"},
                 ], "note": "1:1 ≠ 5:4 (Not Proportional)  |  Himachal Tea is More Expensive!"},
        "rows": [
            {"lbl": "CONVERT", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Convert 1 kg = 1000 g. Himachal weight:price = 200 : 200 = 1 : 1. Meghalaya = 1000 : 800 = 5 : 4.",
             "speech": "Example 10: Convert 1 kg to 1000 grams. Himachal's ratio is 200 is to 200, or 1 is to 1. Meghalaya's ratio is 1000 is to 800, or 5 is to 4."},
            {"lbl": "COMPARE", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Since 1 : 1 ≠ 5 : 4, they are NOT proportional. For 1 kg (5 × 200 g), Himachal tea costs 5 × ₹200 = ₹1,000.",
             "speech": "Since 1 is to 1 does not equal 5 is to 4, they are not proportional. At 200 rupees per 200 grams, 1 kg of Himachal tea costs 1000 rupees!"},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Not proportional. Himachal Pradesh tea (₹1,000/kg) is MORE EXPENSIVE than Meghalaya tea (₹800/kg).",
             "speech": "Therefore, Himachal Pradesh tea is more expensive than Meghalaya tea."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 2 • Q1",
        "title": "Figure it Out (p. 170) — Q1: Earth's Orbit Around the Sun",
        "sub": "The Earth travels ~940 million km around the Sun in a year. How many km will it travel in a week?",
        "diag": {"type": "solar_orbit", "title": "Earth's Yearly Orbit: 940,000,000 km"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "1 million = 10 lakh = 10⁶. So 940 million km = 940,000,000 km. 1 year = 52 weeks.",
             "speech": "Figure it Out page 170, Question 1: Earth travels 940 million kilometres in 1 year, which is 52 weeks."},
            {"lbl": "PROPORTION", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Let distance in 1 week = x km.  940,000,000 : 52 :: x : 1  ⇒  x = 940,000,000 / 52.",
             "speech": "Setting up 940 million is to 52 as x is to 1, we divide 940 million by 52."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "x ≈ 18,076,923 km (≈ 18.08 million km) per week!",
             "speech": "Earth travels approximately 18,076,923 kilometres in a single week!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 2 • Q2",
        "title": "Figure it Out (pp. 170–171) — Q2: Mason's Bricks for House",
        "sub": "A 10-ft wall needs ~1450 bricks. How many bricks for all outer + inner walls of the house?",
        "diag": {"type": "house_floorplan", "title": "2-Room House Plan: Total Walls = 108 ft"},
        "rows": [
            {"lbl": "WALL LENGTH", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Add all outer + inner walls: 12 + 12 + 12 + 15 + 9 + 15 + 9 + 9 + 9 + 6 = 108 ft.",
             "speech": "Question 2, page 170: Adding every outer wall and the inner dividing wall gives a total wall length of 108 feet."},
            {"lbl": "PROPORTION", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "10 ft : 1450 bricks :: 108 ft : x bricks  ⇒  10 × x = 1450 × 108.",
             "speech": "Since 10 feet requires 1450 bricks, 10 is to 1450 as 108 is to x."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "x = (1450 × 108) / 10 = 145 × 108 = 15,660 bricks!",
             "speech": "Multiplying 145 by 108 gives 15,660 bricks needed to build the house!"},
        ],
    },
    {
        "mode": "CONCEPT", "sec": "TRAPS & ACT 2",
        "title": "Inverse Speed Trap (p. 171) & Activity 1–2 (Shampoo Table)",
        "sub": "Puneeth's father (50 km/h → 2h vs 75 km/h → ?) + Shampoo volume vs price (pp. 170–172).",
        "diag": {"type": "shampoo_bottles", "title": "Activity 2: Shampoo Volume vs Price (Non-Proportional!)"},
        "rows": [
            {"lbl": "INVERSE TRAP", "lblColor": "#f43f5e", "color": "#f8fafc",
             "text": "50 km/h takes 2 hrs (distance = 100 km). At 75 km/h, time = 100/75 = 1 hr 20 min (LESS time!). Cannot use 50:2 :: 75:x!",
             "speech": "On page 171, Puneeth's father rides at 50 kilometres per hour for 2 hours, covering 100 km. At 75 km per hour, he takes LESS time, 1 hour 20 minutes — so Rule of Three does not apply!"},
            {"lbl": "ACTIVITY 1", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Recipe scaling: multiply every ingredient by (new servings / original servings), e.g., for 4 → 15+4 = 19 people, scale × 19/4.",
             "speech": "In Activity 1, to cook your favourite dish for 15 guests, scale every ingredient by the same factor."},
            {"lbl": "ACTIVITY 2", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Shampoo Sachet (6 mL : ₹2) vs Small (180 mL : ₹154): 6:180 = 1:30, but 2:154 = 1:77 ≠ 1:30! Larger packs cost less per mL.",
             "speech": "In Activity 2, volume ratio 6 to 180 is 1 is to 30, while price ratio 2 to 154 is 1 is to 77 — not proportional, because larger bottles give a bulk discount!"},
        ],
    },
]

# =========================================================================
# PART 4: 7.5 Sharing Unequally (Act 3, Ex 11-12), Set 3 (Q1-Q5), 7.6 Units
# =========================================================================
PART4_TITLE = "7.5 SHARING UNEQUALLY, SET 3 (Q1–Q5) & 7.6 UNIT CONVERSIONS"
PART4_SLIDES = [
    {
        "mode": "CONCEPT", "sec": "7.5 SHARING",
        "title": "7.5 Sharing, But Not Equally! — Activity 3 & Formula (pp. 172–174)",
        "sub": "Divide a quantity x in the ratio m : n → parts are m·x/(m+n) and n·x/(m+n).",
        "diag": {"type": "counters_split", "left": 24, "right": 18, "title": "Sharing 42 Counters in Ratio 4 : 3 (Size = 42÷7 = 6)",
                 "note": "4 × 6 = 24  :  3 × 6 = 18"},
        "rows": [
            {"lbl": "ACTIVITY 3", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "12 counters: equal = 6:6 (1:1). Partner 5, you 7 → 5:7. Ratio 3:1 (total 4 parts): 12÷4 = 3 → 9 and 3.",
             "speech": "Section 7.5: Sharing 12 counters in ratio 3 is to 1 gives 3 plus 1 equals 4 groups of size 3, so 9 and 3 counters."},
            {"lbl": "42 COUNTERS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Share 42 in 4 : 3 → Total groups = 4 + 3 = 7. Group size = 42 ÷ 7 = 6. Parts: 4×6 = 24 and 3×6 = 18.",
             "speech": "To share 42 counters in ratio 4 is to 3, divide 42 by 7 groups to get 6 per group: 24 and 18!"},
            {"lbl": "FORMULA", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Dividing x in ratio m : n:  Part 1 = m × x / (m + n),   Part 2 = n × x / (m + n).",
             "speech": "In general, to divide x in ratio m is to n, the two parts are m times x over m plus n, and n times x over m plus n."},
        ],
    },
    {
        "mode": "EXAMPLE", "sec": "EX 11 & 12",
        "title": "Examples 11 & 12 (pp. 174–175): Profit Split & Sand-Cement Mix",
        "sub": "Ex 11: ₹75k:₹25k profit ₹4,000.  Ex 12: 40 kg sand:cement (3:1) → add cement for 5:2.",
        "diag": {"type": "beaker_mix", "title": "Ex 12: Sand (30 kg) + Cement (10 → 12 kg)",
                 "layers": [
                     {"lbl": "Sand = 30 kg (Unchanged)", "h": 120, "col": "rgba(251,191,36,0.65)"},
                     {"lbl": "Cement = 10 kg + 2 kg = 12 kg", "h": 48, "col": "rgba(148,163,184,0.75)"},
                 ], "note": "30 : 12 = 5 : 2  ⇒  Add 2 kg Cement!"},
        "rows": [
            {"lbl": "EX 11", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Investment = 75000 : 25000 = 3 : 1 (total 4 parts). Profit ₹4000 ÷ 4 = ₹1000. Prashanti = ₹3,000; Bhuvan = ₹1,000.",
             "speech": "Example 11: 75,000 to 25,000 simplifies to 3 is to 1. Dividing 4,000 rupees by 4 gives 1,000 per part: Prashanti gets 3,000 and Bhuvan gets 1,000 rupees."},
            {"lbl": "EX 12", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "40 kg in 3:1 → Sand = (3/4)×40 = 30 kg; Cement = (1/4)×40 = 10 kg. Sand stays 30 kg!",
             "speech": "Example 12: 40 kg in ratio 3 is to 1 has 30 kg sand and 10 kg cement."},
            {"lbl": "ANS 12", "lblColor": "#34d399", "color": "#4ade80",
             "text": "New ratio 5 : 2 :: 30 : c  ⇒  c = (2/5) × 30 = 12 kg. Cement to add = 12 − 10 = 2 kg!",
             "speech": "For new ratio 5 is to 2 with 30 kg sand, cement must be two fifths of 30, which is 12 kg. So add 2 kg of cement!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 3 • Q1",
        "title": "Figure it Out (p. 175) — Q1: Divide ₹4,500 in Ratio 2 : 3",
        "sub": "Divide ₹4,500 into two parts in the ratio 2 : 3.",
        "diag": {"type": "rupee_notes_split", "title": "₹4,500 Split into 5 Equal Parts (₹900 each)",
                 "bars": [
                     {"lbl": "Part 1 (2 parts × ₹900) = ₹1,800", "w": 180, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "Part 2 (3 parts × ₹900) = ₹2,700", "w": 270, "col": "#10b981", "col2": "#059669"},
                 ], "note": "Check: ₹1,800 + ₹2,700 = ₹4,500 ✓"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Total amount x = ₹4,500; Ratio m : n = 2 : 3. Total parts = 2 + 3 = 5.",
             "speech": "Figure it Out page 175, Question 1: Divide 4,500 rupees in the ratio 2 is to 3. Total parts equal 2 plus 3 equals 5."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "1 part = 4500 ÷ 5 = ₹900.  First part = 2 × 900 = ₹1,800.  Second part = 3 × 900 = ₹2,700.",
             "speech": "One part is 4,500 divided by 5, which is 900 rupees. So 2 parts equal 1,800 rupees and 3 parts equal 2,700 rupees."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "The two parts are ₹1,800 and ₹2,700.",
             "speech": "The two parts are 1,800 rupees and 2,700 rupees."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 3 • Q2",
        "title": "Figure it Out (p. 175) — Q2: Acid and Water (240 mL, 1 : 5)",
        "sub": "Acid and water are mixed in ratio 1 : 5. In 240 mL of solution, how much acid and water?",
        "diag": {"type": "beaker_mix", "title": "240 mL Solution (1 : 5)",
                 "layers": [
                     {"lbl": "Water = 200 mL (5 parts)", "h": 150, "col": "rgba(56,189,248,0.65)"},
                     {"lbl": "Acid = 40 mL (1 part)", "h": 30, "col": "rgba(244,63,94,0.80)"},
                 ], "note": "40 mL Acid + 200 mL Water = 240 mL"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Total solution = 240 mL; Ratio of Acid : Water = 1 : 5. Total parts = 1 + 5 = 6.",
             "speech": "Question 2, page 175: 240 mL of solution has acid and water in ratio 1 is to 5. Total parts equal 6."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Acid = (1 / 6) × 240 = 40 mL.   Water = (5 / 6) × 240 = 200 mL.",
             "speech": "Acid is 1 sixth of 240, which is 40 mL. Water is 5 sixths of 240, which is 200 mL."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "The solution contains 40 mL of acid and 200 mL of water.",
             "speech": "So the solution contains 40 mL of acid and 200 mL of water."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 3 • Q3",
        "title": "Figure it Out (p. 175) — Q3: Green Paint + 20 mL Yellow",
        "sub": "Blue & yellow in 3 : 5 make 40 mL green paint. Find amounts, then new ratio after adding 20 mL yellow.",
        "diag": {"type": "beaker_mix", "title": "40 mL Green + 20 mL Yellow = 60 mL",
                 "layers": [
                     {"lbl": "Yellow: 25 + 20 = 45 mL", "h": 135, "col": "rgba(250,204,21,0.75)"},
                     {"lbl": "Blue: 15 mL", "h": 45, "col": "rgba(56,189,248,0.80)"},
                 ], "note": "New Ratio = 15 : 45 = 1 : 3"},
        "rows": [
            {"lbl": "PART 1", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "40 mL in 3 : 5 (total 8 parts). Blue = (3/8)×40 = 15 mL;  Yellow = (5/8)×40 = 25 mL.",
             "speech": "Question 3, page 175: 40 mL in ratio 3 is to 5 has 8 total parts. Blue is 15 mL and yellow is 25 mL."},
            {"lbl": "PART 2", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Add 20 mL yellow → New Yellow = 25 + 20 = 45 mL. Blue stays 15 mL.",
             "speech": "Adding 20 mL of yellow gives 45 mL yellow, while blue stays 15 mL."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "New ratio of Blue : Yellow = 15 : 45 = 1 : 3 (dividing by HCF 15).",
             "speech": "Dividing 15 is to 45 by 15 gives the new ratio 1 is to 3!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 3 • Q4",
        "title": "Figure it Out (p. 175) — Q4: Soft Idlis (Rice : Urad Dal = 2 : 1)",
        "sub": "To make 6 cups of idli mixture in ratio 2 : 1, how many cups of rice and urad dal are needed?",
        "diag": {"type": "beaker_mix", "title": "6 Cups Idli Batter (2 : 1)",
                 "layers": [
                     {"lbl": "Rice = 4 Cups (2 parts)", "h": 120, "col": "rgba(248,250,252,0.75)"},
                     {"lbl": "Urad Dal = 2 Cups (1 part)", "h": 60, "col": "rgba(251,191,36,0.75)"},
                 ], "note": "4 : 2 = 2 : 1  |  4 + 2 = 6 Cups"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Total mixture = 6 cups; Ratio of Rice : Urad dal = 2 : 1. Total parts = 2 + 1 = 3.",
             "speech": "Question 4, page 175: 6 cups of idli batter in ratio 2 is to 1 means 3 total parts."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Rice = (2 / 3) × 6 = 4 cups.   Urad dal = (1 / 3) × 6 = 2 cups.",
             "speech": "Rice is 2 thirds of 6, which is 4 cups. Urad dal is 1 third of 6, which is 2 cups."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "You need 4 cups of rice and 2 cups of urad dal.",
             "speech": "You will need 4 cups of rice and 2 cups of urad dal."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 3 • Q5",
        "title": "Figure it Out (p. 175) — Q5: Orange Paint + 1 Bucket Yellow",
        "sub": "1 bucket orange paint has red:yellow = 3:5. Add 1 full bucket of yellow. Find new red:yellow ratio.",
        "diag": {"type": "beaker_mix", "title": "1 Bucket (3/8 Red + 5/8 Yellow) + 1 Bucket Yellow",
                 "layers": [
                     {"lbl": "Yellow = 5/8 + 1 = 13/8 Buckets", "h": 130, "col": "rgba(250,204,21,0.80)"},
                     {"lbl": "Red = 3/8 Bucket", "h": 40, "col": "rgba(239,68,68,0.85)"},
                 ], "note": "3/8 : 13/8  =  3 : 13"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "In 1 bucket (3:5, total 8 parts): Red = 3/8 bucket, Yellow = 5/8 bucket.",
             "speech": "Question 5, page 175: In 1 bucket of orange paint with ratio 3 is to 5, red is 3 eighths and yellow is 5 eighths of a bucket."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Add 1 bucket yellow: New Yellow = 5/8 + 1 = 13/8 buckets. Red remains 3/8 bucket.",
             "speech": "Adding 1 full bucket of yellow makes yellow 5 eighths plus 1, which equals 13 eighths!"},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "New ratio Red : Yellow = (3/8) : (13/8) = 3 : 13.",
             "speech": "So the new ratio of red paint to yellow paint is 3 is to 13!"},
        ],
    },
    {
        "mode": "CONCEPT", "sec": "7.6 UNITS",
        "title": "7.6 Unit Conversions Reference (p. 176)",
        "sub": "Length, Area, Volume & Temperature conversion formulas used in proportionality.",
        "diag": {"type": "unit_ruler_bridge", "title": "Key Conversion Factors",
                 "bars": [
                     {"lbl": "Length: 1 m = 3.281 ft", "w": 200, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "Area: 1 acre = 43,560 sq ft  |  1 ha = 10,000 m² = 2.471 acres", "w": 310, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "Volume: 1 mL = 1 cc  |  1 L = 1,000 mL", "w": 240, "col": "#fbbf24", "col2": "#d97706"},
                     {"lbl": "Temp: F = (9/5)C + 32  |  C = (5/9)(F − 32)  [25°C = 77°F]", "w": 270, "col": "#a855f7", "col2": "#7e22ce"},
                 ], "note": "Always convert to matching units before setting up proportions!"},
        "rows": [
            {"lbl": "LENGTH/AREA", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "1 m = 3.281 ft;  1 sq m = 10.764 sq ft;  1 acre = 43,560 sq ft;  1 hectare = 10,000 m² = 2.471 acres.",
             "speech": "Section 7.6: Key unit conversions. 1 metre is 3.281 feet, 1 acre is 43,560 square feet, and 1 hectare is 10,000 square metres or 2.471 acres."},
            {"lbl": "VOL & TEMP", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "1 mL = 1 cc;  1 L = 1,000 mL.  Fahrenheit = (9/5)×C + 32;  Celsius = (5/9)×(F − 32). Ex: 25°C = 77°F.",
             "speech": "1 litre is 1,000 millilitres, and Fahrenheit equals nine fifths Celsius plus 32, so 25 degrees Celsius is 77 degrees Fahrenheit."},
        ],
    },
]

# =========================================================================
# PART 5: Figure it Out Set 4 (pp. 176-177, Q1-Q12) + Summary + Binairo
# =========================================================================
PART5_TITLE = "FIGURE IT OUT SET 4 (Q1–Q12), SUMMARY & BINAIRO PUZZLES"
PART5_SLIDES = [
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q1",
        "title": "Figure it Out (p. 176) — Q1: Anagh's Fruit Drink",
        "sub": "Anagh mixes 600 mL of orange juice with 900 mL of apple juice. Write ratio in simplest form.",
        "diag": {"type": "beaker_mix", "title": "Fruit Drink: 600 mL Orange : 900 mL Apple",
                 "layers": [
                     {"lbl": "Apple Juice = 900 mL (3 parts)", "h": 120, "col": "rgba(250,204,21,0.65)"},
                     {"lbl": "Orange Juice = 600 mL (2 parts)", "h": 80, "col": "rgba(249,115,22,0.80)"},
                 ], "note": "600 : 900 ÷ 300 = 2 : 3"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Orange juice = 600 mL; Apple juice = 900 mL. Ratio = 600 : 900.",
             "speech": "Figure it Out page 176, Question 1: Anagh mixes 600 mL orange juice with 900 mL apple juice."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "HCF of 600 and 900 = 300. Divide both by 300: (600÷300) : (900÷300) = 2 : 3.",
             "speech": "Dividing 600 is to 900 by their H C F 300 gives the simplest form 2 is to 3."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q2",
        "title": "Figure it Out (p. 176) — Q2: School Trip Buses",
        "sub": "3 full buses carried 162 people last year. This year 204 people go. How many buses? All full?",
        "diag": {"type": "school_buses", "title": "Bus Capacity = 162 ÷ 3 = 54 Seats/Bus",
                 "bars": [
                     {"lbl": "3 Buses = 162 seats", "w": 220, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "4 Buses = 216 seats (204 people + 12 vacant!)", "w": 300, "col": "#10b981", "col2": "#059669"},
                 ], "note": "Need 4 Buses (Not all full: 12 seats empty)"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "3 buses = 162 people (full) ⇒ 1 bus capacity = 162 ÷ 3 = 54 seats.",
             "speech": "Question 2, page 176: 3 full buses carried 162 people, so each bus holds 54 people."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "For 204 people: 204 ÷ 54 = 34/9 = 3.78 buses → Since buses are whole, we need 4 buses!",
             "speech": "For 204 people, 204 divided by 54 is 3.78, so we must hire 4 buses."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "4 buses needed. Total seats = 4 × 54 = 216. Vacant seats = 216 − 204 = 12 → NO, not all full!",
             "speech": "4 buses have 216 seats, leaving 12 seats vacant, so not all buses will be full."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q3",
        "title": "Figure it Out (p. 176) — Q3: Delhi vs Mumbai Population Density",
        "sub": "Delhi: 30M in 1,484 km². Mumbai: 20M in 550 km². Which city is more crowded?",
        "diag": {"type": "city_density", "title": "People per sq. km: Delhi vs Mumbai"},
        "rows": [
            {"lbl": "DELHI", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Density = 30,000,000 / 1,484 ≈ 20,216 people per sq. km.",
             "speech": "Question 3, page 176: Dividing Delhi's 30 million people by 1,484 square km gives about 20,216 people per square km."},
            {"lbl": "MUMBAI", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Density = 20,000,000 / 550 ≈ 36,364 people per sq. km.",
             "speech": "Dividing Mumbai's 20 million people by 550 square km gives about 36,364 people per square km."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "MUMBAI is more crowded because it has ~36,364 people/km² vs Delhi's ~20,216 people/km².",
             "speech": "Therefore, Mumbai is much more crowded!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q4",
        "title": "Figure it Out (p. 176) — Q4: Crane's Neck Ratio (4 : 6)",
        "sub": "A crane (155 cm) has neck : rest of body = 4 : 6. If you had this ratio, how tall would your neck be?",
        "diag": {"type": "human_body", "title": "Crane Ratio 4 : 6 Applied to Human Height",
                 "note": "Neck = (4 / 10) × Height  (e.g. 150 cm → 60 cm neck!)"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Neck : Rest of body = 4 : 6. Total parts = 4 + 6 = 10.",
             "speech": "Question 4, page 176: A crane's neck to rest of body is 4 is to 6, making 10 total parts."},
            {"lbl": "FORMULA", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Neck height = (4 / 10) × Your total height = 0.4 × Height.",
             "speech": "So neck length is 4 tenths of total height."},
            {"lbl": "EXAMPLE", "lblColor": "#34d399", "color": "#4ade80",
             "text": "If your height is 150 cm: Neck = (4/10) × 150 = 60 cm! (For the crane: (4/10)×155 = 62 cm).",
             "speech": "For a student who is 150 centimetres tall, their neck would be 60 centimetres long!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q5",
        "title": "Figure it Out (pp. 176–177) — Q5: Ancient Lilavati Saffron Problem",
        "sub": "If 2½ palas of saffron cost 3/7 niskas, what quantity can be bought for 9 niskas?",
        "diag": {"type": "proportion_balance", "title": "Lilavati Trairasika: 3/7 : 5/2 :: 9 : x",
                 "bars": [
                     {"lbl": "3/7 niskas  →  2.5 (5/2) palas", "w": 120, "col": "#fbbf24", "col2": "#d97706"},
                     {"lbl": "9 niskas (× 21)  →  52.5 palas", "w": 310, "col": "#10b981", "col2": "#059669"},
                 ], "note": "x = (5/2 × 9) ÷ (3/7) = 105/2 = 52.5 palas"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Cost = 3/7 niskas for 2½ = 5/2 palas. Budget = 9 niskas → Let quantity = x palas.",
             "speech": "Question 5, from Bhaskaracharya's Lilavati: 5 halves palas of saffron cost 3 sevenths niskas. How much for 9 niskas?"},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(3/7) : (5/2) :: 9 : x  ⇒  (3/7) × x = (5/2) × 9  ⇒  x = (45/2) × (7/3) = 15 × 7 / 2 = 105/2.",
             "speech": "By cross multiplication, x equals 45 halves times 7 thirds, which simplifies to 105 over 2."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "x = 52.5 palas (52½ palas) of saffron can be bought for 9 niskas!",
             "speech": "So 52.5 palas of saffron can be bought for 9 niskas!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q6",
        "title": "Figure it Out (p. 177) — Q6: Harmain's Age (Ratio 1 : 2)",
        "sub": "Harmain is 1 year old; her elder brother is 5. What will Harmain's age be when their ratio is 1 : 2?",
        "diag": {"type": "age_timeline", "title": "Ages Grow Together (+x Years)",
                 "bars": [
                     {"lbl": "Now: Harmain 1, Brother 5 (Diff = 4 yrs)", "w": 160, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "After 3 yrs: Harmain 4, Brother 8  →  4 : 8 = 1 : 2 ✓", "w": 280, "col": "#10b981", "col2": "#059669"},
                 ], "note": "Harmain's Age = 4 years (after 3 years)"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Present ages: Harmain = 1 yr, Brother = 5 yrs. Let ratio become 1 : 2 after x years.",
             "speech": "Question 6, page 177: Harmain is 1 and her brother is 5. Let the ratio be 1 is to 2 after x years."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(1 + x) / (5 + x) = 1 / 2  ⇒  2(1 + x) = 5 + x  ⇒  2 + 2x = 5 + x  ⇒  x = 3 years.",
             "speech": "Cross multiplying 1 plus x over 5 plus x equals 1 half gives 2 plus 2 x equals 5 plus x, so x equals 3 years."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Harmain's age = 1 + 3 = 4 years (Brother = 8 years; 4 : 8 = 1 : 2).",
             "speech": "So Harmain's age will be 4 years, when her brother is 8!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q7",
        "title": "Figure it Out (p. 177) — Q7: Mass of 1 Litre of Gold",
        "sub": "Mass of equal volumes of gold and water are in ratio 37 : 2. If 1 L water = 1 kg, find 1 L gold.",
        "diag": {"type": "density_cubes", "title": "Equal Volume (1 Litre): Gold vs Water",
                 "bars": [
                     {"lbl": "1 L Water = 1 kg (2 parts)", "w": 80, "col": "#38bdf8", "col2": "#0284c7"},
                     {"lbl": "1 L Gold = 18.5 kg (37 parts!)", "w": 330, "col": "#fbbf24", "col2": "#d97706"},
                 ], "note": "37 : 2 :: x : 1  ⇒  x = 37/2 = 18.5 kg"},
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Gold : Water (equal volumes) = 37 : 2. Mass of 1 L water = 1 kg. Let 1 L gold = x kg.",
             "speech": "Question 7, page 177: Equal volumes of gold and water have masses in the ratio 37 is to 2."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "37 : 2 :: x : 1  ⇒  2 × x = 37 × 1  ⇒  x = 37 / 2 = 18.5 kg.",
             "speech": "Setting up 37 is to 2 as x is to 1, we get x equals 37 divided by 2, which is 18.5 kg."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "The mass of 1 litre of gold is 18.5 kg!",
             "speech": "1 litre of gold weighs 18.5 kilograms!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q8",
        "title": "Figure it Out (p. 177) — Q8: Cow Manure for 200 ft × 500 ft Plot",
        "sub": "10 tonnes manure per 1 acre. How much manure for a 200 ft × 500 ft tomato plot?",
        "diag": {"type": "land_acre_grid", "title": "Plot Area = 100,000 sq ft vs 1 Acre = 43,560 sq ft",
                 "bars": [
                     {"lbl": "1 Acre = 43,560 sq ft → 10 tonnes (10,000 kg)", "w": 170, "col": "#10b981", "col2": "#059669"},
                     {"lbl": "Plot = 100,000 sq ft (2.2957 acres) → 22.96 tonnes", "w": 320, "col": "#fbbf24", "col2": "#d97706"},
                 ], "note": "x = (100,000 × 10,000) / 43,560 ≈ 22,956.8 kg"},
        "rows": [
            {"lbl": "UNITS", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "1 acre = 43,560 sq. ft. 10 tonnes = 10,000 kg. Plot area = 200 × 500 = 100,000 sq. ft.",
             "speech": "Question 8, page 177: 1 acre is 43,560 square feet, and the plot area is 200 times 500 equals 100,000 square feet."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "10,000 : 43,560 :: x : 100,000  ⇒  x = (100,000 × 10,000) / 43,560 ≈ 22,956.8 kg.",
             "speech": "By cross multiplication, x equals 100,000 times 10,000 divided by 43,560, which is 22,956.8 kg."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "He should buy 22,956.8 kg (≈ 22.96 tonnes) of cow manure.",
             "speech": "So the farmer should buy 22,956.8 kilograms, or about 22.96 tonnes, of cow manure."},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q9 & Q10",
        "title": "Figure it Out (p. 177) — Q9 (Tap 10 L) & Q10 (Land Cost)",
        "sub": "Q9: 500 mL in 15 s → 10 L time?   Q10: 1 acre = ₹15,00,000 → 2,400 sq. ft. cost?",
        "diag": {"type": "water_tap_bucket", "title": "Q9: 500 mL (15s) × 20 = 10 L (300s = 5 min)",
                 "layers": [
                     {"lbl": "10 Litres = 10,000 mL (20 mugs)", "h": 145, "col": "rgba(56,189,248,0.70)"},
                     {"lbl": "1 Mug = 500 mL (15 sec)", "h": 25, "col": "rgba(16,185,129,0.85)"},
                 ], "note": "Q10: (2400/43560) × ₹15,00,000 ≈ ₹82,645"},
        "rows": [
            {"lbl": "Q9", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "10 L = 10,000 mL. Ratio 500 : 15 :: 10000 : t  ⇒  t = (10000×15)/500 = 300 seconds = 5 minutes!",
             "speech": "Question 9: 10 litres is 10,000 millilitres, which is 20 mugs of 500 mL. 20 times 15 seconds is 300 seconds, or 5 minutes!"},
            {"lbl": "Q10", "lblColor": "#34d399", "color": "#4ade80",
             "text": "1 acre = 43,560 sq. ft. Cost of 2,400 sq. ft = (2,400 / 43,560) × 15,00,000 ≈ ₹82,645!",
             "speech": "Question 10: 1 acre equals 43,560 square feet. Multiplying 2,400 over 43,560 by 15 lakh gives approximately 82,645 rupees!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q11",
        "title": "Figure it Out (p. 177) — Q11: Tractor vs Pair of Oxen (20 Acres)",
        "sub": "Tractor is 4× faster than oxen. Oxen take 6 hrs/acre. Time for 20 acres by oxen vs tractor?",
        "diag": {"type": "tractor_oxen", "title": "20-Acre Ploughing: Oxen (120h) vs Tractor (30h)"},
        "rows": [
            {"lbl": "OXEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Oxen take 6 hours for 1 acre. For 20 acres: 20 × 6 = 120 hours.",
             "speech": "Question 11, page 177: A pair of oxen takes 6 hours per acre, so 20 acres take 20 times 6 equals 120 hours."},
            {"lbl": "TRACTOR", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Tractor is 4× faster → takes 1/4 of the time: 6 ÷ 4 = 1.5 hours per acre.",
             "speech": "Since the tractor is 4 times faster, it takes 6 divided by 4, or 1.5 hours per acre."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Tractor time for 20 acres = 20 × 1.5 = 30 hours (or 120 ÷ 4 = 30 hours)!",
             "speech": "For 20 acres, the tractor takes 20 times 1.5, which is just 30 hours!"},
        ],
    },
    {
        "mode": "EXERCISE", "sec": "SET 4 • Q12",
        "title": "Figure it Out (p. 177) — Q12: ₹10 Cupro-Nickel Coin Metal Cost",
        "sub": "Copper : Nickel = 3 : 1; coin mass = 7.74 g. Copper = ₹906/kg, Nickel = ₹1,341/kg. Find metal cost.",
        "diag": {"type": "coin_alloy", "title": "₹10 Cupro-Nickel Coin (7.74 g in 3 : 1)"},
        "rows": [
            {"lbl": "MASSES", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Total parts = 3 + 1 = 4. Copper = (3/4)×7.74 = 5.805 g = 0.005805 kg. Nickel = (1/4)×7.74 = 1.935 g = 0.001935 kg.",
             "speech": "Question 12, page 177: Splitting 7.74 grams in the ratio 3 is to 1 gives 5.805 grams of copper and 1.935 grams of nickel."},
            {"lbl": "COSTS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Copper cost = 0.005805 × ₹906 = ₹5.259 ≈ ₹5.26.  Nickel cost = 0.001935 × ₹1341 = ₹2.595 ≈ ₹2.59.",
             "speech": "Multiplying by their per-kilogram prices gives 5 rupees 26 paise for copper and 2 rupees 59 paise for nickel."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Copper = ₹5.26, Nickel = ₹2.59 → Total Metal Cost = ₹5.26 + ₹2.59 = ₹7.85!",
             "speech": "So the total cost of the metals in a 10-rupee coin is 7 rupees 85 paise!"},
        ],
    },
    {
        "mode": "SUMMARY", "sec": "SUMMARY & BINAIRO",
        "title": "Chapter 7 Summary & Puzzle Time: Binairo (pp. 177–178)",
        "sub": "Equal horizontal & vertical lines per row/col, no 3 adjacent, all rows/cols unique.",
        "diag": {"type": "binairo_grid", "title": "Solved Binairo Example (6×6)",
                 "grid": ["-||--|", "|-||-|", "||-|-|", "-||--|", "|-||-|", "||-|-|"],
                 "note": "Each row & col has 3 '|' and 3 '−', no 3 in a row!"},
        "rows": [
            {"lbl": "SUMMARY", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Ratio a:b; Proportion a:b::c:d iff ad = bc; Dividing x in m:n gives m·x/(m+n) and n·x/(m+n).",
             "speech": "Let us summarize Chapter 7! Two ratios are proportional when cross products match, and dividing x in ratio m is to n splits it by m plus n total parts."},
            {"lbl": "BINAIRO", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Rules: (1) 3 '−' and 3 '|' per row/col, (2) never 3 same adjacent (e.g. || → − on both sides!), (3) unique rows & cols.",
             "speech": "In Puzzle Time Binairo, fill each 6 by 6 grid with 3 horizontal and 3 vertical bars per row and column, never placing three identical bars side by side!"},
        ],
    },
]


async def gen_tts(text, out_mp3):
    if out_mp3.exists() and out_mp3.stat().st_size > 1000:
        return
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=RATE)
            await comm.save(str(out_mp3))
            return
        except Exception:
            if attempt == 3:
                raise
            await asyncio.sleep(2 * (attempt + 1))


def get_dur(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def build_part(part_num, part_title, slides):
    out_dir = Path(f"videos/maths8_ch7_part{part_num}_16x9")
    audio_dir = out_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    t = 0.0
    concat_files = []
    for si, s in enumerate(slides):
        s["t0"] = round(t, 3)
        for ri, r in enumerate(s["rows"]):
            raw_mp3 = audio_dir / f"s{si:02d}_r{ri:02d}_raw.mp3"
            trim_wav = audio_dir / f"s{si:02d}_r{ri:02d}.wav"
            asyncio.run(gen_tts(r["speech"], raw_mp3))
            subprocess.run([
                "ffmpeg", "-y", "-i", str(raw_mp3),
                "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-40dB,areverse",
                "-ar", "48000", "-ac", "2", str(trim_wav),
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            dur = get_dur(trim_wav)
            r["t0"] = round(t, 3)
            r["t1"] = round(t + dur, 3)
            t += dur + 0.30
            concat_files.append(trim_wav)

            sil_wav = audio_dir / f"s{si:02d}_r{ri:02d}_sil.wav"
            subprocess.run([
                "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                "-t", "0.30", str(sil_wav),
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            concat_files.append(sil_wav)

        hold_wav = audio_dir / f"s{si:02d}_hold.wav"
        subprocess.run([
            "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-t", "0.80", str(hold_wav),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        concat_files.append(hold_wav)
        t += 0.80
        s["t1"] = round(t, 3)

    concat_txt = out_dir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in concat_files), encoding="utf-8")
    voice_wav = out_dir / "voice.wav"
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-c", "copy", str(voice_wav),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    cut_mp4 = out_dir / "cut.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={t:.3f}",
        "-i", str(voice_wav),
        "-c:v", "libopenh264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(cut_mp4),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    story_js = out_dir / "story.js"
    story_js.write_text(make_story_js(slides, t, part_title, part_num), encoding="utf-8")

    edit_json = out_dir / "edit.json"
    edit_json.write_text(json.dumps({
        "input": "cut.mp4",
        "output": "final.mp4",
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "style": "chalk-talk",
        "story": "story.js",
        "duration": round(t, 3),
    }, indent=2), encoding="utf-8")
    print(f"Built Ch7 Part {part_num}: {len(slides)} slides, {t:.1f}s -> {out_dir}")


if __name__ == "__main__":
    parts = [
        (1, PART1_TITLE, PART1_SLIDES),
        (2, PART2_TITLE, PART2_SLIDES),
        (3, PART3_TITLE, PART3_SLIDES),
        (4, PART4_TITLE, PART4_SLIDES),
        (5, PART5_TITLE, PART5_SLIDES),
    ]
    sel = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else [1, 2, 3, 4, 5]
    for pnum, ptitle, pslides in parts:
        if pnum in sel:
            build_part(pnum, ptitle, pslides)
