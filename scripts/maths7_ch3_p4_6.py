"""
Class 7 Maths (Ganita Prakash) - Chapter 3: A Peek Beyond the Point
Parts 4 to 6 (Slides 25 to 58 — 34 Dedicated Slides: Part 4 = 8, Part 5 = 10, Part 6 Q1-Q16 = 16)

Mandatory Standards:
- Strict 1 Question Per Slide (Q1 through Q16 completely unbundled!)
- >= 5 down-by-down exam-ready rows per slide (6-7 rows each)
- Exact textbook down-by-down steps (254 g split, 6.456 vs 6.465 3-stage arrows, drop-box number lines)
- Unique diag.type per slide (34/34 unique in Parts 4-6; 58/58 across chapter, ZERO generic template bars!)
"""

PARTS_4_TO_6 = [
    # =========================================================================
    # PART 4: REAL-LIFE UNIT CONVERSIONS (pp. 64-69, Slides 25-32)
    # =========================================================================
    {
        "part_num": 4,
        "slug": "part4",
        "part_title": "Part 4: Metric Units & Money Conversions (pp. 64-69)",
        "section_badge": "SEC 3.5",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 3.5 • MM <-> CM ★ PYQ",
                "title": "Length Conversion: Millimetres (mm) <-> Centimetres (cm)",
                "q": "Convert 12, 56, 70, 9, 134, 2036 mm into cm & explore tiny nature sizes (pp. 64-65).",
                "hook": "Look through a jeweller's magnifier right onto the tiny millimetre ticks of a realistic yellow scale! Because every centimetre divides cleanly into ten millimetres, each single millimetre tick equals one-tenth — zero point one centimetres!",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "1 cm = 10 mm   =>   1 mm = 1/10 cm = 0.1 cm   (divide mm by 10).",
                        "say": "Always state the identity first: one centimetre equals ten millimetres, so one millimetre is one-tenth or zero point one centimetres."
                    },
                    {
                        "tag": "12 & 56 MM",
                        "type": "step",
                        "txt": "12 mm = 12/10 = (10/10 + 2/10) = 1.2 cm;   56 mm = 56/10 = 5.6 cm.",
                        "say": "Split down by down: twelve millimetres equals ten-tenths plus two-tenths, giving one point two centimetres; fifty-six millimetres equals five point six centimetres."
                    },
                    {
                        "tag": "70 & 9 MM",
                        "type": "step",
                        "txt": "70 mm = 70/10 = 7.0 cm (= 7 cm);   9 mm = 9/10 = 0.9 cm.",
                        "say": "Seventy millimetres equals seven point zero centimetres, and nine millimetres equals nine-tenths, zero point nine centimetres."
                    },
                    {
                        "tag": "134 MM",
                        "type": "step",
                        "txt": "134 mm = 134/10 = (130/10 + 4/10) = 13 + 4/10 = 13.4 cm.",
                        "say": "One hundred thirty-four millimetres equals thirteen wholes plus four-tenths: thirteen point four centimetres."
                    },
                    {
                        "tag": "2036 MM",
                        "type": "step",
                        "txt": "2036 mm = 2036/10 = (2030/10 + 6/10) = 203.6 cm.",
                        "say": "And two thousand thirty-six millimetres divides by ten to give two hundred three point six centimetres."
                    },
                    {
                        "tag": "NATURE MM",
                        "type": "ans",
                        "txt": "Pen strokes 0.5-1.5 mm | Hair 0.1 mm | Paper 0.05-0.08 mm | Snail egg 0.7 mm | Mustard 1-2 mm.",
                        "say": "See real nature sizes: pen nibs zero point five to one point five, human hair zero point one, newspaper zero point zero five to zero point zero eight, red ant zero point eight to one, snail egg zero point seven, and mustard seed one to two millimetres!"
                    }
                ],
                "diag": {"type": "mm_cm_scale_nature_3d", "fullToSide": True}
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 3.5 • CM <-> M ★ PYQ",
                "title": "Length Conversion Concept: 15 cm to m & 1 mm to m",
                "q": "Explain why 1 cm = 0.01 m, convert 15 cm to m step-by-step, & find 1 mm in m (p. 65).",
                "hook": "Pull out our glowing one-metre carpenter's measuring tape! Each metre contains one hundred equal centimetres, so one single centimetre is one-hundredth of a metre — and watch fifteen centimetres split into one-tenth plus five-hundredths!",
                "rows": [
                    {
                        "tag": "IDENTITY",
                        "type": "formula",
                        "txt": "1 m = 100 cm -> 1 cm = 1/100 m = 0.01 m;   1 m = 1000 mm -> 1 mm = 1/1000 m = 0.001 m.",
                        "say": "Start from the base relation: one metre equals one hundred centimetres, so one centimetre is zero point zero one metres, and one millimetre is zero point zero zero one metres."
                    },
                    {
                        "tag": "15 CM STEP 1",
                        "type": "step",
                        "txt": "15 cm = 15 / 100 m   (since each 1 cm = 1/100 m).",
                        "say": "Convert fifteen centimetres step by step down by down: fifteen centimetres equals fifteen over one hundred metres."
                    },
                    {
                        "tag": "STEP 2 SPLIT",
                        "type": "step",
                        "txt": "= (10/100 + 5/100) m   (split tens and ones cleanly!).",
                        "say": "Step two, split fifteen into ten plus five: ten over one hundred plus five over one hundred metres."
                    },
                    {
                        "tag": "STEP 3 REDUCE",
                        "type": "step",
                        "txt": "= (1/10 + 5/100) m   (simplify 10/100 to 1/10).",
                        "say": "Step three, reduce ten over one hundred by cancelling zero: equals one-tenth plus five-hundredths of a metre."
                    },
                    {
                        "tag": "CHECK",
                        "type": "step",
                        "txt": "1 tenth + 5 hundredths -> 0 in ones, 1 in tenths, 5 in hundredths.",
                        "say": "Notice zero whole metres, one in the tenths place, and five in the hundredths place."
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "15 cm = 0.15 m;   and   1 mm = 1/1000 m = 0.001 m.",
                        "say": "So fifteen centimetres equals zero point one five metres, and one millimetre equals zero point zero zero one metres!"
                    }
                ],
                "diag": {"type": "cm_m_split_tape_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • PP. 65-67 ★ PYQ",
                "title": "All 6 cm <-> m Blanks (Zero Trap 4 cm!) & Tiny Ocean Wonders",
                "q": "Convert 36, 50, 89, 4, 325, 207 cm into metres & explore p. 66 wonders.",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "1 cm = 1/100 m = 0.01 m  =>  divide cm by 100 using fraction split.",
                        "say": "State the formula before converting: one centimetre is one-hundredth of a metre, so every centimetre value divides by one hundred."
                    },
                    {
                        "tag": "36, 50, 89 CM",
                        "type": "step",
                        "txt": "36 cm = (3/10 + 6/100) = 0.36 m;   50 cm = 5/10 = 0.5 m;   89 cm = 0.89 m.",
                        "say": "First three blanks: thirty-six centimetres equals zero point three six metres; fifty centimetres equals zero point five metres; and eighty-nine centimetres equals zero point eight nine metres."
                    },
                    {
                        "tag": "4 CM TRAP!",
                        "type": "warn",
                        "txt": "4 cm = 4/100 m = (0/10 + 4/100) m = 0.04 m   (NEVER write 0.4 m — that is 40 cm!).",
                        "say": "Pause and watch out for the number one exam trap! Four centimetres is four-hundredths, NOT four-tenths — so zero holds the tenths slot, giving zero point zero four metres!"
                    },
                    {
                        "tag": "325 CM",
                        "type": "step",
                        "txt": "325 cm = (300/100 + 20/100 + 5/100) m = (3 + 2/10 + 5/100) m = 3.25 m.",
                        "say": "Three hundred twenty-five centimetres splits into three wholes, two-tenths, and five-hundredths: three point two five metres."
                    },
                    {
                        "tag": "207 CM",
                        "type": "step",
                        "txt": "207 cm = (200/100 + 0/10 + 7/100) m = 2.07 m.",
                        "say": "Two hundred seven centimetres has two whole metres, zero tenths, and seven hundredths: two point zero seven metres."
                    },
                    {
                        "tag": "WONDERS",
                        "type": "ans",
                        "txt": "Hummingbird egg 1.3×0.9 cm | Dwarf goby 0.9 cm | Irukandji & Octopus wolfi 0.5-2.5 cm.",
                        "say": "Look at page sixty-six's miniature wonders: Bee Hummingbird egg one point three by zero point nine centimetres, Dwarf Pygmy Goby zero point nine, and tiny jellyfish and octopus up to two point five centimetres!"
                    }
                ],
                "diag": {"type": "cm_to_m_meter_stick_3d", "fullToSide": False}
            },
            {
                "mode": "EXAMPLE",
                "badge": "WEIGHT • P. 67 ★ PYQ",
                "title": "Weight Conversion: Grams (g) -> kg (Exact 254 g Split)",
                "q": "Find 1 g, 5 g, 10 g, and 254 g in kilograms step-by-step (p. 67).",
                "hook": "Watch our golden twin-pan brass balance compare one full kilogram against two hundred, fifty, and four gram weights! Because one kilogram holds one thousand grams, watch two hundred fifty-four grams break cleanly place-by-place!",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "formula",
                        "txt": "1 kg = 1000 gram (g)   =>   1 g = 1/1000 kg = 0.001 kg.",
                        "say": "Begin with the exact textbook equation: one kilogram equals one thousand grams, so one gram equals one over one thousand kilograms, zero point zero zero one kilogram."
                    },
                    {
                        "tag": "5 g & 10 g",
                        "type": "step",
                        "txt": "5 g = 5/1000 kg = 0.005 kg;   10 g = 10/1000 kg = 1/100 kg = 0.010 kg.",
                        "say": "Next solve five grams and ten grams: five grams equals five over one thousand kilograms or zero point zero zero five kilograms; ten grams equals ten over one thousand or one over one hundred kilograms, zero point zero one zero kilograms."
                    },
                    {
                        "tag": "254 g STEP 1",
                        "type": "step",
                        "txt": "254 g = 254/1000 kg   (since each 1 g is 1/1000 kg).",
                        "say": "Now write two hundred fifty-four grams in exact textbook steps: step one, two hundred fifty-four grams equals two hundred fifty-four over one thousand kilograms."
                    },
                    {
                        "tag": "STEP 2 SPLIT",
                        "type": "step",
                        "txt": "= (200/1000 + 50/1000 + 4/1000) kg.",
                        "say": "Step two, split the numerator by place value: equals two hundred over one thousand plus fifty over one thousand plus four over one thousand kilograms."
                    },
                    {
                        "tag": "STEP 3 REDUCE",
                        "type": "step",
                        "txt": "= (2/10 + 5/100 + 4/1000) kg   (cancel common zeros!).",
                        "say": "Step three, simplify every fraction: two-tenths plus five-hundredths plus four-thousandths of a kilogram."
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "= 0.254 kg   (Read: zero point two five four kilograms).",
                        "say": "Step four, combine the place values directly: equals zero point two five four kilograms!"
                    }
                ],
                "diag": {"type": "weight_g_kg_balance_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • PP. 67-68 ★ PYQ",
                "title": "All g <-> kg Blanks, Rice Heaps (11.111 kg) & Milligrams",
                "q": "Convert 465, 68, 1560, 704, 560, 2500 g -> kg, add rice heaps & find 1 mg in g (pp. 67-68).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "1 g = 1/1000 kg = 0.001 kg;   1 g = 1000 mg => 1 mg = 1/1000 g = 0.001 g.",
                        "say": "Always state both conversion formulas: divide grams by one thousand for kilograms, and divide milligrams by one thousand for grams."
                    },
                    {
                        "tag": "465 & 68 g",
                        "type": "step",
                        "txt": "465 g = (4/10 + 6/100 + 5/1000) = 0.465 kg;   68 g = (6/100 + 8/1000) = 0.068 kg!",
                        "say": "Four hundred sixty-five grams gives zero point four six five kilograms. Watch sixty-eight grams carefully: zero tenths means one leading zero after the point — zero point zero six eight kilograms!"
                    },
                    {
                        "tag": "1560 & 704 g",
                        "type": "step",
                        "txt": "1560 g = 1 + 5/10 + 6/100 = 1.56 kg;   704 g = (7/10 + 0/100 + 4/1000) = 0.704 kg.",
                        "say": "One thousand five hundred sixty grams is one point five six kilograms, and seven hundred four grams puts zero in hundredths: zero point seven zero four kilograms."
                    },
                    {
                        "tag": "560 & 2500 g",
                        "type": "step",
                        "txt": "560 g = (5/10 + 6/100) = 0.56 kg;   2500 g = (2 + 5/10) = 2.5 kg.",
                        "say": "Five hundred sixty grams is zero point five six kilograms, and two thousand five hundred grams is two point five kilograms."
                    },
                    {
                        "tag": "RICE HEAPS",
                        "type": "step",
                        "txt": "10 kg + 1 kg + 100 g (0.1 kg) + 10 g (0.01 kg) + 1 g (0.001 kg) = 11.111 kg!",
                        "say": "Now add the five golden rice heaps on the right: ten kg plus one kg plus zero point one plus zero point zero one plus zero point zero zero one equals eleven point one one one kilograms!"
                    },
                    {
                        "tag": "1 MG IN G",
                        "type": "ans",
                        "txt": "1 mg = 1/1000 g = 0.001 g   (1 microgram = 1/1000 mg = 0.001 mg).",
                        "say": "And finally on page sixty-eight: one milligram equals zero point zero zero one grams!"
                    }
                ],
                "diag": {"type": "rice_heaps_and_g_kg_table", "fullToSide": False}
            },
            {
                "mode": "CONCEPT",
                "badge": "MONEY • P. 68 ★ PYQ",
                "title": "Money Concept: Rupee <-> Paise (75 p) & 1970s Hotel Bill",
                "q": "Convert 75 paise to ₹ using fraction split & read total 1970s Woodlands bill (pp. 68-69).",
                "hook": "Look at this authentic nineteen-seventies Indian hotel bill! Back when coffee and masala dosa cost just paise, every single rupee equalled one hundred paise — making coins a living example of hundredths!",
                "rows": [
                    {
                        "tag": "IDENTITY",
                        "type": "formula",
                        "txt": "1 rupee (₹1) = 100 paise (p)  =>  1 paisa = 1/100 ₹ = ₹0.01.",
                        "say": "State the money identity clearly: one rupee equals one hundred paise, so one paisa is one-hundredth of a rupee — zero point zero one rupee."
                    },
                    {
                        "tag": "75 p STEP 1",
                        "type": "step",
                        "txt": "75 paise = 75/100 ₹   (each paisa is 1/100 ₹).",
                        "say": "Now convert seventy-five paise down by down: step one, seventy-five over one hundred rupees."
                    },
                    {
                        "tag": "STEP 2 SPLIT",
                        "type": "step",
                        "txt": "= (70/100 + 5/100) ₹   (split tens and ones of paise).",
                        "say": "Step two, split seventy-five into seventy over one hundred plus five over one hundred rupees."
                    },
                    {
                        "tag": "STEP 3 REDUCE",
                        "type": "step",
                        "txt": "= (7/10 + 5/100) ₹ = ₹0.75   (7 tenths + 5 hundredths).",
                        "say": "Step three, simplify seventy over one hundred to seven-tenths: seven-tenths plus five-hundredths equals zero point seven five rupees."
                    },
                    {
                        "tag": "BILL SUM",
                        "type": "step",
                        "txt": "1970s Bill: 1 rupee + 77 paise = 1 + 70/100 + 7/100 = 1 + 7/10 + 7/100.",
                        "say": "Check the total on the nineteen-seventies Woodlands bill: one rupee plus seventy-seven paise!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "75 paise = ₹0.75;   1970s Total Bill = ₹1.77!",
                        "say": "So seventy-five paise is zero point seven five rupees, and the vintage hotel bill totals one point seven seven rupees!"
                    }
                ],
                "diag": {"type": "vintage_bill_75p_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • P. 68 ★ PYQ",
                "title": "All 6 Paise <-> Rupee Table Blanks (Zero Trap 5 p!)",
                "q": "Convert 10 p, 5 p, 36 p, 50 p, 99 p, and 250 p into Rupees (p. 68).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Paise -> ₹: divide by 100   (100 p = ₹1,   10 p = ₹0.10,   1 p = ₹0.01).",
                        "say": "Apply the paise-to-rupees formula: divide paise by one hundred using tenths and hundredths place values."
                    },
                    {
                        "tag": "10 PAISE",
                        "type": "step",
                        "txt": "10 p = 10/100 ₹ = 1/10 ₹ = ₹0.10 (= ₹0.1).",
                        "say": "First blank: ten paise equals ten over one hundred or one-tenth rupee, written ₹0.10."
                    },
                    {
                        "tag": "5 P TRAP!",
                        "type": "warn",
                        "txt": "5 p = 5/100 ₹ = (0/10 + 5/100) ₹ = ₹0.05   (NEVER write ₹0.5 — that is 50 p!).",
                        "say": "Beware this classic exam mistake! Five paise equals five-hundredths, NOT five-tenths — zero holds tenths so five paise is zero point zero five rupees!"
                    },
                    {
                        "tag": "36 & 50 p",
                        "type": "step",
                        "txt": "36 p = (3/10 + 6/100) = ₹0.36;   50 p = (5/10 + 0/100) = ₹0.50.",
                        "say": "Next two blanks: thirty-six paise is zero point three six rupees, and fifty paise is zero point five zero rupees."
                    },
                    {
                        "tag": "99 PAISE",
                        "type": "step",
                        "txt": "99 p = 99/100 = (9/10 + 9/100) ₹ = ₹0.99   (just 1 p less than ₹1!).",
                        "say": "Ninety-nine paise is nine-tenths plus nine-hundredths: zero point nine nine rupees."
                    },
                    {
                        "tag": "250 PAISE",
                        "type": "ans",
                        "txt": "250 p = 250/100 = (200/100 + 50/100) = 2 + 5/10 = ₹2.50!",
                        "say": "And two hundred fifty paise splits into two hundred paise plus fifty paise, giving two point five zero rupees!"
                    }
                ],
                "diag": {"type": "rupee_paise_coins_bill_3d", "fullToSide": False}
            },
            {
                "mode": "SUMMARY",
                "badge": "PART 4 RECAP ★ PYQ",
                "title": "Metric & Money Conversion Bridge + #1 Exam Trap Shield",
                "q": "Recap all metric & money conversions and shield against missing-zero errors.",
                "hook": "Cross our golden three-bridge highway connecting length, weight, and money! Knowing whether a bridge divides by ten, one hundred, or one thousand makes every metric conversion automatic!",
                "rows": [
                    {
                        "tag": "BRIDGE 1",
                        "type": "formula",
                        "txt": "÷ 10 (1 place):  mm -> cm   (e.g., 9 mm = 0.9 cm,   134 mm = 13.4 cm).",
                        "say": "Bridge one, divide by ten: millimetres to centimetres shifts one decimal place."
                    },
                    {
                        "tag": "BRIDGE 2",
                        "type": "formula",
                        "txt": "÷ 100 (2 places):  cm -> m   AND   paise -> ₹!",
                        "say": "Bridge two, divide by one hundred: centimetres to metres and paise to rupees both shift two decimal places."
                    },
                    {
                        "tag": "BRIDGE 3",
                        "type": "formula",
                        "txt": "÷ 1000 (3 places):  g -> kg,   mg -> g,   AND   mm -> m!",
                        "say": "Bridge three, divide by one thousand: grams to kilograms, milligrams to grams, and millimetres to metres all shift three decimal places."
                    },
                    {
                        "tag": "SHIELD 1",
                        "type": "warn",
                        "txt": "Single digit in ÷100 needs 1 zero:  4 cm = 0.04 m,   5 p = ₹0.05.",
                        "say": "Exam shield one: dividing a one-digit number by one hundred ALWAYS needs zero in the tenths spot!"
                    },
                    {
                        "tag": "SHIELD 2",
                        "type": "warn",
                        "txt": "In ÷1000:  5 g = 0.005 kg (2 zeros!),   68 g = 0.068 kg (1 zero!).",
                        "say": "Exam shield two: dividing by one thousand needs two zeros before a single digit and one zero before two digits!"
                    },
                    {
                        "tag": "HABIT",
                        "type": "ans",
                        "txt": "Always write the fraction split step -> zero errors & 100% step marks!",
                        "say": "Keep writing the fraction split step every single time in exams for guaranteed full marks!"
                    }
                ],
                "diag": {"type": "unit_bridge_map_3d", "fullToSide": True}
            }
        ]
    },

    # =========================================================================
    # PART 5: NUMBER LINES, COMPARE, ADD/SUB & REAL DISASTERS (pp. 69-78, Slides 33-42)
    # =========================================================================
    {
        "part_num": 5,
        "slug": "part5",
        "part_title": "Part 5: Number Lines, Comparing & Decimal Ops (pp. 69-78)",
        "section_badge": "SEC 3.6 - 3.7",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 3.6 • NUMBER LINES ★ PYQ",
                "title": "Decimals on the Number Line: 1.01..1.09 & Find A, B, C, D",
                "q": "List decimals between 1 & 1.1 (p. 69); find A, B, C, D on 5.0..5.4 line (p. 70).",
                "hook": "Watch our glowing yellow number line zoom between five and six! When each tenth interval is sliced into ten equal hundredth ticks, pinpointing points A, B, C, and D becomes super sharp!",
                "rows": [
                    {
                        "tag": "ZOOM RULE",
                        "type": "formula",
                        "txt": "Split each 0.1 gap into 10 equal parts -> 1 tiny tick step = 0.01 (1 hundredth).",
                        "say": "Whenever a number line splits a one-tenth gap into ten equal parts, each small tick represents zero point zero one."
                    },
                    {
                        "tag": "1 TO 1.1",
                        "type": "step",
                        "txt": "Hundredths between 1 & 1.1: 1.01, 1.02, 1.03, 1.04, 1.05, 1.06, 1.07, 1.08, 1.09.",
                        "say": "On page sixty-nine, all nine hundredths between one and one point one run smoothly from one point zero one to one point zero nine."
                    },
                    {
                        "tag": "POINT A",
                        "type": "step",
                        "txt": "A sits 9 ticks past 5.0 (1 step before 5.1) -> A = 5.0 + 0.09 = 5.09.",
                        "say": "Now inspect page seventy! Point A stands nine tiny hundredth ticks after five point zero — A equals five point zero nine."
                    },
                    {
                        "tag": "POINT B",
                        "type": "step",
                        "txt": "B sits 3 ticks past 5.1 -> B = 5.1 + 0.03 = 5.13.",
                        "say": "Point B sits three tiny ticks right of five point one, giving five point one three."
                    },
                    {
                        "tag": "POINT C",
                        "type": "step",
                        "txt": "C sits directly on bold major mark 5.2 -> C = 5.2 (= 5.20).",
                        "say": "Point C stands directly on the major mark five point two."
                    },
                    {
                        "tag": "POINT D",
                        "type": "ans",
                        "txt": "D sits 1 tick past 5.3 -> D = 5.31   (A=5.09, B=5.13, C=5.2, D=5.31).",
                        "say": "And point D stands one tiny tick right of five point three, so D equals five point three one!"
                    }
                ],
                "diag": {"type": "number_line_zoom_5_09_3d", "fullToSide": True}
            },
            {
                "mode": "CONCEPT",
                "badge": "ZERO DILEMMA • PP. 70-71 ★ PYQ",
                "title": "The Zero Dilemma: 0.2 = 0.20 = 0.200 vs 0.002 & Matching",
                "q": "Compare 0.2, 0.20, 0.200, 0.02, 0.002 and group equal values from p. 71.",
                "hook": "Why do all three laboratory beakers — zero point two, zero point two zero, and zero point two zero zero — fill to the exact same height, while zero point zero zero two barely drops two tiny drops at the bottom?!",
                "rows": [
                    {
                        "tag": "CORE RULE",
                        "type": "formula",
                        "txt": "Trailing zeros at the extreme RIGHT after '.' add 0 value; zeros BEFORE digits shrink ÷10!",
                        "say": "Remember the golden zero law: adding zeros at the extreme right end after a decimal point leaves value unchanged, while zeros inserted before non-zero digits divide value by ten!"
                    },
                    {
                        "tag": "PROOF 0.2",
                        "type": "step",
                        "txt": "0.2 = 2/10 = 20/100 = 0.20 = 200/1000 = 0.200   (EXACTLY EQUAL!).",
                        "say": "Look at the fraction proof: two-tenths equals twenty-hundredths equals two hundred thousandths, so zero point two, zero point two zero, and zero point two zero zero are identical!"
                    },
                    {
                        "tag": "0.02 & 0.002",
                        "type": "step",
                        "txt": "0.02 = 2/100 = 20/1000;   0.002 = 2/1000   (100× smaller than 0.2!).",
                        "say": "By contrast, zero point zero two is just twenty thousandths, and zero point zero zero two is two thousandths — one hundred times smaller!"
                    },
                    {
                        "tag": "EXTREMES",
                        "type": "step",
                        "txt": "Largest: 0.2 = 0.20 = 0.200 (all tie);   Smallest: 0.002.",
                        "say": "So the three tied numbers at two-tenths are largest, and zero point zero zero two is smallest."
                    },
                    {
                        "tag": "MATCH 4.5",
                        "type": "step",
                        "txt": "4.5 = 4.50 = 04.50 = 4 + 5/10   (leading & outer trailing zeros change nothing).",
                        "say": "Group page seventy-one's numbers: four point five equals four point five zero equals zero four point five zero!"
                    },
                    {
                        "tag": "MATCH 4.05",
                        "type": "ans",
                        "txt": "4.05 = 4.050 = 4 + 5/100   (middle zero locks 5 in hundredths — =/= 4.5!).",
                        "say": "Whereas four point zero five matches only four point zero five zero, because that middle zero holds the tenths place!"
                    }
                ],
                "diag": {"type": "zero_dilemma_scales_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "MAGNIFY • P. 71 ★ PYQ",
                "title": "Magnify the Number Line Twice to Find Thousandths (?)",
                "q": "Find the three decimal numbers at '?' inside all 3 magnified lenses (p. 71).",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Outer ticks = 0.1 -> Zoom 1 (÷10) = 0.01 -> Zoom 2 (÷10) = 0.001 (thousandths)!",
                        "say": "With every ten-times optical zoom on the number line, step size shrinks by ten: from tenths to hundredths to thousandths!"
                    },
                    {
                        "tag": "LENS 1 READ",
                        "type": "step",
                        "txt": "Lens 1 zooms (3.0..3.1) -> (3.05..3.06), pointer at 9th tiny tick past 3.05.",
                        "say": "Lens one zooms between three point zero five and three point zero six, and points to the ninth thousandth tick."
                    },
                    {
                        "tag": "LENS 1 ANS",
                        "type": "step",
                        "txt": "? (1) = 3.05 + 0.009 = 3.059   (\"three point zero five nine\").",
                        "say": "Adding nine thousandths to three point zero five gives three point zero five nine!"
                    },
                    {
                        "tag": "LENS 2 ANS",
                        "type": "step",
                        "txt": "Lens 2 zooms (9.87..9.88) at 6th tick -> ? (2) = 9.87 + 0.006 = 9.876.",
                        "say": "Lens two zooms between nine point eight seven and nine point eight eight, stopping at tick six: nine point eight seven six!"
                    },
                    {
                        "tag": "LENS 3 ANS",
                        "type": "step",
                        "txt": "Lens 3 zooms (0.40..0.41) at 7th tick -> ? (3) = 0.40 + 0.007 = 0.407.",
                        "say": "Lens three zooms between zero point four zero and zero point four one, landing seven ticks past zero point four zero: zero point four zero seven!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "All 3 '?' Answers:  (1) 3.059   |   (2) 9.876   |   (3) 0.407.",
                        "say": "All three magnified targets verified: three point zero five nine, nine point eight seven six, and zero point four zero seven!"
                    }
                ],
                "diag": {"type": "magnifying_glass_3_lenses", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • PP. 71-72 ★ PYQ",
                "title": "Fill Number-Line Drop Boxes a, b, c, d, e, f, g, h",
                "q": "Find decimal numbers in boxes a to h connected by downward arrows (pp. 71-72).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Step size per tick = (Right label - Left label) ÷ (Number of gaps between them).",
                        "say": "Always compute exact tick step size first: subtract left label from right label and divide by how many intervals lie between them."
                    },
                    {
                        "tag": "LINE 1 GAP",
                        "type": "step",
                        "txt": "Line 1 (5 to 10 across 10 gaps): step = (10 - 5) ÷ 10 = 0.5 per tick!",
                        "say": "Line one has ten equal gaps from five to ten, so each tick advances zero point five."
                    },
                    {
                        "tag": "a, b, c",
                        "type": "step",
                        "txt": "a = 5 + 2×0.5 = 6;   b = 5 + 5×0.5 = 7.5;   c = 5 + 9×0.5 = 9.5.",
                        "say": "Following the vertical arrows: box a is six, box b is seven point five, and box c is nine point five."
                    },
                    {
                        "tag": "LINE 2 GAP",
                        "type": "step",
                        "txt": "Line 2 (8 to 8.1 across 10 gaps): step = (8.1 - 8) ÷ 10 = 0.01!",
                        "say": "Line two matches page seventy-two's top scale: ten gaps between eight and eight point one means each tick equals zero point zero one!"
                    },
                    {
                        "tag": "d & e",
                        "type": "step",
                        "txt": "d = 1st tick after 8 -> 8.01;   e = 5th tick after 8 -> 8.05.",
                        "say": "Downward arrows lead cleanly into boxes d equals eight point zero one and e equals eight point zero five!"
                    },
                    {
                        "tag": "LINE 3 GAP",
                        "type": "step",
                        "txt": "Line 3 (4.3 to 4.8 across 10 gaps!): step = (4.8 - 4.3) ÷ 10 = 0.5 ÷ 10 = 0.05!",
                        "say": "Careful on Line three! Between four point three and four point eight there are ten equal intervals, so each tick adds zero point zero five!"
                    },
                    {
                        "tag": "f, g, h",
                        "type": "ans",
                        "txt": "f = 4.35 (tick 1);   g = 4.5 (tick 4);   h = 4.8 + 0.05 = 4.85 (past 4.8!).",
                        "say": "So box f at tick one is four point three five, box g at tick four is four point five, and box h one step right of four point eight is four point eight five!"
                    }
                ],
                "diag": {"type": "number_line_drop_boxes_3d", "fullToSide": False}
            },
            {
                "mode": "CONCEPT",
                "badge": "COMPARING • PP. 72-73 ★ PYQ",
                "title": "Comparing Decimals Left-to-Right: 6.456 vs 6.465 & (a)-(c)",
                "q": "Compare 6.456 & 6.465 stage-by-stage and solve pairs (a)-(c) (pp. 72-73).",
                "hook": "Watch the textbook's three-stage arrow comparison race between six point four five six and six point four six five! Both tie at units six and tie at tenths six point four — watch hundredths decide the winner!",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Compare strictly LEFT to RIGHT: Units -> Tenths -> Hundredths -> Thousandths.",
                        "say": "Rule for comparing decimals: compare digits place by place starting from the leftmost place value, never by counting total digits!"
                    },
                    {
                        "tag": "STAGE 1",
                        "type": "step",
                        "txt": "[6].456 vs [6].465 -> Both have 6 units (Both reach 6 — Tie!).",
                        "say": "Stage one in the textbook diagram: red arrows compare the ones digit six in both numbers, so both arrows stop at six."
                    },
                    {
                        "tag": "STAGE 2",
                        "type": "step",
                        "txt": "[6.4]56 vs [6.4]65 -> Both have 4 tenths (Both reach 6.4 — Tie!).",
                        "say": "Stage two: arrows box six point four in both numbers because both share four-tenths."
                    },
                    {
                        "tag": "STAGE 3",
                        "type": "step",
                        "txt": "[6.45]6 vs [6.46]5 -> 5 hundredths < 6 hundredths => 6.465 > 6.456!",
                        "say": "Stage three breaks the tie at the hundredths place! Six point four six passes six point four five, proving six point four six five is greater!"
                    },
                    {
                        "tag": "TRY (a-b)",
                        "type": "step",
                        "txt": "(a) 1.23 < 1.32 (2/10 < 3/10);   (b) 3.81 < 13.800 (3 units < 13 units!).",
                        "say": "Now solve Try This pairs on page seventy-three: in a, one point three two beats one point two three at tenths; in b, thirteen point eight zero zero beats three point eight one right at the units!"
                    },
                    {
                        "tag": "TRY (c)",
                        "type": "ans",
                        "txt": "(c) 1.009 < 1.090 (0/100 < 9/100);   Main Winner: 6.465 > 6.456!",
                        "say": "In pair c, nine-hundredths beats zero-hundredths, so one point zero nine zero is greater than one point zero zero nine!"
                    }
                ],
                "diag": {"type": "compare_6456_vs_6465_arrows", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "CLOSEST & PUZZLE • P. 73 ★ PYQ",
                "title": "Closest Decimal Neighbours & {4, 1, 8, 2, 5} Target 25",
                "q": "Which decimal is closer in each pair? Arrange {4,1,8,2,5} closest to 25 (p. 73).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Exact Distance = |Target - Candidate|;   Smaller distance hits closer to bullseye!",
                        "say": "To tell which decimal is closer without guessing, subtract to compute the exact gap from the target."
                    },
                    {
                        "tag": "TO 1.01",
                        "type": "step",
                        "txt": "Closer to 1.01 (0.9 vs 1): |1.01 - 1| = 0.01 < |1.01 - 0.9| = 0.11 -> 1 wins!",
                        "say": "First pair near one point zero one: one is only zero point zero one away, whereas zero point nine is zero point one one away — one wins!"
                    },
                    {
                        "tag": "TO 1.1",
                        "type": "step",
                        "txt": "Closer to 1.1 (1.09 vs 1.14): |1.10 - 1.09| = 0.01 < |1.14 - 1.10| = 0.04 -> 1.09 wins!",
                        "say": "Second pair near one point one: one point zero nine is just one hundredth away versus four hundredths for one point one four — one point zero nine wins!"
                    },
                    {
                        "tag": "3.65 & 1.08",
                        "type": "step",
                        "txt": "To 3.65: 4 is 0.35 away (vs 3: 0.65) -> 4 wins;   To 1.08: 1 is 0.08 away -> 1 wins.",
                        "say": "Near three point six five, four is only zero point three five away so four wins. Near one point zero eight, one wins at zero point zero eight away!"
                    },
                    {
                        "tag": "CARDS {4,1,8,2,5}",
                        "type": "step",
                        "txt": "Target 25 in form __.___:  Compare 25.148 (gap 0.148) vs 24.851 (gap 0.149)!",
                        "say": "Now test the two closest candidates from digits four, one, eight, two, five around twenty-five: twenty-five point one four eight versus twenty-four point eight five one!"
                    },
                    {
                        "tag": "BULLSEYE",
                        "type": "ans",
                        "txt": "Winner = 25.148 (closer by 0.001!);   (Book Solution also notes 8.542 / 124.58).",
                        "say": "Twenty-five point one four eight lies zero point one four eight from twenty-five, beating twenty-four point eight five one by one-thousandth! Remember textbook notes eight point five four two or one hundred twenty-four point five eight too."
                    }
                ],
                "diag": {"type": "closest_decimal_target_3d", "fullToSide": False}
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 3.7 • ADD & SUBTRACT ★ PYQ",
                "title": "Decimal Point Alignment Rule: Column Addition & Subtraction",
                "q": "Solve 2.7+3.5, 3.5-2.7, 75.345+86.691 & Try This 84.691-77.345 (pp. 74-75).",
                "hook": "Watch our glowing vertical laser plumb-line drop straight through every decimal point! Locking dots vertically aligns ones, tenths, hundredths, and thousandths automatically — preventing the number-one column mistake!",
                "rows": [
                    {
                        "tag": "GOLDEN RULE",
                        "type": "formula",
                        "txt": "ALWAYS align '.' vertically directly under '.' & pad trailing 0s before adding/subtracting!",
                        "say": "Here is the golden column rule: line up all decimal points straight on the vertical laser line and fill trailing gaps with zero."
                    },
                    {
                        "tag": "MINI EX",
                        "type": "step",
                        "txt": "2.7 + 3.5 = 6.2 (carry 12/10);   3.5 - 2.7 = 0.8 (borrow 1 = 10/10).",
                        "say": "Check Priyanka's simple warm-up: two point seven plus three point five equals six point two, and three point five minus two point seven equals zero point eight."
                    },
                    {
                        "tag": "75.345 +",
                        "type": "step",
                        "txt": "75.345 + 86.691: 6/1000, 13/100 (carry 1), 10/10 (carry 1), 162 -> 162.036!",
                        "say": "Now align seventy-five point three four five plus eighty-six point six nine one: six thousandths, three hundredths carrying one-tenth, zero tenths carrying one unit — sum one hundred sixty-two point zero three six!"
                    },
                    {
                        "tag": "TRY THIS",
                        "type": "step",
                        "txt": "Solve 84.691 - 77.345   (align dots vertically).",
                        "say": "Now solve Try This on page seventy-five: eighty-four point six nine one minus seventy-seven point three four five."
                    },
                    {
                        "tag": "BORROW",
                        "type": "step",
                        "txt": "11-5 = 6 (/1000);  8-4 = 4 (/100);  6-3 = 3 (/10);  84-77 = 7 wholes.",
                        "say": "Borrow one hundredth so eleven minus five is six, eight minus four is four, six minus three is three, and eighty-four minus seventy-seven leaves seven wholes."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "75.345 + 86.691 = 162.036   |   84.691 - 77.345 = 7.346.",
                        "say": "Verified exact results: sum is one hundred sixty-two point zero three six, and difference is seven point three four six!"
                    }
                ],
                "diag": {"type": "decimal_add_sub_align_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • P. 75 ★ PYQ",
                "title": "All 16 Sums & Differences (Q1 & Q2) + Sequence 4.4..6.0",
                "q": "Find sums Q1 (a-h), differences Q2 (a-h), and sequence 4.4, 4.8... (p. 75).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Pad shorter numbers with trailing zeros (e.g. 17 -> 17.000, 9.9 -> 9.90)!",
                        "say": "Pad trailing zeros before adding or subtracting so every digit aligns cleanly under its matching place value."
                    },
                    {
                        "tag": "Q1 (a-d)",
                        "type": "step",
                        "txt": "(a) 5.3+2.6 = 7.9;  (b) 18+8.8 = 26.8;  (c) 2.15+5.26 = 7.41;  (d) 9.01+9.10 = 18.11.",
                        "say": "Question one parts a to d: seven point nine, twenty-six point eight, seven point four one, and eighteen point one one."
                    },
                    {
                        "tag": "Q1 (e-h)",
                        "type": "step",
                        "txt": "(e) 29.19+9.91 = 39.10;  (f) 0.77+0.764 = 1.534;  (g) 0.78;  (h) 6.723.",
                        "say": "Question one parts e to h: thirty-nine point one zero, one point five three four, zero point seven eight, and six point seven two three."
                    },
                    {
                        "tag": "Q2 (a-d)",
                        "type": "step",
                        "txt": "(a) 5.6-2.3 = 3.3;  (b) 18-8.8 = 9.2;  (c) 10.4-4.5 = 5.9;  (d) 17.000-16.198 = 0.802.",
                        "say": "Question two subtractions a to d: three point three, nine point two, five point nine, and seventeen point zero zero zero minus sixteen point one nine eight equals zero point eight zero two!"
                    },
                    {
                        "tag": "Q2 (e-f)",
                        "type": "step",
                        "txt": "(e) 17.00 - 0.05 = 16.95;   (f) 34.505 - 18.100 = 16.405.",
                        "say": "Subparts e and f: sixteen point nine five, and sixteen point four zero five."
                    },
                    {
                        "tag": "Q2 (g-h)",
                        "type": "step",
                        "txt": "(g) 9.90 - 9.09 = 0.81;   (h) 6.236 - 0.487 = 5.749.",
                        "say": "Subparts g and h: nine point nine zero minus nine point zero nine leaves zero point eight one, and six point two three six minus zero point four eight seven equals five point seven four nine."
                    },
                    {
                        "tag": "SEQUENCE",
                        "type": "ans",
                        "txt": "Pattern 4.4, 4.8, 5.2, 5.6, 6.0 (+0.4 each)  ->  6.4,   6.8,   7.2.",
                        "say": "Look at the sequence at the bottom: adding zero point four each step after six point zero gives six point four, six point eight, and seven point two!"
                    }
                ],
                "diag": {"type": "p75_column_grid_16", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "PATTERNS & EST • P. 76 ★ PYQ",
                "title": "All 8 Decimal Sequences (a)-(h) & Estimation 25.936 + 8.202",
                "q": "Find next 3 terms of sequences (a)-(h) & bracket 25.936 + 8.202 (p. 76).",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Find constant jump = Term 2 - Term 1;  for Sum Bounds use Floor + Floor & Ceil + Ceil.",
                        "say": "Find the constant jump by subtracting adjacent terms, and estimate sums by bracketing each decimal between whole numbers!"
                    },
                    {
                        "tag": "SEQ (a-b)",
                        "type": "step",
                        "txt": "(a) +0.05 -> 4.55, 4.6, 4.65;   (b) +0.50 -> 27.25, 27.75, 28.25.",
                        "say": "Track a adds five hundredths: four point five five, four point six, four point six five. Track b adds zero point five zero: twenty-seven point two five, twenty-seven point seven five, twenty-eight point two five."
                    },
                    {
                        "tag": "SEQ (c-d)",
                        "type": "step",
                        "txt": "(c) +0.11 -> 10.89, 11.00, 11.11;   (d) +2.5 -> 21.0, 23.5, 26.0.",
                        "say": "Track c adds zero point one one: ten point eight nine, eleven point zero zero, eleven point one one. Track d adds two point five: twenty-one, twenty-three point five, twenty-six."
                    },
                    {
                        "tag": "SEQ (e-f)",
                        "type": "step",
                        "txt": "(e) +0.9 -> 11.2, 12.1, 13.0;   (f) -0.05 -> 4.85, 4.80, 4.75.",
                        "say": "Track e adds zero point nine: eleven point two, twelve point one, thirteen. Track f subtracts five hundredths: four point eight five, four point eight zero, four point seven five."
                    },
                    {
                        "tag": "SEQ (g-h)",
                        "type": "step",
                        "txt": "(g) -0.50 -> 10.95, 10.45, 9.95;   (h) -3.5 -> 26.0, 22.5, 19.0.",
                        "say": "Track g drops zero point five zero: ten point nine five, ten point four five, nine point nine five. Track h drops three point five: twenty-six, twenty-two point five, nineteen."
                    },
                    {
                        "tag": "ESTIMATE",
                        "type": "ans",
                        "txt": "25+8 < 25.936 + 8.202 < 26+9  =>  33 < 34.138 < 35 (closest whole = 34!).",
                        "say": "Since twenty-five point nine three six lies between twenty-five and twenty-six, and eight point two zero two lies between eight and nine, the sum sits strictly between thirty-three and thirty-five — exact value thirty-four point one three eight!"
                    }
                ],
                "diag": {"type": "eight_decimal_sequences_3d", "fullToSide": False}
            },
            {
                "mode": "CONCEPT",
                "badge": "REAL LIFE & HISTORY • PP. 76-78 ★ HOTS",
                "title": "Decimal Disasters, Non-Decimal Clocks/Cricket & History",
                "q": "Analyze decimal-point disasters, deceptive dots (4.5 hrs, 5.5 overs), & pioneers (pp. 76-78).",
                "hook": "Look at this analog clock showing four-thirty AND this cricket scoreboard reading five point five overs! Clocks count sixty minutes per hour and cricket counts six balls per over — neither uses base ten!",
                "rows": [
                    {
                        "tag": "DISASTERS",
                        "type": "warn",
                        "txt": "Amsterdam paid €188M instead of €1.88M!   Air Canada 22,300 lb vs kg;   0.5 vs 0.05 mg dose!",
                        "say": "One missing dot in Amsterdam transferred one hundred times too much money; confusing pounds and kilograms nearly crashed Flight one forty-three; and shifting one dot in medicine makes a ten-times overdose!"
                    },
                    {
                        "tag": "CLOCK 4.5",
                        "type": "formula",
                        "txt": "1 hour = 60 min (NOT 100!):  4.5 hrs = 4 hrs + 0.5×60 min = 4:30 (NOT 4 hr 50 min!).",
                        "say": "Beware deceptive decimals on clocks! Four point five hours means four hours and half of sixty minutes, which is four hours thirty minutes!"
                    },
                    {
                        "tag": "FEET-INCH",
                        "type": "step",
                        "txt": "1 ft = 12 in:  2.5 ft = 2 ft + 6 in = 2'6\"   (=/= 2 ft 5 in = 2'5\").",
                        "say": "Because one foot equals twelve inches, two point five feet equals two feet six inches, never two feet five inches!"
                    },
                    {
                        "tag": "CRICKET",
                        "type": "step",
                        "txt": "1 over = 6 balls: Cricket '5.5 overs' = 5 5/6 overs = 5 overs + 5 balls!",
                        "say": "In cricket scoreboards, the dot is merely a separator: five point five overs means five completed overs plus five balls out of six!"
                    },
                    {
                        "tag": "PIONEERS",
                        "type": "step",
                        "txt": "Shridharacharya (8th c. India) -> al-Uqlidisi (950 CE mark) -> John Napier (1616 '.').",
                        "say": "History check: ancient Indian mathematician Shridharacharya described decimal fractions, al-Uqlidisi popularized base-ten separator marks in nine fifty CE, and John Napier popularized today's period symbol!"
                    },
                    {
                        "tag": "RULE",
                        "type": "ans",
                        "txt": "Always check unit base first: Metric (base-10) vs Clock (60), Inch (12), Over (6).",
                        "say": "Smart habit: verify the unit base before reading any dot!"
                    }
                ],
                "diag": {"type": "disasters_and_clocks_3d", "fullToSide": True}
            }
        ]
    },

    # =========================================================================
    # PART 6: END-OF-CHAPTER FIGURE IT OUT Q1 TO Q16 (1 QUESTION PER SLIDE, Slides 43-58)
    # =========================================================================
    {
        "part_num": 6,
        "slug": "part6",
        "part_title": "Part 6: Complete Final Exercise Q1 to Q16 (pp. 78-80)",
        "section_badge": "FINAL FIGURE IT OUT",
        "slides": [
            # Q1 (Slide 43)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q1 (P. 78) ★ PYQ",
                "title": "Question 1: Convert Fractions (a)-(d) Into Decimals",
                "q": "Convert into decimals: (a) 5/100, (b) 16/1000, (c) 12/10, (d) 254/1000 (p. 78).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "1/10 = 0.1  |  1/100 = 0.01  |  1/1000 = 0.001   (zeros count decimal places!).",
                        "say": "Always count the zeros in the denominator: ten gives one decimal place, one hundred gives two, and one thousand gives three!"
                    },
                    {
                        "tag": "PART (a)",
                        "type": "step",
                        "txt": "(a) 5/100 = 0 wholes + 0/10 + 5/100 = 0.05   (2 decimal places!).",
                        "say": "Part a: five over one hundred has zero tenths and five hundredths — zero point zero five."
                    },
                    {
                        "tag": "PART (b)",
                        "type": "step",
                        "txt": "(b) 16/1000 = 10/1000 + 6/1000 = 1/100 + 6/1000 = 0.016   (3 places!).",
                        "say": "Part b: sixteen over one thousand splits into one-hundredth plus six-thousandths, zero point zero one six."
                    },
                    {
                        "tag": "PART (c)",
                        "type": "step",
                        "txt": "(c) 12/10 = 10/10 + 2/10 = 1 + 2/10 = 1.2.",
                        "say": "Part c: twelve-tenths equals ten-tenths plus two-tenths, which is one whole and two-tenths — one point two."
                    },
                    {
                        "tag": "PART (d)",
                        "type": "step",
                        "txt": "(d) 254/1000 = (200+50+4)/1000 = 2/10 + 5/100 + 4/1000 = 0.254.",
                        "say": "Part d: split two hundred fifty-four thousandths into two-tenths, five-hundredths, and four-thousandths — zero point two five four."
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Q1 Answers:  (a) 0.05   |   (b) 0.016   |   (c) 1.2   |   (d) 0.254.",
                        "say": "All four gauge dials locked: zero point zero five, zero point zero one six, one point two, and zero point two five four!"
                    }
                ],
                "diag": {"type": "q1_fraction_dials_3d", "fullToSide": False}
            },
            # Q2 (Slide 44)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q2 (P. 79) ★ PYQ",
                "title": "Question 2: Expand Decimals Into Tenths, Hundredths & Thousandths",
                "q": "Write as sum of tenths, hundredths & thousandths: (a) 0.34, (b) 1.02, (c) 0.8, (d) 0.362.",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Decimal = Wholes + (1st digit)/10 + (2nd digit)/100 + (3rd digit)/1000.",
                        "say": "Watch the decimal number pass through our crystal prism! The first digit right of the point becomes tenths, the second becomes hundredths, and the third becomes thousandths."
                    },
                    {
                        "tag": "PART (a)",
                        "type": "step",
                        "txt": "(a) 0.34 = 3 in tenths + 4 in hundredths = 3/10 + 4/100.",
                        "say": "Part a: zero point three four splits into three-tenths plus four-hundredths."
                    },
                    {
                        "tag": "PART (b)",
                        "type": "step",
                        "txt": "(b) 1.02 = 1 whole + 0/10 + 2/100 = 1 + 2/100   (= 100/100 + 2/100).",
                        "say": "Part b: one point zero two has one whole unit, zero tenths, and two-hundredths — one plus two over one hundred."
                    },
                    {
                        "tag": "PART (c)",
                        "type": "step",
                        "txt": "(c) 0.8 = 8 in tenths = 8/10   (no hundredths or thousandths!).",
                        "say": "Part c: zero point eight simply splits into eight-tenths."
                    },
                    {
                        "tag": "PART (d)",
                        "type": "step",
                        "txt": "(d) 0.362 = 3/10 + 6/100 + 2/1000   (all three fractional columns!).",
                        "say": "Part d: zero point three six two expands across all three fractional beams: three-tenths plus six-hundredths plus two-thousandths."
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "(a) 3/10+4/100 | (b) 1+2/100 | (c) 8/10 | (d) 3/10+6/100+2/1000.",
                        "say": "Every subpart written cleanly in expanded fractional form for full exam marks!"
                    }
                ],
                "diag": {"type": "q2_prism_splitter_3d", "fullToSide": False}
            },
            # Q3 (Slide 45)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q3 (P. 79) ★ PYQ",
                "title": "Question 3: Identify Letters a, c, b on 6.4 to 6.6 Number Line",
                "q": "What decimal number does each letter (a, b, c) represent on the 6.4..6.6 scale? (p. 79).",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "6.4 to 6.5 is split into 4 equal gaps;  6.5 to 6.6 is also split into 4 equal gaps.",
                        "say": "Look carefully at the tick spacing in Question three! Count the gaps between six point four and six point five: there are four equal gaps!"
                    },
                    {
                        "tag": "STEP SIZE",
                        "type": "formula",
                        "txt": "Step size per tick = 0.1 ÷ 4 = 0.025!   (NOT 0.01 or 0.02!).",
                        "say": "Apply our step-size formula: zero point one divided by four equal gaps equals zero point zero two five per tick!"
                    },
                    {
                        "tag": "LETTER a",
                        "type": "step",
                        "txt": "a sits at 2nd tick past 6.4 (exact midpoint 6.4..6.5) -> a = 6.4 + 2×0.025 = 6.45.",
                        "say": "Point a stands two ticks past six point four, halfway to six point five: six point four five!"
                    },
                    {
                        "tag": "LETTER c",
                        "type": "step",
                        "txt": "c sits at 1st tick past 6.5 -> c = 6.5 + 1×0.025 = 6.525.",
                        "say": "Point c stands one single quarter-tenth tick past six point five: six point five plus zero point zero two five equals six point five two five!"
                    },
                    {
                        "tag": "LETTER b",
                        "type": "step",
                        "txt": "b sits at 2nd tick past 6.5 (midpoint 6.5..6.6) -> b = 6.5 + 2×0.025 = 6.55.",
                        "say": "Point b stands two ticks past six point five: six point five five!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Q3 Exact Values:  a = 6.45   |   c = 6.525   |   b = 6.55.",
                        "say": "So the three letters represent a equals six point four five, c equals six point five two five, and b equals six point five five!"
                    }
                ],
                "diag": {"type": "q3_zoom_64_to_66_3d", "fullToSide": False}
            },
            # Q4 (Slide 46)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q4 (P. 79) ★ PYQ",
                "title": "Question 4: Arrange All 4 Sets (a)-(d) in Descending Order",
                "q": "Arrange largest to smallest: all 4 sets (a), (b), (c), and (d) (p. 79).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Pad with trailing zeros to match decimal places, then rank LARGEST -> SMALLEST!",
                        "say": "Descending means biggest first, smallest last! Always pad trailing zeros so every decimal shows the same number of places."
                    },
                    {
                        "tag": "SET (a)",
                        "type": "step",
                        "txt": "(a) Pad 3 places: 11.100 > 11.010 > 1.101 > 1.011 > 1.010.",
                        "say": "Set a descending: eleven point one zero, eleven point zero one, one point one zero one, one point zero one one, and one point zero one."
                    },
                    {
                        "tag": "SET (b)",
                        "type": "step",
                        "txt": "(b) All 2.xxx -> compare tenths & hundredths: 2.768 > 2.698 > 2.675 > 2.567 > 2.499.",
                        "say": "Set b descending: two point seven six eight leads, followed by two point six nine eight, two point six seven five, two point five six seven, and two point four nine nine."
                    },
                    {
                        "tag": "SET (c)",
                        "type": "step",
                        "txt": "(c) Weights (g): 4.678 > 4.666 > 4.656 > 4.600 > 4.595.",
                        "say": "Set c descending in grams: four point six seven eight, four point six six six, four point six five six, four point six zero zero, and four point five nine five."
                    },
                    {
                        "tag": "SET (d) CARE!",
                        "type": "warn",
                        "txt": "(d) Pad 33.31 -> 33.310,  33.13 -> 33.130!  Compare tenths .3xx vs .1xx!",
                        "say": "Careful on set d! Thirty-three point three one equals thirty-three point three one zero, clearly bigger than thirty-three point one three three!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "(d) 33.331 > 33.313 > 33.31 > 33.133 > 33.13  (all 4 sets descending!).",
                        "say": "Set d in order: thirty-three point three three one, thirty-three point three one three, thirty-three point three one, thirty-three point one three three, and thirty-three point one three!"
                    }
                ],
                "diag": {"type": "q4_medal_podiums_3d", "fullToSide": False}
            },
            # Q5 (Slide 47)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q5 (P. 79) ★ PYQ",
                "title": "Question 5: Digit Puzzle {1, 4, 0, 8, 6} -> Near 30 & Between 100-1000",
                "q": "Using 1, 4, 0, 8, 6 make: (a) closest to 30; (b) smallest between 100 and 1000 (p. 79).",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Available digits (used once each):  { 1,  4,  0,  8,  6 }.",
                        "say": "We have five digit tiles: one, four, zero, eight, and six."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "(a) Minimize |Num - 30|;   (b) Place smallest valid digits left to right >= 100.",
                        "say": "To get closest to thirty, test values just below and just above thirty; to make the smallest decimal between one hundred and one thousand, put the smallest non-zero digit in hundreds and sort ascending!"
                    },
                    {
                        "tag": "PART (a) TEST",
                        "type": "step",
                        "txt": "(a) Since no 2 or 3 exists: best below 30 is 18.640 (gap 11.36);  best above is 40.168!",
                        "say": "Look! We have neither two nor three! Below thirty, the largest number we can form is eighteen point six four zero, eleven point three six away! Above thirty, the smallest possible start is forty point one six eight!"
                    },
                    {
                        "tag": "PART (a) ANS",
                        "type": "step",
                        "txt": "|40.168 - 30| = 10.168 < 11.360  =>  40.168 wins closest to 30!",
                        "say": "Since ten point one six eight is closer to thirty than eleven point three six, forty point one six eight is the exact winner!"
                    },
                    {
                        "tag": "PART (b) BUILD",
                        "type": "step",
                        "txt": "(b) Between 100 & 1000 needs 3 whole digits: H=1, T=0, O=4, then .68.",
                        "say": "For part b, we need a three-digit whole part between one hundred and one thousand, made as tiny as possible: hundreds one, tens zero, ones four, then decimals six and eight!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Q5 Answers:  (a) 40.168 (closest to 30)   |   (b) 104.68 (smallest in 100..1000).",
                        "say": "Both textbook answers verified completely: forty point one six eight and one hundred four point six eight!"
                    }
                ],
                "diag": {"type": "q5_digit_cards_30_3d", "fullToSide": False}
            },
            # Q6 (Slide 48)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q6 (P. 79) ★ PYQ",
                "title": "Question 6: Does More Digits Always Mean a Greater Decimal?",
                "q": "Will a decimal number with more digits be greater than one with fewer digits? (p. 79).",
                "rows": [
                    {
                        "tag": "HYPOTHESIS",
                        "type": "step",
                        "txt": "Claim tested: 'A decimal with MORE digits is always GREATER than fewer digits.'",
                        "say": "Let us test this famous exam misconception on our myth-buster seesaw! Is a longer decimal always bigger?"
                    },
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Compare left-to-right by PLACE VALUE (Tenths before Hundredths), NOT digit length!",
                        "say": "State the decimal comparison rule: value is decided by place value from left to right, never by how many digits appear after the dot."
                    },
                    {
                        "tag": "COUNTER EX",
                        "type": "step",
                        "txt": "Take 2.05 (3 digits total)  vs  2.5 (only 2 digits total!).",
                        "say": "Consider our textbook counterexample: compare two point zero five which has three digits against two point five which has only two digits."
                    },
                    {
                        "tag": "PAD ZEROS",
                        "type": "step",
                        "txt": "Convert to like decimals:  2.05 = 2 + 5/100;   2.5 = 2.50 = 2 + 50/100.",
                        "say": "Write both with two decimal places: two point zero five has zero tenths and five hundredths, while two point five equals two point five zero — fifty hundredths!"
                    },
                    {
                        "tag": "COMPARE",
                        "type": "step",
                        "txt": "5 tenths (50/100)  >  0 tenths (5/100)  =>  2.5 > 2.05!",
                        "say": "So the shorter decimal two point five is strictly heavier and larger than two point zero five — myth busted!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Answer: NO! Example: 2.5 (fewer digits) > 2.05 (more digits).",
                        "say": "Exam answer: No, it is not necessary — for example, two point five is greater than two point zero five!"
                    }
                ],
                "diag": {"type": "q6_more_digits_myth_3d", "fullToSide": False}
            },
            # Q7 (Slide 49)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q7 (P. 79) ★ 5-MK PYQ",
                "title": "Question 7: Mahi's Total Vegetable Weight",
                "q": "Mahi buys 0.25 kg beans, 0.3 kg carrots, 0.5 kg potatoes, 0.2 kg capsicums, 0.05 kg ginger. Total weight?",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Beans = 0.25 kg, Carrots = 0.30 kg, Potatoes = 0.50 kg, Capsicums = 0.20 kg, Ginger = 0.05 kg.",
                        "say": "List every item's weight padded cleanly to two decimal places: beans zero point two five, carrots zero point three zero, potatoes zero point five zero, capsicums zero point two zero, and ginger zero point zero five kilograms."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Total Weight = Sum of all 5 items (align decimal points vertically!).",
                        "say": "To find total weight carried in Mahi's basket, add all five weights vertically with decimal points lined up."
                    },
                    {
                        "tag": "PAIR SMART",
                        "type": "step",
                        "txt": "Friendly pairs: (0.25 + 0.05) = 0.30 kg;   (0.30 + 0.20 + 0.50) = 1.00 kg.",
                        "say": "Spot two super-neat friendly groups: zero point two five plus zero point zero five equals zero point three zero kg; and zero point three plus zero point two plus zero point five equals exact one point zero zero kg!"
                    },
                    {
                        "tag": "COLUMN ADD",
                        "type": "step",
                        "txt": "Hundredths: 5+0+0+0+5 = 10 -> 0 (carry +1/10);  Tenths: 2+3+5+2+0+1 = 13 -> 3 (carry +1).",
                        "say": "Verify column by column: hundredths five plus five equals ten, carry one to tenths; tenths sums to thirteen, write three and carry one to wholes!"
                    },
                    {
                        "tag": "CHECK UNIT",
                        "type": "step",
                        "txt": "1.00 kg + 0.30 kg = 1.30 kg (= 1300 grams = 1 kg 300 g).",
                        "say": "So one point zero zero plus zero point three zero equals one point three zero kilograms!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Total weight of vegetables bought by Mahi = 1.3 kg (1.30 kg).",
                        "say": "Final exam sentence: total weight of items Mahi bought is one point three kilograms!"
                    }
                ],
                "diag": {"type": "q7_mahi_vegetable_scale_3d", "fullToSide": False}
            },
            # Q8 (Slide 50)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q8 (P. 79) ★ 5-MK PYQ",
                "title": "Question 8: Pinto's Milk Dairy Supply (Last 3 Days)",
                "q": "Pinto supplies 3.79 L, 4.2 L, 4.25 L in first 3 days & 25 L total in 6 days. Find last 3 days milk.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Day 1 = 3.79 L,   Day 2 = 4.20 L,   Day 3 = 4.25 L;   Total (6 days) = 25.00 L.",
                        "say": "List everything given with trailing zeros padded: three point seven nine, four point two zero, and four point two five litres in three days out of twenty-five point zero zero litres total."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Last 3 days milk = Total (6 days) - Milk supplied in First 3 days.",
                        "say": "State our two-step plan: first add the first three days' supply, then subtract that subtotal from twenty-five litres."
                    },
                    {
                        "tag": "STEP 1 ADD",
                        "type": "step",
                        "txt": "First 3 days = 3.79 + 4.20 + 4.25:  hundredths 9+5=14 -> .x4 (+1);  tenths 7+2+2+1=12 -> .24 (+1).",
                        "say": "Add the three cans cleanly: nine plus five is fourteen hundredths, write four carry one; seven plus two plus two plus one is twelve tenths, write two carry one!"
                    },
                    {
                        "tag": "SUBTOTAL",
                        "type": "step",
                        "txt": "First 3 days total = 12.24 L.",
                        "say": "Three plus four plus four plus carried one gives twelve point two four litres supplied in the first three days."
                    },
                    {
                        "tag": "STEP 2 SUB",
                        "type": "step",
                        "txt": "Remaining = 25.00 - 12.24  (borrow across zeros: 24 + 9/10 + 10/100).",
                        "say": "Now subtract twelve point two four from twenty-five point zero zero! Borrowing makes it twenty-four ones, nine tenths, and ten hundredths."
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "10-4 = 6,  9-2 = 7,  24-12 = 12  =>  Last 3 days milk = 12.76 L!",
                        "say": "Ten minus four is six, nine minus two is seven, and twenty-four minus twelve is twelve — Pinto supplied twelve point seven six litres in the last three days!"
                    }
                ],
                "diag": {"type": "q8_pinto_milk_cans_3d", "fullToSide": False}
            },
            # Q9 (Slide 51)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q9 (P. 79) ★ PYQ",
                "title": "Question 9: Tinku's Weight Change (January to February)",
                "q": "Tinku weighed 35.75 kg in January & 34.50 kg in February. Gained or lost? How much?",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Weight in January = 35.75 kg;   Weight in February = 34.50 kg.",
                        "say": "Record both weighing-scale readings clearly: January weight thirty-five point seven five kg, and February weight thirty-four point five zero kg."
                    },
                    {
                        "tag": "COMPARE",
                        "type": "step",
                        "txt": "Since 34.50 kg < 35.75 kg, Tinku has LOST weight!",
                        "say": "Compare February against January: thirty-four point five zero is less than thirty-five point seven five, so Tinku has lost weight."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Weight Lost = (Initial January Weight) - (Final February Weight).",
                        "say": "State the subtraction formula: weight loss equals January weight minus February weight."
                    },
                    {
                        "tag": "STEP 1 SUB",
                        "type": "step",
                        "txt": "Hundredths: 5 - 0 = 5;   Tenths: 7 - 5 = 2   (-> .25).",
                        "say": "Subtract fractional columns right to left: five minus zero leaves five hundredths; seven minus five leaves two tenths."
                    },
                    {
                        "tag": "STEP 2 WHOLES",
                        "type": "step",
                        "txt": "Whole units: 35 - 34 = 1 kg -> Change = 1.25 kg.",
                        "say": "Subtract whole kilograms: thirty-five minus thirty-four equals one whole kilogram."
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Tinku LOST 1.25 kg (= 1 kg 250 g) between January and February.",
                        "say": "Final exam answer: Tinku has lost weight, and the change in weight is one point two five kilograms!"
                    }
                ],
                "diag": {"type": "q9_tinku_weighing_scale_3d", "fullToSide": False}
            },
            # Q10 (Slide 52)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q10 (P. 79) ★ PYQ",
                "title": "Question 10: Extend Alternating Decimal Pattern 5.5, 6.4, 6.39...",
                "q": "Extend: 5.5, 6.4, 6.39, 7.29, 7.28, [6.18->8.18], [6.17->8.17], ____, ____ (p. 79).",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Sequence: 5.5 -> 6.4 -> 6.39 -> 7.29 -> 7.28 -> (8.18 -> 8.17) -> __, __.",
                        "say": "Examine the differences between every pair of jumps along our zig-zag pattern track!"
                    },
                    {
                        "tag": "FIND RULE",
                        "type": "formula",
                        "txt": "Alternating two-step rule:  Jump UP +0.9,   Step BACK -0.01,   repeat!",
                        "say": "Look at those first four jumps: five point five plus zero point nine makes six point four; minus zero point zero one makes six point three nine; plus zero point nine makes seven point two nine; minus zero point zero one makes seven point two eight!"
                    },
                    {
                        "tag": "PRINT TYPO!",
                        "type": "warn",
                        "txt": "Print Note: 7.28 + 0.9 = 8.18, then -0.01 = 8.17! (Book printed '6.18, 6.17' typo).",
                        "say": "Important textbook note! Seven point two eight plus zero point nine equals eight point one eight, followed by eight point one seven — the textbook solved with eight point one seven even though page seventy-nine accidentally printed six point one eight!"
                    },
                    {
                        "tag": "NEXT TERM 1",
                        "type": "step",
                        "txt": "Next odd jump (+0.9):  8.17 + 0.90 = 9.07   (check carry: 1+9 = 10 -> +1!).",
                        "say": "Following the verified rule and official solution from eight point one seven, jump forward plus zero point nine zero to land on nine point zero seven!"
                    },
                    {
                        "tag": "NEXT TERM 2",
                        "type": "step",
                        "txt": "Next even step (-0.01):  9.07 - 0.01 = 9.06.",
                        "say": "Then step back by minus zero point zero one: nine point zero seven minus zero point zero one equals nine point zero six!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Next two terms =  9.07,   9.06   (alternating +0.9, -0.01 rule).",
                        "say": "So the two missing blanks are nine point zero seven and nine point zero six!"
                    }
                ],
                "diag": {"type": "q10_alternating_jump_3d", "fullToSide": False}
            },
            # Q11 (Slide 53)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q11 (P. 79) ★ PYQ",
                "title": "Question 11: How Many Millimetres Make 1 Kilometre?",
                "q": "How many millimetres make 1 kilometre? (p. 79).",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Convert 1 kilometre (km) -> metres (m) -> centimetres (cm) -> millimetres (mm).",
                        "say": "Let us climb down the entire metric length ladder one clean step at a time from kilometre to millimetre!"
                    },
                    {
                        "tag": "STEP 1 KM->M",
                        "type": "formula",
                        "txt": "1 kilometre (km) = 1,000 metres (m)   ('kilo' = 1000).",
                        "say": "Step one: kilo means one thousand, so one kilometre equals one thousand metres."
                    },
                    {
                        "tag": "STEP 2 M->MM",
                        "type": "formula",
                        "txt": "1 metre = 100 cm,   1 cm = 10 mm  =>  1 m = 100 × 10 = 1,000 mm.",
                        "say": "Step two: since one metre has one hundred centimetres and each centimetre has ten millimetres, one metre equals one thousand millimetres."
                    },
                    {
                        "tag": "MULTIPLY",
                        "type": "step",
                        "txt": "1 km = 1,000 × (1 m) = 1,000 × 1,000 mm   (count zeros: 3 + 3 = 6 zeros!).",
                        "say": "Multiply one thousand metres by one thousand millimetres per metre: three zeros plus three zeros gives six zeros!"
                    },
                    {
                        "tag": "INDIAN SYS",
                        "type": "step",
                        "txt": "1,000 × 1,000 = 10,00,000 mm  (Ten Lakh mm / 1 Million mm).",
                        "say": "In the Indian numbering system that is ten lakh millimetres, or one million millimetres!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "10,00,000 millimetres (10⁶ mm) make 1 kilometre.",
                        "say": "Write clearly in your exam: ten lakh millimetres make one kilometre!"
                    }
                ],
                "diag": {"type": "q11_km_to_mm_chain_3d", "fullToSide": False}
            },
            # Q12 (Slide 54)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q12 (P. 79) ★ PYQ",
                "title": "Question 12: Indian Railways Travel Insurance Total Fee",
                "q": "Travel insurance costs 45 paise per passenger. If 1 lakh opt in a day, find total fee.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Fee per passenger = 45 paise;   Passengers in a day = 1 lakh = 1,00,000.",
                        "say": "Write what is given cleanly: fee per e-ticket passenger is forty-five paise, and number of passengers in one day is one lakh — one followed by five zeros."
                    },
                    {
                        "tag": "CONVERT ₹",
                        "type": "formula",
                        "txt": "1 paisa = ₹1/100 = ₹0.01  =>  45 paise = 45/100 = ₹0.45 per passenger.",
                        "say": "Convert forty-five paise into rupees first: forty-five over one hundred equals zero point four five rupees per passenger."
                    },
                    {
                        "tag": "TOTAL SETUP",
                        "type": "step",
                        "txt": "Total Fee = (Number of passengers) × (Fee per passenger) = 1,00,000 × 45/100 ₹.",
                        "say": "Multiply total passengers by the fee per passenger: one lakh times forty-five over one hundred rupees."
                    },
                    {
                        "tag": "SIMPLIFY",
                        "type": "step",
                        "txt": "Cancel 2 zeros (1,00,000 ÷ 100 = 1,000)  =>  1,000 × 45.",
                        "say": "Cancel two zeros cleanly from one lakh divided by one hundred, leaving one thousand times forty-five rupees."
                    },
                    {
                        "tag": "CHECK SHIFT",
                        "type": "step",
                        "txt": "Decimal shift check: ₹0.45 × 1,00,000 moves '.' 5 places right -> ₹45,000.",
                        "say": "Or shift the decimal point five steps right from zero point four five — two steps give forty-five, three more zeros give forty-five thousand!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Total insurance fee paid in 1 day = ₹45,000.",
                        "say": "Final exam sentence: the total insurance fee paid by one lakh passengers is forty-five thousand rupees!"
                    }
                ],
                "diag": {"type": "q12_railway_ticket_3d", "fullToSide": False}
            },
            # Q13 (Slide 55)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q13 (PP. 79-80) ★ PYQ",
                "title": "Question 13: Which Is Greater? Compare All 3 Pairs (a)-(c)",
                "q": "Which is greater: (a) 10/1000 or 1/10; (b) 1/100 or 90/1000; (c) 1/1000 or 90/100?",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Convert BOTH numbers to thousandths (/1000) or 3-place decimals to compare fairly!",
                        "say": "Always compare using a common denominator of one thousand — or three-place decimals — so place values match directly!"
                    },
                    {
                        "tag": "PART (a)",
                        "type": "step",
                        "txt": "(a) 10/1000 = 0.010   vs   1/10 = 100/1000 = 0.100  =>  1/10 is GREATER!",
                        "say": "Part a: ten thousandths is zero point zero one zero, whereas one-tenth equals one hundred thousandths — zero point one zero zero! So one-tenth is greater."
                    },
                    {
                        "tag": "CHECK (a)",
                        "type": "step",
                        "txt": "Since 10/1000 reduces to 1/100, and 1/10 = 10/100 -> 1/10 is 10× larger!",
                        "say": "Notice one-tenth is actually ten times larger than ten-thousandths!"
                    },
                    {
                        "tag": "PART (b)",
                        "type": "step",
                        "txt": "(b) One-hundredth = 1/100 = 10/1000 (0.010)  vs  90/1000 (0.090).",
                        "say": "Part b: one-hundredth equals ten-thousandths, compared against ninety-thousandths."
                    },
                    {
                        "tag": "ANS (b)",
                        "type": "step",
                        "txt": "Since 90/1000 > 10/1000  =>  90 thousandths is GREATER (= 9× bigger)!",
                        "say": "Ninety thousandths beats ten thousandths cleanly!"
                    },
                    {
                        "tag": "PART (c)",
                        "type": "ans",
                        "txt": "(c) 1/1000 (0.001) vs 90/100 = 900/1000 (0.900)  =>  90 hundredths is GREATER!",
                        "say": "And part c: ninety hundredths equals nine hundred thousandths, zero point nine zero zero — nine hundred times bigger than one-thousandth!"
                    }
                ],
                "diag": {"type": "q13_greater_place_cubes_3d", "fullToSide": False}
            },
            # Q14 (Slide 56)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q14 (P. 80) ★ PYQ",
                "title": "Question 14: Regroup Place Values Into Decimal Form (a)-(d)",
                "q": "Write decimal forms: (a) 87 ones, 5 tenths, 60 hundredths; (b)-(d) (p. 80).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Multiply each count by its place value (10, 1, 0.1, 0.01) & carry every 10 left!",
                        "say": "When a place holds ten or more, write its exact decimal sum and regroup carries cleanly to the left!"
                    },
                    {
                        "tag": "EX (a)",
                        "type": "step",
                        "txt": "(a) Example: 87(1) + 5(0.1) + 60(0.01) = 87 + 0.5 + 0.60 = 88.10.",
                        "say": "Check the solved textbook example a: eighty-seven plus zero point five plus sixty hundredths equals zero point six zero, summing to eighty-eight point one zero!"
                    },
                    {
                        "tag": "PART (b)",
                        "type": "step",
                        "txt": "(b) 12 tens + 12 tenths = (12 × 10) + (12 × 0.1) = 120 + 1.2 = 121.2!",
                        "say": "Part b: twelve tens equals one hundred twenty, and twelve tenths equals one point two! One hundred twenty plus one point two equals one hundred twenty-one point two!"
                    },
                    {
                        "tag": "PART (c)",
                        "type": "step",
                        "txt": "(c) 10 tens + 10 ones + 10 tenths + 10 hundredths = 100 + 10 + 1 + 0.1 = 111.1!",
                        "say": "Part c: ten tens is one hundred, ten ones is ten, ten tenths is one, and ten hundredths is zero point one — adding all four makes one hundred eleven point one!"
                    },
                    {
                        "tag": "PART (d) 1",
                        "type": "step",
                        "txt": "(d) 25 tens (250) + 25 ones (25) + 25 tenths (2.5) + 25 hundredths (0.25).",
                        "say": "Part d expands smoothly: two hundred fifty, plus twenty-five, plus two point five, plus zero point two five!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "(d) 250 + 25 + 2.5 + 0.25 = 277.75   |   All: 88.10, 121.2, 111.1, 277.75.",
                        "say": "Two hundred fifty plus twenty-five is two hundred seventy-five, plus two point seven five equals two hundred seventy-seven point seven five!"
                    }
                ],
                "diag": {"type": "q14_regroup_abacus_3d", "fullToSide": False}
            },
            # Q15 (Slide 57)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q15 (P. 80) ★ OLYMPIAD",
                "title": "Question 15: 8-Box Digit Puzzle (Digits 0-9 Used Once, Sum ~ 10.5)",
                "q": "Using digits 0-9 not more than once in the 8 boxes, make _.___ + _.___ closest to 10.5.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Layout: 4 yellow boxes (_ . _ _ _) + 4 yellow boxes (_ . _ _ _) ≈ 10.500 (no repeats!).",
                        "say": "Examine page eighty's yellow puzzle boxes! There are eight input boxes: two numbers in units-plus-thousandths form using eight unique digits from zero to nine."
                    },
                    {
                        "tag": "STRATEGY",
                        "type": "formula",
                        "txt": "Make Units sum to 9 or 10 (with tenth carry); balance fractional digits near .500!",
                        "say": "Plan strategically: pair whole units to add up to nine with a carry from tenths — making ten — and tune tenths, hundredths, and thousandths right around point five zero zero!"
                    },
                    {
                        "tag": "BOOK SOL",
                        "type": "step",
                        "txt": "Book solution boxes:  9.476 + 1.025  ->  digits used: {9,4,7,6,1,0,2,5} (all 8 unique!).",
                        "say": "Check the official textbook solution's eight box digits: nine, four, seven, six, and one, zero, two, five — every single digit is distinct!"
                    },
                    {
                        "tag": "ADD CHECK",
                        "type": "step",
                        "txt": "9.476 + 1.025 = 10.501   (Gap from 10.500 = just 0.001!).",
                        "say": "Add them down by down: six plus five is eleven thousandths, seven plus two plus carried one is ten hundredths, four plus zero plus one is five tenths, nine plus one is ten — ten point five zero one!"
                    },
                    {
                        "tag": "EXACT BONUS",
                        "type": "step",
                        "txt": "Exact 10.500 check:  8.469 + 2.031 = 10.500  (uses {8,4,6,9,2,0,3,1} — zero repeats!).",
                        "say": "Wait — look at this even sharper bonus check using eight distinct digits: eight point four six nine plus two point zero three one hits ten point five zero zero EXACTLY!"
                    },
                    {
                        "tag": "FINAL ANS",
                        "type": "ans",
                        "txt": "Official Answer: 9.476 + 1.025 = 10.501  (Bonus Exact: 8.469 + 2.031 = 10.500!).",
                        "say": "Write either unique solution cleanly with all eight digits distinct for full puzzle mastery!"
                    }
                ],
                "diag": {"type": "q15_eight_box_puzzle_3d", "fullToSide": False}
            },
            # Q16 (Slide 58)
            {
                "mode": "EXERCISE",
                "badge": "FINAL EX • Q16 + SUMMARY ★ PYQ",
                "title": "Question 16: Equivalent Fractions -> Decimals & Chapter 3 Recap",
                "q": "Convert (a) 1/2, (b) 3/2, (c) 1/4, (d) 3/4, (e) 1/5, (f) 4/5 into decimals (p. 80).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Multiply numerator & denominator to make denominator 10, 100, or 1000!",
                        "say": "Golden shortcut formula: turn fractions into decimals by scaling the denominator to ten or one hundred!"
                    },
                    {
                        "tag": "HALVES (a-b)",
                        "type": "step",
                        "txt": "(a) 1/2 = (1×5)/(2×5) = 5/10 = 0.5;   (b) 3/2 = (3×5)/(2×5) = 15/10 = 1.5.",
                        "say": "Scale halves by five: one-half becomes five-tenths, zero point five; and three-halves becomes fifteen-tenths, one point five."
                    },
                    {
                        "tag": "QUARTERS (c)",
                        "type": "step",
                        "txt": "(c) 1/4 = (1×25)/(4×25) = 25/100 = 0.25   (remember 4 × 25 = 100!).",
                        "say": "Scale quarters by twenty-five because four times twenty-five equals one hundred: one-quarter equals twenty-five hundredths, zero point two five."
                    },
                    {
                        "tag": "QUARTERS (d)",
                        "type": "step",
                        "txt": "(d) 3/4 = (3×25)/(4×25) = 75/100 = 0.75.",
                        "say": "Three-quarters equals three times twenty-five over one hundred: seventy-five hundredths, zero point seven five."
                    },
                    {
                        "tag": "FIFTHS (e-f)",
                        "type": "step",
                        "txt": "(e) 1/5 = (1×2)/(5×2) = 2/10 = 0.2;   (f) 4/5 = (4×2)/(5×2) = 8/10 = 0.8.",
                        "say": "Scale fifths by two: one-fifth equals two-tenths, zero point two; and four-fifths equals eight-tenths, zero point eight."
                    },
                    {
                        "tag": "CH 3 SUMMARY",
                        "type": "ans",
                        "txt": "1=10×(1/10), 1/10=10×(1/100), 1/100=10×(1/1000) | Align '.' in all ops!",
                        "say": "And remember Chapter Three's big takeaway: every decimal column steps by ten, aligning decimal points conquers every operation, and you are 100 percent exam ready!"
                    }
                ],
                "diag": {"type": "q16_fraction_decimal_wheels_3d", "fullToSide": False}
            }
        ]
    }
]
