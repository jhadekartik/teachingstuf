# Class 7 Maths (Ganita Prakash) Chapter 5: Parallel and Intersecting Lines
# Parts 4 to 6 Slide Definitions & Voiceover Scripts

PARTS_4_TO_6 = [
    {
        "part": 4,
        "slug": "maths7_ch5_part4_16x9",
        "title": "Alternate Angles, Co-Interior Angles & Worked Examples 1-4",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 5.8 • ACTIVITY 6 ★ PYQ",
                "title": "Alternate Angles (Z-Shape) & Proof via Corresponding + VOA",
                "q": "Prove that alternate angles ∠d and ∠f on parallel lines are always equal (Fig. 5.25, p. 120).",
                "hook_vo": "Look at the glowing Z-shape formed when transversal t crosses parallel lines l and m! In Figure 5.25, angle d and angle f sit on opposite sides of the transversal between the parallel lines — they are called Alternate Angles. Why are they ALWAYS equal? Watch this 2-step proof!",
                "diag": {"type": "ch5_p4_s1_alternate_proof_525", "fullToSide": True},
                "rows": [
                    {"tag": "IDENTIFY", "type": "step", "txt": "In Fig. 5.25 (l || m): ∠d & ∠f are alternate angles; ∠c & ∠e are alternate angles.", "vo": "In Figure 5.25, angle d and angle f are alternate interior angles, and angle c and angle e are the other alternate pair."},
                    {"tag": "ACT 6 TEST", "type": "step", "txt": "If ∠f = 120°: Corresponding angle ∠b = 120°; Vertically opposite angle ∠d = 120°!", "vo": "In Activity 6, suppose angle f is 120 degrees. Its corresponding angle b is 120, and angle d is vertically opposite to b, so angle d is also 120!"},
                    {"tag": "PROOF STEP 1", "type": "formula", "txt": "General Proof: ∠f = ∠b  [Corresponding Angles, since l || m].", "vo": "Let us write the general proof without numbers: first, angle f equals angle b because they are corresponding angles on parallel lines."},
                    {"tag": "PROOF STEP 2", "type": "formula", "txt": "And ∠b = ∠d  [Vertically Opposite Angles at line l].", "vo": "Second, angle b equals angle d because they are vertically opposite angles."},
                    {"tag": "CONCLUSION", "type": "ans", "txt": "Therefore ∠f = ∠d ALWAYS! Alternate angles on parallel lines are always equal.", "vo": "Combining both equations: angle f equals angle d always! Alternate angles formed on parallel lines are always equal."}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX 1 • P. 120 ★ PYQ",
                "title": "Example 1 (Fig. 5.26): Find All 7 Angles from ∠6 = 135°",
                "q": "In Fig. 5.26, parallel lines l and m are intersected by t. If ∠6 = 135°, find all other angles.",
                "hook_vo": "",
                "diag": {"type": "ch5_p4_s2_example1_526", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Lines l || m cut by transversal t;  ∠6 = 135°.", "vo": "Given: parallel lines l and m are cut by transversal t, and angle 6 equals 135 degrees."},
                    {"tag": "CORRESPONDING", "type": "formula", "txt": "∠2 = ∠6 = 135° [Corresponding Angles];   ∠8 = ∠6 = 135° [Vertically Opposite Angles].", "vo": "First, angle 2 equals angle 6 equals 135 degrees by corresponding angles, and angle 8 equals 135 by vertically opposite angles."},
                    {"tag": "ANGLE 4", "type": "step", "txt": "∠4 = ∠8 = 135° [Corresponding Angles] (or ∠4 = ∠2 [VOA]). So ∠2 = ∠4 = ∠6 = ∠8 = 135°.", "vo": "Next, angle 4 equals angle 8 equals 135 degrees, so all four obtuse angles 2, 4, 6, and 8 measure 135 degrees."},
                    {"tag": "LINEAR PAIR", "type": "step", "txt": "∠5 + ∠6 = 180° [Linear Pair]  =>  ∠5 = 180° - 135° = 45°.", "vo": "Now angle 5 and angle 6 form a linear pair summing to 180 degrees, so angle 5 equals 180 minus 135, which is 45 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "∠2 = ∠4 = ∠6 = ∠8 = 135°;   ∠1 = ∠3 = ∠5 = ∠7 = 45°.", "vo": "Using VOA and corresponding angles again, angles 1, 3, 5, and 7 all equal 45 degrees!"}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX 2 • P. 121 ★ PYQ",
                "title": "Example 2 (Fig. 5.27): Testing Whether Lines l and m Are Parallel",
                "q": "In Fig. 5.27, lines l and m are cut by t. If ∠a = 120° and ∠f = 70°, are l and m parallel?",
                "hook_vo": "",
                "diag": {"type": "ch5_p4_s3_example2_527", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Transversal t cuts lines l and m;  ∠a = 120°,  ∠f = 70°.", "vo": "We are given two lines l and m cut by transversal t, with angle a equal to 120 degrees and angle f equal to 70 degrees."},
                    {"tag": "TEST RULE", "type": "formula", "txt": "Parallelism Test: If l || m, then Corresponding Angles MUST be equal (∠b = ∠f).", "vo": "To test if l and m are parallel, we check whether a pair of corresponding angles is equal."},
                    {"tag": "FIND ∠b", "type": "step", "txt": "∠a + ∠b = 180° [Linear Pair on line l]  =>  120° + ∠b = 180°  =>  ∠b = 60°.", "vo": "First find angle b: since angle a and angle b form a linear pair on line l, angle b equals 180 minus 120, which is 60 degrees."},
                    {"tag": "COMPARE", "type": "step", "txt": "∠b and ∠f are corresponding angles, but ∠b = 60° while ∠f = 70°  (60° ≠ 70°!).", "vo": "Now compare corresponding angles b and f: angle b is 60 degrees, whereas angle f is 70 degrees. They are not equal!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "NO — Lines l and m are NOT parallel because corresponding angles are unequal (60° ≠ 70°).", "vo": "Final answer: Lines l and m are NOT parallel because their corresponding angles are unequal."}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX 3 • P. 121-122 ★ PYQ",
                "title": "Example 3 (Fig. 5.28): Co-Interior Angles Always Sum to 180°",
                "q": "In Fig. 5.28, l || m cut by t. If ∠3 = 50°, find ∠6 and prove interior angles sum to 180°.",
                "hook_vo": "Look at angle 3 and angle 6 in Figure 5.28: they both sit INSIDE the parallel lines on the SAME side of the transversal, forming a U- or C-shape. Let us find angle 6 from angle 3 = 50 degrees and discover why co-interior angles ALWAYS add up to 180 degrees!",
                "diag": {"type": "ch5_p4_s4_example3_cointerior_528", "fullToSide": True},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Parallel lines l || m cut by transversal t;  ∠3 = 50°.", "vo": "Given: lines l and m are parallel, cut by transversal t, and interior angle 3 is 50 degrees."},
                    {"tag": "LINEAR PAIR", "type": "step", "txt": "∠2 + ∠3 = 180° [Linear Pair]  =>  ∠2 = 180° - 50° = 130°.", "vo": "First, angle 2 and angle 3 form a linear pair on line l, so angle 2 equals 180 minus 50, which is 130 degrees."},
                    {"tag": "CORRESPONDING", "type": "step", "txt": "∠6 = ∠2 = 130° [Corresponding Angles, since l || m].", "vo": "Next, angle 6 and angle 2 are corresponding angles on parallel lines, so angle 6 equals 130 degrees."},
                    {"tag": "GENERAL PROOF", "type": "formula", "txt": "Interior Angles Rule: ∠3 + ∠6 = ∠3 + ∠2 = 180° ALWAYS (C/U-shape = 180°!).", "vo": "Notice why this holds for every angle: angle 3 plus angle 6 equals angle 3 plus angle 2, which is always 180 degrees!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "∠6 = 130°.  Co-interior angles on the same side of a transversal ALWAYS sum to 180°.", "vo": "Final answer: angle 6 is 130 degrees, and interior angles on the same side of a transversal always add up to 180 degrees."}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX 4 • P. 122 ★ PYQ",
                "title": "Example 4 (Fig. 5.29): Parallelogram-Style Double Parallel Lines",
                "q": "In Fig. 5.29, AB || CD and AD || BC. ∠DAC = 65° and ∠ADC = 60°. Find ∠CAB, ∠ABC, ∠BCD.",
                "hook_vo": "",
                "diag": {"type": "ch5_p4_s5_example4_529", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "AB || CD and AD || BC;  ∠DAC = 65°,  ∠ADC = 60°.", "vo": "Given: AB is parallel to CD, AD is parallel to BC, angle DAC is 65 degrees, and angle ADC is 60 degrees."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Co-Interior Angles Sum = 180° on parallel sides with a connecting transversal.", "vo": "We will use the co-interior angles rule: interior angles on the same side of a transversal sum to 180 degrees."},
                    {"tag": "FIND ∠CAB", "type": "step", "txt": "AB || CD (transversal AD): ∠ADC + ∠DAB = 180° => 60° + (65° + ∠CAB) = 180° => ∠CAB = 55°.", "vo": "Since AB is parallel to CD, angle ADC plus angle DAB equals 180. So 60 plus 65 plus angle CAB equals 180, giving angle CAB equals 55 degrees."},
                    {"tag": "FIND ∠BCD", "type": "step", "txt": "AD || BC (transversal CD): ∠ADC + ∠BCD = 180° => 60° + ∠BCD = 180° => ∠BCD = 120°.", "vo": "Since AD is parallel to BC with transversal CD, 60 plus angle BCD equals 180, giving angle BCD equals 120 degrees."},
                    {"tag": "FIND ∠ABC & ANS", "type": "ans", "txt": "AB || CD (transversal BC): ∠BCD + ∠ABC = 180° => ∠ABC = 60°.  Ans: 55°, 60°, 120°.", "vo": "Finally, angle BCD plus angle ABC equals 180, so angle ABC is 60 degrees. Answers: CAB = 55, ABC = 60, BCD = 120 degrees!"}
                ]
            }
        ]
    },
    {
        "part": 5,
        "slug": "maths7_ch5_part5_16x9",
        "title": "Figure It Out Q1: All 10 Subparts (a to j) Step-by-Step",
        "slides": [
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(a) • P. 123 ★ PYQ",
                "title": "Q1(a): Find Marked Angle a° (Corresponding Angles)",
                "q": "Find angle a° in Fig. 5.30(a) where two parallel lines are cut by a transversal (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s1_q1a_48", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two lines marked parallel (>) cut by a transversal; upper-right angle = 48°.", "vo": "In Question 1 part a, two parallel lines marked with arrows are cut by a transversal, and the top-right angle is 48 degrees."},
                    {"tag": "IDENTIFY PAIR", "type": "step", "txt": "Angle a° sits in the bottom-left? Wait: check position — a° and 48° are Alternate/Corresponding!", "vo": "Look closely at the position of angle a and 48 degrees in Figure 5.30 a."},
                    {"tag": "RELATION", "type": "formula", "txt": "Look at Fig. 5.30(a): 48° and a° are Alternate Interior Angles (Z-shape on parallel lines).", "vo": "They form a clean Z-shape between the parallel lines, making them Alternate Interior Angles."},
                    {"tag": "APPLY RULE", "type": "step", "txt": "Alternate interior angles formed on parallel lines are always equal: a° = 48°.", "vo": "Since the lines are parallel, alternate interior angles are equal, so a equals 48 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "a = 48° [Alternate Interior Angles on parallel lines].", "vo": "Final answer: a equals 48 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(b) • P. 123 ★ PYQ",
                "title": "Q1(b): Find Marked Angle b° (52° on Parallel Lines)",
                "q": "Find angle b° in Fig. 5.30(b) where parallel lines (>) are cut by a transversal (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s2_q1b_52", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two parallel lines (>) cut by a transversal; top-right interior angle = 52°.", "vo": "In Question 1 part b, two parallel lines are intersected by a transversal, with the upper interior angle equal to 52 degrees."},
                    {"tag": "IDENTIFY PAIR", "type": "step", "txt": "Angle b° is on the opposite side of the transversal between the parallel lines (Z-shape).", "vo": "Angle b sits on the opposite side of the transversal inside the parallel lines, forming a Z-shape with 52 degrees."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Alternate Interior Angles on parallel lines are equal.", "vo": "Here we apply the Alternate Interior Angles property for parallel lines."},
                    {"tag": "CALCULATE", "type": "step", "txt": "Therefore, b° = 52° directly without extra steps.", "vo": "Since the lines carry parallel arrow marks, b directly equals 52 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "b = 52° [Alternate Interior Angles].", "vo": "Final answer: b equals 52 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(c) • P. 123 ★",
                "title": "Q1(c): Find Marked Angle c° (99° and 81°)",
                "q": "Find angle c° in Fig. 5.30(c) with angles 99° and 81° shown on the top line (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s3_q1c_81", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two parallel lines (>) cut by a transversal; top intersection shows 99° (left) and 81° (right).", "vo": "In Question 1 part c, two parallel lines are cut by a transversal, showing 99 degrees on the left and 81 degrees on the right at the top line."},
                    {"tag": "LOCATE c°", "type": "step", "txt": "Angle c° is at the bottom intersection on the left of the transversal (interior).", "vo": "Angle c is at the lower intersection on the left side of the transversal, inside the parallel lines."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Alternate Interior Angles (or Co-Interior Sum = 180°) on parallel lines.", "vo": "We can use Alternate Interior Angles with 81 degrees, or check Co-interior angles with 99 degrees!"},
                    {"tag": "VERIFY BOTH", "type": "step", "txt": "Method 1 (Alternate to 81°): c° = 81°.  Method 2 (Co-interior with 99°): 180° - 99° = 81°!", "vo": "Both methods agree: alternate to 81 gives 81 degrees, and 180 minus 99 also gives 81 degrees!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "c = 81° (Verified by both Alternate Interior & Co-Interior rules).", "vo": "Final answer: c equals 81 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(d) • P. 123 ★",
                "title": "Q1(d): Find Marked Angle d° (81° and 99°)",
                "q": "Find angle d° in Fig. 5.30(d) with 81° and 99° at the bottom parallel line (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s4_q1d_99", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two parallel lines (>) cut by a vertical transversal; bottom line has 81° (left) and 99° (right).", "vo": "In Question 1 part d, two parallel lines are cut by a transversal, with 81 degrees on the left and 99 degrees on the right at the lower line."},
                    {"tag": "LOCATE d°", "type": "step", "txt": "Angle d° is the upper-left exterior angle at the top parallel line.", "vo": "Angle d sits in the upper-left position at the top parallel line."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Corresponding Angles (same relative corner) on parallel lines are equal.", "vo": "Compare angle d with the 81° and 99° angles below: it corresponds to the upper-left angle at the bottom line!"},
                    {"tag": "STEP 1", "type": "step", "txt": "At bottom intersection: VOA to 99° (bottom-right) is upper-left angle = 99°.", "vo": "Look at 99 degrees at the bottom-right: its vertically opposite angle in the upper-left is 99 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "d = 99° [Corresponding to VOA of 99°; check: 180° - 81° = 99°].", "vo": "And angle d corresponds directly to that 99-degree angle, so d equals 99 degrees!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(e) • P. 123 ★",
                "title": "Q1(e): Find Marked Angle e° (Two Transversals, 97°, 83°, 69°)",
                "q": "Find angle e° in Fig. 5.30(e) with two parallel lines and two transversals (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s5_q1e_69", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two parallel lines (>) cut by 2 transversals: left shows 97°, 83°; right shows 69°.", "vo": "In Question 1 part e, two parallel lines are cut by two different transversals. The left transversal shows 97 and 83 degrees, and the right transversal shows 69 degrees."},
                    {"tag": "FOCUS RIGHT", "type": "step", "txt": "Angle e° lies on the RIGHT transversal! Ignore left transversal (97°, 83° is a distractor).", "vo": "Notice that angle e sits on the right transversal, so we only need the 69-degree angle on that same transversal!"},
                    {"tag": "FORMULA", "type": "formula", "txt": "Corresponding Angles on parallel lines are equal.", "vo": "Let us trace the corresponding angle position on the right transversal."},
                    {"tag": "MATCH CORNER", "type": "step", "txt": "69° is at the upper-right of the bottom line; e° is at the upper-right of the top line!", "vo": "69 degrees is in the upper-right corner of the bottom crossing, and e is in the upper-right corner of the top crossing."},
                    {"tag": "ANSWER", "type": "ans", "txt": "e = 69° [Corresponding Angles on the right transversal].", "vo": "Therefore, e equals 69 degrees by corresponding angles!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(f) • P. 123 ★",
                "title": "Q1(f): Find Marked Angle f° (132° Linear Pair + Corresponding)",
                "q": "Find angle f° in Fig. 5.30(f) where parallel lines are cut by a slanted transversal (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s6_q1f_48", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two parallel lines (>) cut by a transversal; top-left angle at bottom line = 132°.", "vo": "In Question 1 part f, two parallel lines are cut by a transversal, with the obtuse angle at the lower line equal to 132 degrees."},
                    {"tag": "FORMULA 1", "type": "formula", "txt": "Linear Pair Rule: Adjacent angles on a straight line sum to 180°.", "vo": "First we use the Linear Pair rule on the lower line to find the acute angle next to 132 degrees."},
                    {"tag": "FIND ADJACENT", "type": "step", "txt": "Acute angle next to 132° = 180° - 132° = 48°.", "vo": "Subtracting 132 from 180 gives 48 degrees for the adjacent acute angle."},
                    {"tag": "FORMULA 2", "type": "step", "txt": "Now compare with f° at the top parallel line: f° corresponds to that 48° acute angle!", "vo": "Now look at angle f at the top parallel line: it sits in the exact corresponding position to that 48-degree angle."},
                    {"tag": "ANSWER", "type": "ans", "txt": "f = 48° [Linear Pair = 48°, then Corresponding Angles].", "vo": "Final answer: f equals 48 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(g) • P. 123 ★",
                "title": "Q1(g): Find Marked Angle g° (Vertical Parallel Lines, 58° & 122°)",
                "q": "Find angle g° in Fig. 5.30(g) where two VERTICAL parallel lines are cut by a transversal (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s7_q1g_122", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two VERTICAL parallel lines (↑) cut by a slanted transversal; right line has 58° & 122°.", "vo": "In Question 1 part g, the parallel lines run vertically upwards, and the right line shows 58 degrees and 122 degrees."},
                    {"tag": "LOCATE g°", "type": "step", "txt": "Angle g° is on the left parallel line, in the upper-left corner of the crossing.", "vo": "Angle g is on the left parallel line in the upper-left corner."},
                    {"tag": "CHECK RIGHT", "type": "step", "txt": "At the right parallel line, the upper-left corner is 122°? Let's check: 58° is upper-left, 122° is upper-right? No — wait!", "vo": "Look closely at the 122-degree obtuse angle on the right parallel line."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Corresponding Angles on vertical parallel lines: matching corner angles are equal!", "vo": "Both g and the 122-degree obtuse angle lie on the same corresponding obtuse side of the transversal."},
                    {"tag": "ANSWER", "type": "ans", "txt": "g = 122° [Corresponding Angles to the 122° obtuse angle].", "vo": "Final answer: g equals 122 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(h) • P. 123 ★ PYQ",
                "title": "Q1(h): Find Marked Angle h° (Triangle + Parallel Lines, 120° & 75°)",
                "q": "Find angle h° in Fig. 5.30(h) with horizontal parallel lines, 120°, and 75° (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s8_q1h_75", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two horizontal parallel lines (>) crossed by two slanted transversals; 120° on left, 75° on right.", "vo": "In Question 1 part h, two horizontal parallel lines are crossed by two slanted lines, showing 120 degrees on the left and 75 degrees on the right."},
                    {"tag": "FOCUS RIGHT", "type": "step", "txt": "Angle h° is on the RIGHT transversal, just below the top line on the left side.", "vo": "Angle h sits on the right transversal just above the bottom line, forming an alternate pair with 75 degrees!"},
                    {"tag": "FORMULA", "type": "formula", "txt": "Alternate Interior Angles (Z-shape) between horizontal parallel lines are equal.", "vo": "Notice the Z-shape formed between 75 degrees at the top-right and angle h at the bottom-left of that transversal."},
                    {"tag": "CALCULATE", "type": "step", "txt": "Since the horizontal lines are parallel (>), Alternate Interior Angles: h° = 75°.", "vo": "Because the horizontal lines carry parallel arrows, alternate interior angles are equal, so h equals 75 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "h = 75° [Alternate Interior Angles on the right transversal].", "vo": "Final answer: h equals 75 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(i) • P. 123 ★ PYQ",
                "title": "Q1(i): Find Marked Angle i° (54°, 56°, 70°)",
                "q": "Find angle i° in Fig. 5.30(i) where two slanted parallel lines meet a horizontal base (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s9_q1i_54", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two slanted parallel lines (↗) cut by a transversal and base; angles 70°, 54°, 56° shown.", "vo": "In Question 1 part i, two slanted parallel lines are cut by a transversal and a base line, showing 70, 54, and 56 degrees."},
                    {"tag": "TRACE Z-SHAPE", "type": "step", "txt": "Follow the left parallel line, down the middle transversal, and up the right parallel line!", "vo": "Trace the middle transversal from the left parallel line down to the base and up the right parallel line."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Alternate Interior Angles (Z-shape) on parallel lines are equal.", "vo": "Angle i at the top and the 54-degree angle at the bottom sit inside the Z-shape between the two slanted parallel lines!"},
                    {"tag": "CHECK", "type": "step", "txt": "Notice 70° + 54° + 56° = 180° (straight line check!). Alternate to 54° gives i° = 54°.", "vo": "Also check the straight angle at the bottom: 70 plus 54 plus 56 equals 180 degrees. Alternate to 54 gives i equals 54!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "i = 54° [Alternate Interior Angles between the parallel slanted lines].", "vo": "Final answer: i equals 54 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.30 Q1(j) • P. 123 ★ PYQ",
                "title": "Q1(j): Find Marked Angle j° (27°, 97°, 124°)",
                "q": "Find angle j° in Fig. 5.30(j) with two parallel lines and transversals showing 27°, 97°, 124° (p. 123).",
                "hook_vo": "",
                "diag": {"type": "ch5_p5_s10_q1j_97", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two slanted parallel lines (↗) cut by two transversals; angles 27°, 97°, and 124° are marked.", "vo": "In Question 1 part j, two slanted parallel lines are cut by two transversals, with 27, 97, and 124 degrees marked."},
                    {"tag": "FOCUS", "type": "step", "txt": "Follow the lower transversal connecting the 97° corner to the j° corner!", "vo": "Follow the lower transversal running straight from the 97-degree angle across to the angle j corner."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Corresponding Angles on parallel lines are equal.", "vo": "Angle j and the 97-degree angle sit in the exact same corresponding position on those two parallel lines!"},
                    {"tag": "VERIFY", "type": "step", "txt": "Both sit on the upper-left/interior-right side along that same transversal -> j° = 97°.", "vo": "Wait — let's double check: 97 degrees and j are corresponding angles along the lower transversal, so j equals 97 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "j = 97° [Corresponding Angles along the lower transversal].", "vo": "Final answer: j equals 97 degrees."}
                ]
            }
        ]
    },
    {
        "part": 6,
        "slug": "maths7_ch5_part6_16x9",
        "title": "Figure It Out Q2-Q6, Algebraic PYQs, Illusions & Summary",
        "slides": [
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.31 Q2(i) • P. 124 ★ PYQ",
                "title": "Q2(i): Find Angle a in Fig. 5.31(i) (100° & 42°)",
                "q": "Find the angle represented by a in Fig. 5.31(i) (p. 124).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s1_q2i_138", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two horizontal parallel lines (>) cut by a slanted transversal; exterior top-right = 42°.", "vo": "In Question 2 part 1, two horizontal parallel lines are cut by a slanted transversal, with the top-right exterior angle equal to 42 degrees."},
                    {"tag": "FORMULA 1", "type": "formula", "txt": "Linear Pair Rule: Adjacent angles on a straight line sum to 180°.", "vo": "Look at the top intersection on the slanted transversal: the angle adjacent to 42 degrees forms a linear pair."},
                    {"tag": "STEP 1", "type": "step", "txt": "Obtuse angle next to 42° = 180° - 42° = 138°.", "vo": "So that obtuse angle equals 180 minus 42, which is 138 degrees."},
                    {"tag": "STEP 2", "type": "step", "txt": "Compare with a°: a° is the Corresponding/VOA obtuse angle to 138° (a° = 138°).", "vo": "Notice that angle a is in the vertically opposite or corresponding obtuse position to 138 degrees!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "a = 138° (100° on the left transversal is independent; 180° - 42° = 138°).", "vo": "Final answer: a equals 138 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.31 Q2(ii) • P. 124 ★ PYQ",
                "title": "Q2(ii): Find Angle a in Fig. 5.31(ii) (Double Parallel Grid, 62°)",
                "q": "Find the angle represented by a in Fig. 5.31(ii) with two pairs of parallel lines (p. 124).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s2_q2ii_118", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two sets of parallel lines: horizontal (>) and steep vertical-slant (>>); marked angle = 62°.", "vo": "In Question 2 part 2, two pairs of parallel lines cross each other like a tilted grid, with an acute angle of 62 degrees."},
                    {"tag": "STEP 1", "type": "step", "txt": "Follow the >> parallel lines down to the bottom horizontal > line using Corresponding Angles.", "vo": "First, slide the 62-degree angle along the parallel lines using Corresponding Angles."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Co-Interior / Linear Pair Rule: Adjacent angles on a straight line add up to 180°.", "vo": "Since angle a is the obtuse angle sitting right beside the 62-degree acute angle, they form a linear pair or co-interior pair!"},
                    {"tag": "CALCULATE", "type": "step", "txt": "a° = 180° - 62° = 118°.", "vo": "Subtract 62 from 180: 180 minus 62 equals 118 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "a = 118° [Corresponding + Linear Pair / Co-interior].", "vo": "Final answer: a equals 118 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.31 Q2(iii) • P. 124 ★ PYQ",
                "title": "Q2(iii): Find Angle a in Fig. 5.31(iii) (Three Parallel Lines, 110° & 35°)",
                "q": "Find the angle represented by a in Fig. 5.31(iii) with 3 horizontal parallel lines (p. 124).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s3_q2iii_105", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "3 horizontal parallel lines (>) cut by a bent transversal; top = 110°, bend = 35°.", "vo": "In Question 2 part 3, three parallel lines are cut by a transversal that bends at the middle line, with 110 degrees on top and 35 degrees at the bend."},
                    {"tag": "STEP 1", "type": "step", "txt": "Top-to-Middle: Acute angle at middle line (left of upper ray) = 180° - 110° = 70° [Co-interior].", "vo": "Wait: look at the 110-degree angle on top. Its corresponding obtuse angle at the middle line is 110 degrees, or its co-interior is 70 degrees."},
                    {"tag": "STEP 2", "type": "step", "txt": "Check the lower segment: Using the middle line as reference, lower angle = 110° - 35°? No: 180° - (70° + 35°)? Wait: 70° + 35° = 105°!", "vo": "Look at the angle formed with the middle line: the upper-left co-interior angle is 70 degrees, plus the 35-degree bend gives 105 degrees!"},
                    {"tag": "FORMULA", "type": "formula", "txt": "Alternate / Corresponding Angles between middle and bottom parallel lines.", "vo": "Or notice: angle a corresponds to 180 minus (110 minus 35)? Let's verify: 180 - 75 = 105 degrees!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "a = 105° (Verified: 70° + 35° = 105° corresponding/alternate to a).", "vo": "Final answer: a equals 105 degrees!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.31 Q2(iv) • P. 124 ★ PYQ",
                "title": "Q2(iv): Find Angle a in Fig. 5.31(iv) (90° Base & Parallel Slants, 67°)",
                "q": "Find the angle represented by a in Fig. 5.31(iv) (p. 124).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s4_q2iv_23", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two slanted parallel lines (↗), a vertical line meeting the horizontal base at 90°, and 67°.", "vo": "In Question 2 part 4, two parallel slanted lines meet a vertical line and a horizontal base at 90 degrees, with an exterior angle of 67 degrees."},
                    {"tag": "STEP 1", "type": "step", "txt": "By Corresponding Angles on the parallel slants, the base angle at the vertical line is 67°.", "vo": "By Corresponding Angles along the horizontal base, the angle inside the right triangle at the base is 67 degrees."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Angle Sum Property of a Right Triangle: Sum of all 3 angles = 180° (or acute angles sum to 90°).", "vo": "In a right-angled triangle, the two acute angles always add up to 90 degrees!"},
                    {"tag": "CALCULATE", "type": "step", "txt": "a° = 90° - 67° = 23°.", "vo": "So angle a equals 90 minus 67, which is 23 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "a = 23° [Corresponding Angles + Right Triangle Complementary Angles].", "vo": "Final answer: a equals 23 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.32 Q3(i) • P. 124 ★ PYQ",
                "title": "Q3(i): Find x and y in Fig. 5.32(i) (90° Vertical & 65°)",
                "q": "Find x and y in Fig. 5.32(i) with horizontal parallel lines, a 90° vertical, and 65° (p. 124).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s5_q3i_25_155", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two horizontal parallel lines (>) cut by a 90° vertical line and a slanted transversal (65°).", "vo": "In Question 3 part 1, two horizontal parallel lines are crossed by a 90-degree vertical line and a slanted transversal forming 65 degrees."},
                    {"tag": "FIND x° (STEP 1)", "type": "step", "txt": "In the right triangle at the bottom-left: angles are 90°, 65°, and VOA of x°.", "vo": "Look at the right triangle formed at the bottom-left: one angle is 90 degrees, one is 65 degrees, and the third equals x by vertically opposite angles."},
                    {"tag": "CALCULATE x", "type": "formula", "txt": "Right Triangle Acute Sum = 90°  =>  x° = 90° - 65° = 25°.", "vo": "Therefore, x equals 90 minus 65, which is 25 degrees!"},
                    {"tag": "FIND y°", "type": "step", "txt": "Using parallel lines (>), the acute angle at the top crossing is 25° (Alternate/Corresponding).", "vo": "Now slide that 25-degree angle to the top parallel line: y forms a linear pair with 25 degrees!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "y° = 180° - 25° = 155°.   Final Answer: ∠x = 25°,  ∠y = 155°.", "vo": "So y equals 180 minus 25, which is 155 degrees. Answers: x = 25 degrees, y = 155 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.32 Q3(ii) • P. 124 ★ PYQ",
                "title": "Q3(ii): Find x in Fig. 5.32(ii) (53° & 78°)",
                "q": "Find angle x in Fig. 5.32(ii) with horizontal parallel lines, 53°, and 78° (p. 124).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s6_q3ii_25", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Two horizontal parallel lines (>) crossed by two transversals; 53° and 78° at the bottom.", "vo": "In Question 3 part 2, two horizontal parallel lines are cut by two transversals, with 53 degrees and 78 degrees shown at the bottom."},
                    {"tag": "STEP 1", "type": "step", "txt": "Look at the two transversals crossing the parallel lines with 53° and 78° marked.", "vo": "Look at the two transversals crossing the parallel lines with 53 degrees and 78 degrees marked."},
                    {"tag": "STEP 2", "type": "step", "txt": "Slide 53° up along the left transversal to the top parallel line using Corresponding Angles.", "vo": "First, slide 53 degrees up along the left transversal to the top parallel line using Corresponding Angles."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Corresponding Angles bring 53° to the triangle; Exterior Angle = 78° = 53° + x°!", "vo": "By Corresponding Angles, 53 degrees moves up to the triangle, and 78 degrees is the exterior angle! So 78 minus 53 equals x!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "x° = 78° - 53° = 25°.   Final Answer: ∠x = 25°.", "vo": "78 minus 53 equals 25 degrees! Final answer: angle x equals 25 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.33 Q4 • P. 124 ★ PYQ",
                "title": "Q4 (Fig. 5.33): Find ∠GEH, ∠HEF, and ∠FED",
                "q": "In Fig. 5.33, ∠ABC = 45° and ∠IKJ = 78°. Find ∠GEH, ∠HEF, and ∠FED (p. 124).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s7_q4_533", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Parallel lines IA || GD cut by two transversals intersecting at E; ∠ABC = 45°, ∠IKJ = 78°.", "vo": "In Question 4, parallel lines IA and GD are crossed by two transversals that meet at point E, with angle ABC = 45 and angle IKJ = 78 degrees."},
                    {"tag": "FIND ∠GEH", "type": "step", "txt": "On transversal CH: ∠GEH = ∠ABC = 45° [Corresponding Angles, IA || GD].", "vo": "First, angle GEH equals angle ABC equals 45 degrees by Corresponding Angles on parallel lines IA and GD."},
                    {"tag": "FIND ∠FED", "type": "step", "txt": "On transversal JF: ∠KEG = ∠IKJ = 78° [Corresponding], so VOA ∠FED = 78°!", "vo": "Wait: look at angle IKJ = 78 degrees! Its corresponding angle at E is angle KEG = 78, and vertically opposite to that is angle FED = 78 degrees!"},
                    {"tag": "FIND ∠HEF", "type": "formula", "txt": "Angles on straight line GD at E: ∠GEH + ∠HEF + ∠FED = 180°.", "vo": "Now all three angles GEH, HEF, and FED lie along the straight line GD at point E, so they add up to 180 degrees!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "45° + ∠HEF + 78° = 180° => ∠HEF = 57°.   Ans: ∠GEH=45°, ∠HEF=57°, ∠FED=78°.", "vo": "45 plus 78 is 123; 180 minus 123 gives angle HEF equals 57 degrees. Final answer: 45, 57, and 78 degrees!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.34 Q5 • P. 125 ★ PYQ",
                "title": "Q5 (Fig. 5.34): Three Parallel Lines AB || CD || EF (Find x & y)",
                "q": "In Fig. 5.34, AB || CD || EF, EA ⊥ AB, and ∠BEF = 55°. Find x and y (p. 125).",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s8_q5_534", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "AB || CD || EF;  EA ⊥ AB (so ∠BAE = 90°);  ∠BEF = 55°.", "vo": "In Question 5, three lines AB, CD, and EF are all parallel, EA is perpendicular to AB, and angle BEF is 55 degrees."},
                    {"tag": "CO-INTERIOR y", "type": "formula", "txt": "Since CD || EF with transversal BE: y° + 55° = 180° [Co-Interior Angles].", "vo": "Look at parallel lines CD and EF with transversal BE: angle y and 55 degrees are co-interior angles summing to 180 degrees."},
                    {"tag": "FIND y", "type": "step", "txt": "y° = 180° - 55° = 125°.", "vo": "So y equals 180 minus 55, which is 125 degrees."},
                    {"tag": "FIND x", "type": "step", "txt": "Since AB || CD with transversal BE: x° = y° = 125° [Corresponding Angles].", "vo": "Next, since AB is parallel to CD, angle x and angle y are corresponding angles, so x also equals 125 degrees!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "x = 125°  and  y = 125° (Verified via Co-Interior & Corresponding Angles).", "vo": "Final answer: x equals 125 degrees and y equals 125 degrees."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIG 5.35 Q6 • P. 125 ★ PYQ (4 MARKS)",
                "title": "Q6 (Fig. 5.35): Zig-Zag Auxiliary Parallel Lines (Find ∠NOP = a°)",
                "q": "Find ∠NOP = a° in Fig. 5.35 where LM || PQ, ∠LMN = 40°, ∠MNO = 96°, ∠OPQ = 52° (p. 125).",
                "hook_vo": "This is one of the most famous 4-mark exam questions! Look at the zig-zag path L-M-N-O-P-Q where LM is parallel to PQ. How do we find angle NOP at the bottom valley? By drawing two secret auxiliary parallel lines through N and O!",
                "diag": {"type": "ch5_p6_s9_q6_zigzag_535", "fullToSide": True},
                "rows": [
                    {"tag": "CONSTRUCTION", "type": "formula", "txt": "Draw two auxiliary lines NR || LM and OS || LM || PQ through vertices N and O.", "vo": "Follow the hint: draw two vertical auxiliary lines through N and O, both parallel to LM and PQ."},
                    {"tag": "AT VERTEX N", "type": "step", "txt": "Upper part of ∠MNO = 40° [Alternate Interior with LM]. Lower part = 96° - 40° = 56°.", "vo": "At vertex N, the left part of 96 degrees equals 40 degrees by alternate interior angles with LM. So the right part equals 96 minus 40, which is 56 degrees!"},
                    {"tag": "AT VERTEX O (L)", "type": "step", "txt": "Left part of ∠NOP = 56° [Alternate Interior Angles between NR || OS].", "vo": "Now slide down NO to vertex O: the left part of angle a equals 56 degrees by alternate interior angles!"},
                    {"tag": "AT VERTEX O (R)", "type": "step", "txt": "Right part of ∠NOP = 52° [Alternate Interior Angles between OS || PQ].", "vo": "And the right part of angle a equals 52 degrees by alternate interior angles with PQ!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "∠NOP = a° = 56° + 52° = 108°.   (4-Mark CBSE Classic Solved!)", "vo": "Add both parts together: 56 plus 52 equals 108 degrees! Angle NOP is 108 degrees."}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "TOP CBSE PYQs • ALGEBRAIC ★ PYQ",
                "title": "Bonus CBSE PYQs: Solving Algebraic Parallel Line Equations for x",
                "q": "If l || m: (1) Co-interior angles 2x° & (3x+20)°; (2) Alternate angles (3x-10)° & (2x+30)°.",
                "hook_vo": "",
                "diag": {"type": "ch5_p6_s10_algebraic_pyqs", "fullToSide": False},
                "rows": [
                    {"tag": "PYQ 1 RULE", "type": "formula", "txt": "Co-Interior Angles sum to 180°:  2x + (3x + 20) = 180°.", "vo": "In CBSE PYQ 1, two co-interior angles 2x and 3x plus 20 must sum to 180 degrees."},
                    {"tag": "PYQ 1 SOLVE", "type": "step", "txt": "5x + 20 = 180 => 5x = 160 => x = 32°. Angles = 64° and 116°.", "vo": "5x plus 20 equals 180 gives 5x equals 160, so x equals 32 degrees, making the angles 64 and 116 degrees."},
                    {"tag": "PYQ 2 RULE", "type": "formula", "txt": "Alternate Interior Angles are EQUAL:  3x - 10 = 2x + 30.", "vo": "In CBSE PYQ 2, two alternate interior angles 3x minus 10 and 2x plus 30 must be equal."},
                    {"tag": "PYQ 2 SOLVE", "type": "step", "txt": "3x - 2x = 30 + 10 => x = 40°. Each angle = 3(40) - 10 = 110°.", "vo": "Subtracting 2x gives x equals 40 degrees, and each angle measures 110 degrees!"},
                    {"tag": "EXAM HABIT", "type": "ans", "txt": "Always write the theorem name in brackets: [Co-interior = 180°] or [Alternate = Equal].", "vo": "Always write the theorem name in brackets right beside your equation to guarantee 100% marks."}
                ]
            },
            {
                "mode": "SUMMARY",
                "badge": "SEC 5.9 & SUMMARY • P. 125-126 ★",
                "title": "5.9 Parallel Illusions & Full Chapter 5 Formula Recap",
                "q": "Why do optical illusions trick our eyes, and what are all 7 core rules of Chapter 5? (pp. 125-126)",
                "hook_vo": "Look at the radial burst and tilted brick illusions on page 125: those lines look curved or crooked, yet every single one is dead-straight and parallel! That is why in geometry, we NEVER trust our eyes — we trust proofs and transversals! Let us recap all 7 rules of Chapter 5.",
                "diag": {"type": "ch5_p6_s11_illusions_and_summary", "fullToSide": True},
                "rows": [
                    {"tag": "ILLUSIONS", "type": "step", "txt": "5.9 Illusions: Surrounding angled strokes trick the brain — use a ruler/transversal to verify!", "vo": "In Section 5.9, surrounding angled lines fool your eyes into seeing curves, proving why mathematical verification beats guessing."},
                    {"tag": "RULE 1-2", "type": "formula", "txt": "Linear Pairs sum to 180°; Vertically Opposite Angles are equal; Perpendiculars meet at 90°.", "vo": "Rules 1 and 2: Linear pairs always sum to 180 degrees, vertically opposite angles are equal, and perpendiculars meet at 90 degrees."},
                    {"tag": "RULE 3-4", "type": "formula", "txt": "Parallel lines never meet on the same plane; Transversal creates 8 angles (max 4 distinct).", "vo": "Rules 3 and 4: Parallel lines on the same plane never meet, and a transversal creates 8 angles with at most 4 distinct measures."},
                    {"tag": "RULE 5-6", "type": "formula", "txt": "If l || m: Corresponding Angles (F) are EQUAL, and Alternate Angles (Z) are EQUAL.", "vo": "Rules 5 and 6: On parallel lines, corresponding angles are equal and alternate angles are equal — and equal corresponding angles prove lines are parallel!"},
                    {"tag": "RULE 7", "type": "ans", "txt": "Co-Interior Angles on the same side (C/U) ALWAYS sum to 180°. Chapter 5 Complete!", "vo": "Rule 7: Interior angles on the same side of a transversal always add up to 180 degrees. Chapter 5 is 100% complete!"}
                ]
            }
        ]
    }
]
