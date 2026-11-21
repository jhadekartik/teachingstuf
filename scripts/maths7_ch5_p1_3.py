# Class 7 Maths (Ganita Prakash) Chapter 5: Parallel and Intersecting Lines
# Parts 1 to 3 Slide Definitions & Voiceover Scripts

PARTS_1_TO_3 = [
    {
        "part": 1,
        "slug": "maths7_ch5_part1_16x9",
        "title": "Intersecting Lines, Linear Pairs, VOA & Perpendiculars",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 5.1 • PLANE & CREASES",
                "title": "Across the Line: Paper Creases & Intersecting Lines",
                "q": "Fold a square paper in different ways and draw lines on creases (Fig. 5.1, p. 106).",
                "hook_vo": "Take any square sheet of paper and fold it in random directions. When you unfold it and trace the creases with a pencil and scale, some lines cross right inside the paper, while others look like they might meet outside! Let us see how lines behave on a flat plane surface.",
                "diag": {"type": "ch5_p1_s1_paper_creases", "fullToSide": True},
                "rows": [
                    {"tag": "PLANE", "type": "step", "txt": "Table top, paper sheet, and blackboard are flat 2D plane surfaces.", "vo": "First, a table top, your sheet of paper, and this blackboard are all examples of flat plane surfaces."},
                    {"tag": "INTERSECT", "type": "formula", "txt": "Two lines on a plane that meet at a point are called intersecting lines.", "vo": "Here is the key definition: two lines on a plane that meet at one common point are called intersecting lines."},
                    {"tag": "EXTEND", "type": "step", "txt": "Lines go on forever! Even if creases don't cross on paper, they may meet outside.", "vo": "Remember that straight lines extend infinitely in both directions, so two creases can still intersect beyond the paper's edge."},
                    {"tag": "4 ANGLES", "type": "step", "txt": "When line l intersects line m, they form exactly 4 angles at the crossing point.", "vo": "Whenever two straight lines l and m intersect at a point, they divide the space around it into exactly 4 angles."},
                    {"tag": "ONE POINT", "type": "ans", "txt": "Two distinct straight lines can intersect at most at ONE single point (never two!).", "vo": "And to answer the textbook question on page 107: can two straight lines intersect at more than one point? No, never! Only one point."}
                ]
            },
            {
                "mode": "EXAMPLE",
                "badge": "FIG 5.2 • P. 107 ★ PYQ",
                "title": "Four Angles at an Intersection: Finding ∠b, ∠c, ∠d from ∠a = 120°",
                "q": "In Fig. 5.2, line l intersects line m. If ∠a = 120°, find ∠b, ∠c, and ∠d without measuring.",
                "hook_vo": "Look at Fig. 5.2 where line l crosses line m, forming four angles a, b, c, and d. If you know just ONE angle, say angle a is 120 degrees, can you deduce all three other angles without even touching a protractor? Let us solve it step by step!",
                "diag": {"type": "ch5_p1_s2_fig52_angles", "fullToSide": True},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Lines l and m intersect; ∠a = 120°.", "vo": "We are given that lines l and m intersect, and angle a equals 120 degrees."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Linear Pair Rule: Adjacent angles on a straight line add up to 180°.", "vo": "Here we use the Linear Pair formula: adjacent angles on a straight line always add up to 180 degrees."},
                    {"tag": "FIND ∠b", "type": "step", "txt": "∠a + ∠b = 180° (straight angle on line l) => 120° + ∠b = 180° => ∠b = 60°.", "vo": "Since angle a and angle b lie on straight line l, 120 plus angle b equals 180, so angle b is 60 degrees."},
                    {"tag": "FIND ∠c", "type": "step", "txt": "∠b + ∠c = 180° (straight angle on line m) => 60° + ∠c = 180° => ∠c = 120°.", "vo": "Next, angle b and angle c lie on straight line m, so 60 plus angle c equals 180, giving angle c equals 120 degrees."},
                    {"tag": "FIND ∠d", "type": "step", "txt": "∠c + ∠d = 180° (straight angle on line l) => 120° + ∠d = 180° => ∠d = 60°.", "vo": "Similarly, angle c and angle d form a straight line, so 120 plus angle d equals 180, giving angle d equals 60 degrees."},
                    {"tag": "ANSWER", "type": "ans", "txt": "∠b = 60°, ∠c = 120°, ∠d = 60° (Opposite angles ∠a=∠c and ∠b=∠d are equal!).", "vo": "Final answer: angle b is 60 degrees, angle c is 120 degrees, and angle d is 60 degrees. Notice that opposite angles are equal!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "ACTIVITY 1 & PROOF ★",
                "title": "General Proof: Linear Pairs (180°) & Vertically Opposite Angles",
                "q": "Prove for ANY intersecting lines (Activity 1, pp. 107-108) that ∠a = ∠c and ∠b = ∠d.",
                "hook_vo": "In Activity 1, you draw four pairs of intersecting lines and measure them with a protractor. Every single time, opposite angles come out equal! In maths, testing examples is great, but proving it for ALL angles forever is even better. Watch this clean 3-line proof.",
                "diag": {"type": "ch5_p1_s3_voa_proof", "fullToSide": True},
                "rows": [
                    {"tag": "LINEAR PAIR", "type": "formula", "txt": "Adjacent angles formed by intersecting lines are Linear Pairs: ∠a + ∠b = 180°.", "vo": "First, adjacent angles like angle a and angle b on a straight line are called Linear Pairs, and they always sum to 180 degrees."},
                    {"tag": "PROOF STEP 1", "type": "step", "txt": "On line l: ∠a + ∠b = 180°.   On line m: ∠a + ∠d = 180°.", "vo": "Look at angle a: angle a plus angle b is 180 on line l, and angle a plus angle d is also 180 on line m."},
                    {"tag": "DEDUCE b=d", "type": "step", "txt": "Therefore ∠a + ∠b = ∠a + ∠d  =>  subtract ∠a  =>  ∠b = ∠d.", "vo": "Since both equal 180, angle a plus angle b equals angle a plus angle d. Cancel angle a from both sides, and angle b equals angle d!"},
                    {"tag": "DEDUCE a=c", "type": "step", "txt": "Similarly, ∠b + ∠a = ∠b + ∠c = 180°  =>  subtract ∠b  =>  ∠a = ∠c.", "vo": "In the exact same way, angle b plus angle a equals angle b plus angle c, which proves angle a equals angle c."},
                    {"tag": "THEOREM", "type": "ans", "txt": "Vertically Opposite Angles (VOA) are ALWAYS equal whenever two lines intersect.", "vo": "This proves the theorem: Vertically Opposite Angles are always equal whenever two straight lines intersect."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • P. 108 ★ PYQ",
                "title": "Fig. 5.3: Listing All Linear Pairs & Vertically Opposite Angles",
                "q": "List all the linear pairs and vertically opposite angles you observe in Fig. 5.3 (p. 108).",
                "hook_vo": "",
                "diag": {"type": "ch5_p1_s4_fig53_table", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Fig. 5.3 shows two lines l and m intersecting to form angles a, b, c, and d.", "vo": "In Figure 5.3, lines l and m intersect to form four angles: a, b, c, and d around the vertex."},
                    {"tag": "RULE 1", "type": "formula", "txt": "Linear Pair = Two adjacent angles sharing a ray whose outer rays form a straight line.", "vo": "To spot a Linear Pair, pick any two neighboring angles whose outer arms form one straight line."},
                    {"tag": "4 LINEAR PAIRS", "type": "step", "txt": "Clockwise around the point: (1) ∠a & ∠b, (2) ∠b & ∠c, (3) ∠c & ∠d, (4) ∠d & ∠a.", "vo": "Going clockwise around the intersection, there are 4 linear pairs: angle a and b, angle b and c, angle c and d, and angle d and a."},
                    {"tag": "RULE 2", "type": "formula", "txt": "Vertically Opposite Angles = Two non-adjacent angles directly across the vertex.", "vo": "To spot Vertically Opposite Angles, look directly across the X-intersection."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Linear Pairs: ∠a & ∠b, ∠b & ∠c, ∠c & ∠d, ∠d & ∠a.  |  VOA: ∠b & ∠d, ∠a & ∠c.", "vo": "Final answer: The four linear pairs are a-b, b-c, c-d, and d-a; and the two vertically opposite pairs are b and d, and a and c."}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 5.2 • P. 108-109 ★",
                "title": "Measurement Errors vs Ideal Geometry & Perpendicular Lines (90°)",
                "q": "Why do protractor readings vary slightly? And when are all 4 angles equal? (Fig. 5.4)",
                "hook_vo": "Have you ever measured two angles with a protractor and gotten 179 degrees instead of 180? Why does that happen? And what special cross happens when all four angles at an intersection are completely equal?",
                "diag": {"type": "ch5_p1_s5_perpendicular_90", "fullToSide": True},
                "rows": [
                    {"tag": "REAL ERROR 1", "type": "step", "txt": "Protractor alignment error: slight tilt or off-center vertex shifts readings by 1-2°.", "vo": "First, in real life, slight misalignment of the protractor center or scale causes small measurement errors."},
                    {"tag": "REAL ERROR 2", "type": "step", "txt": "Line thickness: an ideal geometric line has zero thickness, but pencil lines have width.", "vo": "Second, pencil lines have physical thickness, whereas an ideal mathematical line has zero thickness."},
                    {"tag": "4 EQUAL ANGLES", "type": "step", "txt": "If all 4 angles around a point are equal: 4 × (each angle) = 360° (full turn).", "vo": "Now look at Section 5.2: if two lines intersect so all four angles are equal, their sum is a full 360 degree turn."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Each angle = 360° ÷ 4 = 90° (Right Angle). Symbol: l ⊥ m.", "vo": "Dividing 360 degrees by 4 gives exactly 90 degrees for every angle!"},
                    {"tag": "DEFINITION", "type": "ans", "txt": "Perpendicular lines are intersecting lines that meet at right angles (90°, Fig. 5.4).", "vo": "Lines that intersect each other at 90 degrees are called perpendicular lines, marked with a small square symbol."}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 5.3 • FIG 5.5 ★ IMPORTANT",
                "title": "Between Lines: Endpoints, Midpoints, Intersections & Angles (Fig. 5.5)",
                "q": "Describe how all 5 pairs of segments in Fig. 5.5 meet or cross, and whether ST/UV or OP/QR meet.",
                "hook_vo": "Look closely at Figure 5.5 on page 109. Every pair of line segments tells a different geometric story: one meets at a corner endpoint, two cross right through each other, one stays parallel forever, and one secretly aims to crash if extended! Let us examine each one perfectly.",
                "diag": {"type": "ch5_p1_s6_fig55_segments", "fullToSide": True},
                "rows": [
                    {"tag": "FG & FH", "type": "step", "txt": "Segments FG and FH meet at their common endpoint F at an angle of 115.3°.", "vo": "First, segments FG and FH do not cross; they meet at their common endpoint F forming an obtuse angle of 115.3 degrees."},
                    {"tag": "AB & CD", "type": "step", "txt": "Segments AB and CD intersect each other at point X (forming 4 angles around X).", "vo": "Second, segments AB and CD cross and intersect each other at interior point X, forming 4 angles."},
                    {"tag": "IJ & LM", "type": "step", "txt": "Segments IJ and LM intersect at point Y (Y is near the midpoint of IJ and LM).", "vo": "Third, segments IJ and LM intersect at point Y, dividing both segments cleanly."},
                    {"tag": "ST & UV", "type": "step", "txt": "ST and UV stay the exact same distance apart — they will NEVER meet if extended!", "vo": "Fourth, look at ST and UV: they stay at a constant distance apart, so even if extended forever, they will never meet."},
                    {"tag": "OP & QR", "type": "ans", "txt": "OP and QR tilt toward each other on the right — if extended, they WILL intersect!", "vo": "Fifth, look at OP and QR: they lean closer together toward the right, so if extended beyond P and R, they will intersect!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "PARALLEL LINES • P. 110 ★",
                "title": "Real-Life Parallel Lines & Fig. 5.6 Dot-Paper Parallel Hunt",
                "q": "Define parallel lines (p. 110) and identify all parallel pairs in Fig. 5.6.",
                "hook_vo": "Look at piano keys, wooden bench slats, railway tracks, rangoli designs, and striped tiles! Why do they look so neat and rhythmic? Because their lines run side-by-side in the same plane and never meet! Let us animate them and solve Figure 5.6.",
                "diag": {"type": "ch5_p1_s7_reallife_and_fig56", "fullToSide": True},
                "rows": [
                    {"tag": "DEFINITION", "type": "formula", "txt": "Parallel lines lie on the SAME plane and never meet, however far extended at both ends.", "vo": "Here is the exact definition: Parallel lines are a pair of lines on the same plane that never meet, however far we extend them."},
                    {"tag": "SAME PLANE", "type": "step", "txt": "Note: A line on your desk and a line on the wall never meet, yet aren't parallel (different planes!).", "vo": "Watch out for this teacher's note: a line on your table and a line on the board don't meet, but they are on different planes, so they are NOT parallel."},
                    {"tag": "FIG 5.6 (1)", "type": "step", "txt": "Vertical lines: a, i, and h go straight down along dot columns -> a || i || h.", "vo": "In Figure 5.6, let us match slopes on the dot grid: vertical lines a, i, and h are all parallel to each other."},
                    {"tag": "FIG 5.6 (2)", "type": "step", "txt": "Horizontal: c and g run flat along dot rows -> c || g.  Slants: d || f and e || b.", "vo": "Horizontal segments c and g are parallel. Diagonal segments d and f have the same downward slope, and e and b share the same upward slope."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Parallel groups in Fig. 5.6: (a, i, h), (c, g), (d, f), and (e, b).", "vo": "Final answer for Figure 5.6: the parallel pairs are a, i, and h; c and g; d and f; and e and b."}
                ]
            }
        ]
    },
    {
        "part": 2,
        "slug": "maths7_ch5_part2_16x9",
        "title": "Live Paper Folding, Notations & Dot-Paper Exercises",
        "slides": [
            {
                "mode": "ACTIVITY",
                "badge": "ACTIVITY 2 • FIG 5.7 ★",
                "title": "Live Paper Folding: Creating Parallel & Perpendicular Creases (2ⁿ + 1)",
                "q": "Fold a square sheet horizontally, vertically, and diagonally (Activity 2, p. 111, Fig. 5.7).",
                "hook_vo": "Let us grab a square sheet of paper and watch it fold live! Every time you fold a paper in half and open it, you are actually building a geometry machine that doubles the gaps and creates perfect parallel lines!",
                "diag": {"type": "ch5_p2_s1_live_paper_fold_57", "fullToSide": True},
                "rows": [
                    {"tag": "EDGES", "type": "step", "txt": "Opposite edges of a square sheet are PARALLEL; adjacent edges are PERPENDICULAR (90°).", "vo": "Before folding: opposite edges of the square are parallel, and adjacent edges are perpendicular at 90 degrees."},
                    {"tag": "FOLD 1", "type": "step", "txt": "1st horizontal fold creates 1 middle crease -> 3 parallel lines total (perpendicular to sides).", "vo": "Make 1 horizontal fold in half: now you see 3 parallel horizontal lines, each perpendicular to the vertical sides."},
                    {"tag": "FOLD 2", "type": "step", "txt": "2nd horizontal fold doubles sections -> 3 creases + 2 edges = 5 parallel lines.", "vo": "Fold in half a second time: now there are 3 creases plus 2 edges, giving 5 parallel lines."},
                    {"tag": "FOLD 3 & RULE", "type": "formula", "txt": "3rd fold -> 9 parallel lines!  Pattern after n folds: Total parallel lines = 2ⁿ + 1.", "vo": "Fold a third time and you get 9 parallel lines! Notice the formula: after n folds, total parallel lines equal 2 to the power n, plus 1."},
                    {"tag": "VERTICAL & DIAG", "type": "ans", "txt": "Vertical fold is PERPENDICULAR to horizontal lines; diagonal fold can make a parallel diagonal.", "vo": "Finally, a vertical fold is perpendicular to all horizontal creases, and folding opposite corners creates creases parallel to the diagonal."}
                ]
            },
            {
                "mode": "ACTIVITY",
                "badge": "FIG 5.8 • P. 112 ★",
                "title": "Live Motion Folding: Opposite Corner Triangles (a || p, b || q, c || r)",
                "q": "Fold edges to center and fold top-right & bottom-left corners (Fig. 5.8, p. 112). Are a,b,c || p,q,r?",
                "hook_vo": "Watch this origami geometry puzzle from page 112! Fold a square into four vertical strips, then fold the top-right corner and bottom-left corner inward onto the crease lines. Are the two triangle edges a, b, c parallel to p, q, r? Let us animate the motion!",
                "diag": {"type": "ch5_p2_s2_live_triangle_fold_58", "fullToSide": True},
                "rows": [
                    {"tag": "STEP 1-2", "type": "step", "txt": "Fold square in half vertically, then fold both outer edges to the center crease (4 strips).", "vo": "First, fold the square down the middle, then fold both side edges into the center line to make four equal vertical strips."},
                    {"tag": "STEP 3", "type": "step", "txt": "Fold top-right corner (triangle a,b,c) and bottom-left corner (triangle p,q,r) to creases.", "vo": "Next, fold the top-right corner onto the crease to make triangle a, b, c, and the bottom-left corner to make triangle p, q, r."},
                    {"tag": "CHECK a & p", "type": "step", "txt": "Side a lies along a vertical crease and side p lies along the opposite vertical crease -> a || p.", "vo": "Look at side a and side p: both lie on parallel vertical creases, so a is parallel to p."},
                    {"tag": "CHECK b & q", "type": "step", "txt": "Sides b and q are both perpendicular to the vertical creases (horizontal) -> b || q.", "vo": "Sides b and q are both perpendicular to the vertical creases, which makes b parallel to q."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Yes! a || p, b || q, and hypotenuses c || r (both are 45° folds parallel to the same diagonal).", "vo": "And c and r are both 45-degree diagonal folds, so yes: a is parallel to p, b to q, and c to r!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "NOTATIONS • FIG 5.9 ★ IMPORTANT",
                "title": "Standard Geometry Notations: Parallel Arrows (>, >>) & 90° Square",
                "q": "How do mathematicians mark parallel lines and perpendicular lines on diagrams? (Fig. 5.9, p. 112)",
                "hook_vo": "When you look at an exam diagram, how do you know FOR SURE that two lines are parallel or perpendicular without guessing with your eyes? Mathematicians use secret arrowheads and square symbols! Let us master Figure 5.9.",
                "diag": {"type": "ch5_p2_s3_notations_59", "fullToSide": True},
                "rows": [
                    {"tag": "WHY NOTATE?", "type": "step", "txt": "Never guess by eye! Diagrams use exact symbols to show parallel and 90° lines.", "vo": "Never trust your eyes alone in geometry exams; always check for official parallel and right-angle symbols."},
                    {"tag": "FIRST PAIR", "type": "formula", "txt": "Single Arrow (>): Two lines marked with one matching arrow '>' are parallel to each other.", "vo": "First, a matching single arrowhead on two lines tells you those two lines are parallel."},
                    {"tag": "SECOND PAIR", "type": "formula", "txt": "Double Arrow (>>): A second, different pair of parallel lines uses two matching arrows '>>'.", "vo": "If a figure has a second set of parallel lines pointing a different way, we mark them with double arrows, or triple arrows for a third set."},
                    {"tag": "PERPENDICULAR", "type": "step", "txt": "Square Symbol (∟): A small square at the corner means the lines meet at exactly 90°.", "vo": "And when two lines meet at 90 degrees, we draw a small square bracket inside the corner."},
                    {"tag": "EXAM RULE", "type": "ans", "txt": "Match identical arrow counts (> with >, >> with >>) to spot parallel pairs instantly!", "vo": "Remember for exams: only lines with the exact same number of arrowheads belong to the same parallel set!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT Q1 • P. 113",
                "title": "Q1 (Fig. 5.10): Drawing Perpendicular Lines on Dot Paper",
                "q": "Draw lines perpendicular to each of the 4 given line segments on dot paper (Fig. 5.10, p. 113).",
                "hook_vo": "",
                "diag": {"type": "ch5_p2_s4_dot_perp_510", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Fig. 5.10 has 4 segments on a dot grid: horizontal, 45° diagonal, vertical, and steep slant.", "vo": "Figure 5.10 gives us four segments on dot paper: horizontal, 45-degree diagonal, vertical, and a steep slant."},
                    {"tag": "RULE", "type": "formula", "txt": "Dot-Grid Perpendicular Trick: Swap & negate (dx, dy) -> (-dy, dx) for exact 90°!", "vo": "Here is the magic dot-grid trick for 90 degrees: if a line goes right dx and down dy, its perpendicular goes right dy and up dx!"},
                    {"tag": "SEG 1 & 3", "type": "step", "txt": "Top horizontal -> draw straight vertical line.  Vertical segment -> draw straight horizontal line.", "vo": "For the horizontal line on top, draw straight down vertically. For the vertical line, draw straight across horizontally."},
                    {"tag": "SEG 2 (45°)", "type": "step", "txt": "45° diagonal (1 right, 1 up) -> perpendicular goes 1 right, 1 down (crossing at 90°).", "vo": "For the 45-degree diagonal going up-right, draw the perpendicular going down-right at 90 degrees."},
                    {"tag": "SEG 4 & ANS", "type": "ans", "txt": "Steep slant (2 right, 3 down) -> perpendicular goes 3 right, 2 up (or 2 right, 1.33 up via grid).", "vo": "And for the steep slant going 2 right and 3 down, a perpendicular swaps the steps to 3 right and 2 up. Every corner forms 90 degrees!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT Q2 • P. 113 ★",
                "title": "Q2 (Fig. 5.11): Marking Parallel Arrows & 90° Squares on 5 Grid Shapes",
                "q": "Mark parallel lines (>, >>) & perpendiculars (□) in Fig. 5.11; answer (a) and (b) (p. 113).",
                "hook_vo": "",
                "diag": {"type": "ch5_p2_s5_grid_shapes_511", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Fig. 5.11 shows 5 shaded polygons drawn on square grid paper.", "vo": "Figure 5.11 shows 5 shaded polygons drawn cleanly on square grid paper."},
                    {"tag": "MARK 90°", "type": "step", "txt": "Every corner where a grid horizontal meets a grid vertical gets a 90° square symbol.", "vo": "First, wherever a horizontal edge meets a vertical edge along the grid lines, mark a 90-degree square symbol."},
                    {"tag": "MARK PARALLEL", "type": "step", "txt": "Mark vertical pairs (>>), horizontal pairs (>), and matching diagonal pairs (>>>) on each shape.", "vo": "Next, mark matching single arrows on horizontal parallel edges, double arrows on vertical parallel edges, and triple arrows on matching slants."},
                    {"tag": "PART (a)", "type": "ans", "txt": "(a) Perpendicular lines were spotted where vertical and horizontal grid lines meet at 90°.", "vo": "Part a answer: We spotted perpendicular lines wherever vertical and horizontal grid lines meet at a 90-degree right angle."},
                    {"tag": "PART (b)", "type": "ans", "txt": "(b) Parallel lines were spotted as edges staying the exact same grid distance apart (same slope).", "vo": "Part b answer: We spotted parallel lines by finding opposite edges that stay the exact same grid distance apart and have equal slope."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT Q3 • P. 113",
                "title": "Q3: Drawing Different Sets of Parallel Lines on Dot Paper",
                "q": "Draw different sets of parallel line segments of varying lengths with dots as endpoints (p. 113).",
                "hook_vo": "",
                "diag": {"type": "ch5_p2_s6_dot_parallels_q3", "fullToSide": False},
                "rows": [
                    {"tag": "REQUIREMENT", "type": "step", "txt": "Draw multiple pairs of parallel segments of DIFFERENT lengths whose endpoints land on dots.", "vo": "Question 3 asks us to draw different sets of parallel line segments of varying lengths, with all endpoints landing cleanly on grid dots."},
                    {"tag": "FORMULA", "type": "formula", "txt": "Equal Slope Rule: Two segments are parallel if they share the same (rise / run) ratio.", "vo": "Two segments on dot paper are parallel whenever they share the exact same rise-over-run ratio."},
                    {"tag": "SET 1 (HORIZ)", "type": "step", "txt": "Horizontal set: 4-dot segment above a 3-dot segment (both have rise = 0).", "vo": "Set 1: Draw a horizontal segment spanning 4 dots above a shorter horizontal segment spanning 3 dots."},
                    {"tag": "SET 2 (VERT)", "type": "step", "txt": "Vertical set: 5-dot vertical segment beside a 3-dot vertical segment (both have run = 0).", "vo": "Set 2: Draw a tall vertical segment of 5 dots next to a shorter vertical segment of 3 dots."},
                    {"tag": "SET 3 & ANS", "type": "ans", "txt": "Diagonal sets: 45° segments (1 right, 1 up) of lengths 2 and 3 units -> all marked with '>'!", "vo": "Set 3: Draw two 45-degree diagonal segments of different lengths. Notice that parallel lines do NOT need to be equal in length!"}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT Q4 • P. 114",
                "title": "Q4 (Fig. 5.12): Drawing Parallel Lines to Segments a through h",
                "q": "Draw lines parallel to a–h in Fig. 5.12. Answer: (a) challenging? (b) which ones? (c) how?",
                "hook_vo": "",
                "diag": {"type": "ch5_p2_s7_dot_parallels_512", "fullToSide": False},
                "rows": [
                    {"tag": "EASY (a,b,c,d)", "type": "step", "txt": "Segments a, b, c, d are 45° diagonals (1 right, 1 up/down) -> easy to parallel on dots.", "vo": "Look at segments a, b, c, and d in Figure 5.12: they are 45-degree diagonals, so copying their 1-by-1 dot steps is easy."},
                    {"tag": "HARD (e,f,g,h)", "type": "step", "txt": "Segments e, f (steep 1 right, 3 down) and g, h (shallow 3 right, 1 up/down) are trickier!", "vo": "Segments e, f, g, and h sit at steeper or shallower angles, making them much harder to judge by eye."},
                    {"tag": "PART (a)", "type": "step", "txt": "(a) Did you find it challenging to draw some of them? Yes!", "vo": "Part a: Yes, drawing parallels to the non-45-degree slanted lines was challenging."},
                    {"tag": "PART (b)", "type": "step", "txt": "(b) Which ones? Line segments e, f, g, and h.", "vo": "Part b: Line segments e, f, g, and h were the challenging ones."},
                    {"tag": "PART (c) ANS", "type": "ans", "txt": "(c) How did you do it? By keeping a constant perpendicular distance (or matching dot-step slope)!", "vo": "Part c: We drew them accurately by keeping a constant perpendicular distance and matching the exact dot-grid step slope."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT Q5 • P. 114",
                "title": "Q5 (Fig. 5.13): Is Line b or Line c Parallel to Line a?",
                "q": "In Fig. 5.13, which line is parallel to line a — line b or line c? How do you decide?",
                "hook_vo": "",
                "diag": {"type": "ch5_p2_s8_which_parallel_513", "fullToSide": False},
                "rows": [
                    {"tag": "GIVEN", "type": "step", "txt": "Fig. 5.13 shows slanted segment a, with lines b and c meeting near the top endpoint.", "vo": "Figure 5.13 shows segment a below, and two segments b and c above it."},
                    {"tag": "TEST LINE b", "type": "step", "txt": "Look at line b: the gap between a and b shrinks toward the right — if extended, they meet!", "vo": "Test line b first: notice the gap between line a and line b gets wider or narrower along the line, so they will intersect if extended."},
                    {"tag": "TEST LINE c", "type": "step", "txt": "Look at line c: the perpendicular distance between a and c stays constant everywhere!", "vo": "Now test line c: the perpendicular distance between line a and line c remains identical at every point."},
                    {"tag": "RULE", "type": "formula", "txt": "Parallel Test: Lines with equal perpendicular distance everywhere never meet -> parallel.", "vo": "Because two lines that stay equidistant everywhere can never intersect, they are parallel."},
                    {"tag": "ANSWER", "type": "ans", "txt": "Line c is parallel to line a (constant equal distance apart, same inclination).", "vo": "Final answer: Line c is parallel to line a because they stay the exact same distance apart."}
                ]
            }
        ]
    },
    {
        "part": 3,
        "slug": "maths7_ch5_part3_16x9",
        "title": "Transversals, Corresponding Angles & Parallel Construction",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 5.5 • FIG 5.14 ★ PYQ",
                "title": "Transversals: 8 Angles Formed & Why Maximum 4 Are Distinct",
                "q": "What is a transversal? Can all 8 angles (or 5 angles) in Fig. 5.14 be different? (p. 115)",
                "hook_vo": "When a single straight highway crosses two different roads, we call that crossing road a transversal! Look at Figure 5.14: it creates 8 angles numbered 1 to 8. Can all 8 angles have different measurements? Or even 5 different measurements? Let us find out!",
                "diag": {"type": "ch5_p3_s1_transversal_8_angles", "fullToSide": True},
                "rows": [
                    {"tag": "DEFINITION", "type": "formula", "txt": "A line t that intersects two or more distinct lines l and m is called a transversal.", "vo": "A straight line t that intersects two other lines l and m at two different points is called a transversal."},
                    {"tag": "TOP 4 ANGLES", "type": "step", "txt": "At line l: ∠1 = ∠3 and ∠2 = ∠4 (Vertically Opposite Angles) -> at most 2 distinct angles!", "vo": "Look at the top intersection on line l: angle 1 equals angle 3, and angle 2 equals angle 4 by vertically opposite angles. That is at most 2 distinct measures!"},
                    {"tag": "BOTTOM 4 ANGLES", "type": "step", "txt": "At line m: ∠5 = ∠7 and ∠6 = ∠8 (Vertically Opposite Angles) -> at most 2 more distinct angles!", "vo": "At the bottom intersection on line m, angle 5 equals angle 7, and angle 6 equals angle 8 — again at most 2 distinct measures!"},
                    {"tag": "8 OR 5 DIFF?", "type": "step", "txt": "Can all 8 (or 5 like 6,5,4,3,2) be different? NO! Because 2 + 2 = max 4 distinct measures.", "vo": "So can all 8 angles be different? No! Can there be 5 different angles? Still no, because 2 plus 2 gives a maximum of 4 distinct measures!"},
                    {"tag": "ANSWER", "type": "ans", "txt": "A transversal cutting two lines forms 8 angles with a MAXIMUM of 4 distinct measures.", "vo": "Key takeaway: a transversal intersecting two lines forms 8 angles, with at most 4 distinct angle measurements."}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 5.6 • F-SHAPE ★ PYQ",
                "title": "Corresponding Angles & Activity 3: Building Parallel Lines (60° & 120°)",
                "q": "Identify all 4 pairs of corresponding angles and construct 2 distinct angles (Fig. 5.15-5.18).",
                "hook_vo": "Imagine riding an elevator up the transversal from line m to line l! An angle in the top-right corner of the bottom crossing matches the top-right corner of the top crossing. These matching-position twins are called Corresponding Angles! Let us watch Activity 3 build parallel lines with them.",
                "diag": {"type": "ch5_p3_s2_corresponding_f_shape", "fullToSide": True},
                "rows": [
                    {"tag": "DEFINITION", "type": "formula", "txt": "Corresponding Angles occupy the SAME relative position at both crossings (F-shape).", "vo": "Corresponding angles sit in the exact same corner position at each intersection, forming an F-shape."},
                    {"tag": "ALL 4 PAIRS", "type": "step", "txt": "In Fig. 5.14: (∠1, ∠5), (∠2, ∠6), (∠3, ∠7), and (∠4, ∠8) are the 4 corresponding pairs.", "vo": "In Figure 5.14, the four pairs of corresponding angles are 1 and 5, 2 and 6, 3 and 7, and 4 and 8."},
                    {"tag": "ACT 3 STEP 1-2", "type": "step", "txt": "Draw line l cut by t at X with ∠a = 60°. Linear pair = 180° - 60° = 120° (2 measures).", "vo": "In Activity 3, draw line l cut by transversal t at X with angle a equal to 60 degrees. Its linear pair is automatically 120 degrees."},
                    {"tag": "ACT 3 STEP 3-4", "type": "step", "txt": "Mark Y on t and draw line m at ∠b = 60° (copying ∠a). Now only 60° & 120° exist!", "vo": "Mark point Y on t and draw line m making an equal 60-degree corresponding angle b. Now only two distinct angles exist: 60 and 120!"},
                    {"tag": "DISCOVERY", "type": "ans", "txt": "Because corresponding angles ∠a = ∠b = 60°, lines l and m are perfectly PARALLEL!", "vo": "And look at lines l and m: because their corresponding angles are equal, lines l and m are parallel!"}
                ]
            },
            {
                "mode": "ACTIVITY",
                "badge": "ACTIVITY 4 & 5 • P. 117 ★ IMPORTANT",
                "title": "Tracing Paper Proof: Equal Corresponding Angles ⇔ Parallel Lines",
                "q": "Verify corresponding angles on parallel vs non-parallel lines (Fig. 5.19 & Fig. 5.20, p. 117).",
                "hook_vo": "Let us do Activity 4 and 5 with a transparent tracing sheet! Trace angle a at the top parallel line, and slide the tracing paper straight down the transversal onto angle b. Watch what happens when the lines are parallel versus tilted!",
                "diag": {"type": "ch5_p3_s3_tracing_paper_519_520", "fullToSide": True},
                "rows": [
                    {"tag": "ACTIVITY 4", "type": "step", "txt": "In Fig. 5.19 (l || m), trace ∠a on tracing paper and slide it down t over ∠b.", "vo": "In Activity 4, lines l and m are marked parallel with arrows. Trace angle a and slide it down transversal t onto angle b."},
                    {"tag": "RESULT 4", "type": "formula", "txt": "∠a aligns EXACTLY over ∠b!  Parallel lines ALWAYS give EQUAL corresponding angles.", "vo": "They overlap identically! When a transversal cuts parallel lines, corresponding angles are always equal."},
                    {"tag": "ACTIVITY 5", "type": "step", "txt": "In Fig. 5.20, l and m tilt toward each other (non-parallel). Try drawing t with equal angles.", "vo": "Now look at Activity 5 in Figure 5.20: lines l and m are not parallel. Try to draw a transversal making equal corresponding angles."},
                    {"tag": "RESULT 5", "type": "step", "txt": "Impossible! Non-parallel lines NEVER have equal corresponding angles for ANY transversal.", "vo": "It is impossible! When two lines are not parallel, their corresponding angles can never be equal."},
                    {"tag": "GOLDEN RULE", "type": "ans", "txt": "Corresponding angles are equal IF AND ONLY IF the two lines are parallel (l || m).", "vo": "This gives the golden test: two lines are parallel if and only if their corresponding angles are equal!"}
                ]
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 5.7 • FIG 5.21-5.22 ★",
                "title": "Drawing Parallel Lines Using a Ruler and Sliding Set Square",
                "q": "How do you draw a pair of parallel lines with a ruler and set square? (Fig. 5.21-5.22, p. 118)",
                "hook_vo": "How do architects and engineers draw dead-straight parallel lines in seconds? They use a ruler as a railway track and slide a triangular set square right along it! Watch why that guarantees 100% parallel lines.",
                "diag": {"type": "ch5_p3_s4_set_square_slide", "fullToSide": True},
                "rows": [
                    {"tag": "TOOLS", "type": "step", "txt": "Need: 1 straight ruler (held steady as track) + 1 right-angled set square.", "vo": "Take a straight ruler and a right-angled triangular set square from your geometry box."},
                    {"tag": "FIG 5.21", "type": "step", "txt": "Draw line l along the ruler, place the set square against l, and slide it to draw 90° lines.", "vo": "In Figure 5.21, hold the ruler steady along line l and slide the set square along it to draw two perpendicular lines."},
                    {"tag": "WHY PARALLEL?", "type": "formula", "txt": "Both new lines meet line l at 90° -> equal corresponding angles (90° = 90°) => PARALLEL!", "vo": "Why are they parallel? Because line l acts as a transversal making equal 90-degree corresponding angles with both lines!"},
                    {"tag": "FIG 5.22", "type": "step", "txt": "In Fig. 5.22, slide using the slanted edge of the set square: equal acute angles => parallel!", "vo": "In Figure 5.22, you can even draw along the slanted long side of the set square while sliding — the angles stay equal, so the lines are still parallel!"},
                    {"tag": "CONCLUSION", "type": "ans", "txt": "Sliding a set square along a fixed ruler preserves equal corresponding angles -> parallel lines.", "vo": "Sliding a set square along a fixed ruler always preserves equal corresponding angles, guaranteeing parallel lines."}
                ]
            },
            {
                "mode": "EXERCISE",
                "badge": "P. 119-120 • FIG 5.23-5.24 ★ PYQ",
                "title": "Parallel Line Through Point A: Set Square & Paper-Folding Proof",
                "q": "Draw a line parallel to l through outside point A (Fig. 5.23), and explain paper-fold Fig. 5.24.",
                "hook_vo": "Suppose you are given line l and an outside point A. How do you construct a line parallel to l that passes EXACTLY through point A — first using your geometry box, and second using just paper folding? Let us animate both methods!",
                "diag": {"type": "ch5_p3_s5_point_a_parallel_fold", "fullToSide": True},
                "rows": [
                    {"tag": "STEP 1-2", "type": "step", "txt": "Geometry Box (Fig. 5.23): Place set square edge on line l; hold ruler firmly on its other leg.", "vo": "Method 1 using geometry tools: place one edge of the set square flat along line l, and hold your ruler tightly against the other edge as a rail."},
                    {"tag": "STEP 3-4", "type": "step", "txt": "Slide set square along the fixed ruler until its edge touches point A; draw line m.", "vo": "Slide the set square smoothly along the stationary ruler until its edge reaches point A, then draw line m."},
                    {"tag": "PAPER FOLD 1", "type": "step", "txt": "Paper Folding (Fig. 5.24): Fold paper over l so l lands on itself through A -> crease t ⊥ l.", "vo": "Method 2 by paper folding: fold line l onto itself passing through point A to create perpendicular crease t."},
                    {"tag": "PAPER FOLD 2", "type": "step", "txt": "Fold crease t onto itself passing through point A -> new crease m ⊥ t.", "vo": "Next, fold crease t onto itself passing through point A to create a second crease m perpendicular to t."},
                    {"tag": "PROOF & ANS", "type": "ans", "txt": "Both l ⊥ t and m ⊥ t => corresponding angles are 90° = 90° => l || m through point A!", "vo": "Why are l and m parallel? Because both l and m are perpendicular to t, making equal 90-degree corresponding angles!"}
                ]
            }
        ]
    }
]
