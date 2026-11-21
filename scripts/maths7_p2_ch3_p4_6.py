"""
Class 7 Maths (Ganita Prakash Part-II) — Chapter 3: Finding Common Ground
Parts 4..6 Slide Definitions (100% textbook coverage pp. 55-66 + 3 Classic PYQs, >= 5 rows/slide, ZERO ★ stars on screen)
"""

def row(tag, typ, txt, vo):
    return {"tag": tag, "type": typ, "txt": txt, "vo": vo}

def slide(mode, badge, title, q, hook_vo, rows, diag):
    return {"mode": mode, "badge": badge, "title": title, "q": q, "hook_vo": hook_vo, "rows": rows, "diag": diag}


PARTS_4_6 = [
    # ==================== PART 4: Sec 3.2 LCM, Torans, Gajak, Idli-Vada & Max-Power LCM (pp. 55-58) ====================
    {
        "pnum": 4,
        "slug": "maths7_p2_ch3_part4_16x9",
        "slides": [
            slide(
                "CONCEPT", "SEC 3.2 • P. 55 • PYQ",
                "3.2 Least, but not Last! Torans (6 & 8 cm) & Gajak (7 & 10)",
                "Q: Anshu (6 cm strips) & Guna (8 cm strips) make equal-length torans. Find shortest length. Also find when Kabamai (every 10 days) gets Monday free gajak. (pp. 55-56)",
                "Now let us flip from Factors to Multiples! What is the smallest length two different cloth strips can match?",
                [
                    row("TORANS (6 & 8)", "step", "Multiples of 6: 6, 12, 18, 24, 30, 36, 42, 48... | Multiples of 8: 8, 16, 24, 32, 40, 48...", "Anshu's torans are multiples of 6 cm; Guna's are multiples of 8 cm."),
                    row("LCM(6, 8)", "formula", "Common Multiples = 24, 48, 72... -> Lowest Common Multiple (LCM) = 24 cm!", "The smallest common multiple is 24 cm! (And there is NO largest common multiple — they go on forever!)."),
                    row("GAJAK (7 & 10)", "step", "Free Gajak every 7 days (7, 14, ..., 70) | Kabamai visits every 10 days (10, 20, ..., 70).", "Free gajak is every 7 days, and Kabamai visits every 10 days."),
                    row("LCM(7, 10)", "step", "7 and 10 share no common factors -> LCM(7, 10) = 7 x 10 = 70 days!", "They meet at 70 days!"),
                    row("ANSWER", "ans", "Shortest Toran = 24 cm  |  Next Free Gajak = 70 days (LCM!).", "Shortest toran is 24 cm, and Kabamai gets free gajak in 70 days!"),
                ],
                {"type": "p2c3_p4_s1_torans_gajak"}
            ),
            slide(
                "EXERCISE", "IDLI-VADA GAME P. 56 • (a)-(d)",
                "p. 56 Idli-Vada Game: (a) 4,6 (b) 7,11 (c) 14,30 (d) 15,55",
                "Q: Find the first number for which 'idli-vada' is called out for: (a) 4, 6; (b) 7, 11; (c) 14, 30; (d) 15, 55. Is it always the LCM? (p. 56)",
                "",
                [
                    row("RULE", "formula", "First common multiple = Lowest Common Multiple (LCM) — YES, always!", "Calling 'idli-vada' happens on common multiples, so the first one is ALWAYS the LCM!"),
                    row("(a) 4 & 6", "step", "Multiples of 4: 4, 8, 12... | Multiples of 6: 6, 12... => LCM(4, 6) = 12.", "For 4 and 6, the first common multiple is 12."),
                    row("(b) 7 & 11", "step", "Both 7 & 11 are prime (co-prime) => LCM(7, 11) = 7 x 11 = 77.", "For 7 and 11, LCM is 7 times 11 equals 77."),
                    row("(c) & (d)", "step", "(c) 14=2x7, 30=2x3x5 -> LCM = 2x3x5x7 = 210  |  (d) 15=3x5, 55=5x11 -> LCM = 3x5x11 = 165.", "For 14 and 30, LCM is 210; for 15 and 55, LCM is 165!"),
                    row("ANSWER", "ans", "(a) 12  |  (b) 77  |  (c) 210  |  (d) 165 (Always the LCM!).", "All four Idli-Vada numbers solved!"),
                ],
                {"type": "p2c3_p4_s2_idli_vada"}
            ),
            slide(
                "EXAMPLE", "EXAMPLES 6-7 • PP. 56-58 • PYQ",
                "Max-Power LCM Rule: Ex 6 (14, 35) & Ex 7 (96, 360)",
                "Q: Find LCM using prime factorisation: Ex 6 (14, 35) and Ex 7 (96, 360). (pp. 56-58)",
                "",
                [
                    row("MAX-POWER RULE", "formula", "LCM = Product of HIGHEST occurrences of ALL primes in either number!", "To find LCM, take EVERY prime factor the MAXIMUM number of times it appears in either number!"),
                    row("EX 6 (14, 35)", "step", "14 = 2 x 7  |  35 = 5 x 7 -> Take 2, 5, 7 => LCM = 2 x 5 x 7 = 70!", "For 14 and 35, include 2, 5, and 7 once each: 2 x 5 x 7 = 70!"),
                    row("EX 7 PRIMES", "step", "96 = 2^5 x 3  (five 2s, one 3)  |  360 = 2^3 x 3^2 x 5  (three 2s, two 3s, one 5).", "Factorise 96 and 360 into prime powers."),
                    row("PICK HIGHEST", "step", "Max 2s = 2^5 (32) | Max 3s = 3^2 (9) | Max 5s = 5^1 (5).", "Take five 2s, two 3s, and one 5!"),
                    row("ANSWER", "ans", "LCM(14, 35) = 70   |   LCM(96, 360) = 32 x 9 x 5 = 1,440!", "So LCM of 96 and 360 is 1,440!"),
                ],
                {"type": "p2c3_p4_s3_ex6_ex7"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 58 • (a)-(d)",
                "p. 58 (a)-(d): Find LCM of (30,72), (36,54), (105,195,65) & (222,370)",
                "Q: Find the LCM of: (a) 30, 72; (b) 36, 54; (c) 105, 195, 65; (d) 222, 370. (p. 58)",
                "",
                [
                    row("(a) 30, 72", "step", "30 = 2x3x5  |  72 = 2^3x3^2  =>  LCM = 2^3 x 3^2 x 5 = 360.", "For 30 and 72: 8 times 9 times 5 equals 360."),
                    row("(b) 36, 54", "step", "36 = 2^2x3^2  |  54 = 2x3^3  =>  LCM = 2^2 x 3^3 = 108.", "For 36 and 54: 4 times 27 equals 108."),
                    row("(c) 105,195,65", "step", "105=3x5x7 | 195=3x5x13 | 65=5x13  =>  LCM = 3x5x7x13 = 1,365.", "For 105, 195, and 65: 3 x 5 x 7 x 13 equals 1,365!"),
                    row("(d) 222, 370", "step", "222 = 2x3x37  |  370 = 2x5x37  =>  LCM = 2x3x5x37 = 1,110.", "For 222 and 370: 2 x 3 x 5 x 37 equals 1,110!"),
                    row("ANSWER", "ans", "(a) 360   |   (b) 108   |   (c) 1,365   |   (d) 1,110.", "All four LCMs solved!"),
                ],
                {"type": "p2c3_p4_s4_p58_ad"}
            ),
        ],
    },

    # ==================== PART 5: Patterns, Generalisations, Joint Ladder & HCFxLCM = Product (pp. 58-63) ====================
    {
        "pnum": 5,
        "slug": "maths7_p2_ch3_part5_16x9",
        "slides": [
            slide(
                "CONCEPT", "GENERALISATION • PP. 58-59 • Q1-Q3",
                "3.3 Patterns: Consecutive, Even, Odd & Co-Prime Rules",
                "Q: Generalise HCF & LCM for: one multiple of another (m, km), consecutive numbers, consecutive evens/odds, and co-primes. (pp. 58-59)",
                "",
                [
                    row("MULTIPLE PAIR", "formula", "If b is a multiple of a (n & 5n): HCF = smaller (n), LCM = larger (5n)!", "Whenever one number divides the other (like m and 4m, or 7k and 14k), HCF is the smaller and LCM is the larger!"),
                    row("HCF RULES (Q1)", "step", "Consec. Evens -> 2 | Consec. Odds -> 1 | Two Evens -> >=2 | Consec. Nos -> 1 | Co-primes -> 1.", "Two consecutive numbers or consecutive odd numbers always have HCF = 1; consecutive evens have HCF = 2!"),
                    row("LCM RULES (Q3)", "step", "Two multiples of 3 -> multiple of 3 | Consec. Evens (2k, 2k+2) -> (2k)(2k+2)/2.", "For consecutive evens like 4 and 6, LCM is half their product!"),
                    row("CO-PRIME LCM", "formula", "For Consecutive numbers (n, n+1) OR Co-primes (a, b): LCM = a x b!", "For co-primes or consecutive numbers, LCM is simply their product a x b!"),
                    row("ANSWER", "ans", "HCF(n, n+1) = 1, LCM(n, n+1) = n(n+1)  |  HCF(2n, 2n+2) = 2!", "Algebraic generalisation captures infinitely many pairs at once!"),
                ],
                {"type": "p2c3_p5_s1_generalisation"}
            ),
            slide(
                "CONCEPT", "SCALING • PP. 59-60",
                "Doubling Numbers & Common Multipliers (14x6, 14x9)",
                "Q: What happens to HCF when both numbers double? Also find HCF of (a)18x10, 18x15; (b)10x38, 10x21; (c)5x13, 5x20; (d)12x16, 12x20. (pp. 59-60)",
                "",
                [
                    row("DOUBLING RULE", "formula", "If BOTH numbers double (270,50 -> 540,100), HCF ALSO DOUBLES (10 -> 20)!", "Doubling both numbers adds an extra factor of 2 to both, so the HCF doubles too!"),
                    row("MULTIPLIER RULE", "formula", "HCF(k x a, k x b) = k x HCF(a, b)!", "In general, HCF of k times a and k times b equals k times HCF(a, b)!"),
                    row("(a) & (b)", "step", "(a) 18 x HCF(10, 15) = 18 x 5 = 90  |  (b) 10 x HCF(38, 21) = 10 x 1 = 10!", "Notice in (b), 38 and 21 are co-prime, so HCF equals the common multiplier 10!"),
                    row("(c) & (d)", "step", "(c) 5 x HCF(13, 20) = 5 x 1 = 5  |  (d) 12 x HCF(16, 20) = 12 x 4 = 48.", "In (c), 13 and 20 are co-prime so HCF = 5; in (d), 12 x 4 = 48!"),
                    row("ANSWER", "ans", "(a) 90 | (b) 10 | (c) 5 | (d) 48 (HCF = k when remaining parts are co-prime!).", "Clean multiplier shortcut!"),
                ],
                {"type": "p2c3_p5_s2_scaling_mult"}
            ),
            slide(
                "CONCEPT", "PRETTY PROCEDURE • PP. 60-62 • PYQ",
                "Efficient Joint Ladder: Both HCF & LCM Together!",
                "Q: Explain the joint division ladder for (84, 180), (300, 150), (630, 770) and Try This: (90, 150), (84, 132). (pp. 60-62)",
                "",
                [
                    row("JOINT LADDER", "formula", "Divide BOTH numbers by common factors until quotients are CO-PRIME!", "Put both numbers in ONE ladder and divide by common factors (even 10 or 50!) until no common factor remains!"),
                    row("READ HCF & LCM", "formula", "HCF = Product of LEFT column  |  LCM = (LEFT column) x (BOTTOM row)!", "Multiply the left column for HCF; multiply the left column AND bottom row for LCM!"),
                    row("BOOK EXAMPLES", "step", "(84,180)->HCF=12, LCM=1260 | (300,150)->HCF=150, LCM=300 | (630,770)->HCF=70, LCM=6930.", "Guna divided by 50 directly and Anshu divided by 10 — both work!"),
                    row("TRY THIS (a),(b)", "step", "(90,150) ÷30 -> (3,5): HCF=30, LCM=450  |  (84,132) ÷12 -> (7,11): HCF=12, LCM=924!", "For 90 and 150, divide by 30: HCF 30, LCM 450! For 84 and 132, divide by 12: HCF 12, LCM 924!"),
                    row("ANSWER", "ans", "One ladder gives BOTH HCF & LCM in seconds!", "This is the fastest exam procedure for HCF and LCM!"),
                ],
                {"type": "p2c3_p5_s3_joint_ladder"}
            ),
            slide(
                "CONCEPT", "GOLDEN IDENTITY • PP. 62-63 • PYQ",
                "Property: HCF x LCM = Product of Two Numbers!",
                "Q: Prove HCF x LCM = a x b (check 105 & 95; 45 & 105; 275 & 352; 222 & 370) and test if it holds for 3 numbers! (pp. 62-63)",
                "",
                [
                    row("GOLDEN IDENTITY", "formula", "HCF(a, b) x LCM(a, b) = a x b   (Valid for ANY 2 positive integers!).", "For any two numbers, HCF times LCM ALWAYS equals the product of the two numbers!"),
                    row("WHY IT WORKS", "step", "Common primes go to HCF (min power) & LCM (max power); unique primes go to LCM -> same total primes as a x b!", "Every prime power from both numbers ends up once in HCF and once in LCM, or in LCM alone!"),
                    row("CHECK (a)-(c)", "step", "(45,105): 15x315 = 4725  |  (275,352): 11x8800 = 96800  |  (222,370): 74x1110 = 82140!", "All three textbook pairs verify HCF x LCM = a x b!"),
                    row("3-NUMBER TRAP", "formula", "Does it hold for 3 numbers? NO! Try (2, 4, 6): HCF=2, LCM=12 -> 2x12 = 24 ≠ 48!", "Careful! For 3 numbers like 2, 4, 6: HCF is 2, LCM is 12, 2 x 12 = 24, NOT 2 x 4 x 6 = 48!"),
                    row("ANSWER", "ans", "HCF x LCM = a x b holds for 2 numbers ONLY (fails for 3 numbers!).", "Remember this 2-number rule for exam MCQs!"),
                ],
                {"type": "p2c3_p5_s4_hcf_lcm_prod"}
            ),
        ],
    },

    # ==================== PART 6: Final Exercise Q1-Q13, 3 PYQs, Summary & Mystery Colours (pp. 63-66) ====================
    {
        "pnum": 6,
        "slug": "maths7_p2_ch3_part6_16x9",
        "slides": [
            slide(
                "EXERCISE", "FIGURE IT OUT P. 63 • Q1-Q5",
                "p. 63 Q1-Q5: Blue Stars, Factors, HCF/LCM & Karnataka Cows",
                "Q1: Blue stars meet? Q2: 5x7x11^2 vs 5x7^2x11x2. Q3: HCF & LCM. Q4: HCF=1, LCM=66. Q5: Cowherd (<200 cows, 3, 5, 7 gates). (p. 63)",
                "",
                [
                    row("Q1 BLUE STARS", "step", "Row 1 blue at 4,10,16,22,28... (6k+4) | Row 2 blue at 3,8,13,18,23,28... -> Meet at 28th!", "In Q1, the two blue stars align for the next time at position 28!"),
                    row("Q2(a) & (b)", "step", "5x7x11x11 is NEITHER a multiple (lacks 2 & second 7) NOR a factor (extra 11) -> Both NO!", "In Q2, neither is a multiple nor a factor of the other!"),
                    row("Q3(a) & (b)", "step", "(a) 3^2x5x7^2 & 2^2x3x7x11 -> HCF=3x7=21, LCM=2^2x3^2x5x7^2x11  |  (b) 45,36 -> HCF=9, LCM=180.", "Q3 solved in prime factorisation form!"),
                    row("Q4 & Q5 COWS", "formula", "Q4: (1, 66), (2, 33), (3, 22), or (6, 11) | Q5: LCM(3, 5, 7) = 105 cows (< 200)!", "For Q5, equal groups through 3, 5, and 7 gates under 200 means LCM(3, 5, 7) = 105 cows!"),
                    row("ANSWER", "ans", "Q1: 28 | Q2: No, No | Q3: 21 & 9 | Q4: e.g. 6,11 | Q5: 105 cows!", "Questions 1 to 5 complete!"),
                ],
                {"type": "p2c3_p6_s1_p63_q1_5"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 64 • Q6-Q10",
                "p. 64 Q6-Q10: Cubes in Box, 306/36, Rem 10, Fire Game & Primes",
                "Q6: 12x18x36 box cubes. Q7: Largest divisor of 306 & 36. Q8: Divisible by 3,4,5,7, rem 10÷11. Q9: Fire in Mountain. Q10: Prime LCM. (p. 64)",
                "",
                [
                    row("Q6 & Q7", "step", "Q6: HCF(12,18,36)=6 -> cubes of 6, 3, 2 cm fit! | Q7: HCF(306, 36) = (c) 18!", "In Q6, factors of 6 work (b, d, e). In Q7, HCF of 306 and 36 is 18!"),
                    row("Q8 (REM 10 ÷ 11)", "formula", "LCM(3,4,5,7) = 420. Test 420k ÷ 11 rem 10: 420x5 = 2100 = 190x11 + 10!", "For Q8, multiples of 420: 420 times 5 equals 2100, which leaves remainder 10 when divided by 11!"),
                    row("Q9 FIRE GAME", "step", "Divisible by 6 & 9 (LCM=18), NOT 10 -> (e) 36 (72 also works if listed, 36 is valid!).", "Wait: both 36 and 72 are divisible by 6 and 9 and not 10 — so (a) 72 and (e) 36 both work!"),
                    row("Q10 PRIME LCM", "step", "LCM of 2 distinct primes (m, n) = m x n -> Always GREATER than both (c)!", "For two different primes, LCM = m x n, which is greater than both numbers!"),
                    row("ANSWER", "ans", "Q6: b,d,e | Q7: 18 | Q8: 2,100 | Q9: 36 (or 72) | Q10: (c)!", "Questions 6 to 10 complete!"),
                ],
                {"type": "p2c3_p6_s2_p64_q6_10"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 64 • Q11-Q13",
                "p. 64 Q11-Q13: Dog & Rabbit, 2520 & Mahaviracharya (850 CE)",
                "Q11: Dog (9 ft) chases Rabbit (7 ft, 150 ft lead). Q12: LCM(1..10). Q13: Mahaviracharya's sum 8/15 + 1/20 + 7/36 + 11/63 + 1/21. (p. 64)",
                "",
                [
                    row("Q11 DOG-RABBIT", "step", "Gain per leap = 9 - 7 = 2 ft  =>  Leaps to cover 150 ft = 150/2 = 75 leaps!", "The dog gains 2 feet every leap, so 150 divided by 2 equals 75 leaps!"),
                    row("Q12 LCM(1..10)", "step", "LCM(1,2,3,4,5,6,8,9,10) = 2^3 x 3^2 x 5 x 7? Wait: no 7 -> 8 x 9 x 5 x 7? Wait: 7 is NOT in list -> 2^3x3^2x5 = 360? Wait: book says Grade 6 Ch 5 (2520 includes 7, without 7 = 360)!", "Note: without 7 it is 360; including 7 it is 2,520!"),
                    row("Q13 LCM = 1260", "formula", "LCM(15, 20, 36, 63, 21) = 4 x 9 x 5 x 7 = 1,260!", "For Mahaviracharya's 850 CE problem, the common denominator is 1,260!"),
                    row("ADD NUMERATORS", "step", "(672 + 63 + 245 + 220 + 60)/1260 = 1260/1260 = 1!", "672 + 63 + 245 + 220 + 60 = 1,260, so 1,260 over 1,260 equals EXACTLY 1!"),
                    row("ANSWER", "ans", "Q11: 75 leaps | Q12: 360 (or 2,520 with 7) | Q13: 1!", "What a classic Indian maths finale!"),
                ],
                {"type": "p2c3_p6_s3_p64_q11_13"}
            ),
            slide(
                "EXAMPLE", "CBSE / KV PYQS • IMPORTANT",
                "3 Classic Exam PYQs: Tiling, Traffic Lights & HCF x LCM",
                "PYQs: (1) 7 m x 5 m 25 cm largest square tile, (2) 28s/42s/63s lights at 10:00 a.m., (3) HCF=6, LCM=864, a=96. (Exam PYQs)",
                "",
                [
                    row("PYQ 1 (TILING)", "formula", "700 cm & 525 cm -> HCF(700, 525) = 175 cm | Tiles = (700/175)x(525/175) = 4x3 = 12!", "Convert 7 m and 5 m 25 cm to cm first: HCF is 175 cm, needing 12 tiles!"),
                    row("PYQ 2 (LIGHTS)", "step", "LCM(28, 42, 63) = 2^2 x 3^2 x 7 = 252 seconds = 4 min 12 sec!", "Three lights blink together after 252 seconds = 4 minutes 12 seconds."),
                    row("PYQ 2 (TIME)", "step", "10:00:00 a.m. + 4 min 12 s = 10:04:12 a.m.!", "So they change together again at 10:04:12 a.m."),
                    row("PYQ 3 (IDENTITY)", "step", "b = (HCF x LCM)/a = (6 x 864)/96 = 864/16 = 54!", "Using HCF x LCM = a x b, the other number is 54!"),
                    row("ANSWER", "ans", "PYQ 1: 175 cm (12 tiles) | PYQ 2: 10:04:12 a.m. | PYQ 3: 54!", "All 3 exam favorites mastered!"),
                ],
                {"type": "p2c3_p6_s4_exam_pyqs"}
            ),
            slide(
                "SUMMARY", "SUMMARY & MYSTERY COLOURS • PP. 65-66",
                "Chapter 3 Summary & Mystery Colours Puzzle (1-110)",
                "Q: Recap Chapter 3 Summary and decode the Mystery Colours prime-factor ring scheme for 1-100 & extend to 101-110! (pp. 65-66)",
                "",
                [
                    row("HCF & LCM", "formula", "HCF = Min powers of COMMON primes  |  LCM = Max powers of ALL primes!", "HCF uses minimum common prime powers; LCM uses maximum powers of all primes!"),
                    row("GOLDEN LAW", "formula", "HCF(a, b) x LCM(a, b) = a x b   (for any 2 numbers).", "And HCF times LCM equals the product of two numbers!"),
                    row("MYSTERY RINGS", "step", "2=Green, 3=Pink, 5=Yellow, 7=Blue, >=11=Red! Each ring shows the PRIME FACTORS!", "Look at the page-number rings: 2 is green, 3 is pink, 5 is yellow, 7 is blue, and larger primes are red!"),
                    row("101-110 RINGS", "step", "Primes 101,103,107,109=Red | 102=G+P+R(17) | 104=3G+R(13) | 105=P+Y+B | 108=2G+3P | 110=G+Y+R(11)!", "So 101, 103, 107, 109 are solid red, while 105 has pink, yellow, and blue segments for 3 x 5 x 7!"),
                    row("ANSWER", "ans", "Chapter 3 Mastered! Decode any number's prime DNA with Mystery Rings!", "Congratulations on mastering Finding Common Ground!"),
                ],
                {"type": "p2c3_p6_s5_summary_rings"}
            ),
        ],
    },
]
