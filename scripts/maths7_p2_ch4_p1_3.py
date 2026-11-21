"""
Class 7 Maths (Ganita Prakash Part-II) — Chapter 4: Another Peek Beyond the Point
Parts 1..3 Slide Definitions (100% textbook coverage pp. 67-83, >= 5 rows/slide, ZERO ★ stars on screen)
"""

def row(tag, typ, txt, vo):
    return {"tag": tag, "type": typ, "txt": txt, "vo": vo}

def slide(mode, badge, title, q, hook_vo, rows, diag):
    return {"mode": mode, "badge": badge, "title": title, "q": q, "hook_vo": hook_vo, "rows": rows, "diag": diag}


PARTS_1_3 = [
    # ==================== PART 1: Sec 4.1 Recap, Tables & Dividing by 10/100/1000 (pp. 67-69) ====================
    {
        "pnum": 1,
        "slug": "maths7_p2_ch4_part1_16x9",
        "slides": [
            slide(
                "CONCEPT", "SEC 4.1 • P. 67 • TABLES",
                "4.1 Recap of Decimals: Jonali & Pallabi + Spices in kg",
                "Q: Complete Jonali & Pallabi's Fraction-Decimal Table (3/10, 4/100, 67/1000, 457/100, 71/100, 43/100, 9/100) and express 50 g, 100 g, 25 g, 250 g in kg. (p. 67)",
                "Welcome to Another Peek Beyond the Point! Decimals extend our Indian place value system to tenths, hundredths, and thousandths!",
                [
                    row("PLACE VALUE", "step", "27.53 = 2 Tens + 7 Ones + 5 Tenths (5/10) + 3 Hundredths (3/100).", "In 27.53, digits right of the point are tenths and hundredths."),
                    row("FRAC -> DEC (1)", "formula", "3/10 = 0.3  |  4/100 = 0.04  |  67/1000 = 0.067  |  457/100 = 4.57.", "Count zeros in the denominator to place the decimal point cleanly!"),
                    row("FRAC -> DEC (2)", "step", "71/100 = 0.71  |  43/100 = 0.43  |  9/100 = 0.09.", "Always pad with a leading zero when needed, like 9/100 = 0.09."),
                    row("SPICES (÷1000)", "step", "1 kg = 1000 g -> 50 g = 50/1000 = 0.05 kg | 100 g = 0.1 kg | 25 g = 0.025 kg | 250 g = 0.25 kg.", "To convert grams to kilograms, divide by 1,000!"),
                    row("ANSWER", "ans", "All 7 Jonali-Pallabi fractions & all 4 spice weights converted cleanly!", "Complete table and spice conversions verified!"),
                ],
                {"type": "p2c4_p1_s1_jonali_spices"}
            ),
            slide(
                "EXERCISE", "TABLE • P. 68 • EXPANDING",
                "p. 68 Table: Expanding the Numerator to Decimals",
                "Q: Complete the 4-column table for 254/1000, 847/10000, 173/100, and 23/1000. (p. 68)",
                "",
                [
                    row("ROW 1 (254/1000)", "step", "200/1000 + 50/1000 + 4/1000 = 2/10 + 5/100 + 4/1000 = 0.2 + 0.05 + 0.004 = 0.254.", "Split 254 into 200 + 50 + 4 over 1000, simplify, and write 0.254."),
                    row("ROW 2 (847/10000)", "formula", "8/100 + 4/1000 + 7/10000 = 0.08 + 0.004 + 0.0007 = 0.0847.", "For 847 over 10,000, we get 0.08 + 0.004 + 0.0007 = 0.0847."),
                    row("ROW 3 (173/100)", "step", "100/100 + 70/100 + 3/100 = 1 + 7/10 + 3/100 = 1 + 0.7 + 0.03 = 1.73.", "173 over 100 equals 1 + 0.7 + 0.03 = 1.73."),
                    row("ROW 4 (23/1000)", "step", "20/1000 + 3/1000 = 2/100 + 3/1000 = 0.02 + 0.003 = 0.023.", "23 over 1000 equals 0.02 + 0.003 = 0.023."),
                    row("ANSWER", "ans", "Complete 4-Column Table: 0.254 | 0.0847 | 1.73 | 0.023!", "Every single cell of the p. 68 table is complete!"),
                ],
                {"type": "p2c4_p1_s2_p68_table"}
            ),
            slide(
                "CONCEPT", "DIVIDE BY 10/100/1000 • PP. 68-69 • PYQ",
                "Math Talk: Dividing by 10, 100, 1000 (Decimal Jump Rule)",
                "Q: Frame a simple rule to divide any number by 10, 100, 1000 (e.g., 123÷10, 24÷100, 678÷1000, 12÷1000, 12345÷1000). (pp. 68-69)",
                "",
                [
                    row("STEP 1 & 2", "formula", "Write decimal point at end (123.) -> Count zeroes in divisor (10 -> 1, 100 -> 2, 1000 -> 3).", "Place a decimal point at the end of a whole number and count the zeroes in the divisor!"),
                    row("STEP 3 (JUMP)", "formula", "Shift the decimal point LEFT by that many places (pad leading zeroes if needed)!", "Jump the decimal point LEFT by that exact number of zeroes!"),
                    row("EX 1 (÷10, ÷100)", "step", "123 ÷ 10 = 12.3 (1 left)  |  24 ÷ 100 = 0.24 (2 left).", "123 divided by 10 jumps 1 left to 12.3; 24 divided by 100 jumps 2 left to 0.24."),
                    row("EX 2 (÷1000)", "step", "678 ÷ 1000 = 0.678  |  12 ÷ 1000 = 0.012  |  12345 ÷ 1000 = 12.345.", "For 12 divided by 1000, jump 3 left and pad a zero: 0.012!"),
                    row("ANSWER", "ans", "Divide by 10^k = Jump Decimal Point k Places LEFT!", "Clean, instant decimal division by powers of 10!"),
                ],
                {"type": "p2c4_p1_s3_div_10_1000"}
            ),
        ],
    },

    # ==================== PART 2: Sec 4.2 Decimal Multiplication, Ex 1-5 & Tables (pp. 69-74) ====================
    {
        "pnum": 2,
        "slug": "maths7_p2_ch4_part2_16x9",
        "slides": [
            slide(
                "EXAMPLE", "EXAMPLES 1-4 • PP. 69-70 • PYQ",
                "4.2 Decimal Multiplication: Examples 1-4",
                "Q: Solve Ex 1 (5 pens at ₹9.5), Ex 2 (12.5 km/l x 7.5 l), Ex 3 (Ajay 0.827 km x 2 x 6 days), Ex 4 (Rectangle 5.7 x 13.3 cm). (pp. 69-70)",
                "",
                [
                    row("EX 1 (PENS)", "step", "5 x 9.5 = 5/1 x 95/10 = 475/10 = ₹47.5.", "Convert decimals to fractions over 10, 100, 1000! Five pens cost 47.5 rupees."),
                    row("EX 2 (CAR)", "step", "12.5 x 7.5 = 125/10 x 75/10 = 9375/100 = 93.75 km.", "12.5 times 7.5 equals 9,375 over 100, which is 93.75 km."),
                    row("EX 3 (AJAY)", "step", "0.827 x 2 = 1.654 km/day -> 1.654 x 6 = 9924/1000 = 9.924 km/week.", "Ajay walks 9.924 km in 6 days!"),
                    row("EX 4 (AREA)", "formula", "Area = 5.7 x 13.3 = 57/10 x 133/10 = 7581/100 = 75.81 sq cm.", "Rectangle area is 75.81 square cm! (Math Talk: Yes! 2.5 x 4 = 10 & 0.25 x 8 = 2 are natural numbers!)."),
                    row("ANSWER", "ans", "Ex 1: ₹47.5 | Ex 2: 93.75 km | Ex 3: 9.924 km | Ex 4: 75.81 sq cm.", "All four examples solved cleanly!"),
                ],
                {"type": "p2c4_p2_s1_ex1_4"}
            ),
            slide(
                "CONCEPT", "DECIMAL PLACES TABLE • PP. 70-72 • PYQ",
                "Decimal-Place Counting Table & Example 5 (5.8 x 1.24)",
                "Q: Observe the decimal-places table (pp. 70-71), find 5.96 x 24.8 (given 596x248 = 147808), and solve Ex 5: 5.8 x 1.24. (pp. 70-72)",
                "",
                [
                    row("OBSERVE TABLE", "step", "9.5x5 (1+0=1 dp) | 12.5x7.5 (1+1=2 dp) | 1.64x6 (2+0=2 dp) | 5.7x13.35 (1+2=3 dp).", "Notice: decimal places in the product ALWAYS equal the SUM of decimal places in both factors!"),
                    row("GOLDEN RULE", "formula", "1) Multiply ignoring decimal points. 2) Count total decimal places & place point from RIGHT!", "Multiply as whole numbers first, then count total decimal places from the right!"),
                    row("MATH TALK", "step", "5.96 (2 dp) x 24.8 (1 dp) -> 2 + 1 = 3 dp -> 147.808!", "Since 596 x 248 = 147,808, 5.96 x 24.8 has 2 + 1 = 3 decimal places: 147.808!"),
                    row("EX 5 (5.8x1.24)", "step", "58 x 124 = 7192 -> 1 + 2 = 3 dp -> 7.192!", "For 5.8 x 1.24, 58 x 124 = 7,192, and 3 decimal places gives 7.192!"),
                    row("ANSWER", "ans", "5.96 x 24.8 = 147.808   |   5.8 x 1.24 = 7.192!", "Zero guesswork — just count decimal places!"),
                ],
                {"type": "p2c4_p2_s2_dp_table_ex5"}
            ),
            slide(
                "CONCEPT", "PRODUCT SIZE TABLE • P. 72 • PYQ",
                "Is the Product Always Greater? (3 Situations Table)",
                "Q: When is the product of two decimals greater than both numbers, less than both, or in between? (p. 72)",
                "",
                [
                    row("SITUATION 1", "formula", "Both > 1 (e.g., 3.4 x 6.5 = 22.1) -> Product is GREATER than BOTH!", "When both numbers are greater than 1, the product grows larger than both!"),
                    row("SITUATION 2", "formula", "Both between 0 & 1 (e.g., 0.75 x 0.4 = 0.3) -> Product is LESS than BOTH!", "When both numbers are between 0 and 1, the product shrinks smaller than both!"),
                    row("SITUATION 3", "formula", "One in 0..1 & one > 1 (e.g., 0.75 x 5 = 3.75) -> Product is IN BETWEEN!", "When one is between 0 and 1 and one is greater than 1, the product lands right in between!"),
                    row("BOOK CHECK", "step", "2.25 x 8 = 18 (> both) | 0.25 x 8 = 2 (in between) | 0.25 x 0.8 = 0.2 (< both).", "All three book examples confirm the table!"),
                    row("ANSWER", "ans", ">1 & >1 => Grows  |  (0..1) & (0..1) => Shrinks  |  Mixed => In Between!", "Master this 3-row table for 1-mark MCQs!"),
                ],
                {"type": "p2c4_p2_s3_prod_size_table"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 73 • Q1-Q4",
                "p. 73 Q1-Q4: Tenths, Products, Shirts & Meenu's Bill",
                "Q1: 6x4 tenths, 7x0.3, 9x5 hundredths. Q2: 27.34x6, 4.23x3.7, 0.432x0.23. Q3: 3 shirts x 1.65 m. Q4: 4 books (₹15.50) + 3 erasers (₹2.75). (p. 73)",
                "",
                [
                    row("Q1(a)-(c)", "step", "(a) 24 tenths = 2.4 | (b) 7 x 0.3 = 2.1 | (c) 45 hundredths = 0.45.", "Q1 solved cleanly in tenths and hundredths."),
                    row("Q2(a)-(b)", "step", "(a) 27.34 x 6 = 164.04  |  (b) 4.23 x 3.7 = 15.651.", "Q2(a) has 2 dp, Q2(b) has 2+1 = 3 dp."),
                    row("Q2(c) PAD 0", "formula", "0.432 (3 dp) x 0.23 (2 dp) -> 432 x 23 = 9936 -> 5 dp = 0.09936!", "Watch the leading zero in Q2(c): 5 decimal places gives 0.09936!"),
                    row("Q3 & Q4", "step", "Q3: 3 x 1.65 = 4.95 m  |  Q4: 4(15.50) + 3(2.75) = 62.00 + 8.25 = ₹70.25!", "3 shirts need 4.95 m; Meenu spent ₹70.25 in all!"),
                    row("ANSWER", "ans", "Q1: 2.4, 2.1, 0.45 | Q2: 164.04, 15.651, 0.09936 | Q3: 4.95 m | Q4: ₹70.25.", "Questions 1 to 4 complete!"),
                ],
                {"type": "p2c4_p2_s4_p73_q1_4"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT PP. 73-74 • Q5-Q10",
                "pp. 73-74 Q5-Q10: Coins, Oranges, Profit & x10/x100/x1000 Table",
                "Q5: 36 coins x 1.45 mm in cm. Q6: 2.250 kg x ₹56.50. Q7: 50 books profit. Q8: 18x12=216. Q9: <1 without mult. Q10: x10, x100, x1000 Table. (pp. 73-74)",
                "",
                [
                    row("Q5 & Q6", "step", "Q5: 36 x 1.45 = 52.2 mm = 5.22 cm | Q6: 56.5 x 2.25 = ₹127.125 (trailing 0s don't change value!).", "52.2 mm divided by 10 is 5.22 cm!"),
                    row("Q7 PROFIT", "step", "Profit/book = 30 - 23.6 = ₹6.4 -> 50 x 6.4 = ₹320!", "Dwarakanath makes ₹320 profit!"),
                    row("Q8 & Q9 (<1)", "step", "Q8: 21.6, 2.16, 2.16, 0.0216 (<1), 0.000216 (<1), 21.6 | Q9: (b) & (d) (<1, both factors <1!).", "Products (b) 0.7x0.6 and (d) 0.07x0.06 are less than 1!"),
                    row("Q10 TABLE", "formula", "5.7->57,570,5700 | 23.02->230.2,2302,23020 | 0.92->9.2,92,920 | 0.306->3.06,30.6,306 | 24.67->246.7,2467,24670.", "Multiply by 10, 100, 1000 by jumping the decimal point 1, 2, 3 places RIGHT!"),
                    row("ANSWER", "ans", "Q5: 5.22 cm | Q6: ₹127.125 | Q7: ₹320 | Q8-Q10 Table Complete!", "Questions 5 to 10 verified!"),
                ],
                {"type": "p2c4_p2_s5_p73_q5_10"}
            ),
        ],
    },

    # ==================== PART 3: Sec 4.3 Decimal Division & Long Division Using Place Value (pp. 74-83) ====================
    {
        "pnum": 3,
        "slug": "maths7_p2_ch4_part3_16x9",
        "slides": [
            slide(
                "EXAMPLE", "EX 6-7 & TABLE • PP. 74-76 • PYQ",
                "4.3 Decimal Division: Ex 6, ÷10..10000 Table & Ex 7 (29÷2, 29÷4)",
                "Q: Solve Ex 6 (3.9 m ÷ 10 & ÷ 100), complete the p.75 ÷10..÷10000 table, and solve Ex 7 (29÷2 & 29÷4). (pp. 74-76)",
                "",
                [
                    row("EX 6 (3.9 m)", "step", "3.9 ÷ 10 = 39/10 x 1/10 = 0.39 m  |  3.9 ÷ 100 = 0.039 m (= 3.9 cm = 39 mm).", "Dividing by 10 or 100 shifts the decimal point left!"),
                    row("P.75 TABLE (1)", "formula", "21.1 -> 2.11, 0.211, 0.0211, 0.00211  |  0.13 -> 0.013, 0.0013, 0.00013, 0.000013.", "Move left 1, 2, 3, 4 places for ÷10, ÷100, ÷1000, ÷10000!"),
                    row("P.75 TABLE (2)", "formula", "214.6 -> 21.46, [2.146], 0.2146, 0.02146  |  58 -> 5.8, 0.58, 0.058, [0.0058].", "Work backwards (multiply!) to fill the 214.6 and 58 rows!"),
                    row("EX 7 (29÷2,4)", "step", "29 ÷ 2 = 14 + 1/2 = 14 + 5/10 = 14.5 m  |  29/4 = (29x25)/(4x25) = 725/100 = 7.25 m.", "Convert denominator to 10 or 100 to get 14.5 m and 7.25 m!"),
                    row("ANSWER", "ans", "Ex 6: 0.39 m, 0.039 m | p.75 Table Complete | Ex 7: 14.5 m, 7.25 m!", "Complete p. 75 table and Examples 6–7 done!"),
                ],
                {"type": "p2c4_p3_s1_ex6_7_table"}
            ),
            slide(
                "CONCEPT", "LONG DIVISION • PP. 77-78 • IMPORTANT",
                "Place-Value Regrouping & Down-by-Down Division: 1324 ÷ 4",
                "Q: Find 1324 ÷ 4 using place-value regrouping (13 Hundreds + 2 Tens + 4 Ones) and down-by-down Th H T O long division. (pp. 77-78)",
                "Look carefully at how Long Division really works! Every step just regroups leftovers into the next smaller place value!",
                [
                    row("REGROUP 1Th", "step", "1 Th ÷ 4 (0 Th) -> Regroup 1 Th into 10 H -> 10 H + 3 H = 13 Hundreds!", "1 Thousand cannot split into 4 whole Thousands, so regroup it into 10 + 3 = 13 Hundreds!"),
                    row("13 H ÷ 4", "formula", "13 Hundreds ÷ 4 -> Each of 4 parts gets 3 Hundreds, and 1 Hundred remains!", "Give 3 Hundreds to each of the 4 parts (4 x 3 = 12), leaving 1 Hundred!"),
                    row("12 TENS ÷ 4", "step", "Regroup 1 H -> 10 Tens + 2 Tens = 12 Tens -> 12 Tens ÷ 4 = 3 Tens (0 left!).", "Regroup 1 Hundred into 10 Tens plus 2 Tens = 12 Tens; 12 ÷ 4 = 3 Tens!"),
                    row("4 ONES ÷ 4", "step", "Bring down 4 Ones -> 4 Ones ÷ 4 = 1 One (Remainder = 0!).", "Bring down 4 Ones: 4 ÷ 4 = 1 One, remainder 0!"),
                    row("ANSWER", "ans", "1324 ÷ 4 = 0 Th + 3 H + 3 T + 1 O = 331 (Exact Down-by-Down Th H T O!).", "So 1324 divided by 4 equals 331!"),
                ],
                {"type": "p2c4_p3_s2_1324_div_4"}
            ),
            slide(
                "CONCEPT", "DECIMAL QUOTIENT • PP. 78-80 • IMPORTANT",
                "Place-Value Long Division With Decimal Quotient: 1325 ÷ 4",
                "Q: Extend place-value long division to find 1325 ÷ 4 = 331.25 and verify via equivalent fraction 1325/4. (pp. 78-80)",
                "",
                [
                    row("UP TO ONES", "step", "13 H ÷ 4 = 3 H (rem 1 H) -> 12 T ÷ 4 = 3 T -> 5 O ÷ 4 = 1 O (1 One left!).", "Up to the Ones place, 1325 ÷ 4 gives 331 with 1 One left over!"),
                    row("PLACE POINT!", "formula", "Regroup 1 One -> 10 Tenths (Place '.' in quotient!) -> 10 Tenths ÷ 4 = 2 Tenths (rem 2 Tenths).", "When we regroup Ones into Tenths, we place the decimal point! 10 Tenths ÷ 4 = 2 Tenths, remainder 2 Tenths."),
                    row("HUNDREDTHS", "step", "Regroup 2 Tenths -> 20 Hundredths -> 20 Hundredths ÷ 4 = 5 Hundredths (rem 0!).", "Regroup 2 Tenths into 20 Hundredths; 20 ÷ 4 = 5 Hundredths, remainder 0!"),
                    row("VERIFY FRAC", "step", "1325/4 = (1325 x 25)/(4 x 25) = 33125/100 = 331.25!", "Fraction check: 33,125 over 100 equals 331.25!"),
                    row("ANSWER", "ans", "1325 ÷ 4 = 331.25 (3 H + 3 T + 1 O + 2 Tenths + 5 Hundredths)!", "Long division naturally continues beyond the decimal point!"),
                ],
                {"type": "p2c4_p3_s3_1325_div_4"}
            ),
            slide(
                "EXAMPLE", "EXAMPLES 9-11 • PP. 81-83 • PYQ",
                "Ex 9 (237÷8 = 29.625), Ex 10 (9.5÷4) & Ex 11 (0.06÷5)",
                "Q: Solve by place-value long division: Ex 9 (237 ÷ 8), Ex 10 (9.5 ÷ 4), and Ex 11 (0.06 ÷ 5). (pp. 81-83)",
                "",
                [
                    row("EX 9: TENS/ONES", "step", "23 Tens ÷ 8 = 2 Tens (rem 7 T) -> 77 Ones ÷ 8 = 9 Ones (rem 5 Ones).", "In 237 ÷ 8: 23 Tens gives 2 Tens, 77 Ones gives 9 Ones with 5 Ones left."),
                    row("EX 9: DECIMALS", "formula", "Place '.': 50 Tenths÷8 = 6 (rem 2) -> 20 Hundredths÷8 = 2 (rem 4) -> 40 Thousandths÷8 = 5!", "Place the decimal point! 50 Tenths gives 6, 20 Hundredths gives 2, and 40 Thousandths gives 5 -> 29.625!"),
                    row("EX 10 (9.5÷4)", "step", "9 O÷4 = 2 (rem 1) -> '.' -> 15 Tenths÷4 = 3 (rem 3) -> 30 H÷4 = 7 (rem 2) -> 20 Th÷4 = 5 -> 2.375 kg!", "9.5 ÷ 4 gives 2.375 kg per bag!"),
                    row("EX 11 (0.06÷5)", "step", "0 O÷5 = 0 -> '.' -> 0 Tenths÷5 = 0 -> 6 Hundredths÷5 = 1 (rem 1) -> 10 Th÷5 = 2 -> 0.012!", "Watch the zero in Tenths for 0.06 ÷ 5 = 0.012!"),
                    row("ANSWER", "ans", "Ex 9: 29.625   |   Ex 10: 2.375 kg   |   Ex 11: 0.012!", "All three place-value divisions mastered!"),
                ],
                {"type": "p2c4_p3_s4_ex9_10_11"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 83 • Q1-Q4",
                "p. 83 Q1-Q4: Fractions to Decimals & Decimal Shifts",
                "Q1: 18/5, 415/4, 1217/2, 4827/8. Q2: 1526/4 & 3567/8. Q3: 132, 13.2, 1.32, 0.132 ÷ 4. Q4: 126..0.0126 ÷ 8. (p. 83)",
                "",
                [
                    row("Q1(a)-(d)", "step", "18/5 = 36/10 = 3.6 | 415/4 = 103.75 | 1217/2 = 608.5 | 4827/8 = 603.375.", "Multiply denominators by 2, 25, 5, or 125 and verify by long division!"),
                    row("Q2 MCQs", "step", "(a) 1526/4 = 381.5 (iii)   |   (b) 3567/8 = 445.875 (iii).", "Both Q2 answers are option (iii)!"),
                    row("Q3 (÷ 4)", "formula", "132÷4 = 33 -> 13.2÷4 = 3.3 -> 1.32÷4 = 0.33 -> 0.132÷4 = 0.033.", "Each time the dividend shifts 1 decimal place, the quotient shifts 1 place too!"),
                    row("Q4 (÷ 8)", "step", "126÷8 = 15.75 -> 1.575 -> 0.1575 -> 0.01575 -> 0.001575.", "Same pattern for dividing by 8!"),
                    row("ANSWER", "ans", "Q1: 3.6, 103.75, 608.5, 603.375 | Q2: (iii), (iii) | Q3-Q4 Verified!", "Page 83 Figure it Out 100% solved!"),
                ],
                {"type": "p2c4_p3_s5_p83_q1_4"}
            ),
        ],
    },
]
