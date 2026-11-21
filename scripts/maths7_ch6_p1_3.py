# Class 7 Maths (Ganita Prakash) Chapter 6: Number Play
# Parts 1 to 3 Slide Definitions & Voiceover Scripts (1 Question / 1 Subpart Per Slide)

PARTS_1_TO_3 = [
    {
        "part": 1,
        "slug": "maths7_ch6_part1_16x9",
        "title": "6.1 Numbers Tell Us Things: Height Line-Up & Logic",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 6.1 • P. 127 ★",
                "title": "Numbers Tell Us Things: Decoding the Height Line-Up Rule",
                "q": "What do the numbers 0, 1, 0, 2, 2, 2, 1 and 0, 0, 1, 2, 2, 5, 6 tell us? (p. 127)",
                "hook_vo": "Look at these seven stick-figure children lined up on horizontal height lines! Every child calls out a number in a speech bubble: 0, 1, 0, 2, 2, 2, 1. Then they shuffle places and call out 0, 0, 1, 2, 2, 5, 6! What secret information do these numbers reveal?",
                "diag": {"type": "ch6_p1_s1_height_bubbles_anim", "fullToSide": True},
                "rows": [
                    {"tag": "OBSERVE", "type": "step", "txt": "Each child faces LEFT (towards the front of the line) and counts people ahead.", "vo": "Look closely at which way the children are facing: they all face left toward the front of the line."},
                    {"tag": "THE RULE", "type": "formula", "txt": "Secret Rule: Each child calls out how many children IN FRONT are TALLER than them!", "vo": "Here is the exact rule: each child calls out the number of children standing in front of them who are taller than them!"},
                    {"tag": "CHECK 1ST LINE", "type": "step", "txt": "Child 1 sees 0 ahead -> 0. Child 2 is shorter than Child 1 -> 1. Child 3 is tallest -> 0!", "vo": "Check the first line: Child 1 has nobody ahead, so 0. Child 2 has 1 taller child ahead, so 1. Child 3 is taller than both, so 0!"},
                    {"tag": "CHECK REST", "type": "step", "txt": "Children 4, 5, 6 each see 2 taller ahead -> 2. Child 7 sees only Red taller -> 1.", "vo": "Children 4, 5, and 6 each have 2 taller children ahead, and Child 7 sees only the tall red child ahead, so 1."},
                    {"tag": "CHECK 2ND LINE", "type": "ans", "txt": "Rearranged: shortest moves to back -> sees 5 or 6 taller ahead! Rule verified.", "vo": "When they rearrange with the shortest children at the very back, the last two children see 5 and 6 taller children ahead. Verified!"}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "TRY THIS • P. 128 ★",
                "title": "Fill the Blank Speech Bubbles for the New Line-Up (p. 128)",
                "q": "Write down the number each child should say based on this rule for the arrangement on p. 128.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s2_blank_bubbles_128", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "7 children stand from left to right at different heights (tallest red is 6th).", "vo": "On page 128, 7 children stand in a new order from left to right, with blank speech bubbles above their heads."},
                    {"tag": "RULE", "type": "formula", "txt": "Count ONLY children to the LEFT (in front) who are STRICTLY TALLER.", "vo": "Remember the rule: count only the children standing to the left who are strictly taller."},
                    {"tag": "LEFT 1-4", "type": "step", "txt": "1st -> 0;  2nd (taller than 1st) -> 0;  3rd (shorter than 2nd) -> 1;  4th (tallest so far) -> 0.", "vo": "Child 1 says 0. Child 2 is taller than Child 1, so 0. Child 3 is shorter than Child 2, so 1. Child 4 is taller than all ahead, so 0!"},
                    {"tag": "RIGHT 5-7", "type": "step", "txt": "5th (shorter than 2,3,4) -> 3;  6th (Red, tallest of all) -> 0;  7th (shorter than 2,4,6) -> 3.", "vo": "Child 5 is shorter than 3 children ahead, so 3. Child 6 is tallest of all, so 0. Child 7 has 3 taller children ahead, so 3."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Sequence from left to right:  0,  0,  1,  0,  3,  0,  3.", "vo": "Final answer from left to right: 0, 0, 1, 0, 3, 0, 3!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1(a) • P. 128",
                "title": "Q1(a): Arrange Heights for Sequence 0, 1, 1, 2, 4, 1, 5",
                "q": "Arrange 7 stick figures (7 = tallest down to 1 = shortest) so the sequence reads: 0, 1, 1, 2, 4, 1, 5.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s3_q1a_seq", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Target sequence = [0, 1, 1, 2, 4, 1, 5] using 7 distinct heights (1 to 7).", "vo": "In Q1 part a, we need 7 distinct heights 1 to 7 that produce the callouts 0, 1, 1, 2, 4, 1, 5."},
                    {"tag": "RULE", "type": "formula", "txt": "Work backward or track relative rank: 1st = tallest (7) so 6th can still say '1'!", "vo": "Notice the 6th child says 1, meaning only ONE person ahead is taller than them — so 1st must be tallest 7, and 6th is 6!"},
                    {"tag": "STEP 1-4", "type": "step", "txt": "1st=7(0);  2nd=3(1 taller: 7);  3rd=5(1 taller: 7);  4th=4(2 taller: 7,5).", "vo": "Place heights 7, then 3, then 5, then 4. Check: 7 says 0, 3 says 1, 5 says 1, and 4 sees 7 and 5 taller so says 2!"},
                    {"tag": "STEP 5-7", "type": "step", "txt": "5th=1(4 taller: 7,3,5,4);  6th=6(1 taller: 7);  7th=2(5 taller: 7,6,5,4,3).", "vo": "Next put shortest 1 in 5th spot (says 4), 6 in 6th spot (says 1), and 2 at the end (says 5)."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Height Order: [7, 3, 5, 4, 1, 6, 2]  (matches cutouts F, C, B, G, A, D, E!).", "vo": "Final height order from tallest 7 to shortest 1: 7, 3, 5, 4, 1, 6, 2!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1(b) • P. 128",
                "title": "Q1(b): Arrange Heights for Sequence 0, 0, 0, 0, 0, 0, 0",
                "q": "Arrange 7 stick figures (7 = tallest down to 1 = shortest) so the sequence reads: 0, 0, 0, 0, 0, 0, 0.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s4_q1b_zeros", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Target sequence = [0, 0, 0, 0, 0, 0, 0] — every single child says '0'.", "vo": "In Q1 part b, every single child in the 7-person line must call out 0."},
                    {"tag": "MEANING", "type": "formula", "txt": "Saying '0' means ZERO people standing in front are taller than you.", "vo": "Saying 0 means nobody standing in front of you is taller than you."},
                    {"tag": "DEDUCTION", "type": "step", "txt": "Each child must be taller than ALL children standing to their left!", "vo": "For all 7 children to say 0, each child must be taller than everyone standing ahead of them."},
                    {"tag": "ORDER", "type": "step", "txt": "So heights must go from SHORTEST (1) on the left to TALLEST (7) on the right.", "vo": "That means we must line them up in strictly increasing order from shortest 1 on the left to tallest 7 on the right."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Height Order: [1, 2, 3, 4, 5, 6, 7] (Strictly Increasing).", "vo": "Final answer: 1, 2, 3, 4, 5, 6, 7 — shortest to tallest!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1(c) • P. 128",
                "title": "Q1(c): Arrange Heights for Sequence 0, 1, 2, 3, 4, 5, 6",
                "q": "Arrange 7 stick figures (7 = tallest down to 1 = shortest) so the sequence reads: 0, 1, 2, 3, 4, 5, 6.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s5_q1c_inc", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Target sequence = [0, 1, 2, 3, 4, 5, 6] for 7 children.", "vo": "In Q1 part c, the callouts increase one by one: 0, 1, 2, 3, 4, 5, 6."},
                    {"tag": "MEANING", "type": "formula", "txt": "Every child sees ALL people in front of them as taller!", "vo": "Notice that each child at position k sees all k minus 1 people in front of them as taller!"},
                    {"tag": "DEDUCTION", "type": "step", "txt": "Each child must be SHORTER than every child standing to their left.", "vo": "That means each child must be shorter than everyone standing ahead of them."},
                    {"tag": "ORDER", "type": "step", "txt": "So heights must go from TALLEST (7) on the left to SHORTEST (1) on the right.", "vo": "So we line them up in strictly decreasing order from tallest 7 on the left to shortest 1 on the right."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Height Order: [7, 6, 5, 4, 3, 2, 1] (Strictly Decreasing).", "vo": "Final answer: 7, 6, 5, 4, 3, 2, 1 — tallest to shortest!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1(d) • P. 128",
                "title": "Q1(d): Arrange Heights for Sequence 0, 1, 0, 1, 0, 1, 0",
                "q": "Arrange 7 stick figures (7 = tallest down to 1 = shortest) for sequence: 0, 1, 0, 1, 0, 1, 0.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s6_q1d_alt", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Target sequence = [0, 1, 0, 1, 0, 1, 0] — alternating 0s and 1s!", "vo": "In Q1 part d, the callouts alternate: 0, 1, 0, 1, 0, 1, 0."},
                    {"tag": "STRATEGY", "type": "formula", "txt": "Every odd position (1,3,5,7) says '0' -> must be taller than ALL ahead!", "vo": "Notice positions 1, 3, 5, and 7 all say 0, so each of them must be taller than everyone before them."},
                    {"tag": "PAIRING", "type": "step", "txt": "Build rising pairs where the 1st of each pair is slightly taller than the 2nd: (2,1), (4,3), (6,5).", "vo": "Group them into rising pairs where the second child in each pair is shorter than only their partner: 2 then 1, 4 then 3, 6 then 5!"},
                    {"tag": "CHECK", "type": "step", "txt": "2(0), 1(1: 2), 4(0), 3(1: 4), 6(0), 5(1: 6), 7(0). Every single callout matches!", "vo": "Check: 2 says 0, 1 says 1, 4 says 0, 3 says 1, 6 says 0, 5 says 1, and tallest 7 at the end says 0!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Height Order: [2, 1, 4, 3, 6, 5, 7].", "vo": "Final answer: 2, 1, 4, 3, 6, 5, 7!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1(e) • P. 128",
                "title": "Q1(e): Arrange Heights for Sequence 0, 1, 1, 1, 1, 1, 1",
                "q": "Arrange 7 stick figures (7 = tallest down to 1 = shortest) for sequence: 0, 1, 1, 1, 1, 1, 1.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s7_q1e_ones", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Target sequence = [0, 1, 1, 1, 1, 1, 1] — Child 1 says 0, ALL others say 1!", "vo": "In Q1 part e, the first child says 0, and every single child after them says 1."},
                    {"tag": "STRATEGY", "type": "formula", "txt": "Put the TALLEST child (7) at position 1 so everyone behind sees 7 as taller.", "vo": "Place the tallest child 7 at the very front so everyone behind counts at least 1 taller person."},
                    {"tag": "REMAINING 6", "type": "step", "txt": "To keep every remaining child's count at ONLY 1, none of them can see another shorter one ahead!", "vo": "To make sure none of the remaining 6 children count a second taller person, arrange 1 to 6 in increasing order!"},
                    {"tag": "CHECK", "type": "step", "txt": "7(0), 1(1), 2(1), 3(1), 4(1), 5(1), 6(1) — each of 1..6 only sees '7' taller!", "vo": "Check: 7 says 0, and 1, 2, 3, 4, 5, 6 each see only 7 taller ahead, so they all say 1!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Height Order: [7, 1, 2, 3, 4, 5, 6].", "vo": "Final answer: 7, 1, 2, 3, 4, 5, 6!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1(f) • P. 128",
                "title": "Q1(f): Arrange Heights for Sequence 0, 0, 0, 3, 3, 3, 3",
                "q": "Arrange 7 stick figures (7 = tallest down to 1 = shortest) for sequence: 0, 0, 0, 3, 3, 3, 3.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s8_q1f_threes", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Target sequence = [0, 0, 0, 3, 3, 3, 3] — first three say 0, last four say 3.", "vo": "In Q1 part f, the first three children say 0, and the last four children all say 3."},
                    {"tag": "FIRST 3", "type": "formula", "txt": "Put the 3 TALLEST children (5, 6, 7) in increasing order at the front -> 0, 0, 0!", "vo": "Place the 3 tallest children 5, 6, and 7 in increasing order at the front so all three say 0!"},
                    {"tag": "LAST 4", "type": "step", "txt": "All 4 remaining children (1, 2, 3, 4) are shorter than 5, 6, 7 -> already count 3 taller!", "vo": "Now all 4 remaining children 1, 2, 3, and 4 are shorter than 5, 6, and 7, so they already count 3 taller ahead."},
                    {"tag": "KEEP AT 3", "type": "step", "txt": "Arrange 1, 2, 3, 4 in increasing order so none of them add extra taller counts!", "vo": "Arrange 1, 2, 3, 4 in increasing order so their count stays exactly 3!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "Height Order: [5, 6, 7, 1, 2, 3, 4]. Verified!", "vo": "Final answer: 5, 6, 7, 1, 2, 3, 4!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q2(a-c) • P. 128 ★",
                "title": "Q2(a, b, c): Always, Sometimes, or Never True? (Part A)",
                "q": "Identify: (a) Says '0' => tallest; (b) Tallest => says '0'; (c) First person's number is '0'.",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s9_q2_abc", "fullToSide": False},
                "rows": [
                    {"tag": "Q2(a)", "type": "step", "txt": "(a) 'If a person says 0, they are the tallest.' -> False if shortest stands 1st! ONLY SOMETIMES TRUE.", "vo": "Part a: Even the shortest child says 0 when standing first in line. So Statement a is Only Sometimes True."},
                    {"tag": "Q2(b)", "type": "formula", "txt": "(b) 'If a person is the tallest, their number is 0.' -> Nobody is taller ahead! ALWAYS TRUE.", "vo": "Part b: Nobody in the group is taller than the tallest person, so they always count 0. Always True!"},
                    {"tag": "Q2(c)", "type": "formula", "txt": "(c) 'The first person's number is 0.' -> 0 people stand in front of them! ALWAYS TRUE.", "vo": "Part c: Nobody stands in front of the first person, so their number is Always True: 0!"},
                    {"tag": "KEY DISTINCTION", "type": "step", "txt": "Notice: 'Tallest => 0' is Always True, while its converse '0 => Tallest' is Only Sometimes True!", "vo": "Remember this logic trap: tallest implies 0 is always true, but saying 0 does not guarantee being the tallest!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "(a) Only Sometimes True;   (b) Always True;   (c) Always True.", "vo": "Answers: a is Only Sometimes True, b is Always True, and c is Always True."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q2(d-f) • P. 128 ★ PYQ",
                "title": "Q2(d, e, f): Middle '0', Largest Number & Group of 8",
                "q": "Identify: (d) Middle person can't say '0'; (e) Largest number => shortest; (f) Max number for 8 people?",
                "hook_vo": "",
                "diag": {"type": "ch6_p1_s10_q2_def", "fullToSide": False},
                "rows": [
                    {"tag": "Q2(d)", "type": "step", "txt": "(d) 'If not 1st or last, cannot say 0.' -> False if taller than all ahead! ONLY SOMETIMES TRUE.", "vo": "Part d: A middle person WILL say 0 whenever they are taller than everyone ahead of them. Only Sometimes True!"},
                    {"tag": "Q2(e)", "type": "step", "txt": "(e) 'Person calling largest number is shortest.' -> False if shortest is 1st (says 0)! ONLY SOMETIMES TRUE.", "vo": "Part e: If the shortest person stands 1st and says 0, then someone else calls the largest number. Only Sometimes True!"},
                    {"tag": "Q2(f) RULE", "type": "formula", "txt": "(f) In a group of N people, at most (N - 1) people stand in front of the last person.", "vo": "Part f: In a group of 8 people, at most 7 people can stand in front of the very last person."},
                    {"tag": "CALCULATE", "type": "step", "txt": "When the shortest person stands 8th (very back), all 7 ahead are taller -> says 7!", "vo": "If the shortest person stands 8th, all 7 people ahead are taller, so they call out 7."},
                    {"tag": "ANSWER", "type": "ans", "txt": "(d) Only Sometimes True;   (e) Only Sometimes True;   (f) Largest number = 7.", "vo": "Answers: d and e are Only Sometimes True, and the largest possible number for 8 people is 7!"}
                ]
            }
        ]
    },
    {
        "part": 2,
        "slug": "maths7_ch6_part2_16x9",
        "title": "6.2 Picking Parity: Dot Proofs, Puzzles & Expressions",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 6.2 • P. 129-130 ★ PYQ",
                "title": "Kishor's 5-Box Odd Puzzle (= 30) & Parity Dot-Pair Proofs",
                "q": "Can 5 odd cards (1, 3, 5, 7, 9, 11, 13) add up to 30? Prove using dot pairs (pp. 129-130).",
                "hook_vo": "Kishor has five empty boxes and odd number cards 1, 3, 5, 7, 9, 11, 13. He wants five cards to add up to 30! Can you do it, or is it a mathematical trap? Watch how dot pairs prove it in 10 seconds!",
                "diag": {"type": "ch6_p2_s1_kishor_parity_dots", "fullToSide": True},
                "rows": [
                    {"tag": "EVEN & ODD", "type": "formula", "txt": "Even = exact pairs of dots (2k).   Odd = exact pairs + 1 leftover dot (2k + 1).", "vo": "Every even number arranges neatly into pairs of dots, while every odd number always leaves 1 extra single dot."},
                    {"tag": "2 & 3 ODDS", "type": "step", "txt": "2 Odds: 1 + 1 leftover = 1 new pair -> EVEN!   3 Odds: 1 leftover remains -> ODD!", "vo": "Add two odd numbers and their leftover dots pair up to make EVEN. Add three odds and 1 dot remains, making ODD!"},
                    {"tag": "4, 5, 6 ODDS", "type": "step", "txt": "4 Odds -> EVEN;   5 Odds -> ODD;   6 Odds -> EVEN.  (Odd count of odds = ODD!)", "vo": "So 4 odds sum to even, 5 odds sum to odd, and 6 odds sum to even."},
                    {"tag": "TEST KISHOR", "type": "step", "txt": "All cards are ODD, and 5 boxes = ODD count -> Sum of 5 cards MUST BE ODD!", "vo": "In Kishor's puzzle, all cards are odd and 5 boxes is an odd count, so the sum must be odd."},
                    {"tag": "CONCLUSION", "type": "ans", "txt": "IMPOSSIBLE! 30 is EVEN, so 5 odd cards can NEVER add up to 30.", "vo": "Since 30 is even, Kishor's puzzle is mathematically impossible!"}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "AGE PUZZLE • P. 130 ★ PYQ",
                "title": "Martin & Maria's Ages: Can Consecutive Ages Sum to 112?",
                "q": "Martin and Maria were born 1 year apart. Maria says their ages sum to 112. Is this possible? (p. 130)",
                "hook_vo": "",
                "diag": {"type": "ch6_p2_s2_martin_maria_112", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Born 1 year apart => their ages are two CONSECUTIVE numbers (n and n + 1).", "vo": "Because Martin and Maria were born one year apart, their ages are two consecutive counting numbers."},
                    {"tag": "PARITY CHECK", "type": "step", "txt": "Counting numbers alternate (Odd, Even, Odd...). So one age is EVEN and one is ODD!", "vo": "In any two consecutive numbers, one is always even and the other is always odd."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Parity Rule:  Even + Odd = ALWAYS ODD (1 leftover dot remains!).", "vo": "Adding an even number and an odd number always gives an odd sum!"},
                    {"tag": "CHECK 112", "type": "step", "txt": "Maria claims Sum = 112 (EVEN!). Check: 55 + 56 = 111,  56 + 57 = 113.", "vo": "55 plus 56 is 111, and 56 plus 57 is 113 — you can never land on 112!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "NOT POSSIBLE! Sum of two consecutive numbers is always ODD, never 112 (even).", "vo": "Final answer: Not possible, because the parity of two consecutive ages is always odd."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1(a-d) • P. 131",
                "title": "Q1(a–d): Finding Parity of Combined Even & Odd Sums",
                "q": "Find the parity of: (a) 2 evens + 2 odds, (b) 2 odds + 3 evens, (c) 5 evens, (d) 8 odds (p. 131).",
                "hook_vo": "",
                "diag": {"type": "ch6_p2_s3_q1_sums_parity", "fullToSide": False},
                "rows": [
                    {"tag": "PART (a)", "type": "step", "txt": "(a) 2 evens + 2 odds = (E + E) + (O + O) = Even + Even = EVEN.", "vo": "Part a: 2 evens add to even, and 2 odds add to even, so Even plus Even equals EVEN."},
                    {"tag": "PART (b)", "type": "step", "txt": "(b) 2 odds + 3 evens = (O + O) + (E + E + E) = Even + Even = EVEN.", "vo": "Part b: 2 odds pair up to even, and 3 evens add to even, giving EVEN."},
                    {"tag": "PART (c)", "type": "step", "txt": "(c) Sum of 5 even numbers = adding 5 sets of pairs -> ALWAYS EVEN.", "vo": "Part c: adding any number of even numbers keeps all dots in pairs, so EVEN."},
                    {"tag": "PART (d)", "type": "formula", "txt": "(d) Sum of 8 (an EVEN count) odd numbers = 4 pairs of leftover dots -> EVEN!", "vo": "Part d: 8 is an even count of odd numbers, so their 8 leftover dots form 4 pairs — giving EVEN!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "(a) Even,   (b) Even,   (c) Even,   (d) Even.", "vo": "All four parts a, b, c, and d are EVEN!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q2 • P. 131 ★ PYQ",
                "title": "Q2: Lakpa's Piggy Bank (₹1, ₹5, ₹10 Coins Totaling ₹205)",
                "q": "Lakpa has ODD ₹1 coins, ODD ₹5 coins, and EVEN ₹10 coins. He got ₹205. Did he make a mistake?",
                "hook_vo": "",
                "diag": {"type": "ch6_p2_s4_lakpa_coins_205", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Count of ₹1 = ODD;  Count of ₹5 = ODD;  Count of ₹10 = EVEN;  Claimed Total = ₹205.", "vo": "Lakpa has an odd number of 1-rupee coins, an odd number of 5-rupee coins, and an even number of 10-rupee coins."},
                    {"tag": "VALUE 1 & 5", "type": "step", "txt": "₹1 total = (Odd) × 1 = ODD.   ₹5 total = (Odd) × 5 = ODD.", "vo": "Odd times 1 rupee is ODD, and odd times 5 rupees is ODD."},
                    {"tag": "VALUE 10", "type": "step", "txt": "₹10 total = (Even) × 10 = EVEN (every multiple of 10 is even).", "vo": "And any count of 10-rupee coins gives an EVEN value."},
                    {"tag": "TOTAL PARITY", "type": "formula", "txt": "Total = Odd + Odd + Even = (Odd + Odd) + Even = Even + Even = ALWAYS EVEN!", "vo": "Adding them: Odd plus Odd is Even, and Even plus Even is ALWAYS EVEN!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "YES, Lakpa made a mistake! True total must be EVEN, so it can NEVER be ₹205 (odd).", "vo": "Yes, Lakpa made a mistake! His true total must be even, so it can never be 205 rupees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q3(d-g) • P. 131",
                "title": "Q3(d–g): Parity Rules for Subtraction (even − odd, etc.)",
                "q": "Find the parity for: (d) even − even, (e) odd − odd, (f) even − odd, (g) odd − even (p. 131).",
                "hook_vo": "",
                "diag": {"type": "ch6_p2_s5_q3_subtraction_parity", "fullToSide": False},
                "rows": [
                    {"tag": "RULE (d)", "type": "step", "txt": "(d) even - even = EVEN (e.g. 10 - 4 = 6; pairs minus pairs leave exact pairs).", "vo": "Part d: even minus even removes full pairs from full pairs, leaving EVEN."},
                    {"tag": "RULE (e)", "type": "step", "txt": "(e) odd - odd = EVEN (e.g. 9 - 3 = 6; the 1 leftover dot cancels out!).", "vo": "Part e: odd minus odd cancels the extra leftover 1 dot, leaving EVEN!"},
                    {"tag": "RULE (f)", "type": "formula", "txt": "(f) even - odd = ODD (e.g. 10 - 3 = 7; subtracting an odd breaks 1 pair!).", "vo": "Part f: even minus odd breaks one pair and leaves 1 dot, so ODD!"},
                    {"tag": "RULE (g)", "type": "formula", "txt": "(g) odd - even = ODD (e.g. 9 - 4 = 5; the 1 leftover dot stays behind!).", "vo": "Part g: odd minus even removes only full pairs, so the 1 leftover dot remains, giving ODD!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "(d) Even,   (e) Even,   (f) Odd,   (g) Odd — identical to addition parity!", "vo": "Answers: Even, Even, Odd, Odd — subtraction follows the exact same parity rules as addition!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "GRIDS PARITY • P. 131-132 ★ PYQ",
                "title": "Small Squares in Grids: Parity of m × n Without Multiplying",
                "q": "Find the parity of small squares in (a) 27 × 13, (b) 42 × 78, (c) 135 × 654 without multiplying.",
                "hook_vo": "Look at a 3-by-3 grid: 9 squares (odd). Look at a 3-by-4 grid: 12 squares (even). How can you tell the parity of a huge 135-by-654 grid in 2 seconds WITHOUT multiplying? Let us see!",
                "diag": {"type": "ch6_p2_s6_grid_squares_parity", "fullToSide": True},
                "rows": [
                    {"tag": "GENERAL RULE", "type": "formula", "txt": "Product m × n is ODD only if BOTH m and n are ODD. If at least one is EVEN => EVEN!", "vo": "Rule: m times n is ODD only if BOTH dimensions are odd; if even one dimension is even, the grid is EVEN!"},
                    {"tag": "PART (a)", "type": "step", "txt": "(a) 27 × 13: 27 is ODD and 13 is ODD -> Odd × Odd = ODD.", "vo": "Part a, 27 times 13: both 27 and 13 are odd, so the number of squares is ODD."},
                    {"tag": "PART (b)", "type": "step", "txt": "(b) 42 × 78: 42 is EVEN and 78 is EVEN -> Even × Even = EVEN.", "vo": "Part b, 42 times 78: both are even, so the product is EVEN."},
                    {"tag": "PART (c)", "type": "step", "txt": "(c) 135 × 654: 135 is ODD, 654 is EVEN -> Odd × Even = EVEN.", "vo": "Part c, 135 times 654: since 654 is even, Odd times Even is EVEN!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "(a) Odd,  (b) Even,  (c) Even — solved instantly without multiplying!", "vo": "Answers: a is Odd, b is Even, and c is Even!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "EXPRESSIONS • P. 132-133 ★ PYQ",
                "title": "Parity of Expressions (3n+4) & Formulas 2n and 2n − 1",
                "q": "Analyze 3n+4; find always-even & always-odd expressions, 100th even/odd & nth term formulas (pp. 132-133).",
                "hook_vo": "",
                "diag": {"type": "ch6_p2_s7_expr_parity_2n", "fullToSide": False},
                "rows": [
                    {"tag": "TEST 3n + 4", "type": "step", "txt": "n=3 -> 13 (odd);  n=8 -> 28 (even);  n=10 -> 34 (even). So 3n+4 varies!", "vo": "For 3n plus 4: n equals 3 gives 13 odd, while n equals 8 gives 28 even — so it can be either."},
                    {"tag": "ALWAYS EVEN/ODD", "type": "step", "txt": "Always Even: 2n, 100p, 48w - 2.   Always Odd: 2m + 1, 4n + 3, 6n + 5.", "vo": "Multiples of an even number like 2n or 100p are always even; adding an odd number like 2m plus 1 or 4n plus 3 makes it always odd!"},
                    {"tag": "ALL EVENS/ODDS", "type": "formula", "txt": "nth Even = 2n (100th = 200).   nth Odd = 2n - 1 (100th = 200 - 1 = 199).", "vo": "To list all even numbers use 2n, so the 100th even is 200. Subtract 1 for the nth odd: 2n minus 1, so the 100th odd is 199!"},
                    {"tag": "WHY NOT 6k+2?", "type": "step", "txt": "6k + 2 gives 8, 14, 20... (misses 2, 4, 6, 10!). Only 2n hits EVERY even number.", "vo": "Notice 6k plus 2 skips evens like 4, 6, and 10, whereas 2n captures every single even number."},
                    {"tag": "ANSWER", "type": "ans", "txt": "nth Even = 2n (100th = 200);   nth Odd = 2n - 1 (100th = 199).", "vo": "Final formulas: nth even is 2n, and nth odd is 2n minus 1!"}
                ]
            }
        ]
    },
    {
        "part": 3,
        "slug": "maths7_ch6_part3_16x9",
        "title": "6.3 Circle-Sum Grids & Systematic 3x3 Magic Square Proof",
        "slides": [
            {
                "mode": "EXERCISE",
                "badge": "SEC 6.3 GRIDS • P. 133 ★",
                "title": "3×3 Circle-Sum Grids (1–9 Without Repetition, p. 133)",
                "q": "Understand the yellow circle sums and fill both 3×3 grids on p. 133 using 1–9 once each.",
                "hook_vo": "",
                "diag": {"type": "ch6_p3_s1_circle_sum_grids", "fullToSide": False},
                "rows": [
                    {"tag": "RULE", "type": "formula", "txt": "Use digits 1–9 ONCE each; yellow circles show the sum of each row and column.", "vo": "Each 3-by-3 grid uses digits 1 to 9 once, and yellow circles give each row and column sum."},
                    {"tag": "GRID 1 CLUE", "type": "step", "txt": "Grid 1: Row 1 starts with 9 (sum 13 -> other two sum 4 = 1 + 3!). Col 2 sum = 9.", "vo": "In Grid 1, Row 1 starts with 9 and sums to 13, so the other two cells must be 1 and 3!"},
                    {"tag": "GRID 1 SOLVE", "type": "step", "txt": "Grid 1: [9, 1, 3]=13;  [8, 2, 4]=14;  [7, 6, 5]=18. Cols: 24, 9, 12!", "vo": "Filling the rest gives rows [9,1,3], [8,2,4], [7,6,5] — and columns sum to 24, 9, and 12!"},
                    {"tag": "GRID 2 CLUE", "type": "step", "txt": "Grid 2: Row 3 sums to 6 (must be 1+2+3!), ending in 3 -> [1, 2, 3]. Row 1 = 24 -> [7, 8, 9]!", "vo": "In Grid 2, Row 3 sums to 6, which can only be 1, 2, 3! And Row 1 sums to 24, which can only be 7, 8, 9!"},
                    {"tag": "GRID 2 ANS", "type": "ans", "txt": "Grid 2: [7,8,9]=24;  [4,6,5]=15;  [1,2,3]=6. Cols: 12, 16, 17!", "vo": "And Row 2 is [4, 6, 5], giving column sums 12, 16, and 17. Both solved!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "IMPOSSIBLE GRID & SUM 45 • P. 134",
                "title": "Why Some Grids Are Impossible (5 & 26) & The 45-Sum Rule",
                "q": "Why is the grid with sums 5 and 26 impossible? Why do row sums always total 45? (p. 134)",
                "hook_vo": "Look at the puzzle on page 134: row 1 asks for a sum of 5, and column 3 asks for a sum of 26! Why can you try forever and NEVER solve it? And why do the three row sums ALWAYS add up to 45?",
                "diag": {"type": "ch6_p3_s2_impossible_5_26_45", "fullToSide": True},
                "rows": [
                    {"tag": "MIN & MAX SUM", "type": "formula", "txt": "Using 1–9 once: Minimum 3-cell sum = 1 + 2 + 3 = 6;  Maximum = 9 + 8 + 7 = 24.", "vo": "With digits 1 to 9 used once, the smallest 3-cell sum is 1+2+3 = 6, and the largest is 9+8+7 = 24."},
                    {"tag": "IMPOSSIBLE", "type": "step", "txt": "Grid has circle 5 (< 6) and circle 26 (> 24) => BOTH are impossible!", "vo": "Because 5 is below 6 and 26 is above 24, that grid is mathematically impossible!"},
                    {"tag": "VIDYA'S 45", "type": "step", "txt": "All 3 rows together contain every digit 1 to 9 exactly once!", "vo": "Look at Vidya's discovery: all three rows together contain digits 1 to 9 once."},
                    {"tag": "SUM 1 TO 9", "type": "formula", "txt": "1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 = 45 (and all 6 circles = 45 + 45 = 90!).", "vo": "Adding 1 to 9 gives 45! So row sums always total 45, column sums total 45, and all 6 circles total 90!"},
                    {"tag": "MAGIC DEF", "type": "ans", "txt": "A Magic Square has ALL rows, columns, and both diagonals equal to the same Magic Sum.", "vo": "A Magic Square is a grid where every row, column, and diagonal adds up to the exact same magic sum!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "MAGIC SQUARE PROOF • P. 134-136 ★ IMPORTANT",
                "title": "Systematic 3×3 Magic Square Proof: Sum = 15, Centre = 5, 1 & 9 Edges",
                "q": "Derive Observations 1, 2, and 3 for a 1–9 Magic Square without random guessing (pp. 134-136).",
                "hook_vo": "There are 3,62,880 ways to fill a 3-by-3 grid with 1 to 9! Instead of guessing blindly, let us use 3 clever deductions to lock the Magic Sum, the exact Centre number, and where 1 and 9 must sit!",
                "diag": {"type": "ch6_p3_s3_magic_obs_1_2_3", "fullToSide": True},
                "rows": [
                    {"tag": "OBSERVATION 1", "type": "formula", "txt": "3 equal rows total 45 => Magic Sum = 45 ÷ 3 = 15 (every row, col, diagonal = 15!).", "vo": "Observation 1: Since 3 equal rows total 45, the Magic Sum must be 45 divided by 3, which is 15!"},
                    {"tag": "WHY NOT 9 OR 1?", "type": "step", "txt": "If 9 at center, 8 shares a line -> 9+8=17 > 15! If 1 at center, 1+2=3 needs 12 (impossible!).", "vo": "Observation 2: 9 in the center fails because 9 plus 8 is 17! 1 in the center fails because 1 plus 2 needs 12! Only 5 works!"},
                    {"tag": "OBSERVATION 2", "type": "formula", "txt": "The centre cell of a 1–9 Magic Square MUST be 5!", "vo": "So the center of a 1-to-9 magic square MUST be 5!"},
                    {"tag": "OBSERVATION 3", "type": "step", "txt": "A corner sits on 3 lines, needing 3 pairs for 15; '1' only has 2 pairs (5+9, 6+8)!", "vo": "Observation 3: A corner needs 3 different pairs to make 15, but 1 only has two pairs: 5+9 and 6+8! So 1 and 9 cannot sit in corners!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "1 and 9 MUST sit in the middle boundary edges (e.g. [1, 5, 9] row or column).", "vo": "Therefore, 1 and 9 must sit in opposite middle edge positions, giving our center line [1, 5, 9]!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q1-Q2 • P. 136 ★",
                "title": "Q1 & Q2 (p. 136): Unique 1–9 Magic Square & Creating 2–10",
                "q": "How many unique 1–9 magic squares exist? Create a magic square using 2–10 (p. 136).",
                "hook_vo": "",
                "diag": {"type": "ch6_p3_s4_magic_1_9_and_2_10", "fullToSide": False},
                "rows": [
                    {"tag": "FILL 1–9", "type": "step", "txt": "With [1, 5, 9] in middle col, 1 needs (6+8) in its row -> Row 1 = [8, 1, 6].", "vo": "With [1, 5, 9] in the middle column, 1 needs 6 and 8 in its row, giving [8, 1, 6] on top."},
                    {"tag": "FINISH 1–9", "type": "step", "txt": "Complete remaining cells to sum to 15: Row 2 = [3, 5, 7], Row 3 = [4, 9, 2].", "vo": "Filling the remaining cells to hit 15 gives Row 2 as [3, 5, 7] and Row 3 as [4, 9, 2]!"},
                    {"tag": "Q1 UNIQUE", "type": "formula", "txt": "Q1: There is ONLY 1 unique 1–9 magic square (ignoring rotations and reflections).", "vo": "Question 1: Ignoring rotations and reflections, there is only 1 unique 1-to-9 magic square!"},
                    {"tag": "Q2 STRATEGY", "type": "step", "txt": "Q2 (2–10): Simply ADD +1 to every single cell of the 1–9 magic square!", "vo": "Question 2: To build a 2-to-10 magic square, simply add 1 to every cell!"},
                    {"tag": "Q2 ANSWER", "type": "ans", "txt": "2–10 Square: [9,2,7 / 4,6,8 / 5,10,3] — new Magic Sum = 15 + 3 = 18!", "vo": "This gives [9, 2, 7 / 4, 6, 8 / 5, 10, 3], with magic sum 18!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "Q3-Q5 • P. 136 ★ PYQ",
                "title": "Q3–Q5 (p. 136): Transformations (+1, ×2) & Any 9 Consecutive Numbers",
                "q": "Check (a) +1 and (b) ×2 on a magic square; what other operations work? Any 9 consecutive (p. 136).",
                "hook_vo": "",
                "diag": {"type": "ch6_p3_s5_magic_transforms_q3_5", "fullToSide": False},
                "rows": [
                    {"tag": "Q3(a) ADD +1", "type": "step", "txt": "Add +1 to all cells: still a magic square! Each line of 3 adds +3 -> New Sum = 15 + 3 = 18.", "vo": "Adding 1 to every cell keeps all lines equal, increasing the magic sum by 3 to 18."},
                    {"tag": "Q3(b) DOUBLE ×2", "type": "step", "txt": "Multiply all cells by 2: [16,2,12 / 6,10,14 / 8,18,4]. New Sum = 15 × 2 = 30!", "vo": "Doubling every cell doubles every line sum, making the new magic sum 30!"},
                    {"tag": "Q4 OPERATIONS", "type": "formula", "txt": "Q4: Adding, subtracting, multiplying, or dividing ALL cells by any constant works!", "vo": "In Q4, adding, subtracting, multiplying, or dividing every cell by the same constant always produces a valid magic square!"},
                    {"tag": "Q5 CONSECUTIVE", "type": "step", "txt": "Q5: For any 9 consecutive numbers starting at s, add (s - 1) to every cell of 1–9.", "vo": "In Q5, for any 9 consecutive numbers starting at s, add s minus 1 to every cell of the 1-to-9 square!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "+k adds 3k to Magic Sum;  ×k multiplies Magic Sum by k. Both preserve magic property!", "vo": "Rule: adding k adds 3k to the magic sum, and multiplying by k multiplies the magic sum by k!"}
                ]
            }
        ]
    }
]
