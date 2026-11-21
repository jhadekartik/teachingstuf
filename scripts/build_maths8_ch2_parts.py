#!/usr/bin/env python3
"""
Unified full-detail builder for Class 8 Maths (Ganita Prakash) Chapter 2: Power Play
All 38 pages of hegp102.pdf across 3 Parts (~15 min each, ~45 min total).
- 1 Question = 1 Dedicated Slide, verbatim PDF questions, full exam-wise step-by-step answers.
- No exam tricks; horizontal center watermark; pure #000000 black board; ZERO boxes.
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths8_ch2_engine import make_story_js

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"


def probe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


PARTS = {
    1: {
        "title": "EXPONENTS, LAWS OF POWERS & COMBINATIONS",
        "dir": ROOT / "videos" / "maths8_ch2_part1_16x9",
        "slides": [
            {
                "mode": "CONCEPT", "badge": "P. 19",
                "title": "2.1 Experiencing the Power Play: An Impossible Venture!",
                "sub": "Take a sheet of paper (thickness 0.001 cm). Can we fold it 46 times to reach the Moon?",
                "diag": "paper_fold_growth", "diag_title": "Exponential Thickness by Paper Folds",
                "rows": [
                    {"tag": "ESTU & ROXIE", "col": "#38bdf8", "text": "Estu says a sheet can't be folded more than 7 times; Roxie asks about thinner tissue paper.", "speak": "Welcome to Class 8 Maths Chapter 2, Power Play! In Section 2.1, Estu and Roxie try folding a sheet of paper in half over and over. Physically, even thin paper becomes too thick and stiff after about 7 folds."},
                    {"tag": "QUESTION", "col": "#fde047", "text": "Suppose we could fold a 0.001 cm sheet 30 times or 46 times. How thick would it be?", "speak": "Now imagine there is no physical limit. The teacher challenges them: if you fold a 0.001 centimetre sheet 46 times, it will become so thick that it can reach the Moon!"},
                    {"tag": "EACH FOLD", "col": "#f8fafc", "text": "1 fold = 2 layers (0.002 cm); 2 folds = 4 layers (0.004 cm); 3 folds = 8 layers (0.008 cm).", "speak": "Let us check why! Each fold doubles the number of layers and doubles the thickness: 0.001 becomes 0.002, then 0.004, then 0.008 centimetres."},
                    {"tag": "46 FOLDS", "col": "#4ade80", "text": "At 46 folds, thickness = 2⁴⁶ × 0.001 cm ≈ 7,03,687 km > Moon distance (3,84,400 km)!", "speak": "By 46 folds, 2 power 46 times 0.001 centimetres is over 7 lakh kilometres — easily reaching past the Moon at 3,84,400 kilometres!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 20",
                "title": "Paper Folding Table: Folds 1 to 17 (Doubling Every Step)",
                "sub": "Observe how thickness grows from 0.002 cm at Fold 1 to ≈ 131 cm at Fold 17.",
                "diag": "paper_fold_growth", "diag_title": "Thickness Growth (Folds 1–46)",
                "rows": [
                    {"tag": "FOLDS 1–6", "col": "#f8fafc", "text": "1: 0.002 cm | 2: 0.004 cm | 3: 0.008 cm | 4: 0.016 cm | 5: 0.032 cm | 6: 0.064 cm.", "speak": "Let us examine the textbook table on page 20. From Fold 1 to Fold 6, thickness grows slowly from 0.002 to 0.064 centimetres."},
                    {"tag": "FOLD 10", "col": "#38bdf8", "text": "7: 0.128 | 8: 0.256 | 9: 0.512 | 10: 1.024 cm (just above 1 cm!).", "speak": "By Fold 10, it crosses 1 centimetre at 1.024 centimetres."},
                    {"tag": "FOLDS 11–17", "col": "#fde047", "text": "11: 2.048 | 12: 4.096 | 13: 8.192 | 14: 16.384 | 15: 32.768 | 16: 65.536 | 17: ≈ 131 cm.", "speak": "Keep doubling: at Fold 14 it is 16.384 centimetres, at Fold 16 it is 65.536 centimetres, and at Fold 17 it is approximately 131 centimetres, a little over 4 feet."},
                    {"tag": "SYMBOL ≈", "col": "#4ade80", "text": "Note: The symbol '≈' means 'approximately equal to' (131.072 cm ≈ 131 cm).", "speak": "Notice the textbook introduces the symbol 'approximately equal to', because 65.536 times 2 is 131.072, rounded to 131 centimetres."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 20 TABLE",
                "title": "Filling the Paper Folding Table: Folds 18 to 45",
                "sub": "Complete the tables on p. 20 and compare with Burj Khalifa (830 m), planes (10.7 km), Mariana Trench (11 km).",
                "diag": None,
                "rows": [
                    {"tag": "FOLDS 18–26", "col": "#f8fafc", "text": "18: ≈262 cm | 20: ≈10.4 m | 22: ≈42 m | 24: ≈168 m | 26: ≈670 m (near Burj Khalifa 830 m!).", "speak": "Let us fill the remaining textbook tables on page 20. Fold 20 is about 10.4 metres, Fold 24 is 168 metres, and Fold 26 reaches 670 metres — almost the 830-metre height of Burj Khalifa!"},
                    {"tag": "FOLDS 27–30", "col": "#38bdf8", "text": "27: ≈1.3 km | 28: ≈2.7 km | 29: ≈5.4 km | 30: ≈10.7 km (aeroplane height; Mariana Trench = 11 km).", "speak": "At Fold 27 we pass 1.3 kilometres, Fold 29 is 5.4 kilometres, and Fold 30 is 10.7 kilometres — where aeroplanes fly, and nearly the 11-kilometre depth of the Mariana Trench!"},
                    {"tag": "FOLDS 31–40", "col": "#fde047", "text": "31: ≈21.5 km | 35: ≈343 km | 40: ≈10,995 km (almost Earth's diameter!).", "speak": "From Fold 31 to 40, thickness explodes from 21.5 kilometres to 343 kilometres at Fold 35, and 10,995 kilometres at Fold 40."},
                    {"tag": "FOLDS 41–45", "col": "#4ade80", "text": "41: ≈22,000 km | 42: ≈44,000 km | 43: ≈88,000 km | 44: ≈1,76,000 km | 45: ≈3,51,843 km.", "speak": "By Fold 45 it is 3,51,843 kilometres, and one more fold at 46 gives over 7 lakh kilometres, passing the Moon!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 21",
                "title": "Multiplicative (Exponential) Growth: 1024× Every 10 Folds",
                "sub": "Notice the change after 2 folds, 3 folds, and 10 folds in the p. 21 table.",
                "diag": None,
                "rows": [
                    {"tag": "2 & 3 FOLDS", "col": "#f8fafc", "text": "After 2 folds: thickness becomes 4× (2×2). After 3 folds: becomes 8× (2×2×2).", "speak": "On page 21, we analyse how fast this multiplicative or exponential growth is. After 2 folds, thickness increases 4 times; after any 3 folds, it increases 8 times."},
                    {"tag": "10 FOLDS", "col": "#38bdf8", "text": "After any 10 folds: thickness multiplies by 2¹⁰ = 1024 times!", "speak": "Remarkably, from any starting point, 10 more folds always multiply the thickness by 1024 times!"},
                    {"tag": "CHECK TABLE", "col": "#fde047", "text": "0→10: 1.024÷0.001 = 1024 | 10→20: 10.485 m ÷ 1.024 cm = 1024 | 20→30: 1024 | 30→40: 1024.", "speak": "The table confirms: 0 to 10 folds is 1024 times, 10 to 20 is 1024 times, 20 to 30 is 1024 times, and 30 to 40 is 1024 times."},
                    {"tag": "KEY IDEA", "col": "#4ade80", "text": "Exponential growth multiplies by a fixed factor repeatedly, causing huge jumps quickly.", "speak": "That is why exponential growth is so powerful compared to adding a fixed amount."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 21–22",
                "title": "2.2 Exponential Notation and Operations: Base & Exponent",
                "sub": "How do we write repeated multiplication n × n × ... × n (a times) in shorthand?",
                "diag": None,
                "rows": [
                    {"tag": "SHORTHAND", "col": "#fde047", "text": "n × n × ... × n (a times) = nᵃ, where n is the Base and a is the Exponent / Power.", "speak": "In Section 2.2, we write repeated multiplication using exponential notation. Multiplying n by itself a times is written n to the power a. Here n is the base and a is the exponent or power."},
                    {"tag": "READING", "col": "#f8fafc", "text": "n² ('n squared'), n³ ('n cubed'), 5⁴ = 5×5×5×5 = 625 ('5 raised to the power 4').", "speak": "For example, 5 power 4 equals 5 times 5 times 5 times 5 equals 625. It is read as 5 raised to the power 4, or 4th power of 5."},
                    {"tag": "POWERS OF 5", "col": "#38bdf8", "text": "Exponents of the form 5ⁿ (5¹, 5², 5³, 5⁴...) are called powers of 5.", "speak": "Expressions like 5 power 1, 5 squared, 5 cube, 5 power 4 are called powers of 5."},
                    {"tag": "MULTIPLE", "col": "#4ade80", "text": "a×a×a×b×b = a³b²;   a×a×b×b×b×b = a²b⁴.", "speak": "With two different variables, a times a times a times b times b is written a cubed b squared."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 22 ?",
                "title": "In-Text Questions (p. 22): 10-Fold Expression & 4+4+4 vs 4×4×4",
                "sub": "Which expression describes the thickness of a sheet of paper after 10 folds (initial thickness v)?",
                "diag": None,
                "rows": [
                    {"tag": "OPTIONS", "col": "#f8fafc", "text": "(i) 10v   (ii) 10 + v   (iii) 2 × 10 × v   (iv) 2¹⁰   (v) 2¹⁰v   (vi) 10²v", "speak": "Look at the page 22 question: if initial thickness is v, what is the thickness after 10 folds?"},
                    {"tag": "SOLUTION", "col": "#38bdf8", "text": "Each fold multiplies by 2, so 10 folds multiply v by 2¹⁰ (= 1024): v × 2¹⁰ = 2¹⁰v.", "speak": "Each fold multiplies thickness by 2, so 10 folds multiply v by 2 power 10, which is 2 power 10 times v."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Correct option: (v) 2¹⁰v.", "speak": "Therefore, option 5, 2 power 10 v, is the correct answer!"},
                    {"tag": "CAUTION", "col": "#fde047", "text": "Remember: 4 + 4 + 4 = 3 × 4 = 12 (addition), whereas 4 × 4 × 4 = 4³ = 64 (multiplication)!", "speak": "Also remember the key difference: 4 plus 4 plus 4 is 3 times 4 equals 12, whereas 4 times 4 times 4 is 4 cube equals 64."},
                ],
            },
            {
                "mode": "EXAMPLE", "badge": "P. 22 EX",
                "title": "Worked Example (p. 22): Prime Factorisation of 32,400",
                "sub": "Express the number 32400 as a product of its prime factors and represent them in exponential form.",
                "diag": None,
                "rows": [
                    {"tag": "STEP 1", "col": "#f8fafc", "text": "Divide by 2 repeatedly: 32400 ÷ 2 = 16200 → 8100 → 4050 → 2025 (four 2s).", "speak": "Let us solve the page 22 worked example for 32,400. Dividing by 2 four times brings 32,400 down to 2025."},
                    {"tag": "STEP 2", "col": "#f8fafc", "text": "Divide by 5 repeatedly: 2025 ÷ 5 = 405 → 81 (two 5s).", "speak": "Next, 2025 ends in 5, so divide by 5 twice to reach 81."},
                    {"tag": "STEP 3", "col": "#f8fafc", "text": "Divide by 3 repeatedly: 81 ÷ 3 = 27 → 9 → 3 → 1 (four 3s).", "speak": "Finally, 81 divided by 3 four times reaches 1."},
                    {"tag": "EXPANDED", "col": "#fde047", "text": "32400 = 2 × 2 × 2 × 2 × 5 × 5 × 3 × 3 × 3 × 3.", "speak": "So 32,400 equals four 2s, two 5s, and four 3s multiplied together."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "In exponential form: 32400 = 2⁴ × 5² × 3⁴.", "speak": "In exponential form, 32,400 equals 2 power 4 times 5 squared times 3 power 4."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 22 ?",
                "title": "In-Text Questions (p. 22): Negative Bases & Powers of Zero",
                "sub": "What is (-1)⁵? Is it positive or negative? What about (-1)⁵⁶? Verify (-2)⁴ = 16. What is 0², 0⁵, 0ⁿ?",
                "diag": None,
                "rows": [
                    {"tag": "(-1)⁵", "col": "#f8fafc", "text": "(-1)⁵ = (-1)×(-1)×(-1)×(-1)×(-1) = -1 (NEGATIVE, since exponent 5 is odd).", "speak": "Let us answer the three questions at the bottom of page 22. Minus 1 power 5 is minus 1, which is negative because 5 is odd."},
                    {"tag": "(-1)⁵⁶", "col": "#38bdf8", "text": "(-1)⁵⁶ = +1 (POSITIVE, since 56 is even; pairs of (-1)×(-1) = +1).", "speak": "Minus 1 power 56 is plus 1, which is positive because 56 is even."},
                    {"tag": "VERIFY", "col": "#fde047", "text": "(-2)⁴ = (-2)×(-2)×(-2)×(-2) = (+4) × (+4) = 16. Verified!", "speak": "Next, minus 2 power 4 is minus 2 multiplied four times, which gives 4 times 4 equals 16. Verified!"},
                    {"tag": "ZERO", "col": "#4ade80", "text": "0² = 0×0 = 0;  0⁵ = 0;  In general, 0ⁿ = 0 for any counting number n > 0.", "speak": "And in the green box: 0 squared is 0, 0 power 5 is 0, and 0 power n is always 0 for any counting number n."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 22 Q1",
                "title": "Figure it Out (p. 22) — Question 1",
                "sub": "Express the following in exponential form: (i) 6×6×6×6  (ii) y×y  (iii) b×b×b×b  (iv) 5×5×7×7×7  (v) 2×2×a×a  (vi) a×a×a×c×c×c×c×d",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#f8fafc", "text": "6 × 6 × 6 × 6 = 6⁴   (6 multiplied 4 times).", "speak": "Now let us solve Figure it Out page 22 Question 1, every subpart down by down. Part 1: 6 multiplied 4 times is 6 power 4."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "y × y = y²   (y multiplied 2 times).", "speak": "Part 2: y times y is y squared."},
                    {"tag": "(iii)", "col": "#f8fafc", "text": "b × b × b × b = b⁴   (b multiplied 4 times).", "speak": "Part 3: b multiplied 4 times is b power 4."},
                    {"tag": "(iv)", "col": "#f8fafc", "text": "5 × 5 × 7 × 7 × 7 = 5² × 7³.", "speak": "Part 4: 5 appears twice and 7 appears three times, giving 5 squared times 7 cube."},
                    {"tag": "(v)", "col": "#f8fafc", "text": "2 × 2 × a × a = 2² × a².", "speak": "Part 5: 2 squared times a squared."},
                    {"tag": "(vi)", "col": "#4ade80", "text": "a × a × a × c × c × c × c × d = a³ × c⁴ × d.", "speak": "Part 6: 3 a's, 4 c's, and one d give a cube times c power 4 times d."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 23 Q2",
                "title": "Figure it Out (p. 23) — Question 2",
                "sub": "Express each of the following as a product of powers of their prime factors in exponential form: (i) 648  (ii) 405  (iii) 540  (iv) 3600",
                "diag": None,
                "rows": [
                    {"tag": "(i) 648", "col": "#f8fafc", "text": "648 = 2 × 324 = 2 × 2 × 162 = 2 × 2 × 2 × 81 = 2³ × 3⁴.", "speak": "Question 2: Express as prime factors in exponential form. Part 1, 648 is 8 times 81, which is 2 cube times 3 power 4."},
                    {"tag": "(ii) 405", "col": "#f8fafc", "text": "405 = 5 × 81 = 5 × 3 × 3 × 3 × 3 = 3⁴ × 5.", "speak": "Part 2, 405 is 81 times 5, which is 3 power 4 times 5."},
                    {"tag": "(iii) 540", "col": "#f8fafc", "text": "540 = 4 × 27 × 5 = 2 × 2 × 3 × 3 × 3 × 5 = 2² × 3³ × 5.", "speak": "Part 3, 540 is 4 times 27 times 5, giving 2 squared times 3 cube times 5."},
                    {"tag": "(iv) 3600", "col": "#4ade80", "text": "3600 = 36 × 100 = (2² × 3²) × (2² × 5²) = 2⁴ × 3² × 5².", "speak": "Part 4, 3600 is 36 times 100, which combines to 2 power 4 times 3 squared times 5 squared."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 23 Q3",
                "title": "Figure it Out (p. 23) — Question 3",
                "sub": "Write the numerical value of each: (i) 2×10³  (ii) 7²×2³  (iii) 3×4⁴  (iv) (-3)²×(-5)²  (v) 3²×10⁴  (vi) (-2)⁵×(-10)⁶",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#f8fafc", "text": "2 × 10³ = 2 × 1000 = 2000.", "speak": "Question 3: Find the numerical value. Part 1: 2 times 10 cube equals 2000."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "7² × 2³ = 49 × 8 = 392.", "speak": "Part 2: 7 squared times 2 cube is 49 times 8 equals 392."},
                    {"tag": "(iii)", "col": "#f8fafc", "text": "3 × 4⁴ = 3 × 256 = 768.", "speak": "Part 3: 3 times 4 power 4 is 3 times 256 equals 768."},
                    {"tag": "(iv)", "col": "#f8fafc", "text": "(-3)² × (-5)² = 9 × 25 = 225.", "speak": "Part 4: minus 3 squared times minus 5 squared is 9 times 25 equals 225."},
                    {"tag": "(v)", "col": "#f8fafc", "text": "3² × 10⁴ = 9 × 10000 = 90000.", "speak": "Part 5: 3 squared times 10 power 4 is 90,000."},
                    {"tag": "(vi)", "col": "#4ade80", "text": "(-2)⁵ × (-10)⁶ = (-32) × 1000000 = -32000000.", "speak": "Part 6: minus 2 power 5 is minus 32, times 10 power 6 is minus 3 crore 20 lakh."},
                ],
            },
            {
                "mode": "PUZZLE", "badge": "PP. 23–24",
                "title": "The Stones that Shine (Branching Powers of 3)",
                "sub": "3 daughters, 3 baskets each, 3 keys, 3 rooms, 3 tables, 3 necklaces, 3 diamonds. Find rooms & diamonds!",
                "diag": "exponent_tree_stones", "diag_title": "3-Way Branching Tree (3⁴ & 3⁷)",
                "rows": [
                    {"tag": "STEP 1–3", "col": "#f8fafc", "text": "Daughters = 3¹ = 3;  Baskets = 3² = 9;  Silver Keys = 3³ = 27.", "speak": "In The Stones that Shine poem on page 23, every level multiplies by 3: 3 daughters, 9 baskets, 27 keys."},
                    {"tag": "ROOMS", "col": "#38bdf8", "text": "Rooms = 3⁴ = 3 × 3 × 3 × 3 = 81 rooms (Wait: check diagram! 3⁴ = 81, 3⁵ = 243 tables!).", "speak": "Look carefully at the textbook diagram: 3 daughters times 3 baskets times 3 keys times 3 rooms is 3 power 4 equals 81 rooms, and 3 power 5 equals 243 tables!"},
                    {"tag": "DIAMONDS", "col": "#fde047", "text": "Necklaces = 3⁶ = 729;  Total Diamonds = 3⁷ = 3⁴ × 3³ = 81 × 27 = 2,187!", "speak": "Then 3 power 6 necklaces, and 3 power 7 diamonds! Using 3 power 4 equals 81 and 3 cube equals 27, 81 times 27 gives 2,187 diamonds in one multiplication!"},
                    {"tag": "NOTE", "col": "#4ade80", "text": "Note: Page 23 text printed 81×3=243 while diagram shows 3⁴=81 rooms & 3⁷=2187 diamonds.", "speak": "So the total number of shining diamonds is 3 power 7 equals 2,187."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 24",
                "title": "Product Law of Exponents: nᵃ × nᵇ = nᵃ⁺ᵇ",
                "sub": "3⁷ can also be written as 3² × 3⁵. Can you reason out why? Write p⁴ × p⁶ in exponential form.",
                "diag": None,
                "rows": [
                    {"tag": "REASONING", "col": "#f8fafc", "text": "3⁷ = 3×3×3×3×3×3×3 = (3×3) × (3×3×3×3×3) = 3² × 3⁵.", "speak": "On page 24, why does 3 power 7 equal 3 squared times 3 power 5? Because grouping 2 threes and 5 threes still gives 7 threes multiplied together!"},
                    {"tag": "P⁴ × P⁶", "col": "#38bdf8", "text": "p⁴ × p⁶ = (p×p×p×p) × (p×p×p×p×p×p) = p⁴⁺⁶ = p¹⁰.", "speak": "For letter-numbers, p power 4 times p power 6 puts 4 p's and 6 p's together, giving p power 10."},
                    {"tag": "LAW 1", "col": "#fde047", "text": "General Law:  nᵃ × nᵇ = nᵃ⁺ᵇ   (where a and b are counting numbers).", "speak": "This gives our first general law: n power a times n power b equals n power a plus b."},
                    {"tag": "KEY POINT", "col": "#4ade80", "text": "When bases are the SAME and we multiply, ADD the exponents.", "speak": "Always remember: same base multiplied means add the exponents!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 24 ?",
                "title": "In-Text ? (p. 24): Compute Using Product Law",
                "sub": "Use this observation (nᵃ × nᵇ = nᵃ⁺ᵇ) to compute: (i) 2⁹   (ii) 5⁷   (iii) 4⁶",
                "diag": None,
                "rows": [
                    {"tag": "(i) 2⁹", "col": "#f8fafc", "text": "2⁹ = 2⁴ × 2⁵ = 16 × 32 = 512.", "speak": "Let us solve the page 24 question using the product law. Part 1: 2 power 9 can be split as 2 power 4 times 2 power 5, which is 16 times 32 equals 512."},
                    {"tag": "(ii) 5⁷", "col": "#f8fafc", "text": "5⁷ = 5³ × 5⁴ = 125 × 625 = 78,125.", "speak": "Part 2: 5 power 7 equals 5 cube times 5 power 4, which is 125 times 625 equals 78,125."},
                    {"tag": "(iii) 4⁶", "col": "#4ade80", "text": "4⁶ = 4³ × 4³ = 64 × 64 = 4,096  (or 4² × 4² × 4² = 16 × 16 × 16 = 4,096).", "speak": "Part 3: 4 power 6 equals 4 cube times 4 cube, which is 64 times 64 equals 4,096!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 24",
                "title": "Power of a Power Law: (nᵃ)ᵇ = (nᵇ)ᵃ = nᵃᵇ",
                "sub": "Is 2¹⁰ also equal to (2⁵)²? Write it as a product and generalise.",
                "diag": None,
                "rows": [
                    {"tag": "4⁶ TWO WAYS", "col": "#f8fafc", "text": "4³ × 4³ = (4³)² = 4096   AND   4² × 4² × 4² = (4²)³ = 4096.", "speak": "Look at the box on page 24: 4 cube times 4 cube is the square of 4 cube, written 4 cube whole squared. And 4 squared times itself three times is 4 squared whole cube."},
                    {"tag": "2¹⁰ CHECK", "col": "#38bdf8", "text": "2¹⁰ = (2×2×2×2×2) × (2×2×2×2×2) = 2⁵ × 2⁵ = (2⁵)²   (and also (2²)⁵!).", "speak": "For the question: Is 2 power 10 equal to 2 power 5 whole squared? Yes! Writing it as a product of two groups of five 2s gives 2 power 5 times 2 power 5, which is 2 power 5 whole squared."},
                    {"tag": "LAW 2", "col": "#fde047", "text": "General Law:  (nᵃ)ᵇ = (nᵇ)ᵃ = nᵃ×ᵇ = nᵃᵇ.", "speak": "In general, n power a whole raised to b equals n power b whole raised to a, which equals n power a times b."},
                    {"tag": "RULE", "col": "#4ade80", "text": "When raising a power to another power, MULTIPLY the exponents.", "speak": "So for a power of a power, we multiply the exponents."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 24 ?",
                "title": "In-Text ? (p. 24): Write as Power of a Power in Two Ways",
                "sub": "Write the following expressions as a power of a power in at least two different ways: (i) 8⁶  (ii) 7¹⁵  (iii) 9¹⁴  (iv) 5⁸",
                "diag": None,
                "rows": [
                    {"tag": "(i) 8⁶", "col": "#f8fafc", "text": "8⁶ = (8²)³ = (8³)²   (and since 8 = 2³, also (2³)⁶ = (2⁶)³ = (2²)⁹ = 2¹⁸).", "speak": "Let us write each in at least two ways. Part 1, 8 power 6 equals 8 squared whole cube, or 8 cube whole squared, or 2 cube whole power 6."},
                    {"tag": "(ii) 7¹⁵", "col": "#f8fafc", "text": "7¹⁵ = (7³)⁵ = (7⁵)³.", "speak": "Part 2, 7 power 15 equals 7 cube whole power 5, or 7 power 5 whole cube."},
                    {"tag": "(iii) 9¹⁴", "col": "#f8fafc", "text": "9¹⁴ = (9²)⁷ = (9⁷)²   (or (3²)¹⁴ = 3²⁸ = (3⁴)⁷).", "speak": "Part 3, 9 power 14 equals 9 squared whole power 7, or 9 power 7 whole squared, or 3 squared whole power 14."},
                    {"tag": "(iv) 5⁸", "col": "#4ade80", "text": "5⁸ = (5²)⁴ = (5⁴)².", "speak": "Part 4, 5 power 8 equals 5 squared whole power 4, or 5 power 4 whole squared."},
                ],
            },
            {
                "mode": "PUZZLE", "badge": "P. 25",
                "title": "The Magical Pond (Doubling Lotus Puzzle)",
                "sub": "Number of lotuses doubles daily. Pond is full after 30 days. When was it half full? Write exponential forms.",
                "diag": "pond_lotus", "diag_title": "Magical Pond: Day 29 vs Day 30",
                "rows": [
                    {"tag": "REASONING", "col": "#38bdf8", "text": "Since lotuses DOUBLE every day, on Day 29 the pond had HALF of Day 30's lotuses.", "speak": "In the Magical Pond puzzle on page 25, the lotuses double every day and fill the pond on Day 30. One day earlier, on Day 29, it must have been half full!"},
                    {"tag": "(i) FULL", "col": "#fde047", "text": "Starting with 1 lotus (2⁰), after 30 doublings on Day 30:  2³⁰ lotuses.", "speak": "For the question: write the number of lotuses in exponential form. When fully covered on Day 30, there are 2 power 30 lotuses."},
                    {"tag": "(ii) HALF", "col": "#4ade80", "text": "When half covered on Day 29:  2²⁹ lotuses  (since 2³⁰ ÷ 2 = 2²⁹).", "speak": "And when half covered on Day 29, there are 2 power 29 lotuses!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 25",
                "title": "Tripling Pond & Same Exponent Product Law: mᵃ × nᵃ = (mn)ᵃ",
                "sub": "4 days in doubling pond + 4 days in tripling pond. Also compute 2⁵ × 5⁵.",
                "diag": None,
                "rows": [
                    {"tag": "TWO PONDS", "col": "#f8fafc", "text": "First 4 days (doubling): 2⁴ lotuses. Next 4 days (tripling): 2⁴ × 3⁴ lotuses.", "speak": "Damayanti puts 1 lotus in the doubling pond for 4 days to get 2 power 4 lotuses, then moves them to a tripling pond for 4 days to get 2 power 4 times 3 power 4."},
                    {"tag": "REGROUP", "col": "#38bdf8", "text": "3⁴ × 2⁴ = (3×3×3×3) × (2×2×2×2) = (3×2)×(3×2)×(3×2)×(3×2) = (3×2)⁴ = 6⁴.", "speak": "Reversing the order gives the same answer! Regrouping pairs of 3 and 2 four times gives 6 power 4."},
                    {"tag": "LAW 3", "col": "#fde047", "text": "General Law:  mᵃ × nᵃ = (mn)ᵃ   (different bases, SAME exponent).", "speak": "This gives Law 3: m power a times n power a equals m times n, whole power a."},
                    {"tag": "COMPUTE", "col": "#4ade80", "text": "Compute 2⁵ × 5⁵ = (2 × 5)⁵ = 10⁵ = 1,00,000.", "speak": "Using this law to compute 2 power 5 times 5 power 5 gives 10 power 5, which is 1 lakh!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 25 ?",
                "title": "Same Exponent Quotient Law: Simplify 10⁴ / 5⁴",
                "sub": "Simplify 10⁴ / 5⁴ and write it in exponential form. Generalise mᵃ / nᵃ.",
                "diag": None,
                "rows": [
                    {"tag": "EXPAND", "col": "#f8fafc", "text": "10⁴ / 5⁴ = (10 × 10 × 10 × 10) / (5 × 5 × 5 × 5) = (10/5) × (10/5) × (10/5) × (10/5).", "speak": "At the bottom of page 25, let us simplify 10 power 4 divided by 5 power 4. Grouping each 10 over 5 gives four factors of 10 by 5."},
                    {"tag": "SIMPLIFY", "col": "#38bdf8", "text": "= (10 / 5)⁴ = 2⁴ = 16.", "speak": "Since 10 divided by 5 is 2, we get 2 power 4, which equals 16."},
                    {"tag": "LAW 4", "col": "#4ade80", "text": "General Law:  mᵃ / nᵃ = (m / n)ᵃ   (where n ≠ 0).", "speak": "In general, m power a divided by n power a equals m by n, whole power a!"},
                ],
            },
            {
                "mode": "EXAMPLE", "badge": "P. 26",
                "title": "How Many Combinations? Estu's Outfits & Roxie's Dress-Up",
                "sub": "Estu has 4 dresses & 3 caps. Roxie has 7 dresses, 2 hats & 3 pairs of shoes.",
                "diag": "comb_lock", "diag_title": "Multiplicative Counting & Locks",
                "rows": [
                    {"tag": "ESTU", "col": "#f8fafc", "text": "For each of 3 caps, 4 dresses ⇒ 4 + 4 + 4 = 4 × 3 = 12 combinations.", "speak": "In How Many Combinations on page 26, Estu can pair each of 3 caps with 4 dresses, giving 4 times 3 equals 12 combinations."},
                    {"tag": "ROXIE", "col": "#fde047", "text": "7 dresses × 2 hats × 3 pairs of shoes = 14 × 3 = 42 ways!", "speak": "Similarly, Roxie has 7 dresses, 2 hats, and 3 pairs of shoes. Multiplying 7 times 2 times 3 gives 42 different ways to dress up!"},
                    {"tag": "PRINCIPLE", "col": "#4ade80", "text": "Counting Principle: Total choices = product of choices at each independent step.", "speak": "Whenever choices are independent, we multiply the number of options at each step."},
                ],
            },
            {
                "mode": "EXAMPLE", "badge": "PP. 26–27",
                "title": "The 5-Digit Safe Lock (Simpler Version Strategy)",
                "sub": "A safe has a 5-digit password (0–9). It opened on the very last password. How many did they check?",
                "diag": "comb_lock", "diag_title": "5-Digit Safe: 10⁵ Passwords",
                "rows": [
                    {"tag": "STRATEGY", "col": "#38bdf8", "text": "Solve a simpler version first! 2-digit lock: 10 × 10 = 100 (00 to 99).", "speak": "Estu and Roxie find a 5-digit safe. Using the 'simpler version' strategy: a 2-digit lock has 10 times 10 equals 100 passwords, from 00 to 99."},
                    {"tag": "3-DIGIT", "col": "#f8fafc", "text": "3-digit lock: 100 × 10 = 1000 passwords (000 to 999).", "speak": "A 3-digit lock has 100 times 10 equals 1,000 passwords, from 000 to 999."},
                    {"tag": "5-DIGIT", "col": "#fde047", "text": "5-digit lock: 10 × 10 × 10 × 10 × 10 = 10⁵ = 1,00,000 passwords (00000 to 99999).", "speak": "Therefore, a 5-digit lock has 10 multiplied 5 times, which is 10 power 5 equals 1,00,000 passwords!"},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "They had to check all 1,00,000 passwords!", "speak": "Since it opened on the last try, they checked all 1 lakh passwords!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 27 ?",
                "title": "6-Letter Lock (A–Z) & Try This Real-World Codes (p. 27)",
                "sub": "How many passwords with 6 slots (A to Z)? Also think about Pincodes, Mobile & Vehicle numbers.",
                "diag": None,
                "rows": [
                    {"tag": "6-LETTER", "col": "#fde047", "text": "26 letters (A–Z) per slot × 6 slots = 26 × 26 × 26 × 26 × 26 × 26 = 26⁶ (= 30,89,15,776).", "speak": "On page 27, Estu wants a 6-slot lock with letters A to Z. With 26 choices for each of the 6 slots, there are 26 power 6 possible passwords — over 30 crore!"},
                    {"tag": "(i) PINCODE", "col": "#f8fafc", "text": "Indian Pincode has 6 digits (first digit 1–8): 8 × 10⁵ = 8,00,000 theoretical codes.", "speak": "In Try This: Indian pincodes have 6 digits, with first digits 1 to 8 for postal zones."},
                    {"tag": "(ii) MOBILE", "col": "#f8fafc", "text": "10-digit Indian mobile numbers (starting 6, 7, 8, or 9): 4 × 10⁹ = 400 crore numbers.", "speak": "10-digit Indian mobile numbers start with 6, 7, 8, or 9, giving 4 times 10 power 9 combinations."},
                    {"tag": "(iii) VEHICLE", "col": "#4ade80", "text": "Vehicle plates mix state letters, district digits, series letters & 4 digits (e.g. 26² × 10⁴ per RTO).", "speak": "And vehicle registration plates combine letters and digits to create lakhs of unique plates per district!"},
                ],
            },
        ],
    },
    2: {
        "title": "NEGATIVE EXPONENTS, SCIENTIFIC NOTATION & GROWTH",
        "dir": ROOT / "videos" / "maths8_ch2_part2_16x9",
        "slides": [
            {
                "mode": "CONCEPT", "badge": "P. 27",
                "title": "2.3 The Other Side of Powers: Halving & Quotient Law",
                "sub": "Erase half of a 16-unit (2⁴) line repeatedly to discover nᵃ ÷ nᵇ = nᵃ⁻ᵇ.",
                "diag": "power_line_4_7", "diag_title": "Quotient Law & Power Line",
                "rows": [
                    {"tag": "HALVING", "col": "#f8fafc", "text": "2⁴ ÷ 2 = 2³ = 8;   2⁴ ÷ 2² = 2² = 4;   2⁴ ÷ 2³ = 2¹ = 2.", "speak": "Welcome to Part 2! In Section 2.3 on page 27, imagine a line of length 16 units, which is 2 power 4. Erasing half gives 2 cube, halving again gives 2 squared, and a third time gives 2 power 1."},
                    {"tag": "PATTERN", "col": "#38bdf8", "text": "Notice: 2⁴ ÷ 2³ = 2⁴⁻³ = 2¹ (subtract the exponents!).", "speak": "Notice that dividing powers with the same base subtracts the exponents."},
                    {"tag": "LAW 5", "col": "#fde047", "text": "General Law:  nᵃ ÷ nᵇ = nᵃ⁻ᵇ   (where n ≠ 0 and a > b).", "speak": "So in general, n power a divided by n power b equals n power a minus b, provided n is not zero."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 27–28",
                "title": "2¹⁰⁰ ÷ 2²⁵, Why n ≠ 0, and Zero Exponent (x⁰ = 1)",
                "sub": "What is 2¹⁰⁰ ÷ 2²⁵? Why can't n be 0? What is 2⁰ and x⁰?",
                "diag": None,
                "rows": [
                    {"tag": "2¹⁰⁰÷2²⁵", "col": "#f8fafc", "text": "2¹⁰⁰ ÷ 2²⁵ = 2¹⁰⁰⁻²⁵ = 2⁷⁵.", "speak": "Answering page 27: 2 power 100 divided by 2 power 25 equals 2 power 100 minus 25, which is 2 power 75."},
                    {"tag": "WHY n≠0", "col": "#fb7185", "text": "If n = 0, nᵃ ÷ nᵇ becomes 0 ÷ 0, which is NOT defined in mathematics!", "speak": "On page 28: Why can't n be zero? Because 0 divided by 0 is undefined!"},
                    {"tag": "ZERO EXP", "col": "#fde047", "text": "2⁴ ÷ 2⁴ = 1, and by the law 2⁴ ÷ 2⁴ = 2⁴⁻⁴ = 2⁰   ⇒   2⁰ = 1.", "speak": "What about exponent 0? Since 2 power 4 divided by 2 power 4 is 1, and also equals 2 power 0, we define 2 power 0 equals 1."},
                    {"tag": "GENERAL", "col": "#4ade80", "text": "In general:  x⁰ = 1   for any non-zero number x (x ≠ 0).", "speak": "In general, any non-zero number raised to the power 0 is 1!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 28–29",
                "title": "Negative Exponents: n⁻ᵃ = 1 / nᵃ & Integer Generalisation",
                "sub": "Halve 2⁴ five times and ten times. Can a and b be any integers in our exponent laws?",
                "diag": None,
                "rows": [
                    {"tag": "HALVE 5×", "col": "#f8fafc", "text": "2⁴ ÷ 2⁵ = (2×2×2×2)/(2×2×2×2×2) = 1/2 = 2⁴⁻⁵ = 2⁻¹.", "speak": "On page 28, when 2 power 4 is halved 5 times, we get 1 by 2, which matches 2 power 4 minus 5 equals 2 power minus 1."},
                    {"tag": "HALVE 10×", "col": "#f8fafc", "text": "2⁴ ÷ 2¹⁰ = 1/2⁶ = 1/64 = 2⁴⁻¹⁰ = 2⁻⁶.", "speak": "Halved 10 times gives 1 by 2 power 6 equals 1 by 64, which is 2 power minus 6."},
                    {"tag": "RECIPROCAL", "col": "#fde047", "text": "n⁻ᵃ = 1 / nᵃ   and   nᵃ = 1 / n⁻ᵃ   (n ≠ 0). Example: 10³ = 1 / 10⁻³.", "speak": "In general, n power minus a equals 1 over n power a, and n power a equals 1 over n power minus a."},
                    {"tag": "INTEGERS", "col": "#4ade80", "text": "Yes! All laws (nᵃ×nᵇ=nᵃ⁺ᵇ, (nᵃ)ᵇ=nᵃᵇ, nᵃ÷nᵇ=nᵃ⁻ᵇ) hold for ALL integers a, b!", "speak": "And answering page 29: Yes, all three exponent laws hold true when a and b are any integers, positive, zero, or negative!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 29 ?",
                "title": "In-Text ? (p. 29): Write Equivalent Forms",
                "sub": "Write equivalent forms of the following: (i) 2⁻⁴  (ii) 10⁻⁵  (iii) (-7)⁻²  (iv) (-5)⁻³  (v) 10⁻¹⁰⁰",
                "diag": None,
                "rows": [
                    {"tag": "FORMULA", "col": "#fde047", "text": "Use n⁻ᵃ = 1 / nᵃ.", "speak": "Let us solve page 29: write equivalent forms using n power minus a equals 1 over n power a."},
                    {"tag": "(i)", "col": "#f8fafc", "text": "2⁻⁴ = 1 / 2⁴  (= 1 / 16).", "speak": "Part 1: 2 power minus 4 equals 1 over 2 power 4."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "10⁻⁵ = 1 / 10⁵.", "speak": "Part 2: 10 power minus 5 equals 1 over 10 power 5."},
                    {"tag": "(iii)", "col": "#f8fafc", "text": "(-7)⁻² = 1 / (-7)².", "speak": "Part 3: minus 7 power minus 2 equals 1 over minus 7 squared."},
                    {"tag": "(iv)", "col": "#f8fafc", "text": "(-5)⁻³ = 1 / (-5)³.", "speak": "Part 4: minus 5 power minus 3 equals 1 over minus 5 cube."},
                    {"tag": "(v)", "col": "#4ade80", "text": "10⁻¹⁰⁰ = 1 / 10¹⁰⁰.", "speak": "Part 5: 10 power minus 100 equals 1 over 10 power 100."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 29 ?",
                "title": "In-Text ? (p. 29): Simplify & Write in Exponential Form",
                "sub": "Simplify and write the answers in exponential form: (i) 2⁻⁴×2⁷  (ii) 3²×3⁻⁵×3⁶  (iii) p³×p⁻¹⁰  (iv) 2⁴×(-4)⁻²  (v) 8ᵖ×8ᵠ",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#f8fafc", "text": "2⁻⁴ × 2⁷ = 2⁻⁴⁺⁷ = 2³.", "speak": "Let us simplify each expression on page 29. Part 1: 2 power minus 4 plus 7 gives 2 cube."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "3² × 3⁻⁵ × 3⁶ = 3²⁻⁵⁺⁶ = 3³.", "speak": "Part 2: 3 power 2 minus 5 plus 6 gives 3 cube."},
                    {"tag": "(iii)", "col": "#f8fafc", "text": "p³ × p⁻¹⁰ = p³⁻¹⁰ = p⁻⁷.", "speak": "Part 3: p power 3 minus 10 gives p power minus 7."},
                    {"tag": "(iv)", "col": "#f8fafc", "text": "2⁴ × (-4)⁻² = 2⁴ × (1 / 4²) = 2⁴ × (1 / (2²)²) = 2⁴ × 2⁻⁴ = 2⁰ = 1.", "speak": "Part 4: minus 4 squared is plus 16, which is 2 power 4. So 2 power 4 times 2 power minus 4 equals 2 power 0 equals 1!"},
                    {"tag": "(v)", "col": "#4ade80", "text": "8ᵖ × 8ᵠ = 8ᵖ⁺ᵠ.", "speak": "Part 5: 8 power p times 8 power q equals 8 power p plus q."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 29–30",
                "title": "Power Lines: Powers of 4 (4⁻² to 4⁸)",
                "sub": "See how × moves right/up and ÷ moves left/down. How many times larger than 4⁻² is 4²?",
                "diag": "power_line_4_7", "diag_title": "Power Line for Base 4",
                "rows": [
                    {"tag": "POWER LINE", "col": "#38bdf8", "text": "Moving 1 step up multiplies by 4; moving 1 step down divides by 4.", "speak": "On pages 29 and 30, powers of 4 are arranged along a vertical Power Line. Each step up multiplies by 4, and each step down divides by 4."},
                    {"tag": "EXAMPLES", "col": "#f8fafc", "text": "4⁸÷4³ = 4⁵ (1024);   4³×4² = 4⁵ (1024);   4⁷×4⁻² = 4⁵ (1024).", "speak": "Notice 4 power 8 divided by 4 cube, 4 cube times 4 squared, and 4 power 7 times 4 power minus 2 all land on 4 power 5 equals 1024!"},
                    {"tag": "4⁷ vs 4⁵", "col": "#f8fafc", "text": "16,384 (4⁷) is 4⁷ ÷ 4⁵ = 4² = 16 times larger than 1,024 (4⁵).", "speak": "On page 30, 4 power 7 is 4 squared equals 16 times larger than 4 power 5."},
                    {"tag": "4² vs 4⁻²", "col": "#4ade80", "text": "4² ÷ 4⁻² = 4²⁻⁽⁻²⁾ = 4⁴ = 256 times larger!", "speak": "And how many times larger than 4 power minus 2 is 4 squared? Subtracting minus 2 from 2 gives 4 power 4, which is 256 times larger!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 30 (1–4)",
                "title": "Power Line for 7 — Questions 1 to 4 (p. 30)",
                "sub": "Use the power line for 7 to compute: (1) 2,401×49  (2) 49³  (3) 343×2,401  (4) 16,807 ÷ 49",
                "diag": None,
                "rows": [
                    {"tag": "Q1", "col": "#f8fafc", "text": "2,401 × 49 = 7⁴ × 7² = 7⁴⁺² = 7⁶  (= 1,17,649).", "speak": "Let us solve the first 4 questions on the Base 7 Power Line on page 30. Question 1: 2,401 is 7 power 4 and 49 is 7 squared, so their product is 7 power 6."},
                    {"tag": "Q2", "col": "#f8fafc", "text": "49³ = (7²)³ = 7²×³ = 7⁶  (= 1,17,649).", "speak": "Question 2: 49 cube is 7 squared whole cube, which is 7 power 6."},
                    {"tag": "Q3", "col": "#f8fafc", "text": "343 × 2,401 = 7³ × 7⁴ = 7³⁺⁴ = 7⁷  (= 8,23,543).", "speak": "Question 3: 343 is 7 cube and 2,401 is 7 power 4, giving 7 power 7."},
                    {"tag": "Q4", "col": "#4ade80", "text": "16,807 ÷ 49 = 7⁵ ÷ 7² = 7⁵⁻² = 7³  (= 343).", "speak": "Question 4: 16,807 is 7 power 5 divided by 7 squared gives 7 cube equals 343."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 30 (5–8)",
                "title": "Power Line for 7 — Questions 5 to 8 (p. 30)",
                "sub": "Use the power line for 7 to compute: (5) 7/343  (6) 16,807/8,23,543  (7) 1,17,649 × 1/343  (8) 1/343 × 1/343",
                "diag": None,
                "rows": [
                    {"tag": "Q5", "col": "#f8fafc", "text": "7 / 343 = 7¹ ÷ 7³ = 7¹⁻³ = 7⁻²  (= 1/49).", "speak": "Now Questions 5 to 8 on the Base 7 Power Line. Question 5: 7 divided by 343 is 7 power 1 divided by 7 cube, giving 7 power minus 2."},
                    {"tag": "Q6", "col": "#f8fafc", "text": "16,807 / 8,23,543 = 7⁵ ÷ 7⁷ = 7⁵⁻⁷ = 7⁻²  (= 1/49).", "speak": "Question 6: 7 power 5 divided by 7 power 7 also gives 7 power minus 2."},
                    {"tag": "Q7", "col": "#f8fafc", "text": "1,17,649 × (1/343) = 7⁶ × 7⁻³ = 7⁶⁻³ = 7³  (= 343).", "speak": "Question 7: 7 power 6 times 7 power minus 3 gives 7 cube."},
                    {"tag": "Q8", "col": "#4ade80", "text": "(1/343) × (1/343) = 7⁻³ × 7⁻³ = 7⁻⁶.", "speak": "Question 8: 7 power minus 3 times 7 power minus 3 equals 7 power minus 6."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 30 ?",
                "title": "2.4 Powers of 10: Expanded Form of Whole Numbers",
                "sub": "47561 = (4×10⁴)+(7×10³)+(5×10²)+(6×10¹)+(1×10⁰). Write (i) 172, (ii) 5642, (iii) 6374.",
                "diag": None,
                "rows": [
                    {"tag": "EXAMPLE", "col": "#fde047", "text": "47561 = 4×10⁴ + 7×10³ + 5×10² + 6×10¹ + 1×10⁰  (since 1 = 10⁰).", "speak": "In Section 2.4 on page 30, we expand numbers using powers of 10 down to 10 power 0."},
                    {"tag": "(i) 172", "col": "#f8fafc", "text": "172 = (1 × 10²) + (7 × 10¹) + (2 × 10⁰).", "speak": "Part 1: 172 equals 1 times 10 squared plus 7 times 10 power 1 plus 2 times 10 power 0."},
                    {"tag": "(ii) 5642", "col": "#f8fafc", "text": "5642 = (5 × 10³) + (6 × 10²) + (4 × 10¹) + (2 × 10⁰).", "speak": "Part 2: 5642 equals 5 times 10 cube plus 6 times 10 squared plus 4 times 10 power 1 plus 2 times 10 power 0."},
                    {"tag": "(iii) 6374", "col": "#4ade80", "text": "6374 = (6 × 10³) + (3 × 10²) + (7 × 10¹) + (4 × 10⁰).", "speak": "Part 3: 6374 equals 6 times 10 cube plus 3 times 10 squared plus 7 times 10 power 1 plus 4 times 10 power 0."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 30",
                "title": "Powers of 10 for Decimals: Expanding 561.903",
                "sub": "How can we write 561.903 using powers of 10?",
                "diag": None,
                "rows": [
                    {"tag": "FRACTIONS", "col": "#f8fafc", "text": "561.903 = 5×100 + 6×10 + 1 + 9×(1/10) + 0×(1/100) + 3×(1/1000).", "speak": "At the bottom of page 30, how do we expand a decimal like 561.903? Tenths are 1 by 10, hundredths are 1 by 100, and thousandths are 1 by 1000."},
                    {"tag": "NEG POWERS", "col": "#38bdf8", "text": "1/10 = 10⁻¹;   1/100 = 10⁻²;   1/1000 = 10⁻³.", "speak": "Using negative exponents, 1 by 10 is 10 power minus 1, 1 by 100 is 10 power minus 2, and 1 by 1000 is 10 power minus 3."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "561.903 = (5×10²) + (6×10¹) + (1×10⁰) + (9×10⁻¹) + (0×10⁻²) + (3×10⁻³).", "speak": "So 561.903 expands cleanly from 10 squared all the way down to 10 power minus 3!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 31 ?",
                "title": "Scientific Notation: Converting Large-Number Facts",
                "sub": "Write in scientific form: (i) Sun distance 30,00,00,... m  (ii) Galaxy stars 1,00,00,...  (iii) Earth mass 59,76,00,... kg",
                "diag": None,
                "rows": [
                    {"tag": "METHOD", "col": "#fde047", "text": "Write as x × 10ʸ where 1 ≤ x < 10 by counting digits after the first digit.", "speak": "On page 31, counting dozens of zeroes is error-prone! Let us convert the three large-number facts into scientific form."},
                    {"tag": "(i) SUN", "col": "#f8fafc", "text": "30,00,00,00,00,00,00,00,00,000 m (20 zeroes) = 3 × 10²⁰ m.", "speak": "Fact 1: 3 followed by 20 zeroes is 3 times 10 power 20 metres."},
                    {"tag": "(ii) STARS", "col": "#f8fafc", "text": "1,00,00,00,00,000 stars (11 zeroes) = 1 × 10¹¹ stars.", "speak": "Fact 2: 1 followed by 11 zeroes is 1 times 10 power 11 stars in our galaxy."},
                    {"tag": "(iii) EARTH", "col": "#4ade80", "text": "59,76,00,00,00,00,00,00,00,00,00,000 kg (24 digits after 5) = 5.976 × 10²⁴ kg.", "speak": "Fact 3: Earth's mass has 24 digits after 5, giving 5.976 times 10 power 24 kilograms!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 31–32",
                "title": "Standard Form (x × 10ʸ): Why Exponent y Matters Most",
                "sub": "Understand coefficient x (1 ≤ x < 10), exponent y, and precision (e.g. Mumbai 2×10⁷, Kohima 1.42×10⁵).",
                "diag": None,
                "rows": [
                    {"tag": "DEFINITION", "col": "#fde047", "text": "Standard Form: x × 10ʸ where 1 ≤ x < 10 (coefficient) and y is an integer (exponent).", "speak": "In scientific notation, or standard form, we write x times 10 power y with x at least 1 and strictly less than 10."},
                    {"tag": "EXPONENT y", "col": "#38bdf8", "text": "Changing 2×10⁷ to 3×10⁷ adds 50%; changing 10⁷ to 10⁸ multiplies by 10×!", "speak": "Exponent y is the most important part: changing 2 to 3 increases Mumbai's 2 crore population by half, but changing 7 to 8 jumps it 10 times to 20 crores!"},
                    {"tag": "PRECISION", "col": "#4ade80", "text": "Kohima ≈ 1.42×10⁵ (1.42 lakh) vs 1.4×10⁵ (1.4 lakh); dinosaur 70 million + 15 yrs ≈ 7×10⁷!", "speak": "Also, fewer digits in x show an estimate — like the dinosaur skeleton still being 70 million years old, not 70 million and 15!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 32 ?",
                "title": "Comparing Distances & Marking Earth on Number Line (p. 32)",
                "sub": "Compare Sun–Saturn (1.4335×10¹² m), Saturn–Uranus (1.439×10¹² m), Sun–Earth (1.496×10¹¹ m).",
                "diag": "sci_notation_line", "diag_title": "Relative Position on Number Line",
                "rows": [
                    {"tag": "SMALLEST", "col": "#fde047", "text": "10¹¹ < 10¹² ⇒ Sun–Earth (1.496 × 10¹¹ m) is the smallest of the three!", "speak": "On page 32, comparing Sun–Saturn, Saturn–Uranus, and Sun–Earth: since 10 power 11 is smaller than 10 power 12, Sun–Earth is the smallest distance."},
                    {"tag": "RATIO", "col": "#38bdf8", "text": "(1.496 × 10¹¹) / (1.4335 × 10¹²) ≈ 1.5 / 14.3 ≈ 1 / 10 (about 10% of the line!).", "speak": "How do we mark Earth on the Sun-to-Saturn number line? 1.496 times 10 power 11 is about one-tenth of 1.4335 times 10 power 12."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Mark Earth at the 1st tick mark (1/10th of the way from Sun to Saturn).", "speak": "So on the 10-equal-parts number line, Earth sits right at the first tick mark from the Sun!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 32 ?",
                "title": "In-Text ? (p. 32): Express Numbers in Standard Form",
                "sub": "Express the following numbers in standard form: (i) 59,853  (ii) 65,950  (iii) 34,30,000  (iv) 70,04,00,00,000",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#f8fafc", "text": "59,853 = 5.9853 × 10⁴   (decimal shifts 4 places left).", "speak": "Let us convert page 32 numbers into standard form. Part 1: 59,853 shifts 4 places left to give 5.9853 times 10 power 4."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "65,950 = 6.595 × 10⁴   (decimal shifts 4 places left).", "speak": "Part 2: 65,950 becomes 6.595 times 10 power 4."},
                    {"tag": "(iii)", "col": "#f8fafc", "text": "34,30,000 = 3.43 × 10⁶   (decimal shifts 6 places left).", "speak": "Part 3: 34 lakh 30 thousand shifts 6 places left to give 3.43 times 10 power 6."},
                    {"tag": "(iv)", "col": "#4ade80", "text": "70,04,00,00,000 = 7.004 × 10¹⁰   (decimal shifts 10 places left).", "speak": "Part 4: 70 arab 4 crore shifts 10 places left to give 7.004 times 10 power 10."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 33",
                "title": "2.5 Did You Ever Wonder? Tulābhāra Estimation",
                "sub": "Nanjundappa donates jaggery equal to Roxie's weight (13 yrs) & wheat equal to Estu's weight (11 yrs).",
                "diag": None,
                "rows": [
                    {"tag": "RELATION", "col": "#38bdf8", "text": "Worth of jaggery = Roxie's weight (kg) × cost of 1 kg jaggery.", "speak": "In Section 2.5 on page 33, Nanjundappa performs Tulabhara, donating jaggery equal to Roxie's weight and wheat equal to Estu's weight."},
                    {"tag": "JAGGERY", "col": "#f8fafc", "text": "Assume Roxie = 45 kg and jaggery = ₹70/kg ⇒ Worth = 45 × 70 = ₹3,150.", "speak": "Assuming Roxie weighs 45 kg and jaggery costs 70 rupees per kg, the jaggery is worth 3,150 rupees."},
                    {"tag": "WHEAT", "col": "#4ade80", "text": "Assume Estu = 50 kg and wheat = ₹50/kg ⇒ Worth = 50 × 50 = ₹2,500.", "speak": "Assuming Estu weighs 50 kg and wheat costs 50 rupees per kg, the wheat is worth 2,500 rupees."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "PP. 33–34",
                "title": "Estimation Method & 1-Rupee Coins for Roxie's Weight",
                "sub": "Instead of jaggery, how many 1-rupee coins are needed to equal Roxie's weight (45 kg)?",
                "diag": None,
                "rows": [
                    {"tag": "STEPS", "col": "#38bdf8", "text": "1. Guess instinctively. 2. Relate quantities → Make reasonable assumptions → Compute.", "speak": "Pages 33 and 34 teach estimation: first make an instinctive guess, then relate quantities, make reasonable assumptions, and compute."},
                    {"tag": "ASSUME", "col": "#f8fafc", "text": "Roxie's weight = 45 kg = 45,000 g. Weight of one 1-rupee coin ≈ 3.09 g (≈ 3 g).", "speak": "Roxie's 45 kg is 45,000 grams. A modern 1-rupee coin weighs about 3 grams."},
                    {"tag": "COMPUTE", "col": "#fde047", "text": "Number of coins = Total weight / weight of 1 coin = 45,000 ÷ 3 = 15,000 coins.", "speak": "Dividing 45,000 grams by 3 grams gives roughly 15,000 coins!"},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "About 15,000 (≈ 1.5 × 10⁴) 1-rupee coins = ₹15,000!", "speak": "So it is in the thousands — around 15,000 one-rupee coins!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 34 ?",
                "title": "5-Rupee Coins, 10-Rupee Notes, Annadāna & Pādayātra (p. 34)",
                "sub": "(a) 5-rupee coins / 10-rupee notes for weight  (b) Notebooks & annadāna  (c) 400 km pādayātra duration",
                "diag": None,
                "rows": [
                    {"tag": "₹5 & ₹10", "col": "#f8fafc", "text": "₹5 coin ≈ 6 g ⇒ 45,000÷6 = 7,500 coins = ₹37,500.  ₹10 note ≈ 1 g ⇒ 45,000 notes = ₹4,50,000!", "speak": "On page 34: using 6-gram 5-rupee coins gives 7,500 coins worth 37,500 rupees; 1-gram 10-rupee notes give 45,000 notes worth 4.5 lakh rupees!"},
                    {"tag": "DONATION", "col": "#38bdf8", "text": "Adult weight ≈ 60 kg. 1 notebook ≈ 200 g ⇒ 300 notebooks/yr. Annadāna 60 kg grain ≈ 400 meals!", "speak": "If an adult weighs 60 kg, 200-gram notebooks give 300 notebooks, and 60 kg of grain feeds about 400 meals in annadana!"},
                    {"tag": "PĀDAYĀTRA", "col": "#4ade80", "text": "400 km walk at ~20–25 km/day ⇒ 400 ÷ 25 = 16 days (about 2 to 3 weeks ago!).", "speak": "And a 400-kilometre padayatra walking 25 kilometres per day takes about 16 days!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 35–36",
                "title": "Circumnavigating Earth & Linear vs Exponential Growth",
                "sub": "How many times can a person walk around Earth (40,000 km)? Compare Ladder vs Paper Folding to Moon!",
                "diag": "linear_vs_exp", "diag_title": "Linear Ladder vs Exponential Folds",
                "rows": [
                    {"tag": "EARTH WALK", "col": "#f8fafc", "text": "Walk 20 km/day for 50 yrs (≈18,250 days) = 3,65,000 km ⇒ 3,65,000÷40,000 ≈ 9 times!", "speak": "On page 35, walking 20 km daily for 50 years covers 3.65 lakh km — around 9 times around Earth!"},
                    {"tag": "LADDER", "col": "#38bdf8", "text": "Moon = 3,84,400 km = 3,84,400 × 1,00,000 cm. With 20 cm steps: 1,92,20,00,000 steps!", "speak": "Next, a ladder to the Moon with 20 cm steps needs 192 crore 20 lakh steps!"},
                    {"tag": "COMPARE", "col": "#4ade80", "text": "Linear (additive: +20 cm): 1.922×10⁹ steps  vs  Exponential (multiplicative: ×2): 46 folds!", "speak": "Linear growth adds 20 cm each step and takes 1.92 billion steps, while exponential growth doubles and takes just 46 folds!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 36–37",
                "title": "Getting a Sense for Large Numbers (10⁰ to 10⁹)",
                "sub": "From 2 Northern White Rhinos (10⁰) to 8.2 Billion Humans (10⁹); fill Starlings blank.",
                "diag": None,
                "rows": [
                    {"tag": "10⁰ TO 10⁴", "col": "#f8fafc", "text": "10⁰: 2 rhinos | 10¹: 42 gibbons | 10²: 242 Kakapo | 10³: <3000 Komodo | 10⁴: 1.7×10⁴ maned wolves.", "speak": "Pages 36 and 37 build number sense using powers of 10: from 2 white rhinos at 10 power 0 up to 17,000 maned wolves at 10 power 4."},
                    {"tag": "10⁵ TO 10⁸", "col": "#f8fafc", "text": "10⁵: 4.15 lakh elephants | 10⁶: 50 lakh alligators | 10⁷: 5.8 crore horses | 10⁸: 2×10⁸ buffaloes.", "speak": "10 power 5 is 4.15 lakh elephants, 10 power 6 is 50 lakh alligators, 10 power 7 is 5.8 crore horses, and 10 power 8 is 20 crore buffaloes."},
                    {"tag": "10⁹ BLANK", "col": "#4ade80", "text": "Starlings = 1.3 arab / 1.3 billion = 1.3 × 10⁹  |  Humans = 8.2 × 10⁹.", "speak": "Filling the page 37 blank: 1.3 billion starlings is 1.3 times 10 power 9, compared to 8.2 times 10 power 9 humans."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 38",
                "title": "Large Numbers 10¹⁰ to 10²⁵ & People per Elephant (p. 38)",
                "sub": "With 8×10⁹ humans and 4×10⁵ elephants, are there nearly 20,000 people per elephant? Fill 10¹⁴ blank.",
                "diag": None,
                "rows": [
                    {"tag": "RATIO ?", "col": "#fde047", "text": "(8 × 10⁹) ÷ (4 × 10⁵) = (8/4) × 10⁹⁻⁵ = 2 × 10⁴ = 20,000 people per elephant. Yes!", "speak": "On page 38: 8 times 10 power 9 divided by 4 times 10 power 5 equals 2 times 10 power 4, which is 20,000 people per African elephant!"},
                    {"tag": "10¹⁰–10¹⁶", "col": "#f8fafc", "text": "10¹⁰: 3.3×10¹⁰ chickens | 10¹²: 3×10¹² trees | 10¹⁴: 1.1×10¹⁴ mosquitoes (blank!) | 10¹⁶: 2×10¹⁶ ants.", "speak": "Filling the 10 power 14 blank: 110 trillion mosquitoes is 1.1 times 10 power 14. And ants are 2 times 10 power 16!"},
                    {"tag": "10²¹–10²⁵", "col": "#4ade80", "text": "10²¹: grains of sand on Earth | 10²³: 2×10²³ stars | 10²⁵: 2×10²⁵ drops of water on Earth.", "speak": "10 power 21 is grains of sand on Earth, 2 times 10 power 23 is stars, and 2 times 10 power 25 is drops of water on Earth!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 38 (i–ii)",
                "title": "In-Text ? (p. 38): Scientific Notation (i) & (ii)",
                "sub": "(i) How many ants are there for every human?  (ii) If a flock of starlings has 10,000 birds, how many flocks?",
                "diag": None,
                "rows": [
                    {"tag": "(i) GIVEN", "col": "#f8fafc", "text": "Ants = 2 × 10¹⁶;   Humans ≈ 8 × 10⁹.", "speak": "Let us solve page 38 subparts 1 and 2 in scientific notation. Part 1: divide 2 times 10 power 16 ants by 8 times 10 power 9 humans."},
                    {"tag": "(i) ANS", "col": "#38bdf8", "text": "(2 × 10¹⁶) ÷ (8 × 10⁹) = 0.25 × 10⁷ = 2.5 × 10⁶ ants per human!", "speak": "2 divided by 8 is 0.25, times 10 power 7 gives 2.5 times 10 power 6 ants per human!"},
                    {"tag": "(ii) GIVEN", "col": "#f8fafc", "text": "Starlings = 1.3 × 10⁹;   Birds per flock = 10,000 = 10⁴.", "speak": "Part 2: divide 1.3 times 10 power 9 starlings by 10 power 4 birds per flock."},
                    {"tag": "(ii) ANS", "col": "#4ade80", "text": "(1.3 × 10⁹) ÷ 10⁴ = 1.3 × 10⁵ flocks.", "speak": "Subtracting exponents 9 minus 4 gives 1.3 times 10 power 5 flocks."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 39 (iii–iv)",
                "title": "In-Text ? (p. 39): Scientific Notation (iii) & (iv)",
                "sub": "(iii) If each tree has ~10⁴ leaves, total leaves on all trees?  (iv) Paper sheets stacked to reach the Moon?",
                "diag": None,
                "rows": [
                    {"tag": "(iii) TREES", "col": "#f8fafc", "text": "Trees = 3 × 10¹²;  Leaves per tree = 10⁴ ⇒ Total = 3 × 10¹² × 10⁴ = 3 × 10¹⁶ leaves.", "speak": "Now subparts 3 and 4 on page 39. With 3 times 10 power 12 trees and 10 power 4 leaves each, total leaves equal 3 times 10 power 16!"},
                    {"tag": "(iv) MOON", "col": "#f8fafc", "text": "Moon = 3,84,400 km = 3.844 × 10⁵ km = 3.844 × 10¹⁰ cm (1 km = 10⁵ cm).", "speak": "For subpart 4: Moon distance is 3.844 times 10 power 10 centimetres."},
                    {"tag": "(iv) ANS", "col": "#4ade80", "text": "1 sheet = 0.001 cm = 10⁻³ cm ⇒ Sheets = (3.844 × 10¹⁰) ÷ 10⁻³ = 3.844 × 10¹³ sheets!", "speak": "Dividing by 10 power minus 3 centimetres per sheet gives 3.844 times 10 power 13 sheets!"},
                ],
            },
        ],
    },
    3: {
        "title": "TIMELINES, HISTORY & FIGURE IT OUT (Q1–Q14)",
        "dir": ROOT / "videos" / "maths8_ch2_part3_16x9",
        "slides": [
            {
                "mode": "EXERCISE", "badge": "P. 39",
                "title": "A Different Way to Say Your Age! & Million Seconds (p. 39)",
                "sub": "Roxie is 4840 days old (how many hours?). Estu is 4070 days old. What is '69,70,710...'? How old at 10⁶ s?",
                "diag": None,
                "rows": [
                    {"tag": "ROXIE", "col": "#f8fafc", "text": "4840 days × 24 hours/day = 1,16,160 hours old!", "speak": "Welcome to Part 3! On page 39, Roxie is 4,840 days old, which is 4,840 times 24 equals 1,16,160 hours old."},
                    {"tag": "69,70,710", "col": "#38bdf8", "text": "69,70,710 minutes ÷ (60 × 24 × 365) ≈ 13.26 years (Roxie's age in minutes counting up!).", "speak": "In the speech bubble, 69,70,710 keeps increasing by 10 each moment — that is her age in minutes, about 13.26 years!"},
                    {"tag": "ESTU", "col": "#f8fafc", "text": "4070 days ÷ 365 ≈ 11 years 55 days before today's date.", "speak": "Estu's 4,070 days is about 11 years and 55 days before the current date."},
                    {"tag": "10⁶ SEC", "col": "#4ade80", "text": "10,00,000 s ÷ 86,400 s/day ≈ 11.57 days ≈ 12 days old!", "speak": "And if you have lived for 1 million seconds, dividing by 86,400 seconds per day gives approximately 12 days old!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 39–40",
                "title": "Timelines in Seconds: 10⁰ s to 10⁴ s",
                "sub": "Compare everyday and astronomical phenomena from 1 second (10⁰) to 2.7 hours (10⁴).",
                "diag": "time_scale_10", "diag_title": "Powers of 10 in Time",
                "rows": [
                    {"tag": "10⁰ & 10¹", "col": "#f8fafc", "text": "10⁰ s (1 s): Ball thrown up falls back.   10¹ s (10 s): Blood circulation (10–20 s), traffic signal.", "speak": "Pages 39 and 40 map time in powers of 10. 10 power 0 is 1 second; 10 power 1 is 10 seconds, like blood circulating once."},
                    {"tag": "10² s", "col": "#38bdf8", "text": "10² s (≈1.6 min): Making tea (5–10 min), sunlight Earth–Sun (8 min ≈ 5×10² s), '10² s noodles'!", "speak": "10 power 2 is about 1.6 minutes — sunlight takes 8 minutes or 5 times 10 squared seconds to reach Earth!"},
                    {"tag": "10³–10⁴", "col": "#4ade80", "text": "10³ s (≈16.6 min): Satellite orbit (5.5×10³ s).   10⁴ s (≈2.7 hr): Digest meal, mayfly life (9×10⁴ s).", "speak": "10 cube is 16.6 minutes for satellite orbits, and 10 power 4 is 2.7 hours for digestion or a mayfly's 1-day lifespan."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 40 ?",
                "title": "Timelines: 10⁵ s, 10⁶ s Examples & 10⁷ s to 10⁹ s (p. 40)",
                "sub": "Think of events of order (i) 10⁵ s (≈1.16 days) and (ii) 10⁶ s (≈11.57 days) in scientific notation.",
                "diag": None,
                "rows": [
                    {"tag": "(i) 10⁵ s", "col": "#38bdf8", "text": "Moon's 1st quarter (≈7 days? No, 1–3 days!): e.g. 2-day train journey = 1.728 × 10⁵ s.", "speak": "On page 40: an event of order 10 power 5 seconds, about 1.16 days, is a 2-day train journey at 1.728 times 10 power 5 seconds."},
                    {"tag": "(ii) 10⁶ s", "col": "#fde047", "text": "10⁶ s ≈ 11.57 days: e.g. Moon's orbit (27.3 days ≈ 2.36×10⁶ s) or 15-day vacation (1.3×10⁶ s).", "speak": "An event of order 10 power 6 seconds, about 11.57 days, is a 15-day school break at 1.3 times 10 power 6 seconds, or the Moon's orbit."},
                    {"tag": "10⁷–10⁹", "col": "#4ade80", "text": "10⁷ s (3.8 mo): Mangalyaan to Mars (2.65×10⁷ s).  10⁸ s (3.17 yr): Dog lifespan.  10⁹ s (31.7 yr): Halley's comet.", "speak": "10 power 7 is 3.8 months like Mangalyaan's trip, 10 power 8 is 3.17 years, and 10 power 9 is 31.7 years!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "PP. 41–42",
                "title": "Deep Time: 10¹⁰ s to 10¹⁷ s & Filling Blanks (pp. 41–42)",
                "sub": "Fill blanks: (a) Terror bird 15 million yrs ago  (b) Land plants 470 million yrs ago. 1 yr ≈ 3.15×10⁷ s.",
                "diag": None,
                "rows": [
                    {"tag": "10¹⁰–10¹⁵", "col": "#f8fafc", "text": "10¹⁰: Chola rule (900 yr) | 10¹¹: Oldest tree (5000 yr) | 10¹²: Homo sapiens | 10¹⁵: Dinosaurs & Himalayas.", "speak": "Pages 41 and 42 cover deep time from 10 power 10 seconds for the Chola dynasty up to 10 power 15 seconds for dinosaurs and the Himalayas."},
                    {"tag": "(a) BIRD", "col": "#38bdf8", "text": "15 million yrs = (1.5×10⁷) × (3.15×10⁷ s) ≈ 4.7 × 10¹⁴ seconds.", "speak": "Filling the page 41 blank: 15 million years times 3.15 times 10 power 7 seconds per year gives 4.7 times 10 power 14 seconds."},
                    {"tag": "(b) PLANTS", "col": "#fde047", "text": "470 million yrs = (4.7×10⁸) × (3.15×10⁷ s) ≈ 1.48 × 10¹⁶ seconds.", "speak": "Filling the page 42 blank: 470 million years equals about 1.48 times 10 power 16 seconds."},
                    {"tag": "10¹⁷ s", "col": "#4ade80", "text": "Bacteria 3.7 B yrs, Earth 4.5 B yrs, Universe 13.8 B yrs (≈ 4.35 × 10¹⁷ s).", "speak": "And 10 power 17 seconds covers Earth at 4.5 billion years and the Universe at 13.8 billion years!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 42 TRY",
                "title": "Try This (p. 42): Counting Stars & Drinking Earth's Water",
                "sub": "(i) 1 star/sec: time to count all stars (2×10²³)?  (ii) Drink 200 ml every 10 s: time to finish Earth's water?",
                "diag": None,
                "rows": [
                    {"tag": "(i) STARS", "col": "#38bdf8", "text": "Stars in observable universe = 2 × 10²³. At 1 star/s ⇒ 2.0 × 10²³ seconds!", "speak": "In Try This on page 42, part 1: there are 2 times 10 power 23 stars. Counting 1 per second takes 2.0 times 10 power 23 seconds!"},
                    {"tag": "(ii) WATER", "col": "#f8fafc", "text": "Drops on Earth = 2×10²⁵ (16 drops/ml) ⇒ Volume = (2×10²⁵)÷16 = 1.25×10²⁴ ml.", "speak": "Part 2: from page 38, Earth has 2 times 10 power 25 water drops at 16 drops per millilitre, so total volume is 1.25 times 10 power 24 millilitres."},
                    {"tag": "GLASSES", "col": "#f8fafc", "text": "Number of 200 ml glasses = (1.25 × 10²⁴) ÷ 200 = 6.25 × 10²¹ glasses.", "speak": "Dividing by 200 millilitres per glass gives 6.25 times 10 power 21 glasses."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "At 10 seconds per glass ⇒ Time = 6.25 × 10²¹ × 10 = 6.25 × 10²² seconds!", "speak": "At 10 seconds per glass, it takes 6.25 times 10 power 22 seconds!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 42–43",
                "title": "2.5 A Pinch of History: Ancient Indian Large Numbers",
                "sub": "Explore Lalitavistara (10⁵³), Mahaviracharya (10²³), Amalasiddhi (10⁹⁶), Kāccāyana (10¹⁴⁰).",
                "diag": None,
                "rows": [
                    {"tag": "LALITA.", "col": "#fde047", "text": "Lalitavistara (1st c. BCE): 100× steps from ayuta (10⁹) up to tallakshana (10⁵³)!", "speak": "In Section 2.5 A Pinch of History, the Buddhist text Lalitavistara names odd powers of 10 all the way to tallakshana at 10 power 53!"},
                    {"tag": "MAHAVIRA", "col": "#f8fafc", "text": "Mahaviracharya's Ganita-sara-sangraha lists 24 terms up to 10²³.", "speak": "Mahaviracharya listed 24 terms up to 10 power 23."},
                    {"tag": "AMALA.", "col": "#38bdf8", "text": "Jaina treatise Amalasiddhi names every power of 10 up to 10⁹⁶ (dasha-ananta).", "speak": "Amalasiddhi named every power of 10 up to 10 power 96."},
                    {"tag": "KĀCCĀYANA", "col": "#4ade80", "text": "Pali treatise of Kāccāyana goes up to 10¹⁴⁰ (asaṅkhyeya)!", "speak": "And Kaccayana's Pali treatise reached 10 power 140, called asankhyeya!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 43",
                "title": "Indian vs International Systems, Googol & Currency Records",
                "sub": "Compare Indian (lakh..maha shankh) vs International (million..decillion). What does the first part denote?",
                "diag": None,
                "rows": [
                    {"tag": "INDIAN", "col": "#f8fafc", "text": "×100 each step: Lakh(10⁵), Crore(10⁷), Arab(10⁹), Kharab(10¹¹), Neel(10¹³), Padma(10¹⁵), Shankh(10¹⁷), Maha Shankh(10¹⁹).", "speak": "The Indian system multiplies by 100 each step from lakh up to maha shankh at 10 power 19."},
                    {"tag": "INTL ?", "col": "#38bdf8", "text": "×1000 each step: Million(10⁶), Billion(10⁹)... Decillion(10³³). First part (bi, tri, quadri...) = times 1000s multiply 1000!", "speak": "The International system multiplies by 1000 each step. Answering the question: bi, tri, quadri denote how many times 1000s are multiplied to 1000!"},
                    {"tag": "GOOGOL", "col": "#fde047", "text": "Googol = 10¹⁰⁰ (universe atoms ≈ 10⁷⁸–10⁸²);  Googolplex = 10^(googol).", "speak": "10 power 100 is a Googol, and 10 power googol is a Googolplex."},
                    {"tag": "CURRENCY", "col": "#4ade80", "text": "Hungary (1946): 10²¹ pengő note (unissued); Zimbabwe (2009): 10¹⁴ dollar note.", "speak": "The highest currency notes printed were Hungary's 10 power 21 pengo and Zimbabwe's 10 power 14 dollar note!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 44 Q1",
                "title": "Figure it Out (p. 44) — Question 1",
                "sub": "Find out the units digit in the value of 2²²⁴ ÷ 4³²? [Hint: 4 = 2²]",
                "diag": None,
                "rows": [
                    {"tag": "SIMPLIFY", "col": "#f8fafc", "text": "4³² = (2²)³² = 2⁶⁴   ⇒   2²²⁴ ÷ 2⁶⁴ = 2²²⁴⁻⁶⁴ = 2¹⁶⁰.", "speak": "Now let us solve every single question of Figure it Out pages 44 and 45, one per slide! Question 1: rewrite 4 power 32 as 2 power 64. Then 2 power 224 divided by 2 power 64 is 2 power 160."},
                    {"tag": "CYCLE", "col": "#38bdf8", "text": "Units digits of powers of 2 repeat every 4:  2¹→2,  2²→4,  2³→8,  2⁴→6,  2⁵→2...", "speak": "Check the units digits of powers of 2: 2, 4, 8, 6, repeating every 4 powers!"},
                    {"tag": "EXPONENT", "col": "#fde047", "text": "160 = 4 × 40 (exact multiple of 4!), so 2¹⁶⁰ = (2⁴)⁴⁰ ends in the same digit as 2⁴.", "speak": "Since 160 is exactly divisible by 4, 2 power 160 ends in the same units digit as 2 power 4."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "2⁴ = 16  ⇒  The units digit of 2²²⁴ ÷ 4³² is 6.", "speak": "Since 2 power 4 is 16, the units digit is 6!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 44 Q2",
                "title": "Figure it Out (p. 44) — Question 2",
                "sub": "There are 5 bottles in a container. Every day, a new container is brought in. How many bottles would be there after 40 days?",
                "diag": None,
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "Bottles per container = 5.  Containers brought in 40 days = 40.", "speak": "Question 2: There are 5 bottles in each container, and 1 new container is brought in every day for 40 days."},
                    {"tag": "MULTIPLY", "col": "#f8fafc", "text": "Total bottles = 5 × 40 = 200 bottles.", "speak": "Total bottles after 40 days equals 5 times 40 equals 200 bottles."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "200 = 2 × 10² bottles.", "speak": "In scientific notation, 200 is 2 times 10 squared bottles!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 44 Q3",
                "title": "Figure it Out (p. 44) — Question 3",
                "sub": "Write the given number as the product of two or more powers in three different ways. Powers can be any integers: (i) 64³  (ii) 192⁸  (iii) 32⁻⁵",
                "diag": None,
                "rows": [
                    {"tag": "(i) 64³", "col": "#f8fafc", "text": "64³ = (2⁶)³ = 2¹⁸.  Ways: 2¹⁰ × 2⁸,   4⁵ × 4⁴ (= 4⁹),   8³ × 8³ (= 8⁶).", "speak": "Question 3: Express as a product of powers in three ways. For 64 cube, which is 2 power 18: we can write 2 power 10 times 2 power 8, 4 power 5 times 4 power 4, or 8 cube times 8 cube."},
                    {"tag": "(ii) 192⁸", "col": "#38bdf8", "text": "192 = 64 × 3 = 2⁶ × 3 ⇒ 192⁸ = 2⁴⁸ × 3⁸.  Ways: 2⁴⁸ × 3⁸,   2⁴⁰ × 2⁸ × 3⁸,   2⁴⁰ × 6⁸.", "speak": "For 192 power 8, since 192 is 2 power 6 times 3, we get 2 power 48 times 3 power 8, or 2 power 40 times 2 power 8 times 3 power 8, or 2 power 40 times 6 power 8."},
                    {"tag": "(iii) 32⁻⁵", "col": "#4ade80", "text": "32⁻⁵ = (2⁵)⁻⁵ = 2⁻²⁵.  Ways: 2⁻¹⁰ × 2⁻¹⁵,   2⁻⁵ × 2⁻²⁰,   4⁻¹² × 2⁻¹ (= 2⁻²⁴ × 2⁻¹).", "speak": "For 32 power minus 5, which is 2 power minus 25: we can write 2 power minus 10 times 2 power minus 15, 2 power minus 5 times 2 power minus 20, or 4 power minus 12 times 2 power minus 1."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 44 Q4",
                "title": "Figure it Out (p. 44) — Question 4",
                "sub": "Examine if 'Always True', 'Only Sometimes True', or 'Never True': (i) Cubes are squares  (ii) 4th powers are squares  (iii) n⁵ div by n³  (iv) Product of 2 cubes  (v) q⁴⁶",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#fde047", "text": "ONLY SOMETIMES TRUE: Only true for 6th powers n⁶ = (n²)³ = (n³)² (e.g. 64, not 8).", "speak": "Question 4: Part 1, cube numbers are also square numbers is Only Sometimes True — only when the number is a 6th power like 64."},
                    {"tag": "(ii)", "col": "#4ade80", "text": "ALWAYS TRUE: Any 4th power n⁴ = (n²)² is the square of n².", "speak": "Part 2: Fourth powers are also square numbers is Always True, because n power 4 equals n squared whole squared."},
                    {"tag": "(iii)", "col": "#4ade80", "text": "ALWAYS TRUE (for n ≠ 0): n⁵ ÷ n³ = n⁵⁻³ = n².", "speak": "Part 3: The fifth power is divisible by the cube is Always True, giving n squared."},
                    {"tag": "(iv)", "col": "#4ade80", "text": "ALWAYS TRUE: a³ × b³ = (ab)³, which is a cube number.", "speak": "Part 4: Product of two cube numbers is a cube number is Always True by the same exponent law."},
                    {"tag": "(v)", "col": "#fb7185", "text": "NEVER TRUE: q is prime and 46 is NOT divisible by 4 or 6, so q⁴⁶ cannot be a 4th or 6th power.", "speak": "Part 5: q power 46 is both a 4th and 6th power is Never True, because 46 is not divisible by 4 or 6!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 44 Q5",
                "title": "Figure it Out (p. 44) — Question 5",
                "sub": "Simplify and write in exponential form: (i) 10⁻²×10⁻⁵  (ii) 5⁷÷5⁴  (iii) 9⁻⁷÷9⁴  (iv) (13⁻²)⁻³  (v) m⁵n¹²(mn)⁹",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#f8fafc", "text": "10⁻² × 10⁻⁵ = 10⁻²⁺⁽⁻⁵⁾ = 10⁻⁷  (or 1 / 10⁷).", "speak": "Question 5: Part 1, 10 power minus 2 times 10 power minus 5 equals 10 power minus 7."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "5⁷ ÷ 5⁴ = 5⁷⁻⁴ = 5³.", "speak": "Part 2, 5 power 7 divided by 5 power 4 equals 5 cube."},
                    {"tag": "(iii)", "col": "#f8fafc", "text": "9⁻⁷ ÷ 9⁴ = 9⁻⁷⁻⁴ = 9⁻¹¹  (or 1 / 9¹¹).", "speak": "Part 3, 9 power minus 7 divided by 9 power 4 equals 9 power minus 11."},
                    {"tag": "(iv)", "col": "#f8fafc", "text": "(13⁻²)⁻³ = 13⁽⁻²⁾×⁽⁻³⁾ = 13⁶.", "speak": "Part 4, 13 power minus 2 whole power minus 3 equals 13 power 6."},
                    {"tag": "(v)", "col": "#4ade80", "text": "m⁵n¹²(mn)⁹ = m⁵n¹²m⁹n⁹ = m⁵⁺⁹ n¹²⁺⁹ = m¹⁴n²¹.", "speak": "Part 5, expanding m n whole power 9 as m power 9 n power 9 gives m power 14 n power 21!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 44 Q6",
                "title": "Figure it Out (p. 44) — Question 6",
                "sub": "If 12² = 144, what is: (i) (1.2)²   (ii) (0.12)²   (iii) (0.012)²   (iv) 120²",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#f8fafc", "text": "(1.2)² = (12 × 10⁻¹)² = 144 × 10⁻² = 1.44.", "speak": "Question 6: Given 12 squared is 144. Part 1: 1.2 squared moves the decimal 2 places left to give 1.44."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "(0.12)² = (12 × 10⁻²)² = 144 × 10⁻⁴ = 0.0144.", "speak": "Part 2: 0.12 squared has 4 decimal places, giving 0.0144."},
                    {"tag": "(iii)", "col": "#f8fafc", "text": "(0.012)² = (12 × 10⁻³)² = 144 × 10⁻⁶ = 0.000144.", "speak": "Part 3: 0.012 squared has 6 decimal places, giving 0.000144."},
                    {"tag": "(iv)", "col": "#4ade80", "text": "120² = (12 × 10¹)² = 144 × 10² = 14,400.", "speak": "Part 4: 120 squared adds 2 zeroes to give 14,400."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q7",
                "title": "Figure it Out (p. 45) — Question 7",
                "sub": "Circle the numbers that are the same:  2⁴ × 3⁶,   6⁴ × 3²,   6¹⁰,   18² × 6²,   6²⁴",
                "diag": None,
                "rows": [
                    {"tag": "CONVERT", "col": "#fde047", "text": "Rewrite each in prime bases 2 and 3 (since 6 = 2×3, 18 = 2×3²):", "speak": "Question 7: Let us convert every expression into prime bases 2 and 3 to see which ones match!"},
                    {"tag": "1st & 2nd", "col": "#f8fafc", "text": "2⁴ × 3⁶  (already prime).    6⁴ × 3² = (2×3)⁴ × 3² = 2⁴ × 3⁴ × 3² = 2⁴ × 3⁶!", "speak": "6 power 4 times 3 squared becomes 2 power 4 times 3 power 6 — matching the first!"},
                    {"tag": "3rd & 5th", "col": "#f8fafc", "text": "6¹⁰ = 2¹⁰ × 3¹⁰ (different).    6²⁴ = 2²⁴ × 3²⁴ (different).", "speak": "6 power 10 and 6 power 24 are different."},
                    {"tag": "4th & ANS", "col": "#4ade80", "text": "18² × 6² = (2×3²)² × (2×3)² = 2²×3⁴×2²×3² = 2⁴ × 3⁶!  ⇒  Same: 2⁴×3⁶, 6⁴×3², 18²×6².", "speak": "And 18 squared times 6 squared simplifies to 2 power 4 times 3 power 6! So 2 power 4 times 3 power 6, 6 power 4 times 3 squared, and 18 squared times 6 squared are all the same!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q8",
                "title": "Figure it Out (p. 45) — Question 8",
                "sub": "Identify the greater number in each of the following: (i) 4³ or 3⁴   (ii) 2⁸ or 8²   (iii) 100² or 2¹⁰⁰",
                "diag": None,
                "rows": [
                    {"tag": "(i)", "col": "#f8fafc", "text": "4³ = 64   and   3⁴ = 81   ⇒   3⁴ > 4³  (3⁴ is greater).", "speak": "Question 8: Identify the greater number. Part 1: 3 power 4 equals 81 is greater than 4 cube equals 64."},
                    {"tag": "(ii)", "col": "#f8fafc", "text": "2⁸ = 256   and   8² = 64   ⇒   2⁸ > 8²  (2⁸ is greater).", "speak": "Part 2: 2 power 8 equals 256 is greater than 8 squared equals 64."},
                    {"tag": "(iii)", "col": "#4ade80", "text": "100² = 10,000;   2¹⁴ = 16,384 < 2¹⁰⁰   ⇒   2¹⁰⁰ is far greater than 100²!", "speak": "Part 3: 100 squared is 10,000, while 2 power 14 alone is 16,384, so 2 power 100 is enormously greater!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q9",
                "title": "Figure it Out (p. 45) — Question 9",
                "sub": "A dairy produces 8.5 billion packets of milk in a year and wants a unique ID code using digits 0–9. How many digits?",
                "diag": None,
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "Packets = 8.5 billion = 8.5 × 10⁹ = 8,50,00,00,000.  Choices per digit = 10.", "speak": "Question 9: A dairy produces 8.5 billion packets of milk per year and uses digits 0 to 9 for unique IDs."},
                    {"tag": "CONDITION", "col": "#38bdf8", "text": "With n digits, unique codes = 10ⁿ.  We need 10ⁿ ≥ 8.5 × 10⁹.", "speak": "With n digits, there are 10 power n possible codes, so 10 power n must be at least 8.5 times 10 power 9."},
                    {"tag": "COMPARE", "col": "#fde047", "text": "10⁹ = 1 billion < 8.5 billion,   whereas   10¹⁰ = 10 billion > 8.5 billion!", "speak": "10 power 9 is only 1 billion, too small, whereas 10 power 10 is 10 billion, which is enough!"},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "At least 10 digits are required in the ID code.", "speak": "Therefore, at least 10 digits are required!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q10",
                "title": "Figure it Out (p. 45) — Question 10",
                "sub": "64 is a square (8²) and a cube (4³). Are there other numbers that are both squares and cubes? Describe in general.",
                "diag": None,
                "rows": [
                    {"tag": "YES!", "col": "#38bdf8", "text": "Yes, there are infinitely many numbers that are both squares and cubes!", "speak": "Question 10: 64 is both 8 squared and 4 cube. Are there others? Yes, infinitely many!"},
                    {"tag": "GENERAL", "col": "#fde047", "text": "Any 6th power n⁶ = (n³)² = (n²)³ is simultaneously a square and a cube!", "speak": "In general, any 6th power n power 6 can be written as n cube squared AND n squared cubed!"},
                    {"tag": "EXAMPLES", "col": "#4ade80", "text": "1⁶ = 1,  2⁶ = 64,  3⁶ = 729 (= 27² = 9³),  4⁶ = 4,096 (= 64² = 16³), etc.", "speak": "Examples include 1, 64, 729, and 4,096!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q11",
                "title": "Figure it Out (p. 45) — Question 11",
                "sub": "A digital locker has an alphanumeric (digits + letters) passcode of length 5 (e.g. G89P0). How many codes?",
                "diag": None,
                "rows": [
                    {"tag": "CHOICES", "col": "#f8fafc", "text": "26 letters (A–Z) + 10 digits (0–9) = 36 possible characters for each slot.", "speak": "Question 11: An alphanumeric passcode of length 5 allows 26 letters plus 10 digits, making 36 choices per slot."},
                    {"tag": "MULTIPLY", "col": "#f8fafc", "text": "Total codes = 36 × 36 × 36 × 36 × 36.", "speak": "Multiplying 36 five times gives total possible codes."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "36⁵ (= 6,04,66,176) possible alphanumeric codes.", "speak": "So the answer is 36 power 5, or over 6 crore possible codes!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q12",
                "title": "Figure it Out (p. 45) — Question 12",
                "sub": "Worldwide sheep population (2024) ≈ 10⁹, goats ≈ 10⁹. Total population? (i) 20⁹ (ii) 10¹¹ (iii) 10¹⁰ (iv) 10¹⁸ (v) 2×10⁹ (vi) 10⁹+10⁹",
                "diag": None,
                "rows": [
                    {"tag": "ADD", "col": "#f8fafc", "text": "Total = Sheep + Goats = 10⁹ + 10⁹ = 2 × 10⁹.", "speak": "Question 12: Adding 10 power 9 sheep and 10 power 9 goats gives 10 power 9 plus 10 power 9, which equals 2 times 10 power 9."},
                    {"tag": "CAUTION", "col": "#fb7185", "text": "Never add exponents when adding terms! 10⁹ + 10⁹ is NOT 10¹⁸ or 20⁹.", "speak": "Be careful: never add exponents when adding powers! It is not 10 power 18 or 20 power 9."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Correct options: (v) 2 × 10⁹  and  (vi) 10⁹ + 10⁹ (both represent the exact sum!).", "speak": "Both option 5, 2 times 10 power 9, and option 6, 10 power 9 plus 10 power 9, represent the exact sum!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q13",
                "title": "Figure it Out (p. 45) — Question 13",
                "sub": "Calculate in scientific notation: (i) 30 clothes/person  (ii) 100M colonies × 50,000 bees  (iii) 38T bacteria × humans  (iv) Eating time/lifetime",
                "diag": None,
                "rows": [
                    {"tag": "(i) CLOTHES", "col": "#f8fafc", "text": "8.2×10⁹ people × 30 = 246 × 10⁹ = 2.46 × 10¹¹ pieces of clothing.", "speak": "Question 13: Part 1, 8.2 times 10 power 9 people times 30 clothes gives 2.46 times 10 power 11 pieces of clothing."},
                    {"tag": "(ii) BEES", "col": "#f8fafc", "text": "100 million (10⁸) × 50,000 (5×10⁴) = 5.0 × 10¹² honeybees.", "speak": "Part 2, 10 power 8 colonies times 50,000 bees gives 5.0 times 10 power 12 honeybees."},
                    {"tag": "(iii) BACT.", "col": "#f8fafc", "text": "(38 × 10¹²) × (8.2 × 10⁹) = 311.6 × 10²¹ = 3.116 × 10²³ bacterial cells.", "speak": "Part 3, 38 trillion bacteria per human times 8.2 billion humans gives 3.116 times 10 power 23 bacterial cells."},
                    {"tag": "(iv) EAT", "col": "#4ade80", "text": "1 hr/day (3600 s) × 365 days × 70 yrs = 9,19,80,000 s ≈ 9.198 × 10⁷ seconds.", "speak": "Part 4, eating 1 hour a day for 70 years equals 3600 times 365 times 70, which is 9.198 times 10 power 7 seconds!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 45 Q14",
                "title": "Figure it Out (p. 45) — Question 14",
                "sub": "What was the date 1 arab / 1 billion seconds ago?",
                "diag": None,
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "1 arab / 1 billion = 10⁹ seconds.  1 day = 24 × 3600 = 86,400 seconds.", "speak": "Question 14: What was the date 1 arab or 1 billion seconds ago?"},
                    {"tag": "DAYS", "col": "#38bdf8", "text": "Days = 10⁹ ÷ 86,400 ≈ 11,574 days.", "speak": "Dividing 10 power 9 seconds by 86,400 seconds per day gives approximately 11,574 days."},
                    {"tag": "YEARS", "col": "#fde047", "text": "Years = 11,574 ÷ 365.25 ≈ 31.69 years (≈ 31 years, 8 months, 8 days).", "speak": "Dividing by 365.25 days per year gives approximately 31.7 years ago!"},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Approx. 11,574 days (31.7 years) ago — e.g. from Nov 2026 → March 1995!", "speak": "Subtracting 31 years and 8 months from today gives the exact calendar date!"},
                ],
            },
            {
                "mode": "SUMMARY", "badge": "PP. 46–47",
                "title": "Chapter 2 Summary (p. 46) & Puzzle Time: Tremendous in Ten! (p. 47)",
                "sub": "Recap all 6 Exponent Laws, Scientific Notation & solve Rounds 1–2 of Tremendous in Ten!",
                "diag": "figure_it_out_powers", "diag_title": "Complete Chapter 2 Recap",
                "rows": [
                    {"tag": "SUMMARY", "col": "#38bdf8", "text": "nᵃ×nᵇ=nᵃ⁺ᵇ | (nᵃ)ᵇ=nᵃᵇ | nᵃ÷nᵇ=nᵃ⁻ᵇ | mᵃ×nᵃ=(mn)ᵃ | n⁰=1 | n⁻ᵃ=1/nᵃ | x×10ʸ.", "speak": "On page 46, we recap all six exponent laws and standard scientific notation x times 10 power y."},
                    {"tag": "ROUND 1", "col": "#fde047", "text": "Roxie: 10¹³  vs  Estu: 999999×999999 < (10⁶)² = 10¹²  ⇒  Roxie's 10¹³ is greater!", "speak": "And in Puzzle Time, Tremendous in Ten on page 47: Round 1, Roxie's 10 power 13 beats Estu's 999999 squared, which is less than 10 power 12!"},
                    {"tag": "ROUND 2", "col": "#4ade80", "text": "Roxie: 4×10¹⁰⁰⁰  vs  Estu: 10¹⁰⁰⁰⁰⁰⁰ × 9000  ⇒  Estu wins by far (exponent 10⁶ >> 10³)!", "speak": "In Round 2, Estu's 10 power 10 lakh times 9000 easily beats Roxie's 4 times 10 power 1000! Thanks for watching — subscribe for Chapter 3!"},
                ],
            },
        ],
    },
}


async def gen_tts(text: str, out_wav: Path):
    mp3 = out_wav.with_suffix(".raw.mp3")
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
    for n in (1, 2, 3):
        await build_part(n)


if __name__ == "__main__":
    asyncio.run(main())
