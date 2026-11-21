"""
Class 7 Maths (Ganita Prakash) - Chapter 3: A Peek Beyond the Point
Parts 1 to 3 (Slides 1 to 24 — 8 Dedicated Slides Per Part)

Mandatory Standards:
- >= 5 down-by-down exam-ready rows per slide
- Unique diag.type per slide (24/24 unique in Parts 1-3, ZERO generic template bars!)
- Concept/Activity/Example/Summary slides support fullToSide visual hooks
- Student-friendly step-by-step teacher narration in Indian English (en-IN-PrabhatNeural)
"""

PARTS_1_TO_3 = [
    # =========================================================================
    # PART 1: NEED FOR SMALLER UNITS & TENTHS (pp. 46-50, Slides 1-8)
    # =========================================================================
    {
        "part_num": 1,
        "slug": "part1",
        "part_title": "Part 1: Tenths & Fractional Units (pp. 46-50)",
        "section_badge": "SEC 3.1 - 3.2",
        "slides": [
            {
                "mode": "CONCEPT",
                "badge": "SEC 3.1 • NEED FOR TENTHS ★",
                "title": "Why Tenths? Sonu's Screws Between Whole Centimetres",
                "q": "Measure both screws precisely between centimetre marks (p. 46-47).",
                "hook": "Picture Sonu's mother fixing a TV stand with two screws that stop between whole centimetre marks! Because whole centimetres cannot separate them, we split one centimetre into ten equal tiny parts called tenths.",
                "rows": [
                    {
                        "tag": "REAL WHY",
                        "type": "step",
                        "txt": "Screws end between 2 & 3 cm and 3 & 4 cm — whole cm is too rough.",
                        "say": "First, why do we need smaller units? Both screws end between whole centimetre marks, so whole centimetres cannot tell their exact length."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Split 1 cm into 10 equal parts -> 1 small division = 1/10 cm (one-tenth cm).",
                        "say": "Here is our rule: split one centimetre into ten equal parts so every small division equals one-tenth of a centimetre."
                    },
                    {
                        "tag": "SCREW 1",
                        "type": "step",
                        "txt": "Left screw = 2 full cm + 7 tiny parts = 2 7/10 cm (\"two and seven-tenth cm\").",
                        "say": "Read the left screw on the yellow scale: it covers two whole centimetres plus seven tiny divisions, so it measures two and seven-tenth centimetres."
                    },
                    {
                        "tag": "SCREW 2",
                        "type": "step",
                        "txt": "Right screw = 3 full cm + 2 tiny parts = 3 2/10 cm (\"three and two-tenth cm\").",
                        "say": "Read the right screw: three whole centimetres plus two tiny divisions past three equals three and two-tenth centimetres."
                    },
                    {
                        "tag": "COMPARE",
                        "type": "step",
                        "txt": "Difference = 3 2/10 - 2 7/10 = 32/10 - 27/10 = 5/10 cm (= 1/2 cm).",
                        "say": "Subtract their lengths in tenths: thirty-two tenths minus twenty-seven tenths equals five-tenths of a centimetre, or half a centimetre longer."
                    },
                    {
                        "tag": "EXAM TIP",
                        "type": "ans",
                        "txt": "Always start strictly at 0 cm; read wholes first and count 1/10 ticks next.",
                        "say": "Exam tip: check zero alignment first, count whole centimetres, and count tenth ticks up to the tip."
                    }
                ],
                "diag": {"type": "screws_magnify_3d", "fullToSide": True}
            },
            {
                "mode": "ACTIVITY",
                "badge": "ACTIVITY • P. 48 ★",
                "title": "Measure Eraser, Pencil & Chalk on Realistic 3D Rulers",
                "q": "Read the lengths of the eraser, sharpened pencil, and chalk piece (p. 48).",
                "hook": "Look at these three everyday items lined along the blue zero line of three glossy yellow rulers! Watch each red dashed line drop cleanly from the object's right tip right onto its exact tenth tick mark.",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Length = (Whole cm before tip) + (Number of 1/10 cm ticks past whole).",
                        "say": "Using our tenth-scale rule: check left zero alignment, count full centimetres, and count the small one-tenth ticks."
                    },
                    {
                        "tag": "ERASER",
                        "type": "step",
                        "txt": "Blue-white 3D eraser drops to 4 ticks past 2 cm -> 2 + 4/10 = 2 4/10 cm.",
                        "say": "Follow the red dashed line from the blue-and-white three-D eraser: it stops four ticks past two centimetres, so length equals two and four-tenth centimetres."
                    },
                    {
                        "tag": "PENCIL",
                        "type": "step",
                        "txt": "Hexagonal wooden pencil tip drops to 5 ticks past 4 cm -> 4 5/10 cm.",
                        "say": "Follow the dashed line from the sharp graphite tip of the golden pencil: it touches the half-mark five ticks past four centimetres — four and five-tenth centimetres."
                    },
                    {
                        "tag": "SIMPLIFY",
                        "type": "step",
                        "txt": "Since 5/10 = 1/2, pencil length also writes cleanly as 4 1/2 cm.",
                        "say": "And since five-tenths simplifies to one-half, four and five-tenth centimetres equals four and a half centimetres."
                    },
                    {
                        "tag": "CHALK",
                        "type": "step",
                        "txt": "White cylindrical chalk drops to 4 ticks past 1 cm -> 1 4/10 cm.",
                        "say": "Now look at the bottom ruler: the white chalk piece ends four ticks past one centimetre, giving one and four-tenth centimetres."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Eraser = 2 4/10 cm  |  Pencil = 4 5/10 cm (4 1/2 cm)  |  Chalk = 1 4/10 cm.",
                        "say": "All three measurements are confirmed: two and four-tenths, four and five-tenths, and one and four-tenth centimetres."
                    }
                ],
                "diag": {"type": "objects_on_3_rulers_3d", "fullToSide": True}
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 3.2 • FRACTIONAL UNITS ★",
                "title": "Fractional Units: Mixed Form, Expanded Form & Reading Aloud",
                "q": "Express 3 4/10 as tenths and read 4 1/10, 4/10, 41/10, 41 1/10 aloud (pp. 48-49).",
                "hook": "Watch three glowing ten-slice golden wheels and four extra tenth wedges! Even without a metric scale, breaking any whole unit into ten equal one-tenth pieces reveals how mixed numbers convert cleanly into pure tenths.",
                "rows": [
                    {
                        "tag": "IDENTITY",
                        "type": "formula",
                        "txt": "1 whole unit = 10 × (1/10) = 10/10   (ten one-tenths make one whole).",
                        "say": "Remember the base formula: every single whole unit equals ten one-tenths, or ten over ten."
                    },
                    {
                        "tag": "EXPAND",
                        "type": "step",
                        "txt": "Pencil = 3 4/10 units = (3 × 1) + (4 × 1/10) = 3 + 4/10 units.",
                        "say": "Take the textbook example measuring three and four-tenth units: expand it into three times one whole plus four times one-tenth."
                    },
                    {
                        "tag": "CONVERT /10",
                        "type": "step",
                        "txt": "= 10/10 + 10/10 + 10/10 + 4/10 = (30 + 4)/10 = 34/10 (\"thirty-four tenths\").",
                        "say": "Each whole turns into ten-tenths, so three wholes plus four-tenths equals thirty-four tenths."
                    },
                    {
                        "tag": "READ 1-2",
                        "type": "step",
                        "txt": "4 1/10 -> \"four and one-tenth\";    4/10 -> \"four-tenths\".",
                        "say": "Practice reading the first two prompts aloud: four and one-tenth, and four-tenths."
                    },
                    {
                        "tag": "READ 3",
                        "type": "step",
                        "txt": "41/10 -> \"forty-one tenths\" (= 40/10 + 1/10 = 4 1/10 wholes!).",
                        "say": "Next is forty-one tenths: split forty-one into forty plus one tenths to see it equals four and one-tenth!"
                    },
                    {
                        "tag": "READ 4",
                        "type": "ans",
                        "txt": "41 1/10 -> \"forty-one and one-tenth\" (= 411/10 — ten times larger than 41/10!).",
                        "say": "Compare that with forty-one and one-tenth, which equals four hundred eleven tenths — over ten times larger!"
                    }
                ],
                "diag": {"type": "tenths_chocolate_and_speech_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • P. 49 (1-2) ★",
                "title": "Measure USB Flash Drive & Pencil Box in Mixed & Tenths Form",
                "q": "Find lengths of (1) USB drive and (2) Pencil box in units & tenths (p. 49).",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Scale marks each whole unit split into 10 equal tenths (1 tick = 1/10 unit).",
                        "say": "On page forty-nine, both objects are placed strictly at zero along a unit-and-tenths scale."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Improper Tenths Form:  a b/10 = [(a × 10) + b] / 10  total tenths.",
                        "say": "Use the mixed-to-tenths formula: multiply the whole units by ten, then add the leftover tenths."
                    },
                    {
                        "tag": "USB READ",
                        "type": "step",
                        "txt": "1. Metallic USB Flash Drive passes 4 wholes by 8 ticks -> 4 8/10 units.",
                        "say": "Look at the blue-and-steel three-D USB flash drive at the top: its tip drops directly to eight ticks past four, so it is four and eight-tenth units."
                    },
                    {
                        "tag": "USB /10",
                        "type": "step",
                        "txt": "4 8/10 = (4 × 10 + 8)/10 = 40/10 + 8/10 = 48/10 units.",
                        "say": "Convert four and eight-tenths into pure tenths: forty-tenths plus eight-tenths equals forty-eight tenths."
                    },
                    {
                        "tag": "BOX READ",
                        "type": "step",
                        "txt": "2. Red Pencil Box passes 2 wholes by 9 ticks -> 2 9/10 units.",
                        "say": "Now look at the hinged red pencil box below: it stops one tiny tick short of three, which is two wholes and nine-tenths."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "USB = 4 8/10 (48/10) units;   Pencil Box = 2 9/10 = 29/10 units.",
                        "say": "In pure tenths, two wholes give twenty-tenths plus nine gives twenty-nine tenths! So USB is forty-eight tenths and Pencil Box is twenty-nine tenths."
                    }
                ],
                "diag": {"type": "usb_pencilbox_scale_3d", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • P. 49 (3-4) ★",
                "title": "Measure Glove Thumb & Green Leaf in Mixed & Tenths Form",
                "q": "Find lengths of (3) Orange-glove thumb and (4) Green leaf in units & tenths (p. 49).",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Thumb sits on 0..5 scale; long green leaf extends past 10 on 0..11 scale.",
                        "say": "Now let us measure objects three and four from page forty-nine: the thumb and the long leaf."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Mixed a b/10 = [(a × 10) + b] / 10   (remember 5/10 = 1/2!).",
                        "say": "Again apply the mixed-to-tenths formula: multiply whole units by ten and add the remaining tenths."
                    },
                    {
                        "tag": "THUMB",
                        "type": "step",
                        "txt": "3. Glove Thumb stops 5 ticks past 1 whole -> 1 5/10 units (= 1 1/2 units).",
                        "say": "On the top scale, the orange thumb tip aligns right at five ticks past one whole: one and five-tenths, or one and a half units."
                    },
                    {
                        "tag": "THUMB /10",
                        "type": "step",
                        "txt": "1 5/10 = (1 × 10 + 5)/10 = 15/10 units.",
                        "say": "One whole is ten-tenths, plus five gives fifteen-tenths."
                    },
                    {
                        "tag": "LEAF READ",
                        "type": "step",
                        "txt": "4. Veined Green Leaf reaches 10 wholes + 7 ticks -> 10 7/10 units.",
                        "say": "On the bottom zero-to-eleven scale, trace from zero all the way to the leaf tip: ten wholes and seven tiny ticks past ten!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Leaf = 10 7/10 = (100 + 7)/10 = 107/10 units;   Thumb = 15/10 units.",
                        "say": "Ten wholes make one hundred tenths, plus seven-tenths gives one hundred seven tenths for the leaf, and fifteen tenths for the thumb!"
                    }
                ],
                "diag": {"type": "thumb_leaf_scale_3d", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "ORDERING • P. 49 ★",
                "title": "Arrange 8 Fractional Lengths in Increasing Order",
                "q": "Arrange in increasing order: 9/10, 1 7/10, 130/10, 13 1/10, 10 5/10, 7 6/10, 6 7/10, 4/10.",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Convert all numbers to same denominator 10 (total tenths), then sort numerators.",
                        "say": "Golden ordering rule: convert every mixed number and improper fraction to pure tenths over ten before comparing!"
                    },
                    {
                        "tag": "SMALL 4",
                        "type": "step",
                        "txt": "4/10 (4),   9/10 (9),   1 7/10 = 17/10 (17),   6 7/10 = 67/10 (67).",
                        "say": "Convert the smaller numbers: four-tenths, nine-tenths, one and seven-tenths equals seventeen-tenths, and six and seven-tenths equals sixty-seven tenths."
                    },
                    {
                        "tag": "MIDDLE 2",
                        "type": "step",
                        "txt": "7 6/10 = (7×10+6)/10 = 76/10;   10 5/10 = (10×10+5)/10 = 105/10.",
                        "say": "Next convert the middle values: seven and six-tenths becomes seventy-six tenths, and ten and five-tenths becomes one hundred five tenths."
                    },
                    {
                        "tag": "TOP 2",
                        "type": "step",
                        "txt": "130/10 = 13 wholes (already 130 tenths);   13 1/10 = 131/10 (largest!).",
                        "say": "Watch the top two carefully: one hundred thirty tenths equals thirteen wholes, while thirteen and one-tenth equals one hundred thirty-one tenths!"
                    },
                    {
                        "tag": "SORT /10",
                        "type": "step",
                        "txt": "4/10 < 9/10 < 17/10 < 67/10 < 76/10 < 105/10 < 130/10 < 131/10.",
                        "say": "Climb the mountain ridge flags in exact order: four, nine, seventeen, sixty-seven, seventy-six, one hundred five, one hundred thirty, one hundred thirty-one tenths."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "4/10 < 9/10 < 1 7/10 < 6 7/10 < 7 6/10 < 10 5/10 < 130/10 < 13 1/10.",
                        "say": "Write the original textbook numbers back in exact ascending order for full marks!"
                    }
                ],
                "diag": {"type": "tenths_mountain_peaks_3d", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "ORDERING • P. 50 ★ PYQ",
                "title": "Compare Tricky Set: 4 1/10, 4/10, 41/10, 41 1/10",
                "q": "Arrange 4 1/10, 4/10, 41/10, and 41 1/10 in increasing order (p. 50).",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Compare four look-alike expressions: 4 1/10,   4/10,   41/10,   41 1/10.",
                        "say": "Students often lose marks here because all four expressions contain the digits four, one, and ten! Let us inspect each carefully."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Convert every number to tenths:  a b/10 = (10a + b)/10.",
                        "say": "Apply the exact conversion formula to bring all four to pure tenths."
                    },
                    {
                        "tag": "FIND 1 & 2",
                        "type": "step",
                        "txt": "4/10 = 4 tenths (less than 1 whole!);   4 1/10 = (4×10+1)/10 = 41/10!",
                        "say": "Look! Four-tenths is less than one whole unit, whereas four and one-tenth equals forty-one tenths!"
                    },
                    {
                        "tag": "EQUALITY!",
                        "type": "warn",
                        "txt": "41/10 and 4 1/10 are EXACTLY EQUAL (= 41/10 = 4.1 on balance beam!).",
                        "say": "Pause for three seconds — look at our brass balance scale! Forty-one tenths and four and one-tenth balance identically at forty-one tenths!"
                    },
                    {
                        "tag": "LARGEST",
                        "type": "step",
                        "txt": "41 1/10 = (41×10 + 1)/10 = 411/10 (over 10 times bigger than 41/10!).",
                        "say": "Meanwhile forty-one and one-tenth equals four hundred eleven tenths — massive compared to the others!"
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Increasing order:  4/10  <  41/10  (= 4 1/10)  <  41 1/10.",
                        "say": "So the exact increasing order is four-tenths, then forty-one tenths which equals four and one-tenth, and largest is forty-one and one-tenth!"
                    }
                ],
                "diag": {"type": "four_fortyone_balance_3d", "fullToSide": False}
            },
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX • P. 50 ★ PYQ",
                "title": "Adding Tenths — Sonu's Arm (2 7/10 + 3 6/10) by All 3 Methods",
                "q": "Forearm = 2 7/10 units, upper arm = 3 6/10 units. Find total arm length (p. 50).",
                "hook": "Watch Sonu's bent arm unfold straight along the glowing measuring tape! His forearm measures two and seven-tenth units and his upper arm measures three and six-tenth units. Watch seven-tenths and six-tenths fill a complete ten-slice carry ring!",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Length of forearm = 2 7/10 units;   Upper arm = 3 6/10 units.",
                        "say": "Write what is given cleanly: forearm equals two and seven-tenth units, and upper arm equals three and six-tenth units."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Total = (Whole + Whole) + (Tenths + Tenths),  regrouping 10/10 = 1 whole carry.",
                        "say": "Here is the addition formula: add wholes with wholes, tenths with tenths, and carry every ten-tenths as one whole."
                    },
                    {
                        "tag": "METHOD 1",
                        "type": "step",
                        "txt": "Group: (2 + 3) + (7/10 + 6/10) = 5 + 13/10 = 5 + (10/10 + 3/10) = 6 3/10.",
                        "say": "Method one splits wholes and tenths: two plus three is five, and seven-tenths plus six-tenths is thirteen-tenths, which regroups into one whole and three-tenths — total six and three-tenth units."
                    },
                    {
                        "tag": "METHOD 2",
                        "type": "step",
                        "txt": "Vertical align: 2 7/10 + 3 6/10 -> 13/10 gives 3/10 & +1 carry to 5 = 6 3/10.",
                        "say": "Method two is vertical column addition: seven-tenths plus six-tenths gives three-tenths with one carried to the units column, giving six and three-tenths."
                    },
                    {
                        "tag": "METHOD 3",
                        "type": "step",
                        "txt": "Pure tenths: 2 7/10 = 27/10,   3 6/10 = 36/10 -> 27/10 + 36/10 = 63/10.",
                        "say": "Method three converts both to pure tenths first: twenty-seven tenths plus thirty-six tenths equals sixty-three tenths."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total length of Sonu's arm = 6 3/10 units (= 63/10 units, verified!).",
                        "say": "Sixty-three tenths equals six and three-tenth units — all three textbook methods confirm the exact same answer!"
                    }
                ],
                "diag": {"type": "sonu_arm_3_methods_3d", "fullToSide": True}
            }
        ]
    },

    # =========================================================================
    # PART 2: HONEYBEE, SUBTRACTION, SEQUENCES & HUNDREDTHS (pp. 51-56, Slides 9-16)
    # =========================================================================
    {
        "part_num": 2,
        "slug": "part2",
        "part_title": "Part 2: Honeybee, Subtraction & Hundredths (pp. 51-56)",
        "section_badge": "P. 51 - SEC 3.3",
        "slides": [
            {
                "mode": "EXAMPLE",
                "badge": "TRY THIS • P. 51 ★",
                "title": "3D Honeybee Body Length: Head + Thorax + Abdomen",
                "q": "Find total length of honeybee: Head = 2 3/10, Thorax = 5 4/10, Abdomen = 7 5/10 (p. 51).",
                "hook": "Meet our hyper-detailed three-D honeybee! Look at its glossy compound eye, translucent veined wings, and golden striped abdomen measured across three exact brackets: head two and three-tenths, thorax five and four-tenths, and abdomen seven and five-tenths!",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Head = 2 3/10,   Thorax = 5 4/10,   Abdomen = 7 5/10 units.",
                        "say": "List every given measurement down by down: head two and three-tenths, thorax five and four-tenths, and abdomen seven and five-tenths units."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Total Length = (Sum of wholes) + (Sum of tenths),  using 10/10 = 1 whole carry.",
                        "say": "Use our addition rule: group the three whole parts together, add the three tenth parts together, and regroup ten-tenths as one whole."
                    },
                    {
                        "tag": "WHOLES",
                        "type": "step",
                        "txt": "Sum of whole units = 2 + 5 + 7 = 14 whole units.",
                        "say": "Step one, add the wholes: two plus five plus seven equals fourteen whole units."
                    },
                    {
                        "tag": "TENTHS",
                        "type": "step",
                        "txt": "Sum of tenths = 3/10 + 4/10 + 5/10 = 12/10 = 10/10 + 2/10 = 1 2/10.",
                        "say": "Step two, add the tenths: three plus four plus five gives twelve-tenths, which regroups into one whole plus two-tenths."
                    },
                    {
                        "tag": "CHECK /10",
                        "type": "step",
                        "txt": "Pure tenths check: 23/10 + 54/10 + 75/10 = 152/10 = 15 2/10.",
                        "say": "Quick exam check in tenths: twenty-three plus fifty-four plus seventy-five equals one hundred fifty-two tenths, or fifteen and two-tenths."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "Total Honeybee Length = 14 + 1 2/10 = 15 2/10 units.",
                        "say": "Combining fourteen wholes plus one and two-tenths gives our final answer: the honeybee measures fifteen and two-tenth units."
                    }
                ],
                "diag": {"type": "honeybee_3d_segments", "fullToSide": True}
            },
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX • P. 51 ★ PYQ",
                "title": "Subtracting Lengths: Shylaja's Middle Finger (12 4/10 - 6 7/10)",
                "q": "Hand = 12 4/10 units, palm = 6 7/10 units. Find middle finger length (p. 51).",
                "hook": "Look at Shylaja's hand traced cleanly on the board! Her full hand stretches twelve and four-tenths while her palm measures six and seven-tenths. Since four-tenths is less than seven-tenths, watch one whole unit unlock into ten-tenths so we can subtract!",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Total hand length = 12 4/10 units;   Palm length = 6 7/10 units.",
                        "say": "Write what is given: total hand length is twelve and four-tenth units, and palm length is six and seven-tenth units."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Finger = Hand - Palm = 12 4/10 - 6 7/10  (Borrow 1 whole = 10/10 when needed!).",
                        "say": "Since four-tenths is smaller than seven-tenths, state the borrowing rule: borrow one whole as ten-tenths."
                    },
                    {
                        "tag": "METHOD 1",
                        "type": "step",
                        "txt": "(12 - 6) + (4/10 - 7/10) = 6 - 3/10 = 5 + 10/10 - 3/10 = 5 7/10.",
                        "say": "Method one: subtract wholes to get six, tenths leaves minus three-tenths; taking three-tenths from one whole leaves five and seven-tenths."
                    },
                    {
                        "tag": "METHOD 2",
                        "type": "step",
                        "txt": "Borrow 1 whole: 12 4/10 = 11 + (10/10 + 4/10) = 11 14/10.",
                        "say": "Method two: rewrite twelve and four-tenths as eleven and fourteen-tenths by exchanging one whole for ten-tenths."
                    },
                    {
                        "tag": "SUBTRACT",
                        "type": "step",
                        "txt": "11 14/10 - 6 7/10 = (11 - 6) + (14/10 - 7/10) = 5 7/10 units.",
                        "say": "Subtract cleanly: eleven minus six equals five wholes, and fourteen-tenths minus seven-tenths equals seven-tenths."
                    },
                    {
                        "tag": "METHOD 3",
                        "type": "ans",
                        "txt": "Pure tenths check: 124/10 - 67/10 = 57/10 = 5 7/10 units.",
                        "say": "Method three confirms: one hundred twenty-four tenths minus sixty-seven tenths equals fifty-seven tenths — middle finger is five and seven-tenth units."
                    }
                ],
                "diag": {"type": "hand_palm_subtract_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • P. 52 ★",
                "title": "World's Smallest Fish: Danio vs Philippine Goby",
                "q": "How much longer is Celestial Pearl Danio (2 4/10 cm) than Philippine Goby (9/10 cm)?",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "Celestial Pearl Danio = 2 4/10 cm;   Philippine Goby = 9/10 cm.",
                        "say": "Given in our tiny fish biology puzzle: the Celestial Pearl Danio measures two and four-tenth centimetres, and the tiny Philippine Goby measures nine-tenths of a centimetre."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Difference = Danio - Goby = 2 4/10 - 9/10   (Borrow 1 = 10/10 since 4/10 < 9/10).",
                        "say": "To find how much longer the Danio is, subtract two and four-tenths minus nine-tenths."
                    },
                    {
                        "tag": "BORROW 1",
                        "type": "step",
                        "txt": "Borrow 1 whole as 10/10:  2 4/10 = 1 + 10/10 + 4/10 = 1 14/10 cm.",
                        "say": "Since four-tenths is smaller than nine-tenths, borrow one whole from two as ten-tenths, turning two and four-tenths into one and fourteen-tenths."
                    },
                    {
                        "tag": "SUBTRACT",
                        "type": "step",
                        "txt": "Difference = 1 14/10 - 9/10 = 1 + (14 - 9)/10 = 1 5/10 cm.",
                        "say": "Fourteen-tenths minus nine-tenths leaves five-tenths, so the difference is one and five-tenth centimetres."
                    },
                    {
                        "tag": "CHECK /10",
                        "type": "step",
                        "txt": "Pure tenths check: 24/10 - 9/10 = 15/10 = 1 5/10 cm.",
                        "say": "Quick check: twenty-four tenths minus nine-tenths equals fifteen-tenths, which equals one and five-tenths."
                    },
                    {
                        "tag": "ANSWER",
                        "type": "ans",
                        "txt": "The Danio is 1 5/10 cm (= 1 1/2 cm) longer than the Philippine Goby.",
                        "say": "So the Celestial Pearl Danio is one and five-tenth centimetres, or one and a half centimetres, longer than the Philippine Goby!"
                    }
                ],
                "diag": {"type": "tiny_fish_ruler_3d", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • P. 52 (a-c) ★ PYQ",
                "title": "Increasing Tenth Sequences (a), (b) and (c)",
                "q": "Find the next 4 numbers: (a) 4 3/10, 4 6/10... (b) 8 7/10, 9 2/10... (c) 7 6/10, 8 7/10...",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Pattern Step = Term 2 - Term 1;   add step repeatedly & regroup 10/10 = +1!",
                        "say": "Always find the exact constant jump by subtracting the first term from the second term, and carry one whole whenever tenths reach ten-tenths!"
                    },
                    {
                        "tag": "STEP (a)",
                        "type": "step",
                        "txt": "(a) Jump: 4 6/10 - 4 3/10 = +3/10 each step!",
                        "say": "In sequence a, four and six-tenths minus four and three-tenths shows we add three-tenths at every lily pad!"
                    },
                    {
                        "tag": "ANS (a)",
                        "type": "step",
                        "txt": "(a) After 4 6/10 -> 4 9/10,   5 2/10 (12/10 carry!),   5 5/10,   5 8/10.",
                        "say": "So sequence a lands on four and nine-tenths, five and two-tenths, five and five-tenths, and five and eight-tenths."
                    },
                    {
                        "tag": "ANS (b)",
                        "type": "step",
                        "txt": "(b) Jump +5/10: After 9 2/10 -> 9 7/10,   10 2/10,   10 7/10,   11 2/10.",
                        "say": "In sequence b, nine and two-tenths minus eight and seven-tenths equals plus five-tenths! Adding five-tenths gives nine and seven-tenths, ten and two-tenths, ten and seven-tenths, and eleven and two-tenths."
                    },
                    {
                        "tag": "STEP (c)",
                        "type": "step",
                        "txt": "(c) Jump: 8 7/10 - 7 6/10 = +1 1/10 each step! (8 7/10 + 1 1/10 = 9 8/10)",
                        "say": "In sequence c, each jump adds one whole and one-tenth! Watch nine and eight-tenths to ten and nine-tenths!"
                    },
                    {
                        "tag": "ANS (c)",
                        "type": "ans",
                        "txt": "(c) Next terms:  9 8/10,   10 9/10,   12 (11 + 10/10!),   13 1/10.",
                        "say": "Add one and one-tenth to ten and nine-tenths: nine-tenths plus one-tenth makes ten-tenths — which carries one whole to make exact twelve, followed by thirteen and one-tenth!"
                    }
                ],
                "diag": {"type": "tenth_seq_abc_steps_3d", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • P. 52 (d-f) ★ PYQ",
                "title": "Decreasing Tenth Sequences (d), (e) and (f)",
                "q": "Extend (d) 5 7/10, 5 3/10... (e) 13 5/10, 13, 12 5/10... (f) 11 5/10, 10 4/10, 9 3/10...",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "For shrinking sequences: find drop (Term 1 - Term 2) and borrow 1 = 10/10!",
                        "say": "For decreasing sequences, find how much drops each step and borrow ten-tenths from wholes whenever crossing down past zero."
                    },
                    {
                        "tag": "STEP (d)",
                        "type": "step",
                        "txt": "(d) Drop: 5 7/10 - 5 3/10 = -4/10 each step (5 3/10 - 4/10 borrows 1!).",
                        "say": "Sequence d drops by four-tenths every step! From five and three-tenths subtract four-tenths by borrowing one whole as ten-tenths."
                    },
                    {
                        "tag": "ANS (d)",
                        "type": "step",
                        "txt": "(d) Next 4 terms:  4 9/10,   4 5/10,   4 1/10,   3 7/10.",
                        "say": "So sequence d goes down cleanly to four and nine-tenths, four and five-tenths, four and one-tenth, and three and seven-tenths."
                    },
                    {
                        "tag": "ANS (e)",
                        "type": "step",
                        "txt": "(e) Drop -5/10 each: After 12 5/10 -> 12,   11 5/10,   11,   10 5/10.",
                        "say": "Sequence e drops by five-tenths or half a unit each step: twelve, eleven and five-tenths, eleven, and ten and five-tenths."
                    },
                    {
                        "tag": "STEP (f)",
                        "type": "step",
                        "txt": "(f) Drop: 11 5/10 - 10 4/10 = -1 1/10 each step!",
                        "say": "Sequence f drops by one whole and one-tenth every dive! From nine and three-tenths subtract one and one-tenth to reach eight and two-tenths."
                    },
                    {
                        "tag": "ANS (f)",
                        "type": "ans",
                        "txt": "(f) Next terms:  8 2/10,   7 1/10,   6,   4 9/10   (6 - 1 1/10 = 4 9/10!).",
                        "say": "Continue subtracting one and one-tenth: eight and two-tenths, seven and one-tenth, six, and borrowing from six gives four and nine-tenths!"
                    }
                ],
                "diag": {"type": "tenth_seq_def_steps_3d", "fullToSide": False}
            },
            {
                "mode": "ACTIVITY",
                "badge": "SEC 3.3 • HUNDREDTHS ★ PYQ",
                "title": "Live Strip Folding: Half of 8 9/10 Creates One-Hundredths!",
                "q": "Find half of an 8 9/10 unit strip. How many 1/100 make 1/10? (pp. 52-53).",
                "hook": "Watch our green paper strip measuring eight and nine-tenth units fold cleanly in half! Eight wholes halve to four, eight-tenths halve to four-tenths, leaving ONE lonely tenth! Watch as we slice that tenth into ten tiny one-hundredths!",
                "rows": [
                    {
                        "tag": "STEP 1",
                        "type": "step",
                        "txt": "Split 8 9/10 = 8 wholes + 8/10 + 1/10 before halving.",
                        "say": "To halve eight and nine-tenths without fractions getting messy, break nine-tenths into eight-tenths plus one leftover tenth."
                    },
                    {
                        "tag": "STEP 2",
                        "type": "step",
                        "txt": "Half of 8 = 4;   Half of 8/10 = 4/10;   Leftover = half of 1/10.",
                        "say": "Half of eight is four wholes, half of eight-tenths is four-tenths, and now we must halve one single tenth."
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Split each 1/10 into 10 equal parts -> 10 × 10 = 100 parts/unit -> 1/10 = 10/100.",
                        "say": "Divide one-tenth into ten equal pieces! Because ten tenths fill a whole, ten times ten makes one hundred pieces per unit, so each tiny piece is one-hundredth!"
                    },
                    {
                        "tag": "HALF 1/10",
                        "type": "step",
                        "txt": "Half of 1/10 = Half of 10/100 = 5/100   (five one-hundredths).",
                        "say": "Therefore, half of one-tenth equals half of ten one-hundredths, which is five one-hundredths!"
                    },
                    {
                        "tag": "COMBINE",
                        "type": "step",
                        "txt": "Total half length = 4 + 4/10 + 5/100 = 4 + 40/100 + 5/100 = 4 45/100.",
                        "say": "Put all pieces together: four wholes plus four-tenths plus five-hundredths equals four and forty-five hundredths."
                    },
                    {
                        "tag": "MATH TALK",
                        "type": "ans",
                        "txt": "10 one-hundredths = 1 tenth;  Yes, 4 4/10 5/100 = 4 45/100 units!",
                        "say": "Math Talk check: ten one-hundredths make one-tenth, and four and four-tenths five-hundredths equals four and forty-five hundredths!"
                    }
                ],
                "diag": {"type": "paper_fold_hundredth_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • P. 54 ★ PYQ",
                "title": "Hundredths Scale Boxes & Lengths of All 4 Red Wires",
                "q": "Fill 5 scale boxes (p. 54 top) and find lengths of all 4 red wires (p. 54 bottom).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "1 unit = 100/100;   1 tenth = 10/100 -> Length = wholes + tenths/10 + ticks/100.",
                        "say": "Remember on a hundredths ruler: each medium mark counts ten hundredths, and each fine tick adds one hundredth."
                    },
                    {
                        "tag": "TOP BOXES",
                        "type": "step",
                        "txt": "Top scale (0..2.4): 55/100,   155/100,   174/100,   202/100,   240/100.",
                        "say": "Read all five callout boxes on the top ruler left to right: fifty-five hundredths, one hundred fifty-five hundredths, one hundred seventy-four hundredths, two hundred two hundredths, and two hundred forty hundredths."
                    },
                    {
                        "tag": "WIRE 1",
                        "type": "step",
                        "txt": "Red Wire 1 (between 5 & 6): 5 + 3/10 + 7/100 = 5 37/100 units.",
                        "say": "Now measure all four glowing red copper wires! Wire one reaches five wholes, three-tenths, and seven-hundredths: five and thirty-seven hundredths."
                    },
                    {
                        "tag": "WIRE 2",
                        "type": "warn",
                        "txt": "Red Wire 2 (scale 14..16): 15 + 0/10 + 3/100 = 15 3/100 (zero tenths!).",
                        "say": "Watch Wire two! It passes fifteen by just three tiny hundredth ticks, ZERO tenths — so write fifteen and three-hundredths, never three-tenths!"
                    },
                    {
                        "tag": "WIRE 3",
                        "type": "step",
                        "txt": "Red Wire 3 (scale 6..8): 7 + 5/10 + 2/100 = 7 52/100 units.",
                        "say": "Wire three reaches seven wholes, five-tenths, and two hundredth ticks: seven and fifty-two hundredths."
                    },
                    {
                        "tag": "WIRE 4",
                        "type": "ans",
                        "txt": "Red Wire 4 (scale 9..11): 9 + 8/10 + 0/100 = 9 80/100 (= 9 8/10) units.",
                        "say": "Wire four ends squarely on the eighth tenth mark after nine, giving nine and eighty-hundredths or nine and eight-tenths!"
                    }
                ],
                "diag": {"type": "hundredths_scale_wires_3d", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "PRACTICE • PP. 55-56 ★ PYQ",
                "title": "Longest & Shortest Marks in All 7 Hundredth Groups (a)-(g)",
                "q": "Find longest and shortest lengths in all groups (a) to (g) (pp. 55-56).",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Convert all marks to total hundredths (wholes × 100 + tenths × 10 + ticks).",
                        "say": "Convert every fraction in a group into hundredths so no tricky zero fools you!"
                    },
                    {
                        "tag": "GRP (a)",
                        "type": "step",
                        "txt": "(a) 3/100, 3/10 (=30/100), 33/100 -> Longest: 33/100;   Shortest: 3/100.",
                        "say": "Group a: since three-tenths equals thirty-hundredths, thirty-three hundredths is longest and three-hundredths is shortest."
                    },
                    {
                        "tag": "GRP (b-c)",
                        "type": "step",
                        "txt": "(b) Max 3 1/10 (310/100), Min 1 3/10;   (c) Max 54/100, Min 4/10 (40/100).",
                        "say": "Group b: three and one-tenth beats thirty tenths equals three, while one and three-tenths is shortest. Group c: fifty-four hundredths beats forty hundredths."
                    },
                    {
                        "tag": "GRP (d)",
                        "type": "step",
                        "txt": "(d) 3 6/100 (306) < 3 6/10 (360) < 3 6/10 6/100 (366) -> Max 3 6/10 6/100, Min 3 6/100.",
                        "say": "Group d: three hundred sixty-six hundredths is longest, and three and six-hundredths is shortest."
                    },
                    {
                        "tag": "GRP (e)",
                        "type": "step",
                        "txt": "(e) 9/100 (9) < 8/10 1/100 (81) < 9/10 (90) < 1 8/100 (108) -> Max 1 8/100, Min 9/100.",
                        "say": "Group e: one and eight-hundredths wins as longest at one hundred eight hundredths, and nine-hundredths is shortest."
                    },
                    {
                        "tag": "GRP (f)",
                        "type": "warn",
                        "txt": "(f) 7 5/10 (=7 50/100) is Longest > 7 41/100 > 7 5/100 > Min 7 3/10 5/100!",
                        "say": "Careful in group f! Seven and five-tenths equals seven and fifty hundredths — clearly longest on the scale past seven and forty-one hundredths, while seven and thirty-five hundredths is shortest!"
                    },
                    {
                        "tag": "GRP (g)",
                        "type": "ans",
                        "txt": "(g) Longest: 65/10 15/100 (= 6 65/100);   Shortest: 5 7/100 (off left!).",
                        "say": "And group g: sixty-five tenths and fifteen hundredths equals six and sixty-five hundredths, which is longest, while five and seven-hundredths is shortest!"
                    }
                ],
                "diag": {"type": "compare_7_pairs_hundredths", "fullToSide": False}
            }
        ]
    },

    # =========================================================================
    # PART 3: HUNDREDTH OPERATIONS & DECIMAL PLACE VALUE (pp. 56-64, Slides 17-24)
    # =========================================================================
    {
        "part_num": 3,
        "slug": "part3",
        "part_title": "Part 3: Hundredth Operations & Place Value (pp. 56-64)",
        "section_badge": "P. 56 - SEC 3.4",
        "slides": [
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX • PP. 56-57 ★ PYQ",
                "title": "Adding Hundredths (15 3/10 4/100 + 2 6/10 8/100) & 483 + 268",
                "q": "Add 15 3/10 4/100 + 2 6/10 8/100 by all methods and compare to 483 + 268 (pp. 56-57).",
                "hook": "Watch our three-rod golden abacus! Adding hundredths works identically to adding hundreds and tens: whenever the hundredths rod fills up to ten beads, slide one carry bead left to the tenths rod!",
                "rows": [
                    {
                        "tag": "GIVEN",
                        "type": "step",
                        "txt": "First: 15 + 3/10 + 4/100;   Second: 2 + 6/10 + 8/100.",
                        "say": "Let us add fifteen and three-tenths four-hundredths plus two and six-tenths eight-hundredths."
                    },
                    {
                        "tag": "CARRY RULE",
                        "type": "formula",
                        "txt": "10/100 = 1/10 (carry +1 to tenths);   10/10 = 1 (carry +1 to wholes).",
                        "say": "Always apply our base-ten carry formula: ten hundredths regroup into one tenth, and ten tenths regroup into one whole."
                    },
                    {
                        "tag": "HUNDREDTHS",
                        "type": "step",
                        "txt": "4/100 + 8/100 = 12/100 = 1/10 + 2/100   (write 2/100, carry +1/10!).",
                        "say": "Add hundredths first: four plus eight makes twelve-hundredths — keep two-hundredths and carry one-tenth."
                    },
                    {
                        "tag": "TENTHS",
                        "type": "step",
                        "txt": "3/10 + 6/10 + 1/10 (carry) = 10/10 = 1 whole + 0/10   (carry +1 unit!).",
                        "say": "Add tenths next: three plus six plus the carried one equals ten-tenths — keep zero tenths and carry one whole unit!"
                    },
                    {
                        "tag": "WHOLES",
                        "type": "step",
                        "txt": "15 + 2 + 1 (carry) = 18 wholes -> Sum = 18 + 0/10 + 2/100 = 18 2/100.",
                        "say": "Add whole units: fifteen plus two plus the carried one makes eighteen wholes, zero tenths, two hundredths."
                    },
                    {
                        "tag": "483+268",
                        "type": "ans",
                        "txt": "Exact same carry-by-10 logic as 483 + 268 = 751!  Final Ans: 18 2/100.",
                        "say": "Notice four hundred eighty-three plus two hundred sixty-eight equals seven hundred fifty-one uses the exact same base-ten carry! Answer: eighteen and two-hundredths."
                    }
                ],
                "diag": {"type": "hundredth_add_carry_3d", "fullToSide": True}
            },
            {
                "mode": "EXAMPLE",
                "badge": "WORKED EX • PP. 57-58 ★ PYQ",
                "title": "Subtracting Hundredths & Borrow Link to 653 - 268",
                "q": "Find 25 9/10 - 6 4/10 7/100 and 15 3/10 4/100 - 2 6/10 8/100 (pp. 57-58).",
                "hook": "Welcome to the base-ten exchange vault! Whenever a column needs more hundredths or tenths than you hold on top, unlock one bigger coin from the left into ten smaller coins!",
                "rows": [
                    {
                        "tag": "Q1 GIVEN",
                        "type": "step",
                        "txt": "Q1: 25 9/10 - 6 4/10 7/100   (top has 0/100 vs 7/100 below!).",
                        "say": "Question one asks twenty-five and nine-tenths minus six and four-tenths seven-hundredths. Since top has zero hundredths, we must borrow!"
                    },
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Borrow rules:  1/10 = 10/100   and   1 whole = 10/10.",
                        "say": "State our borrow formula clearly: borrow one-tenth as ten-hundredths, and borrow one whole as ten-tenths."
                    },
                    {
                        "tag": "Q1 SOLVE",
                        "type": "step",
                        "txt": "Rewrite 25 9/10 -> 25 8/10 10/100 -> subtract = 19 4/10 3/100 (= 19 43/100).",
                        "say": "Change nine-tenths to eight-tenths and ten-hundredths; subtracting six, four-tenths, seven-hundredths gives nineteen and forty-three hundredths."
                    },
                    {
                        "tag": "Q2 BORROW",
                        "type": "step",
                        "txt": "Q2: 15 3/10 4/100 - 2 6/10 8/100 -> double borrow: 14 12/10 14/100!",
                        "say": "In question two, double-borrow turns fifteen and thirty-four hundredths into fourteen wholes, twelve tenths, and fourteen hundredths."
                    },
                    {
                        "tag": "Q2 SOLVE",
                        "type": "step",
                        "txt": "(14 - 2) + (12/10 - 6/10) + (14/100 - 8/100) = 12 6/10 6/100 (= 12 66/100).",
                        "say": "Subtract each place cleanly to get twelve wholes, six tenths, six hundredths."
                    },
                    {
                        "tag": "653-268",
                        "type": "ans",
                        "txt": "Same base-10 borrow as 653 - 268 = 385!  Ans: 19 43/100 & 12 66/100.",
                        "say": "Just like six hundred fifty-three minus two hundred sixty-eight equals three hundred eighty-five! Verified answers: nineteen and forty-three hundredths, and twelve and sixty-six hundredths."
                    }
                ],
                "diag": {"type": "hundredth_sub_borrow_3d", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • P. 58 (a-c) ★ PYQ",
                "title": "Figure It Out (p. 58): Addition Subparts (a), (b) & (c)",
                "q": "Solve (a) 3/10 + 3 4/100, (b) 9 5/10 7/100 + 2 1/10 3/100, (c) 15 6/10 4/100 + 14 3/10 6/100.",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Align wholes, tenths (/10), and hundredths (/100);  carry 10/100 -> +1/10 & 10/10 -> +1.",
                        "say": "Always align matching place values and convert ten-hundredths into one-tenth, and ten-tenths into one whole."
                    },
                    {
                        "tag": "PART (a)",
                        "type": "step",
                        "txt": "(a) 3/10 + 3 4/100 = 3 + 3/10 + 4/100 = 3 + 30/100 + 4/100 = 3 34/100.",
                        "say": "Part a: three-tenths equals thirty-hundredths, plus three and four-hundredths gives three and thirty-four hundredths."
                    },
                    {
                        "tag": "PART (b) 1",
                        "type": "step",
                        "txt": "(b) (9 + 2) + (5/10 + 1/10) + (7/100 + 3/100) = 11 + 6/10 + 10/100.",
                        "say": "Part b: add nine and two to get eleven wholes, five plus one makes six-tenths, and seven plus three makes ten-hundredths."
                    },
                    {
                        "tag": "PART (b) 2",
                        "type": "step",
                        "txt": "Since 10/100 = 1/10 -> 11 + (6/10 + 1/10) = 11 7/10 (= 11 70/100).",
                        "say": "Regroup ten-hundredths as one-tenth, giving eleven and seven-tenths!"
                    },
                    {
                        "tag": "PART (c) 1",
                        "type": "step",
                        "txt": "(c) (15 + 14) + (6/10 + 3/10) + (4/100 + 6/100) = 29 + 9/10 + 10/100.",
                        "say": "Part c: fifteen plus fourteen equals twenty-nine, six plus three makes nine-tenths, and four plus six makes ten-hundredths."
                    },
                    {
                        "tag": "PART (c) 2",
                        "type": "ans",
                        "txt": "Carry chain: 10/100 = 1/10 -> 9/10 + 1/10 = 10/10 = 1 -> 29 + 1 = 30!",
                        "say": "Watch the chain carry on the hundredth grid! Ten hundredths fills the ninth tenth into ten-tenths, completing one extra whole: twenty-nine plus one equals thirty!"
                    }
                ],
                "diag": {"type": "p58_addition_rods_3d", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "FIGURE IT OUT • P. 58 (d-f) ★ PYQ",
                "title": "Figure It Out (p. 58): Subtraction Subparts (d), (e) & (f)",
                "q": "Solve (d) 7 7/100 - 4 4/100, (e) 8 6/10 - 5 5/10 7/100, (f) 12 6/10 2/100 - 9/10 9/100.",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Align wholes, /10, /100;  borrow 1/10 -> 10/100  and  1 whole -> 10/10 when needed.",
                        "say": "Write our subtraction borrow formula: borrow ten-hundredths from one-tenth, or ten-tenths from one whole whenever a top fraction is smaller."
                    },
                    {
                        "tag": "PART (d)",
                        "type": "step",
                        "txt": "(d) 7 7/100 - 4 4/100 = (7 - 4) + (7/100 - 4/100) = 3 3/100.",
                        "say": "Part d needs no borrowing: seven minus four gives three wholes, and seven-hundredths minus four-hundredths leaves three-hundredths."
                    },
                    {
                        "tag": "PART (e) 1",
                        "type": "step",
                        "txt": "(e) Rewrite 8 6/10 by borrowing 1/10 = 10/100 -> 8 + 5/10 + 10/100.",
                        "say": "Part e: eight and six-tenths has zero hundredths, so borrow one-tenth into ten-hundredths, leaving five-tenths."
                    },
                    {
                        "tag": "PART (e) 2",
                        "type": "step",
                        "txt": "Subtract 5 5/10 7/100: (8-5) + (5/10-5/10) + (10/100-7/100) = 3 3/100!",
                        "say": "Now subtract: eight minus five is three, five-tenths cancels, and ten-hundredths minus seven-hundredths leaves three and three-hundredths!"
                    },
                    {
                        "tag": "PART (f) 1",
                        "type": "step",
                        "txt": "(f) 12 6/10 2/100 - 9/10 9/100 -> Double borrow: 11 + 15/10 + 12/100.",
                        "say": "Part f borrows twice: turn twelve, six-tenths, two-hundredths into eleven wholes, fifteen-tenths, twelve-hundredths."
                    },
                    {
                        "tag": "PART (f) 2",
                        "type": "ans",
                        "txt": "(11-0) + (15/10-9/10) + (12/100-9/100) = 11 6/10 3/100 = 11 63/100!",
                        "say": "Subtract cleanly: fifteen minus nine is six-tenths, twelve minus nine is three-hundredths — final answer eleven and sixty-three hundredths!"
                    }
                ],
                "diag": {"type": "p58_subtraction_rods_3d", "fullToSide": False}
            },
            {
                "mode": "CONCEPT",
                "badge": "SEC 3.4 • PLACE VALUE ★ PYQ",
                "title": "Decimal Place Value: Base-10 Gears vs 1/4, 1/16 & 'How Big?'",
                "q": "Why use 1/10, 1/100 instead of 1/4, 1/16? Answer How Big? (a)-(e) (pp. 58-61).",
                "hook": "Look at these glowing interlocking base-ten gears! Why didn't India adopt quarter or sixteenth fractions? Because every gear in the decimal system turns by ten — moving left multiplies by ten, moving right divides by ten!",
                "rows": [
                    {
                        "tag": "WHY 10?",
                        "type": "step",
                        "txt": "1/4 & 1/16 split by 4, breaking base-10;  1/10, 1/100, 1/1000 divide by 10!",
                        "say": "Quarters and sixteenths shrink by fours, not tens! Only tenths, hundredths, and thousandths lock cleanly onto our Indian base-ten place-value system."
                    },
                    {
                        "tag": "CHAIN RULE",
                        "type": "formula",
                        "txt": "1 place Left = ×10  |  1 place Right = ÷10   ('decem' / Sanskrit dasha = 10).",
                        "say": "Every gear step right divides by ten, every gear step left multiplies by ten — from Latin decem and Sanskrit dasha meaning ten."
                    },
                    {
                        "tag": "HOW BIG (a-c)",
                        "type": "step",
                        "txt": "(a) 1 unit = 1000 thousandths;  (b) 1 tenth = 100 thousandths;  (c) 1 hundredth = 10 thousandths.",
                        "say": "Now answer How Big on page sixty-one! Part a: one thousand thousandths make one unit. Part b: one hundred thousandths make one-tenth. Part c: ten thousandths make one-hundredth."
                    },
                    {
                        "tag": "HOW BIG (d)",
                        "type": "step",
                        "txt": "(d) How many tenths make 1 ten (10)?  2 gear steps -> 10 × 10 = 100 tenths!",
                        "say": "Part d: how many tenths make one ten? Two base-ten gear jumps from tenths to ones to tens equals one hundred tenths!"
                    },
                    {
                        "tag": "HOW BIG (e)",
                        "type": "ans",
                        "txt": "(e) How many hundredths make 1 ten (10)?  3 gear steps -> 10×10×10 = 1000 hundredths!",
                        "say": "Part e: three gear jumps from hundredths to tenths to ones to tens equals one thousand hundredths!"
                    }
                ],
                "diag": {"type": "base10_chain_place_value", "fullToSide": True}
            },
            {
                "mode": "CONCEPT",
                "badge": "DECIMAL POINT • PP. 61-62 ★ PYQ",
                "title": "Decimal Point Notation: Reading 705, 70.5, 7.05 & 0.274",
                "q": "See place-value shifts in 705, 70.5, 7.05 and how to read 0.274 aloud (pp. 61-62).",
                "hook": "Watch the glowing decimal odometer drums spin! Without a decimal dot, the digits seven-zero-five could mean seven hundred five or seventy and five-tenths. One crisp red dot pins every single digit to its true column!",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Decimal point '.' separates Whole units (left) from Fractional parts (right).",
                        "say": "State the notation rule: left of the decimal point sits whole place values; right of the point sit tenths, hundredths, and thousandths."
                    },
                    {
                        "tag": "705",
                        "type": "step",
                        "txt": "705 = (7 × 100) + (0 × 10) + (5 × 1) = 700 + 5.",
                        "say": "Without fractions, seven hundred five means seven hundreds, zero tens, and five ones."
                    },
                    {
                        "tag": "70.5",
                        "type": "step",
                        "txt": "70.5 = 7 Tens + 0 Ones + 5 Tenths = 70 + 5/10   (shifted 1 place right!).",
                        "say": "Seventy point five shifts every digit one drum right, turning five into five-tenths."
                    },
                    {
                        "tag": "7.05",
                        "type": "step",
                        "txt": "7.05 = 7 Ones + 0 Tenths + 5 Hundredths = 7 + 5/100   (0 holds tenths!).",
                        "say": "Seven point zero five puts zero as a placeholder in tenths so five means five-hundredths."
                    },
                    {
                        "tag": "0.274",
                        "type": "step",
                        "txt": "0.274 = 2/10 + 7/100 + 4/1000 = 274/1000   (\"zero point two seven four\").",
                        "say": "Zero point two seven four equals two-tenths plus seven-hundredths plus four-thousandths."
                    },
                    {
                        "tag": "READ TIP",
                        "type": "ans",
                        "txt": "Always read digits AFTER '.' one by one — never \"two hundred seventy-four\"!",
                        "say": "Exam rule: always say zero point two seven four — read decimal digits individually!"
                    }
                ],
                "diag": {"type": "decimal_point_column_shifts", "fullToSide": True}
            },
            {
                "mode": "EXERCISE",
                "badge": "TABLE • P. 63 ★ PYQ",
                "title": "Complete Full Place-Value Table Rows (a) through (h)",
                "q": "Fill decimal numbers and column values for rows (a) to (h) on page 63.",
                "rows": [
                    {
                        "tag": "FORMULA",
                        "type": "formula",
                        "txt": "Insert 0 in any empty column between digits so no place shifts accidentally!",
                        "say": "Always check every column from hundreds to thousandths — put zero in any empty middle slot!"
                    },
                    {
                        "tag": "ROWS (a-b)",
                        "type": "step",
                        "txt": "(a) 2 + 3/10 + 5/100 = 2.35;   (b) 10 + 5/10 = 10.5.",
                        "say": "Row a fills ones two, tenths three, hundredths five: two point three five. Row b fills ten and five tenths: ten point five."
                    },
                    {
                        "tag": "ROWS (c-d)",
                        "type": "step",
                        "txt": "(c) 4 + 6/100 = 4.06 (0 in tenths!);   (d) 100 + 1 + 1/100 = 101.01.",
                        "say": "Row c needs zero in tenths: four point zero six! Row d needs zero in tens and zero in tenths: one hundred one point zero one."
                    },
                    {
                        "tag": "ROWS (e-g)",
                        "type": "step",
                        "txt": "(e) 9/10 + 8/100 = 0.98;   (f) 5/100 = 0.05;   (g) 1/10 = 0.1.",
                        "say": "Rows e, f, and g have zero wholes: zero point nine eight, zero point zero five, and zero point one."
                    },
                    {
                        "tag": "ROW (h)",
                        "type": "step",
                        "txt": "(h) Three parts: 2 1/100 = 2.01;   4 1/10 = 4.1;   7 7/1000 = 7.007.",
                        "say": "Row h gives three mixed expressions: two and one-hundredth is two point zero one, four and one-tenth is four point one, and seven and seven-thousandths is seven point zero zero seven."
                    },
                    {
                        "tag": "ROW (h) SUM",
                        "type": "ans",
                        "txt": "Total sum of row (h) = 2.01 + 4.1 + 7.007 = 13.117!",
                        "say": "Adding all three row-h entries in the table gives thirteen point one one seven!"
                    }
                ],
                "diag": {"type": "place_value_table_p63", "fullToSide": False}
            },
            {
                "mode": "EXERCISE",
                "badge": "TRY THIS • PP. 63-64 ★ PYQ",
                "title": "Regroup 234 Tenths & Page 64 Fractional Sums (a)-(b)",
                "q": "Write 234 tenths as a decimal (p. 63), and find (a) 23/10 + 4/100, (b) 10 + 5/10 (p. 64).",
                "rows": [
                    {
                        "tag": "RULE",
                        "type": "formula",
                        "txt": "Bundle every 10 tenths -> 1 whole, and every 10 ones -> 1 ten!",
                        "say": "Use the bundling formula: every group of ten-tenths packs cleanly into one whole crate, and ten whole crates make one ten."
                    },
                    {
                        "tag": "234 SPLIT",
                        "type": "step",
                        "txt": "234 tenths = 234/10 = 200/10 + 30/10 + 4/10.",
                        "say": "Split two hundred thirty-four tenths by hundreds, tens, and ones: two hundred tenths plus thirty-tenths plus four-tenths."
                    },
                    {
                        "tag": "234 ANS",
                        "type": "step",
                        "txt": "= 20 + 3 + 4/10 = 23.4   (\"twenty-three point four\").",
                        "say": "Two hundred tenths equals two tens or twenty; thirty-tenths makes three ones; plus four-tenths gives twenty-three point four!"
                    },
                    {
                        "tag": "P.64 (a)",
                        "type": "step",
                        "txt": "(a) 23/10 + 4/100 = (20/10 + 3/10) + 4/100 = 2 + 3/10 + 4/100 = 2.34.",
                        "say": "On page sixty-four part a: split twenty-three tenths into two wholes plus three-tenths, add four-hundredths to get two point three four!"
                    },
                    {
                        "tag": "P.64 (b)",
                        "type": "step",
                        "txt": "(b) 10 + 5/10 = 1 Ten + 0 Ones + 5 Tenths = 10.5.",
                        "say": "Part b: ten ones makes one ten and zero ones, plus five-tenths gives ten point five."
                    },
                    {
                        "tag": "SUMMARY",
                        "type": "ans",
                        "txt": "234 tenths = 23.4   |   (a) 2.34   |   (b) 10.5!",
                        "say": "All three bundling exercises verified: twenty-three point four, two point three four, and ten point five!"
                    }
                ],
                "diag": {"type": "tenths_regroup_234_3d", "fullToSide": False}
            }
        ]
    }
]
