"""
Class 7 Maths (Ganita Prakash Part-II) — Chapter 3: Finding Common Ground
Parts 1..3 Slide Definitions (100% textbook coverage pp. 47-54, >= 5 rows/slide, ZERO ★ stars on screen)
"""

def row(tag, typ, txt, vo):
    return {"tag": tag, "type": typ, "txt": txt, "vo": vo}

def slide(mode, badge, title, q, hook_vo, rows, diag):
    return {"mode": mode, "badge": badge, "title": title, "q": q, "hook_vo": hook_vo, "rows": rows, "diag": diag}


PARTS_1_3 = [
    # ==================== PART 1: Sec 3.1 HCF, Sameeksha's Tiling, Lekhana's Rice & Jump Jackpot (pp. 47-48) ====================
    {
        "pnum": 1,
        "slug": "maths7_p2_ch3_part1_16x9",
        "slides": [
            slide(
                "CONCEPT", "SEC 3.1 • PP. 47-48 • PYQ",
                "3.1 The Greatest of All: Sameeksha's 12x16 Floor Tiling",
                "Q: Sameeksha's room is 12 ft by 16 ft. She wants the LARGEST whole-foot square tiles that fit without cutting. Find tile size & count. (pp. 47-48)",
                "Welcome to Finding Common Ground! Imagine tiling a 12-foot by 16-foot room with square tiles — how big can each square tile be without cutting?",
                [
                    row("GIVEN", "step", "Room Breadth = 12 ft  |  Room Length = 16 ft  |  Tile = Square (whole feet).", "The room is 12 feet wide and 16 feet long, and we want whole-number square tiles."),
                    row("CONDITION", "formula", "Tile side must divide BOTH 12 and 16 -> it must be a COMMON FACTOR!", "For square tiles to fit both walls cleanly, the tile side must be a factor of both 12 and 16."),
                    row("LIST FACTORS", "step", "Factors of 12: 1, 2, 3, 4, 6, 12  |  Factors of 16: 1, 2, 4, 8, 16.", "Listing factors: 12 has 1, 2, 3, 4, 6, 12; 16 has 1, 2, 4, 8, 16."),
                    row("COMMON & HCF", "formula", "Common Factors = {1, 2, 4}  =>  Highest Common Factor (HCF / GCD) = 4 ft!", "Common factors are 1, 2, and 4. The largest is 4 feet — that is the HCF!"),
                    row("ANSWER", "ans", "Tile Size = 4 ft x 4 ft  |  Tiles = (12/4) x (16/4) = 3 x 4 = 12 tiles! (Fractional: any size possible? No, still 4 ft max!)", "So she needs 4-foot tiles, and 3 times 4 equals 12 tiles!"),
                ],
                {"type": "p2c3_p1_s1_sameeksha_tiling"}
            ),
            slide(
                "EXAMPLE", "SEC 3.1 • P. 48 • RICE BAGS",
                "p. 48: Lekhana's 84 kg & 108 kg Rice Bags",
                "Q: Lekhana bought 84 kg and 108 kg of rice from two farms. She wants equal whole-kg bags (one farm per bag) using as few bags as possible. Find bag weight. (p. 48)",
                "",
                [
                    row("GIVEN", "step", "Farm 1 Rice = 84 kg  |  Farm 2 Rice = 108 kg.", "Lekhana has 84 kg from one farm and 108 kg from the other."),
                    row("FACTORS OF 84", "step", "1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42, 84.", "Factors of 84 go from 1 up to 84."),
                    row("FACTORS OF 108", "step", "1, 2, 3, 4, 6, 9, 12, 18, 27, 36, 54, 108.", "Factors of 108 go from 1 up to 108."),
                    row("COMMON & HCF", "formula", "Common Factors = {1, 2, 3, 4, 6, 12}  =>  HCF(84, 108) = 12 kg!", "The common factors are 1, 2, 3, 4, 6, and 12 — so the highest is 12 kg!"),
                    row("ANSWER", "ans", "Each bag = 12 kg! (Total bags = 84/12 + 108/12 = 7 + 9 = 16 bags).", "12 kg per bag minimizes the number of bags to 7 plus 9 equals 16!"),
                ],
                {"type": "p2c3_p1_s2_lekhana_rice"}
            ),
            slide(
                "EXERCISE", "JUMP JACKPOT P. 48 • (a)-(b)",
                "p. 48 Jump Jackpot (a) 14 & 30 and (b) 7 & 11",
                "Q: Find the longest jump size from 0 to land on BOTH numbers: (a) 14 and 30, (b) 7 and 11. (p. 48)",
                "",
                [
                    row("RULE", "formula", "Longest jump landing on BOTH a and b = HCF(a, b)!", "Jumpy's jump size must divide both treasure numbers, so the longest jump is their HCF!"),
                    row("PART (a) 14, 30", "step", "Factors of 14: {1, 2, 7, 14}  |  Factors of 30: {1, 2, 3, 5, 6, 10, 15, 30}.", "For 14 and 30, list all factors of each."),
                    row("HCF(14, 30)", "step", "Common Factors = {1, 2}  =>  Longest Jump = 2!", "The highest common factor of 14 and 30 is 2!"),
                    row("PART (b) 7, 11", "step", "Both 7 and 11 are PRIME -> Common Factor = {1} ONLY (Co-prime!).", "For 7 and 11, both are prime, so their only common factor is 1!"),
                    row("ANSWER", "ans", "(a) Longest Jump = 2   |   (b) Longest Jump = 1 (Co-prime!).", "Answers: 2 for (a), and 1 for (b)!"),
                ],
                {"type": "p2c3_p1_s3_jump_ab"}
            ),
            slide(
                "EXERCISE", "JUMP JACKPOT P. 48 • (c)-(d)",
                "p. 48 Jump Jackpot (c) 30 & 50 and (d) 28 & 42",
                "Q: Find the longest jump size from 0 to land on BOTH numbers: (c) 30 and 50, (d) 28 and 42, and explain why it equals HCF. (p. 48)",
                "",
                [
                    row("PART (c) 30, 50", "step", "Factors of 30: {1,2,3,5,6,10,15,30} | Factors of 50: {1,2,5,10,25,50}.", "List the factors of 30 and 50."),
                    row("HCF(30, 50)", "step", "Common Factors = {1, 2, 5, 10}  =>  Longest Jump = 10!", "The greatest common factor of 30 and 50 is 10!"),
                    row("PART (d) 28, 42", "step", "Factors of 28: {1,2,4,7,14,28} | Factors of 42: {1,2,3,6,7,14,21,42}.", "List the factors of 28 and 42."),
                    row("WHY = HCF?", "formula", "Landing on N in k jumps of size j means k x j = N -> j MUST divide BOTH numbers!", "Landing on both numbers means j is a factor of both, so the longest jump is ALWAYS the HCF!"),
                    row("ANSWER", "ans", "(c) Longest Jump = 10   |   (d) Longest Jump = 14 (Exact HCF!).", "Answers: 10 for (c) and 14 for (d)!"),
                ],
                {"type": "p2c3_p1_s4_jump_cd"}
            ),
        ],
    },

    # ==================== PART 2: Primes, Division Method & All Factors (pp. 49-52) ====================
    {
        "pnum": 2,
        "slug": "maths7_p2_ch3_part2_16x9",
        "slides": [
            slide(
                "CONCEPT", "DIVISION METHOD • PP. 49-50 • PYQ",
                "Prime Factorisation: Division Method (105, 30, 1200)",
                "Q: Find the prime factorisation of 105, 30, and 1200 using the division method. (pp. 49-50)",
                "Listing all factors gets slow for big numbers! Let us learn the fast Division Method for Prime Factorisation.",
                [
                    row("WHAT IS PRIME", "step", "A prime > 1 has ONLY 1 and itself as factors (2, 3, 5, 7, 11, ...).", "Primes are the building blocks of all numbers."),
                    row("105 & 30", "step", "105 ÷ 3 = 35, 35 ÷ 5 = 7 => 3x5x7  |  30 ÷ 2 = 15, 15 ÷ 3 = 5 => 2x3x5.", "Divide 105 by 3 to get 35, then by 5 to get 7! So 105 = 3 x 5 x 7."),
                    row("LADDER 1200", "formula", "1200 -> ÷2: 600 -> ÷2: 300 -> ÷2: 150 -> ÷2: 75 -> ÷3: 25 -> ÷5: 5!", "For 1200, keep dividing by the smallest prime: four 2s, one 3, and two 5s!"),
                    row("CHECK PRODUCT", "step", "2 x 2 x 2 x 2 x 3 x 5 x 5 = 16 x 3 x 25 = 1200!", "Multiply them back: 16 times 3 times 25 equals 1200!"),
                    row("ANSWER", "ans", "105 = 3 x 5 x 7  |  30 = 2 x 3 x 5  |  1200 = 2^4 x 3 x 5^2.", "The division ladder is clean, fast, and never misses a prime!"),
                ],
                {"type": "p2c3_p2_s1_div_method"}
            ),
            slide(
                "CONCEPT", "SUBPARTS • PP. 50-51",
                "Factors From Prime Factorisation (840 & 225)",
                "Q: Check if 28, 14, 2x2x2, and 3x3x3 are factors of 840 (= 2^3 x 3 x 5 x 7). Also list all factors of 225. (pp. 50-51)",
                "",
                [
                    row("840 PRIMES", "step", "840 = 2 x 2 x 2 x 3 x 5 x 7.", "Every factor of 840 is just a subpart of its prime factors!"),
                    row("CHECK 840", "formula", "28 = 2x2x7 (YES, x30) | 14 = 2x7 (YES, x60) | 8 = 2x2x2 (YES) | 27 = 3x3x3 (NO — only one 3!).", "28, 14, and 8 are subparts of 840, so YES! 27 needs three 3s, so NO!"),
                    row("FACTORISE 225", "step", "225 = 5 x 5 x 3 x 3.", "Now factorise 225: two 3s and two 5s."),
                    row("ALL SUBPARTS", "step", "1; Primes: 3, 5; Pairs: 9, 15, 25; Triples: 45, 75; All 4: 225.", "Form every subpart systematically: 1, single primes, pairs, triples, and all four!"),
                    row("ANSWER", "ans", "All 9 factors of 225: 1, 3, 5, 9, 15, 25, 45, 75, 225!", "Zero factors missed!"),
                ],
                {"type": "p2c3_p2_s2_840_225"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 51 • (a)-(c)",
                "p. 51 (a)-(c): List All Factors of 90, 105 & 132",
                "Q(a)-(c): List all the factors of: (a) 90, (b) 105, and (c) 132 using prime factorisation. (p. 51)",
                "",
                [
                    row("(a) 90 = 2x3x3x5", "step", "Factors of 90 (12 total): 1, 2, 3, 5, 6, 9, 10, 15, 18, 30, 45, 90.", "90 is 2 x 3 x 3 x 5, giving all 12 subparts from 1 to 90."),
                    row("(b) 105 = 3x5x7", "step", "Factors of 105 (8 total): 1, 3, 5, 7, 15, 21, 35, 105.", "105 is 3 x 5 x 7, giving 8 subparts: 1, 3, 5, 7, 15, 21, 35, 105."),
                    row("(c) 132 PRIMES", "formula", "132 = 2 x 2 x 3 x 11.", "132 factorises to 2 x 2 x 3 x 11."),
                    row("(c) 132 FACTORS", "step", "1, 2, 3, 4, 6, 11, 12, 22, 33, 44, 66, 132 (12 factors!).", "Combine 2, 2, 3, 11 to get all 12 factors of 132!"),
                    row("ANSWER", "ans", "90 (12 factors), 105 (8 factors), 132 (12 factors) — all listed!", "All factors of 90, 105, and 132 verified!"),
                ],
                {"type": "p2c3_p2_s3_90_105_132"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 51 • (d)-(e) & ANSHU",
                "p. 51 (d) 360 (24 Factors), (e) 840 (32) & Anshu's Claim",
                "Q(d)-(e): Find prime factorisations & factor counts of 360 (24) & 840 (32), and test Anshu's conjecture (96 vs 121). (pp. 51-52)",
                "",
                [
                    row("(d) 360", "step", "360 = 2^3 x 3^2 x 5 -> (3+1)(2+1)(1+1) = 4 x 3 x 2 = 24 factors!", "360 is 2 cubed times 3 squared times 5, which has 24 factors!"),
                    row("(e) 840", "step", "840 = 2^3 x 3 x 5 x 7 -> (3+1)(1+1)(1+1)(1+1) = 4x2x2x2 = 32 factors!", "840 has 32 factors!"),
                    row("ANSHU'S CLAIM", "formula", "Conjecture: 'Larger number => longer prime factorisation' -> FALSE!", "Anshu claimed larger numbers always have longer prime factorisations — let us test it!"),
                    row("COUNTEREXAMPLE", "step", "96 = 2x2x2x2x2x3 (6 primes)  vs  121 = 11x11 (only 2 primes!).", "96 is smaller than 121, yet 96 has 6 prime factors while 121 has only 2!"),
                    row("ANSWER", "ans", "360 (24 factors), 840 (32 factors) | Anshu's Conjecture is DISPROVED!", "One counterexample is enough to disprove a conjecture!"),
                ],
                {"type": "p2c3_p2_s4_360_840_anshu"}
            ),
        ],
    },

    # ==================== PART 3: HCF via Prime Factorisation & Min-Power Rule (pp. 52-54) ====================
    {
        "pnum": 3,
        "slug": "maths7_p2_ch3_part3_16x9",
        "slides": [
            slide(
                "EXAMPLE", "EXAMPLES 1-3 • PP. 52-53",
                "Examples 1-3: Common Subparts & Co-Prime HCF (45/75, 112/84, 96/275)",
                "Q: Find common factors & HCF of: Ex 1 (45, 75), Ex 2 (112, 84), Ex 3 (96, 275). (pp. 52-53)",
                "",
                [
                    row("EX 1 (45, 75)", "step", "45 = 3x3x5 | 75 = 3x5x5 -> Common: 1, 3, 5, 3x5=15 -> HCF = 15!", "In Example 1, both share 3 and 5, so common factors are 1, 3, 5, 15; HCF is 15."),
                    row("EX 2 (112, 84)", "step", "112 = 2x2x2x2x7 | 84 = 2x2x3x7 -> Common: 1, 2, 4, 7, 14, 28 -> HCF = 28!", "In Example 2, both share 2, 2, and 7, so HCF is 2 x 2 x 7 = 28!"),
                    row("EX 3 (96, 275)", "formula", "96 = 2^5 x 3  |  275 = 5^2 x 11 -> NO common prime factors!", "In Example 3, 96 and 275 share zero prime factors!"),
                    row("CO-PRIME", "step", "Only common factor = 1  =>  HCF(96, 275) = 1 (Co-prime numbers!).", "So 1 is their only common factor and their HCF!"),
                    row("ANSWER", "ans", "HCF(45, 75) = 15  |  HCF(112, 84) = 28  |  HCF(96, 275) = 1.", "Common subparts give EVERY common factor and the HCF!"),
                ],
                {"type": "p2c3_p3_s1_ex1_2_3"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 53 • (a)-(e)",
                "p. 53 (a)-(e): Common Factors & HCF",
                "Q: Find common factors & HCF of: (a) 50, 60; (b) 140, 275; (c) 77, 725; (d) 370, 592; (e) 81, 243. (p. 53)",
                "",
                [
                    row("(a) 50, 60", "step", "50=2x5x5, 60=2x2x3x5 -> Common: {1, 2, 5, 10} -> HCF = 10.", "For 50 and 60, common primes are 2 and 5, so HCF is 10."),
                    row("(b) 140, 275", "step", "140=2x2x5x7, 275=5x5x11 -> Common: {1, 5} -> HCF = 5.", "For 140 and 275, only 5 is shared, so HCF is 5."),
                    row("(c) 77, 725", "step", "77=7x11, 725=5x5x29 -> Common: {1} -> HCF = 1 (Co-prime!).", "77 and 725 share no primes, so HCF is 1!"),
                    row("(d) & (e)", "step", "(d) 370=2x5x37, 592=2^4x37 -> HCF=74  |  (e) 81=3^4, 243=3^5 -> HCF=81!", "For 370 and 592, HCF is 2 x 37 = 74; for 81 and 243, HCF is 81!"),
                    row("ANSWER", "ans", "HCFs: (a) 10 | (b) 5 | (c) 1 | (d) 74 | (e) 81.", "All five HCFs solved!"),
                ],
                {"type": "p2c3_p3_s2_p53_ae"}
            ),
            slide(
                "EXAMPLE", "EXAMPLES 4-5 • PP. 53-54 • PYQ",
                "Min-Power HCF Shortcut: Ex 4 (30, 72) & Ex 5 (225, 750)",
                "Q: Directly find HCF without listing all factors: Ex 4 (30, 72) and Ex 5 (225, 750). (pp. 53-54)",
                "",
                [
                    row("MIN-POWER RULE", "formula", "HCF = Product of MINIMUM occurrences of each COMMON prime!", "Here is the golden HCF shortcut: take each common prime the MINIMUM number of times it appears!"),
                    row("EX 4 (30, 72)", "step", "30 = 2 x 3 x 5  |  72 = 2x2x2 x 3x3 -> Common: one 2 & one 3.", "30 has one 2 and one 3; 72 has three 2s and two 3s. Take the minimum: one 2 and one 3!"),
                    row("EX 4 HCF", "step", "HCF(30, 72) = 2 x 3 = 6.", "So HCF of 30 and 72 is 6!"),
                    row("EX 5 (225, 750)", "step", "225 = 3x3 x 5x5  |  750 = 2 x 3 x 5x5x5 -> Min: one 3 & two 5s!", "For 225 and 750, minimum is one 3 and two 5s: 3 x 5 x 5 = 75!"),
                    row("ANSWER", "ans", "HCF(30, 72) = 6   |   HCF(225, 750) = 75!", "Minimum-power rule finds HCF in seconds!"),
                ],
                {"type": "p2c3_p3_s3_ex4_ex5"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 54 • Q1(a)-(c)",
                "p. 54 Q1(a)-(c): HCF of (24, 180), (42, 75, 24) & (240, 378)",
                "Q1(a)-(c): Find the HCF of: (a) 24, 180; (b) 42, 75, 24; (c) 240, 378. (p. 54)",
                "",
                [
                    row("(a) 24, 180", "step", "24 = 2^3 x 3  |  180 = 2^2 x 3^2 x 5 -> Min: 2^2 x 3 = 12.", "For 24 and 180: minimum powers give 4 times 3 equals 12."),
                    row("(b) 42, 75, 24", "step", "42 = 2x3x7  |  75 = 3x5^2  |  24 = 2^3x3 -> Only 3 is in ALL 3!", "For 42, 75, and 24: only 3 appears in all three numbers, so HCF is 3!"),
                    row("(c) 240, 378", "step", "240 = 2^4 x 3 x 5  |  378 = 2 x 3^3 x 7.", "Factorise 240 and 378 into primes."),
                    row("(c) MIN POWERS", "formula", "Common primes in 240 & 378: one 2 and one 3 => 2 x 3 = 6.", "Minimum common powers: one 2 and one 3, giving 6."),
                    row("ANSWER", "ans", "(a) HCF = 12   |   (b) HCF = 3   |   (c) HCF = 6.", "Answers: 12, 3, and 6!"),
                ],
                {"type": "p2c3_p3_s4_p54_q1abc"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 54 • Q1(d)-(e) & Q2",
                "p. 54 Q1(d)-(e) & Q2: Composite Factorisation Trap!",
                "Q1(d)-(e): HCF of (400, 2500) & (300, 800). Q2: 72 = 6x12 & 144 = 8x18 -> do they have NO common factor > 1? (p. 54)",
                "",
                [
                    row("(d) 400, 2500", "step", "400 = 4 x 100  |  2500 = 25 x 100 -> 4 & 25 are co-prime -> HCF = 100!", "Both 400 and 2500 are multiples of 100, and 4 and 25 share no factors, so HCF is 100!"),
                    row("(e) 300, 800", "step", "300 = 3 x 100  |  800 = 8 x 100 -> 3 & 8 are co-prime -> HCF = 100!", "Similarly, 300 and 800 have HCF 100!"),
                    row("Q2 TRAP", "formula", "72 = 6 x 12 & 144 = 8 x 18 are COMPOSITE factors — NOT prime factorisations!", "In Q2, 6, 12, 8, and 18 are composite numbers, NOT primes!"),
                    row("Q2 TRUTH", "step", "72 = 2^3 x 3^2  |  144 = 2^4 x 3^2 -> HCF(72, 144) = 72! (Huge common factors!).", "Since 72 divides 144, their HCF is actually 72 — composite factors hid the shared 2s and 3s!"),
                    row("ANSWER", "ans", "(d) 100  |  (e) 100  |  Q2: FALSE — Always use PRIME factorisation (HCF = 72)!", "Never judge common factors from composite factorisations!"),
                ],
                {"type": "p2c3_p3_s5_p54_q1de_q2"}
            ),
        ],
    },
]
