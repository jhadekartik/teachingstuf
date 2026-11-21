# -*- coding: utf-8 -*-
"""
Class 8 Maths (Part-II) • Chapter 2: The Baudhāyana-Pythagoras Theorem
Parts 1 to 3 Slide Definitions (Sec 2.1 - 2.4, Set 1 & Set 2)
"""

PART_1_SLIDES = [
    {
        "mode": "CONCEPT",
        "section": "Sec 2.1 • Doubling a Square",
        "title": "1. The 2×2 = 4× Area Trap (Doubling a Square)",
        "subtitle": "Why doubling the side length of a square does NOT double its area!",
        "diag": {"type": "area_4x_3d", "side": 2},
        "rows": [
            {
                "label": "IDEA",
                "text": "Suppose we have a 1×1 square tile of Area = 1 sq unit. How do we make a square of Area = 2?",
                "speech": "Imagine you have a square tile of side 1 unit, so its area is 1 square unit. You want to build a new square with double the area, that is, 2 square units.",
            },
            {
                "label": "THE TRAP",
                "text": "If you double the side to 2 units, the new square fits FOUR original tiles: 2 × 2 = 4 sq units!",
                "speech": "Most people guess: just double the side to 2! Careful! A 2 by 2 square holds four original tiles, giving 4 times the area, not double.",
            },
            {
                "label": "WHY IT WORKS",
                "text": "Since Area = s², scaling side by k scales area by k². For k = 2, Area becomes 2² = 4 times.",
                "speech": "Because area equals side squared, multiplying the side by 2 multiplies the area by 2 squared, which is 4.",
            },
            {
                "label": "NEEDED SIDE",
                "text": "To get Area = 2, we need a side s between 1 and 2 such that s × s = 2 (neither 1 nor 2!).",
                "speech": "So to get an area of exactly 2 square units, the new side must be strictly between 1 and 2, such that side times side equals 2.",
            },
            {
                "label": "EXAM TIP",
                "text": "Never confuse doubling perimeter (×2) with doubling area (×4). Use the diagonal instead!",
                "speech": "Exam tip: doubling a side doubles the perimeter, but quadruples the area. To double the area, we turn to the diagonal!",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.1 • Śulba-Sūtra 1.9",
        "title": "2. Baudhāyana's Secret: Square on the Diagonal",
        "subtitle": "Baudhāyana Śulba-Sūtra Verse 1.9 (c. 800 BCE): The diagonal gives double the area!",
        "diag": {"type": "diag_square_3d"},
        "rows": [
            {
                "label": "IDEA",
                "text": "Draw a 1×1 square ABCD and draw its diagonal AC. Now build a new square using AC as its side!",
                "speech": "Nearly 2800 years ago, Baudhāyana gave a brilliant construction in Śulba-Sūtra Verse 1.9: draw the diagonal AC of a square, and build a new square on that diagonal.",
            },
            {
                "label": "WHY IT WORKS",
                "text": "Diagonal AC splits ABCD into 2 equal right isosceles triangles, each of area = 1/2 sq unit.",
                "speech": "Why does this work? The diagonal AC cuts the original square into 2 identical right-angled triangles, each having half a square unit of area.",
            },
            {
                "label": "COUNT TRIANGLES",
                "text": "The tilted square on AC contains exactly 4 such identical triangles: 4 × (1/2) = 2 sq units!",
                "speech": "Now look at the tilted square built on the diagonal AC. It is made of 4 of those exact same triangles! Four halves make 2 square units.",
            },
            {
                "label": "SANSKRIT VERSE",
                "text": "Verse 1.9: 'Caturasrasya akṣṇayārajjuḥ dvis tāvatīṁ bhūmiṁ karoti' -> Diagonal square = 2× area.",
                "speech": "That is exactly what Verse 1.9 says: the cord stretched across the diagonal of a square produces an area double the size of the original square.",
            },
            {
                "label": "EXAM TIP",
                "text": "Side = 1 -> Diagonal = c -> Area of diagonal square = c² = 2 × 1² = 2 sq units.",
                "speech": "Remember this key result: if a square has side 1, the square on its diagonal has area 2, so the diagonal length c satisfies c squared equals 2.",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.1 • Proof & Math Talk",
        "title": "3. E-W & N-S Lines Proof + Math Talk (45° Bisection)",
        "subtitle": "Proving all 8 triangles are congruent using East-West and North-South lines.",
        "diag": {"type": "ew_ns_proof"},
        "rows": [
            {
                "label": "CONSTRUCTION",
                "text": "Place square ABCD inside the larger square EFGH. Draw E-W & N-S lines through the centre O.",
                "speech": "Let us prove this rigorously! Place the inner tilted square ABCD inside the outer square EFGH, and draw East-West and North-South lines through the centre O.",
            },
            {
                "label": "MATH TALK (ANGLES)",
                "text": "Each corner of a square is 90°. The diagonals AC & BD bisect corners into 45°-45°-90° triangles.",
                "speech": "In Math Talk: why are all 8 triangles identical? Because each square corner is 90 degrees, and the diagonals bisect them into 45, 45, 90 degree right isosceles triangles.",
            },
            {
                "label": "CONGRUENCE",
                "text": "All 4 inner triangles meet at O with equal legs (OA = OB = OC = OD) and 90° at O -> congruent!",
                "speech": "All 4 inner triangles have equal legs from the centre O and a 90 degree angle at O, and the 4 outer corner triangles match them by ASA congruence.",
            },
            {
                "label": "AREA RATIO",
                "text": "Inner square ABCD = 4 triangles. Outer square EFGH = 4 inner + 4 outer = 8 triangles = 2 × ABCD!",
                "speech": "So inner square ABCD has 4 triangles, while outer square EFGH has 4 inner plus 4 outer, making 8 triangles — exactly double the inner square!",
            },
            {
                "label": "EXAM TIP",
                "text": "State '45°-45°-90° right isosceles triangles' + 'congruent by ASA' for full proof marks.",
                "speech": "In your exam proof, always mention the 45-45-90 angles and congruence to earn full marks.",
            },
        ],
    },
    {
        "mode": "ACTIVITY",
        "section": "Sec 2.1 • Paper Activity & Sequence",
        "title": "4. Sequence of Doubling (2 → 4 → 8) & Paper Cutouts",
        "subtitle": "Visualising repeated doubling with 2 squares cut along diagonals into pieces 1–8.",
        "diag": {"type": "doubling_seq_3d"},
        "rows": [
            {
                "label": "ACTIVITY SETUP",
                "text": "Take 2 identical paper squares. Cut each along BOTH diagonals into 4 triangles (1–4 & 5–8).",
                "speech": "Time for a hands-on Paper Activity! Take two identical paper squares and cut each along both diagonals to get 8 triangles numbered 1 to 8.",
            },
            {
                "label": "STEP 1 (DOUBLE)",
                "text": "Arrange triangles 1, 2, 3, 4 (wait: 1–4 = 1 square) + 5–8 around them -> 8 triangles = 2× area!",
                "speech": "First, place triangles 1, 2, 3, and 4 together to form one square. Then place 5, 6, 7, and 8 around its four sides to form a new square of double area!",
            },
            {
                "label": "SEQUENCE (2→4→8)",
                "text": "Start: 2 triangles (Area 1) -> Next: 4 triangles (Area 2) -> Next: 8 triangles (Area 4)!",
                "speech": "Look at the doubling sequence: 2 triangles make Area 1; 4 triangles make Area 2; and 8 triangles make Area 4, which is a 2 by 2 square!",
            },
            {
                "label": "SIDE PATTERN",
                "text": "Sides grow as 1 -> √2 -> 2 -> 2√2 -> 4. Every two steps, the side doubles (×2) and area ×4!",
                "speech": "Notice the magic pattern: every step multiplies area by 2, and every two steps, the side length itself doubles!",
            },
            {
                "label": "EXAM TIP",
                "text": "Doubling twice gives 4× area, whose side is √4 = 2 times the original side.",
                "speech": "Exam tip: if you double a square's area twice, you get 4 times the area, so the new side is simply 2 times the original side.",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.2 • Halving a Square",
        "title": "5. Halving a Square: Tilted Inner Square & E-W/N-S",
        "subtitle": "How to construct a square with EXACTLY HALF the area of a given square.",
        "diag": {"type": "halving_tilted"},
        "rows": [
            {
                "label": "IDEA",
                "text": "Given a large square ABCD, mark the midpoints P, Q, R, S of all four sides and join them.",
                "speech": "Now let us reverse the problem: how do we halve a square's area? Mark the midpoints P, Q, R, S of all four sides of square ABCD and connect them!",
            },
            {
                "label": "WHY IT WORKS",
                "text": "Draw E-W & N-S lines connecting opposite midpoints (PR and QS). They cut ABCD into 4 quadrants.",
                "speech": "Connect opposite midpoints P to R and Q to S. These East-West and North-South lines divide the big square into 4 equal smaller squares.",
            },
            {
                "label": "TRIANGLE COUNT",
                "text": "Each quadrant is cut in half by a side of PQRS -> Inner PQRS = 4 triangles; Outer ABCD = 8!",
                "speech": "Each side of PQRS slices one quadrant cleanly in half! So PQRS holds 4 triangles, while the full square ABCD holds 8 triangles.",
            },
            {
                "label": "HALF AREA",
                "text": "Area(PQRS) / Area(ABCD) = 4 / 8 = 1/2. So joining midpoints ALWAYS halves the area!",
                "speech": "4 out of 8 is one half! That proves joining the midpoints of any square creates a new square with exactly half the area.",
            },
            {
                "label": "EXAM TIP",
                "text": "Don't halve the side (that gives 1/4 area!). Always join the side midpoints to get 1/2 area.",
                "speech": "Watch out for the classic trap: halving the side gives one-fourth area! Joining the midpoints gives one-half area.",
            },
        ],
    },
    {
        "mode": "ACTIVITY",
        "section": "Sec 2.2 • Paper Folding Activity",
        "title": "6. Paper Folding: The 1/4 Trap vs Folding to PQRS",
        "subtitle": "Why folding into 4 quarters gives 1/4 area, while folding 4 corners to the centre gives 1/2!",
        "diag": {"type": "paper_fold_pqrs"},
        "rows": [
            {
                "label": "THE 1/4 TRAP",
                "text": "If you fold a square paper in half vertically and in half horizontally, you get 4 parts -> 1/4 area!",
                "speech": "If you fold a square sheet in half vertically and then horizontally, each small square has half the side, so its area is only one-fourth, not one-half!",
            },
            {
                "label": "RIGHT FOLD",
                "text": "First fold both diagonals to locate the exact centre O of square ABCD.",
                "speech": "Instead, fold both diagonals to mark the exact centre O of your paper square.",
            },
            {
                "label": "FOLD CORNERS IN",
                "text": "Now fold all 4 corners A, B, C, D inward so every corner tip meets neatly at the centre O!",
                "speech": "Now fold all four corners A, B, C, and D inward so that every corner tip touches the centre O.",
            },
            {
                "label": "WHY IT IS HALF",
                "text": "The 4 folded-in triangles cover the entire inner square PQRS layer-for-layer -> Area = 1/2!",
                "speech": "Notice the magic! The four folded triangles completely cover the inner square PQRS with zero gaps and zero overlap, proving PQRS is half the total area!",
            },
            {
                "label": "EXAM TIP",
                "text": "Half area = 4 corners folded to centre O. Quarter area = edges folded to centre lines.",
                "speech": "Remember: folding corners to the centre gives half area, while halving both sides gives one-fourth area.",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.2 • In-Text Geometric Proof",
        "title": "7. Proving PQRS is a Square (QS, PR, 45° & Congruence)",
        "subtitle": "Full NCERT proof that the midpoint figure PQRS has 4 equal sides and 4 right angles.",
        "diag": {"type": "pqrs_congruence"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "ABCD is a square. P, Q, R, S are midpoints of AB, BC, CD, DA. Diagonals PR and QS meet at O.",
                "speech": "In the NCERT proof, we must prove PQRS is actually a square! Given: P, Q, R, S are midpoints of square ABCD, with PR and QS meeting at O.",
            },
            {
                "label": "TO PROVE",
                "text": "1) PQ = QR = RS = SP (all 4 sides equal), and 2) ∠P = ∠Q = ∠R = ∠S = 90°.",
                "speech": "We must prove two things: first, all four sides PQ, QR, RS, SP are equal; and second, every corner angle of PQRS is 90 degrees.",
            },
            {
                "label": "CONGRUENCE",
                "text": "In ΔPBQ & ΔQCR: PB = QC (half sides), ∠B = ∠C = 90°, BQ = CR -> ΔPBQ ≅ ΔQCR (SAS).",
                "speech": "Compare triangles PBQ and QCR. PB equals QC, angle B equals angle C equals 90 degrees, and BQ equals CR. By SAS congruence, all 4 corner triangles are congruent!",
            },
            {
                "label": "SIDES & ANGLES",
                "text": "By CPCT, PQ = QR = RS = SP. Also PB = BQ -> ∠BPQ = ∠BQP = 45°. So ∠PQR = 180° - 45° - 45° = 90°!",
                "speech": "By CPCT, all four sides of PQRS are equal. Since PB equals BQ, the base angles are 45 degrees each. On straight line BC, angle PQR equals 180 minus 45 minus 45, which is 90 degrees!",
            },
            {
                "label": "CONCLUSION",
                "text": "PQRS has 4 equal sides and four 90° angles -> PQRS is a square with Area = 1/2 Area(ABCD)!",
                "speech": "Four equal sides and four 90 degree angles! Therefore PQRS is a square with exactly half the area of ABCD.",
            },
        ],
    },
]

PART_2_SLIDES = [
    {
        "mode": "CONCEPT",
        "section": "Sec 2.3 • Isosceles Right Triangle",
        "title": "1. REST = 2 × PEAR and the Number √2",
        "subtitle": "Finding the exact hypotenuse c when both equal legs have length 1 unit.",
        "diag": {"type": "rest_pear"},
        "rows": [
            {
                "label": "IDEA",
                "text": "Take a right isosceles triangle ΔPRE with legs PR = PE = 1 unit and hypotenuse RE = c.",
                "speech": "Let us find the exact length of the hypotenuse! Take an isosceles right triangle PRE with both legs equal to 1 unit, and hypotenuse c.",
            },
            {
                "label": "TWO SQUARES",
                "text": "Build square PEAR on leg PE (Area = 1×1 = 1) and square REST on hypotenuse RE (Area = c²).",
                "speech": "Build square PEAR on the leg of length 1, so its area is 1. Build square REST on the hypotenuse c, so its area is c squared.",
            },
            {
                "label": "BAUDHĀYANA LINK",
                "text": "RE is the diagonal of PEAR! From Sec 2.1, Area(REST) = 2 × Area(PEAR) = 2 × 1 = 2 sq units.",
                "speech": "Notice that RE is the diagonal of square PEAR! By Baudhāyana's rule, Area of REST equals 2 times Area of PEAR, which is 2.",
            },
            {
                "label": "DEFINE √2",
                "text": "Since c² = 2 and c > 0, the exact hypotenuse length is written as c = √2 (square root of 2).",
                "speech": "Since c squared equals 2, the exact positive length c is written as root 2, the square root of 2.",
            },
            {
                "label": "EXAM TIP",
                "text": "√2 is an exact number! Never replace √2 with 1.41 unless an approximation is asked.",
                "speech": "Exam tip: root 2 is an exact number, not a guess. Keep it as root 2 unless the question asks for a decimal.",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.3 • Decimal Bounds of √2",
        "title": "2. Zooming Into √2: Decimal Bounds (1.414...)",
        "subtitle": "Squeezing √2 between tighter and tighter decimals step by step.",
        "diag": {"type": "sqrt2_zoom_3d"},
        "rows": [
            {
                "label": "INTEGER BOUNDS",
                "text": "1² = 1 < 2 and 2² = 4 > 2  ==>  1 < √2 < 2 (√2 lies between 1 and 2).",
                "speech": "Where does root 2 live on the number line? 1 squared is 1 and 2 squared is 4, so root 2 lies between 1 and 2.",
            },
            {
                "label": "1-DECIMAL PLACE",
                "text": "1.4² = 1.96 < 2  and  1.5² = 2.25 > 2  ==>  1.4 < √2 < 1.5.",
                "speech": "Let us zoom in to one decimal place: 1.4 squared is 1.96, and 1.5 squared is 2.25. So root 2 is between 1.4 and 1.5!",
            },
            {
                "label": "2-DECIMAL PLACES",
                "text": "1.41² = 1.9881 < 2  and  1.42² = 2.0164 > 2  ==>  1.41 < √2 < 1.42.",
                "speech": "Zoom in again! 1.41 squared is 1.9881, and 1.42 squared is 2.0164. So root 2 is between 1.41 and 1.42.",
            },
            {
                "label": "3-DECIMAL PLACES",
                "text": "1.414² = 1.999396 < 2  and  1.415² = 2.002225 > 2  ==>  1.414 < √2 < 1.415.",
                "speech": "One more zoom: 1.414 squared is 1.999396, amazingly close to 2! And 1.415 squared is 2.002225.",
            },
            {
                "label": "EXAM TIP",
                "text": "To test bounds for √N, square the two consecutive decimals and check N lies between them!",
                "speech": "Exam tip: to trap any square root between decimals, just square two consecutive candidates and check that N sits in the middle.",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.3 • Non-Terminating Decimal",
        "title": "3. Why √2 Never Terminates (Last-Digit Proof!)",
        "subtitle": "Can √2 ever be a terminating decimal like 1.414...4? Let's test the last digit!",
        "diag": {"type": "last_digit_wheel_3d"},
        "rows": [
            {
                "label": "IDEA",
                "text": "Suppose √2 were a terminating decimal ending in a non-zero digit d (e.g., 1.414...d).",
                "speech": "Does the decimal of root 2 ever stop? Suppose it did stop at some non-zero last digit d!",
            },
            {
                "label": "SQUARE LAST DIGIT",
                "text": "When we square any number, its last non-zero digit comes ONLY from d × d (d = 1..9).",
                "speech": "When you multiply a decimal by itself, the very last non-zero digit of the product comes solely from d times d.",
            },
            {
                "label": "CHECK ALL 1..9",
                "text": "1²=1, 2²=4, 3²=9, 4²=16, 5²=25, 6²=36, 7²=49, 8²=64, 9²=81 -> NONE end in 0!",
                "speech": "Check every digit from 1 to 9: 1, 4, 9, 6, 5, 6, 9, 4, 1. Not a single square ends in zero!",
            },
            {
                "label": "CONTRADICTION",
                "text": "For example, 1.414...4² ends in 6, NEVER 2.000...0! So √2 can NEVER terminate!",
                "speech": "For instance, 1.41421356...4 squared must end in 6, so it can never equal 2.0000! Therefore root 2 goes on forever without terminating.",
            },
            {
                "label": "EXAM TIP",
                "text": "Non-zero digit squared never ends in 0 => no terminating decimal can square to 2!",
                "speech": "Quick reason for 2-mark questions: no non-zero digit squared ends in 0, so a terminating decimal squared can never equal 2.",
            },
        ],
    },
    {
        "mode": "ACTIVITY",
        "section": "Sec 2.3 • Try This (Euclid's Proof)",
        "title": "4. Try This: Euclid's Proof that √2 is Irrational (2n² = m²)",
        "subtitle": "Why √2 cannot even be written as a fraction m/n! (The factor-of-2 contradiction)",
        "diag": {"type": "euclid_balance_3d", "mode": "fraction"},
        "rows": [
            {
                "label": "ASSUME RATIONAL",
                "text": "Suppose √2 = m/n where m, n are positive integers. Squaring both sides: 2n² = m².",
                "speech": "Now let us tackle Try This: Euclid's famous proof! Suppose root 2 could be written as a fraction m over n. Squaring gives 2 times n squared equals m squared.",
            },
            {
                "label": "COUNT FACTORS OF 2",
                "text": "Any square number (m² or n²) has an EVEN number of 2s in its prime factorisation!",
                "speech": "Think about prime factors! Every perfect square like m squared or n squared must have an EVEN number of 2s in its prime factorisation, because each factor pairs up.",
            },
            {
                "label": "LEFT VS RIGHT SIDE",
                "text": "RHS (m²) has an EVEN count of 2s. LHS (2 × n²) has 1 + EVEN = an ODD count of 2s!",
                "speech": "Look at the two sides! The right side m squared has an EVEN number of 2s. The left side has an extra 2, giving an ODD number of 2s!",
            },
            {
                "label": "CONTRADICTION",
                "text": "By Unique Prime Factorisation, an ODD count of 2s can NEVER equal an EVEN count of 2s!",
                "speech": "Wait — the same number cannot have both an odd and an even number of 2s! That is an impossible contradiction!",
            },
            {
                "label": "CONCLUSION",
                "text": "Our assumption √2 = m/n is FALSE! Hence √2 is irrational (Baudhāyana's saviśeṣa!).",
                "speech": "Therefore root 2 can never be written as any fraction m over n. It is an irrational number!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 1 Q1",
        "title": "5. Set 1 Q1: Rearranging Two Cut Squares (Pieces 1–4)",
        "subtitle": "Question: Cut two identical squares along diagonals into 4 triangles (1–4) and form 1 double square.",
        "diag": {"type": "paper_double_8"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Two identical squares, each cut along 1 diagonal into 2 right isosceles triangles (total 4 pieces: 1, 2, 3, 4).",
                "speech": "Figure it Out Set 1, Question 1: we are given two identical squares, each cut along one diagonal to give 4 right isosceles triangles numbered 1 to 4.",
            },
            {
                "label": "TO FIND",
                "text": "Arrange all 4 triangles (without gaps or overlaps) to form a single square of double area.",
                "speech": "We need to arrange all 4 triangles without any gaps or overlaps to build a single larger square.",
            },
            {
                "label": "STEP 1 (LEGS)",
                "text": "Each triangle has legs = s, hypotenuse = s√2, and corner angles 45°, 45°, 90°.",
                "speech": "First inspect each piece: its two legs have length s, its hypotenuse has length s root 2, and its angles are 45, 45, and 90 degrees.",
            },
            {
                "label": "STEP 2 (MEET AT CENTRE)",
                "text": "Place the 90° corners of triangles 1, 2, 3, 4 together at a central point O (4 × 90° = 360°!).",
                "speech": "Place the 90 degree corners of all 4 triangles together at the centre O! Since 4 times 90 is 360 degrees, they fit around O seamlessly.",
            },
            {
                "label": "STEP 3 (OUTER EDGES)",
                "text": "Outer edges are the 4 hypotenuses (length s√2), and corners are 45° + 45° = 90°!",
                "speech": "The outer edges are the four hypotenuses of length s root 2, and every outer corner joins two 45 degree angles to make 90 degrees!",
            },
            {
                "label": "ANSWER",
                "text": "The 4 pieces form a square of side s√2 and Area = (s√2)² = 2s² = Double Area!",
                "speech": "Final answer: placing the right angles at the centre forms a single square of side s root 2 and area 2 s squared — exactly double one original square!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 1 Q2(i)",
        "title": "6. Set 1 Q2(i): Equal Legs a = 3 cm -> Find Hypotenuse",
        "subtitle": "Question: Find the hypotenuse of an isosceles right triangle with equal sides 3 units (and 1-dec bounds).",
        "diag": {"type": "right_tri_card", "w": 3, "h": 3, "lblA": "3", "lblB": "3", "lblC": "c = √18", "eq": "c² = 3² + 3² = 18", "showSquares": True, "note": "4.2 < √18 < 4.3"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "An isosceles right triangle with equal legs a = 3 units, b = 3 units.",
                "speech": "Set 1, Question 2 part (i): we are given an isosceles right triangle whose equal legs are 3 units each.",
            },
            {
                "label": "TO FIND",
                "text": "Exact hypotenuse c and its 1-decimal place bounds.",
                "speech": "We need to find the exact hypotenuse c, and trap it between two 1-decimal numbers.",
            },
            {
                "label": "FORMULA",
                "text": "For an isosceles right triangle, c² = a² + a² = 2a²  ==>  c = √(2a²).",
                "speech": "Formula: for an isosceles right triangle, c squared equals 2 times a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 2 × 3² = 2 × 9 = 18  ==>  c = √18 units.",
                "speech": "Substitute a equals 3: c squared equals 2 times 9, which is 18. So exact c equals root 18.",
            },
            {
                "label": "STEP 2 (BOUNDS)",
                "text": "Check squares: 4.2² = 17.64 < 18  and  4.3² = 18.49 > 18.",
                "speech": "Now check 1-decimal bounds: 4.2 squared is 17.64, and 4.3 squared is 18.49.",
            },
            {
                "label": "ANSWER",
                "text": "Exact hypotenuse c = √18 units, and 4.2 < √18 < 4.3 (≈ 4.24 units).",
                "speech": "Final answer: c equals root 18 units, which lies strictly between 4.2 and 4.3!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 1 Q2(ii)",
        "title": "7. Set 1 Q2(ii): Equal Legs a = 4 cm -> Find Hypotenuse",
        "subtitle": "Question: Find the hypotenuse of an isosceles right triangle with equal sides 4 units (and 1-dec bounds).",
        "diag": {"type": "triples_tower_3d", "items": [{"a": 4, "b": 4, "c": "√32", "note": "5.6²=31.36 < 32 < 32.49=5.7²"}]},
        "rows": [
            {
                "label": "GIVEN",
                "text": "An isosceles right triangle with equal legs a = 4 units, b = 4 units.",
                "speech": "Set 1, Question 2 part (ii): equal legs are 4 units each.",
            },
            {
                "label": "TO FIND",
                "text": "Exact hypotenuse c and its 1-decimal place bounds.",
                "speech": "We have to find exact c and its 1-decimal bounds.",
            },
            {
                "label": "FORMULA",
                "text": "c² = 2a²  ==>  c = √(2a²).",
                "speech": "Using the formula c squared equals 2 a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 2 × 4² = 2 × 16 = 32  ==>  c = √32 units.",
                "speech": "Substitute a equals 4: c squared equals 2 times 16, which is 32. So c equals root 32.",
            },
            {
                "label": "STEP 2 (BOUNDS)",
                "text": "5.6² = 31.36 < 32  and  5.7² = 32.49 > 32.",
                "speech": "Check 1-decimal squares: 5.6 squared is 31.36, and 5.7 squared is 32.49.",
            },
            {
                "label": "ANSWER",
                "text": "Exact hypotenuse c = √32 units (4√2), and 5.6 < √32 < 5.7.",
                "speech": "Final answer: c equals root 32 units, lying between 5.6 and 5.7.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 1 Q2(iii)",
        "title": "8. Set 1 Q2(iii): Equal Legs a = 6 cm -> Find Hypotenuse",
        "subtitle": "Question: Find the hypotenuse of an isosceles right triangle with equal sides 6 units (and 1-dec bounds).",
        "diag": {"type": "right_tri_card", "w": 6, "h": 6, "lblA": "6", "lblB": "6", "lblC": "c = √72", "eq": "c² = 2 × 6² = 72", "showSquares": True, "note": "8.4 < √72 < 8.5"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "An isosceles right triangle with equal legs a = 6 units, b = 6 units.",
                "speech": "Set 1, Question 2 part (iii): equal legs are 6 units each.",
            },
            {
                "label": "TO FIND",
                "text": "Exact hypotenuse c and its 1-decimal place bounds.",
                "speech": "Find exact c and its 1-decimal place bounds.",
            },
            {
                "label": "FORMULA",
                "text": "c² = 2a²  ==>  c = √(2a²).",
                "speech": "Formula: c squared equals 2 a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 2 × 6² = 2 × 36 = 72  ==>  c = √72 units.",
                "speech": "Substitute a equals 6: c squared equals 2 times 36, which is 72. So c equals root 72.",
            },
            {
                "label": "STEP 2 (BOUNDS)",
                "text": "8.4² = 70.56 < 72  and  8.5² = 72.25 > 72.",
                "speech": "For 1-decimal bounds: 8.4 squared is 70.56, and 8.5 squared is 72.25.",
            },
            {
                "label": "ANSWER",
                "text": "Exact hypotenuse c = √72 units (6√2), and 8.4 < √72 < 8.5.",
                "speech": "Final answer: c equals root 72 units, lying between 8.4 and 8.5.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 1 Q2(iv)",
        "title": "9. Set 1 Q2(iv): Equal Legs a = 8 cm -> Find Hypotenuse",
        "subtitle": "Question: Find the hypotenuse of an isosceles right triangle with equal sides 8 units (and 1-dec bounds).",
        "diag": {"type": "multi_triangles_3d", "items": [{"a": 8, "b": 8, "c": "√128 (11.3..11.4)"}]},
        "rows": [
            {
                "label": "GIVEN",
                "text": "An isosceles right triangle with equal legs a = 8 units, b = 8 units.",
                "speech": "Set 1, Question 2 part (iv): equal legs are 8 units each.",
            },
            {
                "label": "TO FIND",
                "text": "Exact hypotenuse c and its 1-decimal place bounds.",
                "speech": "Find exact c and its 1-decimal place bounds.",
            },
            {
                "label": "FORMULA",
                "text": "c² = 2a²  ==>  c = √(2a²).",
                "speech": "Formula: c squared equals 2 a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 2 × 8² = 2 × 64 = 128  ==>  c = √128 units.",
                "speech": "Substitute a equals 8: c squared equals 2 times 64, which is 128. So c equals root 128.",
            },
            {
                "label": "STEP 2 (BOUNDS)",
                "text": "11.3² = 127.69 < 128  and  11.4² = 129.96 > 128.",
                "speech": "Check 1-decimal bounds: 11.3 squared is 127.69, and 11.4 squared is 129.96.",
            },
            {
                "label": "ANSWER",
                "text": "Exact hypotenuse c = √128 units (8√2), and 11.3 < √128 < 11.4.",
                "speech": "Final answer: c equals root 128 units, lying between 11.3 and 11.4.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 1 Q2(v)",
        "title": "10. Set 1 Q2(v): Equal Legs a = 9 cm -> Find Hypotenuse",
        "subtitle": "Question: Find the hypotenuse of an isosceles right triangle with equal sides 9 units (and 1-dec bounds).",
        "diag": {"type": "right_tri_card", "w": 9, "h": 9, "lblA": "9", "lblB": "9", "lblC": "c = √162", "eq": "c² = 2 × 9² = 162", "showSquares": True, "note": "12.7 < √162 < 12.8"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "An isosceles right triangle with equal legs a = 9 units, b = 9 units.",
                "speech": "Set 1, Question 2 part (v): equal legs are 9 units each.",
            },
            {
                "label": "TO FIND",
                "text": "Exact hypotenuse c and its 1-decimal place bounds.",
                "speech": "Find exact c and its 1-decimal place bounds.",
            },
            {
                "label": "FORMULA",
                "text": "c² = 2a²  ==>  c = √(2a²).",
                "speech": "Formula: c squared equals 2 a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 2 × 9² = 2 × 81 = 162  ==>  c = √162 units.",
                "speech": "Substitute a equals 9: c squared equals 2 times 81, which is 162. So c equals root 162.",
            },
            {
                "label": "STEP 2 (BOUNDS)",
                "text": "12.7² = 161.29 < 162  and  12.8² = 163.84 > 162.",
                "speech": "Check 1-decimal bounds: 12.7 squared is 161.29, and 12.8 squared is 163.84.",
            },
            {
                "label": "ANSWER",
                "text": "Exact hypotenuse c = √162 units (9√2), and 12.7 < √162 < 12.8.",
                "speech": "Final answer: c equals root 162 units, lying between 12.7 and 12.8.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 1 Q3",
        "title": "11. Set 1 Q3: Hypotenuse c = 10 -> Find Equal Leg a",
        "subtitle": "Question: An isosceles right triangle has hypotenuse 10 units. Find its two equal sides!",
        "diag": {"type": "halving_tilted"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Isosceles right triangle with hypotenuse c = 10 units and equal legs = a.",
                "speech": "Set 1, Question 3: this time we are given the hypotenuse c equals 10 units, and both legs are equal to a.",
            },
            {
                "label": "TO FIND",
                "text": "The length of each equal side a (exact and approximate).",
                "speech": "We need to find the length of each equal side a.",
            },
            {
                "label": "FORMULA",
                "text": "c² = 2a²  ==>  a² = c² / 2  (halving the square on the hypotenuse!).",
                "speech": "Since c squared equals 2 a squared, a squared equals c squared divided by 2!",
            },
            {
                "label": "STEP 1 (SQUARE c)",
                "text": "a² = 10² / 2 = 100 / 2 = 50 sq units.",
                "speech": "Substitute c equals 10: 10 squared is 100, and half of 100 is 50! So a squared equals 50.",
            },
            {
                "label": "STEP 2 (BOUNDS)",
                "text": "a = √50. Note: 7.07² = 49.9849 < 50  and  7.08² = 50.1264 > 50.",
                "speech": "Therefore a equals root 50. Since 7 squared is 49, root 50 is just above 7 — approximately 7.07!",
            },
            {
                "label": "ANSWER",
                "text": "Each equal side a = √50 units (5√2 ≈ 7.07 units).",
                "speech": "Final answer: each equal leg has exact length root 50 units, or approximately 7.07 units.",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.3 • General Solution",
        "title": "12. General Formula: SQVU = 2 × PQRS (c² = 2a²)",
        "subtitle": "Proving c² = 2a² for ANY equal leg length a using squares PQRS and SQVU.",
        "diag": {"type": "diag_square_3d"},
        "rows": [
            {
                "label": "IDEA",
                "text": "Consider any right isosceles triangle ΔPQS with legs PQ = PS = a and hypotenuse QS = c.",
                "speech": "Let us generalise this for any leg length a! Take right isosceles triangle PQS with legs a and hypotenuse c.",
            },
            {
                "label": "TWO SQUARES",
                "text": "Build square PQRS on leg a (Area = a²) and square SQVU on hypotenuse c (Area = c²).",
                "speech": "Build square PQRS on leg a with area a squared, and square SQVU on hypotenuse c with area c squared.",
            },
            {
                "label": "WHY IT WORKS",
                "text": "Since QS is the diagonal of PQRS, Area(SQVU) = 2 × Area(PQRS) by Sec 2.1.",
                "speech": "Because QS is the diagonal of square PQRS, Area of SQVU is always double the Area of PQRS.",
            },
            {
                "label": "GENERAL FORMULA",
                "text": "c² = 2a²  ==>  c = a√2,  and inversely  a = √(c² / 2) = c / √2.",
                "speech": "Thus c squared equals 2 a squared, giving c equals a root 2, and inversely a equals root of c squared over 2.",
            },
            {
                "label": "EXAM TIP",
                "text": "Always write 'c² = 2a²' first — it works both forward (find c) and backward (find a)!",
                "speech": "Exam tip: write c squared equals 2 a squared at the start of every isosceles right triangle problem!",
            },
        ],
    },
    {
        "mode": "EXAMPLE",
        "section": "Sec 2.3 • Worked Example 1",
        "title": "13. Example 1: Equal Sides 12 cm -> Hypotenuse Bounds",
        "subtitle": "Textbook Example: Legs = 12 cm. Find exact hypotenuse and integer bounds.",
        "diag": {"type": "right_tri_card", "w": 12, "h": 12, "lblA": "12 cm", "lblB": "12 cm", "lblC": "c = √288", "eq": "c² = 2 × 12² = 288", "showSquares": True, "note": "16 < √288 < 17"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Isosceles right triangle with equal legs a = 12 cm.",
                "speech": "Worked Example 1 from page 40: an isosceles right triangle has equal sides of 12 centimetres.",
            },
            {
                "label": "TO FIND",
                "text": "Length of hypotenuse c and the two consecutive integers around c.",
                "speech": "Find the hypotenuse c and the two consecutive integers between which it lies.",
            },
            {
                "label": "FORMULA",
                "text": "c² = 2a²  ==>  c = √(2a²).",
                "speech": "Using the formula c squared equals 2 a squared.",
            },
            {
                "label": "STEP 1 (CALCULATE)",
                "text": "c² = 2 × 12² = 2 × 144 = 288  ==>  c = √288 cm.",
                "speech": "Substitute a equals 12: 12 squared is 144, and 2 times 144 is 288! So c equals root 288 centimetres.",
            },
            {
                "label": "STEP 2 (INTEGER BOUNDS)",
                "text": "16² = 256 < 288  and  17² = 289 > 288  ==>  16 < √288 < 17!",
                "speech": "Notice 16 squared is 256 and 17 squared is 289! Since 288 is just 1 shy of 289, root 288 is between 16 and 17, very close to 17!",
            },
            {
                "label": "ANSWER",
                "text": "Exact hypotenuse c = √288 cm (12√2 cm), lying between 16 cm and 17 cm.",
                "speech": "Final answer: c equals root 288 centimetres, lying between 16 and 17 centimetres.",
            },
        ],
    },
    {
        "mode": "EXAMPLE",
        "section": "Sec 2.3 • Worked Example 2",
        "title": "14. Example 2: Hypotenuse √72 cm -> Find Equal Side a",
        "subtitle": "Textbook Example: An isosceles right triangle has hypotenuse √72 cm. Find its equal sides!",
        "diag": {"type": "sqrt2_zoom_3d"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Isosceles right triangle with hypotenuse c = √72 cm.",
                "speech": "Worked Example 2 from page 41: an isosceles right triangle has hypotenuse root 72 centimetres.",
            },
            {
                "label": "TO FIND",
                "text": "The length of each equal side a (in cm).",
                "speech": "Find the length of each equal side a.",
            },
            {
                "label": "FORMULA",
                "text": "c² = 2a²  ==>  a² = c² / 2.",
                "speech": "Formula: a squared equals c squared divided by 2.",
            },
            {
                "label": "STEP 1 (SQUARE c)",
                "text": "Since c = √72, we have c² = (√72)² = 72 sq cm.",
                "speech": "Since c equals root 72, c squared is simply 72!",
            },
            {
                "label": "STEP 2 (HALVE & ROOT)",
                "text": "a² = 72 / 2 = 36  ==>  a = √36 = 6 cm.",
                "speech": "Divide 72 by 2 to get a squared equals 36. Taking the square root gives a equals 6 centimetres!",
            },
            {
                "label": "ANSWER",
                "text": "Each equal side of the triangle has length a = 6 cm.",
                "speech": "Final answer: each equal side of the triangle is exactly 6 centimetres!",
            },
        ],
    },
]

PART_3_SLIDES = [
    {
        "mode": "CONCEPT",
        "section": "Sec 2.4 • Combining Two Squares",
        "title": "1. Śulba-Sūtra 1.12 & 2.1: Combining Two Different Squares",
        "subtitle": "What if the two legs a and b are DIFFERENT? How do we merge two squares into ONE?",
        "diag": {"type": "area_4x_3d", "side": 3},
        "rows": [
            {
                "label": "IDEA",
                "text": "In Sec 2.1 we combined two EQUAL squares (a = b). Now suppose we have two DIFFERENT squares: a² and b²!",
                "speech": "In Section 2.1 we combined two equal squares. Now comes the big leap in Section 2.4: how do we combine two DIFFERENT squares of areas a squared and b squared into one single square?",
            },
            {
                "label": "SANSKRIT VERSE 1.12",
                "text": "Baudhāyana Śulba-Sūtra 1.12: In any right triangle, square on diagonal = sum of squares on both sides.",
                "speech": "Baudhāyana stated this in Śulba-Sūtra Verse 1.12: the area of the square on the diagonal of a rectangle equals the sum of the areas of the squares on its two sides!",
            },
            {
                "label": "CONSTRUCTION 2.1",
                "text": "Verse 2.1 shows how to geometrically cut and merge a² and b² into one square of area a² + b².",
                "speech": "And in Verse 2.1, Baudhāyana gave an ingenious geometric dissection to cut a small square and a big square and reassemble them into one square!",
            },
            {
                "label": "EXAMPLE CHECK",
                "text": "If a = 3 and b = 4, Areas are 9 and 16. Sum = 9 + 16 = 25 = 5²! So the new side is 5.",
                "speech": "Check with 3 and 4: 3 squared is 9, 4 squared is 16. 9 plus 16 equals 25, which is 5 squared!",
            },
            {
                "label": "EXAM TIP",
                "text": "Area(Square on c) = Area(Square on a) + Area(Square on b), i.e. c² = a² + b².",
                "speech": "Remember: combining two squares always adds their areas, never their side lengths!",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.4 • Dissection Proof (Part 1)",
        "title": "2. Baudhāyana Dissection Proof (Construction T, U, V, W, X)",
        "subtitle": "Setting up the overlapping squares of sides a and b and marking length (b − a).",
        "diag": {"type": "baudhayana_dissect", "phase": 1},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Square PQRS of side a (area a²) placed inside the corner of square PTUV of side b (area b², b > a).",
                "speech": "Let us see Baudhāyana's dissection proof! Place the small square PQRS of side a inside the corner of the larger square PTUV of side b.",
            },
            {
                "label": "REMAINING LENGTH",
                "text": "Along PT, PQ = a, so QT = b − a. Mark W on UV such that UW = a (so WV = b − a).",
                "speech": "Since PT has length b and PQ has length a, the remaining segment QT has length b minus a. Similarly, mark W on UV so UW equals a.",
            },
            {
                "label": "TWO CUTS",
                "text": "Draw straight cuts from S to W (SW) and from Q to X/W? Specifically cut along QX and SX!",
                "speech": "Now mark point X on UV (wait: along TV/UV) and make two straight cuts to carve out two identical right triangles of legs a and b!",
            },
            {
                "label": "TRIANGLE DIMENSIONS",
                "text": "Each cut right triangle has shorter leg = a, longer leg = b, and hypotenuse = c.",
                "speech": "Each of the two cut-off right triangles has legs a and b, and hypotenuse c.",
            },
            {
                "label": "EXAM TIP",
                "text": "Total area before cutting = a² + b². Moving pieces without overlap preserves exact total area!",
                "speech": "Exam tip: cutting and sliding pieces never changes the total area, which stays equal to a squared plus b squared.",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.4 • Dissection Proof (Part 2)",
        "title": "3. Baudhāyana Proof (Angles x + (90° − x) = 90° & c²)",
        "subtitle": "Proving the reassembled figure is a true square of side c and area a² + b²!",
        "diag": {"type": "baudhayana_angles_3d"},
        "rows": [
            {
                "label": "ROTATE & SLIDE",
                "text": "Slide/rotate the 2 cut triangles of legs (a, b) into the empty corners on the opposite sides.",
                "speech": "Now slide and rotate the two cut right triangles into the open corners of the remaining L-shaped region!",
            },
            {
                "label": "EQUAL SIDES",
                "text": "All 4 outer boundary edges of the new tilted shape are hypotenuses of congruent triangles -> all = c!",
                "speech": "Look at the new tilted boundary: every single one of its 4 sides is the hypotenuse of a congruent right triangle, so all 4 sides have length c!",
            },
            {
                "label": "90° CORNER PROOF",
                "text": "Let the acute angles of the right triangle be x and (90° − x). At each corner: x + (90° − x) = 90°!",
                "speech": "Why are all 4 corners 90 degrees? Call the acute angles x and 90 minus x. At every corner, those two angles meet to form x plus 90 minus x, which is 90 degrees!",
            },
            {
                "label": "AREA EQUATION",
                "text": "New shape is a square of side c (Area = c²). Original area was a² + b²  ==>  c² = a² + b²!",
                "speech": "Four equal sides c and four 90 degree angles mean it is a true square of area c squared! Since no paper was lost, c squared equals a squared plus b squared!",
            },
            {
                "label": "EXAM TIP",
                "text": "Always write the angle sum 'x + (90° − x) = 90°' to prove the tilted figure is a square.",
                "speech": "In your exam, writing x plus 90 minus x equals 90 degrees is the key step that proves it is a square!",
            },
        ],
    },
    {
        "mode": "ACTIVITY",
        "section": "Sec 2.4 • Paper Activity",
        "title": "4. Paper Activity: 2 Cuts → 3 Pieces Covering c²",
        "subtitle": "Hands-on dissection: cut two paper squares with just 2 straight cuts to cover the hypotenuse square!",
        "diag": {"type": "paper_double_8"},
        "rows": [
            {
                "label": "SETUP",
                "text": "Cut out 2 paper squares of sides a and b (with b > a), and place them side-by-side along the base.",
                "speech": "Let us do the Paper Activity on page 45! Cut two squares of sides a and b and place them side by side.",
            },
            {
                "label": "MARK CUT POINT",
                "text": "From the left edge, mark a point at distance b (same as the big square's side) along the bottom.",
                "speech": "Along the combined bottom edge of length a plus b, mark a point at distance b from the left corner.",
            },
            {
                "label": "MAKE 2 CUTS",
                "text": "Draw 2 straight cuts from that mark up to the top-left corner and top-right corner -> 3 pieces!",
                "speech": "Make just two straight cuts from that mark to the top-left and top-right corners. You now have 3 puzzle pieces!",
            },
            {
                "label": "REASSEMBLE",
                "text": "Swing the two outer right-triangles upward! All 3 pieces lock together into 1 square of side c!",
                "speech": "Rotate the two outer triangles upward! All three pieces lock together seamlessly to form one single square of side c!",
            },
            {
                "label": "EXAM TIP",
                "text": "This 3-piece Perigal/Baudhāyana dissection visually proves Area(c²) = Area(a²) + Area(b²).",
                "speech": "Fun fact: this 3-piece puzzle is one of the cleanest visual proofs of the Baudhāyana-Pythagoras theorem!",
            },
        ],
    },
    {
        "mode": "CONCEPT",
        "section": "Sec 2.4 • Theorem & History",
        "title": "5. The Baudhāyana-Pythagoras Theorem & 3-4-5 Example",
        "subtitle": "a² + b² = c² • History: Baudhāyana (c. 800 BCE) & Pythagoras (c. 500 BCE).",
        "diag": {"type": "right_tri_card", "w": 3, "h": 4, "lblA": "a = 3", "lblB": "b = 4", "lblC": "c = 5", "eq": "3² + 4² = 9 + 16 = 25 = 5²", "showSquares": True, "note": "Classic 3-4-5 Right Triangle"},
        "rows": [
            {
                "label": "THEOREM",
                "text": "In ANY right-angled triangle with legs a, b and hypotenuse c:  a² + b² = c².",
                "speech": "Here is the crown jewel of the chapter: in any right-angled triangle with legs a and b and hypotenuse c, a squared plus b squared equals c squared!",
            },
            {
                "label": "HISTORY",
                "text": "Known in India from Baudhāyana's Śulba-Sūtras (c. 800 BCE) and in Greece via Pythagoras (c. 500 BCE).",
                "speech": "History note: Baudhāyana recorded this in India around 800 BCE for sacred altar geometry, and Pythagoras studied it in Greece around 500 BCE.",
            },
            {
                "label": "CONVERSE ALSO TRUE",
                "text": "If a² + b² = c² for three sides of a triangle, then the angle opposite c MUST be 90°!",
                "speech": "And the converse is also true: if a squared plus b squared equals c squared, then the triangle is guaranteed to be right-angled!",
            },
            {
                "label": "3-4-5 EXAMPLE",
                "text": "Legs a = 3, b = 4:  3² + 4² = 9 + 16 = 25 = 5²  ==>  Hypotenuse c = 5 units!",
                "speech": "Classic 3-4-5 example: 3 squared plus 4 squared is 9 plus 16 equals 25, which is 5 squared. So c equals 5!",
            },
            {
                "label": "EXAM TIP",
                "text": "Hypotenuse c is ALWAYS the side opposite the 90° angle (and always the longest side!).",
                "speech": "Exam tip: before substituting, always double-check which side is opposite the 90 degree angle — that side alone is c!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q1",
        "title": "6. Set 2 Q1: Legs 5 cm & 12 cm -> Find Hypotenuse",
        "subtitle": "Question: Find the hypotenuse of a right triangle with legs 5 cm and 12 cm.",
        "diag": {"type": "triples_tower_3d", "items": [{"a": 5, "b": 12, "c": 13, "note": "5² + 12² = 25 + 144 = 169 = 13²"}]},
        "rows": [
            {
                "label": "GIVEN",
                "text": "A right-angled triangle with perpendicular legs a = 5 cm and b = 12 cm.",
                "speech": "Figure it Out Set 2, Question 1: we are given a right triangle with legs a equals 5 centimetres and b equals 12 centimetres.",
            },
            {
                "label": "TO FIND",
                "text": "The length of the hypotenuse c (in cm).",
                "speech": "We need to find the length of the hypotenuse c.",
            },
            {
                "label": "FORMULA",
                "text": "By Baudhāyana-Pythagoras Theorem:  c² = a² + b².",
                "speech": "By the Baudhāyana-Pythagoras Theorem: c squared equals a squared plus b squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 5² + 12² = 25 + 144.",
                "speech": "Substitute a equals 5 and b equals 12: c squared equals 5 squared plus 12 squared, which is 25 plus 144.",
            },
            {
                "label": "STEP 2 (ADD & ROOT)",
                "text": "c² = 169  ==>  c = √169 = 13 cm.",
                "speech": "25 plus 144 equals 169. Taking the square root of 169 gives c equals 13!",
            },
            {
                "label": "ANSWER",
                "text": "The hypotenuse of the right triangle is c = 13 cm.",
                "speech": "Final answer: the hypotenuse of the right triangle is 13 centimetres.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q2",
        "title": "7. Set 2 Q2: Leg 8 cm & Hypotenuse 17 cm -> Find Other Leg",
        "subtitle": "Question: A right triangle has hypotenuse 17 cm and one leg 8 cm. Find the other leg.",
        "diag": {"type": "right_tri_card", "w": 8, "h": 15, "lblA": "a = 8 cm", "lblB": "b = ?", "lblC": "c = 17 cm", "eq": "b² = 17² - 8² = 289 - 64 = 225", "showSquares": True, "note": "b = √225 = 15 cm"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Right-angled triangle with hypotenuse c = 17 cm and one leg a = 8 cm.",
                "speech": "Set 2, Question 2: careful! Here we are given the hypotenuse c equals 17 centimetres and one leg a equals 8 centimetres.",
            },
            {
                "label": "TO FIND",
                "text": "The length of the other leg b (in cm).",
                "speech": "We must find the length of the other leg b.",
            },
            {
                "label": "FORMULA",
                "text": "a² + b² = c²  ==>  b² = c² − a².",
                "speech": "Rearranging the theorem: b squared equals c squared minus a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "b² = 17² − 8² = 289 − 64.",
                "speech": "Substitute c equals 17 and a equals 8: 17 squared is 289, and 8 squared is 64.",
            },
            {
                "label": "STEP 2 (SUBTRACT & ROOT)",
                "text": "b² = 225  ==>  b = √225 = 15 cm.",
                "speech": "289 minus 64 equals 225. The square root of 225 is 15!",
            },
            {
                "label": "ANSWER",
                "text": "The length of the other leg is b = 15 cm (8-15-17 triple!).",
                "speech": "Final answer: the other leg is 15 centimetres, forming the famous 8-15-17 triple!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q3",
        "title": "8. Set 2 Q3: Construct 3× and 5× Area Squares (Verse 1.10)",
        "subtitle": "Question: Given a unit square (Area = 1), construct squares of Area = 3 and Area = 5!",
        "diag": {"type": "doubling_seq_3d"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "A starting unit square of side 1 unit and Area = 1 sq unit.",
                "speech": "Set 2, Question 3: starting from a unit square of side 1, how do we construct squares of area 3 and area 5? Baudhāyana gave this in Verse 1.10!",
            },
            {
                "label": "TO FIND",
                "text": "Geometric constructions for a square of Area = 3 (side √3) and Area = 5 (side √5).",
                "speech": "We need to construct sides of length root 3 and root 5 using right triangles.",
            },
            {
                "label": "FOR AREA = 3",
                "text": "First build a 2× square (side √2). Now draw a right triangle with legs √2 and 1!",
                "speech": "For Area 3: first get side root 2 from the diagonal of the unit square. Now build a right triangle with legs root 2 and 1!",
            },
            {
                "label": "VERIFY AREA = 3",
                "text": "Hypotenuse c² = (√2)² + 1² = 2 + 1 = 3  ==>  c = √3. Square on c has Area = 3!",
                "speech": "Its hypotenuse squared is root 2 squared plus 1 squared, which is 2 plus 1 equals 3! So the square on this hypotenuse has area 3!",
            },
            {
                "label": "FOR AREA = 5",
                "text": "Take a rectangle of sides 2 and 1. Diagonal c² = 2² + 1² = 4 + 1 = 5  ==>  c = √5!",
                "speech": "For Area 5: even simpler! Take a 2 by 1 rectangle. Its diagonal squared is 2 squared plus 1 squared, which is 4 plus 1 equals 5!",
            },
            {
                "label": "ANSWER",
                "text": "Legs (√2, 1) give √3 (Area 3); legs (2, 1) give √5 (Area 5)!",
                "speech": "Final answer: legs root 2 and 1 build the 3-times square, and legs 2 and 1 build the 5-times square!",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q4(i)",
        "title": "9. Set 2 Q4(i): Legs 5 & 7 -> Find Unknown Side",
        "subtitle": "Question: Find the unknown hypotenuse c in a right triangle with legs 5 and 7.",
        "diag": {"type": "multi_triangles_3d", "items": [{"a": 5, "b": 7, "c": "√74"}]},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Right-angled triangle with legs a = 5 units and b = 7 units.",
                "speech": "Set 2, Question 4 part (i): we have a right triangle with legs 5 and 7.",
            },
            {
                "label": "TO FIND",
                "text": "The hypotenuse c (exact value and 1-decimal estimate).",
                "speech": "We need to find the hypotenuse c.",
            },
            {
                "label": "FORMULA",
                "text": "c² = a² + b².",
                "speech": "Formula: c squared equals a squared plus b squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 5² + 7² = 25 + 49.",
                "speech": "Substitute 5 and 7: 5 squared is 25, and 7 squared is 49.",
            },
            {
                "label": "STEP 2 (SUM & ROOT)",
                "text": "c² = 74  ==>  c = √74 units (note 8.6² = 73.96, so c ≈ 8.6).",
                "speech": "25 plus 49 equals 74. So c equals root 74, which is very close to 8.6!",
            },
            {
                "label": "ANSWER",
                "text": "Hypotenuse c = √74 units (≈ 8.6 units).",
                "speech": "Final answer: c equals root 74 units.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q4(ii)",
        "title": "10. Set 2 Q4(ii): Legs 8 & 12 -> Find Unknown Side",
        "subtitle": "Question: Find the unknown hypotenuse c in a right triangle with legs 8 and 12.",
        "diag": {"type": "right_tri_card", "w": 8, "h": 12, "lblA": "8", "lblB": "12", "lblC": "c = √208", "eq": "c² = 8² + 12² = 208", "showSquares": True, "note": "14.4 < √208 < 14.5"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Right-angled triangle with legs a = 8 units and b = 12 units.",
                "speech": "Set 2, Question 4 part (ii): legs are 8 and 12.",
            },
            {
                "label": "TO FIND",
                "text": "The hypotenuse c (exact value).",
                "speech": "Find the hypotenuse c.",
            },
            {
                "label": "FORMULA",
                "text": "c² = a² + b².",
                "speech": "Formula: c squared equals a squared plus b squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 8² + 12² = 64 + 144.",
                "speech": "Substitute 8 and 12: 8 squared is 64, and 12 squared is 144.",
            },
            {
                "label": "STEP 2 (SUM & ROOT)",
                "text": "c² = 208  ==>  c = √208 = 4√13 units (≈ 14.42).",
                "speech": "64 plus 144 equals 208. So c equals root 208, or approximately 14.42.",
            },
            {
                "label": "ANSWER",
                "text": "Hypotenuse c = √208 units (4√13 ≈ 14.42 units).",
                "speech": "Final answer: c equals root 208 units.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q4(iii)",
        "title": "11. Set 2 Q4(iii): Leg 9 & Hypotenuse 15 -> Find Other Leg",
        "subtitle": "Question: Find the unknown leg b in a right triangle with a = 9 and hypotenuse c = 15.",
        "diag": {"type": "triples_tower_3d", "items": [{"a": 9, "b": 12, "c": 15, "note": "3×(3, 4, 5) = (9, 12, 15)"}]},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Right-angled triangle with leg a = 9 units and hypotenuse c = 15 units.",
                "speech": "Set 2, Question 4 part (iii): one leg is 9 and the hypotenuse is 15.",
            },
            {
                "label": "TO FIND",
                "text": "The unknown leg b.",
                "speech": "Find the unknown leg b.",
            },
            {
                "label": "FORMULA",
                "text": "b² = c² − a².",
                "speech": "Since we are finding a leg, b squared equals c squared minus a squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "b² = 15² − 9² = 225 − 81.",
                "speech": "15 squared is 225, and 9 squared is 81.",
            },
            {
                "label": "STEP 2 (SUBTRACT & ROOT)",
                "text": "b² = 144  ==>  b = √144 = 12 units.",
                "speech": "225 minus 81 equals 144, and the square root of 144 is 12!",
            },
            {
                "label": "ANSWER",
                "text": "The unknown leg is b = 12 units (Notice 9-12-15 is 3 × (3-4-5)!).",
                "speech": "Final answer: the unknown leg is 12 units! Notice 9, 12, 15 is just 3 times the 3-4-5 triple.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q4(iv)",
        "title": "12. Set 2 Q4(iv): Legs 7 & 12 -> Find Unknown Side",
        "subtitle": "Question: Find the unknown hypotenuse c in a right triangle with legs 7 and 12.",
        "diag": {"type": "right_tri_card", "w": 7, "h": 12, "lblA": "7", "lblB": "12", "lblC": "c = √193", "eq": "c² = 7² + 12² = 193", "showSquares": True, "note": "13.8 < √193 < 13.9"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Right-angled triangle with legs a = 7 units and b = 12 units.",
                "speech": "Set 2, Question 4 part (iv): legs are 7 and 12.",
            },
            {
                "label": "TO FIND",
                "text": "The hypotenuse c.",
                "speech": "Find the hypotenuse c.",
            },
            {
                "label": "FORMULA",
                "text": "c² = a² + b².",
                "speech": "Formula: c squared equals a squared plus b squared.",
            },
            {
                "label": "STEP 1 (SUBSTITUTE)",
                "text": "c² = 7² + 12² = 49 + 144.",
                "speech": "7 squared is 49, and 12 squared is 144.",
            },
            {
                "label": "STEP 2 (SUM & ROOT)",
                "text": "c² = 193  ==>  c = √193 units (≈ 13.89).",
                "speech": "49 plus 144 equals 193. So c equals root 193, approximately 13.89.",
            },
            {
                "label": "ANSWER",
                "text": "Hypotenuse c = √193 units (≈ 13.89 units).",
                "speech": "Final answer: c equals root 193 units.",
            },
        ],
    },
    {
        "mode": "EXERCISE",
        "section": "Figure it Out • Set 2 Q4(v)",
        "title": "13. Set 2 Q4(v): Legs 1.5 & 3.5 -> Find Unknown Side",
        "subtitle": "Question: Find the unknown hypotenuse c in a right triangle with decimal legs 1.5 and 3.5.",
        "diag": {"type": "sqrt2_zoom_3d"},
        "rows": [
            {
                "label": "GIVEN",
                "text": "Right-angled triangle with decimal legs a = 1.5 units and b = 3.5 units.",
                "speech": "Set 2, Question 4 part (v): here the legs are decimals, 1.5 and 3.5!",
            },
            {
                "label": "TO FIND",
                "text": "The hypotenuse c (exact and decimal).",
                "speech": "We need to find the hypotenuse c.",
            },
            {
                "label": "FORMULA",
                "text": "c² = a² + b².",
                "speech": "Formula: c squared equals a squared plus b squared.",
            },
            {
                "label": "STEP 1 (SQUARE DECIMALS)",
                "text": "1.5² = 2.25  and  3.5² = 12.25.",
                "speech": "Square each decimal carefully: 1.5 squared is 2.25, and 3.5 squared is 12.25.",
            },
            {
                "label": "STEP 2 (SUM & ROOT)",
                "text": "c² = 2.25 + 12.25 = 14.50  ==>  c = √14.5 units (≈ 3.81).",
                "speech": "Add them: 2.25 plus 12.25 equals 14.5! So c equals root 14.5, which is about 3.81.",
            },
            {
                "label": "ANSWER",
                "text": "Hypotenuse c = √14.5 units (or √(29/2) ≈ 3.81 units).",
                "speech": "Final answer: c equals root 14.5 units.",
            },
        ],
    },
]
