#!/usr/bin/env python3
"""Build all 5 parts of Class 8 Maths Chapter 6: We Distribute, Yet Things Multiply.
- 1 Question = 1 Full Dedicated Slide (even small ones), full exam-ready steps.
- Zero card/box borders; pure #000000 black screen.
- Rich 3D isometric & animated visuals on EVERY SINGLE SLIDE.
- Default voice: en-IN-PrabhatNeural (-3%) with ffmpeg silenceremove.
"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_maths8_ch6_engine import make_story_js

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

# =========================================================================
# PART 1: Section 6.1 — Increments, Identity 1, Examples 1-3, Fast Mult
# =========================================================================
PART1_TITLE = "DISTRIBUTIVE PROPERTY, IDENTITY 1 & FAST MULTIPLICATION"
PART1_SLIDES = [
    {
        "mode": "CONCEPT",
        "sec": "6.1 INCREMENTS",
        "title": "6.1 Increments in Products — 23 × 27",
        "sub": "1. Increase 23 by 1. 2. Increase 27 by 1. 3. Increase both by 1.",
        "diag": {
            "type": "area3d",
            "title": "3D Area Model: (a + 1)(b + 1)",
            "cols": ["b = 27", "+ 1"],
            "rows": ["a = 23", "+ 1"],
            "blocks": [
                {"label": "ab", "sub": "23 × 27"},
                {"label": "a · 1", "sub": "+23"},
                {"label": "1 · b", "sub": "+27"},
                {"label": "1 × 1", "sub": "+1"},
            ],
            "eq": "24 × 28 = 23×27 + (27 + 23 + 1)",
        },
        "rows": [
            {"lbl": "CONCEPT", "lblColor": "#10b981", "color": "#f8fafc",
             "text": "If a and b are multiplied, increasing b by 1 gives a(b + 1) = ab + a. Increasing 27 by 1 adds 23 to 23 × 27.",
             "speech": "Let us explore how a product changes when its numbers increase. Using distributivity, a times b plus 1 equals a b plus a. So increasing 27 by 1 increases the product 23 times 27 by 23."},
            {"lbl": "CASE 2", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Increasing a (23) by 1 gives (a + 1)b = ab + b. So 24 × 27 = 23 × 27 + 27 (increase = 27).",
             "speech": "Similarly, increasing the first number 23 by 1 adds 27 to the product."},
            {"lbl": "CASE 3", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Increasing BOTH by 1: (a+1)(b+1) = (a+1)b + (a+1)1 = ab + b + a + 1. Increase = 27 + 23 + 1 = 51.",
             "speech": "When both numbers are increased by 1, a plus 1 times b plus 1 expands to a b plus b plus a plus 1. For 23 and 27, the total increase is 27 plus 23 plus 1, which equals 51!"},
            {"lbl": "SIGN MIX", "lblColor": "#a855f7", "color": "#4ade80",
             "text": "Increase a by 1, decrease b by 1: (a+1)(b−1) = ab + b − a − 1. For 23 & 27: +27 − 23 − 1 = +3.",
             "speech": "What if one increases by 1 and the other decreases by 1? a plus 1 times b minus 1 equals a b plus b minus a minus 1. For 23 and 27, the product increases by 3, though if b minus a minus 1 is negative, it can decrease!"},
        ],
    },
    {
        "mode": "CONCEPT",
        "sec": "IDENTITY 1",
        "title": "Identity 1: (a + m)(b + n) = ab + mb + an + mn",
        "sub": "General product when one number changes by m and the other by n (p. 139–140).",
        "diag": {
            "type": "area3d",
            "title": "3D Extruded Proof of Identity 1",
            "cols": ["b", "n"],
            "rows": ["a", "m"],
            "blocks": [
                {"label": "ab", "sub": "Original"},
                {"label": "an", "sub": "a × n"},
                {"label": "mb", "sub": "m × b"},
                {"label": "mn", "sub": "m × n"},
            ],
            "eq": "(a + m)(b + n) = ab + mb + an + mn",
        },
        "rows": [
            {"lbl": "IDENTITY 1", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(a + m)(b + n) = (a + m)b + (a + m)n = ab + mb + an + mn. Increase = mb + an + mn.",
             "speech": "An algebraic statement true for all integer values is called an identity. Identity 1 states that a plus m times b plus n equals a b plus m b plus a n plus m n. Look at the 4 three-D blocks on the right!"},
            {"lbl": "Q (p.140)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(i) Decreased by 2, increased by 3 (m = −2, n = +3): (a − 2)(b + 3) = ab + 3a − 2b − 6.",
             "speech": "Let us solve the page 140 questions using Identity 1. Part 1: one number decreased by 2, other increased by 3. Setting m equals minus 2 and n equals plus 3 gives a b plus 3 a minus 2 b minus 6."},
            {"lbl": "PART (ii)", "lblColor": "#38bdf8", "color": "#4ade80",
             "text": "(ii) Both decreased by 3 and 4 (m = −3, n = −4): (a − 3)(b − 4) = ab − 4a − 3b + 12.",
             "speech": "Part 2: both decreased by 3 and 4. Setting m equals minus 3 and n equals minus 4 gives a b minus 4 a minus 3 b plus 12. Notice minus 3 times minus 4 is plus 12!"},
        ],
    },
    {
        "mode": "EXAMPLE",
        "sec": "EXAMPLE 1",
        "title": "Example 1: Expand (3a / 2)(a − b + 1/5)",
        "sub": "Distributive property over three terms inside a bracket (pp. 140–141).",
        "diag": {
            "type": "area3d",
            "title": "3D Strip Model: (3a/2) × 3 Terms",
            "cols": ["a", "−b", "+1/5"],
            "rows": ["3a/2"],
            "blocks": [
                {"label": "(3/2)a²", "sub": "(3a/2)×a"},
                {"label": "−(3/2)ab", "sub": "(3a/2)×(−b)"},
                {"label": "+(3/10)a", "sub": "(3a/2)×(1/5)"},
            ],
            "eq": "No like terms → cannot simplify further!",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Expression: (3a/2)(a − b + 1/5). Multiply 3a/2 by each of the three terms inside.",
             "speech": "Example 1: Expand 3 a over 2 times a minus b plus 1 over 5. Distributivity works for any number of terms inside the bracket."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "= (3a/2 × a) − (3a/2 × b) + (3a/2 × 1/5) = (3/2)a² − (3/2)ab + (3/10)a.",
             "speech": "Multiplying term by term: 3 a over 2 times a gives 3 by 2 a squared. Minus 3 a over 2 times b gives minus 3 by 2 a b. Plus 3 a over 2 times 1 by 5 gives 3 by 10 a."},
            {"lbl": "CHECK", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Answer: (3/2)a² − (3/2)ab + (3/10)a. None are like terms (different letter-numbers), so it stops here.",
             "speech": "Can any two terms be added? No, because a squared, a b, and a are not like terms. So this is the final simplified expression."},
        ],
    },
    {
        "mode": "EXAMPLE",
        "sec": "EXAMPLE 2",
        "title": "Example 2: Expand (a + b)(a + b)",
        "sub": "Combining like terms ba + ab = 2ab (p. 141).",
        "diag": {
            "type": "area3d",
            "title": "3D Square Decomposition: (a + b)²",
            "cols": ["a", "b"],
            "rows": ["a", "b"],
            "blocks": [
                {"label": "a²", "sub": "a × a"},
                {"label": "ab", "sub": "a × b"},
                {"label": "ba", "sub": "b × a"},
                {"label": "b²", "sub": "b × b"},
            ],
            "eq": "(a + b)(a + b) = a² + 2ab + b²",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Expand (a + b)(a + b) using the distributive property.",
             "speech": "Example 2: Expand a plus b times a plus b."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "= (a + b)a + (a + b)b = a×a + b×a + a×b + b×b = a² + ba + ab + b².",
             "speech": "Distributing a plus b across a and b gives a squared plus b a plus a b plus b squared."},
            {"lbl": "LIKE TERMS", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Since ba = ab, combine like terms: ba + ab = 2ab. Answer: a² + 2ab + b².",
             "speech": "Since b a equals a b, they are like terms and add up to 2 a b. Thus, a plus b whole squared equals a squared plus 2 a b plus b squared."},
        ],
    },
    {
        "mode": "EXAMPLE",
        "sec": "EXAMPLE 3",
        "title": "Example 3: Expand (a + b)(a² + 2ab + b²)",
        "sub": "Multiplying a binomial by a trinomial & Brahmagupta's khanda-gunanam (pp. 141–142).",
        "diag": {
            "type": "cube3d",
            "title": "3D Volume Assembly: (a + b)³",
            "eq": "(a+b)(a²+2ab+b²) = a³ + 3a²b + 3ab² + b³",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Expand (a + b)(a² + 2ab + b²).",
             "speech": "Example 3: Expand a plus b times a squared plus 2 a b plus b squared."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "= (a+b)a² + (a+b)(2ab) + (a+b)b² = a³ + a²b + 2a²b + 2ab² + ab² + b³.",
             "speech": "Distributing a plus b to each term gives a cubed plus a squared b plus 2 a squared b plus 2 a b squared plus a b squared plus b cubed."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Combine like terms: a²b + 2a²b = 3a²b, and 2ab² + ab² = 3ab². Result: a³ + 3a²b + 3ab² + b³.",
             "speech": "Combining like terms gives a cubed plus 3 a squared b plus 3 a b squared plus b cubed — represented in 3D by the blocks on the right! Brahmagupta called this khanda-gunanam, multiplication by parts."},
        ],
    },
    {
        "mode": "CONCEPT",
        "sec": "FAST MULT",
        "title": "Fast Multiplication by 11, 101, 1001, 99, 999 (Ista-gunana)",
        "sub": "One-line shifted addition using dcba × (10 + 1), (100 + 1), (100 − 1) (pp. 143–144).",
        "diag": {
            "type": "mult_shift",
            "title": "One-Line Shift Method: 3874 × 11",
            "rows": [
                {"text": "  3 8 7 4 0   (× 10)", "color": "#38bdf8"},
                {"text": "+   3 8 7 4   (× 1)", "color": "#fbbf24", "lineAfter": True},
                {"text": "  4 2 6 1 4", "color": "#4ade80", "bold": True},
            ],
            "note": "Brahmagupta's Ista-gunana (628 CE)",
        },
        "rows": [
            {"lbl": "× 11 RULE", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Write units digit, add adjacent pairs right-to-left with carries, write first digit + carry. 3874×11 = 42614; 5678×11 = 62458.",
             "speech": "Using distributivity, multiplying by 11 is times 10 plus 1. Write the units digit, add adjacent pairs from right to left carrying tens, and finish with the leading digit. So 3874 times 11 is 42614, and 5678 times 11 is 62458."},
            {"lbl": "p.144 ×11", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(i) 94×11 = 1034  (ii) 495×11 = 5445  (iii) 3279×11 = 36069  (iv) 4791256×11 = 52703816.",
             "speech": "Checking the page 144 drills: 94 times 11 is 1034; 495 times 11 is 5445; 3279 times 11 is 36069; and 4791256 times 11 is 52703816."},
            {"lbl": "×101 & ×99", "lblColor": "#34d399", "color": "#4ade80",
             "text": "89×101 = 8989; 949×101 = 95849; 265831×1001 = 266096831; 1111×1001 = 1112111; 9734×99 = 963666; 23478×999 = 23454522.",
             "speech": "For 101, shift by 2 places: 89 times 101 is 8989, and 949 times 101 is 95849. For 1001, shift by 3: 265831 times 1001 is 266096831, and 1111 times 1001 is 1112111. For 99 and 999, subtract from 100 or 1000 times the number!"},
        ],
    },
]

# =========================================================================
# PART 2: Figure it Out Set 1 (pp. 142-143) — Q1 to Q5 (1 Q per Slide!)
# =========================================================================
PART2_TITLE = "FIGURE IT OUT SET 1 (PP. 142–143) — Q1 TO Q5"
PART2_SLIDES = [
    {
        "mode": "EXERCISE",
        "sec": "SET 1 • Q1",
        "title": "Figure it Out (p. 142) — Q1: 3 × 3 Multiplication Grid",
        "sub": "If the middle number of a 3 × 3 frame is pq, write expressions for all other numbers in the grid.",
        "diag": {
            "type": "grid3x3",
            "title": "3 × 3 Multiplication Frame Around pq",
            "note": "Row = p−1, p, p+1  |  Col = q−1, q, q+1",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Middle cell = pq (row p, column q). Moving up/down changes row by ±1; left/right changes column by ±1.",
             "speech": "Question 1, page 142. In the multiplication grid, the center cell is p q, meaning row p and column q."},
            {"lbl": "ROW p−1", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Top row (row p − 1): (p−1)(q−1),  (p−1)q,  (p−1)(q+1).",
             "speech": "Moving one row up gives row p minus 1, so the top three cells are p minus 1 times q minus 1, p minus 1 times q, and p minus 1 times q plus 1."},
            {"lbl": "ROW p", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Middle row (row p): p(q−1),  pq,  p(q+1).",
             "speech": "The middle row has p times q minus 1, p q, and p times q plus 1."},
            {"lbl": "ROW p+1", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Bottom row (row p + 1): (p+1)(q−1),  (p+1)q,  (p+1)(q+1). Every cell is shown in the 3×3 grid!",
             "speech": "Moving one row down gives row p plus 1: p plus 1 times q minus 1, p plus 1 times q, and p plus 1 times q plus 1."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 1 • Q2 (i-iii)",
        "title": "Figure it Out (p. 143) — Q2 (i), (ii), (iii): Expand Products",
        "sub": "Expand: (i) (3 + u)(v − 3)   (ii) (2/3)(15 + 6a)   (iii) (10a + b)(10c + d)",
        "diag": {
            "type": "area3d",
            "title": "3D Area Model: (10a + b)(10c + d)",
            "cols": ["10c", "d"],
            "rows": ["10a", "b"],
            "blocks": [
                {"label": "100ac", "sub": "10a×10c"},
                {"label": "10ad", "sub": "10a×d"},
                {"label": "10bc", "sub": "b×10c"},
                {"label": "bd", "sub": "b×d"},
            ],
            "eq": "(10a+b)(10c+d) = 100ac + 10ad + 10bc + bd",
        },
        "rows": [
            {"lbl": "FORMULA", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Distributive Property: (x + y)(w + z) = xw + xz + yw + yz.",
             "speech": "Question 2, parts 1 to 3. We apply the distributive property to each product."},
            {"lbl": "PART (i)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(3 + u)(v − 3) = 3(v − 3) + u(v − 3) = 3v − 9 + uv − 3u = 3v − 3u + uv − 9.",
             "speech": "Part 1: 3 plus u times v minus 3 equals 3 v minus 9 plus u v minus 3 u."},
            {"lbl": "PART (ii)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(2/3)(15 + 6a) = (2/3)×15 + (2/3)×6a = 10 + 4a.",
             "speech": "Part 2: 2 thirds of 15 plus 6 a equals 2 thirds of 15, which is 10, plus 2 thirds of 6 a, which is 4 a."},
            {"lbl": "PART (iii)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(10a + b)(10c + d) = 10a(10c + d) + b(10c + d) = 100ac + 10ad + 10bc + bd.",
             "speech": "Part 3: 10 a plus b times 10 c plus d equals 100 a c plus 10 a d plus 10 b c plus b d, just like multiplying two 2-digit numbers!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 1 • Q2 (iv-vi)",
        "title": "Figure it Out (p. 143) — Q2 (iv), (v), (vi): Expand Products",
        "sub": "Expand: (iv) (3 − x)(x − 6)   (v) (−5a + b)(c + d)   (vi) (5 + z)(y + 9)",
        "diag": {
            "type": "area3d",
            "title": "3D Term-by-Term Model: (3 − x)(x − 6)",
            "cols": ["x", "−6"],
            "rows": ["3", "−x"],
            "blocks": [
                {"label": "3x", "sub": "3 × x"},
                {"label": "−18", "sub": "3 × (−6)"},
                {"label": "−x²", "sub": "−x × x"},
                {"label": "+6x", "sub": "−x × (−6)"},
            ],
            "eq": "3x + 6x = 9x  ⇒  −x² + 9x − 18",
        },
        "rows": [
            {"lbl": "PART (iv)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(3 − x)(x − 6) = 3(x − 6) − x(x − 6) = 3x − 18 − x² + 6x = −x² + 9x − 18.",
             "speech": "Part 4: 3 minus x times x minus 6 equals 3 x minus 18 minus x squared plus 6 x. Combining 3 x and 6 x gives minus x squared plus 9 x minus 18."},
            {"lbl": "PART (v)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(−5a + b)(c + d) = −5a(c + d) + b(c + d) = −5ac − 5ad + bc + bd.",
             "speech": "Part 5: minus 5 a plus b times c plus d equals minus 5 a c minus 5 a d plus b c plus b d."},
            {"lbl": "PART (vi)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(5 + z)(y + 9) = 5(y + 9) + z(y + 9) = 5y + 45 + yz + 9z = 5y + yz + 9z + 45.",
             "speech": "Part 6: 5 plus z times y plus 9 equals 5 y plus y z plus 9 z plus 45."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 1 • Q3",
        "title": "Figure it Out (p. 143) — Q3: Unchanged Product Examples",
        "sub": "Find 3 examples where the product remains unchanged when one number is increased by 2 and the other decreased by 4.",
        "diag": {
            "type": "balance_scale",
            "title": "Balanced Product: (a + 2)(b − 4) = ab",
            "left": "(a+2)(b−4)",
            "right": "ab",
            "tilt": 0.0,
            "note": "−4a + 2b − 8 = 0  ⇒  b = 2a + 4",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Let the two numbers be a and b. New product = (a + 2)(b − 4). Condition: (a + 2)(b − 4) = ab.",
             "speech": "Question 3, page 143. Let the two numbers be a and b. Increasing a by 2 and decreasing b by 4 gives a plus 2 times b minus 4 equals a b."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Expand LHS: ab − 4a + 2b − 8 = ab  ⇒  −4a + 2b − 8 = 0  ⇒  2b = 4a + 8  ⇒  b = 2a + 4.",
             "speech": "Expanding the left side gives a b minus 4 a plus 2 b minus 8 equals a b. Cancelling a b leaves 2 b equals 4 a plus 8, so b equals 2 a plus 4."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "3 Examples: (a=1, b=6) [1×6 = 3×2 = 6]; (a=2, b=8) [2×8 = 4×4 = 16]; (a=3, b=10) [3×10 = 5×6 = 30].",
             "speech": "Substituting a equals 1, 2, and 3 gives three pairs: 1 and 6, 2 and 8, and 3 and 10. All keep the product unchanged!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 1 • Q4",
        "title": "Figure it Out (p. 143) — Q4: Expand Trinomial Products",
        "sub": "Expand (i) (a + ab − 3b²)(4 + b), and (ii) (4y + 7)(y + 11z − 3).",
        "diag": {
            "type": "area3d",
            "title": "3D Grid: (4y + 7)(y + 11z − 3)",
            "cols": ["y", "+11z", "−3"],
            "rows": ["4y", "+7"],
            "blocks": [
                {"label": "4y²"},
                {"label": "44yz"},
                {"label": "−12y"},
                {"label": "7y"},
                {"label": "77z"},
                {"label": "−21"},
            ],
            "eq": "−12y + 7y = −5y",
        },
        "rows": [
            {"lbl": "PART (i)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(a + ab − 3b²)(4 + b) = 4(a + ab − 3b²) + b(a + ab − 3b²) = 4a + 4ab − 12b² + ab + ab² − 3b³.",
             "speech": "Question 4, part 1: distribute 4 and b over a plus a b minus 3 b squared to get 4 a plus 4 a b minus 12 b squared plus a b plus a b squared minus 3 b cubed."},
            {"lbl": "ANS (i)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Combine like terms (4ab + ab = 5ab): 4a + 5ab + ab² − 12b² − 3b³.",
             "speech": "Combining 4 a b and a b gives 4 a plus 5 a b plus a b squared minus 12 b squared minus 3 b cubed."},
            {"lbl": "PART (ii)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(4y + 7)(y + 11z − 3) = 4y(y + 11z − 3) + 7(y + 11z − 3) = 4y² + 44yz − 12y + 7y + 77z − 21.",
             "speech": "Part 2: distributing 4 y plus 7 over y plus 11 z minus 3 gives 4 y squared plus 44 y z minus 12 y plus 7 y plus 77 z minus 21."},
            {"lbl": "ANS (ii)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Combine like terms (−12y + 7y = −5y): 4y² + 44yz + 77z − 5y − 21.",
             "speech": "Combining minus 12 y and 7 y gives 4 y squared plus 44 y z plus 77 z minus 5 y minus 21."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 1 • Q5",
        "title": "Figure it Out (p. 143) — Q5: Difference of Powers Pattern",
        "sub": "Expand (i) (a−b)(a+b), (ii) (a−b)(a²+ab+b²), (iii) (a−b)(a³+a²b+ab²+b³). Find the next identity!",
        "diag": {
            "type": "cube3d",
            "title": "Telescoping Cancellation: aⁿ − bⁿ",
            "items": [
                {"lbl": "a⁴", "dx": 0, "dy": 0, "sz": 42, "c": ["#38bdf8", "#0284c7", "#0369a1"]},
                {"lbl": "0", "dx": -90, "dy": 55, "sz": 28, "c": ["#64748b", "#475569", "#334155"]},
                {"lbl": "0", "dx": 90, "dy": 55, "sz": 28, "c": ["#64748b", "#475569", "#334155"]},
                {"lbl": "−b⁴", "dx": 0, "dy": 110, "sz": 26, "c": ["#f43f5e", "#e11d48", "#be123c"]},
            ],
            "eq": "All middle terms cancel!  ⇒  aⁿ − bⁿ",
        },
        "rows": [
            {"lbl": "PART (i)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(a − b)(a + b) = a² + ab − ab − b² = a² − b².",
             "speech": "Question 5, page 143. Part 1: a minus b times a plus b simplifies to a squared minus b squared."},
            {"lbl": "PART (ii)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(a − b)(a² + ab + b²) = a³ + a²b + ab² − a²b − ab² − b³ = a³ − b³.",
             "speech": "Part 2: a minus b times a squared plus a b plus b squared cancels all middle terms, leaving a cubed minus b cubed."},
            {"lbl": "PART (iii)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(a − b)(a³ + a²b + ab² + b³) = a⁴ + a³b + a²b² + ab³ − a³b − a²b² − ab³ − b⁴ = a⁴ − b⁴.",
             "speech": "Part 3: every middle term cancels again, leaving a to the 4 minus b to the 4!"},
            {"lbl": "NEXT", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Next identity: (a − b)(a⁴ + a³b + a²b² + ab³ + b⁴) = a⁵ − b⁵ (all 4 middle pairs cancel!).",
             "speech": "So the next identity in the pattern is a minus b times a to the 4 plus a cubed b plus a squared b squared plus a b cubed plus b to the 4 equals a to the 5 minus b to the 5."},
        ],
    },
]

# =========================================================================
# PART 3: Section 6.2 (Identities 1A, 1B, 1C, Patterns) + Set 2 (p. 149)
# =========================================================================
PART3_TITLE = "IDENTITIES 1A, 1B, 1C, PATTERNS & FIGURE IT OUT SET 2"
PART3_SLIDES = [
    {
        "mode": "CONCEPT",
        "sec": "IDENTITY 1A",
        "title": "6.2 Identity 1A: (a + b)² = a² + 2ab + b²",
        "sub": "Geometric 3D Square Proof + 65², 104², 37², (m+3)², (6+p)², (6x+5)², (3j+2k)² (pp. 145–146).",
        "diag": {
            "type": "area3d",
            "title": "3D Square Split: 65² = (60 + 5)²",
            "cols": ["60 (a)", "5 (b)"],
            "rows": ["60 (a)", "5 (b)"],
            "blocks": [
                {"label": "60² = 3600", "sub": "a²"},
                {"label": "60×5 = 300", "sub": "ab"},
                {"label": "5×60 = 300", "sub": "ba"},
                {"label": "5² = 25", "sub": "b²"},
            ],
            "eq": "(60 + 5)² = 3600 + 600 + 25 = 4225",
        },
        "rows": [
            {"lbl": "IDENTITY 1A", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(a + b)² = a² + 2ab + b². Note: (a+b)² > a² + b² only when 2ab > 0 (i.e. a and b have the same sign and ≠ 0).",
             "speech": "Section 6.2: Identity 1 A states that a plus b whole squared equals a squared plus 2 a b plus b squared. Is it always greater than a squared plus b squared? Only when 2 a b is positive, meaning a and b are non-zero with the same sign."},
            {"lbl": "NUMERALS", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "65² = 4225. 104² = (100+4)² = 10000 + 800 + 16 = 10816. 37² = (30+7)² = 900 + 420 + 49 = 1369.",
             "speech": "Using Identity 1 A: 104 squared is 100 plus 4 squared, giving 10816. 37 squared is 30 plus 7 squared, giving 1369."},
            {"lbl": "ALGEBRA", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(m+3)² = m²+6m+9; (6+p)² = 36+12p+p²; (6x+5)² = 36x²+60x+25; (3j+2k)² = 9j²+12jk+4k².",
             "speech": "And for the algebraic drills: m plus 3 whole squared is m squared plus 6 m plus 9; 6 plus p squared is 36 plus 12 p plus p squared; 6 x plus 5 squared is 36 x squared plus 60 x plus 25; and 3 j plus 2 k squared is 9 j squared plus 12 j k plus 4 k squared."},
        ],
    },
    {
        "mode": "CONCEPT",
        "sec": "IDENTITY 1B",
        "title": "6.2 Identity 1B: (a − b)² = a² + b² − 2ab",
        "sub": "Geometric Cut-and-Restore Proof + 55², 99², 58², (b−6)², (−2a+3)², (7y − 3/4z)² (pp. 146–147).",
        "diag": {
            "type": "diff3d",
            "variant": "square_diff",
            "title": "3D Cut-and-Restore: (60 − 5)²",
            "mainLbl": "55² = 3025",
            "mainSub": "(a − b)²",
            "strip1": "−60×5",
            "strip2": "−5×60",
            "corner": "+5²",
            "eq": "60² − 300 − 300 + 25 = 3025",
        },
        "rows": [
            {"lbl": "IDENTITY 1B", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Subtracting two a×b strips removes the corner b² twice, so add +b² back: (a − b)² = a² − 2ab + b².",
             "speech": "Identity 1 B: to find the area of a minus b whole squared inside a squared, we subtract two strips of area a b. That removes the corner b squared twice, so we add b squared back once!"},
            {"lbl": "NUMERALS", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "99² = (100−1)² = 10000 − 200 + 1 = 9801. 58² = (60−2)² = 3600 − 240 + 4 = 3364.",
             "speech": "Using Identity 1 B: 99 squared is 100 minus 1 squared equals 9801. 58 squared is 60 minus 2 squared equals 3364."},
            {"lbl": "ALGEBRA", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(b−6)² = b²−12b+36; (−2a+3)² = 4a²−12a+9; (7y − 3/4z)² = 49y² − 21y/(2z) + 9/(16z²).",
             "speech": "Expanding the page 147 expressions: b minus 6 squared is b squared minus 12 b plus 36; minus 2 a plus 3 squared is 4 a squared minus 12 a plus 9; and 7 y minus 3 over 4 z squared is 49 y squared minus 21 y over 2 z plus 9 over 16 z squared."},
        ],
    },
    {
        "mode": "CONCEPT",
        "sec": "IDENTITY 1C",
        "title": "Patterns 1 & 2, Identity 1C & Śrīdharācārya's Method",
        "sub": "2(a²+b²) = (a+b)²+(a−b)², (a+b)(a−b) = a²−b², and a² = (a+b)(a−b)+b² (pp. 147–149).",
        "diag": {
            "type": "diff3d",
            "variant": "move_strip",
            "title": "3D Cut & Move Proof: a² − b²",
            "topLbl": "a(a − b)",
            "moveLbl": "b(a − b)",
            "eq": "Moved strip forms (a + b) × (a − b)!",
        },
        "rows": [
            {"lbl": "PATTERN 1", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(a+b)² + (a−b)² = (a²+2ab+b²) + (a²−2ab+b²) = 2(a² + b²).",
             "speech": "Pattern 1: adding Identity 1 A and Identity 1 B cancels 2 a b, giving 2 times a squared plus b squared equals a plus b squared plus a minus b squared."},
            {"lbl": "IDENTITY 1C", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(a+b)(a−b) = a² − b². Moving the bottom b(a−b) strip to the right forms an (a+b) × (a−b) rectangle! 98×102 = 100²−2² = 9996; 45×55 = 50²−5² = 2475.",
             "speech": "Identity 1 C: a plus b times a minus b equals a squared minus b squared, proved geometrically by cutting and moving the bottom strip to the right! So 98 times 102 is 9996, and 45 times 55 is 2475."},
            {"lbl": "SRIDHARACHARYA", "lblColor": "#34d399", "color": "#4ade80",
             "text": "a² = (a+b)(a−b) + b². Ex: 31² = 32×30 + 1² = 961; 197² = 200×194 + 3² = 38809.",
             "speech": "Sridharacharya rearranged Identity 1 C to compute squares fast: a squared equals a plus b times a minus b plus b squared. Thus 31 squared is 32 times 30 plus 1 equals 961, and 197 squared is 200 times 194 plus 9 equals 38809!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 2 • Q1",
        "title": "Figure it Out (p. 149) — Q1: (a − b)² vs (b − a)²",
        "sub": "Which is greater: (a − b)² or (b − a)²? Justify your answer.",
        "diag": {
            "type": "balance_scale",
            "title": "Algebraic & Geometric Equality",
            "left": "(a − b)²",
            "right": "(b − a)²",
            "tilt": 0.0,
            "note": "Both expand to a² − 2ab + b² — Always Equal!",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Compare (a − b)² and (b − a)² for any numbers a and b.",
             "speech": "Figure it Out, page 149, Question 1. Which is greater, a minus b whole squared or b minus a whole squared?"},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Using Identity 1B: (a − b)² = a² − 2ab + b². And (b − a)² = b² − 2ba + a² = a² − 2ab + b².",
             "speech": "Expanding both using Identity 1 B: a minus b whole squared equals a squared minus 2 a b plus b squared. And b minus a whole squared equals b squared minus 2 b a plus a squared, which is the exact same expression!"},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Neither is greater — BOTH ARE EQUAL: (a − b)² = (b − a)² for all values of a and b.",
             "speech": "Therefore, neither is greater; both are always equal!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 2 • Q2",
        "title": "Figure it Out (p. 149) — Q2: Express 100 as Difference of Two Squares",
        "sub": "Express 100 as the difference of two squares.",
        "diag": {
            "type": "diff3d",
            "variant": "move_strip",
            "title": "26² − 24² = (26+24)(26−24) = 50 × 2 = 100",
            "topLbl": "26(2)",
            "moveLbl": "24(2)",
            "eq": "26² − 24² = 676 − 576 = 100",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Find two square numbers a² and b² such that a² − b² = 100.",
             "speech": "Question 2, page 149. Express 100 as the difference of two squares."},
            {"lbl": "FORMULA", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "By Identity 1C: a² − b² = (a + b)(a − b) = 100. Factor 100 as 50 × 2 (both even!).",
             "speech": "Using Identity 1 C, a squared minus b squared equals a plus b times a minus b equals 100. Choosing factors 50 and 2 gives a plus b equals 50 and a minus b equals 2."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Adding: 2a = 52 ⇒ a = 26, b = 24. Check: 26² − 24² = 676 − 576 = 100! (Also 10² − 0² = 100).",
             "speech": "Solving gives a equals 26 and b equals 24. Checking: 26 squared is 676, minus 24 squared 576, equals 100!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 2 • Q3",
        "title": "Figure it Out (p. 149) — Q3: Compute Squares Using Identities",
        "sub": "Find 406², 72², 145², 1097², and 124² using the identities learnt so far.",
        "diag": {
            "type": "area3d",
            "title": "3D Identity Model: 406² = (400 + 6)²",
            "cols": ["400", "6"],
            "rows": ["400", "6"],
            "blocks": [
                {"label": "160000", "sub": "400²"},
                {"label": "2400", "sub": "400×6"},
                {"label": "2400", "sub": "6×400"},
                {"label": "36", "sub": "6²"},
            ],
            "eq": "406² = 160000 + 4800 + 36 = 164836",
        },
        "rows": [
            {"lbl": "(i) 406²", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(400 + 6)² = 400² + 2(400)(6) + 6² = 160000 + 4800 + 36 = 164836.",
             "speech": "Question 3, page 149. First, 406 squared equals 400 plus 6 whole squared, which is 164836."},
            {"lbl": "(ii) 72²", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(70 + 2)² = 4900 + 280 + 4 = 5184.",
             "speech": "Second, 72 squared equals 70 plus 2 whole squared, which is 5184."},
            {"lbl": "(iii) 145²", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(140 + 5)² = 19600 + 1400 + 25 = 21025.",
             "speech": "Third, 145 squared equals 140 plus 5 whole squared, which is 21025."},
            {"lbl": "(iv)-(v)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "1097² = (1100−3)² = 1210000 − 6600 + 9 = 1203409.  124² = (120+4)² = 14400 + 960 + 16 = 15376.",
             "speech": "Fourth, 1097 squared is 1100 minus 3 whole squared equals 1203409. Fifth, 124 squared is 120 plus 4 squared equals 15376."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 2 • Q4",
        "title": "Figure it Out (p. 149) — Q4: Do Patterns 1 & 2 Hold for Negatives & Fractions?",
        "sub": "Do Patterns 1 and 2 hold only for counting numbers? Do they hold for negative integers and fractions?",
        "diag": {
            "type": "balance_scale",
            "title": "Universal Identities Across All Numbers",
            "left": "a = −3, b = 1/2",
            "right": "LHS = RHS",
            "tilt": 0.0,
            "note": "Distributive Law holds for ALL integers & fractions!",
        },
        "rows": [
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "YES! Patterns 1 and 2 hold for ALL numbers — counting numbers, negative integers, zero, and fractions.",
             "speech": "Question 4, page 149. Yes, Patterns 1 and 2 hold for all numbers, including negative integers and fractions!"},
            {"lbl": "WHY", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Because both identities are derived purely from the distributive property, which holds for all real/rational numbers.",
             "speech": "Why? Because both identities come directly from the distributive property, which works for every number."},
            {"lbl": "CHECK", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Ex: a = −3, b = 1/2. Pattern 1: 2(9 + 1/4) = 18.5; (−2.5)² + (−3.5)² = 6.25 + 12.25 = 18.5 ✓. Pattern 2: (−2.5)(−3.5) = 8.75 = 9 − 1/4 ✓.",
             "speech": "Testing a equals minus 3 and b equals one half: Pattern 1 gives 18.5 on both sides, and Pattern 2 gives 8.75 on both sides!"},
        ],
    },
]

# =========================================================================
# PART 4: Section 6.3 (Mind the Mistake #1-#12) & Section 6.4 (Multiple Ways)
# =========================================================================
PART4_TITLE = "MIND THE MISTAKE (#1–#12) & MULTIPLE METHODS (6.4)"
PART4_SLIDES = [
    {
        "mode": "EXERCISE",
        "sec": "6.3 • #1–#4",
        "title": "6.3 Mind the Mistake, Mend the Mistake (#1 to #4)",
        "sub": "(i) Check for mistake, (ii) explain what went wrong, (iii) write the correct expression (p. 150).",
        "diag": {
            "type": "mistake_compare",
            "title": "Spot the Error & Fix (#1–#4)",
            "items": [
                {"expr": "#1: −3p(−5p + 2q)", "wrong": "−3p + 5p − 2q = p − 2q", "right": "15p² − 6pq"},
                {"expr": "#2: 2(x−1) + 3(x+4)", "wrong": "2x − 1 + 3x + 4", "right": "5x + 10"},
                {"expr": "#3: y + 2(y + 2)", "wrong": "(y + 2)²", "right": "3y + 4"},
                {"expr": "#4: (5m + 6n)²", "wrong": "25m² + 36n²", "right": "25m² + 60mn + 36n²"},
            ],
        },
        "rows": [
            {"lbl": "#1", "lblColor": "#fbbf24", "color": "#f8fafc",
             "text": "−3p(−5p+2q): Added instead of multiplying! Fix: (−3p)(−5p) + (−3p)(2q) = 15p² − 6pq.",
             "speech": "Section 6.3, Mind the Mistake. Number 1: minus 3 p was added instead of multiplied. The correct product is 15 p squared minus 6 p q."},
            {"lbl": "#2", "lblColor": "#fbbf24", "color": "#f8fafc",
             "text": "2(x−1)+3(x+4): Forgot to multiply −1 by 2 and 4 by 3! Fix: 2x − 2 + 3x + 12 = 5x + 10.",
             "speech": "Number 2: forgot to multiply the second terms in the brackets. Expanding properly gives 2 x minus 2 plus 3 x plus 12, which is 5 x plus 10."},
            {"lbl": "#3", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "y + 2(y+2): Treated y+2 as multiplying (y+2). Fix: y + 2y + 4 = 3y + 4.",
             "speech": "Number 3: wrongly turned y plus 2 times y plus 2 into y plus 2 whole squared. Distributing 2 gives 3 y plus 4."},
            {"lbl": "#4", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(5m+6n)²: Missed the middle 2ab term! Fix: 25m² + 2(5m)(6n) + 36n² = 25m² + 60mn + 36n².",
             "speech": "Number 4: forgot the 2 a b term in a plus b whole squared! Adding 60 m n gives 25 m squared plus 60 m n plus 36 n squared."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "6.3 • #5–#8",
        "title": "6.3 Mind the Mistake, Mend the Mistake (#5 to #8)",
        "sub": "Check simplifications #5 to #8, explain any mistake, and write the correct form (p. 150).",
        "diag": {
            "type": "mistake_compare",
            "title": "Spot the Error & Fix (#5–#8)",
            "items": [
                {"expr": "#5: (−q + 2)²", "wrong": "Correct!", "right": "q² − 4q + 4 ✓"},
                {"expr": "#6: 3a(2b × 3c)", "wrong": "6ab × 9ac = 54a²bc", "right": "18abc"},
                {"expr": "#7: (1/2)(10s − 6) + 3", "wrong": "Correct!", "right": "5s − 3 + 3 = 5s ✓"},
                {"expr": "#8: 5w² + 6w", "wrong": "11w²", "right": "5w² + 6w (unlike terms!)"},
            ],
        },
        "rows": [
            {"lbl": "#5 ✓", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(−q + 2)² = q² − 4q + 4. NO MISTAKE! Both (−q)² = q² and 2(−q)(2) = −4q are right.",
             "speech": "Number 5: minus q plus 2 whole squared equals q squared minus 4 q plus 4. There is no mistake here!"},
            {"lbl": "#6", "lblColor": "#fbbf24", "color": "#f8fafc",
             "text": "3a(2b × 3c): Multiplication does NOT distribute over multiplication! Fix: 3a(6bc) = 18abc.",
             "speech": "Number 6: multiplication does not distribute over multiplication! 3 a times 2 b times 3 c is simply 18 a b c, not 54 a squared b c."},
            {"lbl": "#7 ✓", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(1/2)(10s − 6) + 3 = 5s − 3 + 3 = 5s. NO MISTAKE!",
             "speech": "Number 7: half of 10 s minus 6, plus 3, simplifies to 5 s minus 3 plus 3 equals 5 s. No mistake!"},
            {"lbl": "#8", "lblColor": "#fbbf24", "color": "#f8fafc",
             "text": "5w² + 6w ≠ 11w²: w² and w are UNLIKE terms and cannot be added! Correct: 5w² + 6w.",
             "speech": "Number 8: 5 w squared and 6 w are unlike terms, so they cannot be combined into 11 w squared."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "6.3 • #9–#12",
        "title": "6.3 Mind the Mistake, Mend the Mistake (#9 to #12)",
        "sub": "Check simplifications #9 to #12, explain any mistake, and write the correct form (p. 150).",
        "diag": {
            "type": "mistake_compare",
            "title": "Spot the Error & Fix (#9–#12)",
            "items": [
                {"expr": "#9: 2a³+3a³+6a²b+6ab²", "wrong": "5a³ + 12a²b²", "right": "5a³ + 6a²b + 6ab²"},
                {"expr": "#10: (x+2)(x+5)", "wrong": "Correct!", "right": "x² + 7x + 10 ✓"},
                {"expr": "#11: (a+2)(b+4)", "wrong": "ab + 8", "right": "ab + 4a + 2b + 8"},
                {"expr": "#12: ab² + a²b + a²b²", "wrong": "Correct!", "right": "ab(a + b + ab) ✓"},
            ],
        },
        "rows": [
            {"lbl": "#9", "lblColor": "#fbbf24", "color": "#f8fafc",
             "text": "6a²b and 6ab² are UNLIKE terms! Fix: 5a³ + 6a²b + 6ab².",
             "speech": "Number 9: 6 a squared b and 6 a b squared are unlike terms, so they cannot be added to 12 a squared b squared."},
            {"lbl": "#10 ✓", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(x+2)(x+5) = x² + 2x + 5x + 10 = x² + 7x + 10. NO MISTAKE!",
             "speech": "Number 10: x plus 2 times x plus 5 equals x squared plus 7 x plus 10. Correct!"},
            {"lbl": "#11", "lblColor": "#fbbf24", "color": "#f8fafc",
             "text": "(a+2)(b+4): Multiplied only first and last terms! Fix: ab + 4a + 2b + 8.",
             "speech": "Number 11: missed the cross terms! Expanding completely gives a b plus 4 a plus 2 b plus 8."},
            {"lbl": "#12 ✓", "lblColor": "#34d399", "color": "#4ade80",
             "text": "ab² + a²b + a²b² = ab(b + a + ab) = ab(a + b + ab). NO MISTAKE!",
             "speech": "Number 12: factoring out a b gives a b times a plus b plus a b. Completely correct!"},
        ],
    },
    {
        "mode": "CONCEPT",
        "sec": "6.4 PATTERNS",
        "title": "6.4 All Ways Lead to the Bay — Circle & Tile Patterns",
        "sub": "Circle pattern (k² + 2k) via 4 methods + Step 10, Step 15 + Border Tile pattern (pp. 150–153).",
        "diag": {
            "type": "pattern_tiles",
            "kind": "k2_2k",
            "title": "Circle Pattern: k² (Blue) + 2k (Gold)",
            "steps": [1, 2, 3, 4],
            "note": "Step 4 = 24 | Step 10 = 120 | Step 15 = 255",
        },
        "rows": [
            {"lbl": "CIRCLES", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "4 Methods: (k+1)²−1, k²+2k, k(k+1)+k, and k(k+2). ALL simplify to k² + 2k!",
             "speech": "Section 6.4: All Ways Lead to the Bay. Four students count the circle pattern differently: k plus 1 squared minus 1, k squared plus 2 k, k times k plus 1 plus k, and k times k plus 2. All four simplify to k squared plus 2 k!"},
            {"lbl": "STEPS", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Step 4: 4²+2(4) = 24. Step 10: 10²+2(10) = 120. Step 15: 15²+2(15) = 255.",
             "speech": "So Step 4 has 24 circles, Step 10 has 120 circles, and Step 15 has 255 circles."},
            {"lbl": "TILES p.152", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Square border tiles: Step 1=8, Step 2=12, Step 3=16, Step 4=20, Step 10=44. Formula: (n+2)² − n² = 4n + 4.",
             "speech": "For the square tile border on page 152: Step 1 has 8 tiles, Step 2 has 12, Step 3 has 16, Step 4 has 20, and Step 10 has 44. Algebraically, n plus 2 whole squared minus n squared simplifies to 4 n plus 4."},
        ],
    },
    {
        "mode": "CONCEPT",
        "sec": "6.4 AREAS",
        "title": "6.4 Geometric Area Equivalence (Tadang/Yusuf, Fig. 1, L-Region)",
        "sub": "Interior shaded square, Slanting-lines Fig. 1 (x=8, y=3), and Dashed L-region (p=6, r=3.5, s=9) (pp. 153–154).",
        "diag": {
            "type": "l_region",
            "variant": "fig1",
            "title": "3D Shaded Area: Fig. 1 & L-Region",
        },
        "rows": [
            {"lbl": "TADANG/YUSUF", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(m + n)² − 4mn = m² + 2mn + n² − 4mn = m² − 2mn + n² = (n − m)². Both methods match!",
             "speech": "On page 153, Tadang gets m plus n whole squared minus 4 m n, while Yusuf gets n minus m whole squared. Expanding proves they are identical!"},
            {"lbl": "FIG. 1", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Anusha: x²−xy. Vaishnavi: x(x+2y)−3xy = x²−xy. Aditya: 2x(x−y)/2 = x²−xy. At x=8, y=3: 8² − 8(3) = 40 sq. units.",
             "speech": "In Figure 1, Anusha, Vaishnavi, and Aditya all simplify to x squared minus x y. Substituting x equals 8 and y equals 3 gives 40 square units."},
            {"lbl": "DASHED L", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Dashed area = (p − r)(s − r) = ps − pr − sr + r². At p=6, r=3.5, s=9: (2.5)(5.5) = 13.75 sq. units.",
             "speech": "For the dashed region on page 154, subtracting the pink L-shape leaves p minus r times s minus r, which equals p s minus p r minus s r plus r squared, or 13.75 square units."},
        ],
    },
]

# =========================================================================
# PART 5: Figure it Out Set 3 (pp. 154-156) Q1-Q11 (1 Q per Slide!) + Summary
# =========================================================================
PART5_TITLE = "FIGURE IT OUT SET 3 (PP. 154–156), SUMMARY & COIN CONJOIN"
PART5_SLIDES = [
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q1",
        "title": "Figure it Out (p. 154) — Q1 (i)–(iv): Products Using Identities",
        "sub": "Compute: (i) 46² (1A), (ii) 397×403 (1C), (iii) 91² (1B), (iv) 43×45 (1C).",
        "diag": {
            "type": "area3d",
            "title": "3D Split: 46² = (40 + 6)²",
            "cols": ["40", "6"],
            "rows": ["40", "6"],
            "blocks": [
                {"label": "1600", "sub": "40²"},
                {"label": "240", "sub": "40×6"},
                {"label": "240", "sub": "6×40"},
                {"label": "36", "sub": "6²"},
            ],
            "eq": "46² = 1600 + 480 + 36 = 2116",
        },
        "rows": [
            {"lbl": "(i) 46²", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(40 + 6)² = 40² + 2(40)(6) + 6² = 1600 + 480 + 36 = 2116.",
             "speech": "Figure it Out Set 3, Question 1. Part 1: 46 squared using Identity 1 A is 40 plus 6 squared equals 2116."},
            {"lbl": "(ii)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "397 × 403 = (400 − 3)(400 + 3) = 400² − 3² = 160000 − 9 = 159991.",
             "speech": "Part 2: 397 times 403 is 400 minus 3 times 400 plus 3, which equals 160000 minus 9, or 159991."},
            {"lbl": "(iii) 91²", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "91² = (100 − 9)² = 100² − 2(100)(9) + 9² = 10000 − 1800 + 81 = 8281.",
             "speech": "Part 3: 91 squared is 100 minus 9 squared, giving 8281."},
            {"lbl": "(iv)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "43 × 45 = (44 − 1)(44 + 1) = 44² − 1² = 1936 − 1 = 1935.",
             "speech": "Part 4: 43 times 45 is 44 minus 1 times 44 plus 1, which is 1936 minus 1 equals 1935."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q2",
        "title": "Figure it Out (p. 154) — Q2 (i)–(vi): Algebraic Products",
        "sub": "Find: (p−1)(p+11), (3a−9b)(3a+9b), −(2y+5)(3y+4), (6x+5y)², (2x−1/2)², 7p×3r×(p+2).",
        "diag": {
            "type": "area3d",
            "title": "3D Square: (6x + 5y)²",
            "cols": ["6x", "5y"],
            "rows": ["6x", "5y"],
            "blocks": [
                {"label": "36x²"},
                {"label": "30xy"},
                {"label": "30xy"},
                {"label": "25y²"},
            ],
            "eq": "(6x + 5y)² = 36x² + 60xy + 25y²",
        },
        "rows": [
            {"lbl": "(i)-(ii)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "(i) (p−1)(p+11) = p² + 11p − p − 11 = p² + 10p − 11.  (ii) (3a−9b)(3a+9b) = (3a)² − (9b)² = 9a² − 81b².",
             "speech": "Question 2, parts 1 and 2: p minus 1 times p plus 11 gives p squared plus 10 p minus 11. And 3 a minus 9 b times 3 a plus 9 b gives 9 a squared minus 81 b squared."},
            {"lbl": "(iii)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "−(2y+5)(3y+4) = −(6y² + 8y + 15y + 20) = −6y² − 23y − 20.",
             "speech": "Part 3: minus 2 y plus 5 times 3 y plus 4 simplifies to minus 6 y squared minus 23 y minus 20."},
            {"lbl": "(iv)-(v)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "(iv) (6x+5y)² = 36x² + 60xy + 25y².  (v) (2x − 1/2)² = 4x² − 2(2x)(1/2) + 1/4 = 4x² − 2x + 1/4.",
             "speech": "Part 4 gives 36 x squared plus 60 x y plus 25 y squared. Part 5 gives 4 x squared minus 2 x plus 1 fourth."},
            {"lbl": "(vi)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(7p) × (3r) × (p + 2) = 21pr(p + 2) = 21p²r + 42pr.",
             "speech": "Part 6: 7 p times 3 r times p plus 2 equals 21 p squared r plus 42 p r."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q3",
        "title": "Figure it Out (p. 155) — Q3: Identify Algebraic Expressions",
        "sub": "(i) Two more than a square number.  (ii) Sum of squares of two consecutive numbers.",
        "diag": {
            "type": "pattern_tiles",
            "kind": "q11a",
            "title": "Visualizing s² + 2 and m² + (m + 1)²",
            "steps": [1, 2, 3],
            "note": "Square s² plus 2 extra units; two consecutive squares",
        },
        "rows": [
            {"lbl": "PART (i)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "A square number is s². 'Two more than' means add 2 → s² + 2.",
             "speech": "Question 3, page 155. Part 1: two more than a square number s squared is s squared plus 2."},
            {"lbl": "PART (ii)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Let consecutive numbers be m and m + 1 (or m − 1 and m). Sum of their squares = m² + (m + 1)² AND m² + (m − 1)²!",
             "speech": "Part 2: the sum of the squares of two consecutive numbers is m squared plus m plus 1 whole squared, and also m squared plus m minus 1 whole squared."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "(i) s² + 2.  (ii) Both m² + (m + 1)² and m² + (m − 1)² are valid expressions!",
             "speech": "Both expressions represent two consecutive integers squared and added!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q4",
        "title": "Figure it Out (p. 155) — Q4: 2 × 2 Calendar Diagonal Products",
        "sub": "Find products along each diagonal of any 2 × 2 calendar square. Why is the difference always 7?",
        "diag": {
            "type": "calendar2x2",
            "title": "February Calendar 2 × 2 Diagonal Proof",
        },
        "rows": [
            {"lbl": "OBSERVE", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "In 4, 5, 11, 12: 5×11 − 4×12 = 55 − 48 = 7. In 3, 4, 10, 11: 4×10 − 3×11 = 40 − 33 = 7.",
             "speech": "Question 4, page 155. In the calendar's 2 by 2 box, 5 times 11 minus 4 times 12 equals 7. For 3, 4, 10, 11, 40 minus 33 is also 7!"},
            {"lbl": "ALGEBRA", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Label box: a, a+1 (top) and a+7, a+8 (bottom). Diagonal 1: (a+1)(a+7) = a² + 8a + 7. Diagonal 2: a(a+8) = a² + 8a.",
             "speech": "Labeling the top-left number as a, the diagonal products are a plus 1 times a plus 7 equals a squared plus 8 a plus 7, and a times a plus 8 equals a squared plus 8 a."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Difference = (a² + 8a + 7) − (a² + 8a) = 7! Always 7 for EVERY 2 × 2 calendar square.",
             "speech": "Subtracting them cancels a squared plus 8 a, leaving a constant difference of 7 every single time!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q5",
        "title": "Figure it Out (p. 155) — Q5 (i)–(iv): Verify True or False",
        "sub": "Verify which statements are true using algebraic expansion.",
        "diag": {
            "type": "balance_scale",
            "title": "Testing (i)–(iv) by Full Expansion",
            "left": "(2n)² = 4n²",
            "right": "(2n+1)² = 4n(n+1)+1",
            "tilt": 0.0,
            "note": "n(n+1) is always even ⇒ 4n(n+1) = 8k!",
        },
        "rows": [
            {"lbl": "(i) FALSE", "lblColor": "#f43f5e", "color": "#f8fafc",
             "text": "(k+1)(k+2) − (k+3) = k² + 3k + 2 − k − 3 = k² + 2k − 1 (not always 2; at k=1 it is 2, at k=2 it is 7).",
             "speech": "Question 5, page 155. Statement 1 simplifies to k squared plus 2 k minus 1, which is not always 2. So False."},
            {"lbl": "(ii) FALSE", "lblColor": "#f43f5e", "color": "#f8fafc",
             "text": "(2q+1)(2q−3) = 4q² − 4q − 3 = 4(q² − q) − 3 (leaves remainder 1 mod 4, never a multiple of 4!).",
             "speech": "Statement 2 expands to 4 q squared minus 4 q minus 3, which is never a multiple of 4. So False."},
            {"lbl": "(iii) TRUE", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Even: (2n)² = 4n² (multiple of 4). Odd: (2n+1)² = 4n(n+1) + 1 = 8k + 1 (since n(n+1) is even!).",
             "speech": "Statement 3 is True! Squares of even numbers are 4 n squared, and squares of odd numbers are 4 n times n plus 1 plus 1, which is 1 more than a multiple of 8."},
            {"lbl": "(iv) FALSE", "lblColor": "#f43f5e", "color": "#f8fafc",
             "text": "(6n+2)² − (4n+3)² = (36n²+24n+4) − (16n²+24n+9) = 20n² − 5. Not 5 less than a square (at n=1, 20 is not a square).",
             "speech": "Statement 4 simplifies to 20 n squared minus 5. Since 20 n squared is not a square number, Statement 4 is False."},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q6",
        "title": "Figure it Out (p. 155) — Q6: Remainders Modulo 7",
        "sub": "A number leaves remainder 3 when divided by 7, another leaves remainder 5. Find remainders of sum, difference, product.",
        "diag": {
            "type": "area3d",
            "title": "3D Product: (7a + 3)(7b + 5)",
            "cols": ["7b", "+5"],
            "rows": ["7a", "+3"],
            "blocks": [
                {"label": "49ab", "sub": "÷7 rem 0"},
                {"label": "35a", "sub": "÷7 rem 0"},
                {"label": "21b", "sub": "÷7 rem 0"},
                {"label": "15", "sub": "÷7 rem 1!"},
            ],
            "eq": "Sum rem = 1 | Diff rem = 2 (or 5) | Prod rem = 1",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Let the two numbers be n₁ = 7a + 3 and n₂ = 7b + 5.",
             "speech": "Question 6, page 155. Let the first number be 7 a plus 3 and the second be 7 b plus 5."},
            {"lbl": "SUM", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Sum = (7a+3) + (7b+5) = 7(a+b) + 8 = 7(a+b+1) + 1 → Remainder = 1.",
             "speech": "Their sum is 7 times a plus b plus 8, which leaves remainder 1 when divided by 7."},
            {"lbl": "DIFFERENCE", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Difference: n₂ − n₁ = 7(b−a) + 2 → Remainder = 2 (or n₁ − n₂ = 7(a−b−1) + 5 → rem 5).",
             "speech": "Their difference 7 b plus 5 minus 7 a minus 3 leaves remainder 2, or 5 in the reverse order."},
            {"lbl": "PRODUCT", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Product = (7a+3)(7b+5) = 7(7ab + 5a + 3b + 2) + 1 → Remainder = 1.",
             "speech": "Their product expands to a multiple of 7 plus 15, which is 7 times 2 plus 1, leaving remainder 1!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q7",
        "title": "Figure it Out (pp. 155–156) — Q7: Three Consecutive Numbers",
        "sub": "Square the middle of three consecutive numbers and subtract the product of the other two.",
        "diag": {
            "type": "diff3d",
            "variant": "move_strip",
            "title": "n² − (n − 1)(n + 1) = 1 Always!",
            "topLbl": "n²",
            "moveLbl": "n² − 1",
            "eq": "Difference is always exactly 1!",
        },
        "rows": [
            {"lbl": "TEST", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Try (4, 5, 6): 5² − 4×6 = 25 − 24 = 1. Try (9, 10, 11): 10² − 9×11 = 100 − 99 = 1.",
             "speech": "Question 7, page 155. Try 4, 5, 6: 5 squared minus 4 times 6 is 25 minus 24 equals 1. Try 9, 10, 11: 100 minus 99 is also 1!"},
            {"lbl": "PROOF", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Let the 3 consecutive numbers be (n − 1), n, (n + 1). Equation: n² − (n − 1)(n + 1).",
             "speech": "Let the three consecutive numbers be n minus 1, n, and n plus 1."},
            {"lbl": "ANSWER", "lblColor": "#34d399", "color": "#4ade80",
             "text": "By Identity 1C: (n−1)(n+1) = n² − 1. So n² − (n² − 1) = 1! True identity for all n.",
             "speech": "By Identity 1 C, n minus 1 times n plus 1 equals n squared minus 1. Subtracting from n squared always gives 1!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q8",
        "title": "Figure it Out (p. 156) — Q8: Sum × Half the Sum",
        "sub": "Add any two numbers. Multiply this by half of the sum. Prove it equals half of the square of the sum.",
        "diag": {
            "type": "area3d",
            "title": "3D Area: (a + b) × ½(a + b)",
            "cols": ["½a", "½b"],
            "rows": ["a", "b"],
            "blocks": [
                {"label": "½a²"},
                {"label": "½ab"},
                {"label": "½ab"},
                {"label": "½b²"},
            ],
            "eq": "Total = ½(a² + 2ab + b²) = ½(a + b)²",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Let the two numbers be a and b. Sum = (a + b). Half of the sum = (1/2)(a + b).",
             "speech": "Question 8, page 156. Let the two numbers be a and b. Their sum is a plus b, and half the sum is one half of a plus b."},
            {"lbl": "STEPS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Product = (a + b) × (1/2)(a + b) = (1/2)(a + b)(a + b) = (1/2)(a + b)².",
             "speech": "Multiplying a plus b by one half of a plus b gives one half of a plus b whole squared."},
            {"lbl": "PROOF", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Expanding: (1/2)(a² + 2ab + b²) = (1/2)a² + ab + (1/2)b² — which is half of the square of the sum!",
             "speech": "This directly equals half of the square of the sum of the two numbers, as shown in the 3D blocks!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q9",
        "title": "Figure it Out (p. 156) — Q9: Compare Products Without Computing",
        "sub": "Which is larger? (i) 14 × 26 or 16 × 24   (ii) 25 × 75 or 26 × 74",
        "diag": {
            "type": "balance_scale",
            "title": "Comparing Without Full Multiplication",
            "left": "14 × 26 = 20² − 6²",
            "right": "16 × 24 = 20² − 4²",
            "tilt": 0.14,
            "note": "16×24 > 14×26 by 20  |  26×74 > 25×75 by 49",
        },
        "rows": [
            {"lbl": "PART (i)", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "14×26 = (20−6)(20+6) = 20² − 36.  16×24 = (20−4)(20+4) = 20² − 16. Since 16 < 36, 16×24 > 14×26 (by 20)!",
             "speech": "Question 9, page 156. Part 1: 14 times 26 is 20 squared minus 36, while 16 times 24 is 20 squared minus 16. Since subtracting 16 leaves more, 16 times 24 is larger by 20!"},
            {"lbl": "PART (ii)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "25×75 = (50−25)(50+25) = 50² − 625.  26×74 = (50−24)(50+24) = 50² − 576. Since 576 < 625, 26×74 > 25×75 (by 49)!",
             "speech": "Part 2: 25 times 75 is 50 squared minus 625, while 26 times 74 is 50 squared minus 576. So 26 times 74 is larger by 49!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q10",
        "title": "Figure it Out (p. 156) — Q10: Tiny Park in Dhauli (Tiled Area)",
        "sub": "Two square green plots (g² sq. ft. each) surrounded by a w ft. wide walking path. Find tiled area.",
        "diag": {
            "type": "park_plan",
            "title": "3D Dhauli Tiny Park Plan",
        },
        "rows": [
            {"lbl": "GIVEN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "Each green plot has side g (area g²). Total green area = 2g². Walking path width = w ft all around & between.",
             "speech": "Question 10, page 156. In the Dhauli tiny park, there are two green square plots of side g, so total green area is 2 g squared."},
            {"lbl": "DIMENSIONS", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Outer length = w + g + 2w + g + w = 2g + 4w ft. Outer breadth = w + g + w = g + 2w ft.",
             "speech": "Including the w-foot walking paths, the outer park length is 2 g plus 4 w feet, and the breadth is g plus 2 w feet."},
            {"lbl": "TILED AREA", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Area = (2g+4w)(g+2w) − 2g² = (2g² + 8wg + 8w²) − 2g² = 8w² + 8wg = 8w(w + g) sq. ft.",
             "speech": "Multiplying length by breadth gives 2 g squared plus 8 w g plus 8 w squared. Subtracting 2 g squared leaves 8 w times w plus g square feet to be tiled!"},
        ],
    },
    {
        "mode": "EXERCISE",
        "sec": "SET 3 • Q11",
        "title": "Figure it Out (p. 156) — Q11 (a) & (b): Visual Tile Patterns",
        "sub": "For each pattern: (i) Draw Step 4, (ii) Find Step 10 units, (iii) Write Step y expression.",
        "diag": {
            "type": "pattern_tiles",
            "kind": "q11b",
            "title": "Pattern (b): (y + 1)² + y Tiles",
            "steps": [1, 2, 3, 4],
            "note": "(a) Step y = (y+2)²  |  (b) Step y = (y+1)² + y",
        },
        "rows": [
            {"lbl": "PATTERN (a)", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "Step 1=9 (3²), Step 2=16 (4²), Step 3=25 (5²). Step 4 = 6² = 36 tiles. Step 10 = 12² = 144. Step y = (y + 2)².",
             "speech": "Question 11, page 156. Pattern a has 9, 16, and 25 units. So Step 4 has 6 squared equals 36 units, Step 10 has 12 squared equals 144, and Step y has y plus 2 whole squared!"},
            {"lbl": "PATTERN (b)", "lblColor": "#34d399", "color": "#4ade80",
             "text": "Step 1=2²+1=5, Step 2=3²+2=11, Step 3=4²+3=19. Step 4 = 5²+4 = 29. Step 10 = 11²+10 = 131. Step y = (y + 1)² + y.",
             "speech": "Pattern b has 5, 11, and 19 units. Step 4 has 5 squared plus 4 equals 29 units, Step 10 has 11 squared plus 10 equals 131, and Step y is y plus 1 whole squared plus y!"},
        ],
    },
    {
        "mode": "SUMMARY",
        "sec": "SUMMARY & PUZZLE",
        "title": "Chapter 6 Summary & Puzzle Time: Coin Conjoin (p. 158)",
        "sub": "Flip a triangle of 3, 6, 10, 15 coins upside down in minimum moves + Chapter 6 recap.",
        "diag": {
            "type": "coin_pyramid",
            "title": "3D Coin Conjoin: 10 Coins Flipped in 3 Moves!",
        },
        "rows": [
            {"lbl": "SUMMARY", "lblColor": "#fbbf24", "color": "#fde047",
             "text": "General: (a+b)(c+d) = ac+ad+bc+bd. Identities: (a+b)² = a²+2ab+b²; (a−b)² = a²−2ab+b²; (a+b)(a−b) = a²−b².",
             "speech": "Let us summarize Chapter 6! We mastered the general distributive product and the three special identities for squares and differences of squares."},
            {"lbl": "COIN CONJOIN", "lblColor": "#38bdf8", "color": "#f8fafc",
             "text": "3 coins → 1 move; 6 coins → 2 moves; 10 coins → 3 moves (move top + 2 bottom corners!); 15 coins → 5 moves.",
             "speech": "In Puzzle Time: Coin Conjoin, a 3-coin triangle flips in 1 move, 6 coins in 2 moves, 10 coins in 3 moves, and 15 coins in 5 moves!"},
            {"lbl": "FORMULA", "lblColor": "#34d399", "color": "#4ade80",
             "text": "General Rule for n coins: Minimum moves = ⌊n / 3⌋ (floor of n divided by 3)! Ex: ⌊10/3⌋ = 3, ⌊15/3⌋ = 5.",
             "speech": "The general formula for minimum moves to invert any triangular number of n coins is the floor of n divided by 3!"},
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
    out_dir = Path(f"videos/maths8_ch6_part{part_num}_16x9")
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

        # Hold end of slide briefly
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
    print(f"Built Part {part_num}: {len(slides)} slides, {t:.1f}s -> {out_dir}")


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
