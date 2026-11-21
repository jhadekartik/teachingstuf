#!/usr/bin/env python3
"""
Unified builder for Class 8 Maths (Ganita Prakash) Chapter 1: A Square and A Cube
Builds Parts 1, 2, and 3 (audio + silenceremove + 1920x1080 cut.mp4 + story.js + edit.json).
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths8_ch1_engine import make_story_js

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
        "title": "LOCKERS PUZZLE, SQUARES & PATTERNS",
        "dir": ROOT / "videos" / "maths8_ch1_part1_16x9",
        "slides": [
            {
                "mode": "TRICK", "badge": "EXAM TRICKS",
                "title": "Start-of-Chapter Exam Tricks (Square Numbers)",
                "sub": "Master these 3 instant shortcuts before we start Chapter 1!",
                "diag": "unit_squares", "diag_title": "Visual Unit-Square Progression",
                "rows": [
                    {"tag": "TRICK 1", "col": "#fde047", "text": "Units Digit Rule: A square NEVER ends in 2, 3, 7, or 8!", "speak": "Welcome to Class 8 Maths Chapter 1, A Square and A Cube! Here are 3 exam tricks right at the start. Trick 1: A perfect square never ends in 2, 3, 7, or 8."},
                    {"tag": "TRICK 2", "col": "#38bdf8", "text": "Trailing Zeros: Squares ALWAYS have an EVEN number of ending zeros (2, 4, 6...).", "speak": "Trick 2: A perfect square always has an even number of trailing zeros, never 1 or 3 zeros."},
                    {"tag": "TRICK 3", "col": "#4ade80", "text": "Numbers strictly between n² and (n+1)² = exactly 2n!", "speak": "Trick 3: The count of natural numbers between n squared and n plus 1 squared is always 2n!"},
                ],
            },
            {
                "mode": "PUZZLE", "badge": "PP. 1–2",
                "title": "Queen Ratnamanjuri's 100 Lockers Puzzle",
                "sub": "100 people toggle lockers 1 to 100. Person k toggles every kth locker. Which remain open?",
                "diag": "lockers_100", "diag_title": "100 Lockers: Only Perfect Squares Stay Open",
                "rows": [
                    {"tag": "IDEA", "col": "#38bdf8", "text": "A locker stays OPEN iff it is toggled an ODD number of times.", "speak": "In Queen Ratnamanjuri's puzzle, each locker starts closed. It stays open only if toggled an odd number of times."},
                    {"tag": "FACTORS", "col": "#f8fafc", "text": "Locker #6: factors 1×6, 2×3 → 4 toggles (even) → CLOSED.", "speak": "The number of toggles equals the number of factors! For locker 6, factors 1, 2, 3, and 6 come in pairs, so 4 toggles leaves it closed."},
                    {"tag": "PARTNER", "col": "#fde047", "text": "Locker #36 has 6×6 (same partner!) → odd number of factors!", "speak": "Only when a factor pairs with itself, like 6 times 6 equals 36, is the total number of factors odd!"},
                    {"tag": "OPEN", "col": "#4ade80", "text": "Open Lockers = 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 (10 squares).", "speak": "Therefore, only the 10 square-numbered lockers 1, 4, 9, 16, 25, 36, 49, 64, 81, and 100 remain open!"},
                ],
            },
            {
                "mode": "PUZZLE", "badge": "P. 3",
                "title": "Khoisnam's Prime Passcode (Touched Exactly Twice)",
                "sub": "The passcode consists of the first five locker numbers touched exactly twice. Which are they?",
                "diag": None,
                "rows": [
                    {"tag": "RULE", "col": "#38bdf8", "text": "Toggled exactly twice ⇔ Number has exactly 2 factors (1 and itself).", "speak": "A locker is touched exactly twice only when it has exactly 2 factors: 1 and the number itself."},
                    {"tag": "MEANING", "col": "#fde047", "text": "Numbers with exactly 2 distinct factors are PRIME NUMBERS.", "speak": "By definition, those are prime numbers! Remember 1 has only 1 factor, so 1 is not prime."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "First five primes = 2, 3, 5, 7, 11 → Passcode is 2-3-5-7-11.", "speak": "So the first five lockers touched twice are 2, 3, 5, 7, and 11. The passcode is 2-3-5-7-11!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "SEC 1.1",
                "title": "1.1 Square Numbers & Unit-Square Grids (p. 3)",
                "sub": "Can we have a square of sidelength 3/5 or 2.5 units?",
                "diag": "unit_squares", "diag_title": "Area of n×n Square = n²",
                "rows": [
                    {"tag": "FORMULA", "col": "#fde047", "text": "Area of square of side n = n × n = n² ('n squared').", "speak": "Why are 1, 4, 9, 16, 25 called square numbers? Because an n by n grid has n squared unit squares."},
                    {"tag": "FRACTION", "col": "#f8fafc", "text": "Side = 3/5 units ⇒ Area = (3/5)² = (3/5) × (3/5) = 9/25 sq. units.", "speak": "Can a square have fractional or decimal sides? Yes! Side 3 by 5 gives area 9 by 25 square units."},
                    {"tag": "DECIMAL", "col": "#f8fafc", "text": "Side = 2.5 units ⇒ Area = (2.5)² = 2.5 × 2.5 = 6.25 sq. units.", "speak": "And side 2.5 gives area 6.25 square units."},
                    {"tag": "PERFECT SQ", "col": "#4ade80", "text": "Squares of natural numbers (1, 4, 9, 16, 25...) are Perfect Squares.", "speak": "Squares of natural numbers like 1, 4, 9, 16, 25 are called perfect squares."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 4",
                "title": "Table of Squares (1² to 30²) & Units-Digit Patterns",
                "sub": "Study the units digits of perfect squares. If a number ends in 0,1,4,5,6,9, is it always a square?",
                "diag": None,
                "rows": [
                    {"tag": "1² TO 10²", "col": "#38bdf8", "text": "1, 4, 9, 16, 25, 36, 49, 64, 81, 100", "speak": "Let's review squares 1 to 30. 1 to 10 squared are 1, 4, 9, 16, 25, 36, 49, 64, 81, and 100."},
                    {"tag": "11² TO 20²", "col": "#f8fafc", "text": "121, 144, 169, 196, 225, 256, 289, 324, 361, 400", "speak": "11 to 20 squared are 121, 144, 169, 196, 225, 256, 289, 324, 361, and 400."},
                    {"tag": "21² TO 30²", "col": "#f8fafc", "text": "441, 484, 529, 576, 625, 676, 729, 784, 841, 900", "speak": "21 to 30 squared are 441, 484, 529, 576, 625, 676, 729, 784, 841, and 900."},
                    {"tag": "OBSERVE", "col": "#fde047", "text": "Squares ONLY end in 0, 1, 4, 5, 6, 9 — NEVER 2, 3, 7, 8!", "speak": "Notice every square ends in 0, 1, 4, 5, 6, or 9. None end in 2, 3, 7, or 8!"},
                    {"tag": "CAUTION", "col": "#4ade80", "text": "Ending in 0,1,4,5,6,9 is NOT a guarantee (e.g. 26 ends in 6, not a square).", "speak": "However, ending in 0, 1, 4, 5, 6, or 9 does not guarantee a square — 26 ends in 6, yet is not a square!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 5 Qs",
                "title": "In-Text Questions: Units Digit, Zeros & Parity (p. 5)",
                "sub": "Which of (i) 38², (ii) 34², (iii) 46², (iv) 56², (v) 74², (vi) 82² have 6 in the units place?",
                "diag": None,
                "rows": [
                    {"tag": "RULE", "col": "#fde047", "text": "If a number ends in 4 or 6 (4²=16, 6²=36), its square ends in 6!", "speak": "A square ends in 6 only when the original number ends in 4 or 6."},
                    {"tag": "ANSWER 1", "col": "#4ade80", "text": "(ii) 34², (iii) 46², (iv) 56², (v) 74² end in 6. (38² & 82² end in 4).", "speak": "So 34 squared, 46 squared, 56 squared, and 74 squared have 6 in the units place."},
                    {"tag": "ZEROS", "col": "#38bdf8", "text": "3 trailing zeros → square has 2 × 3 = 6 zeros. Squares only have EVEN zeros!", "speak": "If a number has 3 zeros at the end, its square has double: 6 zeros! Squares always have an even number of trailing zeros."},
                    {"tag": "PARITY", "col": "#f8fafc", "text": "Square of EVEN is EVEN (2k)² = 4k²; square of ODD is ODD (2k+1)².", "speak": "And parity never changes: square of an even number is even, and square of an odd number is odd."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 5–6",
                "title": "Perfect Squares & Consecutive Odd Numbers",
                "sub": "Using the pattern, find 36² given 35² = 1225. Also test 25 and 38 by odd subtraction.",
                "diag": "inverted_l", "diag_title": "Inverted-L Visual Proof: 1 + 3 + ... + (2n−1) = n²",
                "rows": [
                    {"tag": "FORMULA", "col": "#fde047", "text": "Sum of first n odd numbers = n². The nth odd number = 2n − 1.", "speak": "Each inverted L adds the next odd number, so the sum of the first n odd numbers is always n squared."},
                    {"tag": "FIND 36²", "col": "#f8fafc", "text": "36th odd number = 2(36) − 1 = 71. So 36² = 1225 + 71 = 1296!", "speak": "Given 35 squared is 1225, the 36th odd number is 2 times 36 minus 1 equals 71. Adding 71 gives 1296!"},
                    {"tag": "TEST 25", "col": "#4ade80", "text": "25 − 1 = 24 → −3 = 21 → −5 = 16 → −7 = 9 → −9 = 0 (5 steps ⇒ 5²).", "speak": "Subtracting consecutive odds from 25 hits exactly 0 at step 5, proving 25 is 5 squared."},
                    {"tag": "TEST 38", "col": "#fb7185", "text": "38 − 1 − 3 − 5 − 7 − 9 − 11 = 2;  2 − 13 = −11 ≠ 0 ⇒ NOT a square!", "speak": "For 38, we cross over 0 to minus 11, proving 38 is not a perfect square."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 7",
                "title": "Numbers Between Squares & Triangular Numbers",
                "sub": "Squares in each 100-block (1–1000), largest square < 1000, and Triangular + Triangular = Square!",
                "diag": "tri_to_sq", "diag_title": "Two Consecutive Triangular Numbers = Square",
                "rows": [
                    {"tag": "BETWEEN", "col": "#fde047", "text": "Between n² and (n+1)² lie (q − p − 1) = 2n non-square numbers.", "speak": "Between two consecutive squares p and q lie q minus p minus 1, or simply 2n, whole numbers."},
                    {"tag": "100-BLOCKS", "col": "#f8fafc", "text": "1–100: 10 | 101–200: 4 | 201–400: 3,3 | 401–800: 2,2,2,2 | 801–900: 1 | 901–1000: 2", "speak": "In blocks of 100 from 1 to 1000, the square counts drop: 10, then 4, 3, 3, four 2s, 1, and 2."},
                    {"tag": "LARGEST", "col": "#38bdf8", "text": "Largest square < 1000 is 31² = 961 (since 32² = 1024).", "speak": "And the largest perfect square less than 1000 is 31 squared equals 961."},
                    {"tag": "TRIANGULAR", "col": "#4ade80", "text": "T₁+T₂ = 1+3 = 2² | T₂+T₃ = 3+6 = 3² | T₃+T₄ = 6+10 = 4² | Next: 10+15 = 25 = 5²!", "speak": "Adding two consecutive triangular numbers always makes a square! Next after 6 plus 10 is 10 plus 15 equals 25, or 5 squared!"},
                ],
            },
            {
                "mode": "TRICK", "badge": "PART 1 RECAP",
                "title": "Part 1 End Exam-Trick Recap",
                "sub": "Quick 15-second checklist for 1-mark & 2-mark board questions!",
                "diag": None,
                "rows": [
                    {"tag": "1. ELIMINATE", "col": "#fde047", "text": "Ends in 2, 3, 7, 8 or odd number of zeros ⇒ Instantly NOT a square.", "speak": "Before doing any calculation, check the end! Ending in 2, 3, 7, 8 or odd zeros is never a square."},
                    {"tag": "2. NEXT SQ", "col": "#38bdf8", "text": "(n+1)² = n² + (2n + 1)  |  e.g. 36² = 35² + 71 = 1296.", "speak": "To jump from n squared to n plus 1 squared, just add 2n plus 1."},
                    {"tag": "3. BETWEEN", "col": "#4ade80", "text": "Numbers strictly between n² and (n+1)² = 2n.", "speak": "And numbers strictly between n squared and n plus 1 squared is always 2n! See you in Part 2!"},
                ],
            },
        ],
    },
    2: {
        "title": "SQUARE ROOTS & FIGURE IT OUT (P. 10)",
        "dir": ROOT / "videos" / "maths8_ch1_part2_16x9",
        "slides": [
            {
                "mode": "TRICK", "badge": "EXAM TRICKS",
                "title": "Start-of-Part 2 Exam Tricks: Fast Square Roots",
                "sub": "Find square roots of 4-digit squares in seconds using interval halving!",
                "diag": "interval_est", "diag_title": "Interval Halving with Midpoint 45² = 2025",
                "rows": [
                    {"tag": "TRICK 1", "col": "#fde047", "text": "Square any number ending in 5: (a5)² = a(a+1) | 25. e.g. 45² = 4×5 | 25 = 2025!", "speak": "Welcome to Part 2! Trick 1: Any number ending in 5 squared is a times a plus 1 followed by 25. So 45 squared is 2025!"},
                    {"tag": "TRICK 2", "col": "#38bdf8", "text": "Prime Pairing: Every prime factor in √N must appear in PAIRS (even power).", "speak": "Trick 2: For any perfect square, every prime factor appears in pairs. Any leftover prime is your multiplier or divisor!"},
                    {"tag": "TRICK 3", "col": "#4ade80", "text": "√(n²) = ±n (two integer roots, positive √ is principal root).", "speak": "And remember every positive square has two integer roots, plus and minus n!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 7–9",
                "title": "Square Roots: 3 Methods (Listing, Odd Sub, Prime Pairs)",
                "sub": "Find √81 by odd subtraction; check 324, 156, 1156, 2800 by prime factorisation.",
                "diag": None,
                "rows": [
                    {"tag": "METHOD 1", "col": "#38bdf8", "text": "Listing Squares: 20²=400, 21²=441, ..., 24²=576 ⇒ √576 = 24 (slow for big N).", "speak": "Method 1 lists squares in sequence until reaching 576 equals 24 squared."},
                    {"tag": "METHOD 2", "col": "#f8fafc", "text": "Successive Odd Subtraction: 81−1−3−5−7−9−11−13−15−17 = 0 (9 steps ⇒ √81 = 9).", "speak": "Method 2 subtracts odd numbers from 81: hitting 0 in 9 steps gives root 81 equals 9."},
                    {"tag": "METHOD 3", "col": "#fde047", "text": "Prime Pairs: 324 = (2×2)×(3×3)×(3×3) = (2×3×3)² = 18² ⇒ √324 = 18.", "speak": "Method 3 is best: prime factorisation! 324 splits into pairs 2, 3, and 3, so root 324 is 18."},
                    {"tag": "CHECK", "col": "#4ade80", "text": "156 = 2²×3×13 (No) | 1156 = 2²×17² = 34² (Yes!) | 2800 = 2⁴×5²×7 (7 unpaired → No).", "speak": "156 has unpaired 3 and 13, not a square. 1156 is 2 squared times 17 squared equals 34 squared! 2800 has unpaired 7, so not a square."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 9–10",
                "title": "Estimating Square Roots: √1936, √250 & Akhil's Cloth",
                "sub": "Narrowing intervals to find √1936, estimate √250, and cut max cloth from 125 cm².",
                "diag": "interval_est", "diag_title": "40 < √1936 < 45  ⇒  Ends in 6 ⇒ 44",
                "rows": [
                    {"tag": "√1936", "col": "#fde047", "text": "40²=1600 < 1936 < 2500=50². Ends in 6 ⇒ 44 or 46. 45²=2025 > 1936 ⇒ √1936 = 44!", "speak": "1936 lies between 40 squared and 50 squared, and ends in 6, so 44 or 46. Since 45 squared is 2025, it must be 44!"},
                    {"tag": "√250", "col": "#38bdf8", "text": "15² = 225 < 250 < 256 = 16² ⇒ 15 < √250 < 16 (≈ 16, slightly less than 16).", "speak": "In Aribam and Bijou's game, 250 lies between 225 and 256, so root 250 is just under 16."},
                    {"tag": "CLOTH", "col": "#4ade80", "text": "Area 125 cm²: 11² = 121 < 125 < 144 = 12² ⇒ Max integer side = 11 cm (not 15 cm).", "speak": "For Akhil's 125 square cm cloth, 11 squared is 121, so the largest integer square handkerchief has side 11 cm."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 10 Q1",
                "title": "Figure it Out (p. 10) — Question 1",
                "sub": "Which of the following numbers are not perfect squares? (i) 2032  (ii) 2048  (iii) 1027  (iv) 1089",
                "diag": None,
                "rows": [
                    {"tag": "RULE", "col": "#fde047", "text": "Perfect squares only end in 0, 1, 4, 5, 6, 9 — never in 2, 3, 7, or 8.", "speak": "Question 1: Which of 2032, 2048, 1027, and 1089 are not perfect squares? Recall squares never end in 2, 3, 7, or 8."},
                    {"tag": "(i)-(iii)", "col": "#fb7185", "text": "2032 ends in 2; 2048 ends in 8; 1027 ends in 7 ⇒ ALL THREE are NOT squares!", "speak": "2032 ends in 2, 2048 ends in 8, and 1027 ends in 7 — so none of these three are perfect squares!"},
                    {"tag": "(iv) 1089", "col": "#f8fafc", "text": "1089 = 3 × 3 × 11 × 11 = (3 × 11)² = 33² (IS a perfect square).", "speak": "Meanwhile, 1089 factorises as 33 squared, so it is a perfect square."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "(i) 2032, (ii) 2048, and (iii) 1027 are NOT perfect squares.", "speak": "Final answer: (i), (ii), and (iii) are not perfect squares."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 10 Q2",
                "title": "Figure it Out (p. 10) — Question 2",
                "sub": "Which one among 64², 108², 292², 36² has last digit 4?",
                "diag": None,
                "rows": [
                    {"tag": "METHOD", "col": "#38bdf8", "text": "The last digit of n² depends ONLY on the last digit of n.", "speak": "Question 2: Which among 64 squared, 108 squared, 292 squared, 36 squared has last digit 4?"},
                    {"tag": "CHECK 1", "col": "#f8fafc", "text": "64² → ends in 4² = 16 (last digit 6)  |  36² → ends in 6² = 36 (last digit 6).", "speak": "64 ends in 4 and 36 ends in 6, so both their squares end in 6."},
                    {"tag": "CHECK 2", "col": "#fde047", "text": "108² → ends in 8² = 64 (last digit 4)  |  292² → ends in 2² = 4 (last digit 4).", "speak": "108 ends in 8, and 8 squared is 64; 292 ends in 2, and 2 squared is 4."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "108² and 292² have last digit 4.", "speak": "Therefore, 108 squared and 292 squared have last digit 4."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 10 Q3",
                "title": "Figure it Out (p. 10) — Question 3",
                "sub": "Given 125² = 15625, what is the value of 126²? (i) 15625+126  (ii) 15625+26²  (iii) 15625+253  (iv) 15625+251  (v) 15625+51²",
                "diag": None,
                "rows": [
                    {"tag": "FORMULA", "col": "#fde047", "text": "(n + 1)² = n² + (2n + 1), which is adding the (n+1)th odd number.", "speak": "Question 3: Given 125 squared is 15625, find 126 squared. Use n plus 1 squared equals n squared plus 2n plus 1."},
                    {"tag": "SUBSTITUTE", "col": "#f8fafc", "text": "Here n = 125 ⇒ 2n + 1 = 2(125) + 1 = 250 + 1 = 251.", "speak": "For n equals 125, 2 times 125 plus 1 equals 251."},
                    {"tag": "STEP", "col": "#f8fafc", "text": "126² = 125² + 251 = 15625 + 251 = 15876.", "speak": "So 126 squared equals 15625 plus 251."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Option (iv) 15625 + 251.", "speak": "Correct option is (iv) 15625 plus 251!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 10 Q4",
                "title": "Figure it Out (p. 10) — Question 4",
                "sub": "Find the length of the side of a square whose area is 441 m².",
                "diag": None,
                "rows": [
                    {"tag": "GIVEN", "col": "#38bdf8", "text": "Area of square = 441 m². Let side length = s m.", "speak": "Question 4: Find the side of a square whose area is 441 square metres."},
                    {"tag": "FORMULA", "col": "#fde047", "text": "Area = s²  ⇒  s = √441.", "speak": "Side s equals square root of 441."},
                    {"tag": "FACTORISE", "col": "#f8fafc", "text": "441 = 3 × 3 × 7 × 7 = (3 × 7)² = 21².", "speak": "Prime factorising 441 gives 3 times 3 times 7 times 7, which is 21 squared."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Length of the side = 21 m.", "speak": "Therefore, the side of the square is 21 metres."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 10 Q5",
                "title": "Figure it Out (p. 10) — Question 5",
                "sub": "Find the smallest square number that is divisible by each of the following numbers: 4, 9, and 10.",
                "diag": None,
                "rows": [
                    {"tag": "STEP 1", "col": "#38bdf8", "text": "Find LCM of 4, 9, 10:  4 = 2²,  9 = 3²,  10 = 2 × 5.", "speak": "Question 5: Find the smallest square divisible by 4, 9, and 10. First find their L C M."},
                    {"tag": "LCM", "col": "#f8fafc", "text": "LCM(4, 9, 10) = 2² × 3² × 5 = 4 × 9 × 5 = 180.", "speak": "L C M of 4, 9, and 10 is 2 squared times 3 squared times 5, which is 180."},
                    {"tag": "PAIRING", "col": "#fde047", "text": "In 180 = (2×2) × (3×3) × 5, prime factor 5 is unpaired! Multiply by 5.", "speak": "In 180, 2 and 3 are paired, but 5 is alone! To make it a perfect square, multiply by 5."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Smallest square = 180 × 5 = 900  (= 30²).", "speak": "180 times 5 equals 900, which is 30 squared. Final answer: 900!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 10 Q6",
                "title": "Figure it Out (p. 10) — Question 6",
                "sub": "Find the smallest number by which 9408 must be multiplied so that the product is a perfect square. Find the square root of the product.",
                "diag": None,
                "rows": [
                    {"tag": "FACTORISE", "col": "#38bdf8", "text": "9408 = 2 × 2 × 2 × 2 × 2 × 2 × 3 × 7 × 7 = 2⁶ × 3¹ × 7².", "speak": "Question 6: Prime factorise 9408. We get six 2s, one 3, and two 7s."},
                    {"tag": "PAIRING", "col": "#fde047", "text": "Pairs: (2×2)×(2×2)×(2×2)×(7×7) × 3. Only 3 is unpaired!", "speak": "All factors pair up except 3! So we must multiply 9408 by 3."},
                    {"tag": "PRODUCT", "col": "#f8fafc", "text": "New product = 9408 × 3 = 28224 = (2×2×2×3×7)² = 168².", "speak": "The product 28224 equals 2 cubed times 3 times 7 whole squared, which is 168 squared."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Smallest multiplier = 3;  Square root of product = 168.", "speak": "Smallest multiplier is 3, and the square root of the product is 168."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 10 Q7",
                "title": "Figure it Out (p. 10) — Question 7",
                "sub": "How many numbers lie between the squares of the following numbers? (i) 16 and 17   (ii) 99 and 100",
                "diag": None,
                "rows": [
                    {"tag": "FORMULA", "col": "#fde047", "text": "Numbers strictly between n² and (n+1)² = 2n.", "speak": "Question 7: How many numbers lie between consecutive squares? Use the formula 2n."},
                    {"tag": "PART (i)", "col": "#4ade80", "text": "(i) Between 16² and 17² (n = 16):  2 × 16 = 32 numbers.", "speak": "For 16 and 17, n is 16, so 2 times 16 equals 32 numbers."},
                    {"tag": "PART (ii)", "col": "#4ade80", "text": "(ii) Between 99² and 100² (n = 99):  2 × 99 = 198 numbers.", "speak": "For 99 and 100, n is 99, so 2 times 99 equals 198 numbers."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 11 Q8",
                "title": "Figure it Out (pp. 10–11) — Question 8",
                "sub": "In the following pattern, fill in the missing numbers: 4²+5²+20²=(__)², 9²+10²+(__)²=(__)²",
                "diag": None,
                "rows": [
                    {"tag": "OBSERVE", "col": "#38bdf8", "text": "1²+2²+2²=3² | 2²+3²+6²=7² | 3²+4²+12²=13²", "speak": "Question 8: Look at the pattern! Notice the third term is the product of the first two bases!"},
                    {"tag": "RULE", "col": "#fde047", "text": "n² + (n+1)² + [n(n+1)]² = [n(n+1) + 1]².", "speak": "n squared plus n plus 1 squared plus their product squared equals product plus 1 squared."},
                    {"tag": "ROW 4", "col": "#4ade80", "text": "4² + 5² + 20² = (21)²   (since 4×5 = 20, 20+1 = 21).", "speak": "So 4 squared plus 5 squared plus 20 squared equals 21 squared."},
                    {"tag": "ROW 5", "col": "#4ade80", "text": "9² + 10² + (90)² = (91)²   (since 9×10 = 90, 90+1 = 91).", "speak": "And 9 squared plus 10 squared plus 90 squared equals 91 squared!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 11 Q9",
                "title": "Figure it Out (p. 11) — Question 9",
                "sub": "How many tiny squares are there in the following picture? Write the prime factorisation of the number of tiny squares.",
                "diag": "checker_10x10", "diag_title": "10×10 Grid: 50 Straight (3×3) + 50 Tilted (4×4)",
                "rows": [
                    {"tag": "GRID", "col": "#38bdf8", "text": "There are 10 rows × 10 columns = 100 patterned tiles.", "speak": "Question 9: Count the tiny squares in the 10 by 10 checkerboard picture."},
                    {"tag": "STRAIGHT", "col": "#f8fafc", "text": "50 straight tiles, each has 3×3 = 9 tiny squares → 50 × 9 = 450.", "speak": "There are 50 straight tiles, each divided into 3 by 3 equals 9 tiny squares, giving 450."},
                    {"tag": "TILTED", "col": "#f8fafc", "text": "50 diamond-tilted tiles, each has 4×4 = 16 tiny squares → 50 × 16 = 800.", "speak": "And 50 diamond-tilted tiles, each with 4 by 4 equals 16 tiny squares, giving 800."},
                    {"tag": "TOTAL", "col": "#fde047", "text": "Total tiny squares = 450 + 800 = 1250.", "speak": "Total tiny squares equals 450 plus 800 equals 1250."},
                    {"tag": "FACTORISE", "col": "#4ade80", "text": "1250 = 2 × 625 = 2 × 5 × 5 × 5 × 5 = 2 × 5⁴.", "speak": "Prime factorisation of 1250 is 2 times 5 to the power 4!"},
                ],
            },
            {
                "mode": "TRICK", "badge": "PART 2 RECAP",
                "title": "Part 2 End Exam-Trick Recap",
                "sub": "Rapid root-finding & LCM-square checklist!",
                "diag": None,
                "rows": [
                    {"tag": "1. HALVING", "col": "#fde047", "text": "Use (a5)² = a(a+1)|25 to halve any 10-unit interval for √N.", "speak": "Use the 5-ending square trick to halve any interval in seconds."},
                    {"tag": "2. PAIR UP", "col": "#4ade80", "text": "For smallest square multiplier/divisor, factorise and pick unpaired primes!", "speak": "And for multiplier or divisor sums, prime factorise and match every unpaired prime! Next up: Part 3 — 3D Cubes & Cuboids!"},
                ],
            },
        ],
    },
    3: {
        "title": "3D CUBES, CUBOIDS, CUBE ROOTS & HISTORY",
        "dir": ROOT / "videos" / "maths8_ch1_part3_16x9",
        "slides": [
            {
                "mode": "TRICK", "badge": "EXAM TRICKS",
                "title": "Start-of-Part 3 Exam Trick: 5-Second Cube Root!",
                "sub": "Guess any 2-digit cube root WITHOUT prime factorisation!",
                "diag": "exam_trick_cube", "diag_title": "5-Second Cube Root Trick: ∛32768 = 32",
                "rows": [
                    {"tag": "STEP 1", "col": "#fde047", "text": "Split off the last 3 digits. Look ONLY at the last digit (e.g. 8 → 2, since 2³=8).", "speak": "Welcome to Part 3! Here is our 5-second cube root exam trick! Step 1: Split off the last 3 digits and match the units digit."},
                    {"tag": "FLIP PAIRS", "col": "#38bdf8", "text": "Only 2↔8 and 3↔7 swap! All others (0,1,4,5,6,9) stay the SAME!", "speak": "Remember only 2 and 8 swap, and 3 and 7 swap. Every other digit stays the same!"},
                    {"tag": "STEP 2", "col": "#4ade80", "text": "Look at the front block (e.g. 32): 3³=27 < 32 < 64=4³ ⇒ Tens = 3 ⇒ ∛32768 = 32!", "speak": "Step 2: Take the largest cube less than or equal to the front block. For 32, 3 cubed is 27, so the answer is 32!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "SEC 1.2",
                "title": "1.2 Cubic Numbers: 3D Cubes vs Cuboids (pp. 11–12)",
                "sub": "How many 1 cm cubes make a 2 cm cube, 3 cm cube, or 4 cm cube? Why is a cuboid NOT a cube?",
                "diag": "cubes_3d_compare", "diag_title": "3D Unit-Cube Stacks: Equal Edges (Cube) vs Unequal (Cuboid)",
                "rows": [
                    {"tag": "CUBE", "col": "#38bdf8", "text": "A cube has ALL edges equal meeting at 90°: 2×2×2 = 8,  3×3×3 = 27 unit cubes.", "speak": "In 3D geometry, a cube has equal length, breadth, and height. A 2 by 2 by 2 cube holds 8 unit cubes; 3 by 3 by 3 holds 27!"},
                    {"tag": "CUBOID", "col": "#fb7185", "text": "A 3×2×2 Cuboid has 12 unit cubes — unequal edges ⇒ 12 is NOT a perfect cube!", "speak": "Look at the red 3 by 2 by 2 cuboid! Because its edges are unequal, 12 is not a perfect cube."},
                    {"tag": "4×4×4", "col": "#fde047", "text": "4×4×4 = 64 unit cubes (4 square layers of 16 unit cubes each).", "speak": "A 4-unit cube has 4 layers of 4 by 4 equals 16 cubes each, making 64 unit cubes."},
                    {"tag": "GENERAL", "col": "#4ade80", "text": "For any n, n × n × n = n³ ('n cubed'). Perfect cubes: 1, 8, 27, 64, 125...", "speak": "In general, n times n times n is n cubed. Numbers like 1, 8, 27, 64, 125 are perfect cubes!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 12–13",
                "title": "4×4×4 Layer Model, 1³–20³ Table & Cube Properties",
                "sub": "Last digits of cubes, trailing zeros (00?), fractions, decimals & negatives!",
                "diag": "cube_4x4x4", "diag_title": "4×4×4 Cube: 4 Layers × 16 Unit Cubes = 64",
                "rows": [
                    {"tag": "1³ TO 10³", "col": "#38bdf8", "text": "1, 8, 27, 64, 125, 216, 343, 512, 729, 1000.", "speak": "Cubes 1 to 10 are 1, 8, 27, 64, 125, 216, 343, 512, 729, and 1000."},
                    {"tag": "11³ TO 20³", "col": "#f8fafc", "text": "1331, 1728, 2197, 2744, 3375, 4096, 4913, 5832, 6859, 8000.", "speak": "11 to 20 cubed are 1331, 1728, 2197, 2744, 3375, 4096, 4913, 5832, 6859, and 8000."},
                    {"tag": "DIGITS/0s", "col": "#fde047", "text": "Cubes can end in ANY digit 0–9! Trailing zeros must be a multiple of 3 (never 00).", "speak": "Unlike squares, cubes can end in any digit 0 to 9! And trailing zeros come in triples, so a cube can never end in two zeros."},
                    {"tag": "EXAMPLES", "col": "#4ade80", "text": "(4/6)³ = 64/216  |  (13.08)³ = 2237.810112  |  (−6)³ = −216.", "speak": "We can also cube fractions, decimals, and negative numbers: minus 6 cubed is minus 216!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 13",
                "title": "Taxicab Numbers: Hardy–Ramanujan 1729 & Try This!",
                "sub": "1729 = 1³ + 12³ = 9³ + 10³. Express 4104 and 13832 as sum of two positive cubes in two ways!",
                "diag": "taxicab_1729", "diag_title": "1729 = 1³ + 12³ = 9³ + 10³",
                "rows": [
                    {"tag": "1729", "col": "#fde047", "text": "Smallest number expressible as sum of two cubes in 2 ways: 1³+12³ = 9³+10³.", "speak": "1729 is the famous Hardy-Ramanujan Taxicab Number: 1 cubed plus 12 cubed equals 9 cubed plus 10 cubed!"},
                    {"tag": "4104", "col": "#4ade80", "text": "4104 = 2³ + 16³ (8 + 4096)  AND  4104 = 9³ + 15³ (729 + 3375).", "speak": "For Try This: 4104 equals 2 cubed plus 16 cubed, and also 9 cubed plus 15 cubed!"},
                    {"tag": "13832", "col": "#4ade80", "text": "13832 = 2³ + 24³ (8 + 13824)  AND  13832 = 18³ + 20³ (5832 + 8000).", "speak": "And 13832 equals 2 cubed plus 24 cubed, and also 18 cubed plus 20 cubed!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "PP. 14–15",
                "title": "Odd-Sum Cubes, Cube Roots (Triplets) & Differences",
                "sub": "Find 91+93+...+109 without adding; test 3375 & 500; compute ∛64, ∛512, ∛729; successive differences.",
                "diag": "diff_levels", "diag_title": "Successive Differences: Level 2 (=2) vs Level 3 (=6)",
                "rows": [
                    {"tag": "ODD SUM", "col": "#fde047", "text": "10 consecutive odd numbers (91 to 109) = 10th row ⇒ Sum = 10³ = 1000!", "speak": "Notice 91 to 109 has 10 consecutive odd numbers, so their sum is simply 10 cubed equals 1000!"},
                    {"tag": "TRIPLETS", "col": "#f8fafc", "text": "3375 = 3³ × 5³ = 15³ ⇒ ∛3375 = 15.  500 = 2² × 5³ (2 not in triplet ⇒ NOT cube).", "speak": "Prime factors must form triplets! 3375 is 3 cubed times 5 cubed, so cube root is 15. 500 has only two 2s, not a cube."},
                    {"tag": "IN-TEXT", "col": "#38bdf8", "text": "(i) ∛64 = 4   (ii) ∛512 = 8   (iii) ∛729 = 9.", "speak": "Quick answers: cube root of 64 is 4, cube root of 512 is 8, and cube root of 729 is 9."},
                    {"tag": "DIFFS", "col": "#4ade80", "text": "Squares reach constant 2 at Level 2 (2!). Cubes reach constant 6 at Level 3 (3!).", "speak": "Successive differences of squares become constant 2 at level 2, while cubes become constant 6 at level 3!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "SEC 1.3",
                "title": "1.3 A Pinch of History (pp. 15–16)",
                "sub": "From Babylonian clay tablets (1700 BCE) to Aryabhata (499 CE) & Brahmagupta (628 CE).",
                "diag": None,
                "rows": [
                    {"tag": "BABYLON", "col": "#38bdf8", "text": "1700 BCE: Babylonians compiled square & cube tables on clay tablets.", "speak": "Babylonians compiled the earliest square and cube tables on clay tablets around 1700 B C E."},
                    {"tag": "SANSKRIT", "col": "#fde047", "text": "varga = square, ghana = cube, varga-varga = 4th power (3rd century BCE).", "speak": "Ancient Indian texts used varga for square, ghana for cube, and varga-varga for fourth power."},
                    {"tag": "ROOTS", "col": "#f8fafc", "text": "mula (plant root) → varga-mula & ghana-mula; emulated as jidhr (Arabic) & radix (Latin).", "speak": "The Sanskrit word mula, meaning plant root, gave us varga-mula and ghana-mula, inspiring Arabic jidhr and Latin radix!"},
                    {"tag": "SCHOLARS", "col": "#4ade80", "text": "Aryabhata (499 CE) defined varga; Brahmagupta (628 CE) explained pada (root) of krti.", "speak": "Aryabhata in 499 C E and Brahmagupta in 628 C E formalised these geometric and algebraic roots."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 16 Q1",
                "title": "Figure it Out (p. 16) — Question 1",
                "sub": "Find the cube roots of 27000 and 10648.",
                "diag": None,
                "rows": [
                    {"tag": "(i) 27000", "col": "#f8fafc", "text": "27000 = 27 × 1000 = (3 × 3 × 3) × (10 × 10 × 10) = 3³ × 10³ = 30³.", "speak": "Question 1: Find cube roots of 27000 and 10648. 27000 is 3 cubed times 10 cubed, equals 30 cubed."},
                    {"tag": "ANS (i)", "col": "#4ade80", "text": "∛27000 = 30.", "speak": "So cube root of 27000 is 30."},
                    {"tag": "(ii) 10648", "col": "#f8fafc", "text": "10648 = (2 × 2 × 2) × (11 × 11 × 11) = 2³ × 11³ = 22³.", "speak": "10648 prime factorises into 2 cubed times 11 cubed, which is 22 cubed."},
                    {"tag": "ANS (ii)", "col": "#4ade80", "text": "∛10648 = 22.", "speak": "So cube root of 10648 is 22!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 16 Q2",
                "title": "Figure it Out (p. 16) — Question 2",
                "sub": "What number will you multiply by 1323 to make it a cube number?",
                "diag": "cuboid_to_cube", "diag_title": "Incomplete Triplet (Cuboid) × 7 → Perfect Cube",
                "rows": [
                    {"tag": "FACTORISE", "col": "#38bdf8", "text": "1323 = 3 × 441 = 3 × 3 × 3 × 7 × 7 = 3³ × 7².", "speak": "Question 2: Prime factorise 1323. We get three 3s and two 7s."},
                    {"tag": "CHECK", "col": "#fde047", "text": "3 forms a complete triplet (3³), while 7 appears only twice (7²). One 7 is missing!", "speak": "3 is in a complete triplet, but 7 appears only twice — just like an incomplete cuboid needing one more layer!"},
                    {"tag": "MULTIPLY", "col": "#f8fafc", "text": "1323 × 7 = 3³ × 7³ = (3 × 7)³ = 21³ = 9261.", "speak": "Multiplying by 7 completes the triplet to give 21 cubed equals 9261."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "Smallest number to multiply = 7.", "speak": "Final answer: multiply 1323 by 7!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 16 Q3",
                "title": "Figure it Out (p. 16) — Question 3 (True or False)",
                "sub": "State true or false. Explain your reasoning: (i)–(v).",
                "diag": None,
                "rows": [
                    {"tag": "(i) FALSE", "col": "#fb7185", "text": "Cube of odd is always ODD (e.g., 3³ = 27, odd × odd × odd = odd).", "speak": "Question 3: All five are False! (i) False: cube of an odd number is always odd, like 3 cubed equals 27."},
                    {"tag": "(ii) FALSE", "col": "#fb7185", "text": "2³ = 8, 12³ = 1728 — cubes of numbers ending in 2 always end in 8!", "speak": "(ii) False: 2 cubed is 8, and 12 cubed is 1728."},
                    {"tag": "(iii) FALSE", "col": "#fb7185", "text": "Smallest 2-digit cube is 10³ = 1000 (already 4 digits, never 3 digits).", "speak": "(iii) False: even the smallest 2-digit number 10 cubed is 1000, which has 4 digits."},
                    {"tag": "(iv) FALSE", "col": "#fb7185", "text": "Largest 2-digit cube is 99³ = 970,299 (only 6 digits, never 7+).", "speak": "(iv) False: largest 2-digit cube 99 cubed is 970,299 — only 6 digits."},
                    {"tag": "(v) FALSE", "col": "#fb7185", "text": "e.g. 2³ = 8 has 4 factors (1,2,4,8) — EVEN! Only squares have odd factors.", "speak": "(v) False: 8 has 4 factors (even), not odd!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 16 Q4",
                "title": "Figure it Out (p. 16) — Question 4 (No-Factorisation Trick)",
                "sub": "Guess without factorisation the cube roots of 1331, 4913, 12167, and 32768.",
                "diag": "exam_trick_cube", "diag_title": "Units Digit + Thousands Block Method",
                "rows": [
                    {"tag": "1331", "col": "#f8fafc", "text": "1 | 331: ends in 1 → 1;  1³=1 ≤ 1 ⇒ ∛1331 = 11.", "speak": "Question 4: Guess without factorisation! For 1331: ends in 1, front 1 gives 1, so 11!"},
                    {"tag": "4913", "col": "#f8fafc", "text": "4 | 913: ends in 3 → 7 (7³=343);  1³=1 < 4 < 2³=8 ⇒ ∛4913 = 17.", "speak": "For 4913: ends in 3 gives 7; front 4 lies between 1 and 8, so 17!"},
                    {"tag": "12167", "col": "#f8fafc", "text": "12 | 167: ends in 7 → 3 (3³=27);  2³=8 < 12 < 3³=27 ⇒ ∛12167 = 23.", "speak": "For 12167: ends in 7 gives 3; front 12 gives 2, so 23!"},
                    {"tag": "32768", "col": "#4ade80", "text": "32 | 768: ends in 8 → 2 (2³=8);  3³=27 < 32 < 4³=64 ⇒ ∛32768 = 32!", "speak": "For 32768: ends in 8 gives 2; front 32 gives 3, so 32!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 17 Q5",
                "title": "Figure it Out (p. 17) — Question 5",
                "sub": "Which of the following is the greatest? Explain: (i) 67³−66³  (ii) 43³−42³  (iii) 67²−66²  (iv) 43²−42²",
                "diag": None,
                "rows": [
                    {"tag": "CUBES", "col": "#fde047", "text": "(i) 67³−66³ = 1 + 3(67)(66) = 13,267  |  (ii) 43³−42³ = 1 + 3(43)(42) = 5,419.", "speak": "Question 5: Compare consecutive cube differences vs square differences! 67 cubed minus 66 cubed is 13,267, much larger than 43 cubed minus 42 cubed."},
                    {"tag": "SQUARES", "col": "#38bdf8", "text": "(iii) 67²−66² = 67 + 66 = 133  |  (iv) 43²−42² = 43 + 42 = 85.", "speak": "Meanwhile, 67 squared minus 66 squared is only 133, and 43 squared minus 42 squared is 85."},
                    {"tag": "ANSWER", "col": "#4ade80", "text": "(i) 67³ − 66³ is the GREATEST (larger base + cube growth > square growth).", "speak": "Clearly, (i) 67 cubed minus 66 cubed is the greatest!"},
                ],
            },
            {
                "mode": "SUMMARY", "badge": "PP. 17–18",
                "title": "Summary, Square Pairs Puzzle & End Exam Tricks",
                "sub": "Arrange 1–17 in a row so adjacent sums are squares + Final Exam-Tricks Master Recap!",
                "diag": "cubes_3d_compare", "diag_title": "Squares (2D) & Cubes/Cuboids (3D) Complete!",
                "rows": [
                    {"tag": "PUZZLE 1-17", "col": "#fb7185", "text": "Unique row (or reverse): 16-9-7-2-14-11-5-4-12-13-3-6-10-15-1-8-17 (16 & 17 have only 1 partner!).", "speak": "In Puzzle Time, 1 to 17 in a row has a unique solution starting at 16 and ending at 17, because 16, 17, and 8 have limited square partners!"},
                    {"tag": "TRICK 1", "col": "#fde047", "text": "Square vs Cube: Squares NEVER end in 2,3,7,8 (even zeros); Cubes end in 0–9 (triple zeros).", "speak": "Final Exam Tricks Recap! Squares never end in 2, 3, 7, 8 and have even zeros; cubes can end in any digit and have triple zeros."},
                    {"tag": "TRICK 2", "col": "#4ade80", "text": "5-Sec Roots: Pair primes for √, triplet primes for ∛, or split last 3 digits for instant ∛!", "speak": "Pair primes for square roots, triplet primes for cube roots, and use the 3-digit split for instant cube roots. You're ready to score 100%!"},
                ],
            },
        ],
    },
}


async def build_part(part_num: int):
    p = PARTS[part_num]
    pdir = p["dir"]
    pdir.mkdir(parents=True, exist_ok=True)
    wav = pdir / "cut.wav"
    timings_path = pdir / "timings.json"

    slides_out = []
    segs = []
    t_cur = 0.0

    # 0.3s intro
    sil0 = pdir / "sil0.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.30", str(sil0)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    segs.append(sil0)
    t_cur += 0.30

    for s_idx, sl in enumerate(p["slides"]):
        sl_t0 = t_cur
        rows_out = []
        for r_idx, row in enumerate(sl["rows"]):
            mp3 = pdir / f"s{s_idx:02d}_r{r_idx:02d}.mp3"
            rw = pdir / f"s{s_idx:02d}_r{r_idx:02d}.wav"
            if not rw.exists() or rw.stat().st_size < 2000:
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
            rows_out.append({
                "tag": row["tag"],
                "col": row["col"],
                "text": row["text"],
                "t0": round(t_cur, 3),
                "t1": round(t_cur + d, 3),
            })
            segs.append(rw)
            t_cur += d

            gap = pdir / f"s{s_idx:02d}_g{r_idx:02d}.wav"
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.25", str(gap)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            segs.append(gap)
            t_cur += 0.25

        # Slide end pause 0.65s
        sp = pdir / f"s{s_idx:02d}_end.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.65", str(sp)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        segs.append(sp)
        t_cur += 0.65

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
