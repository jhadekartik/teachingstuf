# -*- coding: utf-8 -*-
"""
Class 8 Maths (Part-II) • Chapter 2: The Baudhāyana-Pythagoras Theorem
Parts 4 & 5 Slide Definitions (Sec 2.5 - 2.7, Set 3, Set 4, Summary, Puzzle)
"""

PART_4_SLIDES = [
    {
        "mode": "CONCEPT",
        "section": "Sec 2.5 • Śulba-Sūtra 1.13",
        "title": "1. Integer Right Triangles & Math Talk (Triples ≤ 20)",
        "subtitle": "Baudhāyana Śulba-Sūtra 1.13: Finding right triangles where ALL 3 sides are whole numbers!",
        "diag": {"type": "triples_tower_3d", "items": [{"a": 3, "b": 4, "c": 5}, {"a": 5, "b": 12, "c": 13}, {"a": 8, "b": 15, "c": 17}, {"a": 12, "b": 16, "c": 20}]},
        "rows": [
            {
                "label": "IDEA",
                "text": "Most right triangles have √ hypotenuses (like √2). When all 3 sides are integers, we call it a Baudhāyana Triple!",
                "speech": "Most right triangles have square-root sides, like root 2. But special ones have all three sides as whole numbers — called Baudhāyana or Pythagorean triples!",
            },
            {
                "label": "VERSE 1.13 LIST",
                "text": "Baudhāyana (1.13) listed (3,4,5), (5,12,13), (8,15,17), (12,35,37), (15,36,39) for sacred rope-stretching!",
                "speech": "In Verse 1.13, Baudhāyana listed triples like 3-4-5, 5-12-13, 8-15-17, and 12-35-37 so builders could lay out exact 90 degree corners using knotted ropes!",
            },
            {
                "label": "MATH TALK (≤ 20)",
                "text": "All triples with all sides ≤ 20: (3,4,5), (6,8,10), (9,12,15), (12,16,20), (5,12,13), (8,15,17).",
                "speech": "For Math Talk: what are ALL integer triples with sides up to 20? There are 6 of them: 3-4-5, 6-8-10, 9-12-15, 12-16-20, 5-12-13, and 8-15-17!",
            },
            {
                "label": "CHECK ONE",
                "text": "Check (8, 15, 17): 8² + 15² = 64 + 225 = 289 = 17². Exact match!",
                "speech": "Let us verify 8-15-17: 64 plus 225 equals 289, which is 17 squared!",
            },
            {
                "label": "EXAM TIP",
                "text": "Memorise the top 3 primitive triples: (3,4,5), (5,12,13), and (8,15,17) — they appear in 90% of exams!",
                "speech": "Exam tip: memorise 3-4-5, 5-12-13, and 8-15-17. They show up constantly in school and competitive exams!",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.5 • Scaling & Primitives",
        "title": "2. Scaling (ka, kb, kc) & Primitive Triples",
        "subtitle": "Multiplying or dividing a triple by a factor f: Primitive vs Non-Primitive triples.",
        "diag": {"type": "area_4x_3d", "side": 3},
        "rows": [
            {
                "label": "SCALING PROOF",
                "text": "If a² + b² = c², multiply by k²: (ka)² + (kb)² = k²(a² + b²) = k²c² = (kc)²!",
                "speech": "Watch what happens if you scale a triple by any number k: k a squared plus k b squared equals k squared times a squared plus b squared, which equals k c squared!",
            },
            {
                "label": "INFINITE TRIPLES",
                "text": "From (3, 4, 5), scaling by k = 2, 3, 4... gives (6, 8, 10), (9, 12, 15), (12, 16, 20) — infinitely many!",
                "speech": "That means from just 3-4-5, multiplying by 2, 3, 4 gives 6-8-10, 9-12-15, 12-16-20, and infinitely many more!",
            },
            {
                "label": "PRIMITIVE TRIPLE",
                "text": "A triple (a, b, c) is PRIMITIVE if a, b, c share NO common factor > 1 (HCF = 1), like (5, 12, 13).",
                "speech": "A triple is called PRIMITIVE if its three numbers share no common factor greater than 1 — like 5, 12, 13.",
            },
            {
                "label": "DIVIDING BY f",
                "text": "Conversely, if f divides a, b, c, then (a/f, b/f, c/f) is also a triple! E.g. (15,36,39) ÷ 3 = (5,12,13).",
                "speech": "Inversely, if a factor f divides all three sides, dividing by f reduces it back to a smaller triple — e.g. 15-36-39 divided by 3 gives 5-12-13!",
            },
            {
                "label": "EXAM TIP",
                "text": "To check if a big triangle like (27, 36, 45) is right-angled, divide by HCF 9 -> (3, 4, 5) -> YES!",
                "speech": "Exam tip: to check big numbers quickly, divide out their common factor! 27, 36, 45 divided by 9 is 3, 4, 5 — instant right triangle!",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.5 • Odd-Number Formula",
        "title": "3. Odd-Number Triple Generator: (n−1)² + (2n−1) = n²",
        "subtitle": "How adding an odd square to the previous square creates infinite primitive triples (9 & 25)!",
        "diag": {"type": "diag_square_3d"},
        "rows": [
            {
                "label": "IDEA",
                "text": "To go from an (n−1)×(n−1) square to an n×n square, we add a border of (2n − 1) unit tiles!",
                "speech": "Here is an awesome trick from page 49! To grow an n-minus-1 square into an n-by-n square, you add an L-shaped border of 2n minus 1 odd tiles!",
            },
            {
                "label": "THE ALGEBRA",
                "text": "(n − 1)² + (2n − 1) = n². Whenever (2n − 1) itself is an ODD SQUARE k², we get a triple!",
                "speech": "Whenever that odd border 2n minus 1 is itself a perfect square k squared, we get k squared plus n-minus-1 squared equals n squared!",
            },
            {
                "label": "EXAMPLE 1 (9 = 3²)",
                "text": "Set 2n − 1 = 9 -> 2n = 10 -> n = 5, n − 1 = 4. Triple: 3² + 4² = 5² -> (3, 4, 5)!",
                "speech": "Try the odd square 9, which is 3 squared! Set 2n minus 1 equals 9, so n equals 5 and n minus 1 equals 4. That gives 3, 4, 5!",
            },
            {
                "label": "EXAMPLE 2 (25 = 5²)",
                "text": "Set 2n − 1 = 25 -> 2n = 26 -> n = 13, n − 1 = 12. Triple: 5² + 12² = 13² -> (5, 12, 13)!",
                "speech": "Try the next odd square 25, which is 5 squared! 2n minus 1 equals 25 gives n equals 13 and n minus 1 equals 12. That gives 5, 12, 13!",
            },
            {
                "label": "EXAM TIP",
                "text": "Shortcut for any odd a ≥ 3:  b = (a² − 1)/2  and  c = (a² + 1)/2!",
                "speech": "Exam shortcut: for any odd leg a, the other leg is a squared minus 1 over 2, and hypotenuse is a squared plus 1 over 2!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 3 Q1",
        "title": "4. Set 3 Q1: 5 More Triples from Odd Squares (49..225)",
        "subtitle": "Question: Use the odd-square method to generate 5 more triples using 49, 81, 121, 169, 225.",
        "diag": {"type": "multi_triangles_3d", "items": [{"a": 7, "b": 24, "c": 25}, {"a": 9, "b": 40, "c": 41}, {"a": 11, "b": 60, "c": 61}, {"a": 13, "b": 84, "c": 85}, {"a": 15, "b": 112, "c": 113}]},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Next 5 odd squares: 7² = 49, 9² = 81, 11² = 121, 13² = 169, 15² = 225.",
                "speech": "Figure it Out Set 3, Question 1: let us generate 5 more triples using the next five odd squares: 49, 81, 121, 169, and 225!",
            },
            {
                "label": "FORMULA",
                "text": "Set 2n − 1 = a²  ==>  n = (a² + 1)/2  and  b = n − 1 = (a² − 1)/2.",
                "speech": "Using 2n minus 1 equals a squared, we get hypotenuse n equals a squared plus 1 over 2, and leg b equals n minus 1.",
            },
            {
                "label": "TRIPLE 1 & 2",
                "text": "a = 7 (49): b = 24, c = 25 -> (7, 24, 25).   a = 9 (81): b = 40, c = 41 -> (9, 40, 41).",
                "speech": "For 7 squared equals 49: b is 24 and c is 25, giving 7-24-25. For 9 squared equals 81: b is 40 and c is 41, giving 9-40-41.",
            },
            {
                "label": "TRIPLE 3 & 4",
                "text": "a = 11 (121): b = 60, c = 61 -> (11, 60, 61).   a = 13 (169): b = 84, c = 85 -> (13, 84, 85).",
                "speech": "For 11 squared equals 121: 11-60-61. For 13 squared equals 169: 13-84-85.",
            },
            {
                "label": "TRIPLE 5",
                "text": "a = 15 (225): b = (225−1)/2 = 112, c = 113 -> (15, 112, 113).",
                "speech": "And for 15 squared equals 225: 225 minus 1 over 2 is 112, and c is 113, giving 15-112-113!",
            },
            {
                "label": "ANSWER",
                "text": "(7,24,25), (9,40,41), (11,60,61), (13,84,85), (15,112,113) — all verified!",
                "speech": "Final answer: those are 5 brand-new integer right triangles, all generated in seconds!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 3 Q2 & Q3",
        "title": "5. Set 3 Q2 & Q3 (Math Talk): Primitives & Missed Triples",
        "subtitle": "Q2: Does the odd-square method ever yield non-primitive triples? Q3: Which primitive triples does it miss?",
        "diag": {"type": "euclid_balance_3d", "mode": "fraction"},
        "rows": [
            {
                "label": "Q2: GIVEN",
                "text": "The odd-square formula always generates triples of the form (a, n−1, n) where c − b = 1.",
                "speech": "Set 3, Question 2: can the odd-square method EVER produce a non-primitive triple? Let us check!",
            },
            {
                "label": "Q2: PROOF",
                "text": "Since (n − 1) and n are CONSECUTIVE integers, their HCF is ALWAYS 1! No factor > 1 divides both.",
                "speech": "Look at the two largest sides: n minus 1 and n are consecutive integers! Consecutive integers never share any common factor greater than 1!",
            },
            {
                "label": "Q2: ANSWER",
                "text": "NO! Every single triple from this method is GUARANTEED to be PRIMITIVE.",
                "speech": "Therefore, the answer to Q2 is NO — every triple from this method is 100 percent guaranteed to be primitive!",
            },
            {
                "label": "Q3: MISSED TRIPLES",
                "text": "Because c − b = 1 always holds here, it MISSES primitive triples where c − b > 1!",
                "speech": "Now Question 3 Math Talk: does this method find ALL primitive triples? No! Because here c minus b is always 1, it misses triples where c minus b is greater than 1!",
            },
            {
                "label": "Q3: EXAMPLES",
                "text": "Missed primitives: (8, 15, 17) [diff 2], (20, 21, 29) [diff 8], (12, 35, 37) [diff 2].",
                "speech": "For example, 8-15-17 has difference 2, 20-21-29 has difference 8, and 12-35-37 has difference 2 — none of these come from the odd-square rule!",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.6 • Open Problem",
        "title": "6. Fermat's Last Theorem: xⁿ + yⁿ = zⁿ (n > 2)",
        "subtitle": "From a 1637 margin note to Andrew Wiles's 1994 breakthrough — why cubes never add up!",
        "diag": {"type": "fermat_cubes_3d"},
        "rows": [
            {
                "label": "IDEA",
                "text": "Squares have infinite integer solutions: a² + b² = c² (like 3² + 4² = 5²). What about CUBES?",
                "speech": "Section 2.6 brings us to one of the most famous mysteries in mathematics! Squares have infinite triples like 3 squared plus 4 squared equals 5 squared. What about cubes: x cubed plus y cubed equals z cubed?",
            },
            {
                "label": "FERMAT'S CLAIM (1637)",
                "text": "Pierre de Fermat wrote: xⁿ + yⁿ = zⁿ has NO positive integer solutions for ANY n ≥ 3!",
                "speech": "In 1637, Pierre de Fermat scribbled in his book margin that x to the n plus y to the n equals z to the n has NO positive whole-number solutions for any power n greater than 2!",
            },
            {
                "label": "THE MARGIN NOTE",
                "text": "Fermat famously added: 'I have a truly marvellous proof, which this margin is too narrow to contain.'",
                "speech": "He teased the world by writing: I have a truly marvellous proof, which this margin is too narrow to contain — and died without writing it down!",
            },
            {
                "label": "ANDREW WILES (1994)",
                "text": "Inspired at age 10 in 1963, Andrew Wiles worked in secret for 7 years and proved it in 1994!",
                "speech": "For 357 years nobody could prove it, until Andrew Wiles — who dreamed about it at age 10 in 1963 — finally proved Fermat's Last Theorem in 1994!",
            },
            {
                "label": "EXAM TIP",
                "text": "n = 2 -> infinite integer triples. n ≥ 3 -> ZERO positive integer solutions (Fermat's Last Theorem).",
                "speech": "Remember: n equals 2 gives infinite triples, while n greater than 2 has zero positive integer solutions!",
            },
        ],
    },
]

PART_5_SLIDES = [
    {
        "mode": "EXAMPLE",
        "section": "Sec 2.7 • Līlāvatī Lotus",
        "title": "1. Bhāskarāchārya's Līlāvatī Lotus Problem (c. 1150 CE)",
        "subtitle": "Lotus stands 1 cubit above water; blown sideways 3 cubits, it touches water. Find lake depth!",
        "diag": {"type": "lotus_lake"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Lotus tip is 1 cubit above water. Wind blows it 3 cubits sideways until the flower touches water.",
                "speech": "Section 2.7 opens with Bhāskarāchārya's poetic Līlāvatī problem! A lotus rises 1 cubit above a lake. A gentle breeze tilts it 3 cubits sideways until it kisses the water.",
            },
            {
                "label": "TO FIND",
                "text": "The depth of the lake x (in cubits).",
                "speech": "We need to find the depth of the lake, x cubits!",
            },
            {
                "label": "SETUP TRIANGLE",
                "text": "Depth = x, sideways = 3, and stem length (hypotenuse) = x + 1 (since tip was 1 above water!).",
                "speech": "Look at the right triangle underwater: vertical depth is x, horizontal drift is 3, and the rigid stem forms the hypotenuse of length x plus 1!",
            },
            {
                "label": "FORMULA & STEP 1",
                "text": "x² + 3² = (x + 1)²  ==>  x² + 9 = x² + 2x + 1.",
                "speech": "By the Baudhāyana-Pythagoras theorem: x squared plus 3 squared equals x plus 1 whole squared, which expands to x squared plus 2x plus 1.",
            },
            {
                "label": "STEP 2 (SOLVE FOR x)",
                "text": "Cancel x² on both sides:  9 = 2x + 1  ==>  2x = 8  ==>  x = 4 cubits!",
                "speech": "Cancel x squared from both sides! 9 equals 2x plus 1, so 2x equals 8, giving x equals 4!",
            },
            {
                "label": "ANSWER",
                "text": "Depth of the lake = 4 cubits (and stem = 5 cubits, a 3-4-5 triangle!).",
                "speech": "Final answer: the depth of the lake is 4 cubits, making a classic 3-4-5 right triangle!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q1",
        "title": "2. Set 4 Q1: Diagonal of a 5 cm Square",
        "subtitle": "Question: Find the length of the diagonal of a square of side 5 cm.",
        "diag": {"type": "diag_square_3d"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "A square of side a = 5 cm. Its diagonal d divides it into two right triangles.",
                "speech": "Figure it Out Set 4, Question 1: we are given a square of side 5 centimetres.",
            },
            {
                "label": "TO FIND",
                "text": "The length of the diagonal d (in cm).",
                "speech": "We need to find the length of its diagonal d.",
            },
            {
                "label": "FORMULA",
                "text": "d² = a² + a² = 2a².",
                "speech": "Using the theorem on one half of the square: d squared equals 2 a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "d² = 5² + 5² = 25 + 25 = 50.",
                "speech": "Substitute a equals 5: 25 plus 25 equals 50.",
            },
            {
                "label": "STEP 2 (ROOT)",
                "text": "d = √50 = 5√2 cm (≈ 7.07 cm).",
                "speech": "Taking the square root gives d equals root 50, or 5 root 2 centimetres.",
            },
            {
                "label": "ANSWER",
                "text": "Diagonal of the 5 cm square is √50 cm (5√2 ≈ 7.07 cm).",
                "speech": "Final answer: the diagonal of the 5 centimetre square is root 50 centimetres.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q2 (1–3)",
        "title": "3. Set 4 Q2 (Triangles 1–3): Find Missing Sides",
        "subtitle": "Triangles: (1) legs 7, 9; (2) leg 4, hyp 10; (3) leg 40, hyp 41.",
        "diag": {"type": "multi_triangles_3d", "items": [{"a": 7, "b": 9, "c": "√130"}, {"a": 4, "b": "√84", "c": 10}, {"a": 9, "b": 40, "c": 41}]},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Three right triangles: (1) a=7, b=9; (2) a=4, c=10; (3) b=40, c=41.",
                "speech": "Set 4, Question 2 has six right triangles! Let us solve the first three cleanly one by one.",
            },
            {
                "label": "FORMULA",
                "text": "Hypotenuse: c² = a² + b².   Missing leg: a² = c² − b².",
                "speech": "Remember: add squares to find a hypotenuse, subtract squares to find a leg.",
            },
            {
                "label": "TRIANGLE (1)",
                "text": "c² = 7² + 9² = 49 + 81 = 130  ==>  c = √130 units (≈ 11.4).",
                "speech": "Triangle 1: 7 squared plus 9 squared is 49 plus 81 equals 130, so c equals root 130.",
            },
            {
                "label": "TRIANGLE (2)",
                "text": "b² = 10² − 4² = 100 − 16 = 84  ==>  b = √84 units (≈ 9.17).",
                "speech": "Triangle 2: 10 squared minus 4 squared is 100 minus 16 equals 84, so b equals root 84.",
            },
            {
                "label": "TRIANGLE (3)",
                "text": "a² = 41² − 40² = 1681 − 1600 = 81  ==>  a = √81 = 9 units.",
                "speech": "Triangle 3: 41 squared minus 40 squared is 1681 minus 1600 equals 81, so a equals 9!",
            },
            {
                "label": "ANSWER",
                "text": "(1) √130,   (2) √84,   (3) 9 units.",
                "speech": "Final answers for the first three: root 130, root 84, and 9 units.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q2 (4–6)",
        "title": "4. Set 4 Q2 (Triangles 4–6): Find Missing Sides",
        "subtitle": "Triangles: (4) legs 10, 10 (or leg 10, hyp √200); (5) leg 10, hyp √150; (6) leg 27, hyp 45.",
        "diag": {"type": "right_tri_card", "w": 27, "h": 36, "lblA": "27", "lblB": "36", "lblC": "45", "eq": "b² = 45² - 27² = 2025 - 729 = 1296 = 36²", "showSquares": True, "note": "9 × (3, 4, 5) = (27, 36, 45)"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Triangles: (4) a=10, c=√200; (5) a=10, c=√150; (6) a=27, c=45.",
                "speech": "Now triangles 4, 5, and 6 of Set 4 Question 2!",
            },
            {
                "label": "FORMULA",
                "text": "Missing leg: b² = c² − a².",
                "speech": "In all three, we are finding a missing leg, so b squared equals c squared minus a squared.",
            },
            {
                "label": "TRIANGLE (4)",
                "text": "b² = (√200)² − 10² = 200 − 100 = 100  ==>  b = √100 = 10 units.",
                "speech": "Triangle 4: root 200 squared is 200, minus 100 equals 100! So b equals 10.",
            },
            {
                "label": "TRIANGLE (5)",
                "text": "b² = (√150)² − 10² = 150 − 100 = 50  ==>  b = √50 units (≈ 7.07).",
                "speech": "Triangle 5: 150 minus 100 equals 50, so b equals root 50.",
            },
            {
                "label": "TRIANGLE (6)",
                "text": "b² = 45² − 27² = 2025 − 729 = 1296  ==>  b = √1296 = 36 units.",
                "speech": "Triangle 6: 45 squared is 2025, minus 27 squared 729 equals 1296, whose root is 36!",
            },
            {
                "label": "ANSWER",
                "text": "(4) 10,   (5) √50,   (6) 36 units.",
                "speech": "Final answers for 4, 5, and 6: 10, root 50, and 36 units!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q3",
        "title": "5. Set 4 Q3: Rhombus with Diagonals 24 cm & 70 cm",
        "subtitle": "Question: Find the side length (and perimeter) of a rhombus whose diagonals are 24 cm and 70 cm.",
        "diag": {"type": "rhombus_3d"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "A rhombus ABCD with diagonals d₁ = 24 cm and d₂ = 70 cm.",
                "speech": "Set 4, Question 3: we are given a rhombus with diagonals 24 centimetres and 70 centimetres.",
            },
            {
                "label": "TO FIND",
                "text": "The side length s of the rhombus (in cm).",
                "speech": "Find the side length s of the rhombus.",
            },
            {
                "label": "PROPERTY",
                "text": "Diagonals of a rhombus bisect each other at 90°! Half-diagonals: a = 24/2 = 12, b = 70/2 = 35.",
                "speech": "Key property: the diagonals of a rhombus bisect each other at 90 degrees! So the legs of each quarter-triangle are half of 24 equals 12, and half of 70 equals 35.",
            },
            {
                "label": "FORMULA & STEP 1",
                "text": "s² = 12² + 35² = 144 + 1225.",
                "speech": "Now apply the theorem: s squared equals 12 squared plus 35 squared, which is 144 plus 1225.",
            },
            {
                "label": "STEP 2 (SUM & ROOT)",
                "text": "s² = 1369  ==>  s = √1369 = 37 cm.",
                "speech": "144 plus 1225 equals 1369, and the square root of 1369 is 37! (Notice 12-35-37 is in Baudhāyana's list!)",
            },
            {
                "label": "ANSWER",
                "text": "Each side of the rhombus = 37 cm (Perimeter = 4 × 37 = 148 cm).",
                "speech": "Final answer: each side of the rhombus is 37 centimetres!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q4 & Q5",
        "title": "6. Set 4 Q4 & Q5: Longest Side Proof + True/False",
        "subtitle": "Q4: Prove hypotenuse is always longest. Q5: True/False on primitive & scaled triples.",
        "diag": {"type": "triples_tower_3d", "items": [{"a": 3, "b": 4, "c": 5}, {"a": 6, "b": 8, "c": 10}, {"a": 5, "b": 12, "c": 13}]},
        "rows": [
            {
                "label": "Q4: PROOF",
                "text": "Since a, b > 0, we have a² > 0 and b² > 0. Thus c² = a² + b² > a²  and  c² > b²!",
                "speech": "Set 4, Question 4: why is the hypotenuse always the longest side? Since a squared and b squared are both positive, their sum c squared is strictly greater than a squared and strictly greater than b squared!",
            },
            {
                "label": "Q4: CONCLUSION",
                "text": "For positive lengths, c² > a² => c > a, and c² > b² => c > b. Hence c is ALWAYS longest!",
                "speech": "Therefore c is strictly greater than both a and b!",
            },
            {
                "label": "Q5(a): TRUE",
                "text": "Scaling any triple (a,b,c) by k gives (ka,kb,kc), which is ALWAYS a right triangle (k²a²+k²b²=k²c²).",
                "speech": "Question 5 True or False: multiplying a triple by any number k always gives a valid triple — TRUE!",
            },
            {
                "label": "Q5(b): FALSE",
                "text": "Are all multiples of a primitive triple also primitive? FALSE! They share the common factor k > 1.",
                "speech": "Are scaled multiples still primitive? FALSE, because they share the common factor k!",
            },
            {
                "label": "Q5(c): TRUE",
                "text": "Dividing a non-primitive triple by a common factor f always yields a smaller valid triple — TRUE!",
                "speech": "And dividing a non-primitive triple by a common factor yields a smaller valid triple — TRUE!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q6 & Q7",
        "title": "7. Set 4 Q6 & Q7: 5 Integer Rectangles & Square 7² − 5²",
        "subtitle": "Q6: 5 rectangles with integer sides & diagonal. Q7: Square equal to difference of 7×7 and 5×5.",
        "diag": {"type": "baudhayana_dissect", "phase": 1},
        "rows": [
            {
                "label": "Q6: IDEA",
                "text": "A rectangle of sides a, b has diagonal c where a² + b² = c². Any Baudhāyana triple works!",
                "speech": "Set 4, Question 6: find 5 rectangles with whole-number sides and whole-number diagonals! Every Baudhāyana triple gives one immediately!",
            },
            {
                "label": "Q6: 5 RECTANGLES",
                "text": "(3×4, d=5), (6×8, d=10), (5×12, d=13), (8×15, d=17), (9×12, d=15).",
                "speech": "Our 5 rectangles: 3 by 4 with diagonal 5; 6 by 8 with diagonal 10; 5 by 12 with diagonal 13; 8 by 15 with diagonal 17; and 9 by 12 with diagonal 15!",
            },
            {
                "label": "Q7: GIVEN",
                "text": "Two squares of sides 7 units (Area = 49) and 5 units (Area = 25).",
                "speech": "Now Question 7: find the side of a square whose area equals the difference between a 7 by 7 square and a 5 by 5 square.",
            },
            {
                "label": "Q7: FORMULA",
                "text": "Let new side be a. Then a² = 7² − 5² (just like finding a leg when c = 7 and b = 5!).",
                "speech": "We want a squared equals 7 squared minus 5 squared!",
            },
            {
                "label": "Q7: CALCULATE",
                "text": "a² = 49 − 25 = 24  ==>  a = √24 units (2√6 ≈ 4.90 units).",
                "speech": "49 minus 25 equals 24, so the side length is root 24 units, or about 4.90!",
            },
            {
                "label": "ANSWER",
                "text": "Q6: 5 integer rectangles listed above;   Q7: Side = √24 units (≈ 4.90 units).",
                "speech": "Final answers: 5 integer-diagonal rectangles for Q6, and side root 24 units for Q7!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q8",
        "title": "8. Set 4 Q8: Dot-Grid Squares (Areas 2, 3, 4, 5 & a² + b²)",
        "subtitle": "Question: Which square areas can be drawn on a square dot grid? (i) 2, 3, 4, 5; (ii) General formula.",
        "diag": {"type": "dot_grid_square"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "A 1×1 unit square dot grid. A tilted segment moving a right and b up has length c = √(a² + b²).",
                "speech": "Set 4, Question 8: on a unit dot grid, any tilted edge moving a steps across and b steps up builds a square of area a squared plus b squared!",
            },
            {
                "label": "(i)(a) AREA = 2",
                "text": "YES! Use (a, b) = (1, 1): 1² + 1² = 2. Connect (0,0)-(1,1)-(0,2)-(-1,1).",
                "speech": "Can we draw Area 2? YES! Use step 1, 1: 1 squared plus 1 squared equals 2.",
            },
            {
                "label": "(i)(b) AREA = 3",
                "text": "NO! No two whole numbers a, b satisfy a² + b² = 3 (0+1=1, 1+1=2, 0+4=4 -> 3 is impossible!).",
                "speech": "Can we draw Area 3 on a dot grid? NO! No two whole numbers squared can ever add up to 3!",
            },
            {
                "label": "(i)(c) AREA = 4",
                "text": "YES! Use (a, b) = (2, 0): 2² + 0² = 4 (a straight 2×2 square on the grid!).",
                "speech": "Area 4? YES! A straight 2 by 2 square gives 2 squared plus 0 squared equals 4.",
            },
            {
                "label": "(i)(d) AREA = 5",
                "text": "YES! Use (a, b) = (2, 1): 2² + 1² = 4 + 1 = 5 (tilted knight's-move square!).",
                "speech": "Area 5? YES! Use knight's move 2, 1: 2 squared plus 1 squared equals 5!",
            },
            {
                "label": "ANSWER (ii)",
                "text": "General rule: ONLY areas expressible as a² + b² (for integers a, b ≥ 0) can be drawn!",
                "speech": "Final answer for part (ii): only areas that equal a squared plus b squared for whole numbers a and b can be drawn on a square dot grid!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 4 Q9",
        "title": "9. Set 4 Q9: Equilateral Triangle of Side 6 cm",
        "subtitle": "Question: Find the height (altitude) and area of an equilateral triangle of side 6 cm.",
        "diag": {"type": "equilateral_3d"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "An equilateral triangle ABC with all three sides = 6 cm. Drop altitude AD ⊥ BC.",
                "speech": "Set 4, Question 9: we are given an equilateral triangle of side 6 centimetres. Drop the altitude AD to base BC.",
            },
            {
                "label": "TO FIND",
                "text": "1) Height h = AD, and 2) Area of ΔABC.",
                "speech": "We need to find its height h and its total area.",
            },
            {
                "label": "BISECTION",
                "text": "In an equilateral triangle, altitude AD bisects base BC -> BD = 6 / 2 = 3 cm.",
                "speech": "By symmetry, the altitude cuts the 6 centimetre base cleanly in half, so BD equals 3 centimetres!",
            },
            {
                "label": "STEP 1 (HEIGHT h)",
                "text": "In right ΔABD: h² + 3² = 6²  ==>  h² = 36 − 9 = 27  ==>  h = √27 = 3√3 cm (≈ 5.20 cm).",
                "speech": "In right triangle ABD: h squared plus 3 squared equals 6 squared. So h squared equals 36 minus 9 equals 27, giving h equals root 27, or 3 root 3 centimetres!",
            },
            {
                "label": "STEP 2 (AREA)",
                "text": "Area = (1/2) × base × height = (1/2) × 6 × 3√3 = 9√3 sq cm (≈ 15.59 sq cm).",
                "speech": "Now Area equals half times base 6 times height 3 root 3, which gives 9 root 3 square centimetres!",
            },
            {
                "label": "ANSWER",
                "text": "Height = √27 cm (3√3 ≈ 5.20 cm),   Area = 9√3 sq cm (≈ 15.59 sq cm).",
                "speech": "Final answer: height is 3 root 3 centimetres, and area is 9 root 3 square centimetres!",
            },
        ],
    },
    {
        "mode": "SUMMARY",
        "section": "Chapter 2 • Summary & Puzzle Time",
        "title": "10. Chapter Summary & Puzzle Time: Find the Colours!",
        "subtitle": "All 6 NCERT takeaways + solving the 3 mislabelled boxes (RED, BLUE, GREEN) in 1 pick!",
        "diag": {"type": "puzzle_3boxes"},
        "rows": [
            {
                "label": "SUMMARY (1–3)",
                "text": "1) Diagonal square = 2× area; 2) Midpoint square = 1/2 area; 3) √2 is irrational (non-terminating).",
                "speech": "Let us wrap up with the Chapter Summary! First, the diagonal square doubles area; second, the midpoint square halves area; third, root 2 is irrational.",
            },
            {
                "label": "SUMMARY (4–6)",
                "text": "4) Baudhāyana-Pythagoras: a² + b² = c²; 5) Triples scale by k; 6) xⁿ + yⁿ = zⁿ has no solutions for n > 2.",
                "speech": "Fourth, a squared plus b squared equals c squared; fifth, integer triples scale by k; and sixth, Fermat's Last Theorem holds for all powers above 2.",
            },
            {
                "label": "PUZZLE SETUP",
                "text": "3 boxes hold 1 colour each (RED, BLUE, GREEN), and EVERY label is WRONG! You may open ONLY 1 box.",
                "speech": "Now Puzzle Time on page 54: Find the Colours! Three boxes hold Red, Blue, and Green marbles, and EVERY single label is guaranteed to be WRONG! You can peek inside only ONE box.",
            },
            {
                "label": "PUZZLE SOLUTION",
                "text": "Open ANY box, say the one labelled 'RED'. Suppose you see a BLUE marble inside!",
                "speech": "Pick any box — say the one labelled RED. Suppose you find a BLUE marble inside!",
            },
            {
                "label": "DEDUCE ALL 3",
                "text": "Since 'GREEN' cannot have Green (wrong label!) and Blue is taken -> 'GREEN' MUST be RED, and 'BLUE' MUST be GREEN!",
                "speech": "Now watch the logic! The box labelled GREEN cannot hold Green, and Blue is already taken, so it MUST hold RED! That leaves GREEN for the box labelled BLUE!",
            },
            {
                "label": "FINAL WORD",
                "text": "One single look cracks all 3 boxes! Congratulations on mastering Chapter 2!",
                "speech": "One single peek solves all three boxes! Congratulations on completing Chapter 2 — see you in Chapter 3!",
            },
        ],
    },
]
