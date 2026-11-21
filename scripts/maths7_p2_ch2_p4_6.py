"""
Class 7 Maths (Ganita Prakash Part-II) — Chapter 2: Operations with Integers
Parts 4..6 Slide Definitions (100% textbook coverage pp. 38-46 + 3 Classic PYQs, >= 5 rows/slide, ZERO ★ stars on screen)
"""

def row(tag, typ, txt, vo):
    return {"tag": tag, "type": typ, "txt": txt, "vo": vo}

def slide(mode, badge, title, q, hook_vo, rows, diag):
    return {"mode": mode, "badge": badge, "title": title, "q": q, "hook_vo": hook_vo, "rows": rows, "diag": diag}


PARTS_4_6 = [
    # ==================== PART 4: Division, Properties of Expressions & Pattern Machines (pp. 38-42) ====================
    {
        "pnum": 4,
        "slug": "maths7_p2_ch2_part4_16x9",
        "slides": [
            slide(
                "CONCEPT", "DIVISION • PP. 38-39 • PYQ",
                "Division of Integers & Sign Rules",
                "Q: Evaluate (-100) ÷ 25, (-100) ÷ (-4), and 50 ÷ (-25), and summarise the integer division sign rules. (pp. 38-39)",
                "Division is just multiplication in reverse! Let us see how Brahmagupta's sign rules work for dividing integers.",
                [
                    row("REVERSE MULT", "formula", "a ÷ b = ? means: What must multiply b to get a? (b x ? = a).", "To divide a by b, ask: what number multiplied by b gives a?"),
                    row("EX 1 (-100 ÷ 25)", "step", "25 x (-4) = -100  =>  (-100) ÷ 25 = -4  [Rule: (-a) ÷ b = -(a ÷ b)].", "Since 25 times minus 4 is minus 100, minus 100 divided by 25 is minus 4."),
                    row("EX 2 (-100 ÷ -4)", "step", "(-4) x 25 = -100  =>  (-100) ÷ (-4) = +25  [Rule: (-a) ÷ (-b) = a ÷ b].", "Since minus 4 times 25 is minus 100, minus 100 divided by minus 4 is plus 25!"),
                    row("EX 3 (50 ÷ -25)", "step", "(-25) x (-2) = 50  =>  50 ÷ (-25) = -2  [Rule: a ÷ (-b) = -(a ÷ b)].", "And 50 divided by minus 25 is minus 2."),
                    row("ANSWER", "ans", "Same signs -> POSITIVE (+)  |  Opposite signs -> NEGATIVE (-) (with b ≠ 0)!", "Just like multiplication: same signs give positive, opposite signs give negative!"),
                ],
                {"type": "p2c2_p4_s1_division_rules"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 39 • Q1(a)-(b)",
                "p. 39 Q1(a)-(b): 14 x (-15) and -16 x (-5)",
                "Q1(a)-(b): Find the values of: (a) 14 x (-15) and (b) -16 x (-5). (p. 39)",
                "",
                [
                    row("SIGN RULE", "formula", "(+) x (-) = (-)   |   (-) x (-) = (+).", "Let us solve both multiplications cleanly."),
                    row("PART (a) SPLIT", "step", "14 x (-15): Opposite signs -> -(14 x 15) = -(14 x 10 + 14 x 5).", "For 14 times minus 15, the answer is negative. Split 15 as 10 plus 5."),
                    row("PART (a) VALUE", "step", "-(140 + 70) = -210.", "140 plus 70 is 210, so the product is minus 210."),
                    row("PART (b) VALUE", "step", "(-16) x (-5): Same signs (-) and (-) -> +(16 x 5) = +80.", "For minus 16 times minus 5, both are negative, so plus 80!"),
                    row("ANSWER", "ans", "(a) 14 x (-15) = -210   |   (b) (-16) x (-5) = +80.", "Answers: minus 210 and plus 80!"),
                ],
                {"type": "p2c2_p4_s2_p39_q1ab"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 39 • Q1(c)-(d)",
                "p. 39 Q1(c)-(d): 36 ÷ (-18) and (-46) ÷ (-23)",
                "Q1(c)-(d): Find the values of: (c) 36 ÷ (-18) and (d) (-46) ÷ (-23). (p. 39)",
                "",
                [
                    row("SIGN RULE", "formula", "(+) ÷ (-) = (-)   |   (-) ÷ (-) = (+).", "Now apply the integer division sign rules."),
                    row("PART (c) SETUP", "step", "36 ÷ (-18): Opposite signs (+ and -) -> -(36/18).", "For 36 divided by minus 18, opposite signs give a negative quotient."),
                    row("PART (c) VALUE", "step", "-(36/18) = -2.", "36 divided by 18 is 2, so the answer is minus 2."),
                    row("PART (d) VALUE", "step", "(-46) ÷ (-23): Same signs (- and -) -> +(46/23) = +2.", "For minus 46 divided by minus 23, same signs give plus 2!"),
                    row("ANSWER", "ans", "(c) -2   |   (d) +2.", "Answers: minus 2 and plus 2!"),
                ],
                {"type": "p2c2_p4_s3_p39_q1cd"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 39 • Q2 • PYQ",
                "p. 39 Q2: Freezing Room Temperature After 10 Hours",
                "Q2: A freezing process lowers room temperature from 32°C at 5°C every hour. What will the temperature be 10 hours after it begins? (p. 39)",
                "",
                [
                    row("GIVEN", "step", "Initial Temp = +32°C | Rate = -5°C per hour | Time = 10 hours.", "The room starts at 32 degrees Celsius and drops by 5 degrees every hour for 10 hours."),
                    row("TOTAL CHANGE", "formula", "Total Drop = 10 x (-5°C) = -50°C.", "In 10 hours, the temperature changes by 10 times minus 5, which is minus 50 degrees."),
                    row("FINAL TEMP", "step", "Final Temp = 32 + (-50) = 32 - 50.", "Add that change to the starting temperature: 32 plus minus 50."),
                    row("COMPUTE", "step", "32 - 50 = -18°C.", "32 minus 50 gives minus 18 degrees Celsius."),
                    row("ANSWER", "ans", "Room temperature after 10 hours = -18°C.", "So after 10 hours, the room is at minus 18 degrees Celsius!"),
                ],
                {"type": "p2c2_p4_s4_p39_q2_freeze"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 39 • Q3(a) • PYQ",
                "p. 39 Q3(a): Cement Company Monthly Profit or Loss",
                "Q3(a): Profit = +₹8/white bag, Loss = -₹5/grey bag. Find profit/loss for 3,000 white & 5,000 grey bags sold. (p. 39)",
                "",
                [
                    row("GIVEN", "step", "White bag = +₹8 (3,000 sold) | Grey bag = -₹5 (5,000 sold).", "Represent profit as plus 8 rupees and loss as minus 5 rupees per bag."),
                    row("WHITE PROFIT", "step", "3,000 x (+8) = +₹24,000.", "Profit from 3,000 white bags is plus 24,000 rupees."),
                    row("GREY LOSS", "step", "5,000 x (-5) = -₹25,000.", "Loss from 5,000 grey bags is minus 25,000 rupees."),
                    row("NET RESULT", "formula", "Net = 24,000 + (-25,000) = -₹1,000.", "Adding them: 24,000 plus minus 25,000 equals minus 1,000 rupees."),
                    row("ANSWER", "ans", "Net Result = -₹1,000 -> A LOSS of ₹1,000!", "Negative sign means a net loss of 1,000 rupees!"),
                ],
                {"type": "p2c2_p4_s5_p39_q3a"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 39 • Q3(b) • PYQ",
                "p. 39 Q3(b): White Bags Needed for Zero Profit/Loss",
                "Q3(b): If 6,400 grey cement bags are sold, how many white cement bags must be sold for neither profit nor loss? (p. 39)",
                "",
                [
                    row("GIVEN", "step", "Grey bags = 6,400 at -₹5/bag | White profit = +₹8/bag.", "If 6,400 grey bags are sold, we want total profit plus loss to equal zero!"),
                    row("GREY LOSS", "step", "Loss on grey bags = 6,400 x (-5) = -₹32,000.", "Total loss on grey bags is minus 32,000 rupees."),
                    row("BREAK-EVEN", "formula", "White Profit + (-32,000) = 0  =>  White Profit needed = +₹32,000.", "To balance out minus 32,000, white cement must earn plus 32,000 rupees."),
                    row("DIVIDE BY 8", "step", "White bags = 32,000/8 = 4,000 bags.", "Divide 32,000 by 8 rupees per bag to get 4,000."),
                    row("ANSWER", "ans", "The company must sell 4,000 bags of white cement!", "So 4,000 white cement bags give neither profit nor loss!"),
                ],
                {"type": "p2c2_p4_s6_p39_q3b"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 39 • Q4(a)-(c)",
                "p. 39 Q4(a)-(c): Fill in the Blank Integer Equations",
                "Q4(a)-(c): Replace the blank: (a) (-3) x ___ = 27, (b) 5 x ___ = (-35), (c) ___ x (-8) = (-56). (p. 39)",
                "",
                [
                    row("METHOD", "formula", "Missing Factor = Product ÷ Known Factor!", "To find a missing factor in multiplication, divide the product by the known factor!"),
                    row("PART (a)", "step", "(-3) x ___ = 27  =>  27 ÷ (-3) = -9  (Check: -3 x -9 = +27!).", "For part a: 27 divided by minus 3 is minus 9."),
                    row("PART (b)", "step", "5 x ___ = -35  =>  (-35) ÷ 5 = -7  (Check: 5 x -7 = -35!).", "For part b: minus 35 divided by 5 is minus 7."),
                    row("PART (c)", "step", "___ x (-8) = -56  =>  (-56) ÷ (-8) = +7  (Check: 7 x -8 = -56!).", "For part c: minus 56 divided by minus 8 is plus 7."),
                    row("ANSWER", "ans", "(a) -9   |   (b) -7   |   (c) 7.", "Blanks are minus 9, minus 7, and 7!"),
                ],
                {"type": "p2c2_p4_s7_p39_q4abc"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 39 • Q4(d)-(f)",
                "p. 39 Q4(d)-(f): Fill in the Blank Division & Products",
                "Q4(d)-(f): Replace the blank: (d) ___ x (-12) = 132, (e) ___ ÷ (-8) = 7, (f) ___ ÷ 12 = -11. (p. 39)",
                "",
                [
                    row("METHOD", "formula", "Missing Dividend = Quotient x Divisor!", "To find a missing dividend in division, multiply the quotient by the divisor!"),
                    row("PART (d)", "step", "___ x (-12) = 132  =>  132 ÷ (-12) = -11.", "For part d: 132 divided by minus 12 equals minus 11."),
                    row("PART (e)", "step", "___ ÷ (-8) = 7  =>  7 x (-8) = -56.", "For part e: 7 times minus 8 equals minus 56."),
                    row("PART (f)", "step", "___ ÷ 12 = -11  =>  (-11) x 12 = -132.", "For part f: minus 11 times 12 equals minus 132."),
                    row("ANSWER", "ans", "(d) -11   |   (e) -56   |   (f) -132.", "Blanks are minus 11, minus 56, and minus 132!"),
                ],
                {"type": "p2c2_p4_s8_p39_q4def"}
            ),
            slide(
                "CONCEPT", "ASSOCIATIVE & MANY -1s • PP. 39-40 • PYQ",
                "Associativity & Sign of Multiplying Many (-1)s",
                "Q: Verify associativity for 5 x (-3) x 4 and generalise the sign rule for multiplying many negative integers (Math Talk). (pp. 39-40)",
                "",
                [
                    row("GROUPING", "step", "(5 x -3) x 4 = -15 x 4 = -60  |  5 x (-3 x 4) = 5 x (-12) = -60  |  (5x4)x(-3) = -60.", "Grouping 5, minus 3, and 4 in ANY order gives minus 60!"),
                    row("ASSOCIATIVE LAW", "formula", "a x (b x c) = (a x b) x c  for all integers a, b, c!", "Integer multiplication is associative — you can group factors however you like."),
                    row("MANY -1s", "step", "(-1)x(-1) = +1 (2 negs)  |  (-1)x(-1)x(-1) = -1 (3 negs)  |  4 negs = +1!", "Watch the powers of minus 1: 2 negatives give plus 1, 3 give minus 1, 4 give plus 1!"),
                    row("GENERAL RULE", "formula", "EVEN count of negative factors -> POSITIVE (+)  |  ODD count -> NEGATIVE (-).", "Count the negative factors: even count gives positive, odd count gives negative! (Note: book p.40 had a print typo on 5x(-1); 5 negatives is -1!)."),
                    row("ANSWER", "ans", "Associative: a x (b x c) = (a x b) x c  |  Even negs = +, Odd negs = -.", "Associativity and the odd-even negative count rule make multi-factor products effortless!"),
                ],
                {"type": "p2c2_p4_s9_assoc_many_neg"}
            ),
            slide(
                "CONCEPT", "DISTRIBUTIVE • PP. 40-41 • PYQ",
                "Distributive Property & Token Rectangle Grid",
                "Q: Verify a x (b + c) = (a x b) + (a x c) using tokens for 4 x (2 + (-3)) and Try This: -4 x (2 + (-3)). (pp. 40-41)",
                "",
                [
                    row("DISTRIBUTIVE", "formula", "a x (b + c) = (a x b) + (a x c)  for all integers a, b, c.", "The distributive property connects multiplication and addition!"),
                    row("TOKEN GRID (+4)", "step", "4 rows of (2 green + 3 red) = 4x2 (8 green) + 4x(-3) (12 red) = 8 - 12 = -4!", "In 4 times (2 plus minus 3), 4 rows of 2 greens and 3 reds split cleanly into 8 greens and 12 reds, leaving minus 4."),
                    row("CHECK BOTH", "step", "4 x (2 + (-3)) = 4 x (-1) = -4  ->  EXACT match!", "And 4 times minus 1 is also minus 4!"),
                    row("TRY THIS (-4)", "step", "-4 x (2 + (-3)): Flip every token (additive inverse!) -> 8 red + 12 green = +4!", "For minus 4 times (2 plus minus 3), taking the inverse flips the 8 greens to 8 reds and 12 reds to 12 greens, giving plus 4!"),
                    row("ANSWER", "ans", "4 x (2 + (-3)) = -4  |  (-4) x (2 + (-3)) = +4  |  a x (b + c) = ab + ac!", "Distributive property holds for ALL integers!"),
                ],
                {"type": "p2c2_p4_s10_distributive_grid"}
            ),
            slide(
                "ACTIVITY", "PICK THE PATTERN • PP. 41-42",
                "Pattern Machine 1 & Machine 2 (pp. 41-42)",
                "Q: Find the rule for Machine 1 and Machine 2, and fill in the missing output for (-10, -12, -9). (pp. 41-42)",
                "",
                [
                    row("MACHINE 1", "formula", "Rule 1: a + b - c  (Check: 5 + 8 - 3 = 10, -4 + (-1) - (-6) = 1).", "Machine 1 takes a, b, c and computes a plus b minus c!"),
                    row("M1 LAST ROW", "step", "(-10) + (-12) - (-9) = -22 + 9 = -13.", "For the last row: minus 10 plus minus 12 minus minus 9 equals minus 22 plus 9, which is minus 13!"),
                    row("MACHINE 2", "formula", "Rule 2: -(a x b) - c  (Check: -(4x8) - (-3) = -29, -(6x-11) - 12 = 54!).", "Now look at Machine 2: 4, 8, -3 gives -29, and 6, -11, 12 gives 54 — the rule is minus (a times b) minus c!"),
                    row("M2 LAST ROW", "step", "-((-10) x (-12)) - (-9) = -(120) + 9 = -111.", "Apply it to (-10, -12, -9): minus 120 plus 9 equals minus 111!"),
                    row("ANSWER", "ans", "Machine 1 Blank = -13  |  Machine 2 Rule = -(a x b) - c, Blank = -111!", "Both pattern machines cracked!"),
                ],
                {"type": "p2c2_p4_s11_machines_1_2"}
            ),
        ],
    },

    # ==================== PART 5: Figure it Out Exercise Q1-Q9 (pp. 42-43) ====================
    {
        "pnum": 5,
        "slug": "maths7_p2_ch2_part5_16x9",
        "slides": [
            slide(
                "EXERCISE", "FIGURE IT OUT P. 42 • Q1(a)-(c)",
                "p. 42 Q1(a)-(c): Multi-Step Integer Products",
                "Q1: Find the values of: (a) (-5) x (18 + (-3)), (b) (-7) x 4 x (-1), (c) (-2) x (-1) x (-5) x (-3). (p. 42)",
                "",
                [
                    row("PART (a)", "step", "(-5) x (18 + (-3)) = (-5) x 15 = -75.", "In part a, simplify inside brackets first: 18 plus minus 3 is 15, then minus 5 times 15 is minus 75."),
                    row("PART (b)", "step", "(-7) x 4 x (-1): 2 negatives (EVEN) -> + (7 x 4 x 1) = +28.", "In part b, two negatives make positive, so 7 times 4 times 1 is plus 28."),
                    row("PART (c) COUNT", "formula", "(-2) x (-1) x (-5) x (-3): 4 negative factors (EVEN) -> POSITIVE!", "In part c, count the negative signs: there are 4 negatives — an EVEN number, so positive!"),
                    row("PART (c) VALUE", "step", "+(2 x 1 x 5 x 3) = +30.", "Multiply magnitudes: 2 times 1 times 5 times 3 equals plus 30."),
                    row("ANSWER", "ans", "(a) -75   |   (b) +28   |   (c) +30.", "Answers: minus 75, 28, and 30!"),
                ],
                {"type": "p2c2_p5_s1_p42_q1"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 42 • Q2(a)-(c)",
                "p. 42 Q2(a)-(c): Integer Divisions",
                "Q2: Find the values of: (a) (-27) ÷ 9, (b) 84 ÷ (-4), (c) (-56) ÷ (-2). (p. 42)",
                "",
                [
                    row("SIGN RULE", "formula", "Opposite signs -> (-)   |   Same signs -> (+).", "Let us evaluate all three divisions using our sign rules."),
                    row("PART (a)", "step", "(-27) ÷ 9 = -(27/9) = -3.", "Minus 27 divided by 9 has opposite signs, so minus 3."),
                    row("PART (b)", "step", "84 ÷ (-4) = -(84/4) = -21.", "84 divided by minus 4 has opposite signs, so minus 21."),
                    row("PART (c)", "step", "(-56) ÷ (-2) = +(56/2) = +28.", "Minus 56 divided by minus 2 has the same signs, so plus 28!"),
                    row("ANSWER", "ans", "(a) -3   |   (b) -21   |   (c) +28.", "Answers: minus 3, minus 21, and 28!"),
                ],
                {"type": "p2c2_p5_s2_p42_q2"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 42 • Q3(a)-(e) • PYQ",
                "p. 42 Q3(a)-(e): Which Integer Multiplied by (-1)?",
                "Q3: Find the integer whose product with (-1) is: (a) 27, (b) -31, (c) -1, (d) 1, (e) 0. (p. 42)",
                "",
                [
                    row("RULE", "formula", "x * (-1) = -x  (Multiplying by -1 gives the ADDITIVE INVERSE!).", "Remember: multiplying any integer by minus 1 flips its sign! So to undo it, just flip the target's sign."),
                    row("(a) & (b)", "step", "(a) (-27) x (-1) = 27 -> -27  |  (b) (31) x (-1) = -31 -> +31.", "To get 27, multiply minus 27 by minus 1. To get minus 31, multiply plus 31."),
                    row("(c) & (d)", "step", "(c) (1) x (-1) = -1 -> +1  |  (d) (-1) x (-1) = 1 -> -1.", "To get minus 1, use plus 1. To get plus 1, use minus 1."),
                    row("(e) ZERO", "step", "(e) 0 x (-1) = 0 -> 0 (Zero is its own additive inverse!).", "And for 0, 0 times minus 1 is 0!"),
                    row("ANSWER", "ans", "(a) -27  |  (b) 31  |  (c) 1  |  (d) -1  |  (e) 0.", "All five integers solved!"),
                ],
                {"type": "p2c2_p5_s3_p42_q3"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 42 • Q4",
                "p. 42 Q4: Flip All Signs Trick Without Calculating!",
                "Q4: If 47 - 56 + 14 - 8 + 2 - 8 + 5 = -4, find -47 + 56 - 14 + 8 - 2 + 8 - 5 without calculating. (p. 42)",
                "",
                [
                    row("GIVEN", "step", "S = 47 - 56 + 14 - 8 + 2 - 8 + 5 = -4.", "Notice that EVERY single term in the second expression has the exact opposite sign of the first!"),
                    row("FACTOR OUT -1", "formula", "-47 + 56 - 14 + 8 - 2 + 8 - 5 = (-1) x (47 - 56 + 14 - 8 + 2 - 8 + 5).", "By the distributive property, factor out minus 1 from every term!"),
                    row("SUBSTITUTE", "step", "= (-1) x S = (-1) x (-4).", "Substitute S equals minus 4."),
                    row("COMPUTE", "step", "= +4.", "Minus 1 times minus 4 equals plus 4!"),
                    row("ANSWER", "ans", "-47 + 56 - 14 + 8 - 2 + 8 - 5 = +4.", "Zero arithmetic needed — just flip the sign of -4 to +4!"),
                ],
                {"type": "p2c2_p5_s4_p42_q4"}
            ),
            slide(
                "ACTIVITY", "COLLATZ CONJECTURE • PP. 42-43 • Q5",
                "pp. 42-43 Q5: Modified Integer Collatz Conjecture",
                "Q5: Rule: If even, take half; if odd, multiply by -3 and add 1. Trace -7, -21, and -6. (pp. 42-43)",
                "",
                [
                    row("RULE", "formula", "Even n -> n/2   |   Odd n -> (-3)n + 1.", "Let us test the modified integer Collatz rule! Even numbers halve; odd numbers multiply by minus 3 and add 1."),
                    row("START -7", "step", "-7 -> 22 -> 11 -> -32 -> -16 -> -8 -> -4 -> -2 -> -1 -> 4 -> 2 -> 1!", "Starting at -7: -7(-3)+1 = 22, half is 11, 11(-3)+1 = -32, halve down to -1, then -1(-3)+1 = 4 -> 2 -> 1!"),
                    row("START -21", "step", "-21 -> 64 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1 (hits power of 2 immediately!).", "Starting at -21: -21(-3)+1 = 64, which halves straight down 32, 16, 8, 4, 2, 1!"),
                    row("START -6", "step", "-6 -> -3 -> 10 -> 5 -> -14 -> -7 -> 22 -> 11 -> -32 -> ... -> 1!", "Starting at -6: half is -3, then 10, 5, -14, -7, joining the exact -7 chain to 1!"),
                    row("ANSWER", "ans", "All three (-7, -21, -6) eventually reach the 4 -> 2 -> 1 loop!", "Every path lands on 1!"),
                ],
                {"type": "p2c2_p5_s5_p42_q5_collatz"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 43 • Q6(a) • PYQ",
                "p. 43 Q6(a): Anita's Test Score (+4 / -2)",
                "Q6(a): +4 for correct, -2 for incorrect. Anita answered ALL questions, scored 40 with 15 correct. Find incorrect & total questions. (p. 43)",
                "",
                [
                    row("GIVEN", "step", "Correct = +4 | Incorrect = -2 | Anita's Total = 40 | Correct = 15.", "Anita answered all questions, got 15 right, and scored 40 marks."),
                    row("CORRECT MARKS", "step", "Marks for 15 correct = 15 x 4 = +60 marks.", "Her 15 correct answers earned 60 marks."),
                    row("WRONG MARKS", "formula", "Marks for incorrect = Total - Correct = 40 - 60 = -20 marks.", "So she lost 40 minus 60 equals minus 20 marks on wrong answers."),
                    row("INCORRECT COUNT", "step", "Incorrect answers = (-20) ÷ (-2) = 10.", "Divide minus 20 by minus 2 per wrong answer: 10 incorrect!"),
                    row("ANSWER", "ans", "Incorrect = 10  |  Total questions = 15 + 10 = 25!", "Since she answered all questions, there are 25 questions in the test!"),
                ],
                {"type": "p2c2_p5_s6_p43_q6a_anita"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 43 • Q6(b) • PYQ",
                "p. 43 Q6(b): Anil's Score (-10) & Unanswered Check",
                "Q6(b): In the same 25-Q test (+4 / -2), Anil scored -10 with 5 correct. How many incorrect? Did he leave any unanswered? (p. 43)",
                "",
                [
                    row("GIVEN", "step", "Total Qs = 25 (from 6a) | Anil's Total = -10 | Correct = 5.", "Anil took the same 25-question test, got 5 right, and scored minus 10."),
                    row("CORRECT MARKS", "step", "Marks for 5 correct = 5 x 4 = +20 marks.", "His 5 correct answers gave him 20 marks."),
                    row("WRONG MARKS", "formula", "Marks for incorrect = -10 - 20 = -30 marks.", "Subtracting 20 from minus 10 gives minus 30 marks from wrong answers."),
                    row("INCORRECT COUNT", "step", "Incorrect answers = (-30) ÷ (-2) = 15.", "Dividing minus 30 by minus 2 gives 15 incorrect answers!"),
                    row("ANSWER", "ans", "Incorrect = 15 | Attempted = 5 + 15 = 20 < 25 -> YES, left 5 unanswered!", "He attempted 20 out of 25, so he left 5 questions unanswered!"),
                ],
                {"type": "p2c2_p5_s7_p43_q6b_anil"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 43 • Q7 & Q8",
                "p. 43 Q7 Machine 3 & Q8 Room Temperature Drop",
                "Q7: Find Machine 3's rule & blank (-16, -6, -9). Q8: Temp starts at 8°C and drops 5°C/hr; write expression after 4 hours. (p. 43)",
                "",
                [
                    row("Q7 PATTERN", "formula", "Machine 3 Rule: a - (b x c)  [Check: 4 - 8(-3) = 28; 6 - 9(6) = -48].", "For Question 7's machine: 4 minus 8 times minus 3 is 28; 6 minus 9 times 6 is minus 48!"),
                    row("Q7 BLANK", "step", "(-16) - (-6 x -9) = -16 - 54 = -70.", "Apply it to (-16, -6, -9): minus 16 minus 54 equals minus 70!"),
                    row("Q8 SETUP", "step", "Start = 8°C | Drops 5°C/hr (-5) for 4 hours.", "For Question 8: current temperature is 8 degrees and drops 5 degrees per hour for 4 hours."),
                    row("Q8 EXPRESSION", "formula", "Expression = 8 + 4 x (-5)  [or 8 - 4 x 5] = 8 - 20 = -12°C.", "The expression is 8 plus 4 times minus 5, which equals minus 12 degrees Celsius!"),
                    row("ANSWER", "ans", "Q7 Blank = -70 (Rule: a - b x c)  |  Q8 = 8 + 4 x (-5) = -12°C.", "Both Q7 and Q8 solved!"),
                ],
                {"type": "p2c2_p5_s8_p43_q7_q8"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 43 • Q9(a)-(b)",
                "p. 43 Q9: 3 Consecutive Numbers With Product -6 & 120",
                "Q9: Find 3 consecutive numbers with a product of (a) -6 and (b) 120. (p. 43)",
                "",
                [
                    row("PART (a) SIGN", "formula", "Product = -6 (NEGATIVE) -> Either 1 negative or 3 negative numbers!", "For part a, the product of 3 consecutive integers is minus 6 — negative!"),
                    row("PART (a) CHECK", "step", "Try (-3), (-2), (-1): (-3) x (-2) x (-1) = (+6) x (-1) = -6!", "Check minus 3, minus 2, and minus 1: three negatives give minus 6!"),
                    row("PART (b) ESTIMATE", "step", "Product = 120 (cube root of 120 is near 5 -> test around 5!).", "For part b, 120 is close to 5 cubed (125), so test 4, 5, 6!"),
                    row("PART (b) CHECK", "step", "4 x 5 x 6 = 20 x 6 = 120! (All 3 consecutive & positive).", "4 times 5 times 6 equals 120!"),
                    row("ANSWER", "ans", "(a) -3, -2, -1   |   (b) 4, 5, 6.", "Answers: (-3, -2, -1) and (4, 5, 6)!"),
                ],
                {"type": "p2c2_p5_s9_p43_q9"}
            ),
        ],
    },

    # ==================== PART 6: Pibs Coins, Q11-Q16, 3 PYQs, Summary & Terhüchü (pp. 43-46) ====================
    {
        "pnum": 6,
        "slug": "maths7_p2_ch2_part6_16x9",
        "slides": [
            slide(
                "EXERCISE", "PIBS COINS PP. 43-44 • Q10(a)-(h)",
                "pp. 43-44 Q10: Alien 'Pibs' Coins (+13 and -9)",
                "Q10: Using +13 and -9 pibs coins, make: (a)+20, (b)+40, (c)-50, (d)+8, (e)+10, (f)-2, (g)+1, (h)1568. (pp. 43-44)",
                "",
                [
                    row("KEY EQUATION", "formula", "Value = 13x - 9y (using x coins of +13 and y coins of -9).", "With +13 and -9 pibs coins, notice 13 minus 9 equals +4!"),
                    row("(a) & (b) & (d)", "step", "(d)+8: 2(+13)+2(-9) | (a)+20: 5(+13)+5(-9) | (b)+40: 10(+13)+10(-9).", "Using equal pairs of +13 and -9 (each pair = +4): 2 pairs make +8, 5 pairs make +20, 10 pairs make +40!"),
                    row("(c) & (f)", "step", "(c)-50: 1(+13) + 7(-9) = 13-63 | (f)-2: 4(+13) + 6(-9) = 52-54.", "For -50: 13 minus 63. For -2: 52 minus 54!"),
                    row("(e) & (g) +1", "step", "(e)+10: 7(+13)+9(-9)=91-81 | (g)+1: 7(+13)+10(-9)=91-90 = +1!", "And look at +1: 7 coins of +13 (91) plus 10 coins of -9 (-90) makes +1!"),
                    row("ANSWER (h)", "ans", "(h) 1568 YES! 122(+13) + 2(-9) = 1586 - 18 = 1568 (or repeat +1 1568 times!).", "Since we can make +1, we can make ANY integer — including 1568!"),
                ],
                {"type": "p2c2_p6_s1_p44_q10_pibs"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 44 • Q11(a)-(d)",
                "p. 44 Q11(a)-(d): Brackets, Products & Divisions",
                "Q11: Find: (a) (32x(-18))÷(-36), (b) 32÷((-36)x(-18)), (c) (25x(-12))÷(45x(-27)), (d) (280x(-7))÷((-8)x(-35)). (p. 44)",
                "",
                [
                    row("PART (a)", "step", "(32 x -18) ÷ (-36) = (-576) ÷ (-36) = +16 [Shortcut: (-18)/(-36) = 1/2 -> 32/2 = 16!].", "For part a, cancel -18 and -36 to get 32 divided by 2 equals 16!"),
                    row("PART (b)", "step", "32 ÷ ((-36) x (-18)) = 32/648 = 4/81.", "For part b, (-36) times (-18) is +648, and 32/648 simplifies by 8 to 4/81."),
                    row("PART (c)", "step", "(25 x -12) ÷ (45 x -27) = (-300)/(-1215) = 20/81.", "For part c, divide top and bottom by -15 to get 20/81."),
                    row("PART (d)", "step", "(280 x -7) ÷ ((-8) x (-35)) = (-1960)/280 = -7.", "For part d, (-8) times (-35) is +280, which cancels 280 cleanly to leave minus 7!"),
                    row("ANSWER", "ans", "(a) 16   |   (b) 4/81   |   (c) 20/81   |   (d) -7.", "All four bracketed expressions simplified!"),
                ],
                {"type": "p2c2_p6_s2_p44_q11"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 44 • Q12",
                "p. 44 Q12: Arrange 6 Expressions in Increasing Order",
                "Q12: Arrange in increasing order: (a)(-348)+(-1064), (b)(-348)-(-1064), (c)348-(-1064), (d)(-348)x(-1064), (e)348x(-1064), (f)348x964. (p. 44)",
                "",
                [
                    row("EVALUATE NEGS", "step", "(e) 348 x (-1064) = -370,272 (huge negative!)  |  (a) -348 - 1064 = -1,412.", "First find the negative values: (e) is a huge negative -370,272, and (a) is -1,412."),
                    row("EVALUATE SMALL +", "step", "(b) -348 + 1064 = +716  |  (c) 348 + 1064 = +1,412.", "Next, (b) is +716 and (c) is +1,412."),
                    row("EVALUATE BIG +", "step", "(f) 348 x 964 = +335,472  |  (d) (-348) x (-1064) = +370,272.", "Finally, (f) is 335,472, and (d) is the largest at +370,272!"),
                    row("ORDER CHECK", "formula", "Smallest (most negative) -> Largest (most positive).", "Arrange from smallest on the left to largest on the right."),
                    row("ANSWER", "ans", "(e) < (a) < (b) < (c) < (f) < (d)!", "Increasing order: e, then a, b, c, f, and d!"),
                ],
                {"type": "p2c2_p6_s3_p44_q12"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 44 • Q13 & Q14",
                "p. 44 Q13 & Q14: Distributive Shortcuts",
                "Q13: Given (-548)x972 = -532656, find (a)(-547)x972, (b)(-548)x971, (c)(-547)x971. Q14: 207x(-33+7)=-5382 -> -207x(33-7). (p. 44)",
                "",
                [
                    row("Q13(a)", "step", "(-547) x 972 = (-548 + 1) x 972 = -532656 + 972 = -531,684.", "For Q13(a), add one 972 to minus 532,656 to get minus 531,684."),
                    row("Q13(b)", "step", "(-548) x 971 = (-548) x (972 - 1) = -532656 + 548 = -532,108.", "For Q13(b), subtracting (-548) adds 548, giving minus 532,108."),
                    row("Q13(c)", "step", "(-547) x 971 = (-547) x (972 - 1) = -531684 + 547 = -531,137.", "For Q13(c), take part (a) and add 547 to get minus 531,137."),
                    row("Q14 FLIP", "formula", "-207 x (33 - 7) = 207 x (-(33 - 7)) = 207 x (-33 + 7) = -5,382!", "In Q14, moving the minus sign inside (33 - 7) gives (-33 + 7) — the exact same expression!"),
                    row("ANSWER", "ans", "Q13: -531,684 | -532,108 | -531,137   &&   Q14: -5,382.", "Smart distributive shortcuts save huge calculations!"),
                ],
                {"type": "p2c2_p6_s4_p44_q13_q14"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 44 • Q15 & Q16",
                "p. 44 Q15 Max/Min & Q16 Fill Blanks (5 Ways)",
                "Q15: Use 3, -2, 5, -6 and +, -, x once each for (a) max & (b) min. Q16: Give 5 solutions for (a) a + b x c = -36, (b) (a - b) x c = 12, (c) a - (b - c) = -1. (p. 44)",
                "",
                [
                    row("Q15(a) MAX", "formula", "((-2) - (3 + 5)) x (-6) = (-10) x (-6) = +60!", "To maximize with -6, make the other bracket -10: (-2 - (3 + 5)) times -6 equals +60!"),
                    row("Q15(b) MIN", "formula", "((3 - (-2)) + 5) x (-6) = (+10) x (-6) = -60!", "To minimize, make +10 times -6 equals -60!"),
                    row("Q16(a) = -36", "step", "0 + (-6)x6 | -6 + 5x(-6) | 4 + (-8)x5 | -16 + (-4)x5 | 14 + (-5)x10.", "For Q16(a), five easy ways to make -36 using multiplication first!"),
                    row("Q16(b) & (c)", "step", "(b) (5-1)x3, (7-1)x2, (1-4)x(-4), (10-4)x2, (0-12)x(-1) | (c) 1-(3-1), 0-(2-1), 2-(4-1), -1-(1-1), 5-(7-1).", "And five clean integer solutions each for (b) 12 and (c) -1!"),
                    row("ANSWER", "ans", "Q15 Max = +60, Min = -60  |  Q16: 5 integer sets verified for each!", "Both Q15 and Q16 solved completely!"),
                ],
                {"type": "p2c2_p6_s5_p44_q15_q16"}
            ),
            slide(
                "EXAMPLE", "CBSE / KV PYQS • IMPORTANT",
                "3 Classic Exam PYQs: Distributive, Test & Mine Shaft",
                "PYQs: (1) 53x(-9) - (-109)x53, (2) Mohan scores 30 with 10 right (+5/-2), (3) Elevator +10 m to -350 m at 6 m/min. (Exam PYQs)",
                "",
                [
                    row("PYQ 1 (DISTRIB.)", "formula", "53x(-9) - (-109)x53 = 53x(-9 + 109) = 53 x 100 = 5,300!", "PYQ 1: Factor out 53 using distributivity! Minus of minus 109 becomes +109, so 53 times 100 is 5,300!"),
                    row("PYQ 2 (TEST)", "step", "10 x 5 = 50 -> Wrong marks = 30 - 50 = -20 -> (-20) ÷ (-2) = 10 wrong!", "PYQ 2: Mohan got 50 from right answers, so minus 20 from wrong ones, meaning 10 incorrect answers."),
                    row("PYQ 3 (DISPL.)", "step", "Elevator +10 m to -350 m -> Displacement = -350 - 10 = -360 m.", "PYQ 3: From +10 m to -350 m is a total drop of 360 metres."),
                    row("PYQ 3 (TIME)", "step", "Time = (-360) ÷ (-6 m/min) = 60 minutes (1 hour)!", "Divide -360 by -6 metres per minute to get 60 minutes, or 1 hour!"),
                    row("ANSWER", "ans", "PYQ 1 = 5,300  |  PYQ 2 = 10 wrong  |  PYQ 3 = 60 minutes (1 hour).", "Master these 3 exam favorites for guaranteed full marks!"),
                ],
                {"type": "p2c2_p6_s6_exam_pyqs"}
            ),
            slide(
                "SUMMARY", "SUMMARY & TERHÜCHÜ • PP. 45-46",
                "Chapter 2 Summary & Terhüchü Puzzle Time!",
                "Q: Recap Chapter 2 Summary (7x7 table & 5 rules) and Terhüchü board game (Assam & Nagaland). (pp. 45-46)",
                "",
                [
                    row("SIGN RULES", "formula", "Same signs (+,+ or -,-) -> POSITIVE | Opposite signs -> NEGATIVE (for x & ÷!).", "Rule 1 & 2: Same signs give positive; opposite signs give negative for both multiplication and division."),
                    row("3 LAWS", "formula", "Commutative: ab = ba | Associative: a(bc) = (ab)c | Distributive: a(b+c) = ab + ac.", "Integer multiplication obeys Commutative, Associative, and Distributive laws!"),
                    row("TERHÜCHÜ BOARD", "step", "Assam & Nagaland game: 16 squares + 4 corner triangles, 9 coins each!", "Now look at Puzzle Time: Terhüchü from Assam and Nagaland!"),
                    row("HOW TO WIN", "step", "Move 1 intersection or JUMP over opponent coins (multi-jumps allowed!) to capture all 9!", "Jump over an opponent's coin into a vacant spot behind it to capture it!"),
                    row("ANSWER", "ans", "Chapter 2 Mastered! Practice Terhüchü strategy & sign rules for 100%!", "Congratulations on completing Operations with Integers!"),
                ],
                {"type": "p2c2_p6_s7_summary_terhuchu"}
            ),
        ],
    },
]
