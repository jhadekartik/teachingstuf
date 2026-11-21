"""
Class 7 Maths (Ganita Prakash Part-II) — Chapter 2: Operations with Integers
Parts 1..3 Slide Definitions (100% textbook coverage pp. 24-38, >= 5 rows/slide, ZERO ★ stars on screen)
"""

def row(tag, typ, txt, vo):
    return {"tag": tag, "type": typ, "txt": txt, "vo": vo}

def slide(mode, badge, title, q, hook_vo, rows, diag):
    return {"mode": mode, "badge": badge, "title": title, "q": q, "hook_vo": hook_vo, "rows": rows, "diag": diag}


PARTS_1_3 = [
    # ==================== PART 1: Recap, Rakesh's Puzzle, Carrom Coin & Token Model (pp. 24-28) ====================
    {
        "pnum": 1,
        "slug": "maths7_p2_ch2_part1_16x9",
        "slides": [
            slide(
                "CONCEPT", "SEC 2.1 • P. 24 • PUZZLE",
                "2.1 Rakesh's Puzzle: A Number Game",
                "Q: Find two numbers whose sum is 25 and difference is 11; then find two numbers whose sum is 25 and difference is -11. (p. 24)",
                "Welcome to Operations with Integers! Imagine a friend challenges you to guess two secret numbers from just their sum and difference — let us crack Rakesh's puzzle!",
                [
                    row("RULE", "step", "Difference means: (First Number) - (Second Number).", "First, remember what difference means: it is always the first number minus the second number."),
                    row("TRY PAIRS", "step", "10 + 15 = 25 (diff = -5) | 20 + 5 = 25 (diff = 15) | 19 + 6 = 25 (diff = 13).", "Let us test pairs adding to 25: 10 and 15 gives minus 5, 20 and 5 gives 15, 19 and 6 gives 13."),
                    row("MATCH 1", "formula", "18 + 7 = 25 AND 18 - 7 = 11 -> First = 18, Second = 7!", "Try 18 and 7: 18 plus 7 is 25, and 18 minus 7 is 11! Bingo!"),
                    row("CHALLENGE 2", "step", "Now Sum = 25 and Difference = -11 -> SWAP the two numbers!", "For the second challenge, we need difference minus 11. Just swap the two numbers!"),
                    row("ANSWER", "ans", "Puzzle 1: (18, 7) | Puzzle 2: (7, 18) since 7 + 18 = 25 and 7 - 18 = -11!", "So 7 and 18 gives sum 25 and difference minus 11!"),
                ],
                {"type": "p2c2_p1_s1_rakesh_puzzle"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 25 • Q(a)",
                "p. 25 Q(a): Sum = 27, Difference = 9",
                "Q(a): Find two integers whose Sum = 27 and Difference = 9. (p. 25)",
                "",
                [
                    row("GIVEN", "step", "First + Second = 27  |  First - Second = 9.", "We are given that the sum of two integers is 27 and their difference is 9."),
                    row("STRATEGY", "formula", "Add Sum & Difference: 2 x First = 27 + 9 = 36.", "A neat trick: adding the sum and difference cancels the second number, giving twice the first number: 27 plus 9 equals 36."),
                    row("FIND FIRST", "step", "First Number = 36/2 = 18.", "Dividing 36 by 2 gives the first number: 18."),
                    row("FIND SECOND", "step", "Second Number = 27 - 18 = 9.", "Subtracting 18 from the sum 27 gives the second number: 9."),
                    row("ANSWER", "ans", "The two integers are 18 and 9 (Check: 18 + 9 = 27, 18 - 9 = 9).", "So the two integers are 18 and 9!"),
                ],
                {"type": "p2c2_p1_s2_p25_qa"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 25 • Q(b)",
                "p. 25 Q(b): Sum = 4, Difference = 12",
                "Q(b): Find two integers whose Sum = 4 and Difference = 12. (p. 25)",
                "",
                [
                    row("GIVEN", "step", "First + Second = 4  |  First - Second = 12.", "Here the sum is 4, which is smaller than the difference 12! That means one integer must be negative."),
                    row("ADD EQUATIONS", "formula", "2 x First = Sum + Difference = 4 + 12 = 16.", "Adding the sum and difference gives twice the first number equals 4 plus 12, which is 16."),
                    row("FIND FIRST", "step", "First Number = 16/2 = 8.", "Dividing 16 by 2 gives the first number: 8."),
                    row("FIND SECOND", "step", "Second Number = 4 - 8 = -4.", "Subtracting 8 from 4 gives the second number: minus 4."),
                    row("ANSWER", "ans", "The two integers are 8 and -4 (Check: 8 + (-4) = 4, 8 - (-4) = 12).", "Check: 8 plus minus 4 is 4, and 8 minus minus 4 is 12!"),
                ],
                {"type": "p2c2_p1_s3_p25_qb"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 25 • Q(c)",
                "p. 25 Q(c): Sum = 0, Difference = 10",
                "Q(c): Find two integers whose Sum = 0 and Difference = 10. (p. 25)",
                "",
                [
                    row("GIVEN", "step", "First + Second = 0  |  First - Second = 10.", "The sum is 0 and the difference is 10."),
                    row("ZERO SUM RULE", "formula", "Sum = 0 means the numbers are ADDITIVE INVERSES (+x and -x)!", "Whenever two numbers add up to zero, they are exact opposites, like plus x and minus x!"),
                    row("FIND FIRST", "step", "2 x First = 0 + 10 = 10  =>  First = 10/2 = 5.", "Adding 0 and 10 gives 10, so the first number is 10 divided by 2, which is 5."),
                    row("FIND SECOND", "step", "Second = 0 - 5 = -5.", "Its opposite is minus 5."),
                    row("ANSWER", "ans", "The two integers are 5 and -5 (Check: 5 + (-5) = 0, 5 - (-5) = 10).", "So the two integers are 5 and minus 5!"),
                ],
                {"type": "p2c2_p1_s4_p25_qc"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 25 • Q(d)",
                "p. 25 Q(d): Sum = 0, Difference = -10",
                "Q(d): Find two integers whose Sum = 0 and Difference = -10. (p. 25)",
                "",
                [
                    row("GIVEN", "step", "First + Second = 0  |  First - Second = -10.", "Now the sum is 0, and the difference is negative 10."),
                    row("ADD EQUATIONS", "formula", "2 x First = 0 + (-10) = -10.", "Adding sum and difference gives twice the first number equals minus 10."),
                    row("FIND FIRST", "step", "First = -10/2 = -5.", "Dividing minus 10 by 2 gives the first number: minus 5."),
                    row("FIND SECOND", "step", "Second = 0 - (-5) = +5.", "Since their sum is zero, the second number is plus 5."),
                    row("ANSWER", "ans", "The two integers are -5 and 5 (swapped from part c!).", "Notice that swapping (5, -5) gives (-5, 5)!"),
                ],
                {"type": "p2c2_p1_s5_p25_qd"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 25 • Q(e)",
                "p. 25 Q(e): Sum = -7, Difference = -1",
                "Q(e): Find two integers whose Sum = -7 and Difference = -1. (p. 25)",
                "",
                [
                    row("GIVEN", "step", "First + Second = -7  |  First - Second = -1.", "Both the sum and the difference are negative here!"),
                    row("ADD EQUATIONS", "formula", "2 x First = (-7) + (-1) = -8.", "Adding minus 7 and minus 1 gives twice the first number equals minus 8."),
                    row("FIND FIRST", "step", "First = -8/2 = -4.", "Dividing minus 8 by 2 gives the first number: minus 4."),
                    row("FIND SECOND", "step", "Second = (-7) - (-4) = -7 + 4 = -3.", "Subtracting minus 4 from minus 7 gives minus 3."),
                    row("ANSWER", "ans", "The two integers are -4 and -3 (Check: -4 + (-3) = -7, -4 - (-3) = -1).", "So the two integers are minus 4 and minus 3!"),
                ],
                {"type": "p2c2_p1_s6_p25_qe"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 25 • Q(f)",
                "p. 25 Q(f): Sum = -7, Difference = -13",
                "Q(f): Find two integers whose Sum = -7 and Difference = -13. (p. 25)",
                "",
                [
                    row("GIVEN", "step", "First + Second = -7  |  First - Second = -13.", "Here the sum is minus 7 and the difference is minus 13."),
                    row("ADD EQUATIONS", "formula", "2 x First = (-7) + (-13) = -20.", "Adding minus 7 and minus 13 gives twice the first number equals minus 20."),
                    row("FIND FIRST", "step", "First = -20/2 = -10.", "Dividing minus 20 by 2 gives the first number: minus 10."),
                    row("FIND SECOND", "step", "Second = (-7) - (-10) = -7 + 10 = +3.", "Subtracting minus 10 from minus 7 gives plus 3."),
                    row("ANSWER", "ans", "The two integers are -10 and 3 (Check: -10 + 3 = -7, -10 - 3 = -13).", "Check: minus 10 plus 3 is minus 7, and minus 10 minus 3 is minus 13!"),
                ],
                {"type": "p2c2_p1_s7_p25_qf"}
            ),
            slide(
                "CONCEPT", "CARROM COIN • P. 25",
                "Carrom Coin Integers: Rightward Strikes",
                "Q: A carrom coin starts at 0. Strike 1 moves it 4 units right, Strike 2 moves it 3 units right. Give the formula for final position P. (p. 25)",
                "",
                [
                    row("START", "step", "Coin begins at point 0 on the number line.", "Imagine flicking a carrom coin along a straight line starting at zero."),
                    row("STRIKE 1 & 2", "step", "Strike 1 = +4 units right  |  Strike 2 = +3 units right.", "The first strike pushes it 4 units right, and the second strike pushes it 3 more units right."),
                    row("POSITION", "step", "Final position = 4 + 3 = 7 units to the right of 0.", "It lands at 7, which is 4 plus 3."),
                    row("FORMULA", "formula", "If Strike 1 = a and Strike 2 = b, Final Position P = a + b.", "In general, if the strikes move the coin a and b units, the final position is P equals a plus b."),
                    row("ANSWER", "ans", "Final position = 7  |  Formula: P = a + b.", "Simple and clean: P equals a plus b!"),
                ],
                {"type": "p2c2_p1_s8_carrom_right"}
            ),
            slide(
                "CONCEPT", "CARROM COIN • P. 26",
                "Carrom Coin: Left (-ve) & Right (+ve) Strikes",
                "Q: Strike 1 moves the coin 5 units right from 0, and Strike 2 moves it 7 units left. Find its final position. (p. 26)",
                "",
                [
                    row("DIRECTION SIGN", "formula", "Rightward movement = POSITIVE (+)  |  Leftward movement = NEGATIVE (-).", "Now the coin can be flicked either left or right! Right is positive, and left is negative."),
                    row("STRIKE 1", "step", "First Movement (a) = +5 units (rightward).", "First strike moves 5 units right, so a equals plus 5."),
                    row("STRIKE 2", "step", "Second Movement (b) = -7 units (leftward).", "Second strike moves 7 units left, so b equals minus 7."),
                    row("APPLY P = a + b", "step", "P = 5 + (-7) = -2.", "Using P equals a plus b, we add 5 and minus 7 to get minus 2."),
                    row("ANSWER", "ans", "Final position = -2 (2 units to the LEFT of 0).", "So the coin ends up at minus 2, two units to the left of zero!"),
                ],
                {"type": "p2c2_p1_s9_carrom_both"}
            ),
            slide(
                "EXERCISE", "P. 26 Q1 • PYQ",
                "p. 26 Q1: Find Missing Strike (-4 + b = 5)",
                "Q1: If the first movement is -4 and the final position is 5, what is the second movement? (p. 26)",
                "",
                [
                    row("GIVEN", "step", "First movement a = -4  |  Final position P = +5.", "We know the first strike moved the coin to minus 4, and it ended at plus 5."),
                    row("FORMULA", "formula", "P = a + b  =>  b = P - a.", "Using the formula P equals a plus b, the second movement b equals P minus a."),
                    row("SUBSTITUTE", "step", "b = 5 - (-4).", "Substitute P equals 5 and a equals minus 4."),
                    row("COMPUTE", "step", "b = 5 + 4 = +9 (4 units to reach 0, then 5 more units to reach +5!).", "Minus of minus 4 becomes plus 4, so 5 plus 4 equals plus 9!"),
                    row("ANSWER", "ans", "Second movement = +9 (9 units to the RIGHT).", "The second strike moved the coin 9 units to the right!"),
                ],
                {"type": "p2c2_p1_s10_p26_q1"}
            ),
            slide(
                "EXERCISE", "P. 27 Q2 • PATTERN",
                "p. 27 Q2: Multiple Strikes (1 - 2 + 3 - 4 + ... - 10)",
                "Q2: If multiple strikes cause movements 1, -2, 3, -4, ..., -10, what is the final position of the coin? (p. 27)",
                "",
                [
                    row("GIVEN", "step", "Movements: 1, -2, 3, -4, 5, -6, 7, -8, 9, -10.", "The coin takes 10 alternating strikes from plus 1 all the way to minus 10."),
                    row("PAIRING TRICK", "formula", "Group into 5 pairs: (1 - 2) + (3 - 4) + (5 - 6) + (7 - 8) + (9 - 10).", "Instead of jumping back and forth 10 times, group them into 5 neat pairs!"),
                    row("EACH PAIR", "step", "1 - 2 = -1  |  3 - 4 = -1  |  5 - 6 = -1  |  7 - 8 = -1  |  9 - 10 = -1.", "Every single pair equals minus 1!"),
                    row("MULTIPLY", "step", "5 pairs x (-1) = -5.", "Five pairs of minus 1 equal minus 5."),
                    row("ANSWER", "ans", "Final position of the coin = -5 (5 units left of 0).", "So the coin lands at minus 5!"),
                ],
                {"type": "p2c2_p1_s11_p27_q2"}
            ),
            slide(
                "EXERCISE", "TRY THIS P. 27 • FIG 1",
                "p. 27 Try This (1): Compare |a| and |b| (P Left of 0)",
                "Q(1): Starting from 0, what can you conclude about the magnitudes and directions of a and b in Figure 1? (p. 27)",
                "",
                [
                    row("OBSERVE ARROWS", "step", "Arrow 'a' starts at 0 and goes RIGHT (+ve); Arrow 'b' goes LEFT (-ve) past 0 to P.", "Look closely at Figure 1: arrow a starts at 0 and moves right, then arrow b reverses left past 0 to P."),
                    row("DIRECTIONS", "step", "a is POSITIVE (rightward)  |  b is NEGATIVE (leftward).", "So a is positive and b is negative."),
                    row("FINAL POSITION", "step", "P lies on the NEGATIVE side (left of 0), so a + b < 0.", "Because P lands to the left of 0, the leftward jump b went farther than a!"),
                    row("MAGNITUDE", "formula", "Leftward distance |b| is GREATER than rightward distance |a|  (|b| > |a|).", "That means the magnitude of b is strictly greater than the magnitude of a."),
                    row("ANSWER", "ans", "a > 0 (right), b < 0 (left), and |b| > |a|.", "Conclusion: a is positive, b is negative, and magnitude of b is greater than a!"),
                ],
                {"type": "p2c2_p1_s12_p27_try1"}
            ),
            slide(
                "EXERCISE", "TRY THIS P. 27 • FIG 2",
                "p. 27 Try This (2): Compare |a| and |b| (P Right of 0)",
                "Q(2): Starting from 0, what can you conclude about the magnitudes and directions of a and b in Figure 2? (p. 27)",
                "",
                [
                    row("OBSERVE ARROWS", "step", "Arrow 'a' starts at 0 and jumps far RIGHT; Arrow 'b' jumps LEFT to P (still right of 0).", "In Figure 2, arrow a jumps far to the right, and arrow b turns back left, stopping at P."),
                    row("DIRECTIONS", "step", "a is POSITIVE (rightward)  |  b is NEGATIVE (leftward).", "Again, a is positive and b is negative."),
                    row("FINAL POSITION", "step", "P stays on the POSITIVE side (right of 0), so a + b > 0.", "Since P stays to the right of 0, arrow b did not undo all of arrow a!"),
                    row("MAGNITUDE", "formula", "Rightward distance |a| is GREATER than leftward distance |b|  (|a| > |b|).", "Therefore, the magnitude of a is greater than the magnitude of b."),
                    row("ANSWER", "ans", "a > 0 (right), b < 0 (left), and |a| > |b|.", "Conclusion: a is positive, b is negative, and magnitude of a is greater than b!"),
                ],
                {"type": "p2c2_p1_s13_p27_try2"}
            ),
            slide(
                "EXERCISE", "TRY THIS P. 27 • FIG 3",
                "p. 27 Try This (3): Compare |a| and |b| (P Lands on 0)",
                "Q(3): Starting from 0, what can you conclude about the magnitudes and directions of a and b in Figure 3? (p. 27)",
                "",
                [
                    row("OBSERVE ARROWS", "step", "Arrow 'a' starts at 0 and goes LEFT; Arrow 'b' returns RIGHT and lands right back on 0!", "In Figure 3, arrow a goes left from 0, and arrow b comes right back to land on 0!"),
                    row("DIRECTIONS", "step", "a is NEGATIVE (leftward)  |  b is POSITIVE (rightward).", "Here a is negative and b is positive."),
                    row("FINAL POSITION", "step", "P = 0, which means a + b = 0.", "Since the final position P is 0, a plus b equals zero."),
                    row("MAGNITUDE", "formula", "Both distances are EQUAL: |a| = |b| (they are additive inverses: b = -a).", "That means a and b have the exact same magnitude in opposite directions!"),
                    row("ANSWER", "ans", "a < 0 (left), b > 0 (right), and |a| = |b|.", "Conclusion: a is negative, b is positive, and their magnitudes are equal!"),
                ],
                {"type": "p2c2_p1_s14_p27_try3"}
            ),
            slide(
                "CONCEPT", "TOKEN MODEL • P. 28",
                "Token Model: (+7) - (+18) Using Zero Pairs",
                "Q: Find (+7) - (+18) using green (+1) and red (-1) tokens. (p. 28)",
                "",
                [
                    row("START", "step", "Start with 7 green (+) tokens. We need to REMOVE 18 green (+) tokens!", "In the token model, green is plus 1, red is minus 1, and together one green and one red make a zero pair."),
                    row("PROBLEM", "step", "7 positives are NOT enough to take away 18 positives! We need 11 more.", "We only have 7 greens, so we cannot remove 18 greens yet!"),
                    row("ZERO PAIRS", "formula", "Add 11 ZERO PAIRS (11 green + 11 red = 0 added!) -> now 18 green & 11 red!", "Let us drop in 11 zero pairs — since each pair equals zero, the value stays 7, but now we have 18 green tokens!"),
                    row("REMOVE +18", "step", "Cross out all 18 green (+) tokens -> what is left in the set?", "Now remove all 18 green tokens! Look at what remains."),
                    row("ANSWER", "ans", "11 red (-) tokens remain => (+7) - (+18) = -11!", "11 red tokens remain, so 7 minus 18 equals minus 11!"),
                ],
                {"type": "p2c2_p1_s15_token_sub"}
            ),
            slide(
                "CONCEPT", "MATH TALK P. 28 • IMPORTANT",
                "Math Talk: Subtraction = Adding Additive Inverse",
                "Q: Using tokens, argue: (a) 7 - 18 = 7 + (-18) and (b) 4 - (-12) = 4 + 12. (p. 28)",
                "",
                [
                    row("RULE", "formula", "Subtracting an integer = Adding its ADDITIVE INVERSE: a - b = a + (-b).", "In general, subtracting any number is the exact same as adding its additive inverse."),
                    row("PART (a)", "step", "7 - 18: Adding 11 zero pairs & removing 18 greens leaves 11 reds = 7 + (-18) = -11.", "For 7 minus 18, removing 18 positives is the same as adding 18 negatives: both leave 11 red tokens, or minus 11."),
                    row("PART (b) SETUP", "step", "4 - (-12): Start with 4 greens. We must remove 12 reds -> add 12 zero pairs!", "For 4 minus minus 12, we start with 4 greens and want to remove 12 reds, so we add 12 zero pairs."),
                    row("REMOVE -12", "step", "Remove all 12 red (-) tokens -> 4 + 12 = 16 green (+) tokens remain!", "Removing those 12 reds leaves all 4 plus 12 equals 16 green tokens!"),
                    row("ANSWER", "ans", "7 - 18 = 7 + (-18) = -11  |  4 - (-12) = 4 + 12 = 16!", "So subtracting a negative always turns into addition!"),
                ],
                {"type": "p2c2_p1_s16_math_talk_inv"}
            ),
        ],
    },

    # ==================== PART 2: Multiplication of Integers, Token Bag & Patterns (pp. 29-34) ====================
    {
        "pnum": 2,
        "slug": "maths7_p2_ch2_part2_16x9",
        "slides": [
            slide(
                "CONCEPT", "SEC 2.2 • P. 29",
                "2.2 Multiplication: Positive Multiplier (+4 x -2)",
                "Q: Model 4 x 2, 4 x (-2), 4 x (-6), and 9 x (-7) using the empty-bag token model. (p. 29)",
                "Now let us unlock integer multiplication using a magic token bag! Watch what happens when we place tokens into an empty bag.",
                [
                    row("BAG RULE", "formula", "Start with an EMPTY bag. Positive multiplier = PLACE tokens INTO the bag.", "Every new multiplication starts with an empty bag. A positive multiplier means we place groups of tokens into the bag."),
                    row("4 x 2", "step", "Place 2 green (+) tokens, 4 times => 8 green tokens => 4 x 2 = +8.", "4 times 2 means placing 2 green tokens 4 times, giving plus 8."),
                    row("4 x (-2)", "step", "Place 2 red (-) tokens, 4 times => 8 red tokens => 4 x (-2) = -8.", "4 times minus 2 means placing 2 red tokens 4 times, giving minus 8."),
                    row("MORE EXAMPLES", "step", "4 x (-6) = 4 groups of 6 reds = -24  |  9 x (-7) = 9 groups of 7 reds = -63.", "Similarly, 4 times minus 6 is minus 24, and 9 times minus 7 is minus 63."),
                    row("ANSWER", "ans", "4 x (-2) = -8  |  4 x (-6) = -24  |  9 x (-7) = -63!", "Positive times negative always puts red tokens in, so the product is negative!"),
                ],
                {"type": "p2c2_p2_s1_bag_pos_mult"}
            ),
            slide(
                "CONCEPT", "SEC 2.2 • P. 30 • MATH TALK",
                "Negative Multiplier: (-4) x 2 = -8",
                "Q: How do we model (-4) x 2 using tokens in an empty bag? (pp. 29-30)",
                "",
                [
                    row("BAG RULE", "formula", "Negative multiplier = REMOVE tokens from the empty bag!", "When the multiplier is negative, instead of placing tokens, we remove tokens from the bag!"),
                    row("CHALLENGE", "step", "(-4) x 2 means: REMOVE 2 green (+) tokens, 4 times — from an EMPTY bag!", "Minus 4 times 2 means remove 2 green tokens 4 times. Wait — the bag is empty!"),
                    row("ZERO PAIRS", "step", "Drop in 2 zero pairs (2 green + 2 red) inside each of 4 groups (value still 0!).", "So we first place 2 zero pairs into the bag 4 times, keeping the bag's total at zero."),
                    row("REMOVE +2", "step", "Remove the 2 green (+) tokens from each of the 4 groups -> 8 red (-) tokens remain!", "Now remove 2 green tokens 4 times! Only 8 red tokens remain inside."),
                    row("ANSWER", "ans", "(-4) x 2 = -8 (8 negative tokens left in the bag!).", "That proves minus 4 times 2 equals minus 8!"),
                ],
                {"type": "p2c2_p2_s2_bag_neg_pos"}
            ),
            slide(
                "CONCEPT", "SEC 2.2 • P. 30 • IMPORTANT",
                "Negative x Negative: (-4) x (-2) = +8!",
                "Q: What happens when both integers are negative? Model (-4) x (-2) with tokens. (p. 30)",
                "",
                [
                    row("GIVEN", "step", "(-4) x (-2) means: REMOVE 2 red (-) tokens, 4 times from an empty bag!", "Now the big question: why does negative times negative equal positive? Let us watch the bag!"),
                    row("ZERO PAIRS", "step", "Place 2 zero pairs (2 green + 2 red) into the bag, 4 times (total value = 0).", "Start with an empty bag and place 2 zero pairs 4 times."),
                    row("REMOVE -2", "step", "Cross out and REMOVE 2 red (-) tokens, 4 times!", "Now remove 2 red tokens 4 times from those zero pairs!"),
                    row("WHAT REMAINS", "formula", "All 8 red tokens are gone — 8 GREEN (+) tokens are left in the bag!", "Removing all the debts leaves 8 green positive tokens behind!"),
                    row("ANSWER", "ans", "(-4) x (-2) = +8!  (Negative x Negative = POSITIVE!)", "So minus 4 times minus 2 equals plus 8!"),
                ],
                {"type": "p2c2_p2_s3_bag_neg_neg"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 31 • Q1(a)",
                "p. 31 Q1(a): 3 x (-2) Using Token Model",
                "Q1(a): Using the token interpretation, find the value of 3 x (-2). (p. 31)",
                "",
                [
                    row("GIVEN", "step", "Expression: 3 x (-2) -> Multiplier = +3, Multiplicand = -2.", "Here the multiplier is plus 3 and the multiplicand is minus 2."),
                    row("INTERPRETATION", "formula", "+3 means PLACE 2 red (-) tokens into the empty bag, 3 times.", "Positive multiplier 3 means place 2 red tokens into the empty bag 3 times."),
                    row("COUNT TOKENS", "step", "Total red tokens = 2 + 2 + 2 = 6 red (-) tokens.", "Counting them up: 2 plus 2 plus 2 gives 6 red tokens."),
                    row("SIGN CHECK", "step", "6 red tokens represent the negative integer -6.", "Six red tokens mean minus 6."),
                    row("ANSWER", "ans", "3 x (-2) = -6.", "So 3 times minus 2 equals minus 6!"),
                ],
                {"type": "p2c2_p2_s4_q1a"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 31 • Q1(b)",
                "p. 31 Q1(b): (-5) x (-2) Using Token Model",
                "Q1(b): Using the token interpretation, find the value of (-5) x (-2). (p. 31)",
                "",
                [
                    row("GIVEN", "step", "Expression: (-5) x (-2) -> Multiplier = -5, Multiplicand = -2.", "Both numbers are negative: minus 5 times minus 2."),
                    row("INTERPRETATION", "formula", "-5 means REMOVE 2 red (-) tokens from the bag, 5 times.", "Negative multiplier minus 5 means remove 2 red tokens 5 times."),
                    row("ZERO PAIRS", "step", "Place 2 zero pairs 5 times (10 green + 10 red) in the empty bag.", "Place 2 zero pairs 5 times into the empty bag."),
                    row("REMOVE REDS", "step", "Remove all 10 red (-) tokens -> 10 green (+) tokens remain!", "Remove all 10 red tokens, leaving 10 green tokens!"),
                    row("ANSWER", "ans", "(-5) x (-2) = +10.", "So minus 5 times minus 2 equals plus 10!"),
                ],
                {"type": "p2c2_p2_s5_q1b"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 31 • Q1(c)",
                "p. 31 Q1(c): (-4) x (-1) Using Token Model",
                "Q1(c): Using the token interpretation, find the value of (-4) x (-1). (p. 31)",
                "",
                [
                    row("GIVEN", "step", "Expression: (-4) x (-1) -> Multiplier = -4, Multiplicand = -1.", "We need to find minus 4 times minus 1."),
                    row("INTERPRETATION", "formula", "-4 means REMOVE 1 red (-) token from the bag, 4 times.", "Negative multiplier minus 4 means remove 1 red token 4 times."),
                    row("ZERO PAIRS", "step", "Place 1 zero pair 4 times (4 green + 4 red) into the empty bag.", "Drop 4 zero pairs into the empty bag."),
                    row("REMOVE REDS", "step", "Remove all 4 red (-) tokens -> 4 green (+) tokens remain!", "Remove all 4 red tokens, leaving 4 green tokens."),
                    row("ANSWER", "ans", "(-4) x (-1) = +4.", "So minus 4 times minus 1 equals plus 4!"),
                ],
                {"type": "p2c2_p2_s6_q1c"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 31 • Q1(d)",
                "p. 31 Q1(d): (-7) x 3 Using Token Model",
                "Q1(d): Using the token interpretation, find the value of (-7) x 3. (p. 31)",
                "",
                [
                    row("GIVEN", "step", "Expression: (-7) x 3 -> Multiplier = -7, Multiplicand = +3.", "Here the multiplier is minus 7 and the multiplicand is plus 3."),
                    row("INTERPRETATION", "formula", "-7 means REMOVE 3 green (+) tokens from the bag, 7 times.", "Minus 7 means remove 3 green tokens 7 times."),
                    row("ZERO PAIRS", "step", "Place 3 zero pairs 7 times (21 green + 21 red) into the empty bag.", "Place 21 zero pairs into the empty bag."),
                    row("REMOVE GREENS", "step", "Remove all 21 green (+) tokens -> 21 red (-) tokens remain!", "Remove all 21 green tokens, leaving 21 red tokens!"),
                    row("ANSWER", "ans", "(-7) x 3 = -21.", "So minus 7 times 3 equals minus 21!"),
                ],
                {"type": "p2c2_p2_s7_q1d"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 31 • Q2(a)",
                "p. 31 Q2(a): (-123) x 456 Without Calculating",
                "Q2(a): If 123 x 456 = 56088, without calculating, find the value of (-123) x 456. (p. 31)",
                "",
                [
                    row("GIVEN", "step", "123 x 456 = 56088  |  Find (-123) x 456.", "We are given 123 times 456 equals 56,088."),
                    row("MAGNITUDE RULE", "formula", "The magnitude of the product depends ONLY on |123| x |456| = 56088.", "Remember: changing signs does NOT change the magnitude of the product!"),
                    row("SIGN CHECK", "step", "One factor is NEGATIVE (-123) and one is POSITIVE (+456).", "Here one integer is negative and the other is positive."),
                    row("APPLY SIGN", "step", "Negative x Positive = NEGATIVE.", "Negative times positive gives a negative product."),
                    row("ANSWER", "ans", "(-123) x 456 = -56088.", "So minus 123 times 456 equals minus 56,088!"),
                ],
                {"type": "p2c2_p2_s8_q2a"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 31 • Q2(b)",
                "p. 31 Q2(b): (-123) x (-456) Without Calculating",
                "Q2(b): If 123 x 456 = 56088, without calculating, find the value of (-123) x (-456). (p. 31)",
                "",
                [
                    row("GIVEN", "step", "123 x 456 = 56088  |  Find (-123) x (-456).", "Now both factors are negative: minus 123 times minus 456."),
                    row("MAGNITUDE RULE", "formula", "Magnitude stays identical: 123 x 456 = 56088.", "The numerical magnitude is still 56,088."),
                    row("SIGN CHECK", "step", "Both factors are NEGATIVE (-123 and -456).", "Both integers carry a minus sign."),
                    row("APPLY SIGN", "step", "Negative x Negative = POSITIVE.", "Negative times negative always gives a positive product!"),
                    row("ANSWER", "ans", "(-123) x (-456) = +56088.", "So minus 123 times minus 456 equals plus 56,088!"),
                ],
                {"type": "p2c2_p2_s9_q2b"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 31 • Q2(c)",
                "p. 31 Q2(c): 123 x (-456) Without Calculating",
                "Q2(c): If 123 x 456 = 56088, without calculating, find the value of (123) x (-456). (p. 31)",
                "",
                [
                    row("GIVEN", "step", "123 x 456 = 56088  |  Find 123 x (-456).", "Here the first factor is positive and the second is negative."),
                    row("MAGNITUDE RULE", "formula", "Magnitude = 123 x 456 = 56088.", "The magnitude remains 56,088."),
                    row("SIGN CHECK", "step", "First factor is POSITIVE (+123), second is NEGATIVE (-456).", "We have one positive and one negative integer."),
                    row("APPLY SIGN", "step", "Positive x Negative = NEGATIVE.", "Positive times negative gives a negative product."),
                    row("ANSWER", "ans", "123 x (-456) = -56088.", "So 123 times minus 456 equals minus 56,088!"),
                ],
                {"type": "p2c2_p2_s10_q2c"}
            ),
            slide(
                "CONCEPT", "MATH TALK P. 31-32 • Q3",
                "Math Talk: Equivalent Token Sets & -4 x 2 as Addition",
                "Q3: Take 4 times token sets (a) 2 red, (b) 3 red + 1 green (wait: 4 red + 2 green = -2), (c) 6 red + 4 green. Check 5 x 4, and write -4 x 2 using addition! (pp. 31-32)",
                "",
                [
                    row("SAME VALUE (-2)", "step", "(a) 2 red = -2 | (b) 4 red + 2 green = -2 | (c) 6 red + 4 green = -2.", "Notice all three token sets represent minus 2 because extra zero pairs cancel out!"),
                    row("TAKE 4 TIMES", "formula", "4 x (each set) = 4 x (-2) = -8 in ALL 3 cases! Zero pairs never change the value.", "Placing any of those sets 4 times into the bag gives the exact same answer: minus 8!"),
                    row("CHECK 5 x 4", "step", "Similarly, 5 x (4 green) = 5 x (5 green + 1 red) = +20 every time!", "The same holds for 5 times 4: any token set representing +4 gives 20!"),
                    row("ADDITION VIEW", "step", "Removing +2 four times = Adding (-2) four times: (-2)+(-2)+(-2)+(-2) = -8.", "And since removing 2 positives equals adding 2 negatives, minus 4 times 2 is just adding minus 2 four times!"),
                    row("ANSWER", "ans", "Value depends ONLY on the integer (-2), and -4 x 2 = 4 x (-2) = -8!", "Token sets only look different — their mathematical value is identical!"),
                ],
                {"type": "p2c2_p2_s11_q3_equiv_sets"}
            ),
            slide(
                "CONCEPT", "PATTERNS • PP. 32-33 • PYQ",
                "Patterns in Multiplication & The Times-3 Table",
                "Q: Observe the patterns in 4 x 3, 3 x 3, ..., -3 x 3 and 4 x (-3), ..., (-3) x (-3), and summarise the 4 sign rules. (pp. 32-33)",
                "",
                [
                    row("PATTERN 1 (+3)", "step", "4x3=12, 3x3=9, 2x3=6, 1x3=3, 0x3=0, -1x3=-3, -2x3=-6 (drops by 3 each step!).", "When the multiplicand is +3, decreasing the multiplier by 1 decreases the product by 3 — straight into negatives!"),
                    row("PATTERN 2 (-3)", "step", "4x(-3)=-12, ..., 0x(-3)=0, (-1)x(-3)=+3, (-2)x(-3)=+6 (increases by +3 each step!).", "When the multiplicand is -3, decreasing the multiplier by 1 INCREASES the product by 3!"),
                    row("SAME SIGNS", "formula", "(+) x (+) = (+)   AND   (-) x (-) = (+)  [Same signs -> POSITIVE!].", "So when both integers have the SAME sign, the product is POSITIVE."),
                    row("OPPOSITE SIGNS", "formula", "(+) x (-) = (-)   AND   (-) x (+) = (-)  [Opposite signs -> NEGATIVE!].", "When one is positive and one is negative, the product is NEGATIVE."),
                    row("ANSWER", "ans", "Magnitude = |a| x |b|  |  Same Signs = +  |  Opposite Signs = -!", "That gives us the universal rule for multiplying any two integers!"),
                ],
                {"type": "p2c2_p2_s12_patterns_table3"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT PP. 33-34 • (a)-(c)",
                "pp. 33-34 (a)-(c): 4x(-3), (-6)x(-3), (-5)x(-1)",
                "Q(a)-(c): Find the products: (a) 4 x (-3), (b) (-6) x (-3), (c) (-5) x (-1). (pp. 33-34)",
                "",
                [
                    row("SIGN RULE", "formula", "Same signs -> POSITIVE (+)  |  Opposite signs -> NEGATIVE (-).", "Let us apply our sign rule step by step to parts a, b, and c."),
                    row("PART (a)", "step", "4 x (-3): Opposite signs (+ and -) => -(4 x 3) = -12.", "For part a: 4 times minus 3 has opposite signs, so minus 12."),
                    row("PART (b)", "step", "(-6) x (-3): Same signs (- and -) => +(6 x 3) = +18.", "For part b: minus 6 times minus 3 has the same signs, so plus 18."),
                    row("PART (c)", "step", "(-5) x (-1): Same signs (- and -) => +(5 x 1) = +5.", "For part c: minus 5 times minus 1 gives plus 5."),
                    row("ANSWER", "ans", "(a) -12   |   (b) +18   |   (c) +5.", "Answers: minus 12, 18, and 5!"),
                ],
                {"type": "p2c2_p2_s13_p33_abc"}
            ),
            slide(
                "EXERCISE", "FIGURE IT OUT P. 34 • (d)-(f)",
                "p. 34 (d)-(f): (-8)x4, (-9)x10, 10x(-17)",
                "Q(d)-(f): Find the products: (d) (-8) x 4, (e) (-9) x 10, (f) 10 x (-17). (p. 34)",
                "",
                [
                    row("SIGN RULE", "formula", "One negative + one positive factor -> Product is ALWAYS NEGATIVE!", "Notice all three expressions here have one negative and one positive integer!"),
                    row("PART (d)", "step", "(-8) x 4 = -(8 x 4) = -32.", "For part d: minus 8 times 4 equals minus 32."),
                    row("PART (e)", "step", "(-9) x 10 = -(9 x 10) = -90.", "For part e: minus 9 times 10 equals minus 90."),
                    row("PART (f)", "step", "10 x (-17) = -(10 x 17) = -170.", "For part f: 10 times minus 17 equals minus 170."),
                    row("ANSWER", "ans", "(d) -32   |   (e) -90   |   (f) -170.", "Answers: minus 32, minus 90, and minus 170!"),
                ],
                {"type": "p2c2_p2_s14_p34_def"}
            ),
        ],
    },

    # ==================== PART 3: Properties, Brahmagupta, Ex 1-2 & Live Magic Grid (pp. 34-38) ====================
    {
        "pnum": 3,
        "slug": "maths7_p2_ch2_part3_16x9",
        "slides": [
            slide(
                "CONCEPT", "IDENTITY & INVERSE • P. 34 • PYQ",
                "1 x a = a and -1 x a = -a (For All Integers)",
                "Q: Check if 1 x a = a and -1 x a = -a hold for negative integers too. (p. 34)",
                "",
                [
                    row("IDENTITY (1 x a)", "formula", "1 x a = a (placing 'a' tokens in the bag 1 time leaves 'a'!).", "Multiplying any integer a by 1 leaves it unchanged, even when a is negative, like 1 times minus 5 equals minus 5."),
                    row("TEST -1 x (+a)", "step", "If a = +7: (-1) x 7 = -7 (same magnitude, opposite sign!).", "When we multiply positive 7 by minus 1, we get its additive inverse minus 7."),
                    row("TEST -1 x (-a)", "step", "If a = -5: (-1) x (-5) = +5 = -(-5) (additive inverse of -5!).", "When we multiply minus 5 by minus 1, we get plus 5 — the additive inverse of minus 5!"),
                    row("GENERAL RULE", "formula", "-1 x a = -a (Additive Inverse of 'a') for ALL integers a!", "So multiplying ANY integer by minus 1 always gives its additive inverse!"),
                    row("ANSWER", "ans", "1 x a = a (Multiplicative Identity)  |  -1 x a = -a (Additive Inverse).", "1 is the multiplicative identity, and minus 1 flips the sign!"),
                ],
                {"type": "p2c2_p3_s1_one_negone"}
            ),
            slide(
                "CONCEPT", "COMMUTATIVITY • PP. 34-35 • PYQ",
                "Commutative Property: a x b = b x a & Table",
                "Q: Fill in the blanks in the p. 34 table and explain why integer multiplication is commutative. (pp. 34-35)",
                "",
                [
                    row("GIVEN TABLE", "step", "3x(-4) = (-4)x3 = -12  |  -15x(-8) = -8x(-15) = 120.", "Look at the pairs in the table: swapping the multiplier and multiplicand gives the exact same product!"),
                    row("BLANK 1 (-30 x 12)", "step", "-30 x 12 = -360   AND   12 x (-30) = -360.", "For minus 30 times 12 and 12 times minus 30, both blanks equal minus 360."),
                    row("BLANK 2 (14 x -5)", "step", "14 x (-5) = -70   =>   (-5) x 14 = -70 (Missing number = 14!).", "For minus 5 times blank equals minus 70, the missing number is 14."),
                    row("WHY IT HOLDS", "formula", "a x b = b x a: Both magnitude (|a|x|b|) AND sign stay identical when swapped!", "Neither the magnitude nor the sign changes when you swap, so integer multiplication is commutative!"),
                    row("ANSWER", "ans", "Blanks: -360, -360, and 14  |  Commutative Law: a x b = b x a.", "Commutative property holds for ALL integers!"),
                ],
                {"type": "p2c2_p3_s2_commutative_tbl"}
            ),
            slide(
                "CONCEPT", "BRAHMAGUPTA 628 CE • P. 35",
                "Brahmagupta's Rules: Fortune (Dhana) & Debt (Rna)",
                "Q: State Brahmagupta's rules for multiplication and division of positive and negative integers (628 CE). (p. 35)",
                "",
                [
                    row("HISTORICAL NOTE", "step", "Brahmasphutasiddhanta (628 CE) — 1st explicit sign rules in world history!", "In 628 CE, Indian mathematician Brahmagupta wrote the world's first complete rules for negative numbers!"),
                    row("VOCABULARY", "formula", "Fortune (Dhana) = POSITIVE (+)   |   Debt (Rna) = NEGATIVE (-).", "He called positive numbers fortune (dhana) and negative numbers debt (rna)."),
                    row("SAME SIGNS", "step", "Fortune x Fortune = Fortune (+)  |  Debt x Debt = Fortune (+).", "Product or quotient of two fortunes is a fortune; two debts is ALSO a fortune!"),
                    row("OPPOSITE SIGNS", "step", "Debt x Fortune = Debt (-)  |  Fortune x Debt = Debt (-).", "Product or quotient of a debt and a fortune is a debt!"),
                    row("ANSWER", "ans", "Same signs -> Fortune (+)  |  Opposite signs -> Debt (-) [for x and ÷!].", "These 4 lines work for BOTH multiplication and division!"),
                ],
                {"type": "p2c2_p3_s3_brahmagupta"}
            ),
            slide(
                "EXAMPLE", "EXAMPLE 1 • PP. 35-36 • PYQ",
                "Example 1: Mala's 50-MCQ Exam Score + Max & Min",
                "Q: An exam has 50 MCQs (+5 for correct, -2 for wrong). Find Mala's marks for 30 correct & 20 wrong, plus Max & Min possible marks. (pp. 35-36)",
                "",
                [
                    row("GIVEN", "step", "Total Qs = 50 | Correct = +5 marks | Wrong = -2 marks.", "In Mala's 50-question test, each right answer earns +5 and each wrong answer loses 2."),
                    row("MALA'S SCORE", "step", "30 x 5 + 20 x (-2) = 150 + (-40) = 110 marks!", "Mala got 30 right (150) and 20 wrong (minus 40), giving 110 marks."),
                    row("MAX POSSIBLE", "formula", "All 50 correct: 50 x (+5) = +250 marks!", "If a student gets all 50 right, the maximum score is 250 marks."),
                    row("MIN POSSIBLE", "formula", "All 50 wrong: 50 x (-2) = -100 marks!", "If all 50 are wrong, the minimum score is minus 100 marks."),
                    row("ANSWER", "ans", "Mala = 110 marks  |  Max = +250 marks  |  Min = -100 marks.", "Mala scored 110; the possible range is from minus 100 to plus 250!"),
                ],
                {"type": "p2c2_p3_s4_ex1_mala_mcq"}
            ),
            slide(
                "EXAMPLE", "EXAMPLE 2(a) • P. 36 • PYQ",
                "Example 2(a): Mining Shaft Elevator (From Ground 0)",
                "Q: An elevator descends at 3 m/min from ground level (0). What is its position after 1 hour (60 min)? Solve by both methods. (p. 36)",
                "",
                [
                    row("GIVEN", "step", "Start = 0 m | Speed = 3 m/min downward | Time = 1 hour = 60 min.", "An elevator descends into a mine shaft at 3 metres per minute for 1 hour."),
                    row("METHOD 1 (SUB)", "step", "Distance = 60 x 3 = 180 m down  =>  0 - 180 = -180 m.", "Method 1 uses subtraction: starting at 0 and descending 180 metres gives 0 minus 180 equals minus 180."),
                    row("METHOD 2 (RATE)", "formula", "Downward speed = -3 m/min  =>  Position = 60 x (-3) = -180 m.", "Method 2 uses integer velocity: minus 3 metres per minute times 60 minutes equals minus 180."),
                    row("MEANING", "step", "Negative sign means BELOW ground level.", "The minus sign tells us it is below ground."),
                    row("ANSWER", "ans", "Position after 1 hour = -180 m (180 metres below ground).", "So the elevator reaches 180 metres below ground!"),
                ],
                {"type": "p2c2_p3_s5_ex2a_elevator"}
            ),
            slide(
                "EXAMPLE", "EXAMPLE 2(b) • PP. 36-37 • PYQ",
                "Example 2(b): Elevator From +15 m After 45 Min",
                "Q: If the elevator begins descending at 3 m/min from 15 m above ground, find its position after 45 min using both methods. (pp. 36-37)",
                "",
                [
                    row("GIVEN", "step", "Start = +15 m | Downward speed = -3 m/min | Time = 45 min.", "Now the elevator starts 15 metres ABOVE ground (+15) and descends for 45 minutes."),
                    row("METHOD 1 (SUB)", "step", "Distance descended = 45 x 3 = 135 m  =>  15 - 135 = -120 m.", "By Method 1: 45 times 3 is 135 metres down, so 15 minus 135 equals minus 120."),
                    row("METHOD 2 (INT)", "formula", "Ending Position = 15 + 45 x (-3) = 15 + (-135) = -120 m.", "By Method 2: 15 plus 45 times minus 3 equals 15 plus minus 135, which is minus 120."),
                    row("CHECK", "step", "First 15 m reaches 0 (ground); remaining 120 m goes below ground!", "It drops 15 m to ground level, then 120 m deeper underground!"),
                    row("ANSWER", "ans", "Position after 45 minutes = -120 m (120 metres below ground).", "Both methods give 120 metres below ground!"),
                ],
                {"type": "p2c2_p3_s6_ex2b_elevator15"}
            ),
            slide(
                "ACTIVITY", "MAGIC GRID • P. 37 • LIVE CUTTING",
                "A Magic Grid of Integers: Live Round 1-4 Cutting",
                "Q: Follow the 4 rounds: Circle a number, strike out its row & column, repeat until 4 numbers are circled, then multiply them! (p. 37)",
                "Look at this Magic Grid! Watch how each round circles one number and slices out its entire row and column live!",
                [
                    row("ROUND 1 (-6)", "step", "Circle -6 (Row 1, Col 4) -> strike out Row 1 & Col 4!", "In Round 1, we circle minus 6 and cut out Row 1 and Column 4."),
                    row("ROUND 2 (14)", "step", "Circle 14 (Row 2, Col 2) -> strike out Row 2 & Col 2!", "In Round 2, we circle 14 and slice out Row 2 and Column 2."),
                    row("ROUND 3 (20)", "step", "Circle 20 (Row 4, Col 1) -> strike out Row 4 & Col 1!", "In Round 3, we circle 20 and cut out Row 4 and Column 1."),
                    row("ROUND 4 (18)", "step", "Only 18 (Row 3, Col 3) remains unstruck -> circle 18!", "In Round 4, only 18 is left unstruck — circle it!"),
                    row("ANSWER", "ans", "Product = (-6) x 14 x 20 x 18 = -30,240!", "Multiplying minus 6, 14, 20, and 18 gives minus 30,240!"),
                ],
                {"type": "p2c2_p3_s7_magic_grid_cut"}
            ),
            slide(
                "CONCEPT", "TRY THIS P. 38 • SECRET",
                "Magic Grid Secret: Why Product Is ALWAYS -30,240!",
                "Q: Try different numbers in the Magic Grid. Why is the product ALWAYS -30,240? How is the grid built? (p. 38)",
                "",
                [
                    row("TEST NEW PICK", "step", "Pick 8 (R1,C1), 21 (R2,C4), -6 (R3,C2), 30 (R4,C3) -> 8 x 21 x (-6) x 30 = -30,240!", "Pick ANY four cells from different rows and columns — you STILL get minus 30,240!"),
                    row("HOW IT'S BUILT", "formula", "Every cell = (Row Factor) x (Col Factor): Rows [2, -7, 3, 5] x Cols [4, -2, 6, -3]!", "Here is the secret: every entry is the product of a hidden Row number and a hidden Column number!"),
                    row("CHECK ROW 1", "step", "Row 1 (factor 2) x Cols [4, -2, 6, -3] = [8, -4, 12, -6] — EXACT match!", "Check Row 1: 2 times 4, minus 2, 6, minus 3 gives 8, minus 4, 12, minus 6!"),
                    row("WHY INVARIANT", "formula", "Every pick takes 1 cell from EACH row & EACH col = (2 x -7 x 3 x 5) x (4 x -2 x 6 x -3)!", "Because no two circled numbers share a row or column, you ALWAYS multiply all 4 row factors and all 4 column factors!"),
                    row("ANSWER", "ans", "Product = (-210) x (144) = -30,240 ALWAYS! Make your own by multiplying any 4 row x 4 col numbers!", "Minus 210 times 144 is ALWAYS minus 30,240!"),
                ],
                {"type": "p2c2_p3_s8_magic_grid_secret"}
            ),
        ],
    },
]
