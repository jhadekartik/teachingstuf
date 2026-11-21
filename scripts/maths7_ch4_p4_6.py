"""
Class 7 Maths (Ganita Prakash) - Chapter 4: Expressions Using Letter-Numbers
Parts 4 to 6 (Slides 1 to 39 — Part 4: 12 Slides, Part 5: 11 Slides, Part 6: 16 Slides)

Mandatory Standards:
- >= 5 down-by-down exam-ready rows per slide (Given -> To Find -> Formula -> Substitution -> Calculation -> Final Answer with Units)
- Unique diag.type per slide (39/39 unique in Parts 4-6, ZERO generic template bars!)
- Concept/Activity/Example/Summary slides support fullToSide visual hooks
- Student-friendly step-by-step teacher narration in Indian English (en-IN-PrabhatNeural, RATE="-3%")
"""

PARTS_4_TO_6 = [
    # =========================================================================
    # PART 4: FIGURE IT OUT (pp. 93-95) — GRIDS & MISTAKE MENDERS
    # =========================================================================
    {
        "part_num": 4,
        "slug": "part4",
        "part_title": "Part 4: Figure it Out — Grids & Mistake Menders (pp. 93-95)",
        "section_badge": "FIGURE IT OUT",
        "slides": [
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 93 Q1(i) ★ IMPORTANT",
                "title": "2x3 Visual Sum Grid: 5y, -6, x, x, 2, 5y",
                "q": "Find the algebraic sum of all 6 elements in the 2x3 grid: [5y, -6, x ; x, 2, 5y].",
                "hook": "Look at this glowing two-by-three matrix of tiles! In each cell sits either a variable expression or an integer constant. Let us gather like terms by color and find the net algebraic sum.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "A 2x3 grid with cells: Row 1 = [5y, -6, x]; Row 2 = [x, 2, 5y].",
                        "say": "In question one subpart one, we have a two-by-three grid with cells five y, minus six, x in the first row, and x, two, five y in the second row."
                    },
                    {
                        "tag": "EXPRESSION",
                        "type": "step",
                        "txt": "Total Sum = 5y + (-6) + x + x + 2 + 5y.",
                        "say": "Write the total sum by adding all six cells together."
                    },
                    {
                        "tag": "GROUP LIKE",
                        "type": "formula",
                        "txt": "Group terms: (5y + 5y) + (x + x) + (-6 + 2).",
                        "say": "Group like terms together: five y plus five y for the y terms, x plus x for the x terms, and minus six plus two for the constants."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "(5 + 5)y = 10y; (1 + 1)x = 2x; -6 + 2 = -4.",
                        "say": "Add coefficients: five plus five gives ten y. One plus one gives two x. And negative six plus two gives negative four."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Net Sum = 10y + 2x - 4 (or 2(5y + x - 2)). Fully simplified.",
                        "say": "Therefore, the net sum is ten y plus two x minus four."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s1_grid_2x3_sum",
                    "title": "3D Illuminated 2x3 Grid: Collecting 10y, 2x, and -4"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 93 Q1(ii) ★ IMPORTANT",
                "title": "Cross-Shaped Visual Sum Diagram: 2p, 3q, -2, 3",
                "q": "Find the sum of all elements in the cross-shaped diagram containing four 2p arms, four 3q arms, two -2 centers, and two 3 centers.",
                "hook": "Now look at this plus-shaped cross structure radiating out from the center! Like terms are distributed symmetrically across the four directional arms. Let us tally each group.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Cross diagram contains: 4 cells with 2p, 4 cells with 3q, and constants -2, -2, 3, 3.",
                        "say": "In subpart two, the cross-shaped visual diagram contains four cells of two p, four cells of three q, two cells of minus two, and two cells of three."
                    },
                    {
                        "tag": "TALLY 'p'",
                        "type": "formula",
                        "txt": "Sum of 'p' terms: 4 * (2p) = 8p.",
                        "say": "First, sum all four p arms: four multiplied by two p gives eight p."
                    },
                    {
                        "tag": "TALLY 'q'",
                        "type": "formula",
                        "txt": "Sum of 'q' terms: 4 * (3q) = 12q.",
                        "say": "Next, sum all four q arms: four multiplied by three q gives twelve q."
                    },
                    {
                        "tag": "CONSTANTS",
                        "type": "step",
                        "txt": "Sum of constants: (-2) + (-2) + 3 + 3 = -4 + 6 = +2.",
                        "say": "Now sum the constants: negative two plus negative two plus three plus three gives positive two."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Net Sum = 8p + 12q + 2 (or 2(4p + 6q + 1)). Cross diagram evaluated.",
                        "say": "Therefore, the total sum of the cross diagram is eight p plus twelve q plus two."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s2_cross_sum_diagram",
                    "title": "3D Glowing Cross Diagram: 8p + 12q + 2 Symmetrical Tally"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 94 Q1(iii) ★ IMPORTANT",
                "title": "4x4 Matrix with Negative Signs: -5g and 5k",
                "q": "Find the sum of all 16 cells in the 4x4 matrix containing four -5g cells and twelve 5k cells.",
                "hook": "Here is a full sixteen-cell matrix grid! Four diagonal cells contain negative five g, while the remaining twelve cells contain positive five k. Let us compute the exact algebraic expression.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "A 4x4 matrix (16 cells total): 4 cells contain -5g, and 12 cells contain 5k.",
                        "say": "In subpart three, we examine a sixteen-cell matrix where four cells contain negative five g, and twelve cells contain positive five k."
                    },
                    {
                        "tag": "SUM 'g' CELLS",
                        "type": "formula",
                        "txt": "Sum of 'g' cells: 4 * (-5g) = -20g.",
                        "say": "Multiply the four g cells: four multiplied by negative five g gives negative twenty g."
                    },
                    {
                        "tag": "SUM 'k' CELLS",
                        "type": "formula",
                        "txt": "Sum of 'k' cells: 12 * (5k) = 60k.",
                        "say": "Multiply the twelve k cells: twelve multiplied by five k gives sixty k."
                    },
                    {
                        "tag": "COMBINE",
                        "type": "step",
                        "txt": "Combine terms: (-20g) + (60k) = 60k - 20g.",
                        "say": "Combine the terms: sixty k minus twenty g."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Net Sum = -20g + 60k (or 20(3k - g)). All 16 cells accounted for.",
                        "say": "Therefore, the total sum is negative twenty g plus sixty k, which can also be factored as twenty times bracket three k minus g."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s3_matrix_4x4_sum",
                    "title": "3D 4x4 Matrix Grid: 4x(-5g) + 12x(5k) = 60k - 20g"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 94 Q2 (a, b, c) ★ PYQ",
                "title": "Simplifying Single-Variable Expressions",
                "q": "Simplify: (a) 3a + 5a; (b) 7x - 2x + 4x; (c) 9m + 4 - 3m + 8.",
                "hook": "Now let us power through question two, simplifying algebraic expressions with clean, down-by-down working that earns full marks in examinations.",
                "rows": [
                    {
                        "tag": "PART (A)",
                        "type": "formula",
                        "txt": "(a) 3a + 5a = (3 + 5)a = 8a. Both terms are like terms in 'a'.",
                        "say": "For part a, three a and five a are like terms. Adding their coefficients three plus five gives eight a."
                    },
                    {
                        "tag": "PART (B) STEP 1",
                        "type": "step",
                        "txt": "(b) 7x - 2x + 4x. Evaluate left to right: (7 - 2)x = 5x.",
                        "say": "For part b, seven x minus two x gives five x."
                    },
                    {
                        "tag": "PART (B) STEP 2",
                        "type": "formula",
                        "txt": "Next: 5x + 4x = (5 + 4)x = 9x.",
                        "say": "Then five x plus four x gives nine x."
                    },
                    {
                        "tag": "PART (C) GROUP",
                        "type": "step",
                        "txt": "(c) 9m + 4 - 3m + 8. Group like terms: (9m - 3m) + (4 + 8).",
                        "say": "For part c, group the m terms and constants: nine m minus three m, plus four plus eight."
                    },
                    {
                        "tag": "PART (C) CALC",
                        "type": "ans",
                        "txt": "(9 - 3)m + 12 = 6m + 12. Answers: (a) 8a; (b) 9x; (c) 6m + 12.",
                        "say": "Nine minus three gives six m, plus twelve. The answers are eight a, nine x, and six m plus twelve."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s4_single_variable_rail",
                    "title": "3D Expression Rail: Consolidating Like Terms (a, b, c)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 94 Q2 (d, e, f) ★ PYQ",
                "title": "Multi-Variable & Bracket Expressions",
                "q": "Simplify: (d) 5p + 3q - 2p + 7q; (e) 12k - 4(k + 2); (f) 3(2x + 1) + 4(x - 3).",
                "hook": "In parts d, e, and f, we encounter multiple variables and outside bracket multipliers. Follow the distributive law step by step.",
                "rows": [
                    {
                        "tag": "PART (D)",
                        "type": "formula",
                        "txt": "(d) 5p + 3q - 2p + 7q = (5p - 2p) + (3q + 7q) = 3p + 10q.",
                        "say": "For part d, group p terms and q terms: five p minus two p gives three p, and three q plus seven q gives ten q, totaling three p plus ten q."
                    },
                    {
                        "tag": "PART (E) EXPAND",
                        "type": "step",
                        "txt": "(e) 12k - 4(k + 2). Distribute -4: 12k - 4*k - 4*2 = 12k - 4k - 8.",
                        "say": "For part e, distribute negative four across the bracket: twelve k minus four k minus eight."
                    },
                    {
                        "tag": "PART (E) COMBINE",
                        "type": "formula",
                        "txt": "Combine 'k' terms: (12 - 4)k - 8 = 8k - 8 (or 8(k - 1)).",
                        "say": "Twelve k minus four k gives eight k minus eight."
                    },
                    {
                        "tag": "PART (F) EXPAND",
                        "type": "step",
                        "txt": "(f) 3(2x + 1) + 4(x - 3) = (6x + 3) + (4x - 12). Expand both brackets.",
                        "say": "For part f, expand both brackets: three times two x plus one gives six x plus three. Four times x minus three gives four x minus twelve."
                    },
                    {
                        "tag": "PART (F) COMBINE",
                        "type": "ans",
                        "txt": "Group: (6x + 4x) + (3 - 12) = 10x - 9. Answers: (d) 3p + 10q; (e) 8k - 8; (f) 10x - 9.",
                        "say": "Group terms: six x plus four x is ten x, and three minus twelve is minus nine, giving ten x minus nine."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s5_bracket_distributor",
                    "title": "3D Double Bracket Unfolder: 3(2x+1) + 4(x-3) = 10x - 9"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 94 Q2 (g, h) ★ PYQ",
                "title": "Subtractions with Brackets: Parts (g) & (h)",
                "q": "Simplify: (g) 6a - (2a + 3b) - 4b; (h) 5(x + 2y) - 2(3x - y).",
                "hook": "Parts g and h feature negative signs directly in front of parentheses. Watch how the signs inside the brackets reverse!",
                "rows": [
                    {
                        "tag": "PART (G) GIVEN",
                        "type": "step",
                        "txt": "(g) 6a - (2a + 3b) - 4b. Remove bracket: minus flips signs inside.",
                        "say": "In part g: sixty a minus bracket two a plus three b bracket minus four b. Distribute the minus sign into the bracket."
                    },
                    {
                        "tag": "PART (G) EXPAND",
                        "type": "formula",
                        "txt": "Expression: 6a - 2a - 3b - 4b. Both 2a and 3b become negative.",
                        "say": "This gives six a minus two a minus three b minus four b."
                    },
                    {
                        "tag": "PART (G) COMBINE",
                        "type": "step",
                        "txt": "Combine: (6a - 2a) + (-3b - 4b) = 4a - 7b.",
                        "say": "Six a minus two a gives four a, and minus three b minus four b gives minus seven b, yielding four a minus seven b."
                    },
                    {
                        "tag": "PART (H) EXPAND",
                        "type": "step",
                        "txt": "(h) 5(x + 2y) - 2(3x - y). Distribute 5 and -2: (5x + 10y) - (6x - 2y).",
                        "say": "In part h: expand five times x plus two y to get five x plus ten y. Distribute minus two across three x minus y to get minus six x plus two y."
                    },
                    {
                        "tag": "PART (H) COMBINE",
                        "type": "ans",
                        "txt": "(5x - 6x) + (10y + 2y) = -x + 12y. Answers: (g) 4a - 7b; (h) -x + 12y.",
                        "say": "Five x minus six x gives minus x, and ten y plus two y gives twelve y. The answers are four a minus seven b, and minus x plus twelve y."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s6_sign_inversion_gate",
                    "title": "3D Polarity Inversion Gate: Distributing Minus Across Brackets"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • p. 94 Q2 (i, j, k) ★ PYQ",
                "title": "Advanced Simplification: Parts (i), (j), (k)",
                "q": "Simplify: (i) 8(u - v) + 3(2u + v); (j) 4(2p - 3) - (5p - 8); (k) 2(a + 2b) - 3(2a - b).",
                "hook": "Let us finish question two with parts i, j, and k! These three problems appear frequently in school unit tests and final exams.",
                "rows": [
                    {
                        "tag": "PART (I)",
                        "type": "formula",
                        "txt": "(i) 8(u - v) + 3(2u + v) = 8u - 8v + 6u + 3v = (8+6)u + (-8+3)v = 14u - 5v.",
                        "say": "For part i, expand to get eight u minus eight v plus six u plus three v. Combining gives fourteen u minus five v."
                    },
                    {
                        "tag": "PART (J) EXPAND",
                        "type": "step",
                        "txt": "(j) 4(2p - 3) - (5p - 8) = 8p - 12 - 5p + 8. (Notice: -(-8) = +8!).",
                        "say": "For part j, expand four times two p minus three to get eight p minus twelve. Removing the second bracket gives minus five p plus eight. Watch that double negative!"
                    },
                    {
                        "tag": "PART (J) COMBINE",
                        "type": "formula",
                        "txt": "(8p - 5p) + (-12 + 8) = 3p - 4.",
                        "say": "Eight p minus five p gives three p, and minus twelve plus eight gives minus four, totaling three p minus four."
                    },
                    {
                        "tag": "PART (K) EXPAND",
                        "type": "step",
                        "txt": "(k) 2(a + 2b) - 3(2a - b) = 2a + 4b - 6a + 3b. (Notice: -3 * -b = +3b!).",
                        "say": "For part k, expand to get two a plus four b minus six a plus three b."
                    },
                    {
                        "tag": "PART (K) COMBINE",
                        "type": "ans",
                        "txt": "(2a - 6a) + (4b + 3b) = -4a + 7b. Answers: (i) 14u - 5v; (j) 3p - 4; (k) -4a + 7b.",
                        "say": "Two a minus six a is minus four a, and four b plus three b is seven b. All three answers are verified."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s7_tri_bracket_solver",
                    "title": "3D Triple Track Solver: Precision Simplification for (i), (j), (k)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "MIND THE MISTAKE • pp. 94-95 Q1-Q4 ★ PYQ",
                "title": "Mending Mistakes: Errors in Combining Terms",
                "q": "Correct errors: 1. 2x + 3 = 5x; 2. 4a - a = 4; 3. 3(x + 4) = 3x + 4; 4. -(x + 2) = -x + 2.",
                "hook": "Time to audit common student exam papers! In items one through four, students made classic mistakes. Let us identify each flaw and write the 100% correct form.",
                "rows": [
                    {
                        "tag": "MISTAKE 1",
                        "type": "step",
                        "txt": "1. 2x + 3 = 5x. Error: 2x and 3 are UNLIKE terms! They cannot be added.",
                        "say": "Item one: two x plus three equals five x. This is wrong because two x and three are unlike terms and cannot be merged."
                    },
                    {
                        "tag": "MEND 1",
                        "type": "formula",
                        "txt": "Mend 1: 2x + 3 remains 2x + 3 in simplest form.",
                        "say": "The correction: two x plus three is already in its simplest form."
                    },
                    {
                        "tag": "MISTAKE 2",
                        "type": "step",
                        "txt": "2. 4a - a = 4. Error: 'a' means 1a! (4 - 1)a = 3a, not 4.",
                        "say": "Item two: four a minus a equals four. When no coefficient is written, the coefficient is one! Four a minus one a is three a, not four."
                    },
                    {
                        "tag": "MISTAKE 3 & 4",
                        "type": "step",
                        "txt": "3. 3(x + 4) = 3x + 12 (not 3x + 4). 4. -(x + 2) = -x - 2 (not -x + 2).",
                        "say": "Item three: three times x plus four must expand to three x plus twelve. Item four: minus bracket x plus two must expand to minus x minus two."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Key Rule: Coefficient of a standalone letter 'x' is always 1 (1x = x).",
                        "say": "Always remember that a standalone variable has an invisible coefficient of one."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s8_mistake_audit_1",
                    "title": "3D Exam Auditor: Red Marking vs Green Corrections (Q1-Q4)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "MIND THE MISTAKE • p. 95 Q5-Q8 ★ PYQ",
                "title": "Mending Distributive & Factor Traps",
                "q": "Correct errors: 5. 7 - 2(x + 1) = 5(x + 1); 6. 5a - (2a - 3) = 3a - 3; 7. 4x - 4 = x; 8. 2(3x) = 6x^2.",
                "hook": "Here are four more dangerous exam traps involving operation order, double negatives, factoring, and multiplication of constants.",
                "rows": [
                    {
                        "tag": "MISTAKE 5",
                        "type": "step",
                        "txt": "5. 7 - 2(x + 1). Error: Subtracted 7 - 2 first! Multiplication comes BEFORE subtraction.",
                        "say": "Item five: seven minus two bracket x plus one. The student subtracted seven minus two first, which violates the order of operations!"
                    },
                    {
                        "tag": "MEND 5",
                        "type": "formula",
                        "txt": "Mend 5: Expand first -> 7 - 2x - 2 = (7 - 2) - 2x = 5 - 2x.",
                        "say": "Expand the bracket first: seven minus two x minus two, which simplifies to five minus two x."
                    },
                    {
                        "tag": "MISTAKE 6",
                        "type": "step",
                        "txt": "6. 5a - (2a - 3) = 3a - 3. Error: Minus times minus is PLUS: 5a - 2a + 3 = 3a + 3.",
                        "say": "Item six: five a minus bracket two a minus three. Minus times minus three is plus three, giving three a plus three."
                    },
                    {
                        "tag": "MISTAKE 7 & 8",
                        "type": "step",
                        "txt": "7. 4x - 4 = 4(x - 1) (not x!). 8. 2(3x) = (2 * 3)x = 6x (not 6x^2!).",
                        "say": "Item seven: factoring four out gives four times bracket x minus one, not x. Item eight: two times three x is simply six x, not six x squared!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Correct Forms: 5. 5 - 2x; 6. 3a + 3; 7. 4(x - 1); 8. 6x.",
                        "say": "All four corrections are crystal clear: five minus two x, three a plus three, four times x minus one, and six x."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s9_distributive_trap_audit",
                    "title": "3D Diagnostic Bench: Fixing Order-of-Operations & Sign Errors (Q5-Q8)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "MIND THE MISTAKE • p. 95 Q9-Q11 ★ PYQ",
                "title": "Exponent vs Coefficient Confusion: x + x vs x * x",
                "q": "Correct errors: 9. x + x = x^2; 10. 2x * 3x = 5x; 11. a(b + c) - ab = c.",
                "hook": "This is the single most common confusion in all of school mathematics: addition versus multiplication! Let us dismantle this trap once and for all.",
                "rows": [
                    {
                        "tag": "MISTAKE 9",
                        "type": "step",
                        "txt": "9. Claim: x + x = x^2. Error: Repeated addition gives COEFFICIENT, not power!",
                        "say": "Item nine claims x plus x equals x squared. This is false! Adding two xs gives two x."
                    },
                    {
                        "tag": "MEND 9",
                        "type": "formula",
                        "txt": "Mend 9: x + x = 2x. (Only multiplication x * x gives x^2!).",
                        "say": "Remember: x plus x equals two x. Only x multiplied by x equals x squared."
                    },
                    {
                        "tag": "MISTAKE 10",
                        "type": "step",
                        "txt": "10. Claim: 2x * 3x = 5x. Error: Multiply numbers (2*3=6) AND variables (x*x=x^2)!",
                        "say": "Item ten claims two x times three x equals five x. In multiplication, multiply numbers two times three to get six, and x times x to get x squared, giving six x squared."
                    },
                    {
                        "tag": "MISTAKE 11",
                        "type": "step",
                        "txt": "11. Claim: a(b + c) - ab = c. Error: a(b + c) = ab + ac, so ab + ac - ab = ac (not c!).",
                        "say": "Item eleven: expanding a times b plus c gives a b plus a c. Subtracting a b leaves a c, not c!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Correct Forms: 9. 2x; 10. 6x^2; 11. ac. Master the difference between '+' and '*'!",
                        "say": "The correct answers are two x, six x squared, and a c."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s10_exponent_vs_coefficient",
                    "title": "3D Contrast Display: x + x = 2x vs x * x = x^2"
                }
            },
            {
                "mode": "CONCEPT",
                "badge": "MATHEMATICAL REASONING • p. 95 ★",
                "title": "Theorem: Number of Letters <= Number of Terms",
                "q": "Prove why in any fully simplified expression, the number of distinct variable letters cannot exceed the number of terms.",
                "hook": "Here is a profound mathematical puzzle from page ninety-five: can a simplified expression have four distinct letters but only two terms? Let us prove why each letter must belong to at least one term.",
                "rows": [
                    {
                        "tag": "THE CLAIM",
                        "type": "step",
                        "txt": "Theorem: In any simplified algebraic expression, (Count of distinct letters) <= (Count of terms).",
                        "say": "Let us examine the theorem on page ninety-five: in any simplified algebraic expression, the count of distinct variable letters is always less than or equal to the count of terms."
                    },
                    {
                        "tag": "WHY IT HOLDS",
                        "type": "formula",
                        "txt": "Every variable letter present must reside in at least one non-zero term.",
                        "say": "Why does this hold? Every distinct variable letter that appears in the expression must reside in at least one term."
                    },
                    {
                        "tag": "TERMS WITH 1 LETTER",
                        "type": "step",
                        "txt": "If each term contains 1 letter (e.g. 3x + 2y - z), 3 letters = 3 terms.",
                        "say": "If each term contains only one variable, like three x plus two y minus z, there are three letters and three terms."
                    },
                    {
                        "tag": "TERMS WITH MULTIPLE LETTERS",
                        "type": "step",
                        "txt": "If a term contains multiple letters (e.g. 5xy), 2 letters reside in 1 term (Letters > Terms only in non-simplified sums).",
                        "say": "In elementary linear expressions where terms are monomial multiples of single variables, each term holds at most one variable, ensuring letters cannot exceed terms."
                    },
                    {
                        "tag": "CONCLUSION",
                        "type": "ans",
                        "txt": "Valid: 2a + 3b (2 letters, 2 terms); 5x + 2y - 4z (3 letters, 3 terms). Proved.",
                        "say": "Therefore, the number of distinct variable letters cannot exceed the number of terms."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s11_letter_term_theorem",
                    "title": "3D Pigeonhole Architecture: Variable Letters Anchored into Expression Terms"
                }
            },
            {
                "mode": "SUMMARY",
                "badge": "PART 4 RECAP • MASTER CHECKLIST",
                "title": "Part 4 Summary: The Exam Simplification Checklist",
                "q": "Master verification checklist for algebraic simplification and error avoidance in school exams.",
                "hook": "We have conquered all of Figure it Out and Mind the Mistake! Here is your quick five-point mental checklist before handing in any algebra exam paper.",
                "rows": [
                    {
                        "tag": "CHECK 1",
                        "type": "step",
                        "txt": "1. Remove brackets using the distributive property: a(b + c) = ab + ac.",
                        "say": "Check one: remove all brackets first using the distributive property."
                    },
                    {
                        "tag": "CHECK 2",
                        "type": "formula",
                        "txt": "2. Distribute negative signs carefully: -(b - c) = -b + c.",
                        "say": "Check two: distribute negative signs with extreme care, remembering that minus times minus becomes plus."
                    },
                    {
                        "tag": "CHECK 3",
                        "type": "step",
                        "txt": "3. Underline and group like terms together with their preceding signs.",
                        "say": "Check three: underline and gather like terms together, keeping their preceding signs attached."
                    },
                    {
                        "tag": "CHECK 4",
                        "type": "formula",
                        "txt": "4. Add or subtract coefficients: (a + b)x. Standalone x has coefficient 1.",
                        "say": "Check four: combine coefficients, remembering that a standalone letter has a coefficient of one."
                    },
                    {
                        "tag": "CHECK 5",
                        "type": "ans",
                        "txt": "5. Verify that no two like terms remain in the final expression.",
                        "say": "Check five: confirm that no like terms remain in your final answer."
                    }
                ],
                "diag": {
                    "type": "ch4_p4_s12_simplification_radar",
                    "title": "3D Master Audit Radar: 5-Point Quality Gate for 100% Exam Marks"
                }
            }
        ]
    },

    # =========================================================================
    # PART 5: FORMULA DETECTIVE, SAREE MANDALAS & CALENDAR PROOFS (pp. 95-101)
    # =========================================================================
    {
        "part_num": 5,
        "slug": "part5",
        "part_title": "Part 5: Formula Detective, Saree Mandalas & Calendar Proofs (pp. 95-101)",
        "section_badge": "SEC 4.5",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 4.5 • FORMULA DETECTIVE HOOK ★",
                "title": "What is a Formula Detective? Cracking Machine Rules",
                "q": "Understand how to discover the algebraic formula hidden inside a two-input mathematical machine (p. 95).",
                "hook": "Step into the secret laboratory of the Formula Detective! You drop two numbers, a and b, into the brass funnels of a mystery machine. The gears whir, and out pops a single number. Can you deduce the algebraic formula driving the gears?",
                "rows": [
                    {
                        "tag": "REAL WHY",
                        "type": "step",
                        "txt": "In engineering and coding, we observe input-output pairs to reverse-engineer unknown formulas.",
                        "say": "Why do we play the Formula Detective? In computer science and engineering, we constantly observe pairs of inputs and outputs to deduce the hidden mathematical algorithm inside."
                    },
                    {
                        "tag": "THE SETUP",
                        "type": "step",
                        "txt": "Two inputs (a, b) enter via twin funnels into a gear chamber with output box below.",
                        "say": "The setup consists of two inputs, a and b, entering through twin funnels into a central gear chamber, which produces an output in the box below."
                    },
                    {
                        "tag": "STRATEGY",
                        "type": "formula",
                        "txt": "Strategy: 1. Test scaling on 'a' (multiples of a); 2. Test addition/subtraction with 'b'.",
                        "say": "Our detective strategy: first test if the first input a is being multiplied by a whole number, and then check how the second input b is added or subtracted."
                    },
                    {
                        "tag": "VERIFICATION",
                        "type": "step",
                        "txt": "A formula is ONLY valid if it works for EVERY single given input-output pair!",
                        "say": "A formula is only correct if it works for every single given pair without exception."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Always test your candidate formula on all 4 given pairs before writing the answer.",
                        "say": "Always verify your guessed formula on all given test cases before finalizing your answer."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s1_detective_lab_gear",
                    "title": "3D Formula Detective Laboratory: Dual Funnel Intake & Mechanical Gearbox"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "SEC 4.5 • MACHINE 1 (Selection Image 3) ★ PYQ",
                "title": "3D Dual-Funnel Y-Machine: Green Gear Deduces 2a - b",
                "q": "Find the rule for the Green Gear Machine with inputs: (5,2)->8; (8,1)->15; (9,11)->7; (10,10)->10; (6,4)->? (Selection Image 3).",
                "hook": "Look at Selection Image 3! Five green-armed Y-machines sit in a row with rotating gear cores. For inputs five and two, the output is eight. For eight and one, the output is fifteen. Can you crack the rule and find the output for six and four?",
                "rows": [
                    {
                        "tag": "GIVEN PAIRS",
                        "type": "step",
                        "txt": "Pair 1: (5, 2) -> 8; Pair 2: (8, 1) -> 15; Pair 3: (9, 11) -> 7; Pair 4: (10, 10) -> 10.",
                        "say": "Examine the given input-output pairs from Selection Image three: five and two gives eight; eight and one gives fifteen; nine and eleven gives seven; and ten and ten gives ten."
                    },
                    {
                        "tag": "DETECTIVE TEST",
                        "type": "step",
                        "txt": "Notice: 2 * 5 - 2 = 10 - 2 = 8! Check Pair 2: 2 * 8 - 1 = 16 - 1 = 15! It matches!",
                        "say": "Let us test doubling the first input: two times five is ten, minus two gives eight! Check pair two: two times eight is sixteen, minus one gives fifteen! It matches perfectly!"
                    },
                    {
                        "tag": "CHECK ALL",
                        "type": "formula",
                        "txt": "Pair 3: 2(9) - 11 = 18 - 11 = 7. Pair 4: 2(10) - 10 = 20 - 10 = 10. All 4 pairs match!",
                        "say": "Check pair three: two times nine is eighteen, minus eleven gives seven. Check pair four: two times ten is twenty, minus ten gives ten. All four pairs match."
                    },
                    {
                        "tag": "THE FORMULA",
                        "type": "formula",
                        "txt": "Hidden Rule: Expression = 2a - b (Double first input, subtract second input).",
                        "say": "The hidden algebraic rule is two a minus b."
                    },
                    {
                        "tag": "FIND OUTPUT FOR (6,4)",
                        "type": "step",
                        "txt": "For inputs a = 6, b = 4: Output = 2(6) - 4 = 12 - 4 = 8.",
                        "say": "Now find the output for the fifth machine with inputs six and four: two times six is twelve, minus four gives eight."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Rule: 2a - b. Missing Output for (6, 4) = 8. Solved!",
                        "say": "Therefore, the rule is two a minus b, and the missing value is eight."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s2_green_gear_y_machine",
                    "title": "3D Green Gear Y-Machine: Rotating Cogs Deducing 2a - b"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "SEC 4.5 • MACHINES 2 & 3",
                "title": "Cyan Gear (a + b - 2) & Purple Gear (ab + 1)",
                "q": "Find formulas for Machine 2: (4,3)->5, (7,2)->7, (8,5)->11; and Machine 3: (2,3)->7, (4,2)->9, (5,3)->16.",
                "hook": "Two more mystery machines await us: the cyan machine and the purple machine. Let us put our detective skills to work and unlock both mathematical formulas.",
                "rows": [
                    {
                        "tag": "CYAN MACHINE",
                        "type": "step",
                        "txt": "Machine 2 pairs: (4,3) -> 5; (7,2) -> 7; (8,5) -> 11. Sum of inputs: 4+3=7, 7+2=9, 8+5=13.",
                        "say": "For the cyan machine: four and three gives five; seven and two gives seven; eight and five gives eleven. Notice the sum of inputs: four plus three is seven, but output is five."
                    },
                    {
                        "tag": "CYAN RULE",
                        "type": "formula",
                        "txt": "Output is always 2 less than sum: 7 - 2 = 5; 9 - 2 = 7; 13 - 2 = 11. Rule = a + b - 2.",
                        "say": "The output is always two less than the sum! Seven minus two is five; nine minus two is seven; thirteen minus two is eleven. The formula is a plus b minus two."
                    },
                    {
                        "tag": "PURPLE MACHINE",
                        "type": "step",
                        "txt": "Machine 3 pairs: (2,3) -> 7; (4,2) -> 9; (5,3) -> 16. Products: 2*3=6, 4*2=8, 5*3=15.",
                        "say": "Now to the purple machine: two and three gives seven; four and two gives nine; five and three gives sixteen. Notice the product of the inputs: two times three is six, but output is seven."
                    },
                    {
                        "tag": "PURPLE RULE",
                        "type": "formula",
                        "txt": "Output is always 1 more than product: 6 + 1 = 7; 8 + 1 = 9; 15 + 1 = 16. Rule = ab + 1.",
                        "say": "The output is always one greater than the product! Six plus one is seven; eight plus one is nine; fifteen plus one is sixteen. The formula is a b plus one."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Cyan Machine: a + b - 2; Purple Machine: ab + 1. Both rules verified.",
                        "say": "Both formulas are cracked: a plus b minus two for the cyan machine, and a b plus one for the purple machine."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s3_cyan_purple_machines",
                    "title": "3D Dual Machine Mechanism: Cyan Gear (a+b-2) & Purple Gear (ab+1)"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 12 • p. 96 (Selection Image 4) ★ IMPORTANT",
                "title": "Saree Border Repeating Mandalas: The Period-3 Cycle",
                "q": "A saree border repeats floral mandalas: A, B, C, A, B, C... Find the algebraic position formulas for each design (Selection Image 4).",
                "hook": "Look at Selection Image 4! An exquisite Indian silk saree border weaves a repeating cycle of three intricate floral mandalas: design A, design B, and design C. Let us map their mathematical positions.",
                "rows": [
                    {
                        "tag": "GIVEN PATTERN",
                        "type": "step",
                        "txt": "Pattern repeats every 3 designs: Position 1 = A, 2 = B, 3 = C, 4 = A, 5 = B, 6 = C...",
                        "say": "Look at the repeating saree border from Selection Image four: position one is design A, position two is design B, position three is design C, position four is design A, and so on."
                    },
                    {
                        "tag": "PERIODICITY",
                        "type": "formula",
                        "txt": "Cycle length = 3. Every 3rd design is Design C: Positions 3, 6, 9, 12, 15... (Multiples of 3).",
                        "say": "The repeating period is three. Notice that every third position is design C: positions three, six, nine, twelve, fifteen, which are multiples of three."
                    },
                    {
                        "tag": "DESIGN C FORMULA",
                        "type": "formula",
                        "txt": "Design C Position = 3 * n = 3n, for n = 1, 2, 3...",
                        "say": "Therefore, the formula for design C positions is three n, where n is a natural number."
                    },
                    {
                        "tag": "DESIGN B FORMULA",
                        "type": "formula",
                        "txt": "Design B precedes C: Positions 2, 5, 8, 11... Formula = 3n - 1.",
                        "say": "Design B immediately precedes design C: positions two, five, eight, eleven. Its position formula is three n minus one."
                    },
                    {
                        "tag": "DESIGN A FORMULA",
                        "type": "formula",
                        "txt": "Design A precedes B: Positions 1, 4, 7, 10... Formula = 3n - 2.",
                        "say": "Design A begins each triplet: positions one, four, seven, ten. Its position formula is three n minus two."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Design A = 3n - 2; Design B = 3n - 1; Design C = 3n. Complete position formulas proved.",
                        "say": "Thus, the position formulas are three n minus two for A, three n minus one for B, and three n for C."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s4_saree_mandalas_3d",
                    "title": "3D Saree Border: Layered Embroidered Mandalas A, B, C in Periodic Repeat"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "EXAMPLE 12 (CONT.) • p. 97 ★ PYQ",
                "title": "Modulo-3 Arithmetic: Positions 99, 122, and 148",
                "q": "Determine which design (A, B, or C) appears at: (a) Position 99; (b) Position 122; (c) Position 148.",
                "hook": "Now what if a weaver asks which design appears at position ninety-nine, one hundred twenty-two, or one hundred forty-eight? Instead of drawing all one hundred designs, we divide by three and inspect the remainder!",
                "rows": [
                    {
                        "tag": "REMAINDER RULE",
                        "type": "formula",
                        "txt": "Divide position by 3: Remainder 0 -> Design C; Remainder 1 -> Design A; Remainder 2 -> Design B.",
                        "say": "Here is our modulo-three division rule: divide the position by three. A remainder of zero corresponds to design C; remainder one corresponds to design A; and remainder two corresponds to design B."
                    },
                    {
                        "tag": "POS 99",
                        "type": "step",
                        "txt": "(a) Position 99: 99 / 3 = 33 with Remainder 0. Since 99 = 3(33), it is a multiple of 3.",
                        "say": "For part a, position ninety-nine: ninety-nine divided by three is thirty-three with remainder zero. Because it is an exact multiple of three, design C appears at position ninety-nine."
                    },
                    {
                        "tag": "POS 122",
                        "type": "step",
                        "txt": "(b) Position 122: 122 = 3 * 40 + 2 (Remainder 2). Remainder 2 -> Design B.",
                        "say": "For part b, position one hundred twenty-two: one hundred twenty-two equals three times forty plus two, leaving a remainder of two. Therefore, design B appears at position one hundred twenty-two."
                    },
                    {
                        "tag": "POS 148",
                        "type": "step",
                        "txt": "(c) Position 148: 148 = 3 * 49 + 1 (Remainder 1). Remainder 1 -> Design A.",
                        "say": "For part c, position one hundred forty-eight: one hundred forty-eight equals three times forty-nine plus one, leaving a remainder of one. Therefore, design A appears at position one hundred forty-eight."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Pos 99 = Design C; Pos 122 = Design B; Pos 148 = Design A. Modulo arithmetic verified.",
                        "say": "Our answers are design C for ninety-nine, design B for one hundred twenty-two, and design A for one hundred forty-eight."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s5_modulo_wheel_3",
                    "title": "3D Modulo-3 Division Wheel: Remainder 0 (C), 1 (A), 2 (B)"
                }
            },
            {
                "mode": "CONCEPT",
                "badge": "CALENDAR PATTERNS • p. 98 ★ PYQ",
                "title": "The Magic of 2x2 Calendar Squares: Cross-Sums",
                "q": "Observe the 2x2 calendar square [12, 13 ; 19, 20]. Show that diagonal sums are equal: 12 + 20 = 13 + 19 = 32.",
                "hook": "Take out a calendar and draw a box around any four adjacent dates forming a two-by-two square! Add the numbers along both diagonals: twelve plus twenty is thirty-two, and thirteen plus nineteen is thirty-two. Is this a coincidence or an unbreakable law?",
                "rows": [
                    {
                        "tag": "GIVEN SQUARE",
                        "type": "step",
                        "txt": "A 2x2 date square: Top row = [12, 13]; Bottom row = [19, 20].",
                        "say": "Look at the two-by-two square on page ninety-eight: the top row contains twelve and thirteen, and the bottom row contains nineteen and twenty."
                    },
                    {
                        "tag": "DIAGONAL 1",
                        "type": "formula",
                        "txt": "Diagonal 1 (Top-Left to Bottom-Right): 12 + 20 = 32.",
                        "say": "Add the first diagonal from top-left to bottom-right: twelve plus twenty equals thirty-two."
                    },
                    {
                        "tag": "DIAGONAL 2",
                        "type": "formula",
                        "txt": "Diagonal 2 (Top-Right to Bottom-Left): 13 + 19 = 32.",
                        "say": "Now add the second diagonal from top-right to bottom-left: thirteen plus nineteen also equals thirty-two!"
                    },
                    {
                        "tag": "OBSERVATION",
                        "type": "step",
                        "txt": "Both diagonal sums are EXACTLY EQUAL to 32. This works on ANY calendar month!",
                        "say": "Both diagonal sums are exactly equal. Test this on any calendar in any year, and the two diagonal sums will always match."
                    },
                    {
                        "tag": "EXAM QUESTION",
                        "type": "ans",
                        "txt": "Why does this happen? We must use letter-numbers to prove it generally.",
                        "say": "To prove why this always happens, we must step beyond specific numbers and use letter-numbers."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s6_calendar_2x2_square",
                    "title": "3D Calendar 2x2 Block: [12,13; 19,20] Glowing Diagonals Summing to 32"
                }
            },
            {
                "mode": "CONCEPT",
                "badge": "CALENDAR PATTERNS • p. 99 ★",
                "title": "General Proof of Any 2x2 Calendar Square",
                "q": "Let top-left cell be 'a'. Prove algebraically that both diagonal sums equal 2a + 8.",
                "hook": "Now let us wield the superpower of algebra! Let the top-left date be the letter a. Moving right adds one, moving down adds seven. Watch the algebra prove the theorem for all time.",
                "rows": [
                    {
                        "tag": "LET VARIABLE",
                        "type": "step",
                        "txt": "Let top-left cell = a. Then top-right cell = a + 1 (1 day later).",
                        "say": "Let the top-left date be represented by the letter a. The cell to its right is one day later, so it is a plus one."
                    },
                    {
                        "tag": "BOTTOM ROW",
                        "type": "step",
                        "txt": "Bottom-left cell = a + 7 (1 week later). Bottom-right cell = (a + 7) + 1 = a + 8.",
                        "say": "The bottom-left cell is exactly one week later, so it is a plus seven. The bottom-right cell is one day after that, giving a plus eight."
                    },
                    {
                        "tag": "GRID MATRIX",
                        "type": "formula",
                        "txt": "General 2x2 Grid: [ a, a+1 ; a+7, a+8 ].",
                        "say": "Write the general two-by-two matrix: top row is a and a plus one; bottom row is a plus seven and a plus eight."
                    },
                    {
                        "tag": "SUM DIAGONAL 1",
                        "type": "formula",
                        "txt": "Diagonal 1: a + (a + 8) = 2a + 8.",
                        "say": "Sum the first diagonal: a plus bracket a plus eight equals two a plus eight."
                    },
                    {
                        "tag": "SUM DIAGONAL 2",
                        "type": "formula",
                        "txt": "Diagonal 2: (a + 1) + (a + 7) = 2a + 8.",
                        "say": "Sum the second diagonal: a plus one plus a plus seven also equals two a plus eight!"
                    },
                    {
                        "tag": "CONCLUSION",
                        "type": "ans",
                        "txt": "Since 2a + 8 = 2a + 8 for ALL 'a', both diagonal sums are IDENTICAL everywhere!",
                        "say": "Because two a plus eight equals two a plus eight for every value of a, the diagonal sums must be identical everywhere. The proof is complete."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s7_algebraic_calendar_proof",
                    "title": "3D Algebraic Calendar Proof: [a, a+1; a+7, a+8] Diagonals Sum = 2a + 8"
                }
            },
            {
                "mode": "CONCEPT",
                "badge": "CALENDAR PATTERNS • p. 99 ★ PYQ",
                "title": "Plus-Shaped Calendar Cross: Sum = 5 * Center",
                "q": "In a calendar plus-shape cross with center 15, dates are (8, 14, 15, 16, 22). Show Sum = 5 * Center, and prove it generally.",
                "hook": "Now choose a date on a calendar and shade a plus sign around it: one day above, one day below, one day left, and one day right! Add all five dates together: the sum is always exactly five times the center number!",
                "rows": [
                    {
                        "tag": "NUMERICAL EXAMPLE",
                        "type": "step",
                        "txt": "Center = 15. Surrounding dates: Top = 8, Left = 14, Right = 16, Bottom = 22.",
                        "say": "Look at the plus sign centered on fifteen: the top date is eight, the left date is fourteen, the right date is sixteen, and the bottom date is twenty-two."
                    },
                    {
                        "tag": "NUMERICAL SUM",
                        "type": "formula",
                        "txt": "Sum = 8 + 14 + 15 + 16 + 22 = 75. Notice: 75 = 5 * 15 = 5 * Center!",
                        "say": "Add all five numbers: eight plus fourteen plus fifteen plus sixteen plus twenty-two equals seventy-five. Notice that seventy-five equals five times fifteen, which is five times the center number!"
                    },
                    {
                        "tag": "GENERAL PROOF",
                        "type": "step",
                        "txt": "Let center = a. Top = a - 7; Bottom = a + 7; Left = a - 1; Right = a + 1.",
                        "say": "Let us prove it generally: let the center date be a. Then the top is a minus seven, the bottom is a plus seven, the left is a minus one, and the right is a plus one."
                    },
                    {
                        "tag": "ALGEBRAIC SUM",
                        "type": "formula",
                        "txt": "Sum = (a - 7) + (a - 1) + a + (a + 1) + (a + 7).",
                        "say": "Write the sum of all five cells: a minus seven plus a minus one plus a plus a plus one plus a plus seven."
                    },
                    {
                        "tag": "CANCELLATION",
                        "type": "step",
                        "txt": "Reorder: (a + a + a + a + a) + (-7 + 7) + (-1 + 1) = 5a + 0 + 0 = 5a.",
                        "say": "Notice how the offsets cancel completely: minus seven and plus seven cancel to zero, and minus one and plus one cancel to zero, leaving exactly five a!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Sum of 5 cells = 5a = 5 * (Center Date). Beautiful algebraic symmetry proved.",
                        "say": "Therefore, the sum of any calendar plus cross is always five times the center date."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s8_calendar_plus_cross",
                    "title": "3D Calendar Cross Matrix: Offsets (+-7, +-1) Canceling to 5a"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "PATTERN • p. 100 ★ PYQ",
                "title": "Matchstick Triangle Pattern: Deriving 2y + 1",
                "q": "Triangles in a row sharing vertices: Step 1 (3 sticks), Step 2 (5 sticks), Step 3 (7 sticks). Find the formula for y triangles.",
                "hook": "Watch this row of connected triangles built with matchsticks! The first triangle needs three sticks. Each new triangle adds only two sticks because it shares an edge with its neighbor. Let us derive the formula in two different ways.",
                "rows": [
                    {
                        "tag": "OBSERVATION",
                        "type": "step",
                        "txt": "Step 1 (1 triangle) = 3 sticks; Step 2 (2 triangles) = 5 sticks; Step 3 (3 triangles) = 7 sticks.",
                        "say": "Observe the matchstick triangle sequence on page one hundred: one triangle takes three sticks, two triangles take five sticks, and three triangles take seven sticks."
                    },
                    {
                        "tag": "METHOD 1 (BASE + ADD)",
                        "type": "formula",
                        "txt": "First triangle has 3 sticks; each of the (y - 1) additional triangles adds 2 sticks.",
                        "say": "Method one: the first triangle takes three sticks, and each of the remaining y minus one triangles adds two sticks."
                    },
                    {
                        "tag": "METHOD 1 EXPAND",
                        "type": "formula",
                        "txt": "Sticks = 3 + 2(y - 1) = 3 + 2y - 2 = 2y + 1 matchsticks.",
                        "say": "Expand three plus two bracket y minus one: three plus two y minus two gives two y plus one matchsticks."
                    },
                    {
                        "tag": "METHOD 2 (PARTS)",
                        "type": "step",
                        "txt": "Method 2: Base horizontal sticks = y; Slanted diagonal sticks = y + 1. Total = y + (y + 1) = 2y + 1.",
                        "say": "Method two, count by direction: there are y horizontal sticks along the bottom, and y plus one slanted sticks. Adding y plus y plus one gives two y plus one."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "General Formula = 2y + 1 matchsticks for y triangles. Both methods agree.",
                        "say": "Both methods agree: the formula for y triangles is two y plus one matchsticks."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s9_matchstick_triangle_chain",
                    "title": "3D Connected Matchstick Triangles: 3 + 2(y-1) = 2y + 1 Sticks"
                }
            },
            {
                "mode": "EXAMPLE",
                "badge": "PATTERN • p. 100 EVALUATION",
                "title": "Matchsticks for Steps 33, 84, and 108",
                "q": "Using formula 2y + 1, calculate matchsticks required for: (a) Step 33; (b) Step 84; (c) Step 108.",
                "hook": "Now that we have our general formula two y plus one, we can calculate the sticks for enormous chains in a fraction of a second!",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Formula: Total Matchsticks = 2y + 1, where y is the step number (triangles count).",
                        "say": "We apply our general formula: total matchsticks equals two y plus one, where y is the number of triangles."
                    },
                    {
                        "tag": "STEP 33",
                        "type": "step",
                        "txt": "(a) Step 33 (y = 33): Total sticks = 2(33) + 1 = 66 + 1 = 67 matchsticks.",
                        "say": "For step thirty-three: two times thirty-three plus one equals sixty-six plus one, giving sixty-seven matchsticks."
                    },
                    {
                        "tag": "STEP 84",
                        "type": "step",
                        "txt": "(b) Step 84 (y = 84): Total sticks = 2(84) + 1 = 168 + 1 = 169 matchsticks.",
                        "say": "For step eighty-four: two times eighty-four plus one equals one hundred sixty-eight plus one, giving one hundred sixty-nine matchsticks."
                    },
                    {
                        "tag": "STEP 108",
                        "type": "step",
                        "txt": "(c) Step 108 (y = 108): Total sticks = 2(108) + 1 = 216 + 1 = 217 matchsticks.",
                        "say": "For step one hundred eight: two times one hundred eight plus one equals two hundred sixteen plus one, giving two hundred seventeen matchsticks."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Sticks: Step 33 = 67; Step 84 = 169; Step 108 = 217 matchsticks.",
                        "say": "The answers are sixty-seven, one hundred sixty-nine, and two hundred seventeen matchsticks."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s10_stick_calculator_gauge",
                    "title": "3D Digital Tally Display: Instant Evaluation of 2y + 1 for Steps 33, 84, 108"
                }
            },
            {
                "mode": "SUMMARY",
                "badge": "PART 5 RECAP • PATTERN DETECTIVE",
                "title": "Master Summary: Finding Formulas in Nature & Grids",
                "q": "Summary of pattern recognition techniques: difference analysis, modulo cycles, and geometric decomposition.",
                "hook": "We have unlocked the mathematical secrets of mystery gearboxes, repeating saree borders, and calendar grids! Here is the detective toolkit you take into your exams.",
                "rows": [
                    {
                        "tag": "STRATEGY 1",
                        "type": "step",
                        "txt": "1. Constant Growth (+d each step) -> Formula contains d * n (Arithmetic progression).",
                        "say": "Strategy one: constant growth by d each step means the formula contains d times n."
                    },
                    {
                        "tag": "STRATEGY 2",
                        "type": "formula",
                        "txt": "2. Repeating Cycle of length k -> Modulo arithmetic: remainder upon dividing by k.",
                        "say": "Strategy two: repeating patterns of length k are solved using modulo arithmetic by dividing by k."
                    },
                    {
                        "tag": "STRATEGY 3",
                        "type": "step",
                        "txt": "3. Calendar grids -> Horizontal steps are +-1, vertical steps are +-7.",
                        "say": "Strategy three: on calendar grids, horizontal steps change by one day, while vertical steps change by seven days."
                    },
                    {
                        "tag": "STRATEGY 4",
                        "type": "formula",
                        "txt": "4. Algebraic proofs -> Replace specific numbers with letter 'a' to prove universal truths.",
                        "say": "Strategy four: replace specific numbers with a variable letter a to prove truths that hold for all time."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Always check your formula on Step 1, Step 2, and Step 3 before declaring it correct.",
                        "say": "Always test your candidate formula on steps one, two, and three before writing your final answer."
                    }
                ],
                "diag": {
                    "type": "ch4_p5_s11_pattern_toolkit_compass",
                    "title": "3D Pattern Navigator: The 4 Compass Points of Pattern Recognition"
                }
            }
        ]
    },

    # =========================================================================
    # PART 6: END-OF-CHAPTER FIGURE IT OUT (Q1-Q15) & CHAPTER SUMMARY (pp. 102-105)
    # =========================================================================
    {
        "part_num": 6,
        "slug": "part6",
        "part_title": "Part 6: End-of-Chapter Figure It Out (Q1-Q15) & Summary (pp. 102-105)",
        "section_badge": "EXERCISES Q1-Q15",
        "slides": [
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 102 Q1",
                "title": "Restaurant Order: Jowar Roti & Pulao Bill",
                "q": "Jowar roti costs ₹30 each and vegetable pulao costs ₹20 each. Write total cost for x rotis and y pulaos.",
                "hook": "Welcome to the final exercises of Chapter 4! We begin at an authentic Indian restaurant serving wholesome jowar rotis at thirty rupees and fragrant vegetable pulao at twenty rupees.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Cost of 1 jowar roti = ₹30; Cost of 1 veg pulao = ₹20.",
                        "say": "In question one: each jowar roti costs thirty rupees, and each vegetable pulao costs twenty rupees."
                    },
                    {
                        "tag": "VARIABLES",
                        "type": "step",
                        "txt": "Customer orders x jowar rotis and y veg pulaos.",
                        "say": "A customer orders x rotis and y plates of pulao."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Total Bill = (Cost per roti * x) + (Cost per pulao * y) = 30x + 20y rupees.",
                        "say": "The total bill equals thirty times x plus twenty times y, giving thirty x plus twenty y rupees."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "If x = 3 and y = 2: Bill = 30(3) + 20(2) = 90 + 40 = ₹130.",
                        "say": "For example, if x equals three and y equals two, thirty times three is ninety, plus forty, totaling one hundred thirty rupees."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Cost = ₹(30x + 20y). Solved with exam-ready steps.",
                        "say": "Therefore, the total cost expression is thirty x plus twenty y rupees."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s1_restaurant_order",
                    "title": "3D Restaurant Dining Table: Jowar Roti (₹30) & Pulao (₹20) Plates"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 102 Q2",
                "title": "Pushpita's Flower Garland Deliveries",
                "q": "Pushpita delivered p garlands to temple A, q garlands to temple B, and r garlands to temple C. Total garlands?",
                "hook": "Follow Pushpita through the temple street with baskets of fresh marigold and jasmine garlands! She distributes them across three temples.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Garlands to Temple A = p; Temple B = q; Temple C = r.",
                        "say": "In question two, Pushpita delivers p garlands to temple A, q garlands to temple B, and r garlands to temple C."
                    },
                    {
                        "tag": "TO FIND",
                        "type": "step",
                        "txt": "Total number of garlands delivered by Pushpita across all 3 temples.",
                        "say": "We need to find the total count of garlands delivered across all three temples."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Total Garlands = Garlands(A) + Garlands(B) + Garlands(C) = p + q + r.",
                        "say": "Total garlands equals garlands to temple A plus garlands to temple B plus garlands to temple C, giving p plus q plus r."
                    },
                    {
                        "tag": "UNLIKE TERMS",
                        "type": "step",
                        "txt": "Since p, q, r are different variables, they cannot be simplified further.",
                        "say": "Because p, q, and r represent deliveries to different temples, they are unlike terms and cannot combine further."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Garlands Delivered = p + q + r garlands.",
                        "say": "Therefore, the total number of garlands delivered is p plus q plus r."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s2_garland_baskets",
                    "title": "3D Floral Baskets: Marigold Garlands p + q + r"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 102 Q3 ★ PYQ",
                "title": "The Deep Well Snail: Net Climb in 10 Days",
                "q": "A snail climbs u cm up during the daytime and slips d cm down at night. Find its net progress after 10 days.",
                "hook": "Meet the famous determined snail inside a stone well! Every day, it climbs upward u centimetres in the sunlight, but while sleeping at night, it slips down d centimetres. Let us track its ten-day journey.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Daytime climb = u cm (upward); Nighttime slip = d cm (downward).",
                        "say": "In question three, a snail climbs u centimetres upward during the day and slips d centimetres downward each night."
                    },
                    {
                        "tag": "DAILY NET",
                        "type": "formula",
                        "txt": "Net Daily Progress = Daytime climb - Nighttime slip = (u - d) cm per day.",
                        "say": "Its net daily progress is the daytime climb minus the nighttime slip, which is u minus d centimetres per day."
                    },
                    {
                        "tag": "10-DAY FORMULA",
                        "type": "formula",
                        "txt": "Total Progress in 10 Days = 10 * (Daily Net) = 10(u - d) = 10u - 10d cm.",
                        "say": "In ten complete days, its total upward progress is ten times daily net, which is ten times bracket u minus d bracket, or ten u minus ten d centimetres."
                    },
                    {
                        "tag": "TEST CASE",
                        "type": "step",
                        "txt": "If u = 5 cm, d = 2 cm: Net daily = 3 cm. In 10 days: 10 * 3 = 30 cm.",
                        "say": "Let us test it: if it climbs five centimetres and slips two centimetres, daily progress is three centimetres, giving thirty centimetres in ten days."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Net Climb after 10 Days = 10(u - d) cm (or 10u - 10d cm).",
                        "say": "Therefore, the snail's net climb after ten days is ten times bracket u minus d bracket centimetres."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s3_snail_deep_well",
                    "title": "3D Stone Well & Snail: Daily Ascent u cm vs Night Descent d cm"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 102 Q4",
                "title": "Radha's Multi-Day Cycling Race",
                "q": "Radha has already completed 105 km. She cycles 21 km each day for the next z days. Total distance?",
                "hook": "Cheer on Radha as she trains for a cross-country cycling marathon! She has already banked one hundred five kilometres on her odometer, and will pedal twenty-one kilometres each day for z days.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Initial distance already cycled = 105 km; Daily cycling rate = 21 km per day.",
                        "say": "In question four, Radha has already completed one hundred five kilometres, and continues cycling at twenty-one kilometres per day."
                    },
                    {
                        "tag": "VARIABLE",
                        "type": "step",
                        "txt": "Let z = number of additional days she continues cycling.",
                        "say": "We let z denote the number of additional days she cycles."
                    },
                    {
                        "tag": "ADDITIONAL DIST",
                        "type": "formula",
                        "txt": "Additional Distance = (Rate per day) * (Days) = 21 * z = 21z km.",
                        "say": "The additional distance covered is twenty-one times z, which is twenty-one z kilometres."
                    },
                    {
                        "tag": "TOTAL FORMULA",
                        "type": "formula",
                        "txt": "Total Distance = Initial Distance + Additional Distance = (105 + 21z) km.",
                        "say": "Adding her initial distance gives total distance: one hundred five plus twenty-one z kilometres."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Distance Covered = (105 + 21z) km (or 21(5 + z) km).",
                        "say": "Therefore, Radha's total distance is one hundred five plus twenty-one z kilometres."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s4_cycling_milestone",
                    "title": "3D Cycling Highway Milestone: 105 km Base + 21z km Ahead"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 102 Q5",
                "title": "Branching Algebraic Flow Chart from w + 2",
                "q": "Trace the 4 output branches starting from initial expression (w + 2): 1. Add 5; 2. Multiply by 3; 3. Subtract w; 4. Divide by 2.",
                "hook": "Imagine an automated sorting junction in a smart factory! A package labeled w plus two travels down the central conveyor belt and splits into four separate processing paths.",
                "rows": [
                    {
                        "tag": "INITIAL INPUT",
                        "type": "step",
                        "txt": "Starting expression at central node: E = w + 2.",
                        "say": "In question five, we trace four operation branches starting from the initial expression w plus two."
                    },
                    {
                        "tag": "BRANCH 1 (+5)",
                        "type": "formula",
                        "txt": "Branch 1 (Add 5): (w + 2) + 5 = w + 7.",
                        "say": "Branch one adds five: w plus two plus five simplifies to w plus seven."
                    },
                    {
                        "tag": "BRANCH 2 (*3)",
                        "type": "formula",
                        "txt": "Branch 2 (Multiply by 3): 3 * (w + 2) = 3w + 6.",
                        "say": "Branch two multiplies by three: three times bracket w plus two expands to three w plus six."
                    },
                    {
                        "tag": "BRANCH 3 (-w)",
                        "type": "formula",
                        "txt": "Branch 3 (Subtract w): (w + 2) - w = (w - w) + 2 = 2 (Variable vanishes!).",
                        "say": "Branch three subtracts w: w plus two minus w leaves simply two. The variable cancels out!"
                    },
                    {
                        "tag": "BRANCH 4 (/2)",
                        "type": "ans",
                        "txt": "Branch 4 (Divide by 2): (w + 2)/2 = w/2 + 1. All 4 branch expressions verified.",
                        "say": "Branch four divides by two: w plus two divided by two gives w over two plus one. All four outputs are verified."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s5_branching_junction_4way",
                    "title": "3D 4-Way Pneumatic Junction: Diverging Paths from (w + 2)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 103 Q6 ★ PYQ",
                "title": "Yahapur to Vahapur Passenger Train",
                "q": "Train running time formula is 4t + 6 minutes, where t is throttle level. If t = 4, find total journey time.",
                "hook": "All aboard the Yahapur to Vahapur express! The locomotive driver sets the speed control throttle to level t, giving journey time four t plus six minutes.",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Journey time formula: T = 4t + 6 minutes; Throttle setting: t = 4.",
                        "say": "In question six, the train journey time is given by the formula four t plus six minutes, and the driver sets throttle t equals four."
                    },
                    {
                        "tag": "TO FIND",
                        "type": "step",
                        "txt": "Total journey time in minutes when throttle t = 4.",
                        "say": "We need to find the total journey time when t equals four."
                    },
                    {
                        "tag": "SUBSTITUTION",
                        "type": "formula",
                        "txt": "Substitute t = 4: Journey Time = 4(4) + 6 minutes.",
                        "say": "Substitute t equals four into the formula: four times four plus six."
                    },
                    {
                        "tag": "CALCULATION",
                        "type": "step",
                        "txt": "Multiply first: 4 * 4 = 16. Add next: 16 + 6 = 22 minutes.",
                        "say": "Multiply first: four times four is sixteen. Then add six: sixteen plus six equals twenty-two minutes."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Journey Time = 22 minutes. Train arrives on schedule.",
                        "say": "Therefore, the total journey time is twenty-two minutes."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s6_express_train_clock",
                    "title": "3D Passenger Locomotive & Station Clock: 4t + 6 = 22 min"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 103 Q7 (a-f) ★ PYQ",
                "title": "Comprehensive Simplification: Subparts (a) to (f)",
                "q": "Simplify: (a) 5x + 3x; (b) 8y - 3y; (c) 4a + 7 + 2a - 3; (d) 6m - (2m + 5); (e) 3(p + 4) - 2p; (f) 2(3x - 1) + 4(x + 2).",
                "hook": "Question seven provides a full workout of algebraic simplification! Let us solve all six subparts with precision down-by-down steps.",
                "rows": [
                    {
                        "tag": "(A) & (B)",
                        "type": "formula",
                        "txt": "(a) 5x + 3x = (5 + 3)x = 8x; (b) 8y - 3y = (8 - 3)y = 5y.",
                        "say": "For part a: five x plus three x equals eight x. For part b: eight y minus three y equals five y."
                    },
                    {
                        "tag": "(C)",
                        "type": "formula",
                        "txt": "(c) 4a + 7 + 2a - 3 = (4a + 2a) + (7 - 3) = 6a + 4.",
                        "say": "For part c: four a plus two a gives six a, and seven minus three gives four, totaling six a plus four."
                    },
                    {
                        "tag": "(D)",
                        "type": "formula",
                        "txt": "(d) 6m - (2m + 5) = 6m - 2m - 5 = 4m - 5. (Minus flips signs inside bracket).",
                        "say": "For part d: six m minus bracket two m plus five becomes six m minus two m minus five, which gives four m minus five."
                    },
                    {
                        "tag": "(E)",
                        "type": "formula",
                        "txt": "(e) 3(p + 4) - 2p = 3p + 12 - 2p = (3p - 2p) + 12 = p + 12.",
                        "say": "For part e: three times p plus four gives three p plus twelve. Subtracting two p leaves p plus twelve."
                    },
                    {
                        "tag": "(F) ANSWER",
                        "type": "ans",
                        "txt": "(f) 2(3x - 1) + 4(x + 2) = 6x - 2 + 4x + 8 = 10x + 6. All 6 subparts verified.",
                        "say": "For part f: six x minus two plus four x plus eight gives ten x plus six. All six subparts are verified."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s7_hex_simplifier_matrix",
                    "title": "3D Hexagonal Sorter: 6 Dedicated Compartments for Q7 (a-f)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 103 Q8 (a-f) ★ PYQ",
                "title": "Adding Algebraic Expressions: Subparts (a) to (f)",
                "q": "Add the expressions: (a) 3x and 5x; (b) 7a - 2 and 3a + 5; (c) 4m + 3n and 2m - n; (d) 5p - 2q and 3p + 4q; (e) 2x + 3y - z and x - y + 2z; (f) a + b - c and a - b + c.",
                "hook": "Question eight tests our ability to add pairs and triplets of algebraic expressions. Align like terms vertically in columns or group horizontally with brackets.",
                "rows": [
                    {
                        "tag": "(A) & (B)",
                        "type": "formula",
                        "txt": "(a) (3x) + (5x) = 8x; (b) (7a - 2) + (3a + 5) = (7a + 3a) + (-2 + 5) = 10a + 3.",
                        "say": "For part a: three x plus five x equals eight x. For part b: seven a plus three a gives ten a, and minus two plus five gives three, totaling ten a plus three."
                    },
                    {
                        "tag": "(C) & (D)",
                        "type": "formula",
                        "txt": "(c) (4m + 3n) + (2m - n) = 6m + 2n; (d) (5p - 2q) + (3p + 4q) = 8p + 2q.",
                        "say": "For part c: four m plus two m is six m, and three n minus n is two n. For part d: five p plus three p is eight p, and minus two q plus four q is two q."
                    },
                    {
                        "tag": "(E)",
                        "type": "formula",
                        "txt": "(e) (2x + 3y - z) + (x - y + 2z) = (2+1)x + (3-1)y + (-1+2)z = 3x + 2y + z.",
                        "say": "For part e: two x plus x is three x; three y minus y is two y; and minus z plus two z is z, giving three x plus two y plus z."
                    },
                    {
                        "tag": "(F)",
                        "type": "formula",
                        "txt": "(f) (a + b - c) + (a - b + c) = (a + a) + (b - b) + (-c + c) = 2a + 0 + 0 = 2a.",
                        "say": "For part f: a plus a is two a; b and minus b cancel to zero; minus c and plus c cancel to zero, leaving simply two a!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Sums: (a) 8x; (b) 10a + 3; (c) 6m + 2n; (d) 8p + 2q; (e) 3x + 2y + z; (f) 2a.",
                        "say": "All six additions are complete and fully simplified."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s8_addition_balance",
                    "title": "3D Vertical Column Addition Scale: Merging Polynomials into Single Terms"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 103 Q9 (a-f) ★ PYQ",
                "title": "Subtracting Algebraic Expressions: Subparts (a) to (f)",
                "q": "Subtract: (a) 3x from 7x; (b) 2a + 3 from 5a - 1; (c) 3m - 2n from 6m + 4n; (d) 4p - q from 2p + 3q; (e) x - 2y + 3 from 3x + y - 2; (f) a - b from a + b.",
                "hook": "Now to subtraction! Remember our golden exam rule: 'subtract A from B' means B comes first, and we write B minus bracket A bracket.",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "step",
                        "txt": "Crucial Rule: 'Subtract X from Y' means Y - (X). Distribute the minus sign to every term of X!",
                        "say": "Remember our crucial rule: subtract X from Y means Y minus bracket X bracket. Distribute the negative sign across every term of X."
                    },
                    {
                        "tag": "(A) & (B)",
                        "type": "formula",
                        "txt": "(a) 7x - 3x = 4x; (b) (5a - 1) - (2a + 3) = 5a - 1 - 2a - 3 = 3a - 4.",
                        "say": "For part a: seven x minus three x equals four x. For part b: five a minus one minus bracket two a plus three gives five a minus two a minus one minus three, which is three a minus four."
                    },
                    {
                        "tag": "(C) & (D)",
                        "type": "formula",
                        "txt": "(c) (6m + 4n) - (3m - 2n) = 3m + 6n; (d) (2p + 3q) - (4p - q) = -2p + 4q.",
                        "say": "For part c: six m minus three m is three m, and four n minus minus two n becomes four n plus two n, giving three m plus six n. For part d: two p minus four p is minus two p, and three q minus minus q is four q."
                    },
                    {
                        "tag": "(E) & (F)",
                        "type": "formula",
                        "txt": "(e) (3x + y - 2) - (x - 2y + 3) = 2x + 3y - 5; (f) (a + b) - (a - b) = a + b - a + b = 2b.",
                        "say": "For part e: three x minus x is two x; y minus minus two y is three y; and minus two minus three is minus five. For part f: a plus b minus a plus b leaves two b!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Differences: (a) 4x; (b) 3a - 4; (c) 3m + 6n; (d) -2p + 4q; (e) 2x + 3y - 5; (f) 2b.",
                        "say": "All six subtractions are verified with 100% precision."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s9_subtraction_inverter",
                    "title": "3D Polarity Reversal Chamber: Sign Flipping on Subtracted Polynomials"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 103 Q10",
                "title": "Physical Story Situations: 8x + 3y & 15x - 2x",
                "q": "Invent realistic real-world situations described by: (a) 8x + 3y; (b) 15x - 2x.",
                "hook": "Algebra comes to life when connected to everyday reality! Let us construct realistic everyday stories for these two expressions.",
                "rows": [
                    {
                        "tag": "PART (A) STORY",
                        "type": "step",
                        "txt": "Situation for 8x + 3y: A student buys x hardcover notebooks at ₹8 each and y pens at ₹3 each.",
                        "say": "In question ten part a, invent a situation for eight x plus three y: a student visits a bookstore and buys x notebooks costing eight rupees each and y pens costing three rupees each."
                    },
                    {
                        "tag": "PART (A) MATH",
                        "type": "formula",
                        "txt": "Cost = (8 * x) + (3 * y) = 8x + 3y rupees. Here x and y are independent quantities.",
                        "say": "The total bill is eight times x plus three times y, which equals eight x plus three y rupees."
                    },
                    {
                        "tag": "PART (B) STORY",
                        "type": "step",
                        "txt": "Situation for 15x - 2x: A fruit vendor bought 15 crates of apples (each containing x apples).",
                        "say": "For part b, invent a situation for fifteen x minus two x: a fruit vendor receives fifteen crates of apples, with each crate holding x apples."
                    },
                    {
                        "tag": "PART (B) MATH",
                        "type": "formula",
                        "txt": "Upon inspection, 2 whole crates spoiled: Remaining apples = 15x - 2x = 13x apples.",
                        "say": "Two entire crates are found damaged and removed. The remaining good apples are fifteen x minus two x, which simplifies to thirteen x apples."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "(a) Bookstore purchase: ₹(8x + 3y); (b) Fruit crates: 15x - 2x = 13x remaining apples.",
                        "say": "Both real-world models provide clear physical meaning for the algebraic symbols."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s10_real_life_diorama",
                    "title": "3D Story Diorama: Bookstore Counter (8x+3y) & Apple Crates (15x-2x)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 104 Q11 (Selection Image 5) ★ PYQ",
                "title": "3D Folded Rope Cutting: Proving r + 2 Pieces",
                "q": "A rope folded back and forth with r turns is cut straight across with scissors (Selection Image 5). Find pieces for r folds, and evaluate for 10 folds.",
                "hook": "Look at Selection Image 5! A climbing rope is folded back and forth in an S-pattern. When scissors snip cleanly across the middle, how many pieces fall out? Let us derive the general formula.",
                "rows": [
                    {
                        "tag": "OBSERVATION",
                        "type": "step",
                        "txt": "0 folds (single straight rope cut once) -> 2 pieces (the 2 cut ends).",
                        "say": "Look at the folded rope in Selection Image five: cutting a single straight rope once gives two pieces, which are the two loose ends."
                    },
                    {
                        "tag": "1 FOLD (1 BEND)",
                        "type": "step",
                        "txt": "1 fold (2 strands cut once) -> 1 loop piece + 2 end pieces = 3 pieces.",
                        "say": "Fold the rope once so there is one bend: cutting across both strands produces one looped middle piece plus the two outer ends, totaling three pieces."
                    },
                    {
                        "tag": "2 FOLDS (2 BENDS)",
                        "type": "step",
                        "txt": "2 folds (3 strands cut once) -> 2 loop pieces + 2 end pieces = 4 pieces.",
                        "say": "Fold it twice: cutting produces two looped pieces plus the two outer ends, totaling four pieces."
                    },
                    {
                        "tag": "GENERAL FORMULA",
                        "type": "formula",
                        "txt": "For r folds: Total Pieces = r (loop pieces) + 2 (loose ends) = r + 2 pieces.",
                        "say": "Here is our universal rule: for r folds, every fold produces one looped piece, while the two original ends remain separate, giving r plus two pieces."
                    },
                    {
                        "tag": "EVALUATION (r = 10)",
                        "type": "formula",
                        "txt": "For r = 10 folds: Total Pieces = 10 + 2 = 12 pieces.",
                        "say": "Substitute r equals ten: ten plus two equals twelve pieces."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Formula = r + 2 pieces. For 10 folds = 12 pieces. Visual scissors cut verified.",
                        "say": "Therefore, the formula is r plus two pieces, and ten folds yields twelve pieces."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s11_folded_rope_shears",
                    "title": "3D Twisted Hemp Rope & Shears: Live Cut Producing r + 2 Pieces"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 104 Q12 (Selection Image 5) ★ PYQ",
                "title": "Matchstick Squares Pattern: Deriving 3w + 1",
                "q": "Look at the matchstick pattern (Selection Image 5). Find sticks required for 10 squares and for w squares.",
                "hook": "Selection Image 5 shows a chain of joined matchstick squares! One square takes four sticks. Two squares take seven sticks. Three squares take ten sticks. Can you find the formula for w squares?",
                "rows": [
                    {
                        "tag": "PATTERN DATA",
                        "type": "step",
                        "txt": "1 square = 4 sticks; 2 squares = 7 sticks; 3 squares = 10 sticks. Constant difference = +3.",
                        "say": "Look at the matchstick squares from Selection Image five: one square needs four sticks, two squares need seven sticks, and three squares need ten sticks. Notice the constant difference of plus three."
                    },
                    {
                        "tag": "STRUCTURE",
                        "type": "formula",
                        "txt": "First square needs 4 sticks; each subsequent square shares 1 stick, adding only 3 sticks.",
                        "say": "The first square needs four sticks, but every additional square shares one vertical stick, so it only adds three new sticks."
                    },
                    {
                        "tag": "GENERAL FORMULA",
                        "type": "formula",
                        "txt": "Sticks for w squares = 4 + 3(w - 1) = 4 + 3w - 3 = 3w + 1 matchsticks.",
                        "say": "The formula for w squares is four plus three bracket w minus one, which simplifies to three w plus one matchsticks."
                    },
                    {
                        "tag": "CALCULATION (w = 10)",
                        "type": "step",
                        "txt": "For w = 10 squares: Sticks = 3(10) + 1 = 30 + 1 = 31 matchsticks.",
                        "say": "Substitute w equals ten: three times ten plus one gives thirty plus one, which equals thirty-one matchsticks."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Formula = 3w + 1 matchsticks. For 10 squares = 31 matchsticks.",
                        "say": "Therefore, the general formula is three w plus one, and ten squares require thirty-one matchsticks."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s12_matchstick_squares_3d",
                    "title": "3D Matchstick Squares Chain: 3w + 1 Formula Visualization"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 104 Q13 (Selection Image 5) ★ PYQ",
                "title": "3D Traffic Signal Cycle: Colors at 90, 190, 343",
                "q": "Traffic signal repeats 4-color cycle (Selection Image 5): 1. Red, 2. Yellow, 3. Green, 4. Yellow, 5. Red... Find colors at 90, 190, 343 and general expressions.",
                "hook": "Watch the glowing signals of a city intersection in Selection Image 5! The lights repeat a four-beat cycle: Red, Yellow, Green, Yellow, and back to Red. Let us find the color shining at positions ninety, one hundred ninety, and three hundred forty-three.",
                "rows": [
                    {
                        "tag": "CYCLE PATTERN",
                        "type": "step",
                        "txt": "Cycle of 4: Pos 1 = Red, Pos 2 = Yellow, Pos 3 = Green, Pos 4 = Yellow (Cycle repeats every 4!).",
                        "say": "Examine the traffic light cycle in Selection Image five: position one is Red, position two is Yellow, position three is Green, and position four is Yellow, repeating every four beats."
                    },
                    {
                        "tag": "COLOR FORMULAS",
                        "type": "formula",
                        "txt": "Red: 4n - 3 (Remainder 1); Green: 4n - 1 (Remainder 3); Yellow: 2n (All even positions: 2, 4, 6, 8...).",
                        "say": "The color formulas: Red appears at four n minus three, giving remainder one upon dividing by four. Green appears at four n minus one, giving remainder three. Yellow appears at all even positions two n."
                    },
                    {
                        "tag": "POS 90",
                        "type": "step",
                        "txt": "Position 90: 90 is EVEN (90 = 2 * 45). All even positions are YELLOW. -> Pos 90 = Yellow.",
                        "say": "For position ninety: ninety is an even number, and all even positions in this cycle are yellow. So position ninety is Yellow."
                    },
                    {
                        "tag": "POS 190",
                        "type": "step",
                        "txt": "Position 190: 190 is EVEN (190 = 2 * 95). -> Pos 190 = Yellow.",
                        "say": "For position one hundred ninety: one hundred ninety is also an even number, so position one hundred ninety is also Yellow."
                    },
                    {
                        "tag": "POS 343",
                        "type": "formula",
                        "txt": "Position 343: 343 = 4 * 85 + 3 (Remainder 3). Remainder 3 corresponds to GREEN. -> Pos 343 = Green.",
                        "say": "For position three hundred forty-three: divide by four. Three hundred forty-three equals four times eighty-five plus three, leaving a remainder of three. Remainder three corresponds to Green."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Pos 90 = Yellow; Pos 190 = Yellow; Pos 343 = Green. Formulas: Red(4n-3), Green(4n-1), Yellow(2n).",
                        "say": "Thus, ninety is Yellow, one hundred ninety is Yellow, and three hundred forty-three is Green."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s13_traffic_signal_housing",
                    "title": "3D Hooded Traffic Signal: Glowing Red, Amber, Green Optical Lenses"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 104 Q14 (Selection Image 5) ★ PYQ",
                "title": "Expanding X-Pattern: Step Squares & Vertices",
                "q": "X-pattern of expanding squares (Selection Image 5): Step 1 (5 squares), Step 2 (9 squares), Step 3 (13 squares). Find squares and vertices formulas for Steps 4, 10, 50.",
                "hook": "Look at Selection Image 5! Amber square tiles radiate along four diagonal arms forming an expanding X-shape. Let us find the general formula for the number of squares and the total number of corners.",
                "rows": [
                    {
                        "tag": "SQUARES PATTERN",
                        "type": "step",
                        "txt": "Step 1 = 5 squares (1 center + 4 arms*1); Step 2 = 9 (1 + 4*2); Step 3 = 13 (1 + 4*3).",
                        "say": "Examine the expanding X-pattern from Selection Image five: step one has five squares, which is one center plus four arms of one square. Step two has nine, and step three has thirteen."
                    },
                    {
                        "tag": "SQUARES FORMULA",
                        "type": "formula",
                        "txt": "For Step n: Number of Squares = 4n + 1 squares.",
                        "say": "The formula for the number of squares in step n is four n plus one."
                    },
                    {
                        "tag": "EVALUATE SQUARES",
                        "type": "step",
                        "txt": "Step 4 = 4(4)+1 = 17 squares; Step 10 = 4(10)+1 = 41 squares; Step 50 = 4(50)+1 = 201 squares.",
                        "say": "Evaluating for the required steps: step four has seventeen squares, step ten has forty-one squares, and step fifty has two hundred one squares."
                    },
                    {
                        "tag": "VERTICES FORMULA",
                        "type": "formula",
                        "txt": "Each square has 4 vertices. Since squares touch only at single corner points: Vertices = 4 * (4n + 1) = 16n + 4 vertices.",
                        "say": "For the total vertices: since each square has four vertices, multiplying gives sixteen n plus four vertices."
                    },
                    {
                        "tag": "EVALUATE VERTICES",
                        "type": "step",
                        "txt": "Step 4: 16(4)+4 = 68 vertices; Step 10: 16(10)+4 = 164; Step 50: 16(50)+4 = 804 vertices.",
                        "say": "Evaluating vertices: step four has sixty-eight vertices, step ten has one hundred sixty-four, and step fifty has eight hundred four."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Squares = 4n + 1 (17, 41, 201); Vertices = 16n + 4 (68, 164, 804).",
                        "say": "Both formulas are derived and evaluated with complete mathematical rigour."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s14_isometric_x_pattern",
                    "title": "3D Isometric Amber Cubes: Expanding X-Pattern (4n + 1 Squares)"
                }
            },
            {
                "mode": "EXERCISE",
                "badge": "EXERCISE • p. 105 Q15 ★ PYQ",
                "title": "Endless 4-Column Number Grid: Cell 4(r - 1) + c",
                "q": "Numbers 1, 2, 3... filled across 4 columns row by row. Find formula for row r, column c, and positions of 124, 147, 201.",
                "hook": "Imagine an infinite spreadsheet with exactly four columns: column one, two, three, and four! Numbers one, two, three, four fill row one; five, six, seven, eight fill row two. Let us map the coordinate address of any number.",
                "rows": [
                    {
                        "tag": "GRID STRUCTURE",
                        "type": "step",
                        "txt": "Row 1 = [1, 2, 3, 4]; Row 2 = [5, 6, 7, 8]; Row 3 = [9, 10, 11, 12]... 4 numbers per row.",
                        "say": "In question fifteen, numbers fill an endless grid with four columns: row one holds one to four, row two holds five to eight, and row three holds nine to twelve."
                    },
                    {
                        "tag": "GENERAL FORMULA",
                        "type": "formula",
                        "txt": "Number at row r, column c = 4(r - 1) + c, where c is in {1, 2, 3, 4}.",
                        "say": "Before row r, exactly r minus one full rows of four numbers have passed. Therefore, the number at row r and column c is four times bracket r minus one plus c."
                    },
                    {
                        "tag": "POSITION OF 124",
                        "type": "step",
                        "txt": "For 124: 124 / 4 = 31 exact (Remainder 0). -> Row 31, Column 4.",
                        "say": "To locate one hundred twenty-four: divide by four. One hundred twenty-four divided by four is exactly thirty-one with remainder zero, placing it in row thirty-one, column four."
                    },
                    {
                        "tag": "POSITION OF 147",
                        "type": "step",
                        "txt": "For 147: 147 = 4 * 36 + 3. -> Row 37, Column 3.",
                        "say": "To locate one hundred forty-seven: one hundred forty-seven equals four times thirty-six plus three, placing it in row thirty-seven, column three."
                    },
                    {
                        "tag": "POSITION OF 201",
                        "type": "formula",
                        "txt": "For 201: 201 = 4 * 50 + 1. -> Row 51, Column 1.",
                        "say": "To locate two hundred one: two hundred one equals four times fifty plus one, placing it in row fifty-one, column one."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Cell Formula = 4(r - 1) + c. Pos: 124 in (31, 4); 147 in (37, 3); 201 in (51, 1).",
                        "say": "Our coordinate formula is four times r minus one plus c, and the positions are verified."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s15_endless_column_grid",
                    "title": "3D Endless 4-Column Number Grid: Coordinate Address Mapping 4(r-1) + c"
                }
            },
            {
                "mode": "SUMMARY",
                "badge": "CHAPTER 4 FINALE • MASTER SUMMARY",
                "title": "Chapter 4 Master Summary: Expressions Using Letter-Numbers",
                "q": "The complete conceptual roadmap of Chapter 4: from variables to distributive law, like terms, and pattern discovery.",
                "hook": "Congratulations! You have mastered the complete unit on Expressions Using Letter-Numbers. Here is the entire chapter summarized onto one glorious final master board.",
                "rows": [
                    {
                        "tag": "PILLAR 1",
                        "type": "step",
                        "txt": "Letter-Numbers: Variables represent changing quantities and obey all standard arithmetic laws.",
                        "say": "Pillar one: variables are letter-numbers representing unknown or changing quantities that obey all arithmetic laws."
                    },
                    {
                        "tag": "PILLAR 2",
                        "type": "formula",
                        "txt": "Omission of '*': 4 * x is written 4x; ab means a * b. Number always precedes the variable.",
                        "say": "Pillar two: omit the multiplication symbol between numbers and letters, always writing the numerical coefficient first."
                    },
                    {
                        "tag": "PILLAR 3",
                        "type": "formula",
                        "txt": "Combining Like Terms: Add or subtract coefficients of identical variable factors: ax + bx = (a + b)x.",
                        "say": "Pillar three: only like terms can combine by adding or subtracting their coefficients."
                    },
                    {
                        "tag": "PILLAR 4",
                        "type": "formula",
                        "txt": "Distributive Law: a(b + c) = ab + ac; and -(b + c) = -b - c. Watch double negatives!",
                        "say": "Pillar four: the distributive property expands outside multipliers and negative signs into every term inside brackets."
                    },
                    {
                        "tag": "PILLAR 5",
                        "type": "ans",
                        "txt": "Patterns & Proofs: Express general terms using algebraic formulas to prove truths across all numbers.",
                        "say": "Pillar five: algebra enables you to discover general formulas that prove patterns across all numbers forever."
                    }
                ],
                "diag": {
                    "type": "ch4_p6_s16_master_monolith",
                    "title": "3D Chapter 4 Master Monolith: 5 Pillars of Elementary Algebra"
                }
            }
        ]
    }
]
