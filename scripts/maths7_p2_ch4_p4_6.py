"""
Class 7 Maths (Ganita Prakash Part-II) — Chapter 4: Another Peek Beyond the Point
Parts 4..6 Slide Definitions (100% textbook coverage pp. 84-96 + 3 Classic PYQs, >= 5 rows/slide, ZERO ★ stars on screen)
"""

def row(tag, typ, txt, vo):
    return {"tag": tag, "type": typ, "txt": txt, "vo": vo}

def slide(mode, badge, title, q, hook_vo, rows, diag):
    return {"mode": mode, "badge": badge, "title": title, "q": q, "hook_vo": hook_vo, "rows": rows, "diag": diag}


PARTS_4_6 = [
    # ==================== PART 4: Decimal Divisors, Non-Terminating Decimals & p.86-87 Q1-Q10 (pp. 84-87) ====================
    {
        "pnum": 4,
        "slug": "maths7_p2_ch4_part4_16x9",
        "slides": [
            slide(
                "EXAMPLE", "EX 12-13 • P. 84 • PYQ",
                "Division With a Decimal Divisor: Ex 12 & Ex 13",
                "Q: Solve Ex 12 (126 km in 2.5 hrs) and Ex 13 (4.68 ÷ 1.3 and 4.68 ÷ 0.13) by making the divisor a counting number. (p. 84)",
                "",
                [
                    row("KEY RULE", "formula", "Multiply BOTH Dividend & Divisor by 10, 100, or 1000 to make Divisor a whole number!", "Never divide by a decimal directly — multiply both numbers by 10, 100, or 1000 first!"),
                    row("EX 12 (SCOOTER)", "step", "126 ÷ 2.5 = (126 x 10)/(2.5 x 10) = 1260/25 = 50.4 km/hour.", "Multiply both by 10: 1260 divided by 25 equals 50.4 km per hour!"),
                    row("EX 13 (a)", "step", "4.68 ÷ 1.3 = (4.68 x 10)/(1.3 x 10) = 46.8/13 = 3.6.", "Multiply both by 10: 46.8 divided by 13 equals 3.6!"),
                    row("EX 13 (b)", "step", "4.68 ÷ 0.13 = (4.68 x 100)/(0.13 x 100) = 468/13 = 36.", "Multiply both by 100: 468 divided by 13 equals 36!"),
                    row("ANSWER", "ans", "Ex 12: 50.4 km/h  |  Ex 13: 3.6 and 36!", "Converting the divisor to a whole number makes division effortless!"),
                ],
                {"type": "p2c4_p4_s1_ex12_13"}
            ),
            slide(
                "CONCEPT", "NON-TERMINATING • PP. 84-86 • PYQ",
                "Does This Ever End? 10÷3, 1÷7 & Magic Number 142857!",
                "Q: Divide 10÷3, 10÷9, 100÷11, and 1÷7; explore cyclic 142857 (x1..6, x7) and Emil Artin's 1927 Conjecture (1÷17). (pp. 84-86)",
                "",
                [
                    row("10÷3, 10÷9, 100÷11", "step", "10÷3 = 3.333... (rem 1 repeats!) | 10÷9 = 1.111... | 100÷11 = 9.0909...", "In 10 ÷ 3, remainder 1 repeats forever, so the quotient 3.333... never ends!"),
                    row("1 ÷ 7 CYCLE", "formula", "Remainders: 1->3->2->6->4->5->1...  =>  1÷7 = 0.142857 142857...", "For 1 ÷ 7, the six remainders repeat in a loop, giving 0.142857 repeating!"),
                    row("MAGIC 142857", "step", "x2=285714 | x3=428571 | x4=571428 | x5=714285 | x6=857142 | x7=999,999!", "Multiply 142,857 by 1 to 6 and the exact same digits cycle around; times 7 gives 999,999!"),
                    row("ARTIN 1927", "step", "1÷17 has a 16-digit cycle (0.0588235294117647...) — still an open conjecture!", "Emil Artin conjectured there are infinitely many cyclic numbers — still unsolved since 1927!"),
                    row("ANSWER", "ans", "Repeating remainders create Non-Terminating Repeating Decimals!", "What a mind-blowing decimal pattern!"),
                ],
                {"type": "p2c4_p4_s2_cyclic_142857"}
            ),
            slide(
                "CONCEPT", "QUOTIENT SIZE • P. 86 • TABLE",
                "Dividend, Divisor & Quotient Relationship Table",
                "Q: Compare 128 ÷ 4 = 32 with 128 ÷ 0.4 = 320, and build the Quotient Size Table. (p. 86)",
                "",
                [
                    row("RULE 1 (DIV > 1)", "formula", "Divisor > 1 (e.g., 128 ÷ 4 = 32)  =>  Quotient < Dividend!", "Dividing by a number greater than 1 makes the quotient SMALLER than the dividend!"),
                    row("RULE 2 (0 < DIV < 1)", "formula", "0 < Divisor < 1 (e.g., 128 ÷ 0.4 = 320)  =>  Quotient > Dividend!", "Dividing by a decimal between 0 and 1 makes the quotient LARGER than the dividend!"),
                    row("RULE 3 (DIV = 1)", "step", "Divisor = 1 (e.g., 128 ÷ 1 = 128)  =>  Quotient = Dividend!", "Dividing by 1 leaves the dividend unchanged."),
                    row("MATH TALK", "step", "Not always greater! Only when 0 < divisor < 1 (e.g., 12 ÷ 2.4 = 5 < 12!).", "Careful: if the decimal divisor is > 1 like 2.4, the quotient is STILL smaller!"),
                    row("ANSWER", "ans", "Divisor > 1 -> Smaller | 0 < Divisor < 1 -> Larger | Divisor = 1 -> Equal!", "Exact mirror of our multiplication table!"),
                ],
                {"type": "p2c4_p4_s3_quotient_table"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT PP. 86-87 • Q1-Q5",
                "pp. 86-87 Q1-Q5: Fractions, Quotients & 156x12 = 1872",
                "Q1: 2/5, 13/4, 4/50, 5/8. Q2: 24.86÷1.2, 5.728÷1.52. Q3: 156x12=1872. Q4: 25÷... Q5: 2.46 ÷ 1.5, 0.15, 0.015. (pp. 86-87)",
                "",
                [
                    row("Q1 & Q2", "step", "Q1: 0.4, 3.25, 0.08, 0.625  |  Q2: 24.86÷1.2 = 20.7166... & 5.728÷1.52 = 3.7684...", "Q1 fractions convert cleanly; Q2 gives non-terminating/rounded quotients."),
                    row("Q3 (156x12=1872)", "step", "(a) 15.6x1.2 = 18.72 | (b) 187.2÷1.2 = 156 | (c) 18.72÷15.6 = 1.2 | (d) 0.156x0.12 = 0.01872.", "Use 156 x 12 = 1872 and decimal jumps!"),
                    row("Q4 (25 ÷ ...)", "formula", "(a) 1000 | (b) 0.1 | (c) 10 | (d) 0.1 | (e) 10 | (f) 100.", "Dividing by 0.1 is the same as multiplying by 10; dividing by 0.01 = multiplying by 100!"),
                    row("Q5", "step", "2.46÷1.5 = 1.64 | 2.46÷0.15 = 16.4 | 2.46÷0.015 = 164 (24.6÷1.5 = 16.4 = 2.46÷0.15 YES!).", "Moving both decimal points 1 place right keeps the quotient identical!"),
                    row("ANSWER", "ans", "Q1-Q5 All Solved & Verified!", "Every subpart of Q1–Q5 checked!"),
                ],
                {"type": "p2c4_p4_s4_p86_q1_5"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 87 • Q6-Q10 & TABLE",
                "p. 87 Q6-Q10: Wood, Polygon, Juice, Mileage, Flour & 1/2^n Table",
                "Q6: 4m÷5. Q7: 208.8cm÷12. Q8: 3l÷8 in ml. Q9: 234.45km÷12.6l. Q10: 13.5kg÷15 + 1/2^n & 1/5^n Table. (p. 87)",
                "",
                [
                    row("Q6 & Q7", "step", "Q6: 4 ÷ 5 = 0.8 m per piece  |  Q7: 208.8 ÷ 12 = 17.4 cm per side.", "4 m cut into 5 pieces is 0.8 m; 12-sided polygon side is 17.4 cm."),
                    row("Q8 & Q9", "step", "Q8: 3 ÷ 8 = 0.375 l = 375 ml  |  Q9: 234.45 ÷ 12.6 = 18.607... km/l.", "Each friend gets 375 ml of watermelon juice!"),
                    row("Q10 FLOUR", "step", "13.5 ÷ 15 = 0.9 kg per student!", "Each student gets 0.9 kg of aata!"),
                    row("POWERS TABLE", "formula", "1/(2^5) = 0.03125  |  1/(5^5) = 0.00032  (Because 2 x 5 = 10 -> 1/2 = 5/10 & 1/5 = 2/10!).", "2 and 5 are partners because 2 x 5 = 10!"),
                    row("ANSWER", "ans", "Q6: 0.8 m | Q7: 17.4 cm | Q8: 375 ml | Q9: 18.61 km/l | Q10: 0.9 kg!", "Page 87 complete!"),
                ],
                {"type": "p2c4_p4_s5_p87_q6_10"}
            ),
        ],
    },

    # ==================== PART 5: Sec 4.4 Look Before You Leap! Gregorian Calendar Math (pp. 88-93) ====================
    {
        "pnum": 5,
        "slug": "maths7_p2_ch4_part5_16x9",
        "slides": [
            slide(
                "CONCEPT", "SEC 4.4 • PP. 88-89 • CALENDAR",
                "4.4 Look Before You Leap! Earth's 365.2422 Days & 4-Year Rule",
                "Q: Explain why leap years are needed (365.2422 days/year), build the Year 1-8 table, and compare 100 calendar years vs 100 Earth revolutions. (pp. 88-89)",
                "Why does February get an extra day every 4 years? Let us use decimal multiplication to decode the Gregorian calendar!",
                [
                    row("THE DRIFT", "step", "Earth takes 365.2422 days, calendar uses 365 -> missing 0.2422 days/yr = 24.22 days in 100 yrs!", "After 100 years, seasons would drift by 24.22 days without leap years!"),
                    row("4-YEAR RULE", "step", "Years 1-3: 365 d, Year 4: 366 d -> 4 yrs = 4x365 + 1 = 1461 days (Earth: 1460.9688 d).", "Adding 1 day in February every 4th year matches 1460.9688 days very closely!"),
                    row("100 YRS CAL", "formula", "(100 x 365 + 100/4 x 1) = 36,500 + 25 = 36,525 days.", "Over 100 years, adding 25 leap days gives 36,525 days."),
                    row("OVERCOMPENSATED", "step", "Earth takes 100 x 365.2422 = 36,524.22 days -> Calendar is 0.78 days TOO LONG!", "We added slightly too many days (36,525 vs 36,524.22)!"),
                    row("ANSWER", "ans", "Every 4th year = 36,525 days in 100 yrs (0.78 days over Earth's 36,524.22)!", "Time for a 100th-year adjustment!"),
                ],
                {"type": "p2c4_p5_s1_leap_4yr"}
            ),
            slide(
                "CONCEPT", "100TH & 400TH YR • PP. 90-91",
                "The 100th-Year & 400th-Year Calendar Adjustments",
                "Q: Calculate calendar days in 100 years (skipping 100th year) and 1000 years (skipping 100th, keeping 400th). (pp. 90-91)",
                "",
                [
                    row("SKIP 100TH YR", "formula", "Leap years in 100 = 100/4 - 100/100 = 25 - 1 = 24 -> (24x366) + (76x365) = 36,524 days!", "Skipping the 100th year leaves 24 leap years and 76 normal years = 36,524 days!"),
                    row("1000-YEAR GAP", "step", "1000 yrs = 36,524 x 10 = 3,65,240 days vs Earth 3,65,242.2 days -> 2.2 days SHORT!", "Over 1,000 years, that falls 2.2 days behind the Sun!"),
                    row("400TH YR RULE", "formula", "Divisible by 400 -> 366 days! Else ÷100 -> 365! Else ÷4 -> 366!", "So every 400th year IS a leap year (like 1600 and 2000, while 1700, 1800, 1900 are NOT)!"),
                    row("1000-YR COUNT", "step", "In 1000 yrs: 2 (÷400) + 240 (÷4 not ÷100) = 242 leap yrs; 758 normal yrs.", "That gives 242 leap years in 1,000 years."),
                    row("ANSWER", "ans", "(750x365)+(240x366)+(8x365)+(2x366) = 3,65,242 days (only 0.2 d off in 1000 yrs!).", "Amazing accuracy: just 0.2 days off in a whole millennium!"),
                ],
                {"type": "p2c4_p5_s2_100_400_yr"}
            ),
            slide(
                "EXERCISE", "TRY THIS P. 92-93 • 10,000 YEARS",
                "pp. 92-93 Try This: 10,000 Years & Indian Calendars",
                "Q: Find calendar days vs Earth days in 10,000 years, suggest a fix, and note how Indian calendars align with astronomy. (pp. 92-93)",
                "",
                [
                    row("10,000 YRS CAL", "step", "10 x 3,65,242 = 36,52,420 days in 10,000 calendar years.", "Multiply 1,000 years by 10: 36,52,420 calendar days."),
                    row("EARTH 10,000 YRS", "step", "10,000 x 365.2422 = 36,52,422 days!", "Earth takes 36,52,422 days for 10,000 revolutions."),
                    row("DIFFERENCE", "formula", "36,52,422 - 36,52,420 = 2 days short in 10,000 years! (Add 1 leap day every 5,000 yrs!).", "In 10,000 years it is 2 days short — adding 1 extra day every 5,000th year fixes it!"),
                    row("INDIAN CALENDARS", "step", "Panchanga / Siddhantas use lunar months + Adhika Masa (extra month every ~32.5 months) & Surya Siddhanta!", "Traditional Indian calendars track both Sun and Moon using Adhika Masa to stay synced with seasons!"),
                    row("ANSWER", "ans", "10,000-yr gap = 2 days (fix: +1 day every 5,000 yrs) | Indian calendars use Adhika Masa!", "Calendar mathematics connects astronomy and decimals!"),
                ],
                {"type": "p2c4_p5_s3_10000yr_india"}
            ),
        ],
    },

    # ==================== PART 6: Final Exercise Q1-Q11, 3 PYQs, Summary & Hidato (pp. 93-96) ====================
    {
        "pnum": 6,
        "slug": "maths7_p2_ch4_part6_16x9",
        "slides": [
            slide(
                "EXERCISE", "FIGURE IT OUT P. 93 • Q1-Q4",
                "p. 93 Q1-Q4: Chikki vs Chips, Arrows, Bananas & Bookshelf",
                "Q1: 210g chikki ₹70.5 vs 110g chips ₹33.25. Q2: Arrow marks (3.1..3.2, 2.15..2.17). Q3: 3kg@₹30, 35@₹5 profit. Q4: 160cm÷2.5cm. (p. 93)",
                "",
                [
                    row("Q1 CHEAPER", "step", "Chikki: 70.5/210 = ₹0.336/g  |  Chips: 33.25/110 = ₹0.302/g -> Potato chips are cheaper!", "Per gram, potato chips cost ₹0.302 vs ₹0.336 for chikki — chips are cheaper!"),
                    row("Q2 ARROWS", "formula", "Top (3.1 to 3.2, 0.01/tick): 3.16  |  Bottom (2.15 to 2.17, 0.002/tick): 2.162!", "Count ticks carefully: top arrow is 3.16, bottom arrow is 2.162!"),
                    row("Q3 BANANAS", "step", "Cost = 3 x 30 = ₹90  |  Revenue = 35 x 5 = ₹175  =>  Profit = 175 - 90 = ₹85!", "Shyamala makes ₹85 profit!"),
                    row("Q4 BOOKSHELF", "step", "160 ÷ 2.5 = 1600/25 = 64 textbooks (Remainder = 0 cm left!).", "64 books fit on the 160 cm shelf with 0 cm left!"),
                    row("ANSWER", "ans", "Q1: Chips | Q2: 3.16, 2.162 | Q3: ₹85 | Q4: 64 books, 0 cm left!", "Questions 1 to 4 complete!"),
                ],
                {"type": "p2c4_p6_s1_p93_q1_4"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 94 • Q5-Q8",
                "p. 94 Q5-Q8: Metric Conversion Table, Sridharacharya & 756÷36",
                "Q5: Metric conversions table. Q6: Sridharacharya Patiganita 6 1/4 ÷ 2 1/2 & 60 1/4 ÷ 3 1/2. Q7: 2 ways for 2.4 & 14.5. Q8: 756÷36=21. (p. 94)",
                "",
                [
                    row("Q5 METRIC TABLE", "formula", "5.5 km=5500 m | 35 cm=0.35 m | 14.5 cm=145 mm | 68 g=0.068 kg | 9.02 m=9020 mm | 125.5 ml=0.1255 l.", "All 6 metric conversions using x10, x100, x1000 and ÷100, ÷1000!"),
                    row("Q6 PATIGANITA", "step", "6.25 ÷ 2.5 = 62.5/25 = 2.5  |  60.25 ÷ 3.5 = 602.5/35 = 120.5/7 = 17.214... (17 3/14).", "Sridharacharya's first quotient is 2.5; the second is 17.214...!"),
                    row("Q7 BOXES", "step", "(a) 2.4 = 2 x 1.2 = 0.8 x 3  |  (b) 14.5 = 5 x 2.9 = 10 x 1.45.", "Two clean ways each for Q7!"),
                    row("Q8 (756÷36=21)", "step", "(a) 21 | (b) 21 | (c) 2100 | (d) 0.21 | (e) 2100 | (f) 21.", "Shift decimal places cleanly in Q8!"),
                    row("ANSWER", "ans", "Q5 Table Complete | Q6: 2.5, 17.214... | Q7-Q8 Verified!", "Questions 5 to 8 complete!"),
                ],
                {"type": "p2c4_p6_s2_p94_q5_8"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT PP. 94-95 • Q9-Q11",
                "pp. 94-95 Q9 (5x5 a÷b Table), Q10 Digit Boxes & Q11 Order",
                "Q9: Complete 5x5 a÷b table (1517÷37=41). Q10: Digits 2,4,5,8,0 for max/min/>150/~100/~5. Q11: Sort 6 expressions. (pp. 94-95)",
                "",
                [
                    row("Q9 (5x5 TABLE)", "formula", "Row 37: 41, 4.1, 0.41, 0.041, 410 | ÷3.7: x10 | ÷0.37: x100 | ÷0.037: x1000 | ÷370: ÷10!", "Every cell in Q9's 5x5 table is 41 shifted by powers of 10!"),
                    row("Q10 MAX & MIN", "step", "Max: 54.0 x 8.2 = 442.8 | Min: 25.8 x 0.4 = 10.32 (or 02.4 x 5.8 = 13.92).", "54.0 x 8.2 gives 442.8 max; 25.8 x 0.4 gives 10.32 min!"),
                    row("Q10 (c)-(e)", "step", "(c) >150: 45.0 x 8.2 = 369 | (d) ~100: 25.0 x 4.08? No: 20.5 x 4.8 = 98.4 | (e) ~5: 20.4 x 0.58 = 11.832 (or 24.5 x 0.8 = 19.6).", "Check digits 2, 4, 5, 8, 0 used once each!"),
                    row("Q11 ORDER", "formula", "(f) 7.97 < (c) 30.75 < (a) 230.93 < (e) 245.05 < (d) 260.04 < (b) 1952.61!", "Sort by comparing 0.942 < 1 < 7.968!"),
                    row("ANSWER", "ans", "Q9 5x5 Table Complete | Q10 & Q11: (f) < (c) < (a) < (e) < (d) < (b)!", "All tables and ordering problems solved!"),
                ],
                {"type": "p2c4_p6_s3_p94_q9_11"}
            ),
            slide(
                "EXAMPLE", "CBSE / KV PYQS • IMPORTANT",
                "3 Classic Exam PYQs: Mileage, Polygon & Cloth Bill",
                "PYQs: (1) 43.2 km in 2.4 l -> 1 l?, (2) Side 2.5 cm, Perimeter 12.5 cm -> polygon?, (3) 5.5 m cloth @ ₹42.50, change from ₹500. (Exam PYQs)",
                "",
                [
                    row("PYQ 1 (MILEAGE)", "formula", "43.2 ÷ 2.4 = (43.2 x 10)/(2.4 x 10) = 432/24 = 18 km per litre!", "Convert divisor 2.4 to 24: 432 ÷ 24 = 18 km!"),
                    row("PYQ 2 (POLYGON)", "step", "Sides n = 12.5 ÷ 2.5 = 125/25 = 5 sides -> Regular PENTAGON!", "12.5 divided by 2.5 is 5 sides — a regular pentagon!"),
                    row("PYQ 3 (COST)", "step", "42.5 x 5.5 -> 425 x 55 = 23375 -> 2 dp = ₹233.75!", "Multiply 425 by 55 and place 2 decimal places: ₹233.75."),
                    row("PYQ 3 (BALANCE)", "step", "Change = ₹500.00 - ₹233.75 = ₹266.25!", "Subtract from ₹500 to get ₹266.25 back!"),
                    row("ANSWER", "ans", "PYQ 1: 18 km | PYQ 2: 5 sides (Pentagon) | PYQ 3: ₹233.75 & ₹266.25 back!", "Master these 3 exam favorites for 100% marks!"),
                ],
                {"type": "p2c4_p6_s4_exam_pyqs"}
            ),
            slide(
                "SUMMARY", "SUMMARY & HIDATO • PP. 95-96",
                "Chapter 4 Summary & Hidato Puzzle Time!",
                "Q: Recap Chapter 4 Summary (decimal x, ÷, place-value division, non-terminating) and Hidato continuous-path puzzles. (pp. 95-96)",
                "",
                [
                    row("MULTIPLICATION", "formula", "Multiply ignoring points -> Decimal places in product = SUM of decimal places!", "Rule 1: Count total decimal places from the right!"),
                    row("DIVISION", "formula", "Regroup Ones -> Tenths (place '.'!) -> Hundredths -> Thousandths; or shift divisor to whole!", "Rule 2: Place decimal point when regrouping Ones into Tenths!"),
                    row("NON-TERMINATING", "step", "Repeating remainders (10÷3 = 3.333..., 1÷7 = 0.142857...) never terminate!", "Rule 3: Cycling remainders mean infinite repeating decimals!"),
                    row("HIDATO PUZZLE", "step", "Connect 1 -> N in consecutive steps (horizontal, vertical, or diagonal!). Check p.95 (1..40)!", "In Hidato, trace a single unbroken path from 1 to the highest number using adjacent or diagonal cells!"),
                    row("ANSWER", "ans", "Chapter 4 Mastered! Try all 3 Hidato grids on p. 96!", "Congratulations on mastering Another Peek Beyond the Point!"),
                ],
                {"type": "p2c4_p6_s5_summary_hidato"}
            ),
        ],
    },
]
