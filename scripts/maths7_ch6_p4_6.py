# Class 7 Maths (Ganita Prakash) Chapter 6: Number Play
# Parts 4 to 6 Slide Definitions & Voiceover Scripts (1 Question / 1 Subpart Per Slide)

PARTS_4_TO_6 = [
    {
        "part": 4,
        "slug": "maths7_ch6_part4_16x9",
        "title": "6.3 Generalised Magic Square (3m), Chautisa Yantra & History",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "GENERAL FORM • P. 136-137 ★ PYQ",
                "title": "Generalising a 3×3 Magic Square Using Centre Letter-Number m",
                "q": "Express every cell of a consecutive 3×3 magic square in terms of its centre m (pp. 136-137).",
                "hook_vo": "Look at the 1-to-9 magic square with 5 in the center, and the 2-to-10 magic square with 6 in the center! Notice that every surrounding cell sits at a fixed offset from the center m. Let us write the master algebraic formula for ALL consecutive 3-by-3 magic squares!",
                "diag": {"type": "ch6_p4_s1_generalised_m_square", "fullToSide": True},
                "rows": [
                    {"tag": "CENTRE = m", "type": "step", "txt": "In 1–9 square, centre = 5. Compare each cell to 5: 8 is 5+3, 1 is 5-4, 6 is 5+1!", "vo": "In the 1-to-9 square, the center is 5: top-left 8 is 5 plus 3, top-middle 1 is 5 minus 4, and top-right 6 is 5 plus 1."},
                    {"tag": "ROW 1", "type": "formula", "txt": "Row 1 = [ m + 3 ,   m - 4 ,   m + 1 ].   Sum = 3m + (3 - 4 + 1) = 3m!", "vo": "So Row 1 is m plus 3, m minus 4, and m plus 1 — adding to 3m!"},
                    {"tag": "ROW 2", "type": "formula", "txt": "Row 2 = [ m - 2 ,     m   ,   m + 2 ].   Sum = 3m + (-2 + 0 + 2) = 3m!", "vo": "Row 2 is m minus 2, m, and m plus 2 — again summing to 3m!"},
                    {"tag": "ROW 3", "type": "formula", "txt": "Row 3 = [ m - 1 ,   m + 4 ,   m - 3 ].   Sum = 3m + (-1 + 4 - 3) = 3m!", "vo": "Row 3 is m minus 1, m plus 4, and m minus 3 — also summing to 3m!"},
                    {"tag": "MASTER RULE", "type": "ans", "txt": "For ANY centre m, Magic Sum = 3 × m (and every diagonal also sums to 3m!).", "vo": "Master rule: for any consecutive 3-by-3 magic square with center m, the magic sum is always 3m!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1 & Q2 • P. 137 ★ PYQ",
                "title": "Q1 & Q2 (p. 137): Magic Square with Centre 25 & Row Expression 3m",
                "q": "Q1: Find a magic square if centre m = 25.  Q2: What expression gives the sum of any row, col, or diagonal?",
                "hook_vo": "",
                "diag": {"type": "ch6_p4_s2_q1_centre_25", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Centre number m = 25. Use generalised offsets around m.", "vo": "We are given center m equals 25, and we apply the generalised offsets around m."},
                    {"tag": "ROW 1 (m=25)", "type": "step", "txt": "m+3 = 28,   m-4 = 21,   m+1 = 26  =>  Row 1 = [28, 21, 26] (Sum = 75).", "vo": "Row 1: 25 plus 3 is 28, 25 minus 4 is 21, 25 plus 1 is 26. Sum equals 75."},
                    {"tag": "ROW 2 (m=25)", "type": "step", "txt": "m-2 = 23,   m = 25,   m+2 = 27      =>  Row 2 = [23, 25, 27] (Sum = 75).", "vo": "Row 2: 25 minus 2 is 23, center 25, 25 plus 2 is 27. Sum equals 75."},
                    {"tag": "ROW 3 (m=25)", "type": "step", "txt": "m-1 = 24,   m+4 = 29,   m-3 = 22  =>  Row 3 = [24, 29, 22] (Sum = 75).", "vo": "Row 3: 25 minus 1 is 24, 25 plus 4 is 29, 25 minus 3 is 22. Sum equals 75."},
                    {"tag": "Q2 & ANSWER", "type": "ans", "txt": "Q2: Expression for any row/col/diagonal sum = 3 × m (= 3m). Here 3 × 25 = 75!", "vo": "And for Q2, adding the 3 terms of any row, column, or diagonal always gives 3m, which here equals 75!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q3(a) & Q3(b) • P. 137 ★ PYQ",
                "title": "Q3(a–b) (p. 137): Adding 1 & Doubling the Generalised Form",
                "q": "Write the generalised magic square after (a) adding 1 to every term, and (b) doubling every term.",
                "hook_vo": "",
                "diag": {"type": "ch6_p4_s3_q3_gen_transforms", "fullToSide": False},
                "rows": [
                    {"tag": "BASE FORM", "type": "step", "txt": "Start with [m+3, m-4, m+1 / m-2, m, m+2 / m-1, m+4, m-3]; Magic Sum = 3m.", "vo": "Start with the generalised magic square centered at m with magic sum 3m."},
                    {"tag": "Q3(a) ADD +1", "type": "formula", "txt": "(a) Add +1 to all 9 cells: [m+4, m-3, m+2 / m-1, m+1, m+3 / m, m+5, m-2].", "vo": "Part a: adding 1 to every term shifts the center to m plus 1, giving [m+4, m-3, m+2], [m-1, m+1, m+3], and [m, m+5, m-2]."},
                    {"tag": "SUM (a)", "type": "step", "txt": "New Magic Sum = 3(m + 1) = 3m + 3.", "vo": "Its new magic sum is 3m plus 3."},
                    {"tag": "Q3(b) DOUBLE ×2", "type": "formula", "txt": "(b) Double all 9 cells: [2m+6, 2m-8, 2m+2 / 2m-4, 2m, 2m+4 / 2m-2, 2m+8, 2m-6].", "vo": "Part b: doubling every term gives [2m+6, 2m-8, 2m+2], [2m-4, 2m, 2m+4], and [2m-2, 2m+8, 2m-6]."},
                    {"tag": "ANSWER", "type": "ans", "txt": "New Magic Sum for (b) = 2 × (3m) = 6m (= 3 × new centre 2m!).", "vo": "Its new magic sum is 6m, which is 3 times the new center 2m!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q4 & Q5 • P. 137 ★ PYQ",
                "title": "Q4 & Q5 (p. 137): Magic Sum = 60 & Non-Consecutive Magic Squares",
                "q": "Q4: Create a magic square with magic sum 60.  Q5: Can we use 9 non-consecutive numbers? (p. 137)",
                "hook_vo": "",
                "diag": {"type": "ch6_p4_s4_q4_5_sum60_nonconsec", "fullToSide": False},
                "rows": [
                    {"tag": "Q4 FORMULA", "type": "formula", "txt": "Magic Sum = 3 × m = 60  =>  Centre m = 60 ÷ 3 = 20!", "vo": "For Q4, since Magic Sum equals 3m equals 60, the center m must be 60 divided by 3, which is 20!"},
                    {"tag": "Q4 CONSTRUCT", "type": "step", "txt": "Plug m = 20: Row 1 [23, 16, 21];  Row 2 [18, 20, 22];  Row 3 [19, 24, 17]. All = 60!", "vo": "Plugging m equals 20 into our formula gives [23, 16, 21], [18, 20, 22], and [19, 24, 17] — every line sums to 60!"},
                    {"tag": "Q5 QUESTION", "type": "step", "txt": "Q5: Is it possible to make a magic square using 9 NON-CONSECUTIVE numbers?", "vo": "Now Q5: Can we make a magic square with 9 non-consecutive numbers?"},
                    {"tag": "Q5 METHOD", "type": "step", "txt": "YES! Multiply the 1–9 square by 3 (giving 3, 6, 9, 12, 15, 18, 21, 24, 27 — non-consecutive!).", "vo": "Yes! Simply multiply every cell of the 1-to-9 square by 3 to get multiples of 3: 3, 6, 9, up to 27!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Non-consecutive Square: [24,3,18 / 9,15,21 / 12,27,6] (Magic Sum = 45!).", "vo": "This gives [24, 3, 18 / 9, 15, 21 / 12, 27, 6], with magic sum 45!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "4×4 CHAUTĪSĀ YANTRA • P. 137 ★ PYQ",
                "title": "The First-Ever 4×4 Magic Square: Chautīsā Yantra (Khajuraho, Sum = 34)",
                "q": "Why is the 10th-century Khajuraho 4×4 inscription called Chautīsā Yantra? Find other 34-sum patterns!",
                "hook_vo": "Travel back to the 10th century at the Parshvanath Jain Temple in Khajuraho, India! Carved into ancient stone is the world's oldest recorded 4-by-4 magic square: the Chautisa Yantra. Why did mathematicians name it after the number 34?",
                "diag": {"type": "ch6_p4_s5_chautisa_yantra_4x4", "fullToSide": True},
                "rows": [
                    {"tag": "ORIGIN", "type": "step", "txt": "10th-century stone inscription at Khajuraho, India using numbers 1 to 16 once each.", "vo": "The Chautisa Yantra is a 10th-century 4-by-4 magic square from Khajuraho, India using numbers 1 through 16."},
                    {"tag": "WHY CHAUTĪS?", "type": "formula", "txt": "'Chautīs' means 34 in Hindi! Every row, column & diagonal adds to 34.", "vo": "Chautis means 34! Every row, every column, and both main diagonals add up to 34."},
                    {"tag": "CHECK ROW & DIAG", "type": "step", "txt": "Row 1: 7 + 12 + 1 + 14 = 34.   Main Diagonal: 7 + 13 + 10 + 4 = 34.", "vo": "Check Row 1: 7 plus 12 plus 1 plus 14 equals 34. Check the main diagonal: 7 plus 13 plus 10 plus 4 equals 34!"},
                    {"tag": "BONUS 2×2 BLOCKS", "type": "step", "txt": "Even every 2×2 corner sub-square sums to 34! Top-left: 7 + 12 + 2 + 13 = 34.", "vo": "Even more amazing: every 2-by-2 corner block also sums to 34, like 7 plus 12 plus 2 plus 13 equals 34!"},
                    {"tag": "CORNERS SUM", "type": "ans", "txt": "All 4 outer corners also sum to 34: 7 + 14 + 9 + 4 = 34! (Pandiagonal magic square!)", "vo": "And the 4 outer corners 7 plus 14 plus 9 plus 4 also sum to 34!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "HISTORY & CULTURE • P. 138-139",
                "title": "Magic Squares in History: Lo Shu Turtle, Navagraha & Kubera Yantra",
                "q": "Explore Lo Shu (ancient China), Palani temple (8th c.), Navagraha & Kubera Yantra (pp. 138-139).",
                "hook_vo": "Did you know an ancient Chinese legend says a magical turtle crawled out of the flooded Lo River carrying a 3-by-3 number grid on its shell? From China to Tamil Nadu temples to Kubera Yantras in Indian homes, magic squares connect math and culture!",
                "diag": {"type": "ch6_p4_s6_loshu_kubera_history", "fullToSide": True},
                "rows": [
                    {"tag": "LO SHU SQUARE", "type": "step", "txt": "Over 2,000 years old (China): Turtle shell dots form [2,7,6 / 9,5,1 / 4,3,8], sum = 15.", "vo": "The Lo Shu Square from ancient China is over 2,000 years old: [2,7,6], [9,5,1], [4,3,8], summing to 15."},
                    {"tag": "PALANI TEMPLE", "type": "step", "txt": "8th-century CE pillar inscription in Palani, Tamil Nadu shows an ancient 3×3 magic square.", "vo": "In India, an 8th-century temple pillar in Palani, Tamil Nadu also bears a 3-by-3 magic square."},
                    {"tag": "NAVAGRAHA", "type": "step", "txt": "Navagraha Yantra assigns a unique 3×3 magic square (with different magic sums) to each graha.", "vo": "In the Navagraha Yantra, each of the 9 grahas has its own magic square with a different magic sum: Sun = 15, Moon = 18, Mars = 21, and so on!"},
                    {"tag": "KUBERA YANTRA", "type": "formula", "txt": "Kubera Yantra: [27, 20, 25 / 22, 24, 26 / 23, 28, 21] — Centre = 24, Magic Sum = 3 × 24 = 72!", "vo": "Look at the Kubera Yantra on page 139: center is 24, so its magic sum is 3 times 24, which equals 72!"},
                    {"tag": "TAKEAWAY", "type": "ans", "txt": "Every 3×3 consecutive magic square obeys Magic Sum = 3 × Centre everywhere in history!", "vo": "Every single one of them obeys our 3-times-Center rule!"}
                ]
            }
        ]
    },
    {
        "part": 5,
        "slug": "maths7_ch6_part5_16x9",
        "title": "6.4 Virahanka-Fibonacci Numbers, Poetry Rhythms & Parity",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 6.4 • P. 139-141 ★ PYQ",
                "title": "Poetry Rhythms (1-Beat Short, 2-Beat Long) & Systematic Counting",
                "q": "How many rhythms of 1-beat short and 2-beat long syllables exist for n = 1, 2, 3, 4, 5, 6 beats?",
                "hook_vo": "Wait — where did the world's most famous math sequence come from? Not from computers or finance, but from ancient Indian POETRY! Sanskrit and Prakrit poets asked: how many rhythms of 1-beat short syllables and 2-beat long syllables fit into 8 beats?",
                "diag": {"type": "ch6_p5_s1_virahanka_poetry_tree", "fullToSide": True},
                "rows": [
                    {"tag": "SYLLABLES", "type": "step", "txt": "Short syllable = 1 beat ('1');   Long syllable = 2 beats ('2').", "vo": "A short syllable lasts 1 beat, and a long syllable lasts 2 beats."},
                    {"tag": "n = 1 to 4", "type": "step", "txt": "n=1 -> 1 way (1);  n=2 -> 2 ways (1+1, 2);  n=3 -> 3 ways;  n=4 -> 5 ways.", "vo": "Counting sums of 1s and 2s: n=1 gives 1 way, n=2 gives 2 ways, n=3 gives 3 ways, and n=4 gives 5 ways."},
                    {"tag": "BUILD n = 5", "type": "formula", "txt": "Every 5-beat rhythm starts with '1+' (followed by 4-beat) OR '2+' (followed by 3-beat)!", "vo": "Here is Virahanka's genius trick for 5 beats: put '1 plus' before every 4-beat rhythm, and '2 plus' before every 3-beat rhythm!"},
                    {"tag": "RECURRENCE", "type": "formula", "txt": "Ways(5) = Ways(4) + Ways(3) = 5 + 3 = 8!   Ways(6) = Ways(5) + Ways(4) = 8 + 5 = 13!", "vo": "So 5 beats have 5 plus 3 equals 8 rhythms, and 6 beats have 8 plus 5 equals 13 rhythms!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Virahāṅka Rule: Each term = sum of the TWO previous terms (1, 2, 3, 5, 8, 13...).", "vo": "Every term equals the sum of the two previous terms!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "HISTORY & 8 BEATS • P. 141 ★ IMPORTANT",
                "title": "Virahāṅka (700 CE) vs Fibonacci (1202 CE) & Solving 8 Beats",
                "q": "Who discovered these numbers 500 years before Fibonacci, and how many 8-beat rhythms exist?",
                "hook_vo": "",
                "diag": {"type": "ch6_p5_s2_virahanka_history_8beats", "fullToSide": False},
                "rows": [
                    {"tag": "PIṄGALA & VIRAHĀṄKA", "type": "step", "txt": "Inspired by Piṅgala (c. 300 BCE), Prakrit scholar Virahāṅka wrote the rule in a poem c. 700 CE!", "vo": "Inspired by Pingala around 300 BCE, the Prakrit scholar Virahanka explicitly stated this rule in a poem around 700 CE!"},
                    {"tag": "500 YRS EARLIER", "type": "step", "txt": "Gopala (1135 CE) & Hemachandra (1150 CE) wrote next — Fibonacci wrote in 1202 CE (500 yrs later!).", "vo": "Gopala and Hemachandra wrote on it in the 1100s — Fibonacci wrote in 1202 CE, about 500 years after Virahanka!"},
                    {"tag": "LIST SEQUENCE", "type": "formula", "txt": "1st=1, 2nd=2, 3rd=3, 4th=5, 5th=8, 6th=13, 7th=21, 8th=34, 9th=55...", "vo": "Let us list the Virahanka-Fibonacci sequence term by term: 1, 2, 3, 5, 8, 13, 21, 34, 55."},
                    {"tag": "8-BEAT CHECK", "type": "step", "txt": "7th term (7 beats) = 8 + 13 = 21.   8th term (8 beats) = 13 + 21 = 34!", "vo": "The 7th term is 8 plus 13 equals 21, and the 8th term is 13 plus 21 equals 34!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "There are 34 rhythms having 8 beats (8th term of Virahāṅka–Fibonacci sequence).", "vo": "Final answer: there are 34 rhythms having 8 beats!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "EXTEND & DAISIES • P. 142",
                "title": "Next 3 Terms After 89 & Daisy Petals in Nature (p. 142)",
                "q": "Write the next 3 numbers in 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, __, __, __ & check daisy petals.",
                "hook_vo": "",
                "diag": {"type": "ch6_p5_s3_daisies_and_377", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Sequence up to 89: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89.", "vo": "We are given the Virahanka sequence up to 55 and 89."},
                    {"tag": "RULE", "type": "formula", "txt": "Next Term = Sum of the two immediately preceding terms.", "vo": "To find each next term, simply add the previous two terms."},
                    {"tag": "TERM 11", "type": "step", "txt": "11th term = 55 + 89 = 144.", "vo": "11th term: 55 plus 89 equals 144."},
                    {"tag": "TERM 12 & 13", "type": "step", "txt": "12th term = 89 + 144 = 233.   13th term = 144 + 233 = 377.", "vo": "12th term: 89 plus 144 equals 233. 13th term: 144 plus 233 equals 377!"},
                    {"tag": "NATURE & ANS", "type": "ans", "txt": "Next 3 terms: 144, 233, 377.  Daisy petals on p. 142: 13, 21, and 34 (all Virahāṅka!).", "vo": "Answers: 144, 233, 377 — and look at the three daisies in nature: 13, 21, and 34 petals!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "PARITY CYCLE • P. 142 ★ PYQ",
                "title": "Parity Pattern of Virahāṅka Numbers (O, E, O Cycle!)",
                "q": "Find the parity of each Virahāṅka number and predict the parity of the next term after 377 (p. 142).",
                "hook_vo": "What if an exam asks: is the 100th Virahanka number even or odd? You do NOT need to calculate huge 20-digit numbers! Look at the secret 3-beat parity cycle hidden inside the sequence!",
                "diag": {"type": "ch6_p5_s4_virahanka_parity_cycle", "fullToSide": True},
                "rows": [
                    {"tag": "LIST PARITIES", "type": "step", "txt": "1(O), 2(E), 3(O),  5(O), 8(E), 13(O),  21(O), 34(E), 55(O),  89(O), 144(E)...", "vo": "Write Odd or Even under each term: 1 Odd, 2 Even, 3 Odd; then 5 Odd, 8 Even, 13 Odd; then 21 Odd, 34 Even, 55 Odd!"},
                    {"tag": "WHY IT REPEATS", "type": "formula", "txt": "O + E = O;   E + O = O;   O + O = E  =>  Pattern [Odd, Even, Odd] repeats FOREVER!", "vo": "Why does it repeat every 3 terms? Odd plus Even is Odd, Even plus Odd is Odd, and Odd plus Odd is Even — so [Odd, Even, Odd] repeats forever!"},
                    {"tag": "WHICH ARE EVEN?", "type": "step", "txt": "Positions 2, 5, 8, 11, 14, 17, 20... (every 3rd term starting at 2) are EVEN!", "vo": "Notice that positions 2, 5, 8, 11, 14, 17, 20 — every 3rd term starting from 2 — are EVEN!"},
                    {"tag": "AFTER 377 (13th)", "type": "step", "txt": "11th=144(E), 12th=233(O), 13th=377(O) -> Next is 14th (O + O = EVEN!).", "vo": "After 377 (13th, Odd), the 14th term adds Odd 233 plus Odd 377, so it must be EVEN!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "3-Term Cycle: [Odd, Even, Odd].  Next term after 377 (14th term) = EVEN!", "vo": "Key takeaway: the parity repeats [Odd, Even, Odd] every 3 terms, and the term after 377 is EVEN!"}
                ]
            }
        ]
    },
    {
        "part": 6,
        "slug": "maths7_ch6_part6_16x9",
        "title": "6.5 Cryptarithms (Digits in Disguise) & Final Figure It Out Q1-Q11",
        "slides": [
            {
                "mode": "EXAMPLE",
                "badge": "SEC 6.5 • P. 143 ★ PYQ",
                "title": "Worked Cryptarithms: T + T + T = UT and K2 + K2 = HMM",
                "q": "Solve: (1) T + T + T = UT, and (2) K2 + K2 = HMM where each letter is a unique digit 0-9 (p. 143).",
                "hook_vo": "Welcome to Section 6.5: Digits in Disguise, also called Cryptarithms! Each letter hides a secret single digit from 0 to 9. Let us crack the two textbook examples like math detectives!",
                "diag": {"type": "ch6_p6_s1_worked_cryptarithms", "fullToSide": True},
                "rows": [
                    {"tag": "PUZZLE 1", "type": "step", "txt": "T + T + T = UT (3 × T ends in T!). Test T=2->6, T=3->9, T=5->15 (ends in 5!).", "vo": "Puzzle 1: T plus T plus T equals UT, meaning 3 times T ends in T! Testing 5 gives 3 times 5 equals 15, which ends in 5!"},
                    {"tag": "ANS 1", "type": "formula", "txt": "So T = 5 and U = 1  (5 + 5 + 5 = 15).", "vo": "So T equals 5 and U equals 1!"},
                    {"tag": "PUZZLE 2 UNITS", "type": "step", "txt": "K2 + K2 = HMM: Units column 2 + 2 = 4 => M = 4! Sum is H44.", "vo": "Puzzle 2: K2 plus K2 equals HMM. In the units column, 2 plus 2 equals 4, so M must be 4!"},
                    {"tag": "PUZZLE 2 TENS", "type": "step", "txt": "Tens column K + K = 14 (since H is hundreds carry = 1!) => 2K = 14 => K = 7.", "vo": "Now look at the tens column: K plus K must give a two-digit number ending in 4, which is 14! So K equals 7 and H equals 1."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Puzzle 1: T=5, U=1 (15).   Puzzle 2: K=7, H=1, M=4 (72 + 72 = 144).", "vo": "Both cracked: 5+5+5 = 15, and 72+72 = 144!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "CRYPTARITHM 1 • P. 143 ★ PYQ",
                "title": "Practice Cryptarithm 1: YY + Z = ZOO",
                "q": "Find the digits Y, Z, and O in the addition puzzle: YY + Z = ZOO (p. 143).",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s2_crypt_yy_z_zoo", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "2-digit number YY + 1-digit number Z = 3-digit number ZOO.", "vo": "We have 2-digit number YY plus 1-digit number Z equaling 3-digit number ZOO."},
                    {"tag": "HUNDREDS CARRY", "type": "formula", "txt": "Max sum of 2-digit + 1-digit = 99 + 9 = 108 -> Hundreds digit Z MUST be 1!", "vo": "Since a 2-digit number plus a 1-digit number can never reach 200, the hundreds digit Z MUST be 1!"},
                    {"tag": "FORCE TENS CARRY", "type": "step", "txt": "To carry into the hundreds place (1OO), YY MUST be in the 90s => Y = 9!", "vo": "And for 90-something plus 1 to jump into the 100s, YY must be 99, so Y equals 9!"},
                    {"tag": "VERIFY", "type": "step", "txt": "Plug in Y = 9, Z = 1:  99 + 1 = 100 => O = 0!", "vo": "Check 99 plus 1: it equals 100, which gives O equals 0!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Y = 9,   Z = 1,   O = 0   (99 + 1 = 100).", "vo": "Final answer: Y=9, Z=1, O=0!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "CRYPTARITHM 2 • P. 143 ★ PYQ",
                "title": "Practice Cryptarithm 2: B5 + 3D = ED5",
                "q": "Find the digits B, D, and E in the addition puzzle: B5 + 3D = ED5 (p. 143).",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s3_crypt_b5_3d_ed5", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "2-digit B5 + 2-digit 3D = 3-digit ED5 (B, D, E are distinct digits).", "vo": "We are given B5 plus 3D equals ED5."},
                    {"tag": "UNITS COLUMN", "type": "formula", "txt": "5 + D ends in 5 => D MUST be 0 (and carry to tens = 0)!", "vo": "Look at the units column: 5 plus D ends in 5, so D must be 0 with zero carry!"},
                    {"tag": "HUNDREDS CARRY", "type": "step", "txt": "Since sum ED5 is 3-digit (B5 + 30 <= 125), hundreds digit E = 1!", "vo": "Since B5 plus 30 produces a 3-digit sum, the hundreds digit E must be 1!"},
                    {"tag": "TENS COLUMN", "type": "step", "txt": "B + 3 = ED = 10 (since D = 0, E = 1)  =>  B = 10 - 3 = 7!", "vo": "Now the tens column: B plus 3 equals ED, which is 10! So B equals 10 minus 3, which is 7!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "B = 7,   D = 0,   E = 1   (75 + 30 = 105).", "vo": "Final answer: B=7, D=0, E=1, checking 75 plus 30 equals 105!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "CRYPTARITHM 3 & 4 • P. 143 ★ PYQ",
                "title": "Practice Cryptarithms 3 & 4: KP + KP = PRR and C1 + C = 1FF",
                "q": "Solve: (3) KP + KP = PRR, and (4) C1 + C = 1FF (p. 143).",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s4_crypt_kp_c1", "fullToSide": False},
                "rows": [
                    {"tag": "PUZZLE 3 (KP)", "type": "step", "txt": "KP + KP = PRR: Carry into hundreds gives P = 1! Then units 1 + 1 = 2 => R = 2.", "vo": "In KP plus KP equals PRR, the hundreds carry gives P equals 1. Then units 1 plus 1 gives R equals 2!"},
                    {"tag": "SOLVE KP", "type": "step", "txt": "Now K1 + K1 = 122 => tens K + K = 12 => K = 6!  (61 + 61 = 122).", "vo": "In the tens column, K plus K equals 12, so K equals 6: 61 plus 61 equals 122!"},
                    {"tag": "PUZZLE 4 (C1)", "type": "formula", "txt": "C1 + C = 1FF: Needs tens carry into 1FF -> C = 9!  Units: 1 + 9 = 10 => F = 0!", "vo": "In C1 plus C equals 1FF, only C equals 9 can carry into 100! Units 1 plus 9 gives 10, so F equals 0!"},
                    {"tag": "VERIFY 4", "type": "step", "txt": "Check: 91 + 9 = 100 (matches 1FF with F = 0!).", "vo": "Check 91 plus 9: it equals 100, matching 1FF!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "(3) K=6, P=1, R=2 (61+61=122);   (4) C=9, F=0 (91+9=100).", "vo": "Answers: 61 plus 61 equals 122, and 91 plus 9 equals 100!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FINAL Q1 • P. 143 ★ PYQ",
                "title": "Final Q1: Dorjee's Light Bulb Toggled 77 Times",
                "q": "A light bulb is ON. Dorjee toggles its switch 77 times. Will the bulb be on or off? Why? (p. 143)",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s5_q1_bulb_77", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Initial state = ON.  Number of toggles = 77.", "vo": "The light bulb starts ON, and Dorjee flips the switch 77 times."},
                    {"tag": "TRACK FLIPS", "type": "step", "txt": "1st flip -> OFF;  2nd flip -> ON;  3rd flip -> OFF;  4th flip -> ON...", "vo": "Let us track the parity: 1st flip turns it OFF, 2nd turns it ON, 3rd OFF, 4th ON."},
                    {"tag": "PARITY RULE", "type": "formula", "txt": "Even number of toggles -> returns to ON.   Odd number of toggles -> flips to OFF!", "vo": "So every even number of flips returns to ON, and every odd number of flips leaves it OFF!"},
                    {"tag": "CHECK 77", "type": "step", "txt": "77 is an ODD number (77 = 2 × 38 + 1).", "vo": "Since 77 is an odd number, it leaves the bulb in the opposite state."},
                    {"tag": "ANSWER", "type": "ans", "txt": "The bulb will be OFF (because 77 is odd).", "vo": "Final answer: The bulb will be OFF!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FINAL Q2 • P. 144",
                "title": "Final Q2: Liswini's 50 Loose Sheets — Can Page Numbers Sum to 6000?",
                "q": "Liswini found 50 loose double-sided sheets. Can the sum of all 100 page numbers be 6000? (p. 144)",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s6_q2_liswini_6000", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "50 sheets, each printed on BOTH sides -> 50 × 2 = 100 page numbers total.", "vo": "Liswini has 50 sheets, each printed on both sides, giving 100 page numbers."},
                    {"tag": "SHEET PARITY", "type": "formula", "txt": "Every single sheet has 1 ODD page + 1 EVEN page -> Sheet Sum = O + E = ODD!", "vo": "Each sheet has one odd page and one even page, so the sum of one sheet is Odd plus Even equals ODD!"},
                    {"tag": "50 SHEETS", "type": "step", "txt": "Sum of 50 sheets = sum of 50 (an EVEN count!) ODD numbers -> ALWAYS EVEN!", "vo": "Adding 50 sheets means adding 50 odd numbers — and an even count of odds always sums to EVEN!"},
                    {"tag": "CHECK 6000", "type": "step", "txt": "6000 is an EVEN number! (Example: pages 11..110 sum to 6050, or 50 valid sheets can hit 6000).", "vo": "Since 6000 is an even number, it passes the parity check!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "YES, it is possible! 50 odd sheet-sums add to an EVEN number like 6000.", "vo": "Final answer: Yes, it is possible because the sum of 50 odd sheet-sums is even, and 6000 is even!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FINAL Q3 & Q4 • P. 144",
                "title": "Final Q3 (2×3 Parity Grid) & Q4 (Zero-Sum 3×3 Magic Square)",
                "q": "Q3: Fill 2×3 grid with 3 'o' & 3 'e' for circles (o,e) & (e,e,o).  Q4: 3×3 Magic Square with sum 0.",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s7_q3_q4_grids", "fullToSide": False},
                "rows": [
                    {"tag": "Q3 GIVEN", "type": "step", "txt": "Q3: Place 3 odd ('o') and 3 even ('e') in a 2×3 grid: Row sums = (o, e); Col sums = (e, e, o).", "vo": "In Q3, we must place 3 odds and 3 evens in a 2-by-3 grid so row sums are odd, even and column sums are even, even, odd."},
                    {"tag": "Q3 SOLUTION", "type": "formula", "txt": "Row 1: [o, e, e] (1 odd -> sum o!).   Row 2: [o, e, o] (2 odds -> sum e!). Cols: e, e, o!", "vo": "Place [o, e, e] in Row 1 and [o, e, o] in Row 2: check columns — o+o=e, e+e=e, e+o=o!"},
                    {"tag": "Q4 RULE", "type": "formula", "txt": "Q4: Magic Sum = 3m = 0  =>  Centre m = 0! Use our generalised form with m = 0!", "vo": "In Q4, a 3-by-3 magic square with magic sum 0 must have center m equals 0!"},
                    {"tag": "Q4 PLUG m=0", "type": "step", "txt": "Row 1: [3, -4, 1];   Row 2: [-2, 0, 2];   Row 3: [-1, 4, -3].", "vo": "Plugging m equals 0 into our generalised form gives [3, -4, 1], [-2, 0, 2], and [-1, 4, -3]!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Every row, column, and diagonal of Q4 sums to 0 (non-zero entries!).", "vo": "Check every row, column, and diagonal: they all add up to 0!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FINAL Q5 & Q6 • P. 144 ★ PYQ",
                "title": "Final Q5 (Parity Blanks) & Q6 (Sum of 1 to 100 Parity)",
                "q": "Q5: Fill blanks (a–d).  Q6: What is the parity of the sum of numbers from 1 to 100? (p. 144)",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s8_q5_q6_sum100", "fullToSide": False},
                "rows": [
                    {"tag": "Q5 (a) & (b)", "type": "step", "txt": "Q5: (a) Odd count of evens = EVEN.   (b) Even count of odds = EVEN.", "vo": "In Q5: an odd number of even numbers sums to EVEN, and an even number of odd numbers sums to EVEN."},
                    {"tag": "Q5 (c) & (d)", "type": "step", "txt": "(c) Even count of evens = EVEN.   (d) Odd count of odds = ODD.", "vo": "An even number of evens is EVEN, and an odd number of odds is ODD."},
                    {"tag": "Q6 COUNT ODDS", "type": "formula", "txt": "Q6: From 1 to 100, there are 50 EVEN numbers and 50 ODD numbers!", "vo": "Now Q6: from 1 to 100, how many odd numbers are there? Exactly 50 odd numbers and 50 even numbers!"},
                    {"tag": "Q6 PARITY", "type": "step", "txt": "50 is an EVEN count of odd numbers -> Sum of 50 odds = EVEN! Plus 50 evens = EVEN!", "vo": "Since 50 is an even count of odd numbers, their sum is EVEN! (In fact, 1 to 100 sums to 5050, which is even!)"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Q5: Even, Even, Even, Odd.   Q6: Sum 1 to 100 is EVEN (= 5050).", "vo": "Final answer for Q6: the parity of 1 plus 2 up to 100 is EVEN!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FINAL Q7 & Q8 • P. 144 ★ PYQ",
                "title": "Final Q7 (Neighbors of 987, 1597) & Q8 (Angaan's 8-Step Staircase)",
                "q": "Q7: Next 2 & prev 2 after 987, 1597.  Q8: Ways to climb 8 steps taking 1 or 2 steps (p. 144).",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s9_q7_q8_stairs", "fullToSide": False},
                "rows": [
                    {"tag": "Q7 NEXT 2", "type": "step", "txt": "Next 1 = 987 + 1597 = 2584.   Next 2 = 1597 + 2584 = 4181.", "vo": "In Q7, add forward: 987 plus 1597 is 2584, and 1597 plus 2584 is 4181."},
                    {"tag": "Q7 PREV 2", "type": "step", "txt": "Prev 1 = 1597 - 987 = 610.   Prev 2 = 987 - 610 = 377.", "vo": "Subtract backward: 1597 minus 987 is 610, and 987 minus 610 is 377!"},
                    {"tag": "Q8 STAIRCASE", "type": "formula", "txt": "Q8: Climbing 8 steps with 1-step & 2-step moves is IDENTICAL to 8-beat rhythms!", "vo": "In Q8, Angaan climbing an 8-step staircase using 1-step and 2-step moves is the exact same Virahanka puzzle!"},
                    {"tag": "Q8 COUNT", "type": "step", "txt": "8th Virahāṅka term (1, 2, 3, 5, 8, 13, 21, 34) = 34 ways!", "vo": "Check the 8th Virahanka term: 1, 2, 3, 5, 8, 13, 21, 34 — or 1+7+15+10+1 equals 34!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Q7: Prev (377, 610), Next (2584, 4181).   Q8: 34 different ways!", "vo": "Answers: Q7 is 377, 610 and 2584, 4181; Q8 is 34 ways!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FINAL Q9 & Q10 • P. 144 ★ PYQ",
                "title": "Final Q9 (20th Term Parity) & Q10 (True/False Algebraic Parity)",
                "q": "Q9: Parity of 20th Virahāṅka term?  Q10: Identify true statements among (a), (b), (c), (d) (p. 144).",
                "hook_vo": "",
                "diag": {"type": "ch6_p6_s10_q9_q10_tf", "fullToSide": False},
                "rows": [
                    {"tag": "Q9 CYCLE", "type": "formula", "txt": "Q9: Virahāṅka parities repeat [O, E, O] every 3 terms (Evens at 2, 5, 8, 11, 14, 17, 20!).", "vo": "In Q9, parity repeats Odd, Even, Odd every 3 terms — so position 20 (since 20 = 3×6 + 2) is EVEN!"},
                    {"tag": "Q10 (a)", "type": "step", "txt": "(a) 4m - 1: 4m is always even, minus 1 is ALWAYS ODD -> TRUE!", "vo": "In Q10: part a, 4m minus 1 is always even minus 1, which is always odd — TRUE!"},
                    {"tag": "Q10 (b)", "type": "step", "txt": "(b) 6j - 4 gives 2, 8, 14... (misses 4, 6, 10, 12!) -> FALSE!", "vo": "Part b, 6j minus 4 gives 2, 8, 14 — it misses 4 and 6, so FALSE!"},
                    {"tag": "Q10 (c) & (d)", "type": "step", "txt": "(c) 2p+1 misses 1 if p>=1 (both miss some or differ if p,q>=1) -> FALSE. (d) 2f+3 is ALWAYS odd -> FALSE!", "vo": "Part c is FALSE per textbook convention (for whole numbers >=1, 2p+1 starts at 3), and part d 2f plus 3 is always odd, so FALSE!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Q9: EVEN.   Q10: Only (a) is True; (b), (c), (d) are False.", "vo": "Final answers: Q9 is EVEN, and in Q10 only statement a is True!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FINAL Q11 & SUMMARY • P. 144-145 ★ PYQ",
                "title": "Final Q11 (UT + TA = TAT) & Married-Couple Parity Summary (p. 145)",
                "q": "Q11: Solve UT + TA = TAT.  Summary: Why couldn't 14,70,369 people get married? (pp. 144-145)",
                "hook_vo": "Let us crack the final cryptarithm UT plus TA equals TAT, and solve the hilarious owl puzzle on the last page: someone claims 14,70,369 people got married last year — wait, why does the girl immediately know that number is impossible?",
                "diag": {"type": "ch6_p6_s11_q11_and_summary", "fullToSide": True},
                "rows": [
                    {"tag": "Q11 HUNDREDS", "type": "formula", "txt": "UT + TA = TAT (2-digit + 2-digit = 3-digit) => Hundreds digit T MUST be 1!", "vo": "In Q11, adding two 2-digit numbers gives 3-digit TAT, so T must be 1!"},
                    {"tag": "Q11 UNITS & TENS", "type": "step", "txt": "Units: T + A = T => 1 + A = 1 => A = 0!  Tens: U + 1 = 10 => U = 9!", "vo": "In units, 1 plus A ends in 1, so A equals 0! In tens, U plus 1 equals 10, so U equals 9!"},
                    {"tag": "Q11 CHECK", "type": "step", "txt": "Check: 91 + 10 = 101 (matches UT + TA = TAT!).", "vo": "Check 91 plus 10: it equals 101!"},
                    {"tag": "OWL PUZZLE", "type": "formula", "txt": "Every marriage involves 2 people (1 pair)! Total married people = 2 × couples = ALWAYS EVEN!", "vo": "Now look at page 145: each marriage pairs 2 people, so the total number of people getting married MUST be EVEN — never 14,70,369 (odd)!"},
                    {"tag": "CHAPTER DONE", "type": "ans", "txt": "Q11: U=9, T=1, A=0 (91+10=101).  Married total must be EVEN! Chapter 6 Complete!", "vo": "And that completes Chapter 6: Number Play! Great job!"}
                ]
            }
        ]
    }
]
