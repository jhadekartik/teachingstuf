"""
Class 7 Maths (Ganita Prakash) - Chapter 4: Expressions Using Letter-Numbers
Parts 1 to 3 (Slides 1 to 30 — Parts 1: 10 Slides, Part 2: 9 Slides, Part 3: 11 Slides)

Mandatory Standards:
- >= 5 down-by-down exam-ready rows per slide (Given -> To Find -> Formula -> Substitution -> Calculation -> Final Answer with Units)
- Unique diag.type per slide (30/30 unique in Parts 1-3, ZERO generic template bars!)
- Concept/Activity/Example/Summary slides support fullToSide visual hooks
- Student-friendly step-by-step teacher narration in Indian English (en-IN-PrabhatNeural, RATE="-3%")
"""

PARTS_1_TO_3 = [
    # =========================================================================
    # PART 1: THE NOTION OF LETTER-NUMBERS & REAL-LIFE EXPRESSIONS (pp. 81-85)
    # =========================================================================
    {
        "part_num": 1,
        "slug": "part1",
        "part_title": "Part 1: The Notion of Letter-Numbers & Real-Life Expressions (pp. 81-85)",
        "section_badge": "SEC 4.1",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 4.1 • THE ALPHABET BRIDGE ★",
                "title": "Why Letter-Numbers? Unknowns & Variable Quantities",
                "q": "Understand why letters represent numbers that vary or remain unknown (p. 81-82).",
                "hook": "Imagine asking how much water is inside a clay pitcher without breaking it open! In mathematics, whenever a quantity changes or is temporarily unknown, we assign it a letter like x, n, or k, treating it with all the regular rules of numbers.",
                "rows": [
                    {
                        "tag": "REAL WHY",
                        "type": "step",
                        "txt": "In arithmetic, numbers are fixed (2, 5, 100). In real life, quantities vary.",
                        "say": "First, why do we use letters for numbers? In regular arithmetic, numbers are fixed like two, five, or one hundred. But in real life, quantities change continuously."
                    },
                    {
                        "tag": "IDEA",
                        "type": "step",
                        "txt": "A letter-number (variable) stands in for any number from an allowed set.",
                        "say": "A letter-number, which we call a variable, stands in for any number from an allowed collection, behaving exactly like an ordinary number."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Arithmetic rules apply identically: a + b = b + a, and a * b = b * a.",
                        "say": "Here is our fundamental rule: all rules of arithmetic, like addition, subtraction, multiplication, and order of operations, apply identically to letters."
                    },
                    {
                        "tag": "EXAMPLE",
                        "type": "step",
                        "txt": "If bus fare is ₹15 per ticket, total cost for n passengers is 15 * n rupees.",
                        "say": "For example, if one bus ticket costs fifteen rupees, then the total fare for n passengers is fifteen multiplied by n rupees."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Always define what your letter stands for: let n = number of passengers.",
                        "say": "Here is an important exam habit: always state clearly what your letter represents before writing any algebraic expression."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s1_variable_scale",
                    "title": "3D Variable Balance: Known vs Unknown Weight"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 1 • p. 82",
                "title": "Shabnam's Age vs Aftab's Age: Sibling Expressions",
                "q": "Shabnam is 3 years older than Aftab. Express Shabnam's age using Aftab's age, and vice versa.",
                "hook": "Meet Shabnam and her younger brother Aftab! Shabnam was born three years before Aftab. No matter how many years pass, Shabnam will always remain exactly three years older.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Shabnam is 3 years older than Aftab. Let Aftab's age = a years.",
                        "say": "Let us write down what is given: Shabnam is three years older than Aftab. We let Aftab's age be a years."
                    },
                    {
                        "tag": "TO FIND",
                        "type": "step",
                        "txt": "1. Shabnam's age in terms of a; 2. Aftab's age if Shabnam is s years old.",
                        "say": "We need to find Shabnam's age in terms of a, and then find Aftab's age in terms of Shabnam's age s."
                    },
                    {
                        "tag": "PART 1",
                        "type": "formula",
                        "txt": "Shabnam's Age s = Aftab's age + 3 = a + 3 years.",
                        "say": "For part one, because Shabnam is three years older, Shabnam's age equals Aftab's age plus three, which is a plus three years."
                    },
                    {
                        "tag": "PART 2",
                        "type": "step",
                        "txt": "Conversely, Aftab is 3 years younger: Aftab's Age a = s - 3 years.",
                        "say": "Conversely, Aftab is three years younger than Shabnam, so Aftab's age equals s minus three years."
                    },
                    {
                        "tag": "TEST CASE",
                        "type": "step",
                        "txt": "If Aftab is 10 years old (a = 10), Shabnam is 10 + 3 = 13 years old.",
                        "say": "Let us test it: if Aftab is ten years old, Shabnam is ten plus three, which gives thirteen years, perfectly matching our relationship."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "s = a + 3 (Shabnam) and a = s - 3 (Aftab). Both expressions are valid.",
                        "say": "Therefore, s equals a plus three, and a equals s minus three. Both equations represent the exact same family relationship."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s2_age_timeline",
                    "title": "3D Sibling Growth Timeline: Constant 3-Year Gap"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 2 • p. 82 ★ PYQ",
                "title": "Matchstick 'L' Pattern: Deriving 2n (Fig. 4.2)",
                "q": "A student forms a pattern of letter 'L' using matchsticks (Fig. 4.2). Find the rule for matchsticks required for n 'L's.",
                "hook": "Look closely at these crisp wooden matchsticks forming the letter L! One letter L takes two sticks. Two letters take four. Can you spot the rule that works for any number of Ls?",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "1 'L' requires 2 matchsticks (1 vertical + 1 horizontal).",
                        "say": "Let us observe the pattern: one single letter L requires two matchsticks, one vertical and one horizontal."
                    },
                    {
                        "tag": "PATTERN",
                        "type": "step",
                        "txt": "1 L -> 2 sticks; 2 L's -> 4 sticks; 3 L's -> 6 sticks; 4 L's -> 8 sticks.",
                        "say": "Listing the sequence: one L takes two sticks, two Ls take four sticks, three Ls take six sticks, and four Ls take eight sticks."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "For n 'L's: Total sticks = 2 * n = 2n (multiples of 2).",
                        "say": "Here is our general rule: for n letters L, total matchsticks required equals two multiplied by n, which we write simply as two n."
                    },
                    {
                        "tag": "SUBSTITUTION",
                        "type": "step",
                        "txt": "For n = 50 L's: Sticks = 2 * 50 = 100 matchsticks.",
                        "say": "Now test for fifty Ls: substitute n equals fifty, giving two times fifty, which equals one hundred matchsticks."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Rule: Total Matchsticks = 2n, where n is the number of 'L' shapes.",
                        "say": "In your exam, write: total matchsticks required equals two n, where n is a natural number representing the count of L shapes."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s3_matchstick_L",
                    "title": "3D Hyper-Realistic Sulfur-Tip Matchstick L Pattern"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 3 • p. 83",
                "title": "Ketaki's Sweet Stall: Coconut & Jaggery Laddus",
                "q": "Ketaki sells coconut laddus at ₹35 each and jaggery laddus at ₹60 each. Write the total earnings expression.",
                "hook": "Step into Ketaki's sweet stall filled with the aroma of roasted coconut and molten jaggery! Coconut laddus sell at thirty-five rupees and jaggery laddus at sixty rupees. Let us write her billing formula.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Cost of 1 coconut laddu = ₹35; Cost of 1 jaggery laddu = ₹60.",
                        "say": "From the problem: each coconut laddu costs thirty-five rupees, and each jaggery laddu costs sixty rupees."
                    },
                    {
                        "tag": "VARIABLES",
                        "type": "step",
                        "txt": "Let c = number of coconut laddus sold, j = number of jaggery laddus sold.",
                        "say": "We define two variables: let c be the count of coconut laddus sold, and j be the count of jaggery laddus sold."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Total Revenue = (Cost/coconut * c) + (Cost/jaggery * j).",
                        "say": "Our total earnings formula is the cost per coconut laddu times c, plus the cost per jaggery laddu times j."
                    },
                    {
                        "tag": "SUBSTITUTION",
                        "type": "step",
                        "txt": "Total Revenue = 35 * c + 60 * j = 35c + 60j rupees.",
                        "say": "Substituting the prices gives thirty-five times c plus sixty times j, which simplifies to thirty-five c plus sixty j rupees."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "If Ketaki sells c = 4 and j = 2: Revenue = 35(4) + 60(2) = 140 + 120 = ₹260.",
                        "say": "Let us check: if she sells four coconut laddus and two jaggery laddus, thirty-five times four is one-forty, plus one-twenty, totaling two hundred sixty rupees."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Earnings = ₹(35c + 60j). Both c and j are independent variables.",
                        "say": "Therefore, her total earnings are given by the algebraic expression thirty-five c plus sixty j rupees."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s4_sweet_stall",
                    "title": "3D Sweet Stall: Coconut & Jaggery Laddu Stacks with Price Badges"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 4 • p. 83",
                "title": "Perimeter of Regular Polygons: General Formulas",
                "q": "Find perimeter formulas for: (a) Square of side q, (b) Regular pentagon of side s, (c) Regular hexagon of side h.",
                "hook": "Take a walk along the perimeter fence of regular geometric parks! Because all sides of a regular polygon are equal, we can multiply the number of sides by the side length.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "A regular polygon has n equal sides, each of length L.",
                        "say": "Recall that a regular polygon has all sides of equal length, so walking around it means adding that same length n times."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Perimeter = Sum of all side lengths = (Number of sides) * (Side length).",
                        "say": "Here is our universal rule: perimeter equals the total number of sides multiplied by the length of one side."
                    },
                    {
                        "tag": "SQUARE",
                        "type": "step",
                        "txt": "(a) Square has 4 equal sides of length q: Perimeter = 4 * q = 4q units.",
                        "say": "First, for a square with four equal sides of length q, the perimeter is four multiplied by q, which equals four q."
                    },
                    {
                        "tag": "PENTAGON",
                        "type": "step",
                        "txt": "(b) Regular Pentagon has 5 equal sides of length s: Perimeter = 5 * s = 5s units.",
                        "say": "Next, a regular pentagon has five equal sides of length s, giving a perimeter of five s units."
                    },
                    {
                        "tag": "HEXAGON",
                        "type": "step",
                        "txt": "(c) Regular Hexagon has 6 equal sides of length h: Perimeter = 6 * h = 6h units.",
                        "say": "Finally, a regular hexagon has six equal sides of length h, giving a perimeter of six h units."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Square: 4q; Pentagon: 5s; Hexagon: 6h. In general, n-gon perimeter = n * L.",
                        "say": "Thus, the perimeters are four q, five s, and six h units respectively."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s5_regular_polygons",
                    "title": "3D Regular Polygons: Square, Pentagon, Hexagon with Glowing Edges"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 84 Q1",
                "title": "Perimeter of Equilateral Triangle, Pentagon & Hexagon",
                "q": "Write perimeter expressions for: (a) Equilateral triangle of side a, (b) Regular pentagon of side a, (c) Regular hexagon of side a.",
                "hook": "Now what if all three shapes have the exact same side length a? Let us compare their perimeters side by side on the blackboard.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Side length for all three regular polygons is fixed at letter 'a'.",
                        "say": "In question one of Figure it Out, all three regular polygons have the exact same side length, denoted by the letter a."
                    },
                    {
                        "tag": "PART (A)",
                        "type": "formula",
                        "txt": "Equilateral Triangle: 3 equal sides -> Perimeter = a + a + a = 3a.",
                        "say": "For part a, an equilateral triangle has three equal sides, so adding a plus a plus a gives three a."
                    },
                    {
                        "tag": "PART (B)",
                        "type": "formula",
                        "txt": "Regular Pentagon: 5 equal sides -> Perimeter = 5 * a = 5a.",
                        "say": "For part b, a regular pentagon has five equal sides, giving five times a, which equals five a."
                    },
                    {
                        "tag": "PART (C)",
                        "type": "formula",
                        "txt": "Regular Hexagon: 6 equal sides -> Perimeter = 6 * a = 6a.",
                        "say": "For part c, a regular hexagon has six equal sides, so its perimeter equals six a."
                    },
                    {
                        "tag": "OBSERVATION",
                        "type": "step",
                        "txt": "As number of sides increases (3 -> 5 -> 6), perimeter grows: 3a < 5a < 6a.",
                        "say": "Notice that for any positive side length a, three a is less than five a, which is less than six a."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Triangle: 3a; Pentagon: 5a; Hexagon: 6a. Units match the side unit.",
                        "say": "Therefore, write your final answers clearly: three a, five a, and six a."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s6_equal_side_shapes",
                    "title": "3D Geometric Trio: Side a on Triangle, Pentagon, Hexagon"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 84 Q2 & Q3 ★ PYQ",
                "title": "Munirathna's Water Pipe & Krithika's Cash Table",
                "q": "Q2: Pipe of 20 m joined with length k m. Total length? Q3: Currency table with x ₹100 notes, y ₹20 notes, z ₹5 notes. Total cash?",
                "hook": "Here are two practical engineering and banking problems: joining pipes underground, and tallying currency notes in a bank vault!",
                "rows": [
                    {
                        "tag": "Q2 GIVEN",
                        "type": "step",
                        "txt": "Munirathna has a 20 m pipe and joins another pipe of length k metres.",
                        "say": "In question two, Munirathna begins with a twenty-metre pipe and connects an additional pipe of unknown length k metres."
                    },
                    {
                        "tag": "Q2 FORMULA",
                        "type": "formula",
                        "txt": "Total Pipe Length = Initial length + Added length = (20 + k) metres.",
                        "say": "Because the pipes are joined in a straight line end to end, the total length is simply twenty plus k metres."
                    },
                    {
                        "tag": "Q3 GIVEN",
                        "type": "step",
                        "txt": "Krithika's notes: x ₹100 notes, y ₹20 notes, and z ₹5 notes.",
                        "say": "Now to question three: Krithika counts x one-hundred-rupee notes, y twenty-rupee notes, and z five-rupee notes."
                    },
                    {
                        "tag": "Q3 VALUE",
                        "type": "step",
                        "txt": "Value: 100 * x = 100x; 20 * y = 20y; 5 * z = 5z.",
                        "say": "Multiply each denomination by its note count: one hundred x, twenty y, and five z."
                    },
                    {
                        "tag": "Q3 TOTAL",
                        "type": "formula",
                        "txt": "Total Money = (100x + 20y + 5z) rupees.",
                        "say": "Adding them together gives Krithika's total cash: one hundred x plus twenty y plus five z rupees."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Q2: (20 + k) metres; Q3: ₹(100x + 20y + 5z).",
                        "say": "Both answers are now complete: twenty plus k metres for the pipe, and one hundred x plus twenty y plus five z rupees for the cash."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s7_pipe_and_cash",
                    "title": "3D Metallic Water Pipe Coupling & Currency Note Bundles"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 84 Q4",
                "title": "Venkatalakshmi's Flour Mill: Turnaround Time",
                "q": "At a flour mill, machine cleaning takes 10 seconds. Grinding takes 8 seconds per kg. Find total time for y kg.",
                "hook": "Hear the hum of the electric motor at Venkatalakshmi's flour mill! Every batch requires ten seconds of initial machine setup, and then eight seconds for every kilogram of wheat ground.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Fixed setup/cleaning time = 10 seconds; Grinding rate = 8 seconds per kg.",
                        "say": "Let us break down the milling time: the fixed setup and cleaning takes ten seconds, while grinding runs at eight seconds per kilogram."
                    },
                    {
                        "tag": "VARIABLE",
                        "type": "step",
                        "txt": "Let y = weight of grains to be ground in kilograms.",
                        "say": "We let y denote the weight of grain brought by a customer in kilograms."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Total Time = Fixed Setup Time + (Rate * Weight) = 10 + 8 * y seconds.",
                        "say": "The total processing time equals the fixed setup time plus the variable grinding time, giving ten plus eight times y seconds."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "If y = 5 kg: Total Time = 10 + 8(5) = 10 + 40 = 50 seconds.",
                        "say": "For instance, if a customer grinds five kilograms, ten plus eight times five equals ten plus forty, which is fifty seconds."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Time = (10 + 8y) seconds. (In minutes: (10 + 8y)/60 min).",
                        "say": "Write your exam answer: total time taken equals ten plus eight y seconds."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s8_flour_mill",
                    "title": "3D Flour Mill Hopper & Timer Gauge: 10s Base + 8y Seconds"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 84 Q5 & Q6",
                "title": "Translating Statements & Physical Scenarios",
                "q": "Q5: Write expressions: (a) 5 added to d; (b) 4 subtracted from d; (c) 13d - 2; (d) 2d - 13. Q6: Invent real stories for 8x + 3y.",
                "hook": "Algebra is the language of science! Learning to translate everyday English statements into algebraic symbols, and translating symbols back into real-world stories, is a core exam skill.",
                "rows": [
                    {
                        "tag": "Q5 (A) & (B)",
                        "type": "formula",
                        "txt": "(a) 5 added to d -> d + 5; (b) 4 subtracted from d -> d - 4.",
                        "say": "For question five part a: five added to d translates directly to d plus five. Part b: four subtracted from d translates to d minus four."
                    },
                    {
                        "tag": "Q5 (C) & (D)",
                        "type": "formula",
                        "txt": "(c) 2 subtracted from 13 times d -> 13d - 2; (d) 13 subtracted from 2 times d -> 2d - 13.",
                        "say": "Part c: two subtracted from thirteen times d is thirteen d minus two. Part d: thirteen subtracted from two times d is two d minus thirteen. Notice the order carefully!"
                    },
                    {
                        "tag": "Q6 STORY",
                        "type": "step",
                        "txt": "Situation for 8x + 3y: A student buys x notebooks at ₹8 each and y pens at ₹3 each.",
                        "say": "Now to question six: invent a real-life situation for eight x plus three y. If one notebook costs eight rupees and one pen costs three rupees, then eight x plus three y is the total bill for x notebooks and y pens."
                    },
                    {
                        "tag": "Q6 STORY 2",
                        "type": "step",
                        "txt": "Situation for 15j - 2k: An orchard had 15j apples, but 2k apples were discarded.",
                        "say": "For fifteen j minus two k: an orchard packs fifteen boxes of j apples each, but discards two boxes of k damaged apples."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "\"Subtracted from X\" means X comes FIRST: 'b from a' = a - b, not b - a!",
                        "say": "Remember this critical exam tip: when a problem says subtracted from, whatever comes after the word from must be written first."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s9_translation_flow",
                    "title": "3D Bilingual Translator: English Words to Algebraic Symbols"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 84 Q7 ★ IMPORTANT",
                "title": "2x3 Calendar Grid: Surrounding Dates from 'w'",
                "q": "In a 2x3 calendar grid, the bottom-center date is w. Express the other 5 dates in terms of w.",
                "hook": "Open up any monthly calendar page! Notice that dates directly above are seven days earlier, dates to the left are one day earlier, and dates to the right are one day later.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "A 2-row by 3-column calendar grid. Bottom row center cell = w.",
                        "say": "In question seven, we examine a two-by-three block of calendar dates where the bottom row middle cell is labeled w."
                    },
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Calendar rules: Moving 1 step right = +1 day; Moving 1 step up = -7 days.",
                        "say": "Our calendar arithmetic rules: moving right one column adds one day, moving left subtracts one day, and moving up one row subtracts seven days."
                    },
                    {
                        "tag": "BOTTOM ROW",
                        "type": "step",
                        "txt": "Bottom row: Left cell = w - 1; Center = w; Right cell = w + 1.",
                        "say": "For the bottom row: the center is w, so the left cell is w minus one, and the right cell is w plus one."
                    },
                    {
                        "tag": "TOP ROW",
                        "type": "step",
                        "txt": "Top row (7 days earlier): Left = (w-1)-7 = w-8; Center = w-7; Right = (w+1)-7 = w-6.",
                        "say": "For the top row, subtract seven from each: top-center is w minus seven, top-left is w minus eight, and top-right is w minus six."
                    },
                    {
                        "tag": "CHECK",
                        "type": "step",
                        "txt": "If w = 15 (Wed): Bottom = 14, 15, 16; Top = 7, 8, 9. (15-8=7, 15-7=8, 15-6=9, verified!).",
                        "say": "Let us check with w equals fifteen: bottom row is fourteen, fifteen, sixteen. Top row is seven, eight, nine. Everything matches perfectly!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Grid: [w-8, w-7, w-6 ; w-1, w, w+1]. All 5 surrounding expressions verified.",
                        "say": "Write the six cells clearly: top row is w minus eight, w minus seven, w minus six; bottom row is w minus one, w, and w plus one."
                    }
                ],
                "diag": {
                    "type": "ch4_p1_s10_calendar_grid",
                    "title": "3D Calendar 2x3 Block: Date Offsets from Central Day w"
                }
            }
        ]
    },

    # =========================================================================
    # PART 2: REVISITING ARITHMETIC EXPRESSIONS & OMISSION OF 'x' (pp. 85-88)
    # =========================================================================
    {
        "part_num": 2,
        "slug": "part2",
        "part_title": "Part 2: Revisiting Arithmetic Expressions & Omission of 'x' (pp. 85-88)",
        "section_badge": "SEC 4.2 - 4.3",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 4.2 • ORDER OF OPERATIONS ★",
                "title": "Why Conventions Matter: The Arithmetic Ground Rules",
                "q": "Understand why multiplication precedes addition and how brackets dictate calculation order (p. 85).",
                "hook": "What is twenty-three minus ten times two? If you subtract first, you get twenty-six. If you multiply first, you get three! Without strict rules, the world's engineering blueprints would collapse.",
                "rows": [
                    {
                        "tag": "REAL WHY",
                        "type": "step",
                        "txt": "Different evaluation orders give different answers: 23 - 10 * 2 = 3 (not 26).",
                        "say": "Why do mathematicians establish rules of precedence? If two people evaluate twenty-three minus ten times two differently, one gets twenty-six and another gets three."
                    },
                    {
                        "tag": "CONVENTION",
                        "type": "formula",
                        "txt": "Standard order: 1. Brackets () first; 2. Multiplication & Division; 3. Addition & Subtraction.",
                        "say": "Here is the standard convention: evaluate expressions inside brackets first, then perform multiplication and division from left to right, and finally addition and subtraction."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "23 - 10 * 2 = 23 - 20 = 3. Multiplication has higher priority than subtraction.",
                        "say": "Applying the rule: perform ten times two first to get twenty, then twenty-three minus twenty gives three."
                    },
                    {
                        "tag": "BRACKETS",
                        "type": "step",
                        "txt": "To force subtraction first, we must write brackets: (23 - 10) * 2 = 13 * 2 = 26.",
                        "say": "If a writer wants subtraction done first, they must explicitly write brackets: twenty-three minus ten in brackets times two equals twenty-six."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Never multiply after addition unless brackets demand it. Follow BODMAS/PEMDAS strictly.",
                        "say": "Always scan for multiplication signs before touching addition or subtraction signs."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s1_bodmas_hierarchy",
                    "title": "3D Operation Priority Pyramid: Brackets -> Multiplications -> Additions"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "SEC 4.2 • EXPRESSIONS 1 & 2 ★ IMPORTANT",
                "title": "3D Box Swapping: Grouping Friendly Numbers",
                "q": "Evaluate: 1. 23 - 10 * 2; 2. 83 + 28 - 13 + 32 (Selection Image 1).",
                "hook": "Look at Selection Image 1! Instead of painfully adding eighty-three and twenty-eight from left to right, we can slide the numbers like 3D blocks to pair eighty-three with minus thirteen, making arithmetic effortless.",
                "rows": [
                    {
                        "tag": "EXPR 1",
                        "type": "step",
                        "txt": "Expression 1: 23 - 10 * 2 = 23 - 20 = 3.",
                        "say": "Expression one: twenty-three minus ten times two. Multiply first to get twenty, then twenty-three minus twenty gives three."
                    },
                    {
                        "tag": "EXPR 2 GIVEN",
                        "type": "step",
                        "txt": "Expression 2: 83 + 28 - 13 + 32. Regroup as addition of positive & negative numbers.",
                        "say": "Now look at expression two: eighty-three plus twenty-eight minus thirteen plus thirty-two. We write subtraction as adding negative thirteen."
                    },
                    {
                        "tag": "SWAPPING RULE",
                        "type": "formula",
                        "txt": "Commutative Property: a + b = b + a. Swap terms to group friendly units digits.",
                        "say": "Because addition is commutative, we can swap terms freely to pair numbers ending in friendly digits."
                    },
                    {
                        "tag": "PAIRING",
                        "type": "step",
                        "txt": "Group: (83 - 13) + (28 + 32) -> 3D blocks slide into neat pairs.",
                        "say": "Pair eighty-three with minus thirteen, and pair twenty-eight with positive thirty-two."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "83 - 13 = 70; and 28 + 32 = 60. Then 70 + 60 = 130.",
                        "say": "Eighty-three minus thirteen gives seventy, and twenty-eight plus thirty-two gives sixty. Adding seventy and sixty gives one hundred thirty."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Value = 130. Swapping terms turns hard mental math into simple round sums.",
                        "say": "Therefore, the value is one hundred thirty, computed with complete ease."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s2_box_swapping_3d",
                    "title": "3D Number Block Swapping: (83 - 13) + (28 + 32) = 130"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "SEC 4.2 • EXPRESSIONS 3 & 4",
                "title": "Sequential Arithmetic & Nested Parentheses",
                "q": "Evaluate: 3. 34 - 14 + 20; 4. 42 + 15 - (8 - 7).",
                "hook": "Let us work through expressions three and four from page 85, paying careful attention to left-to-right evaluation and resolving inner brackets first.",
                "rows": [
                    {
                        "tag": "EXPR 3 GIVEN",
                        "type": "step",
                        "txt": "Expression 3: 34 - 14 + 20. Equal precedence: evaluate strictly from left to right.",
                        "say": "In expression three, subtraction and addition share equal priority, so evaluate strictly from left to right."
                    },
                    {
                        "tag": "EXPR 3 CALC",
                        "type": "step",
                        "txt": "Step 1: 34 - 14 = 20. Step 2: 20 + 20 = 40.",
                        "say": "First, thirty-four minus fourteen gives twenty. Then twenty plus twenty gives forty."
                    },
                    {
                        "tag": "EXPR 4 GIVEN",
                        "type": "step",
                        "txt": "Expression 4: 42 + 15 - (8 - 7). Brackets take top priority.",
                        "say": "In expression four, we have forty-two plus fifteen minus bracket eight minus seven bracket."
                    },
                    {
                        "tag": "BRACKET FIRST",
                        "type": "formula",
                        "txt": "Inner bracket: (8 - 7) = 1. Expression becomes: 42 + 15 - 1.",
                        "say": "Evaluate the inner bracket first: eight minus seven equals one. The expression simplifies to forty-two plus fifteen minus one."
                    },
                    {
                        "tag": "FINAL CALC",
                        "type": "step",
                        "txt": "Step 1: 42 + 15 = 57. Step 2: 57 - 1 = 56.",
                        "say": "Now evaluate left to right: forty-two plus fifteen gives fifty-seven, and fifty-seven minus one gives fifty-six."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Expr 3 = 40; Expr 4 = 56. Both calculations verified.",
                        "say": "Both solutions are complete: forty for expression three, and fifty-six for expression four."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s3_left_right_stepper",
                    "title": "3D Arithmetic Stepper: Sequential Steps on Illuminated Number Rail"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "SEC 4.2 • EXPRESSION 5 ★ PYQ",
                "title": "Dual Methods: 68 - (18 + 13) (Selection Image 1)",
                "q": "Evaluate 68 - (18 + 13) using both methods: 1. Bracket first; 2. Removing brackets appropriately.",
                "hook": "Selection Image 1 highlights this classic algebraic dilemma: should we add inside the bracket first, or remove the bracket by distributing the negative sign? Both paths must arrive at the exact same answer!",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Expression: 68 - (18 + 13). Notice the negative sign directly outside brackets.",
                        "say": "Look at expression five: sixty-eight minus bracket eighteen plus thirteen. There is a minus sign sitting right outside the parentheses."
                    },
                    {
                        "tag": "METHOD 1",
                        "type": "formula",
                        "txt": "Method 1 (Bracket First): 18 + 13 = 31. Then 68 - 31 = 37.",
                        "say": "Method one, solve inside the bracket first: eighteen plus thirteen is thirty-one. Then sixty-eight minus thirty-one equals thirty-seven."
                    },
                    {
                        "tag": "METHOD 2 RULE",
                        "type": "formula",
                        "txt": "Method 2 (Removing Brackets): -(a + b) = -a - b. Minus applies to BOTH terms!",
                        "say": "Method two, removing the brackets: remember our rule, minus outside a bracket flips every sign inside, so minus eighteen plus thirteen becomes minus eighteen minus thirteen."
                    },
                    {
                        "tag": "METHOD 2 CALC",
                        "type": "step",
                        "txt": "68 - 18 - 13. Subtract friendly pair first: 68 - 18 = 50. Then 50 - 13 = 37.",
                        "say": "Now we have sixty-eight minus eighteen minus thirteen. Subtract sixty-eight minus eighteen first to get fifty, and fifty minus thirteen gives thirty-seven."
                    },
                    {
                        "tag": "COMPARISON",
                        "type": "step",
                        "txt": "Method 1: 68 - 31 = 37; Method 2: 50 - 13 = 37. Both yield the exact same answer!",
                        "say": "Both methods yield thirty-seven. Notice how removing brackets allowed us to subtract eighteen first, which was much easier mental math."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Final Answer = 37. Key Rule: -(A + B) = -A - B.",
                        "say": "Write this down in your notebook: minus of A plus B always equals minus A minus B."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s4_dual_bracket_track",
                    "title": "3D Dual-Track Split: Bracket-First vs Sign-Distribution"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "SEC 4.2 • EXPRESSIONS 6 & 7",
                "title": "Multiplication Before Addition & Bracket Control",
                "q": "Evaluate: 6. 7 * 4 + 9 * 6; 7. 20 + 8 * (16 - 6).",
                "hook": "Let us complete the final two arithmetic expressions on page 86, testing dual multiplication products and brackets controlling a multiplication factor.",
                "rows": [
                    {
                        "tag": "EXPR 6 GIVEN",
                        "type": "step",
                        "txt": "Expression 6: 7 * 4 + 9 * 6. Two multiplications separated by addition.",
                        "say": "Expression six contains seven times four plus nine times six. Multiplication has priority over addition."
                    },
                    {
                        "tag": "EXPR 6 CALC",
                        "type": "step",
                        "txt": "Product 1: 7 * 4 = 28. Product 2: 9 * 6 = 54. Sum: 28 + 54 = 82.",
                        "say": "Calculate both products first: seven times four is twenty-eight, and nine times six is fifty-four. Adding twenty-eight and fifty-four gives eighty-two."
                    },
                    {
                        "tag": "EXPR 7 GIVEN",
                        "type": "step",
                        "txt": "Expression 7: 20 + 8 * (16 - 6). Bracket must be calculated before multiplying by 8.",
                        "say": "In expression seven: twenty plus eight times bracket sixteen minus six. We must compute the bracket before multiplying by eight."
                    },
                    {
                        "tag": "EXPR 7 STEP 1",
                        "type": "formula",
                        "txt": "Inside bracket: (16 - 6) = 10. Expression becomes: 20 + 8 * 10.",
                        "say": "Sixteen minus six equals ten. The expression is now twenty plus eight times ten."
                    },
                    {
                        "tag": "EXPR 7 STEP 2",
                        "type": "step",
                        "txt": "Multiplication first: 8 * 10 = 80. Addition next: 20 + 80 = 100.",
                        "say": "Perform multiplication next: eight times ten is eighty. Finally, twenty plus eighty gives one hundred."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Expr 6 = 82; Expr 7 = 100. All 7 textbook expressions successfully verified.",
                        "say": "Both answers are verified: eighty-two and one hundred."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s5_bracket_multiplier",
                    "title": "3D Compound Arithmetic Machine: Dual Multiplication & Bracket Gates"
                }
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 4.3 • OMISSION OF 'x' ★",
                "title": "Multiples of 4 & Shortening 4 * n into 4n",
                "q": "Understand the sequence of multiples of 4 and why mathematicians omit the multiplication sign between numbers and letters (p. 86).",
                "hook": "Why do mathematicians write 4n instead of 4 * n? When handwriting fast, the multiplication cross x looks dangerously similar to the variable x! Dropping the cross makes algebraic code clean and unambiguous.",
                "rows": [
                    {
                        "tag": "PATTERN",
                        "type": "step",
                        "txt": "Multiples of 4: 4, 8, 12, 16, 20... Each term is 4 times its position n.",
                        "say": "Observe the sequence of multiples of four: four, eight, twelve, sixteen, twenty. Every term is four times its position number n."
                    },
                    {
                        "tag": "THE RULE",
                        "type": "formula",
                        "txt": "Mathematicians omit '*': 4 * n is written simply as 4n. (Number always FIRST!).",
                        "say": "Here is the universal algebra convention: we omit the multiplication sign, writing four times n simply as four n, placing the number before the letter."
                    },
                    {
                        "tag": "WHY OMIT?",
                        "type": "step",
                        "txt": "The symbol '*' resembles the variable 'x'. Writing 4 * x looks confusing like 4xx.",
                        "say": "Why do we omit it? The multiplication symbol looks just like the letter x. Writing four times x could easily be misread as four x x."
                    },
                    {
                        "tag": "CAUTION",
                        "type": "step",
                        "txt": "Omission only works between number & letter, or letter & letter! 4 * 5 != 45!",
                        "say": "Be extremely careful: you can only omit the sign between a number and a letter, or between two letters. Four times five is twenty, never forty-five!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Convention: 4 * n = 4n; a * b = ab; but 3 * 7 = 21 (never 37).",
                        "say": "So remember: four times n becomes four n, and a times b becomes a b."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s6_multiplication_omission",
                    "title": "3D Symbol Transformation: 4 * n Collapsing Smoothly into 4n"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "SEC 4.3 • EVALUATING EXPRESSIONS",
                "title": "Substituting Values into 7k and 5m + 3",
                "q": "Evaluate: (a) 7k when k = 4; (b) 5m + 3 when m = 2.",
                "hook": "Evaluating an algebraic expression is like plugging a battery into a gadget! When you give a variable a specific numerical value, the entire formula comes alive as a single number.",
                "rows": [
                    {
                        "tag": "PART (A) GIVEN",
                        "type": "step",
                        "txt": "Expression: 7k. Substitute k = 4.",
                        "say": "Part a asks us to evaluate seven k when k equals four."
                    },
                    {
                        "tag": "PART (A) CALC",
                        "type": "formula",
                        "txt": "Remember 7k means 7 * k. For k = 4: 7 * 4 = 28.",
                        "say": "Remember that seven k means seven multiplied by k. Putting k equals four gives seven times four, which equals twenty-eight."
                    },
                    {
                        "tag": "PART (B) GIVEN",
                        "type": "step",
                        "txt": "Expression: 5m + 3. Substitute m = 2.",
                        "say": "Now to part b: evaluate five m plus three when m equals two."
                    },
                    {
                        "tag": "PART (B) STEP 1",
                        "type": "formula",
                        "txt": "Multiply first: 5 * m = 5 * 2 = 10.",
                        "say": "Perform multiplication first: five times m becomes five times two, which equals ten."
                    },
                    {
                        "tag": "PART (B) STEP 2",
                        "type": "step",
                        "txt": "Add next: 10 + 3 = 13.",
                        "say": "Then add three: ten plus three gives thirteen."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "For k = 4, 7k = 28. For m = 2, 5m + 3 = 13.",
                        "say": "Therefore, our values are twenty-eight and thirteen."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s7_variable_plug_in",
                    "title": "3D Slot-In Mechanism: Inserting Value Cards into Variable Sockets"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "MIND THE MISTAKE • p. 87 (PART 1) ★ PYQ",
                "title": "Mending Traps: 10 - a, 3d, and 3s - 2",
                "q": "Find and correct the errors: 1. 10 - a = 10a; 2. d + d + d = d^3; 3. s + s + s - 2 = 3s - 2.",
                "hook": "Welcome to Mind the Mistake! In exams, thousands of students lose easy marks by confusing addition with multiplication. Let us examine three common mistakes and mend them forever.",
                "rows": [
                    {
                        "tag": "MISTAKE 1",
                        "type": "step",
                        "txt": "Claim: 10 - a = 10a. Error: Subtraction is NOT multiplication!",
                        "say": "Mistake one claims ten minus a equals ten a. This is completely false because subtraction is not multiplication."
                    },
                    {
                        "tag": "MEND 1",
                        "type": "formula",
                        "txt": "Correct: 10 - a cannot be simplified further. (10a means 10 * a).",
                        "say": "The correction: ten minus a cannot be shortened any further. Ten a means ten multiplied by a, not ten minus a."
                    },
                    {
                        "tag": "MISTAKE 2",
                        "type": "step",
                        "txt": "Claim: d + d + d = d^3. Error: Repeated addition gives multiplication, NOT power!",
                        "say": "Mistake two claims d plus d plus d equals d cubed. Confusing repeated addition with repeated multiplication is a very common trap."
                    },
                    {
                        "tag": "MEND 2",
                        "type": "formula",
                        "txt": "Correct: d + d + d = 3d. (d * d * d = d^3). Repeated addition is 3 times d.",
                        "say": "The correction: d plus d plus d equals three d. Only d times d times d equals d cubed."
                    },
                    {
                        "tag": "MISTAKE 3",
                        "type": "step",
                        "txt": "Expression: s + s + s - 2. Student wrote 3(s - 2).",
                        "say": "Mistake three: for s plus s plus s minus two, a student factored three incorrectly as three bracket s minus two."
                    },
                    {
                        "tag": "MEND 3",
                        "type": "ans",
                        "txt": "Correct: s + s + s = 3s, so expression is 3s - 2. (3(s-2) = 3s - 6).",
                        "say": "The correction: s plus s plus s combines to three s, leaving minus two outside, giving three s minus two."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s8_mistake_mender_1",
                    "title": "3D Red Alert & Green Correction Stamp: 10-a, 3d, 3s-2"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "MIND THE MISTAKE • p. 87 (PART 2) ★ PYQ",
                "title": "Distributive Traps: 3(m + 1), 2(f - g), and h - (3 - n)",
                "q": "Find and correct errors: 4. 3(m + 1) = 3m + 1; 5. 2(f - g) = 2f - g; 6. h - (3 - n) = h - 3 - n.",
                "hook": "Here are the top three bracket-expansion traps on exam papers! When a factor sits outside parentheses, it must multiply every single term inside, and an outside minus flips every sign.",
                "rows": [
                    {
                        "tag": "MISTAKE 4",
                        "type": "step",
                        "txt": "Claim: 3(m + 1) = 3m + 1. Error: Multiplied 3 only by m, forgot the 1!",
                        "say": "Mistake four claims three times m plus one equals three m plus one. The student multiplied three by m, but forgot to multiply three by one!"
                    },
                    {
                        "tag": "MEND 4",
                        "type": "formula",
                        "txt": "Distributive Law: 3(m + 1) = 3 * m + 3 * 1 = 3m + 3.",
                        "say": "By the distributive law, three must multiply both terms: three times m plus three times one gives three m plus three."
                    },
                    {
                        "tag": "MISTAKE 5",
                        "type": "step",
                        "txt": "Claim: 2(f - g) = 2f - g. Error: Factor 2 must multiply BOTH f and g.",
                        "say": "Mistake five claims two times f minus g equals two f minus g. Again, the factor two must multiply both terms."
                    },
                    {
                        "tag": "MEND 5",
                        "type": "formula",
                        "txt": "Correct: 2(f - g) = 2 * f - 2 * g = 2f - 2g.",
                        "say": "The correction: two times f minus two times g equals two f minus two g."
                    },
                    {
                        "tag": "MISTAKE 6",
                        "type": "step",
                        "txt": "Claim: h - (3 - n) = h - 3 - n. Error: Minus times minus gives PLUS!",
                        "say": "Mistake six claims h minus bracket three minus n equals h minus three minus n. Watch the double negative!"
                    },
                    {
                        "tag": "MEND 6",
                        "type": "ans",
                        "txt": "Correct: h - (3 - n) = h - 3 - (-n) = h - 3 + n. Signs inside bracket flip!",
                        "say": "The correction: removing the bracket flips minus n into plus n, giving h minus three plus n."
                    }
                ],
                "diag": {
                    "type": "ch4_p2_s9_distributive_trap_fix",
                    "title": "3D Distributive Spring: Expanding Multipliers into Every Bracket Term"
                }
            }
        ]
    },

    # =========================================================================
    # PART 3: SIMPLIFICATION OF ALGEBRAIC EXPRESSIONS & LIKE TERMS (pp. 87-93)
    # =========================================================================
    {
        "part_num": 3,
        "slug": "part3",
        "part_title": "Part 3: Simplification of Algebraic Expressions & Like Terms (pp. 87-93)",
        "section_badge": "SEC 4.4",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 4.4 • COMBINING LIKE TERMS ★",
                "title": "Perimeter of Rectangle & Why Like Terms Combine",
                "q": "Derive the perimeter formula of a rectangle: l + b + l + b = 2l + 2b (p. 87).",
                "hook": "Walk around any rectangular garden of length l and breadth b! You walk length l, then breadth b, then length l again, then breadth b again. Grouping identical lengths gives two l plus two b.",
                "rows": [
                    {
                        "tag": "REAL WHY",
                        "type": "step",
                        "txt": "Perimeter = Sum of 4 boundary edges = l + b + l + b.",
                        "say": "Why do like terms combine? The perimeter of a rectangle is the sum of its four boundary edges: length plus breadth plus length plus breadth."
                    },
                    {
                        "tag": "GROUPING",
                        "type": "step",
                        "txt": "Reorder terms by variable: (l + l) + (b + b).",
                        "say": "Using the commutative property, group the identical variables together: l plus l in one group, and b plus b in the second group."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "l + l = 2l, and b + b = 2b. Total Perimeter = 2l + 2b = 2(l + b).",
                        "say": "Since l plus l equals two l, and b plus b equals two b, the perimeter is two l plus two b, which factors into two times l plus b."
                    },
                    {
                        "tag": "LIKE TERMS",
                        "type": "step",
                        "txt": "Terms with the exact same letter (l with l, b with b) are called LIKE TERMS.",
                        "say": "Terms containing the exact same letter are called like terms, and only like terms can be added together into a single term."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Never add unlike letters: 2l + 2b CANNOT be written as 4lb or 4(l+b)!",
                        "say": "Never add unlike letters together: two l plus two b cannot be merged into four l b."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s1_rectangle_perimeter",
                    "title": "3D Extruded Rectangle: l + b + l + b Combining into 2l + 2b"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 5 • p. 88",
                "title": "Stationery Shop: Pencils & Erasers Over 3 Days",
                "q": "Pencils cost c and erasers cost d. Sales: Day 1 (5c, 3d), Day 2 (6c, 4d), Day 3 (7c, 4d). Find total.",
                "hook": "Step behind the counter of a school stationery shop over three busy days! We track pencil sales c and eraser sales d, collecting identical items to find the shop's total three-day revenue.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Day 1: 5c + 3d; Day 2: 6c + 4d; Day 3: 7c + 4d. Total = sum of all 3 days.",
                        "say": "From the problem: on day one, sales are five c plus three d; day two, six c plus four d; and day three, seven c plus four d."
                    },
                    {
                        "tag": "EXPRESSION",
                        "type": "step",
                        "txt": "Total = (5c + 3d) + (6c + 4d) + (7c + 4d).",
                        "say": "Write the total as the sum of all three daily expressions added together."
                    },
                    {
                        "tag": "GROUP LIKE",
                        "type": "formula",
                        "txt": "Collect 'c' terms and 'd' terms: (5c + 6c + 7c) + (3d + 4d + 4d).",
                        "say": "Now collect the like terms: all pencil terms five c plus six c plus seven c together, and all eraser terms three d plus four d plus four d together."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "Pencils: (5 + 6 + 7)c = 18c. Erasers: (3 + 4 + 4)d = 11d.",
                        "say": "Add the coefficients: five plus six plus seven gives eighteen c. Three plus four plus four gives eleven d."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Stationery Sales = 18c + 11d. Terms cannot combine further.",
                        "say": "Therefore, the total sales expression is eighteen c plus eleven d rupees."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s2_stationery_inventory",
                    "title": "3D Stationery Shelf: 18 Pencils & 11 Erasers Categorized by Day"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 6 • p. 89 ★ IMPORTANT",
                "title": "Area Model of Distributive Law: 4v + 3v & 12n - 4n",
                "q": "Show using visual rectangular area strips that: (a) 4v + 3v = 7v; (b) 12n - 4n = 8n.",
                "hook": "Geometry is algebra made visible! Look at these two adjacent rectangular strips sharing the exact same height v: one strip is four units wide, the other is three units wide. Glued together, their combined area is seven v.",
                "rows": [
                    {
                        "tag": "PART (A) IDEA",
                        "type": "step",
                        "txt": "Strip 1 has width 4, height v (area 4v). Strip 2 has width 3, height v (area 3v).",
                        "say": "For part a, consider two adjoining rectangles with height v: the first has width four with area four v, and the second has width three with area three v."
                    },
                    {
                        "tag": "PART (A) SUM",
                        "type": "formula",
                        "txt": "Total Area = (4 + 3) * v = 7v. Hence, 4v + 3v = 7v.",
                        "say": "Joining them along their shared height v gives one big rectangle of width four plus three, which is seven, so total area is seven v."
                    },
                    {
                        "tag": "PART (B) IDEA",
                        "type": "step",
                        "txt": "Large rectangle has width 12, height n (area 12n). Cut out width 4 (area 4n).",
                        "say": "Now for part b: begin with a large rectangle of width twelve and height n, having total area twelve n. Cut away a strip of width four, having area four n."
                    },
                    {
                        "tag": "PART (B) DIFF",
                        "type": "formula",
                        "txt": "Remaining Width = 12 - 4 = 8. Remaining Area = 8 * n = 8n. (12n - 4n = 8n).",
                        "say": "The remaining width is twelve minus four, which equals eight, so the remaining area is eight n. Therefore, twelve n minus four n equals eight n."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Distributive Law: av + bv = (a + b)v. Visual geometric proof verified.",
                        "say": "This provides a rigorous geometric proof that we add or subtract coefficients while keeping the common variable intact."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s3_area_strip_model",
                    "title": "3D Partitioned Rectangular Strips: 4v + 3v = 7v and 12n - 4n = 8n"
                }
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 4.4 • LIKE VS UNLIKE TERMS",
                "title": "The Golden Rule: Like Terms vs Unlike Terms",
                "q": "Define like terms and unlike terms with precise mathematical criteria (p. 89-90).",
                "hook": "Can you add three apples and two bananas into five apple-bananas? Of course not! In algebra, terms can only merge into a single term if they share the exact same variable letters with identical powers.",
                "rows": [
                    {
                        "tag": "DEFINITION",
                        "type": "step",
                        "txt": "LIKE TERMS: Terms having identical variable factors (e.g. 5x and -2x, or 3ab and 7ab).",
                        "say": "Here is our official definition: like terms are terms that have the exact same variable factors, such as five x and negative two x, or three a b and seven a b."
                    },
                    {
                        "tag": "UNLIKE TERMS",
                        "type": "step",
                        "txt": "UNLIKE TERMS: Terms with different variables or different powers (e.g. 4x and 4y, or 2x and 2x^2).",
                        "say": "Unlike terms have different variables, like four x and four y, or different powers, like two x and two x squared."
                    },
                    {
                        "tag": "OPERATION",
                        "type": "formula",
                        "txt": "To combine like terms, add or subtract their numerical coefficients: ax + bx = (a + b)x.",
                        "say": "To combine like terms, add or subtract their numerical coefficients while leaving the variable unchanged: a x plus b x equals bracket a plus b bracket times x."
                    },
                    {
                        "tag": "EXAMPLES",
                        "type": "step",
                        "txt": "8k - 3k = 5k (like); but 8k - 3m stays 8k - 3m (unlike, cannot combine).",
                        "say": "For instance, eight k minus three k simplifies to five k. But eight k minus three m cannot combine, staying as eight k minus three m."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "In simplest form, an expression contains ZERO like terms.",
                        "say": "An expression is in its simplest form when no two remaining terms are like terms."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s4_sorting_bins",
                    "title": "3D Magnetic Sorting Bins: Separating Like Terms from Unlike Terms"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 7 • p. 90",
                "title": "Chair & Table Rental: Subtracting Expressions",
                "q": "A hall rented 40 chairs (₹x each) and 75 tables (₹y each). Returned 6 chairs and 10 tables. Find final bill.",
                "hook": "Organizing a grand community celebration! The organizers initially rented forty chairs and seventy-five tables. Before the bill is finalized, they returned six chairs and ten tables. Let us compute their net payment.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Initial Rent: 40 chairs at ₹x, 75 tables at ₹y -> Total = 40x + 75y.",
                        "say": "From the problem: the initial rental order is forty chairs at x rupees each and seventy-five tables at y rupees each, giving forty x plus seventy-five y."
                    },
                    {
                        "tag": "RETURNED",
                        "type": "step",
                        "txt": "Returned items: 6 chairs and 10 tables -> Deduction = 6x + 10y.",
                        "say": "The returned items to be deducted are six chairs and ten tables, giving six x plus ten y rupees."
                    },
                    {
                        "tag": "SUBTRACTION",
                        "type": "formula",
                        "txt": "Final Bill = (40x + 75y) - (6x + 10y) = 40x + 75y - 6x - 10y.",
                        "say": "To find the final bill, subtract: forty x plus seventy-five y minus bracket six x plus ten y. Distribute the minus sign to get minus six x minus ten y."
                    },
                    {
                        "tag": "GROUP LIKE",
                        "type": "step",
                        "txt": "Group like terms: (40x - 6x) + (75y - 10y).",
                        "say": "Group like terms together: forty x minus six x for the chairs, plus seventy-five y minus ten y for the tables."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "Chairs: (40 - 6)x = 34x; Tables: (75 - 10)y = 65y.",
                        "say": "Subtract coefficients: forty minus six gives thirty-four x, and seventy-five minus ten gives sixty-five y."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Final Bill = ₹(34x + 65y). Net chairs = 34, net tables = 65.",
                        "say": "Therefore, the final bill is thirty-four x plus sixty-five y rupees."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s5_rental_furniture",
                    "title": "3D Furniture Warehouse: 34 Chairs & 65 Tables After Return"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 8 • p. 91 ★ PYQ",
                "title": "Quiz Competition Scoring: Difference Between Scores",
                "q": "Charu's score = 21p - 9q. Krishita's score = 23p - 7q. Find Krishita's score minus Charu's score.",
                "hook": "An exciting inter-school math quiz! Correct answers earn p points, while incorrect answers penalize q points. Let us calculate how many more points Krishita scored than Charu.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Charu = 21p - 9q; Krishita = 23p - 7q. Find Difference = Krishita - Charu.",
                        "say": "From the problem: Charu scored twenty-one p minus nine q, and Krishita scored twenty-three p minus seven q. We must find Krishita's score minus Charu's score."
                    },
                    {
                        "tag": "SETUP",
                        "type": "formula",
                        "txt": "Difference = (23p - 7q) - (21p - 9q). Always enclose subtracted expression in brackets!",
                        "say": "Write the subtraction carefully with brackets: twenty-three p minus seven q in brackets minus twenty-one p minus nine q in brackets."
                    },
                    {
                        "tag": "EXPAND",
                        "type": "step",
                        "txt": "Remove brackets: 23p - 7q - 21p - (-9q) = 23p - 7q - 21p + 9q.",
                        "say": "Remove the brackets: minus times twenty-one p is minus twenty-one p, and minus times minus nine q becomes plus nine q! Watch the double negative."
                    },
                    {
                        "tag": "GROUP LIKE",
                        "type": "step",
                        "txt": "Group terms: (23p - 21p) + (-7q + 9q) = (23 - 21)p + (9 - 7)q.",
                        "say": "Group like terms: twenty-three p minus twenty-one p, plus nine q minus seven q."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "(23 - 21)p = 2p; and (9 - 7)q = 2q. Sum = 2p + 2q.",
                        "say": "Twenty-three minus twenty-one is two p, and nine minus seven is two q. The difference is two p plus two q."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Difference = 2p + 2q (or 2(p + q)). Krishita leads by 2p + 2q points.",
                        "say": "Therefore, Krishita leads by two p plus two q points, which can also be factored as two times bracket p plus q."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s6_quiz_scoreboard",
                    "title": "3D Quiz Arena Scoreboard: Krishita vs Charu Point Breakdown"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 9 • p. 91",
                "title": "Distributive Simplification: 4(x + y) - y",
                "q": "Simplify the algebraic expression: 4(x + y) - y.",
                "hook": "Whenever you encounter brackets multiplied by an outside number, the distributive property is your key! Open the parentheses first, and then gather any like terms waiting outside.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Expression: 4(x + y) - y. Factor 4 multiplies the bracket sum (x + y).",
                        "say": "We are asked to simplify four times bracket x plus y minus y."
                    },
                    {
                        "tag": "DISTRIBUTE",
                        "type": "formula",
                        "txt": "Apply Distributive Law: 4(x + y) = 4 * x + 4 * y = 4x + 4y.",
                        "say": "Apply the distributive property first: four multiplies x to give four x, and four multiplies y to give four y. The expression becomes four x plus four y minus y."
                    },
                    {
                        "tag": "IDENTIFY",
                        "type": "step",
                        "txt": "Identify like terms: 4y and -y are like terms (both have variable y).",
                        "say": "Notice that four y and minus y are like terms because they share the exact same variable y."
                    },
                    {
                        "tag": "COMBINE",
                        "type": "step",
                        "txt": "Combine 'y' terms: 4y - y = (4 - 1)y = 3y.",
                        "say": "Combine them: four y minus one y gives three y."
                    },
                    {
                        "tag": "RESULT",
                        "type": "step",
                        "txt": "The 'x' term has no like partner, so it remains 4x.",
                        "say": "The four x term has no like partner, so it remains four x."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Simplest Form = 4x + 3y. Expression is fully simplified.",
                        "say": "Therefore, the simplest form is four x plus three y."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s7_distributive_simplifier",
                    "title": "3D Algebraic Sorter: 4(x + y) - y Unfolding into 4x + 3y"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 10 • p. 92 (Selection Image 2) ★ PYQ",
                "title": "3D Branching Flow Machine: 5u vs 5 + u",
                "q": "Test whether 5u and 5 + u are equal by evaluating both at u = 2, 5, 8, 11 (Selection Image 2).",
                "hook": "Look at Selection Image 2! Two branching machines sit side by side: the left machine multiplies by five (5u), while the right machine adds five (5 + u). Let us feed u = 2, 5, 8, 11 into both and observe their outputs.",
                "rows": [
                    {
                        "tag": "QUESTION",
                        "type": "step",
                        "txt": "Can 5u be equal to 5 + u? If equal, they must yield the same output for ALL u.",
                        "say": "Can the expression five u be equal to five plus u? For two expressions to be equal, they must produce identical outputs for every single value of u."
                    },
                    {
                        "tag": "TEST u = 2",
                        "type": "formula",
                        "txt": "For u = 2: Left Machine 5(2) = 10; Right Machine 5 + 2 = 7. (10 != 7!).",
                        "say": "Feed in u equals two: the left machine computes five times two, which is ten. The right machine computes five plus two, which is seven. Ten does not equal seven!"
                    },
                    {
                        "tag": "TEST u = 5",
                        "type": "step",
                        "txt": "For u = 5: Left Machine 5(5) = 25; Right Machine 5 + 5 = 10. (25 != 10!).",
                        "say": "Feed in u equals five: five times five is twenty-five, while five plus five is ten. Twenty-five does not equal ten."
                    },
                    {
                        "tag": "TEST u = 8 & 11",
                        "type": "step",
                        "txt": "For u = 8: 40 vs 13; For u = 11: 55 vs 16. Outputs diverge drastically!",
                        "say": "For u equals eight, we get forty versus thirteen. For u equals eleven, we get fifty-five versus sixteen. The outputs diverge further and further."
                    },
                    {
                        "tag": "CONCLUSION",
                        "type": "step",
                        "txt": "Multiplication (5u) scales by factor 5. Addition (5 + u) merely shifts by 5.",
                        "say": "Multiplication scales the value fivefold, whereas addition merely shifts the value by five."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "5u != 5 + u. The expressions are NOT equal for any general number.",
                        "say": "Therefore, five u is not equal to five plus u. They represent fundamentally different operations."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s8_branching_machine_5u",
                    "title": "3D Dual Branching Machine: 5u vs 5 + u Flow Conduits with Test Nodes"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "IN-TEXT CHECK • p. 93",
                "title": "Branching Machine: 10y - 3 vs 10(y - 3)",
                "q": "Evaluate 10y - 3 and 10(y - 3) at y = 1, 3, 5 to check if they are equal.",
                "hook": "Here is another crucial pair of expressions: ten y minus three versus ten bracket y minus three bracket. Does the position of the parentheses change the machine's output? Let us test three values.",
                "rows": [
                    {
                        "tag": "EXPRESSIONS",
                        "type": "step",
                        "txt": "Expr A: 10y - 3 (Multiply by 10, then subtract 3); Expr B: 10(y - 3) (Subtract 3, then multiply by 10).",
                        "say": "Notice the sequence of operations: expression A multiplies y by ten first, then subtracts three. Expression B subtracts three from y first, then multiplies the result by ten."
                    },
                    {
                        "tag": "TEST y = 1",
                        "type": "formula",
                        "txt": "For y = 1: Expr A = 10(1) - 3 = 7; Expr B = 10(1 - 3) = 10(-2) = -20. (7 != -20).",
                        "say": "Substitute y equals one: expression A gives ten times one minus three, which is seven. Expression B gives ten times negative two, which is negative twenty."
                    },
                    {
                        "tag": "TEST y = 3",
                        "type": "step",
                        "txt": "For y = 3: Expr A = 10(3) - 3 = 27; Expr B = 10(3 - 3) = 10(0) = 0. (27 != 0).",
                        "say": "Substitute y equals three: expression A gives thirty minus three, which is twenty-seven. Expression B gives ten times zero, which is zero."
                    },
                    {
                        "tag": "TEST y = 5",
                        "type": "step",
                        "txt": "For y = 5: Expr A = 10(5) - 3 = 47; Expr B = 10(5 - 3) = 10(2) = 20. (47 != 20).",
                        "say": "Substitute y equals five: expression A gives forty-seven, while expression B gives twenty."
                    },
                    {
                        "tag": "DISTRIBUTIVE FORM",
                        "type": "formula",
                        "txt": "Notice: 10(y - 3) expands to 10y - 30, which differs from 10y - 3 by 27!",
                        "say": "Notice that expanding ten times y minus three gives ten y minus thirty, which differs from ten y minus three by a huge twenty-seven."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "10y - 3 != 10(y - 3). Parentheses fundamentally change the calculation.",
                        "say": "Therefore, ten y minus three is never equal to ten times bracket y minus three."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s9_parentheses_flow_split",
                    "title": "3D Conduit Flow: 10y - 3 vs 10(y - 3) Showing Diverging Trajectories"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 11 • p. 93",
                "title": "2D Grid with Constant Blocks & Variable Letters",
                "q": "Find the sum of all elements in the grid containing constants 3 and variables r, s: sum = 2r + 2s + 24.",
                "hook": "Look at this artistic two-dimensional mosaic! Some tiles hold variable letter-numbers r and s, while other tiles hold constant number blocks of value three. Let us gather like terms across the entire board.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "A mosaic grid contains: two 'r' tiles, two 's' tiles, and eight '3' tiles.",
                        "say": "Examining the mosaic grid on page ninety-three: it contains two r tiles, two s tiles, and eight constant tiles each marked three."
                    },
                    {
                        "tag": "EXPRESSION",
                        "type": "step",
                        "txt": "Total Sum = r + r + s + s + 3 + 3 + 3 + 3 + 3 + 3 + 3 + 3.",
                        "say": "Write the total sum by listing every single tile: r plus r plus s plus s plus eight threes."
                    },
                    {
                        "tag": "COMBINE 'r'",
                        "type": "formula",
                        "txt": "Variable 'r' terms: r + r = 2r.",
                        "say": "Combine the r terms: r plus r gives two r."
                    },
                    {
                        "tag": "COMBINE 's'",
                        "type": "formula",
                        "txt": "Variable 's' terms: s + s = 2s.",
                        "say": "Combine the s terms: s plus s gives two s."
                    },
                    {
                        "tag": "CONSTANTS",
                        "type": "step",
                        "txt": "Constant terms: 8 * 3 = 24. (Eight blocks of 3 add to 24).",
                        "say": "Combine the constants: eight blocks of three multiply to twenty-four."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Grid Sum = 2r + 2s + 24 (or 2(r + s + 12)).",
                        "say": "Therefore, the total sum of the mosaic is two r plus two s plus twenty-four."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s10_mosaic_grid_sum",
                    "title": "3D Mosaic Tile Matrix: Collecting r, s, and 3 Tiles"
                }
            },
            {
                "mode": "SUMMARY",
                "badge": "PART 3 RECAP • GOLDEN RULES",
                "title": "Master Recap: The Rules of Algebraic Simplification",
                "q": "Summary of all properties, rules for like terms, and bracket expansion techniques learned in Parts 1 to 3.",
                "hook": "We have reached the end of Part 3! Let us take twenty seconds to crystallize the fundamental laws of algebra that will guide you through all upcoming exam exercises.",
                "rows": [
                    {
                        "tag": "RULE 1",
                        "type": "step",
                        "txt": "Variable letters represent varying or unknown numbers and obey all arithmetic laws.",
                        "say": "Rule one: variables are letter-numbers that obey every arithmetic law identically to ordinary numbers."
                    },
                    {
                        "tag": "RULE 2",
                        "type": "formula",
                        "txt": "Multiplication sign is omitted between numbers and letters: 5 * x = 5x (number first!).",
                        "say": "Rule two: omit the multiplication cross between a number and a letter, writing five x with the number always first."
                    },
                    {
                        "tag": "RULE 3",
                        "type": "formula",
                        "txt": "Only LIKE terms can combine: 7k - 2k = 5k; but 7k - 2m stays 7k - 2m.",
                        "say": "Rule three: only like terms can combine by adding or subtracting their coefficients."
                    },
                    {
                        "tag": "RULE 4",
                        "type": "formula",
                        "txt": "Distributive Law: a(b + c) = ab + ac; and -(b + c) = -b - c.",
                        "say": "Rule four: the distributive property expands outside multipliers and outside negative signs to every term inside brackets."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Always write down-by-down steps with reasons in brackets to secure 100% marks.",
                        "say": "Always write your solutions down-by-down with clear step labels to guarantee full marks."
                    }
                ],
                "diag": {
                    "type": "ch4_p3_s11_master_recap_cube",
                    "title": "3D Master Summary Cube: 4 Pillars of Elementary Algebra"
                }
            }
        ]
    }
]
