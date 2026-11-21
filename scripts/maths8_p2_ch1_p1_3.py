"""Slide definitions for Class 8 Maths (Part-II) Chapter 1: Fractions in Disguise — Parts 1 to 3."""

PART1_LABEL = "CLASS 8 MATHS (PART-II) • CH 1 (PART 1): FRACTIONS AS PERCENTAGES"
PART1_SLIDES = [
    {
        "mode": "CONCEPT", "badge": "1.1 CONCEPT",
        "title": "1.1 Fractions as Percentages — Meaning of Per Cent (%)",
        "q": "What does the symbol '%' mean, and how are percentages related to fractions?",
        "diag": {
            "type": "grid_10x10_3d",
            "title": "Per Centum = Out of 100 (25% = 25/100 = 1/4)",
            "pct": 25,
            "col": "#10b981",
            "topCol": "#6ee7b7",
            "sideCol": "#047857",
            "note": "25% = 25 out of 100 squares = 1/4 of the whole",
        },
        "rows": [
            {
                "tag": "IDEA", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "The symbol '%' is read as per cent, from Latin 'per centum' meaning 'by the hundred' or 'out of 100'.",
                "speech": "Section 1.1: Fractions as Percentages. The symbol percent comes from the Latin phrase per centum, meaning out of 100.",
            },
            {
                "tag": "WHY IT WORKS", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Any quantity can be scaled to a standard 100-part grid so we compare different totals on the same scale.",
                "speech": "Why does it work? Scaling any quantity to a standard 100-part grid lets us compare different totals fairly on one common scale.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "z% = z / 100.   And z% of a quantity s = (z / 100) × s.",
                "speech": "Here is the key formula: z percent equals z by 100, and z percent of s equals z by 100 multiplied by s.",
            },
            {
                "tag": "EXAMPLE", "tagCol": "#34d399", "col": "#4ade80",
                "text": "25% = 25/100 = 1/4;   20% = 20/100 = 1/5;   50% of s = (50/100) × s = (1/2)s.",
                "speech": "For example, 25 percent is 25 by 100 or 1 fourth; 20 percent is 1 fifth; and 50 percent of s is half of s.",
            },
            {
                "tag": "EXAM TIP", "tagCol": "#f59e0b", "col": "#fcd34d",
                "text": "Always remember: '%' literally replaces '÷ 100'. Drop '%' by dividing by 100; add '%' by multiplying by 100.",
                "speech": "Exam tip: The percent sign literally means divide by 100. Drop percent by dividing by 100, and add percent by multiplying by 100.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "EXAMPLE 1 (p.1-2)",
        "title": "Example 1: Surya's Deep Orange Sunset Paint (3/4 Red + Yellow)",
        "q": "Surya mixes red and yellow paint. Red paint makes up 3/4 of the mixture. What percentage is red? What percentage is yellow?",
        "diag": {
            "type": "paint_beaker",
            "title": "3/4 Red = 75% Red, 1/4 Yellow = 25%",
            "pct": 75,
            "note": "3/4 = 6/8 = 30/40 = 75/100 = 75% Red | 25% Yellow",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Fraction of red paint in the mixture = 3/4 (i.e., 3 out of every 4 equal parts).",
                "speech": "Example 1 on page 1: Given that red paint makes up 3 fourths of Surya's deep orange mixture.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "(i) Percentage of red paint, and (ii) Percentage of yellow paint in the mixture.",
                "speech": "We need to find the percentage of red paint and the percentage of yellow paint.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Percentage = (Fraction × 100)%  OR  convert denominator to 100 via equivalent fraction.",
                "speech": "Formula: Multiply the fraction by 100 percent, or convert the denominator to 100 using an equivalent fraction.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Method 1 (Equivalent fraction): 3/4 = (3 × 25)/(4 × 25) = 75/100 = 75% red.",
                "speech": "Step 1 by Method 1: Multiply numerator and denominator of 3 by 4 by 25 to get 75 by 100, which is 75 percent red.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Method 2 (Proportion): 3/4 = x/100 ⇒ x = (3/4) × 100 = 3 × 25 = 75% red.",
                "speech": "Step 2 by Method 2: Set 3 by 4 equal to x by 100, so x equals 3 by 4 times 100, giving 75 percent.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Yellow paint % = Total (100%) − Red (75%) = 25% (or 1/4 × 100% = 25%).",
                "speech": "Step 3: Yellow paint is the remaining part, so 100 percent minus 75 percent equals 25 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Therefore, 75% of the paint mixture is red and 25% is yellow.",
                "speech": "Final answer: 75 percent of the paint mixture is red and 25 percent is yellow.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "EXAMPLE 2 (p.2-3)",
        "title": "Example 2: Surya's Prize Money Savings (2/5 as Percentage)",
        "q": "Surya wants to save 2/5 of his prize money to purchase a new canvas. Express 2/5 as a percentage using Methods 1, 2 & 3.",
        "diag": {
            "type": "coins_stack_3d",
            "title": "Prize Money Savings: 2/5 = 40% Saved",
            "stacks": [
                {"lbl": "1/5 Part", "val": 20, "valLbl": "20%", "col": "#38bdf8", "top": "#bae6fd"},
                {"lbl": "2/5 Saved", "val": 40, "valLbl": "40%", "col": "#10b981", "top": "#6ee7b7"},
                {"lbl": "5/5 Total", "val": 100, "valLbl": "100%", "col": "#f59e0b", "top": "#fde68a"},
            ],
            "note": "5 equal parts = 100% ⇒ 1 part = 20%, 2 parts = 40%",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Fraction of prize money Surya wants to save = 2/5.",
                "speech": "Example 2 on page 2: Surya wants to save 2 fifths of his prize money for a new canvas.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Express the fraction 2/5 as a percentage using three textbook methods.",
                "speech": "We need to express 2 fifths as a percentage using all three textbook methods.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Method 1 (Denominator 100): 2/5 = (2 × 20)/(5 × 20) = 40/100 = 40%.",
                "speech": "Step 1, Method 1: Multiply numerator and denominator by 20 to get 40 by 100, which is 40 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Method 2 (Multiply by 100): 2/5 = x/100 ⇒ x = (2/5) × 100 = 2 × 20 = 40%.",
                "speech": "Step 2, Method 2: Multiply the fraction 2 fifths directly by 100. 100 divided by 5 is 20, and 2 times 20 is 40 percent.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Method 3 (Bar Model, p.3): 5 equal parts = 100% ⇒ 1 part = 20% ⇒ 2 parts = 2 × 20% = 40%.",
                "speech": "Step 3, Method 3: Divide a 100 percent bar into 5 equal parts of 20 percent each; 2 parts give 40 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Surya wants to save 40% of his prize money.",
                "speech": "Therefore, Surya wants to save 40 percent of his prize money.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "EXAMPLE 3 (p.3)",
        "title": "Example 3: Express 24% as a Fraction (and General Rule z%)",
        "q": "Given a percentage, can you express it as a fraction? For example, express 24% as a fraction.",
        "diag": {
            "type": "brick_wall_3d",
            "title": "24% = 24/100 = 6/25 (6 out of 25 Bricks)",
            "cols": 5,
            "rows": 5,
            "fill": 6,
            "valLbl": "6/25 = 24%",
            "col": "#38bdf8",
            "note": "General Rule: z% = z / 100 (or any equivalent fraction)",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Given percentage = 24%.",
                "speech": "Example 3 on page 3: We are given 24 percent.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Express 24% as a fraction in simplest form (and state the general rule for z%).",
                "speech": "We have to express 24 percent as a fraction in simplest form and state the general rule.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Any percentage z% = z / 100 (since '%' means 'out of 100').",
                "speech": "Formula: Any percentage z percent equals z by 100, because percent means out of 100.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Write 24% with denominator 100: 24% = 24 / 100.",
                "speech": "Step 1: Write 24 percent with denominator 100, which is 24 by 100.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Simplify using HCF(24, 100) = 4: (24 ÷ 4) / (100 ÷ 4) = 6 / 25 (also = 12/50 = 48/200).",
                "speech": "Step 2: Divide numerator and denominator by their HCF 4 to get the simplest form, 6 by 25.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "24% = 24/100 = 6/25. In general, z% = z/100 or any equivalent fraction.",
                "speech": "Answer: 24 percent equals 6 by 25, and in general z percent equals z by 100.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 1 • Q1(i-iii)",
        "title": "Figure it Out (p. 3) Q1 (i)–(iii): Express Fractions as Percentages",
        "q": "1. Express the following fractions as percentages: (i) 3/5   (ii) 7/14   (iii) 9/20",
        "diag": {
            "type": "scoreboard_3d",
            "title": "Q1 (i)–(iii) Fractions Converted to %",
            "items": [
                {"lbl": "(i) 3/5", "pct": 60, "sub": "60/100 = 60%", "col": "#38bdf8"},
                {"lbl": "(ii) 7/14", "pct": 50, "sub": "1/2 = 50%", "col": "#10b981"},
                {"lbl": "(iii) 9/20", "pct": 45, "sub": "45/100 = 45%", "col": "#f59e0b"},
            ],
            "note": "Make denominator 100 or multiply fraction by 100%",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Three fractions to convert into percentages: (i) 3/5,   (ii) 7/14,   (iii) 9/20.",
                "speech": "Figure it Out, page 3, Question 1 parts 1 to 3: Convert 3 fifths, 7 fourteenths, and 9 twentieths into percentages.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Fraction as % = (Fraction × 100)%  OR  make denominator = 100.",
                "speech": "Formula: Multiply the fraction by 100 percent, or make its denominator 100.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) 3/5 = (3 × 20)/(5 × 20) = 60/100 = 60%.   (Check: 3/5 × 100% = 3 × 20% = 60%).",
                "speech": "Step 1, part 1: 3 fifths equals 3 times 20 over 5 times 20, which is 60 by 100, or 60 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(ii) 7/14 = (7 ÷ 7)/(14 ÷ 7) = 1/2 = (1/2) × 100% = 50%.",
                "speech": "Step 2, part 2: 7 by 14 simplifies to 1 half, and half of 100 percent is 50 percent.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iii) 9/20 = (9 × 5)/(20 × 5) = 45/100 = 45%.   (Check: 9/20 × 100% = 9 × 5% = 45%).",
                "speech": "Step 3, part 3: Multiply top and bottom of 9 by 20 by 5 to get 45 by 100, which equals 45 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) 3/5 = 60%,   (ii) 7/14 = 50%,   (iii) 9/20 = 45%.",
                "speech": "Final answers: 60 percent, 50 percent, and 45 percent.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 1 • Q1(iv-vi)",
        "title": "Figure it Out (p. 3) Q1 (iv)–(vi): Express Fractions as Percentages",
        "q": "1. Express the following fractions as percentages: (iv) 72/150   (v) 1/3   (vi) 5/11",
        "diag": {
            "type": "pyramid_blocks_3d",
            "title": "Exact & Non-Terminating Percentages",
            "steps": [
                {"lbl": "(v) 1/3 = 33 1/3% ≈ 33.33%", "w": 170, "col": "#a855f7"},
                {"lbl": "(vi) 5/11 = 45 5/11% ≈ 45.45%", "w": 220, "col": "#fbbf24"},
                {"lbl": "(iv) 72/150 = 24/50 = 48%", "w": 260, "col": "#38bdf8"},
            ],
            "note": "Write exact mixed fractions for recurring decimals!",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Three fractions to convert into percentages: (iv) 72/150,   (v) 1/3,   (vi) 5/11.",
                "speech": "Question 1 parts 4 to 6: Convert 72 by 150, 1 third, and 5 elevenths into percentages.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Percentage = (Numerator / Denominator) × 100%.",
                "speech": "Formula: Multiply each fraction by 100 percent.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iv) 72/150 = (72 ÷ 3)/(150 ÷ 3) = 24/50 = (24 × 2)/(50 × 2) = 48/100 = 48%.",
                "speech": "Step 1, part 4: Divide 72 and 150 by 3 to get 24 by 50, then double both to get 48 by 100, which is 48 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(v) 1/3 = (1/3) × 100% = (100/3)% = 33 1/3% ≈ 33.33% (since 100 = 3×33 + 1).",
                "speech": "Step 2, part 5: 1 third times 100 equals 100 by 3 percent, which is 33 and 1 third percent, or about 33.33 percent.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(vi) 5/11 = (5/11) × 100% = (500/11)% = 45 5/11% ≈ 45.45% (since 500 = 11×45 + 5).",
                "speech": "Step 3, part 6: 5 elevenths times 100 equals 500 by 11 percent, which is 45 and 5 elevenths percent, or about 45.45 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(iv) 48%,   (v) 33 1/3% (≈ 33.33%),   (vi) 45 5/11% (≈ 45.45%).",
                "speech": "Final answers: 48 percent, 33 and 1 third percent, and 45 and 5 elevenths percent.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 1 • Q2",
        "title": "Figure it Out (p. 3) Q2: Nandini's White Marbles",
        "q": "2. Nandini has 25 marbles, of which 15 are white. What percentage of her marbles are white? (i) 10% (ii) 15% (iii) 25% (iv) 60% (v) 40% (vi) None of these",
        "diag": {
            "type": "marbles_jar",
            "title": "15 White out of 25 Total Marbles = 60%",
            "total": 25,
            "white": 15,
            "note": "15/25 = 3/5 = (15×4)/(25×4) = 60/100 = 60%",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Total number of marbles = 25.   Number of white marbles = 15.",
                "speech": "Question 2: Given that Nandini has 25 marbles in total, of which 15 are white.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "The percentage of white marbles (and choose the correct MCQ option).",
                "speech": "We need to find the percentage of white marbles and pick the correct option.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Percentage of white marbles = (White marbles / Total marbles) × 100%.",
                "speech": "Formula: Percentage of white marbles equals white marbles divided by total marbles, times 100 percent.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Fraction of white marbles = 15 / 25 = 3 / 5 (dividing numerator and denominator by 5).",
                "speech": "Step 1: The fraction of white marbles is 15 by 25, which simplifies to 3 by 5.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Percentage = (15 / 25) × 100% = 15 × 4% = 60%  (or 15/25 = 60/100 = 60%).",
                "speech": "Step 2: Multiply 15 by 25 by 100 percent. Since 100 divided by 25 is 4, 15 times 4 equals 60 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "60% of Nandini's marbles are white. Correct option: (iv) 60%.",
                "speech": "Final answer: 60 percent of Nandini's marbles are white, so option 4 is correct.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 1 • Q3",
        "title": "Figure it Out (p. 4) Q3: Students Walking to School",
        "q": "3. In a school, 15 of the 80 students come to school by walking. What percentage of the students come by walking?",
        "diag": {
            "type": "school_walk_grid",
            "title": "15 Walkers out of 80 Students = 18.75%",
            "total": 80,
            "walk": 15,
            "note": "15/80 = 3/16 = 300/16% = 75/4% = 18.75%",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Total number of students in the school = 80.   Students coming by walking = 15.",
                "speech": "Question 3 on page 4: Out of 80 total students in a school, 15 students come by walking.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Percentage of students who come to school by walking.",
                "speech": "We need to find the percentage of students who walk to school.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Walking % = (Number of walking students / Total students) × 100%.",
                "speech": "Formula: Walking percentage equals walking students divided by total students, multiplied by 100 percent.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Fraction of walking students = 15 / 80 = (15 ÷ 5) / (80 ÷ 5) = 3 / 16.",
                "speech": "Step 1: Write the fraction 15 by 80 and simplify by dividing top and bottom by 5 to get 3 by 16.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Percentage = (3 / 16) × 100% = (300 / 16)% = (75 / 4)% = 18 3/4% = 18.75%.",
                "speech": "Step 2: Multiply 3 by 16 by 100 percent to get 300 by 16, or 75 by 4, which equals 18.75 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Therefore, 18.75% (or 18 3/4%) of the students come to school by walking.",
                "speech": "Final answer: 18.75 percent of the students come to school by walking.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 1 • Q4",
        "title": "Figure it Out (p. 4) Q4: Long-Distance Race Positions",
        "q": "4. Match (among 55%, 20%, 38%, 72%, 84%, 93%) what percentage of the race each friend A, B, C, D has completed.",
        "diag": {
            "type": "race_track",
            "title": "Positions A, B, C, D on Start → Finish Track",
            "pts": [("A", 0.38, "38%"), ("B", 0.55, "55%"), ("C", 0.72, "72%"), ("D", 0.93, "93%")],
            "note": "Use 50% (halfway) and 100% (Finish) as visual anchors",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Four friends A, B, C, D on a Start (0%) to Finish (100%) track; choices: 20%, 38%, 55%, 72%, 84%, 93%.",
                "speech": "Question 4: Four friends A, B, C, D are shown on a track from 0 to 100 percent, with six percentage choices.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Match each friend A, B, C, and D to the correct percentage of the race completed.",
                "speech": "We need to match each runner to the percentage of the race completed.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Friend A is past 1/3 (33%) but clearly before halfway (50%), so A ≈ 38% (too far for 20%).",
                "speech": "Step 1: Runner A is past one third but before the halfway 50 percent mark, so A matches 38 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Friend B is just past the halfway mark (50%), so B ≈ 55%.",
                "speech": "Step 2: Runner B is just past halfway at 50 percent, so B matches 55 percent.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Friend C is just under 3/4 (75%), so C ≈ 72%; Friend D is right near Finish (100%), so D ≈ 93%.",
                "speech": "Step 3: Runner C is just under three quarters at 72 percent, and Runner D is almost at the finish line at 93 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "A → 38%,   B → 55%,   C → 72%,   D → 93% (20% and 84% are unused distractors).",
                "speech": "Final answer: A is 38 percent, B is 55 percent, C is 72 percent, and D is 93 percent.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 1 • Q5",
        "title": "Figure it Out (p. 4) Q5: Compare Pairs Without Calculations",
        "q": "5. Write '>', '<', '=' without calculations: (i) 50% __ 5%  (ii) 5/10 __ 50%  (iii) 3/11 __ 61%  (iv) 30% __ 1/3",
        "diag": {
            "type": "scale_lever_3d",
            "title": "Mental Benchmarks: 1/2 = 50%, 1/3 ≈ 33.3%",
            "tilt": -0.1,
            "lLbl": "30% = 3/10",
            "rLbl": "1/3 = 3/9 (Heavier!)",
            "note": "(i) >   (ii) =   (iii) <   (iv) <",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Four pairs to compare mentally: (i) 50% __ 5%, (ii) 5/10 __ 50%, (iii) 3/11 __ 61%, (iv) 30% __ 1/3.",
                "speech": "Question 5 on page 4: Compare these four pairs using greater than, less than, or equal without full calculations.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) 50% > 5%: Comparing 50 parts out of 100 vs 5 parts out of 100, clearly 50 > 5.",
                "speech": "Step 1, part 1: 50 parts out of 100 is greater than 5 parts out of 100, so 50 percent is greater than 5 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(ii) 5/10 = 50%: Simplifying 5/10 = 1/2 = 50/100 = 50%, so both are equal.",
                "speech": "Step 2, part 2: 5 by 10 simplifies to 1 half, which equals 50 by 100 or 50 percent.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iii) 3/11 < 61%: Half of 11 is 5.5, so 3/11 < 1/2 (50%), whereas 61% > 50%.",
                "speech": "Step 3, part 3: 3 by 11 is less than half, while 61 percent is more than half, so 3 by 11 is less than 61 percent.",
            },
            {
                "tag": "STEP 4", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iv) 30% < 1/3: 30% = 30/100 = 3/10, while 1/3 = 3/9; since 3/10 < 3/9 (or 30% < 33.3%), 30% < 1/3.",
                "speech": "Step 4, part 4: 30 percent is 3 by 10, which is smaller than 1 third or 3 by 9, so 30 percent is less than 1 third.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) 50% > 5%,   (ii) 5/10 = 50%,   (iii) 3/11 < 61%,   (iv) 30% < 1/3.",
                "speech": "Final answers: greater than, equal to, less than, and less than.",
            },
        ],
    },
    {
        "mode": "CONCEPT", "badge": "1.1 WHY 100?",
        "title": "Why Use Percentages (Per 100) Instead of Fractions?",
        "q": "Biscuit Factory: Variety 1 has 9/34 sugar; Variety 2 has 13/45 sugar. Why choose 100 as the common denominator?",
        "diag": {
            "type": "biscuit_cubes",
            "title": "9/34 = 26.47% vs 13/45 = 28.88% Sugar",
            "v1": 26.47,
            "v2": 28.88,
            "note": "Per 100 hits the sweet spot: base-10 decimals + clear detail",
        },
        "rows": [
            {
                "tag": "IDEA", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Comparing raw fractions like 9/34 and 13/45 is hard; converting both to 'per 100' makes comparison instant.",
                "speech": "Why use percentages instead of fractions? Comparing 9 by 34 and 13 by 45 directly is hard, but converting to per 100 makes it instant.",
            },
            {
                "tag": "WHY IT WORKS", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Our number system is base-10, so 100 (= 10²) links directly to decimals: 31% = 31/100 = 0.31.",
                "speech": "Why 100 works: Our number system is base 10, so 100 connects directly to two-place decimals like 31 percent equals 0.31.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Sugar % = (Sugar / Total) × 100:  9/34 × 100 = 26.47%  vs  13/45 × 100 = 28.88%.",
                "speech": "By formula, 9 by 34 times 100 is 26.47 percent, while 13 by 45 times 100 is 28.88 percent.",
            },
            {
                "tag": "EXAMPLE", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Per 10 (decem) gives 2.6 vs 2.9 (too coarse); per 1000 (mille) gives 265 vs 289 (bulky); 100 is the sweet spot!",
                "speech": "Per 10 is too coarse and per 1000 is bulky; 100 hits the sweet spot of being round, detailed, and easy to picture.",
            },
            {
                "tag": "EXAM TIP", "tagCol": "#f59e0b", "col": "#fcd34d",
                "text": "When asked to compare two unlike fractions in word problems, convert both to percentages to decide faster.",
                "speech": "Exam tip: Whenever a word problem asks you to compare two awkward fractions, convert both to percentages first!",
            },
        ],
    },
    {
        "mode": "CONCEPT", "badge": "HISTORY & FACTS",
        "title": "History of 'Per Cent' & Percentages Around Us (p. 5)",
        "q": "Where did percentages originate in history, and where do we see them in science & daily life?",
        "diag": {
            "type": "world_pct",
            "title": "Percentages Around Us (Page 5)",
            "facts": [
                ("Human Body Water", "60%"),
                ("Ice Cream Air", "30-50%"),
                ("FIFA 2022 Viewers", "45%"),
                ("Sun Mass in Solar Sys", "99.86%"),
                ("Degraded Agri Land", "52%"),
            ],
            "note": "Kautilya (4th c. BCE) • Romans • 15th c. Italy ('p cento')",
        },
        "rows": [
            {
                "tag": "IDEA", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Percentages evolved over 2,000+ years from ancient tax and interest tables into a universal global language.",
                "speech": "History on page 5: Percentages evolved over two thousand years from ancient tax and interest rates into a universal language.",
            },
            {
                "tag": "WHY IT WORKS", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "In 4th c. BCE India, Kautilya's Arthaśhāstra fixed monthly interest per 100 panas: 1.25 (just), 5 (trade), 10 (forest), 20 (sea).",
                "speech": "In 4th century BCE India, Kautilya's Arthashastra stated monthly interest per 100 panas: 1.25 for just loans, 5 for trade, 10 for forests, and 20 for sea voyages.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Romans taxed 1/20 (5%) & 1/100 (1%); 15th-century Italy wrote 'p cento' (e.g., 'xx p cento' = 20%), which became '%'.",
                "speech": "Romans used 1 by 20 and 1 by 100 taxes, and 15th century Italy wrote p cento, which eventually evolved into our percent symbol.",
            },
            {
                "tag": "EXAMPLE", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Science & World (p.5): Human body = 60% water | Sun = 99.86% of Solar System mass | Degraded agri land = 52%.",
                "speech": "Around us today: 60 percent of our body is water, 99.86 percent of the Solar System's mass is in the Sun, and 52 percent of farmland is degraded.",
            },
            {
                "tag": "EXAM TIP", "tagCol": "#f59e0b", "col": "#fcd34d",
                "text": "Daily life uses: 30–50% of ice cream volume is air, 45% of the world watched FIFA 2022, and >80% of teens are inactive.",
                "speech": "Notice also: 30 to 50 percent of ice cream is air, and 45 percent of the world watched the 2022 FIFA World Cup.",
            },
        ],
    },
]

PART2_LABEL = "CLASS 8 MATHS (PART-II) • CH 1 (PART 2): PERCENTAGE OF A QUANTITY & FDP TRIO"
PART2_SLIDES = [
    {
        "mode": "EXAMPLE", "badge": "1.2 • EX 1 (p.6)",
        "title": "1.2 Example 1: Madhu vs Madhav's Biscuits (Different Wholes!)",
        "q": "Madhu's biscuits had 25% sugar and Madhav's had 35% sugar. If Madhu ate 120 g and Madhav ate 95 g, who consumed more sugar?",
        "diag": {
            "type": "biscuit_compare",
            "title": "25% of 120 g = 30 g  vs  35% of 95 g = 33.25 g",
            "aLbl": "Madhu (120 g × 25%)",
            "aVal": 30.0,
            "bLbl": "Madhav (95 g × 35%)",
            "bVal": 33.25,
            "note": "Never compare % alone when the wholes (120 g vs 95 g) differ!",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Madhu ate 120 g biscuits (25% sugar).   Madhav ate 95 g biscuits (35% sugar).",
                "speech": "Section 1.2, Example 1 on page 6: Madhu ate 120 grams of biscuits with 25 percent sugar, while Madhav ate 95 grams with 35 percent sugar.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Actual grams of sugar consumed by each, and who consumed more sugar.",
                "speech": "We must find the actual grams of sugar each ate and decide who consumed more.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Sugar consumed = (Sugar % / 100) × Total weight eaten.",
                "speech": "Formula: Sugar consumed equals sugar percentage divided by 100, multiplied by total biscuit weight.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Madhu's sugar = (25/100) × 120 g = (1/4) × 120 g = 30 g.",
                "speech": "Step 1: Madhu's sugar is 25 by 100 times 120 grams, which is one quarter of 120, giving 30 grams.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Madhav's sugar = (35/100) × 95 g = 3325 / 100 g = 33.25 g.",
                "speech": "Step 2: Madhav's sugar is 35 by 100 times 95 grams, which is 3325 divided by 100, giving 33.25 grams.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Since 33.25 g > 30 g, Madhav consumed more sugar (3.25 g more than Madhu).",
                "speech": "Final answer: Since 33.25 grams is greater than 30 grams, Madhav consumed more sugar.",
            },
        ],
    },
    {
        "mode": "CONCEPT", "badge": "1.2 MENTAL TABLE",
        "title": "Free-Hand Computations (p. 7): Mental Percentage Table",
        "q": "Calculate mentally (without pen & paper): 25%, 10%, 20%, 5% of 100, 200, 50, 80, 10, 35, 287 — plus 40% & 15%!",
        "diag": {
            "type": "battery_3d",
            "title": "Mental Shortcuts: 5 Cells = 100% (1 Cell = 20%)",
            "cells": 5,
            "fill": 1,
            "valLbl": "20% = 2×10% | 25% = ÷4",
            "col": "#10b981",
            "note": "Build 15% = 10% + 5%  |  40% = 2 × 20%  |  75% = 100% − 25%",
        },
        "rows": [
            {
                "tag": "IDEA", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Any percentage can be built mentally from friendly anchors: 50% (÷2), 25% (÷4), 10% (÷10), and 5% (half of 10%).",
                "speech": "Free-hand computations on page 7: Build any percentage mentally using friendly anchors like 50 percent, 25 percent, 10 percent, and 5 percent.",
            },
            {
                "tag": "WHY IT WORKS", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "10% simply shifts the decimal point 1 place left; 20% = 2 × 10%; 5% = 10% ÷ 2; 15% = 10% + 5%; 40% = 2 × 20%.",
                "speech": "10 percent shifts the decimal one place left; doubling gives 20 percent; halving gives 5 percent; and adding 10 and 5 gives 15 percent.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "25% = x ÷ 4  |  10% = x ÷ 10  |  20% = 2 × (x ÷ 10)  |  5% = (x ÷ 10) ÷ 2.",
                "speech": "In short: 25 percent is divide by 4, 10 percent is divide by 10, 20 percent is twice 10 percent, and 5 percent is half of 10 percent.",
            },
            {
                "tag": "EXAMPLE", "tagCol": "#34d399", "col": "#4ade80",
                "text": "For [100, 200, 50, 80, 10, 35, 287]: 25% → [25, 50, 12.5, 20, 2.5, 8.75, 71.75]; 10% → [10, 20, 5, 8, 1, 3.5, 28.7].",
                "speech": "For 100, 200, 50, 80, 10, 35, and 287: 25 percent gives 25, 50, 12.5, 20, 2.5, 8.75, and 71.75.",
            },
            {
                "tag": "EXAM TIP", "tagCol": "#f59e0b", "col": "#fcd34d",
                "text": "40% → [40, 80, 20, 32, 4, 14, 114.8] and 15% → [15, 30, 7.5, 12, 1.5, 5.25, 43.05]. Use 10% + 5% to check!",
                "speech": "Exam tip: Use 10 percent plus 5 percent to get 15 percent in seconds, and double 20 percent for 40 percent.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "1.2 • EX 2 & TABLE",
        "title": "The FDP Trio (p. 8) — Fractions, Decimals & Percentages",
        "q": "Example 2: Can we find 50% by multiplying by 0.5? Complete the FDP table for 50%, 100%, 25%, 75%, 10%, 1%, 5%, 43%.",
        "diag": {
            "type": "fdp_trio",
            "title": "FDP Trio Conversion Table (Page 8)",
            "note": "50%=1/2=0.5 | 25%=1/4=0.25 | 75%=3/4=0.75 | 10%=0.1 | 1%=0.01 | 5%=0.05 | 43%=0.43",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Percentages: 50%, 100%, 25%, 75%, 10%, 1%, 5%, and 43%.",
                "speech": "Example 2 and table on page 8: We are given eight percentages from 50 percent to 43 percent.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Verify 50% = × 0.5, and write every percentage in Fraction and Decimal form.",
                "speech": "We must verify whether multiplying by 0.5 gives 50 percent, and complete the fraction and decimal forms.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Percentage → Fraction: z% = z/100 (simplify).   Percentage → Decimal: divide z by 100.",
                "speech": "Formula: Write z percent as z by 100 for the fraction, and divide z by 100 for the decimal.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Yes! 50% = 50/100 = 1/2 = 0.5 (e.g., 0.5 × 24 = 12). Similarly, 10% = 10/100 = 0.1.",
                "speech": "Step 1: Yes, 50 percent equals 50 by 100 equals 0.5, so multiplying by 0.5 finds 50 percent!",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Fractions: 100%=1, 25%=1/4, 75%=3/4, 10%=1/10, 1%=1/100, 5%=1/20, 43%=43/100.",
                "speech": "Step 2: As simplified fractions: 100 percent is 1, 25 percent is 1 fourth, 75 percent is 3 fourths, 5 percent is 1 twentieth, and 43 percent is 43 by 100.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Decimals: 50%→0.5, 100%→1.0, 25%→0.25, 75%→0.75, 10%→0.1, 1%→0.01, 5%→0.05, 43%→0.43.",
                "speech": "Answer as decimals: 0.5, 1.0, 0.25, 0.75, 0.1, 0.01, 0.05, and 0.43.",
            },
        ],
    },
    {
        "mode": "ACTIVITY", "badge": "ACTIVITY (p. 8)",
        "title": "Activity: How Close Can You Get? (Mental % Estimation)",
        "q": "Choose numbers a < b. Estimate the percentage equivalent to a/b within 5 seconds! Closest estimate wins.",
        "diag": {
            "type": "clock_dial_3d",
            "title": "5-Second Mental Benchmark Dial (5/12 ≈ 42%)",
            "pct": 42,
            "col": "#a855f7",
            "note": "7/19 ≈ 7/20 = 35% (actual 36.8%) | 5/12 ≈ 42% (actual 41.7%)",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Two players pick integers a and b with a < b (e.g., 7/19 or 5/12) and have 5 seconds to estimate a/b as %.",
                "speech": "Activity on page 8, How Close Can You Get: Pick a less than b and estimate a by b as a percentage in 5 seconds.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "A fast mental strategy to get the closest percentage estimate within 5 seconds.",
                "speech": "We want a fast mental strategy to get as close as possible to the exact percentage.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Friendly Denominator Trick: Nudge b to 10, 20, 25, 50, or 100. E.g., 7/19 > 7/20 = 35% → guess ~37%!",
                "speech": "Step 1: Nudge the denominator to a friendly number like 20 or 50. 7 by 19 is just over 7 by 20 or 35 percent, so guess around 37 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Anchor Trick: Find 10% and 50% of b. For 5/12: 50% of 12 = 6, 40% of 12 = 4.8 → 5/12 is just above 40% (~42%).",
                "speech": "Step 2: Use 10 percent and 50 percent anchors. 40 percent of 12 is 4.8, so 5 by 12 is just over 40 percent, around 42 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Compare with (a/b)×100: 7/19 = 36.8% (est. 37%) and 5/12 = 41.7% (est. 42%). Closest wins the round!",
                "speech": "Check with exact values: 36.8 percent and 41.7 percent. Our mental estimates were within half a percent!",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "1.2 • EX 3 (p.8-9)",
        "title": "Example 3: Zubin's Minimum Marks for an A Grade (80% of 75)",
        "q": "Maximum marks in a test are 75. Students scoring 80% or above get an A grade. How much should Zubin score at least?",
        "diag": {
            "type": "scoreboard_3d",
            "title": "A Grade Benchmark: 80% of 75 = 60 Marks",
            "items": [
                {"lbl": "20% Mark", "pct": 20, "sub": "15 / 75", "col": "#38bdf8"},
                {"lbl": "40% Mark", "pct": 40, "sub": "30 / 75", "col": "#a855f7"},
                {"lbl": "80% (A Grade)", "pct": 80, "sub": "60 / 75", "col": "#10b981"},
            ],
            "note": "Fraction (4/5 × 75) = Decimal (0.8 × 75) = Proportion = 60",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Maximum marks in the test = 75.   Minimum percentage required for A grade = 80%.",
                "speech": "Example 3 on page 8: Maximum marks are 75, and an A grade requires at least 80 percent.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Minimum marks Zubin must score to get an A grade (80% of 75).",
                "speech": "We need to find the minimum marks Zubin must score.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Required marks = (Required % / 100) × Maximum marks.",
                "speech": "Formula: Required marks equals required percentage divided by 100, times maximum marks.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Fraction method: 80% of 75 = (80/100) × 75 = (4/5) × 75 = 4 × 15 = 60 marks.",
                "speech": "Step 1 by fraction method: 80 by 100 simplifies to 4 fifths, and 4 fifths of 75 is 4 times 15, which is 60 marks.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Decimal method: 80% = 0.80 = 0.8 ⇒ 0.8 × 75 = 60 marks.   (Proportion: 80/100 = m/75 ⇒ m = 60).",
                "speech": "Step 2 by decimal method: 0.8 times 75 also equals 60 marks.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Zubin must score at least 60 marks out of 75 to obtain an A grade.",
                "speech": "Final answer: Zubin must score at least 60 marks out of 75 for an A grade.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "1.2 • EX 4 (p.9)",
        "title": "Example 4: Millet Kanji (Ratio 2 : 7 → % and Volume in 500 ml)",
        "q": "In millet kanji, ratio of millet to water is 2:7. What % is millet? How much millet is needed for 500 ml of mixture?",
        "diag": {
            "type": "kanji_bowl",
            "title": "Millet : Water = 2 : 7  (Total 9 Parts)",
            "milletPct": 22.22,
            "note": "Millet = 2/9 = 22.22% | Water = 7/9 = 77.78% | 500 ml → 111.1 ml",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Ratio of millet to water = 2 : 7.   Total volume of kanji mixture = 500 ml.",
                "speech": "Example 4 on page 9: The ratio of millet to water in kanji is 2 is to 7, and we want 500 ml of mixture.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "(i) Percentage of millet in the mixture, and (ii) Volume of millet in 500 ml of mixture.",
                "speech": "We need to find the percentage of millet and the volume of millet in 500 ml.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Total parts = 2 + 7 = 9.   Millet % = (Millet parts / Total parts) × 100%.",
                "speech": "Formula: Total parts equal 2 plus 7 equals 9, and millet percentage is millet parts over total parts times 100.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Fraction of millet = 2/9.   Millet % = (2/9) × 100% = (200/9)% = 22 2/9% ≈ 22.22%.",
                "speech": "Step 1: 2 ninths times 100 equals 200 by 9 percent, which is 22.22 percent millet (and 77.78 percent water).",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Millet in 500 ml = (2/9) × 500 ml = 1000/9 ml ≈ 111.1 ml (or 5 × 22.22 ml = 111.1 ml).",
                "speech": "Step 2: In 500 ml, millet is 2 ninths of 500, or 5 times 22.22, which gives 111.1 ml.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Millet is 22.22% (22 2/9%) of the kanji, and 111.1 ml of millet is needed for 500 ml.",
                "speech": "Final answer: Millet is 22.22 percent of the kanji, and 111.1 ml is needed for 500 ml.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "1.2 • EX 5 (p.10)",
        "title": "Example 5: Cyclist from Delhi to Agra (40% = 92 km)",
        "q": "A cyclist completes 40% of his Delhi–Agra journey and covers 92 km. How many more km must he travel to reach Agra?",
        "diag": {
            "type": "highway",
            "title": "Delhi → Agra: 40% = 92 km, Remaining 60% = ?",
            "donePct": 40,
            "doneKm": 92,
            "remKm": 138,
            "note": "Total = 230 km  |  Remaining 60% = 138 km",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Percentage of journey completed = 40%.   Distance covered so far = 92 km.",
                "speech": "Example 5 on page 10: A cyclist has completed 40 percent of his Delhi to Agra journey, covering 92 kilometres.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Remaining distance (60% of the journey) he must still travel to reach Agra.",
                "speech": "We need to find how many more kilometres he must travel to reach Agra.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Remaining % = 100% − 40% = 60%.   Also: 40% of Total d = 92 km ⇒ (40/100)d = 92.",
                "speech": "Formula: Remaining percentage is 100 minus 40 equals 60 percent, and 40 percent of total distance d equals 92 km.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Method 1 (Mental Split): 40% = 92 km ⇒ 20% = 92 ÷ 2 = 46 km ⇒ 60% = 40% + 20% = 92 + 46 = 138 km.",
                "speech": "Step 1, mental split: If 40 percent is 92 km, then 20 percent is 46 km, so remaining 60 percent is 92 plus 46 equals 138 km.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Method 2 (Total first): d = 92 × (100/40) = 230 km ⇒ Remaining = 230 − 92 = 138 km.",
                "speech": "Step 2, finding total first: Total distance d is 92 times 100 divided by 40 equals 230 km, and 230 minus 92 is 138 km.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "The cyclist must travel 138 km more to reach Agra (total journey = 230 km).",
                "speech": "Final answer: The cyclist must travel 138 kilometres more to reach Agra.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "EX 6 • DAYS 1-4",
        "title": "Percentages > 100: Example 6 — Kishanlal's Target ₹5000 (Days 1–4)",
        "q": "Kishanlal's daily sales target is ₹5000. Sales on Days 1–4 were ₹2000, ₹3500, ₹5000, ₹6000. Find % of target achieved.",
        "diag": {
            "type": "shop_gauge",
            "title": "Daily Target = ₹5000 (100%) — Days 1 to 4",
            "bars": [
                {"lbl": "Day 1: ₹2000 → 40% (60% short)", "w": 110, "col": "#f43f5e", "col2": "#be123c"},
                {"lbl": "Day 2: ₹3500 → 70% (30% short)", "w": 190, "col": "#f59e0b", "col2": "#d97706"},
                {"lbl": "Day 3: ₹5000 → 100% (Target met)", "w": 270, "col": "#10b981", "col2": "#059669"},
                {"lbl": "Day 4: ₹6000 → 120% (+20% extra)", "w": 324, "col": "#38bdf8", "col2": "#0284c7"},
            ],
            "note": "6000/5000 × 100 = 120% = 1.2 times target!",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Daily sales target = ₹5,000 (100%).   Sales: Day 1 = ₹2000, Day 2 = ₹3500, Day 3 = ₹5000, Day 4 = ₹6000.",
                "speech": "Example 6: Kishanlal's daily sales target is 5000 rupees, and sales on Days 1 to 4 are 2000, 3500, 5000, and 6000 rupees.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "% of Target Achieved = (Actual Sales / Target Sales) × 100% = (Sales / 5000) × 100%.",
                "speech": "Formula: Percentage of target achieved equals actual sales divided by 5000, times 100 percent.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 1: (2000 / 5000) × 100% = (2/5) × 100% = 40% (0.4 of target; 60% short).",
                "speech": "Step 1, Day 1: 2000 divided by 5000 times 100 is 40 percent, which is 60 percent short.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 2: (3500 / 5000) × 100% = (7/10) × 100% = 70% (0.7 of target; 30% short).",
                "speech": "Step 2, Day 2: 3500 divided by 5000 times 100 is 70 percent.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 3: (5000 / 5000) × 100% = 100% (1.0).   Day 4: (6000 / 5000) × 100% = (6/5) × 100% = 120% (1.2×).",
                "speech": "Step 3: Day 3 is 100 percent, and Day 4 is 6000 by 5000 times 100, which is 120 percent — exceeding 100 percent!",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Target achieved: Day 1 = 40%,  Day 2 = 70%,  Day 3 = 100%,  Day 4 = 120% (20% above target).",
                "speech": "Final answer: 40 percent, 70 percent, 100 percent, and 120 percent on Days 1 to 4.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "EX 6 • DAYS 5-8 & TABLE",
        "title": "Example 6 (Days 5–8) & >100% Conversion Table (p. 11–12)",
        "q": "Find % on Days 5 (₹7800) & 6 (₹9550); sales on Days 7 (150%) & 8 (210%). Complete the %–Fraction–Decimal table.",
        "diag": {
            "type": "coins_stack_3d",
            "title": "Sales Beyond 100%: Days 5 to 8 (Target ₹5000)",
            "stacks": [
                {"lbl": "Day 5 (156%)", "val": 78, "valLbl": "₹7800", "col": "#38bdf8", "top": "#bae6fd"},
                {"lbl": "Day 6 (191%)", "val": 95.5, "valLbl": "₹9550", "col": "#10b981", "top": "#6ee7b7"},
                {"lbl": "Day 7 (150%)", "val": 75, "valLbl": "₹7500", "col": "#a855f7", "top": "#e9d5ff"},
                {"lbl": "Day 8 (210%)", "val": 105, "valLbl": "₹10500", "col": "#fbbf24", "top": "#fde68a"},
            ],
            "note": "110%=1.1 | 200%=2 | 250%=2.5 | 173%=1.73 | 358%=3.58 | 305%=3.05",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Target = ₹5000. Day 5 = ₹7800, Day 6 = ₹9550; Day 7 = 150%, Day 8 = 210%; plus p.12 conversion table.",
                "speech": "Example 6 Days 5 to 8 and page 12 table: Target is 5000 rupees. Find percentages for Days 5 and 6, and sales for Days 7 and 8.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 5: (7800 / 5000) × 100% = 7800 / 50 = 156%.   Day 6: (9550 / 5000) × 100% = 9550 / 50 = 191%.",
                "speech": "Step 1: On Day 5, 7800 by 5000 times 100 is 156 percent. On Day 6, 9550 by 5000 times 100 is 191 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 7: 150% of ₹5000 = 1.5 × 5000 = ₹7,500.   Day 8: 210% of ₹5000 = 2.1 × 5000 = ₹10,500.",
                "speech": "Step 2: On Day 7, 1.5 times 5000 is 7500 rupees. On Day 8, 2.1 times 5000 is 10,500 rupees.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Table (p.12): 90% = 9/10 = 0.9 | 110% = 11/10 = 1.1 | 200% = 2/1 = 2 | 250% = 5/2 = 2.5.",
                "speech": "Step 3, page 12 table: 90 percent is 0.9, 110 percent is 1.1, 200 percent is 2, and 250 percent is 2.5.",
            },
            {
                "tag": "STEP 4", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Table cont.: 15% = 3/20 = 0.15 | 173% = 173/100 = 1.73 | 358% = 3.58 | 28.9% = 0.289 | 305% = 3.05.",
                "speech": "Step 4: 15 percent is 0.15, 173 percent is 1.73, 358 percent is 3.58, 28.9 percent is 0.289, and 305 percent is 3.05.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Day 5 = 156%, Day 6 = 191%, Day 7 = ₹7,500, Day 8 = ₹10,500; percentages >100% equal decimals >1.",
                "speech": "Final answer: Days 5 and 6 are 156 and 191 percent; Days 7 and 8 sales are 7500 and 10,500 rupees.",
            },
        ],
    },
    {
        "mode": "EXAMPLE", "badge": "1.2 • EX 7 (p.12)",
        "title": "Example 7: Wheat Harvest Growth (260 kg → 650 kg)",
        "q": "A farmer harvested 260 kg of wheat last year and 650 kg this year. What percentage of last year's harvest is this year's harvest?",
        "diag": {
            "type": "wheat_sacks",
            "title": "260 kg (100%) → 650 kg (250% = 2.5×)",
            "oldKg": 260,
            "newKg": 650,
            "pct": 250,
            "note": "650 / 260 × 100 = 5/2 × 100 = 250% (2.5 times original)",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Last year's wheat harvest (base = 100%) = 260 kg.   This year's wheat harvest = 650 kg.",
                "speech": "Example 7 on page 12: Last year's wheat harvest was 260 kilograms, and this year's harvest is 650 kilograms.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "This year's harvest expressed as a percentage of last year's harvest.",
                "speech": "We need to express this year's harvest as a percentage of last year's harvest.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Required % = (This year's harvest / Last year's harvest) × 100%.",
                "speech": "Formula: Divide this year's harvest by last year's harvest and multiply by 100 percent.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Write the ratio and simplify by HCF(650, 260) = 130:  650 / 260 = 65 / 26 = 5 / 2.",
                "speech": "Step 1: 650 by 260 simplifies by dividing by 130 to give 5 by 2.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Multiply by 100%:  (5 / 2) × 100% = 5 × 50% = 250%  (= 2.5 times).",
                "speech": "Step 2: 5 halves times 100 percent equals 5 times 50, which is 250 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "This year's wheat harvest is 250% (i.e., 2.5 times) of last year's harvest.",
                "speech": "Final answer: This year's harvest is 250 percent of last year's harvest.",
            },
        ],
    },
]

PART3_LABEL = "CLASS 8 MATHS (PART-II) • CH 1 (PART 3): FIGURE IT OUT SET 2 (PP. 12–14)"
PART3_SLIDES = [
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q1 (p.12-13)",
        "title": "Figure it Out Q1 (i)–(iii): Find the Missing Numbers in Bar Models",
        "q": "1. Find the missing numbers: (i) 5-part bar = 75, 4 parts = ?  (ii) 10-part bar = 90, 1 part = ?%, 6 parts = ?  (iii) 4-part bar = 140, 1 part = ?%, 3 parts = ?",
        "diag": {
            "type": "train_carriages_3d",
            "title": "Equal-Part Bar Models: Q1 (i), (ii), (iii)",
            "cars": 5,
            "fill": 4,
            "valLbl": "4/5 of 75 = 60 (80%)",
            "col": "#a855f7",
            "note": "(i) 80%=60 | (ii) 10%=9, 60%=54 | (iii) 25%=35, 75%=105",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Three 100% bars: (i) 5 parts, total 75; (ii) 10 parts, total 90; (iii) 4 parts, total 140.",
                "speech": "Figure it Out Set 2, Question 1: We have three bar models with totals 75, 90, and 140.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "1 part % = 100% ÷ (number of equal parts);   1 part value = Total ÷ (number of parts).",
                "speech": "Formula: Each part's percentage is 100 percent divided by total parts, and each part's value is total divided by total parts.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) 5 parts = 100% ⇒ 1 part = 20% = 75 ÷ 5 = 15.   4 shaded parts = 80% = 4 × 15 = 60.",
                "speech": "Step 1, part 1: 5 parts make 75, so 1 part is 20 percent or 15, and 4 parts equal 80 percent or 60.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(ii) 10 parts = 100% ⇒ 1 part = 10% = 90 ÷ 10 = 9.   6 shaded parts = 60% = 6 × 9 = 54.",
                "speech": "Step 2, part 2: 10 parts make 90, so 1 part is 10 percent or 9, and 6 parts equal 60 percent or 54.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iii) 4 parts = 100% ⇒ 1 part = 25% = 140 ÷ 4 = 35.   3 shaded parts = 75% = 3 × 35 = 105.",
                "speech": "Step 3, part 3: 4 parts make 140, so 1 part is 25 percent or 35, and 3 parts equal 75 percent or 105.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) 60 (80%),   (ii) 1 part = 10%, 6 parts = 54 (60%),   (iii) 1 part = 25%, 3 parts = 105 (75%).",
                "speech": "Final answers: 60; 10 percent and 54; 25 percent and 105.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q2(i-iii)",
        "title": "Figure it Out Q2 (i)–(iii): Values & Bar Models (p. 13)",
        "q": "2. Find the value and draw bar models: (i) 25% of 160   (ii) 16% of 250   (iii) 62% of 360",
        "diag": {
            "type": "grid_10x10_3d",
            "title": "62% of 360 = 223.2 (62 Squares out of 100)",
            "pct": 62,
            "col": "#f59e0b",
            "topCol": "#fde68a",
            "sideCol": "#b45309",
            "note": "(i) 25% of 160 = 40 | (ii) 16% of 250 = 40 | (iii) 62% of 360 = 223.2",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Compute values & bar models for: (i) 25% of 160,   (ii) 16% of 250,   (iii) 62% of 360.",
                "speech": "Question 2 parts 1 to 3 on page 13: Find 25 percent of 160, 16 percent of 250, and 62 percent of 360.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "p% of N = (p / 100) × N.",
                "speech": "Formula: p percent of N equals p divided by 100, multiplied by N.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) 25% of 160 = (25/100) × 160 = (1/4) × 160 = 40.   (Bar: 4 equal parts of 40 each).",
                "speech": "Step 1, part 1: 25 percent of 160 is 1 fourth of 160, which equals 40.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(ii) 16% of 250 = (16/100) × 250 = 16 × 2.5 = 40.   (Bar: 10% = 25, 5% = 12.5, 1% = 2.5 → 40).",
                "speech": "Step 2, part 2: 16 percent of 250 equals 16 times 2.5, which is also 40!",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iii) 62% of 360 = (62/100) × 360 = 0.62 × 360 = 223.2.   (Bar: 60% = 216 + 2% = 7.2).",
                "speech": "Step 3, part 3: 62 percent of 360 equals 0.62 times 360, which is 223.2.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) 40,   (ii) 40 (notice 25% of 160 = 16% of 250!),   (iii) 223.2.",
                "speech": "Final answers: 40, 40, and 223.2.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q2(iv-vi)",
        "title": "Figure it Out Q2 (iv)–(vi): Values & Bar Models (p. 13)",
        "q": "2. Find the value and draw bar models: (iv) 140% of 40   (v) 1% of 1 hour   (vi) 7% of 10 kg",
        "diag": {
            "type": "price_tag_3d",
            "title": "Q2 (iv)–(vi) Unit Conversions & >100%",
            "topLbl": "140% of 40",
            "topVal": "56",
            "midLbl": "1% of 1 hr = 36 s",
            "midCol": "#a855f7",
            "botLbl": "7% of 10 kg",
            "botVal": "700 g (0.7 kg)",
            "note": "Convert 1 hr → 3600 s and 10 kg → 10,000 g for whole numbers!",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Find values for: (iv) 140% of 40,   (v) 1% of 1 hour,   (vi) 7% of 10 kg.",
                "speech": "Question 2 parts 4 to 6: Find 140 percent of 40, 1 percent of 1 hour, and 7 percent of 10 kilograms.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "p% of N = (p / 100) × N.   Convert units first (1 hr = 3600 s; 10 kg = 10,000 g).",
                "speech": "Formula: Multiply p by 100 by N, converting hours to seconds and kilograms to grams for clean numbers.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iv) 140% of 40 = (140/100) × 40 = 1.4 × 40 = 56.   (Bar: 100% = 40 plus 40% = 16 → 56).",
                "speech": "Step 1, part 4: 140 percent of 40 is 1.4 times 40, which equals 56.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(v) 1 hour = 60 min = 3600 s.   1% of 1 hour = (1/100) × 3600 s = 36 seconds (or 0.6 min).",
                "speech": "Step 2, part 5: 1 hour is 3600 seconds, so 1 percent of 1 hour is 36 seconds, or 0.6 minutes.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(vi) 10 kg = 10,000 g.   7% of 10 kg = (7/100) × 10,000 g = 700 g (or 0.7 kg).",
                "speech": "Step 3, part 6: 10 kilograms is 10,000 grams, so 7 percent is 700 grams, or 0.7 kilograms.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(iv) 56,   (v) 36 seconds (0.6 min),   (vi) 700 grams (0.7 kg).",
                "speech": "Final answers: 56, 36 seconds, and 700 grams.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q3",
        "title": "Figure it Out (p. 13) Q3: Surya's 60 ml Deep Orange Paint",
        "q": "3. Surya made 60 ml of deep orange paint, how much red paint did he use if red paint made up 3/4 of the deep orange paint?",
        "diag": {
            "type": "paint_beaker",
            "title": "3/4 of 60 ml = 45 ml Red Paint",
            "pct": 75,
            "note": "Red = 3/4 × 60 = 45 ml  |  Yellow = 1/4 × 60 = 15 ml",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Total volume of deep orange paint = 60 ml.   Fraction of red paint = 3/4 (= 75%).",
                "speech": "Question 3 on page 13: Surya made 60 ml of deep orange paint, and 3 fourths of it is red paint.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Volume of red paint (in ml) used by Surya.",
                "speech": "We need to find the volume of red paint in millilitres.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Volume of red paint = Fraction of red × Total paint  (or 75% × Total paint).",
                "speech": "Formula: Volume of red paint equals fraction of red multiplied by total paint.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Red paint = (3 / 4) × 60 ml = 3 × (60 ÷ 4) ml = 3 × 15 ml = 45 ml.",
                "speech": "Step 1: 3 fourths of 60 ml equals 3 times 15 ml, which is 45 ml.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Check using %: 75% of 60 ml = 0.75 × 60 = 45 ml.   Remaining yellow = 60 − 45 = 15 ml.",
                "speech": "Step 2, check by percentage: 75 percent of 60 is 45 ml, leaving 15 ml of yellow paint.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Surya used 45 ml of red paint to make 60 ml of deep orange paint.",
                "speech": "Final answer: Surya used 45 ml of red paint.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q4",
        "title": "Figure it Out (p. 13) Q4: Compare Pairs Using Estimation",
        "q": "4. Write '>', '<', '=': (i) 50% of 510 __ 50% of 515  (ii) 37% of 148 __ 73% of 148  (iii) 29% of 43 __ 92% of 110  (iv) 30% of 40 __ 40% of 50  (v) 45% of 200 __ 10% of 490  (vi) 30% of 80 __ 24% of 64",
        "diag": {
            "type": "scale_lever_3d",
            "title": "Compare Both % and Base Value!",
            "tilt": -0.1,
            "lLbl": "30% of 40 (= 12)",
            "rLbl": "40% of 50 (= 20)",
            "note": "(i) <  (ii) <  (iii) <  (iv) <  (v) >  (vi) >",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Six percentage pairs (i)–(vi) to compare using '>', '<', or '='.",
                "speech": "Question 4 on page 13: Compare all six percentage pairs using greater than, less than, or equal.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) 50% of 510 < 50% of 515 (same %, 510 < 515).   (ii) 37% of 148 < 73% of 148 (37% < 73%, same base).",
                "speech": "Step 1: Part 1 is less than because 510 is less than 515; Part 2 is less than because 37 percent is less than 73 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iii) 29% of 43 < 92% of 110 (both 29% < 92% and 43 < 110; ~12.5 vs ~101.2).",
                "speech": "Step 2, part 3: Both 29 percent and 43 are smaller than 92 percent and 110, so it is less than.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iv) 30% of 40 (= 12) < 40% of 50 (= 20).   (v) 45% of 200 (= 90) > 10% of 490 (= 49).",
                "speech": "Step 3: Part 4 compares 12 versus 20, so less than. Part 5 compares 90 versus 49, so greater than.",
            },
            {
                "tag": "STEP 4", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(vi) 30% of 80 (= 24) > 24% of 64 (= 15.36) — both 30% > 24% and 80 > 64!",
                "speech": "Step 4, part 6: 30 percent of 80 is 24, which is greater than 24 percent of 64 or 15.36.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) <,   (ii) <,   (iii) <,   (iv) <,   (v) >,   (vi) >.",
                "speech": "Final answers: less than, less than, less than, less than, greater than, and greater than.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q5",
        "title": "Figure it Out (p. 13) Q5: Proportional Scaling Blanks",
        "q": "5. Fill in the blanks: (i) 30% of k = 70 → 60%, 90%, 120%  (ii) 100% of m = 215 → 10%, 1%, 6%  (iii) 90% of n = 270 → 9%, 18%, 100%",
        "diag": {
            "type": "pyramid_blocks_3d",
            "title": "Proportional Scaling in Q5 (i)–(iii)",
            "steps": [
                {"lbl": "(i) 30%=70 → 60%=140, 90%=210, 120%=280", "w": 265, "col": "#38bdf8"},
                {"lbl": "(ii) 100%=215 → 10%=21.5, 1%=2.15, 6%=12.9", "w": 240, "col": "#10b981"},
                {"lbl": "(iii) 90%=270 → 9%=27, 18%=54, 100%=300", "w": 265, "col": "#fbbf24"},
            ],
            "note": "Scale both % and value by the exact same factor!",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Three scaling sets: (i) 30% of k = 70;   (ii) 100% of m = 215;   (iii) 90% of n = 270.",
                "speech": "Question 5 on page 13: Fill in the blanks using proportional scaling for k, m, and n.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Direct proportion: if % is multiplied or divided by factor c, multiply or divide the value by c.",
                "speech": "Formula: Whatever factor multiplies or divides the percentage also multiplies or divides the value.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) 30% of k = 70 ⇒ 60% (×2) = 140;   90% (×3) = 210;   120% (×4) = 280.",
                "speech": "Step 1, part 1: Doubling 30 percent gives 60 percent equals 140; tripling gives 210; four times gives 280.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(ii) 100% of m = 215 ⇒ 10% (÷10) = 21.5;   1% (÷100) = 2.15;   6% (6 × 2.15) = 12.9.",
                "speech": "Step 2, part 2: 10 percent is 21.5, 1 percent is 2.15, and 6 percent is 6 times 2.15 equals 12.9.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iii) 90% of n = 270 ⇒ 9% (÷10) = 27;   18% (×2) = 54;   1% = 3 ⇒ 100% of n = 300.",
                "speech": "Step 3, part 3: 9 percent is 27, 18 percent is 54, and since 1 percent is 3, 100 percent of n is 300.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) 140, 210, 280;   (ii) 21.5, 2.15, 12.9;   (iii) 27, 54, 300.",
                "speech": "Final answers: 140, 210, 280; 21.5, 2.15, 12.9; and 27, 54, 300.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q6",
        "title": "Figure it Out (p. 13) Q6: Three Classic Percentage Equations",
        "q": "6. Fill in the blanks: (i) 3 is ____% of 300.   (ii) ____ is 40% of 4.   (iii) 40 is 80% of ____.",
        "diag": {
            "type": "brick_wall_3d",
            "title": "Part (iii): 40 is 80% of 50 (16/20 Bricks = 80%)",
            "cols": 5,
            "rows": 4,
            "fill": 16,
            "valLbl": "80% = 40/50",
            "col": "#10b981",
            "note": "(i) 3/300 = 1%  |  (ii) 0.4 × 4 = 1.6  |  (iii) 40 ÷ 0.8 = 50",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) 3 is ___% of 300.   (ii) ___ is 40% of 4.   (iii) 40 is 80% of ___.",
                "speech": "Question 6 on page 13: Solve the three classic percentage equations — find the percent, find the part, and find the whole.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Part = (Percentage / 100) × Whole.   Rearrange for whichever of Part, %, or Whole is unknown.",
                "speech": "Formula: Part equals percentage divided by 100, times whole.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) Find %: Let % be p.  (p/100) × 300 = 3 ⇒ 3p = 3 ⇒ p = (3/300) × 100 = 1%.",
                "speech": "Step 1, part 1: 3 divided by 300 times 100 equals 1 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(ii) Find Part: 40% of 4 = (40/100) × 4 = 0.4 × 4 = 1.6.",
                "speech": "Step 2, part 2: 40 percent of 4 is 0.4 times 4, which equals 1.6.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(iii) Find Whole: Let whole be x.  (80/100) × x = 40 ⇒ x = 40 × (100/80) = 4000 / 80 = 50.",
                "speech": "Step 3, part 3: 80 percent of x equals 40, so x equals 40 times 100 divided by 80, which is 50.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) 3 is 1% of 300.   (ii) 1.6 is 40% of 4.   (iii) 40 is 80% of 50.",
                "speech": "Final answers: 1 percent, 1.6, and 50.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q7",
        "title": "Figure it Out (p. 13) Q7: 10% of a Day vs 1% of a Week",
        "q": "7. Is 10% of a day longer than 1% of a week? Create such questions and challenge your peers.",
        "diag": {
            "type": "clock_dial_3d",
            "title": "10% of 1 Day = 2.4 hrs  vs  1% of 1 Week = 1.68 hrs",
            "pct": 10,
            "col": "#10b981",
            "note": "2.4 hrs (144 min) > 1.68 hrs (100.8 min) → YES, longer!",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "1 day = 24 hours.   1 week = 7 days = 7 × 24 = 168 hours.",
                "speech": "Question 7 on page 13: We know 1 day has 24 hours, and 1 week has 7 times 24 equals 168 hours.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Compare 10% of 1 day with 1% of 1 week in the same unit (hours or minutes).",
                "speech": "We need to compare 10 percent of a day with 1 percent of a week.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "p% of quantity = (p / 100) × quantity.",
                "speech": "Formula: p percent of a quantity is p by 100 multiplied by that quantity.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "10% of 1 day = (10 / 100) × 24 hours = 2.4 hours = 2 hours 24 minutes (= 144 min).",
                "speech": "Step 1: 10 percent of 24 hours is 2.4 hours, which is 144 minutes.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "1% of 1 week = (1 / 100) × 168 hours = 1.68 hours = 100.8 minutes.",
                "speech": "Step 2: 1 percent of 168 hours is 1.68 hours, which is 100.8 minutes.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Since 2.4 hours > 1.68 hours, YES — 10% of a day is longer than 1% of a week!",
                "speech": "Final answer: Since 2.4 hours is greater than 1.68 hours, yes, 10 percent of a day is longer.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q8",
        "title": "Figure it Out (p. 13) Q8: Mariam's Peculiar Bull",
        "q": "8. Day 1: gave 2, ate 1. Day 2: gave 3, ate 2. ... Day 99: gave 100, ate 99. Represent as percentages. What do you observe?",
        "diag": {
            "type": "forest_trees_3d",
            "title": "Bull's Fodder Eaten % Grows: 50% → 99%",
            "stages": [
                {"lbl": "Day 1", "val": 50, "valLbl": "50%"},
                {"lbl": "Day 2", "val": 66.7, "valLbl": "66.7%"},
                {"lbl": "Day 3", "val": 75, "valLbl": "75%"},
                {"lbl": "Day 99", "val": 99, "valLbl": "99%"},
            ],
            "note": "Fraction n/(n+1) approaches 100% as n grows!",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 1: ate 1 of 2; Day 2: ate 2 of 3; Day 3: ate 3 of 4; ... Day 99: ate 99 of 100 units.",
                "speech": "Question 8 on page 13: On Day 1 Mariam's bull eats 1 of 2 units, on Day 2 it eats 2 of 3, up to 99 of 100 on Day 99.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Represent each day's fodder eaten as a percentage, and state the pattern observed.",
                "speech": "We need to write each day as a percentage and describe what we observe.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "On Day n:  Eaten % = (n / (n + 1)) × 100%.",
                "speech": "Formula: On Day n, the percentage eaten is n divided by n plus 1, times 100 percent.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 1: (1/2) × 100% = 50%.   Day 2: (2/3) × 100% = 66 2/3% (66.67%).   Day 3: (3/4) × 100% = 75%.",
                "speech": "Step 1: Day 1 is 50 percent, Day 2 is 66.67 percent, and Day 3 is 75 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Day 4: (4/5) × 100% = 80%; ... Day 99: (99/100) × 100% = 99%.",
                "speech": "Step 2: Day 4 is 80 percent, and by Day 99, 99 out of 100 units is 99 percent.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Observation: Although 1 unit is always left uneaten, the % eaten rises steadily toward 100%!",
                "speech": "Final observation: Even though 1 unit is always left behind, the percentage eaten steadily approaches 100 percent!",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q9",
        "title": "Figure it Out (p. 14) Q9: Coffee Plantation Picking Time",
        "q": "9. Workers take 18 days to pick coffee berries in 20% of the plantation. How many days for the entire plantation? Why assume constant rate?",
        "diag": {
            "type": "battery_3d",
            "title": "20% (1 Cell) = 18 Days ⇒ 100% (5 Cells) = 90 Days",
            "cells": 5,
            "fill": 1,
            "valLbl": "5 × 18 = 90 Days",
            "col": "#38bdf8",
            "note": "Constant rate keeps work directly proportional to time",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Time taken to pick 20% of the coffee plantation = 18 days.   Entire plantation = 100%.",
                "speech": "Question 9 on page 14: Workers take 18 days to pick coffee berries in 20 percent of a plantation.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "(i) Total days for the entire (100%) plantation, and (ii) Why a constant rate is necessary.",
                "speech": "We need to find the days for the entire plantation and explain why assuming a constant rate is necessary.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Proportion:  (20% / 18 days) = (100% / d days)  ⇒  d = 18 × (100 / 20).",
                "speech": "Formula: By direct proportion, 20 percent over 18 days equals 100 percent over d days.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Since 100% = 5 × 20%, total days d = 5 × 18 = 90 days.",
                "speech": "Step 1: Since 100 percent is 5 times 20 percent, total time is 5 times 18, which equals 90 days.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Why constant rate? Without it, fatigue, weather, or berry density changes would break proportionality.",
                "speech": "Step 2: A constant rate ensures work stays proportional to time, ignoring fatigue, weather, or uneven berry density.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "It will take 90 days to pick the entire plantation (assuming a constant picking rate).",
                "speech": "Final answer: It will take 90 days to pick the entire plantation.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q10",
        "title": "Figure it Out (p. 14) Q10: Badminton Training Schedule (90 min)",
        "q": "10. Warm up : play : cool down = 10% : 80% : 10%. For a 90-minute training, how long should each activity be done?",
        "diag": {
            "type": "tank_gauge_3d",
            "title": "90-Min Badminton Session: 80% Play = 72 Min",
            "pct": 80,
            "valLbl": "72 min Play",
            "col": "#10b981",
            "topCol": "#6ee7b7",
            "sideCol": "#047857",
            "note": "Warm up 9 min (10%) + Play 72 min (80%) + Cool down 9 min (10%)",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Total training time = 90 minutes.   Split: Warm up = 10%, Play = 80%, Cool down = 10%.",
                "speech": "Question 10 on page 14: Total badminton training time is 90 minutes, split 10 percent warm up, 80 percent play, and 10 percent cool down.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Duration (in minutes) for Warm up, Play, and Cool down.",
                "speech": "We need to find the minutes for each of the three activities.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Activity time = (Activity % / 100) × Total training time (90 min).",
                "speech": "Formula: Activity time equals activity percentage divided by 100, times 90 minutes.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Warm up time = 10% of 90 min = (10/100) × 90 = 0.1 × 90 = 9 minutes.",
                "speech": "Step 1: Warm up is 10 percent of 90, which is 9 minutes.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Play time = 80% of 90 min = (80/100) × 90 = 0.8 × 90 = 72 minutes.",
                "speech": "Step 2: Play time is 80 percent of 90, which is 72 minutes.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Cool down time = 10% of 90 min = 9 minutes.   (Check: 9 + 72 + 9 = 90 min).",
                "speech": "Step 3: Cool down is 10 percent of 90, or 9 minutes. Check: 9 plus 72 plus 9 equals 90 minutes.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Warm up = 9 minutes,  Play = 72 minutes,  Cool down = 9 minutes.",
                "speech": "Final answer: Warm up 9 minutes, play 72 minutes, and cool down 9 minutes.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q11",
        "title": "Figure it Out (p. 14) Q11: Northern Hemisphere Population (90%)",
        "q": "11. An estimated 90% of the world's population lives in the Northern Hemisphere. Find the approximate number based on 2025 population (~8.2 billion).",
        "diag": {
            "type": "world_pct",
            "title": "90% of 8.2 Billion = 7.38 Billion in Northern Hemisphere",
            "facts": [
                ("World Population (2025)", "8.2 Billion"),
                ("Northern Hemisphere (90%)", "7.38 Billion"),
                ("Southern Hemisphere (10%)", "0.82 Billion"),
            ],
            "note": "0.90 × 8.2 billion = 7.38 billion (≈ 738 crore)",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Estimated 2025 world population (also on p. 28) ≈ 8.2 billion.   Northern Hemisphere share = 90%.",
                "speech": "Question 11 on page 14: The 2025 world population is about 8.2 billion, and 90 percent live in the Northern Hemisphere.",
            },
            {
                "tag": "TO FIND", "tagCol": "#a855f7", "col": "#e2e8f0",
                "text": "Approximate number of people living in the Northern Hemisphere.",
                "speech": "We need to find the approximate population of the Northern Hemisphere.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Northern Hemisphere population = (90 / 100) × Total world population.",
                "speech": "Formula: Multiply 90 by 100 by the total world population.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "10% of 8.2 billion = 0.82 billion (Southern Hemisphere).",
                "speech": "Step 1: 10 percent of 8.2 billion is 0.82 billion.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "90% of 8.2 billion = 0.9 × 8.2 = 7.38 billion  (or 8.2 − 0.82 = 7.38 billion).",
                "speech": "Step 2: 90 percent of 8.2 billion is 0.9 times 8.2, which equals 7.38 billion.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "Approximately 7.38 billion (738 crore) people live in the Northern Hemisphere.",
                "speech": "Final answer: Approximately 7.38 billion people live in the Northern Hemisphere.",
            },
        ],
    },
    {
        "mode": "EXERCISE", "badge": "SET 2 • Q12",
        "title": "Figure it Out (p. 14) Q12: Halwa Recipe (Rava 40%, Sugar 40%, Ghee 20%)",
        "q": "12. Halwa for 4 people: Rava 40%, Sugar 40%, Ghee 20%. (i) Proportion for 8 people? (ii) If total weight is 2 kg, find weight of each.",
        "diag": {
            "type": "scoreboard_3d",
            "title": "Halwa Weights in 2 kg (2000 g)",
            "items": [
                {"lbl": "Rava (40%)", "pct": 40, "sub": "800 g (0.8 kg)", "col": "#fbbf24"},
                {"lbl": "Sugar (40%)", "pct": 40, "sub": "800 g (0.8 kg)", "col": "#38bdf8"},
                {"lbl": "Ghee (20%)", "pct": 20, "sub": "400 g (0.4 kg)", "col": "#10b981"},
            ],
            "note": "(i) Proportions stay 40%, 40%, 20% | (ii) 800 g, 800 g, 400 g",
        },
        "rows": [
            {
                "tag": "GIVEN", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Halwa for 4 people: Rava = 40%, Sugar = 40%, Ghee = 20%.   In part (ii), total weight = 2 kg = 2000 g.",
                "speech": "Question 12 on page 14: Halwa for 4 people uses 40 percent rava, 40 percent sugar, and 20 percent ghee.",
            },
            {
                "tag": "FORMULA", "tagCol": "#fbbf24", "col": "#fde047",
                "text": "Ingredient weight = (Ingredient % / 100) × Total weight.",
                "speech": "Formula: Each ingredient's weight equals its percentage divided by 100, times total weight.",
            },
            {
                "tag": "STEP 1", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(i) For 8 people, quantities double, but percentage proportions stay identical: 40%, 40%, 20%!",
                "speech": "Step 1, part 1: For 8 people, quantities double, so the percentage proportions stay 40 percent, 40 percent, and 20 percent.",
            },
            {
                "tag": "STEP 2", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "(ii) Rava = 40% of 2000 g = 0.4 × 2000 = 800 g (0.8 kg).   Sugar = 40% of 2000 g = 800 g (0.8 kg).",
                "speech": "Step 2, part 2: In 2000 grams, 40 percent rava is 800 grams, and 40 percent sugar is 800 grams.",
            },
            {
                "tag": "STEP 3", "tagCol": "#38bdf8", "col": "#f8fafc",
                "text": "Ghee = 20% of 2000 g = 0.2 × 2000 = 400 g (0.4 kg).   (Check: 800 + 800 + 400 = 2000 g = 2 kg).",
                "speech": "Step 3: 20 percent ghee is 400 grams. Check: 800 plus 800 plus 400 equals 2000 grams or 2 kilograms.",
            },
            {
                "tag": "ANSWER", "tagCol": "#34d399", "col": "#4ade80",
                "text": "(i) Proportions remain 40% rava, 40% sugar, 20% ghee.   (ii) Rava = 800 g, Sugar = 800 g, Ghee = 400 g.",
                "speech": "Final answer: Proportions stay 40, 40, and 20 percent; weights are 800 grams rava, 800 grams sugar, and 400 grams ghee.",
            },
        ],
    },
]
