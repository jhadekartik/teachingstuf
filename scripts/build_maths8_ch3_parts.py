#!/usr/bin/env python3
"""
Unified full-detail builder for Class 8 Maths (Ganita Prakash) Chapter 3: A Story of Numbers
All 46 pages (Textbook pp. 48-81 + Official Answer Key pp. 1-12) across 3 Parts (~45 min total).
- Documentary-style 3D cards for history + custom animated visual diagrams on EVERY slide.
- 1 Question = 1 Dedicated Slide, verbatim PDF questions, full exam-ready step-by-step answers.
- Pure #000000 black board; ZERO green/yellow boxes; horizontal centered watermark.
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths8_ch3_engine import make_story_js

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"


def probe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


PARTS = {
    1: {
        "title": "CURIOSITY, EARLY COUNTING & ROMAN NUMERALS",
        "dir": ROOT / "videos" / "maths8_ch3_part1_16x9",
        "slides": [
            {
                "mode": "CONCEPT", "badge": "P. 48",
                "title": "3.1 Reema's Curiosity: A 4000-Year-Old Mystery",
                "sub": "A slip of paper with strange symbols sparks a journey across civilisations and millennia.",
                "diag": "doc_3d_cards", "diag_title": "Documentary Archive: Mesopotamia (~2000 BCE)",
                "diag_data": {
                    "cards": [
                        {"era": "~2000 BCE", "title": "Mesopotamian Civilisation", "detail": "Flourished in Western Asia (modern-day Iraq and neighbouring regions).", "col": "#fbbf24"},
                        {"era": "CURIOSITY", "title": "Cuneiform Number Symbols", "detail": "Wedge-shaped marks pressed into clay represented 1 through 9 and beyond.", "col": "#38bdf8"},
                        {"era": "BIG QUESTIONS", "title": "Reema's 4 Questions", "detail": "Since when did humans count? What did they count? How did modern digits arise?", "col": "#4ade80"},
                    ],
                    "footer": "Every number symbol we write today carries 4000+ years of human history!"
                },
                "rows": [
                    {"tag": "THE DISCOVERY", "col": "#fbbf24", "text": "Reema finds an old slip of paper covered in strange wedge-like marks and asks her father.", "speak": "Welcome to Class 8 Maths Chapter 3, A Story of Numbers! In Section 3.1, Reema finds a mysterious slip of paper inside an old book, covered with strange symbols."},
                    {"tag": "MESOPOTAMIA", "col": "#38bdf8", "text": "Her father explains: ~4000 years ago, Mesopotamia (present-day Iraq region) wrote numbers this way.", "speak": "Her father smiles and explains that around four thousand years ago, in Mesopotamia — present-day Iraq and neighbouring regions — people wrote their numbers using these exact wedge symbols."},
                    {"tag": "4 QUESTIONS", "col": "#f8fafc", "text": "1) Since when have humans counted? 2) What were they counting? 3) How would they write 20, 50, 100? 4) When did modern numbers start?", "speak": "Reema's curiosity ignites four big questions: Since when have humans been counting? What was their need for counting? How would Mesopotamians write 20, 50, or 100? And when did modern numbers begin?"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 49",
                "title": "Stone Age Counting & Ancient Indian Origins",
                "sub": "From tracking food, livestock, and moon cycles to the Yajurveda Samhita and Bakhshali manuscript.",
                "diag": "doc_3d_cards", "diag_title": "Timeline: Stone Age to 499 CE",
                "diag_data": {
                    "cards": [
                        {"era": "STONE AGE", "title": "Why Humans Counted", "detail": "Food quantity, livestock herds, trade goods, ritual offerings, and lunar cycles.", "col": "#38bdf8"},
                        {"era": "VEDIC ERA", "title": "Yajurveda Samhita", "detail": "Oral powers of 10: eka (1), dasha (10), shata (10²), sahasra (10³), ayuta (10⁴)... up to 10¹².", "col": "#fbbf24"},
                        {"era": "~3rd–5th c. CE", "title": "Bakhshali & Aryabhata", "detail": "Bakhshali manuscript shows 0 as a dot; Aryabhata (499 CE) computed with 10 Indian symbols.", "col": "#4ade80"},
                    ],
                    "footer": "Both oral powers of 10 and written digits 0–9 originated in India!"
                },
                "rows": [
                    {"tag": "STONE AGE", "col": "#f8fafc", "text": "Early humans counted food, livestock, trade items, ritual offerings, and days to predict new/full moons and seasons.", "speak": "Let us travel back in time! Even in the Stone Age, humans needed to count food supplies, livestock, trade goods, ritual offerings, and passing days to predict new moons, full moons, and seasons."},
                    {"tag": "ORAL ORIGINS", "col": "#38bdf8", "text": "Yajurveda Samhita named powers of 10: eka (1), dasha (10), shata (100), sahasra (1000), āyuta (10,000) up to 10¹².", "speak": "The structure of our modern oral numbers began thousands of years ago in India. Ancient texts like the Yajurveda Samhita named powers of 10: eka, dasha, shata, sahasra, ayuta, all the way up to 10 power 12 and beyond."},
                    {"tag": "WRITTEN 0–9", "col": "#4ade80", "text": "Bakhshali manuscript (c. 3rd c. CE) shows 10 digits with 0 as a dot; Aryabhata (499 CE) mastered scientific computations with them.", "speak": "Written digits 0 through 9 also developed in India around 2000 years ago. The Bakhshali manuscript around the 3rd century CE shows zero written as a dot, and Aryabhata in 499 CE did full scientific computations using these 10 symbols."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 49–50",
                "title": "Global Journey: India → Arab World → Europe → World",
                "sub": "How Hindu numerals travelled through Al-Khwārizmī, Al-Kindi, and Fibonacci to become universal.",
                "diag": "doc_3d_cards", "diag_title": "Transmission Across Continents",
                "diag_data": {
                    "cards": [
                        {"era": "~800–830 CE", "title": "Baghdad & Arab World", "detail": "Al-Khwārizmī ('algorithm', c.825) & Al-Kindi (c.830) wrote books on Hindu Numerals.", "col": "#38bdf8"},
                        {"era": "~1100–1200 CE", "title": "Europe & Africa", "detail": "Fibonacci (c.1200) championed Indian numerals over deeply ingrained Roman numerals.", "col": "#fbbf24"},
                        {"era": "17th CENTURY", "title": "Laplace & Modern Science", "detail": "Adopted globally; Laplace praised the 10-symbol place-value system as a top invention.", "col": "#4ade80"},
                    ],
                    "footer": "Called 'Hindu numerals' by Arabs; 'Arabic numerals' by Europeans — properly Hindu/Indian numerals!"
                },
                "rows": [
                    {"tag": "ARAB WORLD", "col": "#38bdf8", "text": "By 800 CE, Indian numerals reached the Arab world. Al-Khwārizmī (c.825) and Al-Kindi (c.830) popularised 'Hindu numerals'.", "speak": "Around 800 CE, the Indian number system reached the Arab world. Persian mathematician Al-Khwarizmi — from whose name the word 'algorithm' comes — and philosopher Al-Kindi wrote famous books on Calculation with Hindu Numerals."},
                    {"tag": "EUROPE", "col": "#fbbf24", "text": "Reached Europe/Africa by 1100 CE. Fibonacci (c.1200) advocated them, and by the 17th c. Renaissance they replaced Roman numerals.", "speak": "By 1100 CE they reached Europe and Africa. Around 1200, Italian mathematician Fibonacci urged Europe to adopt them, and by the 17th century Renaissance, scientific progress made Indian numerals indispensable."},
                    {"tag": "TERMINOLOGY", "col": "#4ade80", "text": "Europeans called them 'Arabic numerals' because they learned them from Arabs. Today they are rightly called Hindu / Indian numerals.", "speak": "Pierre-Simon Laplace praised this 10-symbol invention for placing arithmetic foremost among useful inventions. Note that 'Hindu' here refers to geography and people of India, not a religion."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 50",
                "title": "Evolution of the Shapes of Digits (0 to 9)",
                "sub": "Trace how Brahmi strokes transformed over 2000 years into the modern printed digits we use.",
                "diag": "digit_evolution_3d", "diag_title": "3D Evolutionary Chain of Digits 0–9",
                "diag_data": {},
                "rows": [
                    {"tag": "BRAHMI", "col": "#38bdf8", "text": "Early Brahmi numerals used simple horizontal bars for 1, 2, 3 and distinct strokes for 4 to 9.", "speak": "Look at the evolution chart on page 50! It begins with ancient Brahmi numerals, which used simple strokes and curves."},
                    {"tag": "GWALIOR & NAGARI", "col": "#a855f7", "text": "Evolved into Hindu (Gwalior) inscriptions with the dot/circle for 0, and Sanskrit-Devanagari.", "speak": "From Brahmi, the shapes evolved into Hindu Gwalior numerals — featuring the dot or circle for zero — and Sanskrit-Devanagari."},
                    {"tag": "ARABIC & APICES", "col": "#fbbf24", "text": "Split into West Arabic (Gubar) and East Arabic, then 11th-century European Apices.", "speak": "As they travelled west, they branched into West Arabic Gubar and East Arabic forms, and then 11th-century Apices in Europe."},
                    {"tag": "MODERN PRINT", "col": "#4ade80", "text": "By the 15th and 16th centuries (Dürer), digits 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 settled into modern shapes.", "speak": "By the 15th and 16th centuries, including Albrecht Durer's designs, the ten digits took their familiar modern forms."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 51–52",
                "title": "The Mechanism of Counting: Method 1 (Sticks & One-to-One Mapping)",
                "sub": "How can a Stone Age herder count cows without number names or written digits?",
                "diag": "one_to_one_map", "diag_title": "One-to-One Mapping: Cows ↔ Sticks",
                "diag_data": {
                    "pairs": [["Cow 1", "Stick | (1)"], ["Cow 2", "Stick | (2)"], ["Cow 3", "Stick | (3)"], ["Cow 4", "Stick | (4)"], ["Cow 5", "Stick | (5)"]],
                    "footer": "No two cows share the same stick → exact count!"
                },
                "rows": [
                    {"tag": "3 HERD QUESTIONS", "col": "#fbbf24", "text": "Q1: Have all cows returned? Q2: Do we have fewer cows than our neighbour? Q3: How many more to match?", "speak": "Before studying ancient systems, let us discover how counting works! Imagine a Stone Age herd of cows. We ask three questions: Have all cows returned? Do we have fewer than our neighbour? And how many more would make them equal?"},
                    {"tag": "METHOD 1 (STICKS)", "col": "#38bdf8", "text": "Keep one stick for every cow. Matching each cow to a unique stick is called a one-to-one mapping.", "speak": "In Method 1, we keep one stick for every cow in the herd. Associating each cow with its own distinct stick is called a one-to-one mapping."},
                    {"tag": "MATH TALK (Q2 & Q3)", "col": "#4ade80", "text": "To answer Q2 & Q3: pair our sticks one-by-one with neighbour's sticks. Leftover neighbour sticks show fewer cows and exact deficit!", "speak": "How do we answer Q2 and Q3 with sticks? Pair our sticks one-to-one with our neighbour's sticks! If our sticks run out first, we have fewer cows, and the leftover sticks tell us exactly how many more cows we need!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 52–53",
                "title": "Method 2 (Sounds/Letters) & Method 3 (Roman Symbols)",
                "sub": "From verbal sequences (a to z) to written sequences (I to XX) — defining a Number System.",
                "diag": "one_to_one_map", "diag_title": "Standard Sequences: Letters & Symbols",
                "diag_data": {
                    "pairs": [["1st object", "a  /  I"], ["2nd object", "b  /  II"], ["3rd object", "c  /  III"], ["4th object", "d  /  IV"], ["26th object", "z  /  XXVI"]],
                    "footer": "Number System = Fixed Standard Sequence; Numerals = Written Symbols"
                },
                "rows": [
                    {"tag": "METHOD 2 (SOUNDS)", "col": "#38bdf8", "text": "Map objects 1-to-1 with English letters a, b, c, ..., z (up to 26). Limitation: cannot count > 26 objects!", "speak": "In Method 2, we use a standard sequence of sounds like letters 'a' through 'z'. It is easy to say aloud, but stops at 26! In your own language, you are limited to the number of letters in its alphabet."},
                    {"tag": "METHOD 3 (SYMBOLS)", "col": "#fbbf24", "text": "Table 1 uses I, II, III, IV, V, ..., XX (Roman system). We can extend it using larger symbols like L (50), C (100).", "speak": "In Method 3, we use written symbols I, II, III, IV, V up to XX — the Roman number system. We can extend it for bigger numbers by adding new symbols."},
                    {"tag": "DEFINITIONS", "col": "#4ade80", "text": "A fixed standard sequence (objects, names, or symbols) is a number system. Its written symbols are called numerals.", "speak": "This gives us two key definitions: a fixed standard sequence used for counting is called a number system, and the written symbols in it are called numerals. The challenge is building an unending yet easy system!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 54 FIO Q1",
                "title": "Figure it Out (p. 54) — Q1: Arithmetic with Sticks",
                "sub": "1. Suppose you are using the number system that uses sticks to represent numbers, as in Method 1. Without using either the number names or the numerals of the Hindu number system, give a method for adding, subtracting, multiplying and dividing two numbers or two collections of sticks.",
                "diag": "one_to_one_map", "diag_title": "Operations Without Hindu Numerals",
                "diag_data": {
                    "pairs": [["Addition (+)", "Combine both piles together"], ["Subtraction (−)", "Remove 1-to-1 pairs; count left"], ["Multiplication (×)", "Repeat Pile A for each stick in B"], ["Division (÷)", "Make equal groups of size B"]],
                    "footer": "Pure physical 1-to-1 operations using only sticks!"
                },
                "rows": [
                    {"tag": "ADDITION (+)", "col": "#38bdf8", "text": "Put both collections of sticks together into a single pile. The combined collection is the sum.", "speak": "Let us solve Figure it Out page 54, Question 1, step by step for full exam marks! First, Addition: put both collections of sticks together into one pile; the combined pile represents the sum."},
                    {"tag": "SUBTRACTION (−)", "col": "#f8fafc", "text": "From the larger collection, remove one stick for each stick in the smaller collection. The remaining sticks give the difference.", "speak": "Second, Subtraction: pair and take out one stick from the larger collection for every stick in the smaller collection. The remaining sticks represent the difference."},
                    {"tag": "MULTIPLICATION (×)", "col": "#fde047", "text": "For each stick in the second collection, place a copy of the first collection of sticks, then combine all copies.", "speak": "Third, Multiplication: for every single stick in the second collection, lay down an equal group matching the first collection, then combine all those groups."},
                    {"tag": "DIVISION (÷)", "col": "#4ade80", "text": "Repeatedly remove groups equal in size to the second collection until fewer remain. Count one stick per group formed (quotient) and ungrouped sticks (remainder).", "speak": "Fourth, Division: repeatedly form groups matching the second collection from the first collection. Keep one tally stick for each full group formed — that is the quotient — and any ungrouped sticks form the remainder."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 54 FIO Q2",
                "title": "Figure it Out (p. 54) — Q2: Extending Letter System Beyond 26",
                "sub": "2. One way of extending the number system in Method 2 is by using strings with more than one letter—for example, we could use ‘aa’ for 27. How can you extend this system to represent all the numbers? There are many ways of doing it!",
                "diag": "doc_3d_cards", "diag_title": "Two Ways to Extend a–z Indefinitely",
                "diag_data": {
                    "cards": [
                        {"era": "WAY 1 (REPEAT)", "title": "Single-Letter Runs", "detail": "1–26: a..z | 27–52: aa, bb..zz | 53–78: aaa, bbb..zzz", "col": "#38bdf8"},
                        {"era": "WAY 2 (LEXICAL)", "title": "Two-Letter Combinations", "detail": "27: aa, 28: ab..52: az | 53: ba..zz (676), then aaa...", "col": "#4ade80"},
                    ],
                    "footer": "Any fixed, unambiguous ordering of letter strings creates an unending sequence!"
                },
                "rows": [
                    {"tag": "LIMITATION", "col": "#f8fafc", "text": "Total single letters in English alphabet = 26 (a to z). To represent all numbers, we use multi-letter strings.", "speak": "Question 2 asks how to extend the alphabet system beyond 26 using strings of letters."},
                    {"tag": "METHOD A (REPEATS)", "col": "#38bdf8", "text": "1–26: a, b, ..., z; 27–52: aa, bb, cc, ..., zz; 53–78: aaa, bbb, ..., zzz, and continue adding one letter per block of 26.", "speak": "One clean way, shown in the NCERT answer key, is repeating each letter: aa for 27, bb for 28, up to zz for 52, then aaa for 53, and so on."},
                    {"tag": "METHOD B (PAIRS)", "col": "#4ade80", "text": "Or lexicographic order: aa (27), ab (28), ..., az (52), ba (53), ..., zz (702), then 3-letter strings aaa, aab, ...", "speak": "Another efficient way is spreadsheet-style combinations: aa, ab, ac up to az, then ba to zz, followed by 3-letter strings aaa, aab, continuing forever!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 54 FIO Q3",
                "title": "Figure it Out (p. 54) — Q3: Try Making Your Own Number System",
                "sub": "3. Try making your own number system.",
                "diag": "doc_3d_cards", "diag_title": "Sample Custom System (Dot-Line-Box)",
                "diag_data": {
                    "cards": [
                        {"era": "SYMBOLS", "title": "3 Basic Symbols", "detail": "• = 1   |   — = 5   |   □ = 25 (group of five 5s)", "col": "#fbbf24"},
                        {"era": "EXAMPLES", "title": "Building Numbers", "detail": "3 = ••• | 7 = —•• | 12 = ——•• | 26 = □•", "col": "#4ade80"},
                    ],
                    "footer": "Fixed order + grouping makes any custom system practical!"
                },
                "rows": [
                    {"tag": "DESIGN RULE", "col": "#38bdf8", "text": "Choose a small set of distinct symbols with a fixed order and a grouping rule so large numbers stay compact.", "speak": "Question 3 invites us to design our own number system! To make it practical, we pick simple symbols and a grouping rule."},
                    {"tag": "OUR SYSTEM", "col": "#f8fafc", "text": "Let • = 1, — = 5 (replaces 5 dots), and □ = 25 (replaces 5 bars). Write largest symbols first from left to right.", "speak": "For example, let a dot equal 1, a bar equal 5, and a square equal 25. Always write larger symbols on the left."},
                    {"tag": "EXAMPLES", "col": "#4ade80", "text": "4 = ••••; 8 = —•••; 16 = ———•; 31 = □—• (25 + 5 + 1).", "speak": "Then 4 is four dots, 8 is one bar and three dots, and 31 is one square, one bar, and one dot!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 54–55",
                "title": "3.2 Early Number Systems: Body Parts & Tally Marks on Bones",
                "sub": "Papua New Guinea's 27-part body sequence, the Ishango bone, and the 44,000-year-old Lebombo bone.",
                "diag": "doc_3d_cards", "diag_title": "Archaeological Artefacts & Body Counting",
                "diag_data": {
                    "cards": [
                        {"era": "PAPUA NEW GUINEA", "title": "Body-Part Sequence (1–27)", "detail": "Right fingers (1–5) → wrist/arm/shoulder (6–9) → head/face (10–16) → left arm/hand (17–27).", "col": "#38bdf8"},
                        {"era": "20k–35k YRS AGO", "title": "Ishango Bone (DR Congo)", "detail": "Notches arranged in columns, possibly tracking lunar/calendrical patterns.", "col": "#fbbf24"},
                        {"era": "~44,000 YRS AGO", "title": "Lebombo Bone (South Africa)", "detail": "29 notches — one of the oldest mathematical artefacts (tally stick / lunar calendar).", "col": "#4ade80"},
                    ],
                    "footer": "Tally marks = physical notches replacing movable sticks!"
                },
                "rows": [
                    {"tag": "BODY PARTS", "col": "#38bdf8", "text": "A group in Papua New Guinea counts 1–27 in fixed order: right hand (1–5), arm (6–9), face/head (10–16), left arm/hand (17–27).", "speak": "In Section 3.2, we explore early number systems. In Papua New Guinea, people use 27 body parts in a strict order — from right little finger (1) up to the top of the head (14) and down to the left little finger (27)."},
                    {"tag": "TALLY MARKS", "col": "#f8fafc", "text": "Notches cut on bones or cave walls are tally marks — one mark per object counted.", "speak": "Another ancient method is tally marks: cutting notches on bones or cave walls, one notch per object."},
                    {"tag": "BONE ARTEFACTS", "col": "#4ade80", "text": "Ishango bone (DR Congo, 20,000–35,000 yrs) has grouped columns; Lebombo bone (South Africa, ~44,000 yrs) has 29 notches!", "speak": "Archaeologists found the Ishango bone in Congo, 20,000 to 35,000 years old, and the Lebombo bone in South Africa, around 44,000 years old with 29 notches — likely a lunar calendar!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 56–57",
                "title": "Counting in Twos: Gumulgal, Bakairi & Bushmen",
                "sub": "Three distant continents independently share the exact same idea of pairing by 2s!",
                "diag": "gumulgal_map_3d", "diag_title": "Counting in 2s Across 3 Continents",
                "diag_data": {},
                "rows": [
                    {"tag": "GUMULGAL", "col": "#fbbf24", "text": "Australia: 1 = urapon, 2 = ukasar, 3 = ukasar-urapon (2+1), 4 = ukasar-ukasar (2+2), 5 = 2+2+1, 6 = 2+2+2, >6 = ras.", "speak": "In Australia, the Gumulgal people counted in twos: 1 is urapon, 2 is ukasar, 3 is ukasar-urapon (2 plus 1), 4 is ukasar-ukasar, up to 6, and anything above 6 is called ras."},
                    {"tag": "GLOBAL PARALLEL", "col": "#38bdf8", "text": "Bakairi (South America) and Bushmen (South Africa) also count in 2s with no known contact — suggesting common ancestors!", "speak": "Remarkably, the Bakairi in South America and Bushmen in South Africa used the exact same 2-based structure without any contact — suggesting they may share common ancestors!"},
                    {"tag": "KEY IDEA", "col": "#4ade80", "text": "Counting in groups of a fixed size (2, 5, 10, or 20) and naming the group makes representation far more efficient than 1-by-1 tallies.", "speak": "This reveals a major breakthrough: counting in groups of a fixed size — like 2, 5, 10, or 20 — is much faster than one-by-one tally marks."},
                ],
            },
            {
                "mode": "ACTIVITY", "badge": "P. 57–58",
                "title": "Subitizing Activity & Limit of a Single Group Size",
                "sub": "Up to what group size can humans recognise a collection at a single glance? And what happens at 1345?",
                "diag": "subitize_grid", "diag_title": "Human Perception Limit (Subitizing)",
                "diag_data": {},
                "rows": [
                    {"tag": "ACTIVITY (P. 57)", "col": "#38bdf8", "text": "2 hens, 3 dolls, 4 apples are seen instantly! 5+ objects (pyramids, sticks, grapes, stairs) force us to count.", "speak": "Try the activity on page 57! We instantly recognise 2 hens, 3 dolls, or 4 apples at a single glance, but 5 or more objects force us to count. This human limit prompted grouping every 5 marks!"},
                    {"tag": "QUESTION (P. 58)", "col": "#fbbf24", "text": "Difficulty with only 1 group size: to write 1345 by counting only in 5s, we would need 1345 ÷ 5 = 269 five-symbols!", "speak": "Now consider page 58: what if a system counts only by 5s? To write 1345, you would have to write the symbol for 5 two hundred sixty-nine times! That is still super cumbersome."},
                    {"tag": "CONCLUSION", "col": "#4ade80", "text": "We need a sequence of larger group sizes (landmark numbers), not just one group size!", "speak": "Therefore, counting by a single group size is not enough for large numbers — we need multiple landmark group sizes!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 58–59",
                "title": "IV. The Roman Numerals & Landmark Numbers",
                "sub": "Using landmark numbers I (1), V (5), X (10), L (50), C (100), D (500), M (1000) to write numbers compactly.",
                "diag": "roman_table_3d", "diag_title": "Roman Landmark Numbers & Examples",
                "diag_data": {
                    "items": [
                        ["27 = 10 + 10 + 5 + 1 + 1", "XXVII", "#38bdf8"],
                        ["40 = 50 − 10 (subtractive)", "XL  (or XXXX)", "#fbbf24"],
                        ["2367 = 2000 + 300 + 50 + 10 + 7", "MMCCCLXVII", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "LANDMARK SYMBOLS", "col": "#fbbf24", "text": "I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000. Group from largest landmark down.", "speak": "The Roman system solves the single-group problem by introducing landmark numbers: I for 1, V for 5, X for 10, L for 50, C for 100, D for 500, and M for 1000."},
                    {"tag": "EXAMPLE 27 & 40", "col": "#38bdf8", "text": "27 = 10 + 10 + 5 + 1 + 1 = XXVII. 40 is written XL (10 less than 50), just as 4 is IV (1 less than 5).", "speak": "For example, 27 is 10 plus 10 plus 5 plus 1 plus 1, which is XXVII. And 40 is XL, meaning 10 less than 50."},
                    {"tag": "EXAMPLE 2367", "col": "#4ade80", "text": "2367 = 1000+1000 + 100+100+100 + 50 + 10 + 5 + 1 + 1 = MMCCCLXVII (note textbook p.59 omits V in print).", "speak": "For 2367, we take two 1000s (MM), three 100s (CCC), one 50 (L), one 10 (X), and 7 (VII), giving MMCCCLXVII."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 59 FIO Q1(i)",
                "title": "Figure it Out (p. 59) — Q1(i): Represent 1222 in Roman System",
                "sub": "1. Represent the following numbers in the Roman system: (i) 1222",
                "diag": "roman_table_3d", "diag_title": "Roman Conversion: 1222",
                "diag_data": {
                    "items": [
                        ["1000 → M", "200 = 100 + 100 → CC", "#38bdf8"],
                        ["20 = 10 + 10 → XX", "2 = 1 + 1 → II", "#fbbf24"],
                        ["Combined Result", "1222 = MCCXXII", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "Number to represent in Roman numerals = 1222.", "speak": "Let us solve Figure it Out page 59, Question 1 part (i): represent 1222 in the Roman system."},
                    {"tag": "GROUP LANDMARKS", "col": "#38bdf8", "text": "Break into landmark numbers from largest to smallest: 1222 = 1000 + 100 + 100 + 10 + 10 + 1 + 1.", "speak": "Start from the largest landmark number 1000: 1222 equals 1000 plus 100 plus 100 plus 10 plus 10 plus 1 plus 1."},
                    {"tag": "SUBSTITUTE", "col": "#fde047", "text": "1000 = M, 100 + 100 = CC, 10 + 10 = XX, 1 + 1 = II.", "speak": "Replace each group with its Roman symbol: M for 1000, CC for 200, XX for 20, and II for 2."},
                    {"tag": "FINAL ANSWER", "col": "#4ade80", "text": "1222 in Roman numerals = MCCXXII.", "speak": "Therefore, 1222 in Roman numerals is MCCXXII."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 59 FIO Q1(ii)",
                "title": "Figure it Out (p. 59) — Q1(ii): Represent 2999 in Roman System",
                "sub": "1. Represent the following numbers in the Roman system: (ii) 2999",
                "diag": "roman_table_3d", "diag_title": "Roman Conversion: 2999",
                "diag_data": {
                    "items": [
                        ["2000 = 1000 + 1000", "MM", "#38bdf8"],
                        ["900 = 1000 − 100 → CM", "90 = 100 − 10 → XC | 9 → IX", "#fbbf24"],
                        ["Combined Result", "2999 = MMCMXCIX", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "GIVEN", "col": "#f8fafc", "text": "Number to represent in Roman numerals = 2999.", "speak": "Now Question 1 part (ii): represent 2999 in the Roman system."},
                    {"tag": "EXPAND", "col": "#38bdf8", "text": "2999 = 2000 + 900 + 90 + 9.", "speak": "Break 2999 by place value: 2000 plus 900 plus 90 plus 9."},
                    {"tag": "SUBTRACTIVE", "col": "#fde047", "text": "2000 = MM; 900 = 1000 − 100 = CM; 90 = 100 − 10 = XC; 9 = 10 − 1 = IX.", "speak": "Using subtractive notation: 2000 is MM, 900 is CM (100 less than 1000), 90 is XC (10 less than 100), and 9 is IX."},
                    {"tag": "FINAL ANSWER", "col": "#4ade80", "text": "2999 in Roman numerals = MMCMXCIX.", "speak": "Combining them gives MMCMXCIX."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 59 FIO Q1(iii–iv)",
                "title": "Figure it Out (p. 59) — Q1(iii) 302 & Q1(iv) 715",
                "sub": "1. Represent the following numbers in the Roman system: (iii) 302   (iv) 715",
                "diag": "roman_table_3d", "diag_title": "Roman Conversions: 302 & 715",
                "diag_data": {
                    "items": [
                        ["302 = 100 + 100 + 100 + 1 + 1", "CCCII", "#38bdf8"],
                        ["715 = 500 + 100 + 100 + 10 + 5", "DCCXV", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "PART (iii): 302", "col": "#38bdf8", "text": "302 = 100 + 100 + 100 + 1 + 1 = CCC + II = CCCII.", "speak": "For part (iii), 302 equals 100 plus 100 plus 100 plus 1 plus 1, which is CCCII."},
                    {"tag": "PART (iv): 715", "col": "#fde047", "text": "715 = 500 + 100 + 100 + 10 + 5 = D + CC + X + V.", "speak": "For part (iv), 715 equals 500 plus 100 plus 100 plus 10 plus 5."},
                    {"tag": "FINAL ANSWERS", "col": "#4ade80", "text": "(iii) 302 = CCCII   |   (iv) 715 = DCCXV.", "speak": "Replacing with Roman symbols gives D, CC, X, V — so 715 is DCCXV."},
                ],
            },
            {
                "mode": "EXAMPLE", "badge": "P. 59–60",
                "title": "Roman Addition: CCXXXII + CCCCXIII & LXXXVII + LXXVIII",
                "sub": "Add Roman numerals without converting to Hindu numerals by regrouping landmark symbols.",
                "diag": "roman_table_3d", "diag_title": "Regrouping Roman Landmarks",
                "diag_data": {
                    "items": [
                        ["(a) Total: 6 C, 4 X, 5 I", "5 C → D; 5 I → V; 4 X → XL ⇒ DCXLV", "#38bdf8"],
                        ["(b) Total: 2 L, 5 X, 1 V, 5 I", "2 L → C; 5 X → L; 5 I → V ⇒ CLXV", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "EXAMPLE (a)", "col": "#38bdf8", "text": "CCXXXII + CCCCXIII: collect 6 Cs, 4 Xs, 5 Is. Regroup 5 Cs = D, 5 Is = V, 4 Xs = XL → DCXLV.", "speak": "On page 59, let us add CCXXXII and CCCCXIII without converting! Combining symbols gives 6 Cs, 4 Xs, and 5 Is. Five Cs make D, five Is make V, and 4 Xs are XL — giving DCXLV!"},
                    {"tag": "DO IT YOURSELF (b)", "col": "#fde047", "text": "LXXXVII + LXXVIII: collect 2 Ls, 5 Xs, 1 V (Wait: LXXXVII has 1 V, LXXVIII has 1 V → 2 Vs!), 5 Is.", "speak": "Now let us solve part (b) on page 60: LXXXVII plus LXXVIII. Count each symbol carefully: two Ls, five Xs, two Vs, and five Is!"},
                    {"tag": "REGROUP (b)", "col": "#4ade80", "text": "5 Is = V (so 3 Vs → 1 V + X); 2 Ls = C; 5 Xs + 1 X = 6 Xs = LX. Result: C + L + X + V = CLXV!", "speak": "Five Is make one V, giving three Vs; two Vs make one X with one V left. Two Ls make C, and six Xs make LX. So the sum is CLXV (which is 87 plus 78 = 165)!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 60 TRY THIS",
                "title": "Try This (p. 60): Multiplying Roman Landmark Numbers",
                "sub": "Try to find the product of the following pairs of landmark numbers without converting: V × L, L × D, V × D, VII × IX.",
                "diag": "roman_table_3d", "diag_title": "Why Roman Multiplication is Hard",
                "diag_data": {
                    "items": [
                        ["V × L = 5 fifties", "50+50+50+50+50 = CC + L = CCL", "#38bdf8"],
                        ["V × D = 5 five-hundreds", "2 D = M; 4 D = MM ⇒ MMD", "#fbbf24"],
                        ["L × D = 50 five-hundreds", "25 × M = MMM...M (25 times!)", "#fb7185"],
                        ["VII × IX = 7 nines", "LXIII (63)", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "V × L", "col": "#38bdf8", "text": "V × L means L added V (5) times: L+L+L+L+L. Two Ls = C, so 4 Ls = CC, plus L = CCL.", "speak": "On page 60 Try This, let us multiply Roman numerals without converting! V times L means five Ls added together. Two Ls make C, so four Ls make CC, leaving CCL."},
                    {"tag": "V × D", "col": "#f8fafc", "text": "V × D means D added 5 times: D+D+D+D+D. Since 2 Ds = M, 4 Ds = MM, leaving MMD.", "speak": "V times D is five Ds. Since two Ds make M, four Ds make MM, giving MMD."},
                    {"tag": "L × D", "col": "#fde047", "text": "L × D means D added 50 times = 25 pairs of (D+D) = 25 Ms = MMM...M (25 times)!", "speak": "L times D is fifty Ds, which is 25 pairs of D, or 25 Ms in a row! You can see why Roman multiplication is exhausting without a base."},
                    {"tag": "VII × IX", "col": "#4ade80", "text": "IX added VII (7) times = LXIII (63). Romans used a special abacus for such calculations.", "speak": "Finally, VII times IX gives LXIII. Because of this difficulty, Romans relied on trained abacus experts for arithmetic."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 60 FIO Q1",
                "title": "Figure it Out (p. 60) — Q1: Pacific Island Number Sequences",
                "sub": "1. A group of indigenous people in a Pacific island use different sequences of number names to count different objects. Why do you think they do this?",
                "diag": "doc_3d_cards", "diag_title": "Object-Specific Counting in Pacific Cultures",
                "diag_data": {
                    "cards": [
                        {"era": "CONCRETE COUNTING", "title": "No Abstract 'Number' Yet", "detail": "Numbers were tied directly to the item being counted (coconuts, canoes, fish).", "col": "#38bdf8"},
                        {"era": "NATURAL GROUPING", "title": "Item-Specific Group Sizes", "detail": "Fish might be bundled in pairs/fours; coconuts in tens — each needing its own words.", "col": "#4ade80"},
                    ],
                    "footer": "Abstract numbers (same '5' for 5 cows or 5 days) came later!"
                },
                "rows": [
                    {"tag": "CONCRETE LINK", "col": "#38bdf8", "text": "Early cultures did not treat 'number' as an abstract idea separate from the objects being counted.", "speak": "Let us answer Figure it Out page 60, Question 1. Why did a Pacific island group use different number-name sequences for different objects? First, they viewed numbers as tied to specific objects rather than abstract quantities."},
                    {"tag": "PRACTICAL GROUPING", "col": "#fde047", "text": "Different items are naturally bundled differently (e.g., coconuts in pairs/tens, canoes singly, fish in strings).", "speak": "Second, different objects are grouped differently in daily life — such as fish in bundles, coconuts in piles, or canoes individually — so distinct counting sequences matched how they traded and shared each item."},
                    {"tag": "HISTORICAL INSIGHT", "col": "#4ade80", "text": "Using one universal sequence for all objects was a later, major abstraction in mathematics.", "speak": "Realising that the same word 'five' works for five fish, five trees, and five days was a huge abstract leap!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 60-61 FIO Q2",
                "title": "Figure it Out (p. 60–61) — Q2: Extended Gumulgal Arithmetic",
                "sub": "2. Consider the extension of the Gumulgal number system beyond 6 in the same way of counting by 2s. Evaluate (i)–(iv) without Hindu numerals.",
                "diag": "gumulgal_map_3d", "diag_title": "Gumulgal Arithmetic Rules (uk=2, ur=1)",
                "diag_data": {
                    "tribes": [
                        ["(i) 9 + 7 = 16", "4 uk + 1 ur + 3 uk + 1 ur = 8 uk (16)", "#38bdf8"],
                        ["(ii) 9 − 6 = 3", "Cancel 3 uk → 1 uk + 1 ur = ukasar-urapon", "#fbbf24"],
                        ["(iii) 9 × 4 = 36 | (iv) 16 ÷ 4 = 4", "(iii) 18 ukasars  |  (iv) ukasar-ukasar", "#4ade80"],
                    ],
                    "footer": "Rule: urapon + urapon = ukasar (1 + 1 = 2)!"
                },
                "rows": [
                    {"tag": "RULES", "col": "#f8fafc", "text": "urapon (ur) = 1, ukasar (uk) = 2; two urapons regroup into one ukasar (ur + ur = uk).", "speak": "In Question 2, we extend Gumulgal counting by 2s and perform +, −, ×, ÷ without Hindu numerals. Remember: urapon is 1, ukasar is 2, and two urapons make one ukasar."},
                    {"tag": "PART (i) (+)", "col": "#38bdf8", "text": "(uk-uk-uk-uk-ur) + (uk-uk-uk-ur): combine 7 ukasars + 2 urapons → 2 ur = 1 uk → 8 ukasars (uk-uk-uk-uk-uk-uk-uk-uk).", "speak": "Part (i): combining 4 ukasars and 1 urapon with 3 ukasars and 1 urapon gives 7 ukasars and 2 urapons. The 2 urapons merge into 1 ukasar, giving 8 ukasars!"},
                    {"tag": "PART (ii) (−)", "col": "#fde047", "text": "(uk-uk-uk-uk-ur) − (uk-uk-uk): cancel 3 ukasars from 4 ukasars → ukasar-urapon.", "speak": "Part (ii): subtracting 3 ukasars from 4 ukasars and 1 urapon cancels 3 ukasars, leaving ukasar-urapon."},
                    {"tag": "PARTS (iii) & (iv)", "col": "#4ade80", "text": "(iii) (4 uk + ur) × (uk-uk) = (4×2 + 1) × 2 uk? Wait: uk-uk is two 2s = 4 → repeat (4 uk + ur) 4 times = 16 uk + 4 ur = 18 ukasars! (iv) 8 uk ÷ 2 uk = 4 groups = ukasar-ukasar.", "speak": "Part (iii): multiplying by ukasar-ukasar (which is two 2s) repeats 4 ukasars and 1 urapon four times, giving 16 ukasars and 4 urapons, which regroups into 18 ukasars. Part (iv): grouping 8 ukasars into pairs of 2 ukasars gives 4 groups, written ukasar-ukasar!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 61 FIO Q3–Q4",
                "title": "Figure it Out (p. 61) — Q3 (Hindu vs Roman) & Q4 (Refine System)",
                "sub": "3. Identify the features of the Hindu number system that make it efficient when compared to the Roman number system.  4. Try refining the number system you made earlier.",
                "diag": "hindu_place_value", "diag_title": "Hindu System vs Roman Numerals",
                "diag_data": {
                    "headline": "Why Hindu Numerals Won Globally",
                    "items": [
                        ["1. Place Value System", "Position decides power of 10 (Roman values are fixed).", "#38bdf8"],
                        ["2. Zero (0) as Digit", "Unambiguous empty places; Roman has no zero.", "#fbbf24"],
                        ["3. Easy Arithmetic", "+, −, ×, ÷ work uniformly; Roman × and ÷ fail.", "#4ade80"],
                    ],
                    "footer": "Q4: Refine your Dot-Line-Box system using positional places!"
                },
                "rows": [
                    {"tag": "Q3: PLACE VALUE", "col": "#38bdf8", "text": "Hindu system uses place value (same digit 5 means 5, 50, or 500 by position); Roman uses fixed symbols.", "speak": "In Question 3, three features make the Hindu number system far more efficient than Roman numerals. First, place value: the position of a digit determines its power of 10, so only 10 symbols suffice for all numbers."},
                    {"tag": "Q3: ZERO & OPS", "col": "#fde047", "text": "Second, it has 0 as a digit (no ambiguity). Third, +, −, ×, ÷ are simple and systematic, unlike Roman numerals.", "speak": "Second, the Hindu system has zero as a digit, eliminating ambiguity. Third, addition, subtraction, multiplication, and division are fast and uniform."},
                    {"tag": "Q4: REFINE SYSTEM", "col": "#4ade80", "text": "To refine our earlier custom system (•=1, —=5, □=25): use base-5 positions with a symbol for 0 so no new symbols are needed for 125, 625, ...", "speak": "For Question 4, we can refine our earlier dot-line-box system by using positions for powers of 5 and adding a zero symbol, so we never run out of symbols!"},
                ],
            },
        ],
    },

    2: {
        "title": "IDEA OF A BASE, EGYPTIAN & BASE-n SYSTEMS",
        "dir": ROOT / "videos" / "maths8_ch3_part2_16x9",
        "slides": [
            {
                "mode": "CONCEPT", "badge": "P. 61–62",
                "title": "3.3 The Idea of a Base: I. The Egyptian Number System",
                "sub": "Developed around 3000 BCE: every landmark number is 10 times the previous one (powers of 10)!",
                "diag": "egyptian_cards", "diag_title": "Egyptian Landmark Symbols (Base 10)",
                "diag_data": {
                    "items": [
                        ["Grouping Rule", "10 of one landmark = next landmark (10⁰ to 10⁷)", "#38bdf8"],
                        ["Example: 324", "100+100+100 + 10+10 + 1+1+1+1", "#fbbf24"],
                        ["Egyptian Form", "3 coils (100s) + 2 arches (10s) + 4 strokes (1s)", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "EGYPTIAN SYSTEM", "col": "#fbbf24", "text": "Around 3000 BCE, Egyptians created landmark numbers by grouping 10 of the previous landmark: 1, 10, 10², 10³, 10⁴, 10⁵, 10⁶, 10⁷.", "speak": "Welcome to Part 2 of Chapter 3, A Story of Numbers! In Section 3.3, we discover the idea of a base through the Egyptian number system from around 3000 BCE. Each landmark number is 10 times the previous one — all powers of 10!"},
                    {"tag": "8 SYMBOLS", "col": "#38bdf8", "text": "1 (stroke), 10 (arch), 100 (coil), 1000 (lotus), 10⁴ (bent finger), 10⁵ (tadpole), 10⁶ (astonished man), 10⁷ (sun).", "speak": "Look at the 8 symbols on the right: stroke for 1, heel-bone arch for 10, rope coil for 100, lotus flower for 1000, bent finger for 10,000, tadpole for 1 lakh, astonished person for 10 lakh, and sun for 1 crore."},
                    {"tag": "EXAMPLE 324", "col": "#4ade80", "text": "324 = 100 + 100 + 100 + 10 + 10 + 4 → 3 coils + 2 arches + 4 strokes.", "speak": "To write 324, we group from largest landmark down: three 100s (3 coils), two 10s (2 arches), and four 1s (4 strokes)."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 62 FIO Q1(a)",
                "title": "Figure it Out (p. 62) — Q1: Egyptian Numerals for 10458, 1023, 2660",
                "sub": "1. Represent the following numbers in the Egyptian system: 10458, 1023, 2660, 784, 1111, 70707.",
                "diag": "egyptian_cards", "diag_title": "Egyptian Grouping: 10458, 1023, 2660",
                "diag_data": {
                    "items": [
                        ["10458 = 10000 + 400 + 50 + 8", "1 finger + 4 coils + 5 arches + 8 strokes", "#38bdf8"],
                        ["1023 = 1000 + 20 + 3", "1 lotus + 2 arches + 3 strokes", "#fbbf24"],
                        ["2660 = 2000 + 600 + 60", "2 lotuses + 6 coils + 6 arches", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "10,458", "col": "#38bdf8", "text": "10458 = 10,000 + 400 + 50 + 8 → 1 bent finger (10⁴) + 4 coils (10²) + 5 arches (10) + 8 strokes (1).", "speak": "Let us solve Figure it Out page 62, Question 1! First, 10,458 expands as 10,000 + 400 + 50 + 8: that is 1 bent finger, 4 coils, 5 arches, and 8 strokes."},
                    {"tag": "1,023", "col": "#fde047", "text": "1023 = 1000 + 20 + 3 → 1 lotus (10³) + 2 arches (10) + 3 strokes (1).", "speak": "Second, 1,023 expands as 1,000 + 20 + 3: 1 lotus flower, 2 arches, and 3 strokes."},
                    {"tag": "2,660", "col": "#4ade80", "text": "2660 = 2000 + 600 + 60 → 2 lotuses (10³) + 6 coils (10²) + 6 arches (10).", "speak": "Third, 2,660 expands as 2,000 + 600 + 60: 2 lotus flowers, 6 coils, and 6 arches."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 62 FIO Q1(b)",
                "title": "Figure it Out (p. 62) — Q1: Egyptian Numerals for 784, 1111, 70707",
                "sub": "1. Represent the following numbers in the Egyptian system: 784, 1111, 70707.",
                "diag": "egyptian_cards", "diag_title": "Egyptian Grouping: 784, 1111, 70707",
                "diag_data": {
                    "items": [
                        ["784 = 700 + 80 + 4", "7 coils + 8 arches + 4 strokes", "#38bdf8"],
                        ["1111 = 1000 + 100 + 10 + 1", "1 lotus + 1 coil + 1 arch + 1 stroke", "#fbbf24"],
                        ["70707 = 70000 + 700 + 7", "7 fingers + 7 coils + 7 strokes", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "784", "col": "#38bdf8", "text": "784 = 700 + 80 + 4 → 7 coils (10²) + 8 arches (10) + 4 strokes (1).", "speak": "Continuing Question 1: 784 equals 700 + 80 + 4, written as 7 coils, 8 arches, and 4 strokes."},
                    {"tag": "1,111", "col": "#fde047", "text": "1111 = 1000 + 100 + 10 + 1 → 1 lotus (10³) + 1 coil (10²) + 1 arch (10) + 1 stroke (1).", "speak": "1,111 equals 1,000 + 100 + 10 + 1, so we write one of each: 1 lotus, 1 coil, 1 arch, and 1 stroke."},
                    {"tag": "70,707", "col": "#4ade80", "text": "70707 = 70,000 + 700 + 7 → 7 bent fingers (10⁴) + 7 coils (10²) + 7 strokes (1).", "speak": "Finally, 70,707 equals 70,000 + 700 + 7: 7 bent fingers, 7 coils, and 7 strokes."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 62 FIO Q2",
                "title": "Figure it Out (p. 62) — Q2: Decode the Egyptian Numerals",
                "sub": "2. What numbers do these numerals stand for? (i) 2 coils, 7 arches, 6 strokes   (ii) 4 lotuses, 3 coils, 2 arches, 2 strokes",
                "diag": "egyptian_cards", "diag_title": "Decoding Egyptian Symbols",
                "diag_data": {
                    "items": [
                        ["(i) 2×100 + 7×10 + 6×1", "= 200 + 70 + 6 = 276", "#38bdf8"],
                        ["(ii) 4×1000 + 3×100 + 2×10 + 2×1", "= 4000 + 300 + 20 + 2 = 4322", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "PART (i)", "col": "#38bdf8", "text": "Count symbols: 2 coils (2 × 100 = 200), 7 arches (7 × 10 = 70), 6 strokes (6 × 1 = 6). Total = 276.", "speak": "In Question 2 part (i), count each symbol in the figure: there are 2 coils for 200, 7 arches for 70, and 6 strokes for 6. Adding them gives 276."},
                    {"tag": "PART (ii)", "col": "#4ade80", "text": "Count symbols: 4 lotuses (4 × 1000 = 4000), 3 coils (3 × 100 = 300), 2 arches (2 × 10 = 20), 2 strokes (2 × 1 = 2). Total = 4322.", "speak": "In part (ii), there are 4 lotuses for 4000, 3 coils for 300, 2 arches for 20, and 2 strokes for 2. Adding them gives 4322!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 62–63",
                "title": "II. Variations on Egyptian System & Notion of Base (Base-5)",
                "sub": "What if we group in 5s instead of 10s? Defining a base-n number system and expressing 143 in base-5.",
                "diag": "base_n_blocks", "diag_title": "Base-5 Landmarks (Powers of 5) & 143",
                "diag_data": {
                    "base": 5,
                    "powers": [["1", "△", "#4ade80"], ["5", "□", "#38bdf8"], ["25", "⬡", "#fbbf24"], ["125", "○", "#a855f7"], ["625", "~", "#fb7185"]],
                    "items": [
                        ["Base-n Definition", "Start at 1; multiply by n for each next landmark", "#38bdf8"],
                        ["143 = 125 + 5+5+5 + 1+1+1", "○ □ □ □ △ △ △  (1×125 + 3×5 + 3×1)", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "BASE-5 LANDMARKS", "col": "#fbbf24", "text": "Start at 5⁰ = 1 (△), then ×5 gives 5¹ = 5 (□), 5² = 25 (⬡), 5³ = 125 (○), 5⁴ = 625 (~), 5⁵ = 3125 (↑).", "speak": "Now on pages 62 and 63, what if we group by 5 instead of 10? Starting from 1, multiplying by 5 gives 1, 5, 25, 125, 625, and 3125 — all powers of 5!"},
                    {"tag": "EXAMPLE: 143", "col": "#38bdf8", "text": "Largest landmark ≤ 143 is 125 (○). Remainder 18 = 5+5+5 + 1+1+1 → ○ □□□ △△△.", "speak": "To express 143 in this base-5 system, start with 125 (one circle). The remaining 18 is three 5s (three squares) and three 1s (three triangles)."},
                    {"tag": "BASE-n DEFINITION", "col": "#4ade80", "text": "A system starting at 1 where each next landmark is n × current is a base-n system (Egyptian = base-10 / decimal).", "speak": "In general, a number system whose first landmark is 1 and each next landmark is n times the previous one is called a base-n number system. Base-10 is called the decimal system."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 63 FIO Q1",
                "title": "Figure it Out (p. 63) — Q1: Write 15, 50, 137, 293, 651 in Base-5",
                "sub": "1. Write the following numbers in the above base-5 system using the symbols in Table 2: 15, 50, 137, 293, 651.",
                "diag": "base_n_blocks", "diag_title": "Base-5 Conversions (Table 2)",
                "diag_data": {
                    "base": 5,
                    "powers": [["1", "△", "#4ade80"], ["5", "□", "#38bdf8"], ["25", "⬡", "#fbbf24"], ["125", "○", "#a855f7"], ["625", "~", "#fb7185"]],
                    "items": [
                        ["15 = 5+5+5 → □□□", "50 = 25+25 → ⬡⬡", "#38bdf8"],
                        ["137 = 125+5+5+1+1", "○ □□ △△", "#fbbf24"],
                        ["293 = 2×125+25+3×5+3×1", "○○ ⬡ □□□ △△△  |  651 = ~ ⬡ △", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "15 & 50", "col": "#38bdf8", "text": "15 = 5 + 5 + 5 = □□□ (3 squares).   50 = 25 + 25 = ⬡⬡ (2 hexagons).", "speak": "Let us solve Figure it Out page 63, Question 1! 15 is three 5s, so three squares. 50 is two 25s, so two hexagons."},
                    {"tag": "137", "col": "#f8fafc", "text": "137 = 125 + 5 + 5 + 1 + 1 = ○ □□ △△ (1 circle, 2 squares, 2 triangles).", "speak": "137 is 125 plus 10 plus 2: 1 circle, 2 squares, and 2 triangles."},
                    {"tag": "293", "col": "#fde047", "text": "293 = 125 + 125 + 25 + 5 + 5 + 5 + 1 + 1 + 1 = ○○ ⬡ □□□ △△△.", "speak": "293 is two 125s (250), plus 25 (275), plus three 5s (290), plus three 1s: two circles, one hexagon, three squares, three triangles."},
                    {"tag": "651", "col": "#4ade80", "text": "651 = 625 + 25 + 1 = ~ ⬡ △ (1 wave, 1 hexagon, 1 triangle).", "speak": "651 is 625 plus 25 plus 1: one wave, one hexagon, and one triangle!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 63 FIO Q2–Q3",
                "title": "Figure it Out (p. 63) — Q2 (Missing Number) & Q3 (Base-7 & Base-n)",
                "sub": "2. Is there a number that cannot be represented in our base-5 system above? Why or why not?  3. Compute the landmark numbers of a base-7 system. In general, what are the landmark numbers of a base-n system?",
                "diag": "base_n_blocks", "diag_title": "Base-7 & General Base-n Landmarks",
                "diag_data": {
                    "base": 7,
                    "powers": [["7⁰=1", "1", "#4ade80"], ["7¹=7", "7", "#38bdf8"], ["7²=49", "49", "#fbbf24"], ["7³=343", "343", "#a855f7"]],
                    "items": [
                        ["Q2: Missing Number", "Zero (0) cannot be represented — no symbol for 0!", "#fb7185"],
                        ["Q3: Base-7 & Base-n", "Base-n landmarks = n⁰=1, n¹, n², n³, ...", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "Q2: ZERO (0)", "col": "#fb7185", "text": "Yes, zero (0) cannot be represented in this base-5 system because there is no symbol defined for 0.", "speak": "In Question 2: yes, zero cannot be represented in this base-5 system because there is no symbol for zero."},
                    {"tag": "Q3: BASE-7", "col": "#38bdf8", "text": "Landmark numbers of a base-7 system: 7⁰ = 1, 7¹ = 7, 7² = 49, 7³ = 343, 7⁴ = 2401, ...", "speak": "In Question 3, the landmark numbers of a base-7 system are powers of 7: 7 power 0 is 1, 7 power 1 is 7, 7 squared is 49, 7 cubed is 343, and so on."},
                    {"tag": "Q3: GENERAL BASE-n", "col": "#4ade80", "text": "In general, the landmark numbers of a base-n system are the powers of n: n⁰ = 1, n¹, n², n³, ...", "speak": "In general, the landmark numbers of any base-n system are the powers of n starting from n power 0 equals 1, then n, n squared, n cubed, and so on."},
                ],
            },
            {
                "mode": "EXAMPLE", "badge": "P. 64–65",
                "title": "Advantages of Base-n: Adding Egyptian Numerals (77 + 78)",
                "sub": "Example (p. 64): Add 7 arches + 7 strokes and 7 arches + 8 strokes by regrouping every 10.",
                "diag": "egyptian_cards", "diag_title": "Uniform Regrouping by 10",
                "diag_data": {
                    "items": [
                        ["Total Symbols", "14 arches + 15 strokes (Wait: 8+7=15 arches, 7+8=15 strokes)", "#38bdf8"],
                        ["Regroup 10 arches", "10 arches → 1 coil (100); 5 arches remain", "#fbbf24"],
                        ["Regroup 10 strokes", "10 strokes → 1 arch (10); 5 strokes remain ⇒ 155", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "STEP 1: COMBINE", "col": "#38bdf8", "text": "7 arches + 7 strokes plus 8? Let's count p. 64: 8 arches + 7 strokes and 7 arches + 8 strokes = 15 arches + 15 strokes.", "speak": "Why is a base-n system better than Roman numerals? Look at page 64! Adding 8 arches 7 strokes and 7 arches 8 strokes gives 15 arches and 15 strokes."},
                    {"tag": "STEP 2: REGROUP", "col": "#fde047", "text": "Every 10 of ANY symbol makes 1 of the next symbol! 10 arches → 1 coil (5 arches left). 10 strokes → 1 arch (5 strokes left).", "speak": "Unlike Roman numerals where grouping sizes alternate between 5 and 2, in base-10 EVERY 10 symbols regroup into 1 of the next! 10 arches become 1 coil, and 10 strokes become 1 arch."},
                    {"tag": "FINAL SUM", "col": "#4ade80", "text": "Sum = 1 coil + 6 arches + 5 strokes (= 165).", "speak": "So the sum is 1 coil, 6 arches, and 5 strokes, which is 165 — the exact same carry-over idea we use in modern addition!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 65 FIO Q1–Q2",
                "title": "Figure it Out (p. 65) — Q1 (Egyptian Add) & Q2 (Base-5 Add)",
                "sub": "1. Add the Egyptian numerals (i) & (ii).   2. Add the base-5 numerals: ○○⬡□△△ + ○○○⬡□△△.",
                "diag": "base_n_blocks", "diag_title": "Regrouping in Base-10 & Base-5",
                "diag_data": {
                    "base": 5,
                    "powers": [["1", "△", "#4ade80"], ["5", "□", "#38bdf8"], ["25", "⬡", "#fbbf24"], ["125", "○", "#a855f7"], ["625", "~", "#fb7185"]],
                    "items": [
                        ["Q1(i): 9608 + 507", "10115 → 1 finger + 1 coil + 1 arch + 5 strokes", "#38bdf8"],
                        ["Q1(ii): 1080 + 46", "1126 → 1 lotus + 1 coil + 2 arches + 6 strokes", "#fbbf24"],
                        ["Q2: 5 circles, 2 hex, 2 sq, 4 tri", "5 circles (5×125) = 1 wave (~) ⇒ ~ ⬡⬡ □□ △△△△", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "Q1(i)", "col": "#38bdf8", "text": "9 lotuses + 11 coils + 15 strokes → 10 strokes = 1 arch; 10 coils = 1 lotus → 10 lotuses = 1 finger. Ans: 1 finger, 1 coil, 1 arch, 5 strokes (10,115).", "speak": "In Figure it Out page 65, Question 1(i): combining gives 9 lotuses, 11 coils, and 15 strokes. Regrouping by 10s gives 1 bent finger, 1 coil, 1 arch, and 5 strokes."},
                    {"tag": "Q1(ii)", "col": "#fde047", "text": "1 lotus + 12 arches + 6 strokes → 10 arches = 1 coil. Ans: 1 lotus, 1 coil, 2 arches, 6 strokes (1,126).", "speak": "In part (ii): 1 lotus, 12 arches, and 6 strokes regroup into 1 lotus, 1 coil, 2 arches, and 6 strokes."},
                    {"tag": "Q2 (BASE-5)", "col": "#4ade80", "text": "○○⬡□△△ + ○○○⬡□△△ = 5 ○ + 2 ⬡ + 2 □ + 4 △. Wait: 5 circles = 1 wave (~)! Ans: ~ ⬡⬡ □□ △△△△ (or 5 circles if unregrouped).", "speak": "In Question 2, adding in base-5 gives 5 circles, 2 hexagons, 2 squares, and 4 triangles. Since 5 of any landmark give the next, 5 circles regroup into 1 wave (~)!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 66–68",
                "title": "Multiplication in Egyptian Numerals (Base-10 Power Rule)",
                "sub": "Solve p. 66 Q1–Q2, p. 67 products & Math Talk, and p. 68 practice using the distributive law.",
                "diag": "egyptian_cards", "diag_title": "Multiplying Landmarks & Numbers by 10",
                "diag_data": {
                    "items": [
                        ["p.66 Q1 (× 10)", "10→10², 10²→10³, 10³→10⁴, 10⁴→10⁵ (next landmark!)", "#38bdf8"],
                        ["p.66 Q2 (× 10²)", "10→10³, 10²→10⁴, 10³→10⁵, 10⁴→10⁶ (+2 powers!)", "#fbbf24"],
                        ["p.67 Products", "10×10⁵=10⁶, 10²×10³=10⁵, 10³×10³=10⁶, 10⁴×10⁶=10¹⁰", "#a855f7"],
                        ["p.68 (i) & (ii)", "(522)×10 = 5 lotuses + 2 coils + 2 arches | (1010)×10 = 10⁴+10²", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "LANDMARK × 10", "col": "#38bdf8", "text": "Multiplying any landmark by 10 increases its power of 10 by 1 (next landmark!). By 10² increases power by 2. Holds for base-5 and ANY base-n!", "speak": "On pages 66 to 68, we see why base-n systems make multiplication easy! Multiplying any landmark by 10 shifts it to the very next landmark. This holds in base-5 and every base-n system!"},
                    {"tag": "DISTRIBUTIVE LAW", "col": "#fde047", "text": "200 × 10 = (100+100)×10 = 1000+1000 (2 lotuses). 121 × 10 = (100+20+1)×10 = 1000+200+10 (1 lotus, 2 coils, 1 arch).", "speak": "Using the distributive law, multiplying any number by 10 simply replaces every symbol in it with the next higher landmark symbol!"},
                    {"tag": "P. 68 PRACTICE", "col": "#4ade80", "text": "(i) (5 coils, 2 arches, 2 strokes) × 10 = 5 lotuses, 2 coils, 2 arches. (ii) (1 lotus, 1 arch) × 10 = 1 finger, 1 coil.", "speak": "So on page 68: (i) 522 times 10 becomes 5 lotuses, 2 coils, 2 arches; and (ii) 1010 times 10 becomes 1 bent finger and 1 coil!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 68–69",
                "title": "Abacus Using the Decimal System & Egyptian Shortcomings",
                "sub": "How 11th-century Europe used a decimal abacus (3426 and 2907 + 43), and why Egyptian numerals still fell short.",
                "diag": "decimal_abacus", "diag_title": "Fig 3.1: Decimal Abacus Showing 3426",
                "diag_data": {
                    "counts": [3, 4, 2, 6],
                    "footer": "3426: 3 on 1000-line, 4 on 100, 2 on 10, 1 above + 1 on 1-line"
                },
                "rows": [
                    {"tag": "DECIMAL ABACUS", "col": "#38bdf8", "text": "Lines stand for 1, 10, 100, 1000. A counter ON a line = 1×; a counter ABOVE a line = 5×. Thus 3426 has 1 above + 1 on the 1-line.", "speak": "On page 68, even people using Roman numerals used a decimal abacus! Lines represent 1, 10, 100, 1000. A counter above a line counts as 5, so 6 ones is 1 counter above and 1 counter on the 1-line."},
                    {"tag": "ADDITION 2907+43", "col": "#fde047", "text": "Bring counters together on each line: 7 ones + 3 ones = 10 ones → carry 1 counter to the 10s line → 2950!", "speak": "To add 2907 and 43, place them on left and right of the partition, slide counters together, and carry every 10 up to the next line — giving 2950!"},
                    {"tag": "SHORTCOMING", "col": "#fb7185", "text": "Egyptian system still needed an unending stream of new symbols for 10⁸, 10⁹, 10¹⁰, ...!", "speak": "Yet on page 69, we see the Egyptian system's big flaw: for numbers beyond a crore (10 power 7), you still have to invent infinitely many new symbols!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 69–70 FIO",
                "title": "Figure it Out (p. 69–70) — Q1, Q2 (Base-4), Q3 (Base-5 Rule)",
                "sub": "1. Can an Egyptian symbol occur ≥10 times?  2. Create base-4 system (1–16).  3. Simple rule to multiply by 5 in base-5.",
                "diag": "base_n_blocks", "diag_title": "Base-4 System (4⁰=1, 4¹=4, 4²=16)",
                "diag_data": {
                    "base": 4,
                    "powers": [["4⁰=1", "∟", "#4ade80"], ["4¹=4", "△", "#38bdf8"], ["4²=16", "□", "#fbbf24"]],
                    "items": [
                        ["Q1: ≥10 times?", "No! 10 of any symbol = 1 of the next landmark.", "#fb7185"],
                        ["Q2: Base-4 (1–16)", "1=∟, 4=△, 5=△∟, 8=△△, 15=△△△∟∟∟, 16=□", "#38bdf8"],
                        ["Q3: ×5 in Base-5", "Replace each symbol with the next higher landmark!", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "Q1 (EGYPTIAN)", "col": "#fb7185", "text": "No! Because 10 occurrences of any landmark symbol always regroup into 1 of the next landmark symbol.", "speak": "Let us solve Figure it Out pages 69–70! Question 1: No, an Egyptian symbol cannot occur 10 or more times, because 10 of any landmark always regroup into the next landmark."},
                    {"tag": "Q2 (BASE-4: 1–16)", "col": "#38bdf8", "text": "Let 4⁰=1=∟, 4¹=4=△, 4²=16=□. Then 1=∟, 2=∟∟, 3=∟∟∟, 4=△, 5=△∟, ..., 8=△△, ..., 15=△△△∟∟∟, 16=□.", "speak": "Question 2: Create a base-4 system for 1 to 16. Let 1 be L, 4 be triangle, and 16 be square. Then 1 to 3 use Ls, 4 is triangle, 5 to 15 combine triangles and Ls, and 16 is one square!"},
                    {"tag": "Q3 (BASE-5 × 5)", "col": "#4ade80", "text": "To multiply any base-5 number by 5, replace every landmark symbol in it with the very next landmark symbol!", "speak": "Question 3: To multiply a number by 5 in our base-5 system, simply replace each symbol with the next higher landmark symbol!"},
                ],
            },
        ],
    },

    3: {
        "title": "PLACE VALUE SYSTEMS, ZERO & FINAL EXERCISES",
        "dir": ROOT / "videos" / "maths8_ch3_part3_16x9",
        "slides": [
            {
                "mode": "CONCEPT", "badge": "P. 70–72",
                "title": "3.4 Place Value: I. The Mesopotamian (Base-60) System",
                "sub": "Sexagesimal system: wedge (1) & chevron (10) for 1–59, and dropping landmark symbols for positions!",
                "diag": "mesopotamian_tablet", "diag_title": "Mesopotamian Base-60 Tablet",
                "diag_data": {
                    "items": [
                        ["640 = (10)×60 + 40", "Compact: < (in 60s)   <<<< (in 1s)", "#38bdf8"],
                        ["7530 = (2)×3600 + (5)×60 + 30", "Compact: ▼▼ (3600s)  ▼▼▼▼▼ (60s)  <<< (1s)", "#fbbf24"],
                        ["Time Legacy Today", "1 hour = 60 minutes; 1 minute = 60 seconds!", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "BASE-60 ORIGINS", "col": "#fbbf24", "text": "Mesopotamians (Babylonians) used base-60 (sexagesimal): powers 1, 60, 3600, 216000. Our 60 min/hr & 60 sec/min come from them!", "speak": "Welcome to Part 3 of Chapter 3, A Story of Numbers! In Section 3.4, we reach the crowning breakthrough: Place Value Representation. Ancient Mesopotamia used base-60, which still lives on in our 60-minute hours and 60-second minutes!"},
                    {"tag": "1 TO 59 SYMBOLS", "col": "#38bdf8", "text": "Using only wedge (1) and chevron (10), any number 1–59 is written. Every 60 of a power regroups to the next power.", "speak": "Using just a wedge for 1 and a chevron for 10, they wrote 1 to 59. Any 60 in one place regrouped into the next power of 60."},
                    {"tag": "DROP LANDMARKS!", "col": "#4ade80", "text": "640 = (10)×60 + 40; 7530 = (2)×3600 + (5)×60 + 30. Dropping diamond labels leaves pure positional places!", "speak": "Then came the genius leap: by dropping the landmark labels and relying on position — rightmost for 1s, middle for 60s, left for 3600s — only two symbols could represent any number!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 73 FIO Q1",
                "title": "Figure it Out (p. 73) — Q1: Mesopotamian System (63, 132, 200, 60, 3605)",
                "sub": "1. Represent the following numbers in the Mesopotamian system — (i) 63   (ii) 132   (iii) 200   (iv) 60   (v) 3605",
                "diag": "mesopotamian_tablet", "diag_title": "Base-60 Conversions (p. 73)",
                "diag_data": {
                    "items": [
                        ["(i) 63 = 1×60 + 3", "▼ (60s)   ▼▼▼ (1s)", "#38bdf8"],
                        ["(ii) 132 = 2×60 + 12  |  (iii) 200 = 3×60 + 20", "▼▼  <▼▼   |   ▼▼▼  <<", "#fbbf24"],
                        ["(iv) 60 = 1×60  |  (v) 3605 = 1×3600 + 0×60 + 5", "▼ (blank 1s)  |  ▼ (blank 60s) ▼▼▼▼▼", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "(i) 63 & (ii) 132", "col": "#38bdf8", "text": "(i) 63 = 1×60 + 3 → 1 wedge in 60s, 3 wedges in 1s. (ii) 132 = 2×60 + 12 → 2 wedges in 60s, 1 chevron + 2 wedges in 1s.", "speak": "Let us solve Figure it Out page 73, Question 1! (i) 63 is 1 times 60 plus 3: one wedge in the 60s place and three wedges in the 1s place. (ii) 132 is 2 times 60 plus 12."},
                    {"tag": "(iii) 200", "col": "#fde047", "text": "(iii) 200 = 3×60 + 20 → 3 wedges in 60s place, 2 chevrons in 1s place.", "speak": "Part (iii): 200 is 3 times 60 plus 20: three wedges in the 60s place and two chevrons in the 1s place."},
                    {"tag": "(iv) 60 & (v) 3605", "col": "#4ade80", "text": "(iv) 60 = 1×60 + 0 → 1 wedge (with empty 1s). (v) 3605 = 1×3600 + 0×60 + 5 → 1 wedge, blank 60s, 5 wedges.", "speak": "Part (iv): 60 is 1 times 60 with blank 1s. Part (v): 3605 is 1 times 3600, blank 60s, and 5 wedges in the 1s place!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 73–74",
                "title": "Place Value Definition & Ambiguities of Blank Spaces",
                "sub": "Why 1, 60, and 3600 looked identical in Mesopotamia, and how a placeholder symbol emerged.",
                "diag": "mesopotamian_tablet", "diag_title": "The Blank-Space Ambiguity Problem",
                "diag_data": {
                    "items": [
                        ["1, 60, and 3600", "All looked like a single wedge ▼ without 0!", "#fb7185"],
                        ["12, 602, and 36002", "How many blanks between < and ▼▼?", "#fbbf24"],
                        ["Later Placeholder", "Used // in the middle (still omitted at the end!)", "#4ade80"],
                    ],
                    "footer": "Zero (0) as a placeholder is indispensable for unambiguous place value!"
                },
                "rows": [
                    {"tag": "PLACE VALUE", "col": "#38bdf8", "text": "A base-n system where a symbol's position determines its landmark power is a positional / place value system.", "speak": "A base-n system that uses position to determine each symbol's landmark value is called a positional or place value system — the highest point in number system evolution!"},
                    {"tag": "AMBIGUITY", "col": "#fb7185", "text": "Without 0, 1, 60, and 3600 all looked like ▼; and 12, 602, 36002 looked nearly identical depending on spacing!", "speak": "However, the Mesopotamian system had a major flaw: without a symbol for zero, 1, 60, and 3600 all looked like a single wedge! And blank spaces between symbols created confusion."},
                    {"tag": "PLACEHOLDER", "col": "#4ade80", "text": "Later Mesopotamians added a slanted placeholder in the middle (not at the end, so 3600 still lacked trailing zeros).", "speak": "Later Mesopotamians invented a placeholder symbol for middle blanks, though they still did not use it at the end of a number."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 74–76",
                "title": "II. The Mayan Number System (Central America, 3rd–10th c. CE)",
                "sub": "Vertical place value (almost base-20: 1, 20, 360, 7200...) with dot (1), bar (5), and seashell (0)!",
                "diag": "mayan_stele", "diag_title": "Mayan Numeral Example: 1660",
                "diag_data": {
                    "tiers": [["360s", 4, "#fbbf24"], ["20s", 11, "#38bdf8"], ["1s", 0, "#4ade80"]],
                    "footer": "4×360 + 11×20 + 0×1 = 1440 + 220 + 0 = 1660!"
                },
                "rows": [
                    {"tag": "ALMOST BASE-20", "col": "#fbbf24", "text": "Landmarks: 1, 20, 20×18 = 360 (calendar link!), 20²×18 = 7200, 20³×18 = 144000. Written vertically (1s at bottom).", "speak": "In Central America between the 3rd and 10th centuries CE, the Maya independently built a vertical place value system! Its landmarks are 1, 20, then 360 (likely linked to their calendar) instead of 400."},
                    {"tag": "3 SYMBOLS", "col": "#38bdf8", "text": "Dot (•) = 1, Bar (—) = 5, Seashell = 0 (placeholder). Numbers 1–19 are built from dots and bars.", "speak": "They used just three symbols: a dot for 1, a bar for 5, and a seashell for zero!"},
                    {"tag": "EXAMPLE 1660", "col": "#4ade80", "text": "Top tier (360s): 4 dots = 4×360 = 1440. Middle (20s): 2 bars+1 dot = 11×20 = 220. Bottom (1s): shell = 0. Sum = 1660.", "speak": "In the textbook stele on page 75: 4 dots in the 360s place, 11 in the 20s place, and a seashell in the 1s place equals 1440 plus 220 plus 0, which is 1660!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 76 PRACTICE",
                "title": "Mayan System Practice (p. 76): Represent 77, 100, 361, 721",
                "sub": "Represent the following numbers using the Mayan system: (i) 77   (ii) 100   (iii) 361   (iv) 721",
                "diag": "mayan_stele", "diag_title": "Mayan Vertical Breakdown: 361",
                "diag_data": {
                    "tiers": [["360s", 1, "#fbbf24"], ["20s", 0, "#38bdf8"], ["1s", 1, "#4ade80"]],
                    "footer": "77=(3,17) | 100=(5,0) | 361=(1,0,1) | 721=(2,0,1)"
                },
                "rows": [
                    {"tag": "(i) 77", "col": "#38bdf8", "text": "77 = 3×20 + 17×1 → Top (20s): 3 dots (•••); Bottom (1s): 3 bars + 2 dots (17).", "speak": "Let us solve page 76 Mayan conversions! (i) 77 equals 3 times 20 plus 17 times 1: write 3 dots on top, and 3 bars with 2 dots below."},
                    {"tag": "(ii) 100", "col": "#f8fafc", "text": "100 = 5×20 + 0×1 → Top (20s): 1 bar (5); Bottom (1s): 1 seashell (0).", "speak": "(ii) 100 equals 5 times 20 plus 0 times 1: one bar on top for 5, and a seashell below for 0."},
                    {"tag": "(iii) 361", "col": "#fde047", "text": "361 = 1×360 + 0×20 + 1×1 → Top (360s): 1 dot; Middle (20s): seashell (0); Bottom (1s): 1 dot.", "speak": "(iii) 361 equals 1 times 360, 0 times 20, and 1 times 1: dot, seashell, dot vertically!"},
                    {"tag": "(iv) 721", "col": "#4ade80", "text": "721 = 2×360 + 0×20 + 1×1 → Top (360s): 2 dots; Middle (20s): seashell (0); Bottom (1s): 1 dot.", "speak": "(iv) 721 equals 2 times 360, 0 times 20, and 1 times 1: two dots, seashell, one dot!"},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 76–78",
                "title": "III. The Chinese Rod Numerals (3rd–17th c. AD, Base-10)",
                "sub": "Alternating vertical (Zong) and horizontal (Heng) rods for units, tens, hundreds, thousands.",
                "diag": "chinese_rods", "diag_title": "Chinese Rod Numeral: 2634",
                "diag_data": {
                    "places": [["10³ (Heng)", 2, True, "#38bdf8"], ["10² (Zong)", 6, False, "#fbbf24"], ["10¹ (Heng)", 3, True, "#a855f7"], ["1 (Zong)", 4, False, "#4ade80"]],
                    "footer": "2×10³ + 6×10² + 3×10 + 4×1 = 2634"
                },
                "rows": [
                    {"tag": "BASE-10 RODS", "col": "#fb7185", "text": "Chinese rod numerals (base-10) used two forms for 1–9: Zongs (vertical) and Hengs (horizontal).", "speak": "In Section 3.4 Part III, the Chinese used a base-10 rod numeral system from at least the 3rd century AD until the 17th century."},
                    {"tag": "ALTERNATING PLACES", "col": "#38bdf8", "text": "Zongs represent 1s, 100s, 10000s (even powers); Hengs represent 10s, 1000s, 100000s (odd powers).", "speak": "Zongs were used for units, hundreds, and ten-thousands, while Hengs were used for tens and thousands. Alternating orientation kept adjacent digits distinct!"},
                    {"tag": "EXAMPLE 2634", "col": "#4ade80", "text": "2(Heng) 6(Zong) 3(Heng) 4(Zong) = 2×10³ + 6×10² + 3×10 + 4×1 = 2634. Still used a blank space for zero.", "speak": "For 2634, we write 2 Heng, 6 Zong, 3 Heng, 4 Zong. Like Mesopotamia, it used a blank space for skipped places, lacking only a symbol for zero."},
                ],
            },
            {
                "mode": "CONCEPT", "badge": "P. 78–79",
                "title": "IV. The Hindu Number System & The Breakthrough of Zero (0)",
                "sub": "10 digits (0–9), unambiguous place value, Aryabhata (499 CE), Brahmagupta (628 CE), and the 5-step evolution.",
                "diag": "hindu_place_value", "diag_title": "5-Step Evolution of Number Systems",
                "diag_data": {
                    "headline": "From Tallying to Modern Maths (p. 79)",
                    "items": [
                        ["1. Group by Single Size  |  2. Landmark Groups", "Gumulgal (ukasar-urapon)  →  Roman (I V X L C D M)", "#38bdf8"],
                        ["3. Powers as Base  |  4. Positional Place Value", "1, 10¹, 10², 10³...  →  Position gives value (1729)", "#fbbf24"],
                        ["5. Zero (0) as Digit & Number", "Aryabhata (499 CE) & Brahmagupta (628 CE Ring)", "#4ade80"],
                    ],
                    "footer": "375 = (3)×10² + (7)×10 + (5)×1 | Zero ≥ 200 BCE in India"
                },
                "rows": [
                    {"tag": "HINDU PLACE VALUE", "col": "#38bdf8", "text": "Base-10 with 10 digits (0–9), single digit per place, and 0 since ≥200 BCE → zero ambiguity! E.g. 375 = 3×10² + 7×10 + 5×1.", "speak": "Finally, Section 3.4 Part IV: The Hindu Number System! Using 10 digits 0 through 9 — with 0 present at least by 200 BCE — and one digit per position, every number is completely unambiguous."},
                    {"tag": "ZERO AS A NUMBER", "col": "#fde047", "text": "India made 0 a full number: Aryabhata (499 CE) used 0+x=x, 0×x=0; Brahmagupta (628 CE) codified arithmetic with 0 & negatives (forming a ring).", "speak": "Even more profoundly, Indian mathematicians made zero a full number on par with others! Aryabhata in 499 CE used its properties, and Brahmagupta in 628 CE codified arithmetic with zero and negative numbers — creating what modern algebra calls a ring!"},
                    {"tag": "5-STEP EVOLUTION", "col": "#4ade80", "text": "1) Single group → 2) Landmark numbers → 3) Powers as Base → 4) Place Value → 5) Zero as digit & number!", "speak": "Look at the chalkboard summary on page 79: 1. Single-size grouping, 2. Landmark numbers, 3. Powers of a base, 4. Place value positions, and 5. Zero as both digit and number!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 80 FIO Q1",
                "title": "Figure it Out (p. 80) — Q1: Chinese Zongs, Hengs & 41",
                "sub": "1. Why do you think the Chinese alternated between the Zong and Heng symbols? If only the Zong symbols were to be used, how would 41 be represented? Could this numeral be interpreted in any other way if there is no significant space between two successive positions?",
                "diag": "chinese_rods", "diag_title": "41 With Only Zongs = Ambiguity!",
                "diag_data": {
                    "places": [["40 (Zong)", 4, False, "#fbbf24"], ["1 (Zong)", 1, False, "#38bdf8"]],
                    "footer": "| | | | | without spacing could be 23, 32, 122, 113, 14, or 5!"
                },
                "rows": [
                    {"tag": "WHY ALTERNATE?", "col": "#38bdf8", "text": "Alternating Zong (vertical) and Heng (horizontal) clearly separates adjacent place values and prevents rods from merging.", "speak": "Let us solve Figure it Out page 80, Question 1! Why did the Chinese alternate between Zong and Heng? To distinguish adjacent powers of 10 so vertical rods never blur into one another."},
                    {"tag": "41 WITH ONLY ZONGS", "col": "#fde047", "text": "With only Zong symbols, 41 is written as 4 vertical rods followed by 1 vertical rod: |||| |.", "speak": "If only Zong symbols were used, 41 would be 4 vertical rods followed by 1 vertical rod."},
                    {"tag": "AMBIGUITY", "col": "#4ade80", "text": "Yes! Without clear spacing, 5 vertical rods (|||||) could be read as 5, 14, 23, 32, 122, 113, or 1112!", "speak": "Yes, without a clear gap, those 5 vertical rods could be misread as 5, 14, 23, 32, 122, or 113!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 80 FIO Q2",
                "title": "Figure it Out (p. 80) — Q2: Base-2 Place Value vs Gumulgal",
                "sub": "2. Form a base-2 place value system using ‘ukasar’ and ‘urapon’ as the digits. Compare this system with that of the Gumulgal’s.",
                "diag": "hindu_place_value", "diag_title": "Base-2 (ur=0, uk=1) vs Gumulgal",
                "diag_data": {
                    "headline": "Comparing Base-2 Place Value & Gumulgal",
                    "items": [
                        ["1: uk  |  2: uk ur  |  3: uk uk", "Gumulgal: 1=ur, 2=uk, 3=uk-ur", "#38bdf8"],
                        ["4: uk ur ur  |  5: uk ur uk  |  6: uk uk ur", "Gumulgal: 4=uk-uk, 5=uk-uk-ur, 6=uk-uk-uk", "#fbbf24"],
                        ["7: uk uk uk  |  8: uk ur ur ur", "Base-2 uses powers 2⁰,2¹,2²,2³ (infinite!); Gumulgal only adds 2s", "#4ade80"],
                    ],
                    "footer": "Place value represents huge numbers compactly; Gumulgal grows linearly!"
                },
                "rows": [
                    {"tag": "SETUP", "col": "#f8fafc", "text": "In Base-2, we need digits for 0 and 1. Assign urapon (ur) = 0 and ukasar (uk) = 1.", "speak": "In Question 2, to build a base-2 place value system with urapon and ukasar, we assign urapon equals 0 and ukasar equals 1."},
                    {"tag": "TABLE (1 TO 8)", "col": "#38bdf8", "text": "1=uk, 2=uk ur (1×2¹+0×2⁰), 3=uk uk, 4=uk ur ur (1×2²), 5=uk ur uk, 6=uk uk ur, 7=uk uk uk, 8=uk ur ur ur.", "speak": "Then 1 is uk, 2 is uk-ur, 3 is uk-uk, 4 is uk-ur-ur, 5 is uk-ur-uk, 6 is uk-uk-ur, 7 is uk-uk-uk, and 8 is uk-ur-ur-ur."},
                    {"tag": "COMPARISON", "col": "#4ade80", "text": "Gumulgal only repeats 2s (stops at 6 / ras); Base-2 uses powers of 2 (1, 2, 4, 8, 16...) to write any number compactly!", "speak": "Comparing both: Gumulgal only adds 2s and stops at 6, whereas Base-2 uses place values of powers of 2 so even huge numbers stay compact!"},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 80 FIO Q3",
                "title": "Figure it Out (p. 80) — Q3: Importance of Hindu Numerals & 0",
                "sub": "3. Where in your daily lives, and in which professions, do the Hindu numerals, and 0, play an important role? How might our lives have been different if our number system and 0 hadn’t been invented or conceived of?",
                "diag": "doc_3d_cards", "diag_title": "Modern World Built on 0–9",
                "diag_data": {
                    "cards": [
                        {"era": "DAILY LIFE", "title": "Money, Time, Phones & Scores", "detail": "Shopping bills, bank balances, clocks, PINs, addresses, and exam marks.", "col": "#38bdf8"},
                        {"era": "PROFESSIONS", "title": "Science, Tech & Commerce", "detail": "Engineering, medicine, accounting, architecture, astronomy, and binary computing (0 & 1).", "col": "#fbbf24"},
                        {"era": "WITHOUT ZERO", "title": "No Modern Technology", "detail": "Calculations would stay slow; computers, rockets, and global finance would not exist.", "col": "#4ade80"},
                    ],
                    "footer": "Zero & place value power every digital device on Earth!"
                },
                "rows": [
                    {"tag": "DAILY LIFE", "col": "#38bdf8", "text": "Used in money, prices, clocks, calendars, phone numbers, measurements, and digital screens.", "speak": "In Question 3: Hindu numerals and 0 appear everywhere in daily life — money, shopping bills, clocks, phone numbers, and measurements."},
                    {"tag": "PROFESSIONS", "col": "#fde047", "text": "Essential for engineers, doctors, accountants, scientists, bankers, architects, and software programmers (binary 0 and 1).", "speak": "Professions like engineering, medicine, accounting, banking, astronomy, and computer programming rely on 0 and place value every second."},
                    {"tag": "IF NOT INVENTED", "col": "#4ade80", "text": "Without 0 and place value, arithmetic would be slow and ambiguous, halting modern science, computers, and global commerce.", "speak": "Without them, calculations would remain slow and error-prone, and modern science, technology, and computing could not have developed."},
                ],
            },
            {
                "mode": "EXERCISE", "badge": "P. 80 FIO Q4",
                "title": "Figure it Out (p. 80) — Q4: Write 25 in Base-8, Base-5 & Base-2",
                "sub": "4. What if we had only 8 fingers? Try writing the base-10 Hindu numeral 25 as base-8 and base-5 Hindu numerals, respectively. Can you write it in base-2?",
                "diag": "base_n_blocks", "diag_title": "Converting 25₁₀ to Base-8, Base-5 & Base-2",
                "diag_data": {
                    "base": 8,
                    "powers": [["Base-8", "31₈", "#38bdf8"], ["Base-5", "100₅", "#fbbf24"], ["Base-2", "11001₂", "#4ade80"]],
                    "items": [
                        ["Base-8 (digits 0–7)", "25 = 3×8¹ + 1×8⁰ ⇒ 31", "#38bdf8"],
                        ["Base-5 (digits 0–4)", "25 = 1×5² + 0×5¹ + 0×5⁰ ⇒ 100", "#fbbf24"],
                        ["Base-2 (digits 0–1)", "25 = 16 + 8 + 1 = 1×2⁴+1×2³+0×2²+0×2¹+1×2⁰ ⇒ 11001", "#4ade80"],
                    ]
                },
                "rows": [
                    {"tag": "8 FINGERS = BASE-8", "col": "#f8fafc", "text": "With 8 fingers, we would use base-8 with digits 0–7 (powers 1, 8, 64, ...). With 5 fingers, base-5 with digits 0–4.", "speak": "In Question 4: if humans had 8 fingers, we would likely use a base-8 system with digits 0 to 7. With 5 fingers, base-5 using digits 0 to 4."},
                    {"tag": "25 IN BASE-8", "col": "#38bdf8", "text": "25 = (3) × 8¹ + (1) × 8⁰ → Base-8 representation of 25 is 31.", "speak": "Let us convert 25 to base-8: 25 equals 3 times 8 plus 1 times 1, so in base-8 it is written 31."},
                    {"tag": "25 IN BASE-5", "col": "#fde047", "text": "25 = (1) × 5² + (0) × 5¹ + (0) × 5⁰ → Base-5 representation of 25 is 100.", "speak": "In base-5: 25 equals 1 times 25 plus 0 times 5 plus 0 times 1, so it is written 100."},
                    {"tag": "25 IN BASE-2", "col": "#4ade80", "text": "25 = 16 + 8 + 1 = (1)×2⁴ + (1)×2³ + (0)×2² + (0)×2¹ + (1)×2⁰ → Base-2 representation of 25 is 11001.", "speak": "And in base-2: 25 equals 16 plus 8 plus 1, which is 1 times 2 power 4, 1 times 2 cubed, 0 fours, 0 twos, and 1 one — written 11001!"},
                ],
            },
            {
                "mode": "SUMMARY", "badge": "P. 81 SUMMARY",
                "title": "Chapter 3 Summary: Complete Revision",
                "sub": "All 7 key takeaways from Ganita Prakash Class 8 Chapter 3: A Story of Numbers.",
                "diag": "doc_3d_cards", "diag_title": "Chapter 3 Master Takeaways",
                "diag_data": {
                    "cards": [
                        {"era": "FOUNDATION", "title": "Number System, Numerals & Landmarks", "detail": "Fixed sequence (system), written symbols (numerals), and reference anchors (landmarks).", "col": "#38bdf8"},
                        {"era": "BASE & PLACE", "title": "Base-n & Positional Systems", "detail": "Landmarks as powers of n; position gives value (Mesopotamia, Maya, China, India).", "col": "#fbbf24"},
                        {"era": "INDIA'S GIFT", "title": "Hindu / Indian System & Zero (0)", "detail": "10 digits (0–9), zero as full number, universal unambiguous computation!", "col": "#4ade80"},
                    ],
                    "footer": "Class 8 Maths Chapter 3 Complete — Revise & Practice!"
                },
                "rows": [
                    {"tag": "1. SYSTEM & NUMERALS", "col": "#38bdf8", "text": "A fixed standard sequence is a number system; its written symbols are numerals; anchor points are landmark numbers.", "speak": "Let us revise the complete Chapter 3 Summary on page 81! First, a fixed standard sequence for counting is a number system, its written symbols are numerals, and reference anchors are landmark numbers."},
                    {"tag": "2. BASE & PLACE VALUE", "col": "#fde047", "text": "In a base-n system, landmarks are powers of n. When position determines the landmark, it is a place value system (Mesopotamian, Mayan, Chinese, Indian).", "speak": "Second, a system whose landmarks are powers of n is a base-n system, and using position to show those powers gives a place value system — seen in Mesopotamia, Maya, China, and India."},
                    {"tag": "3. HINDU SYSTEM", "col": "#4ade80", "text": "The Hindu (Indian / Hindu-Arabic) system with 10 digits including 0 as a number originated in India ~2000 years ago and powers the modern world!", "speak": "Third, the Hindu number system with 10 digits including zero as a full number originated in India around 2000 years ago and became one of humanity's greatest inventions. Thank you for watching!"},
                ],
            },
        ],
    },
}


async def gen_tts(text: str, out_wav: Path):
    mp3 = out_wav.with_suffix(".mp3")
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(str(mp3))
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(mp3),
            "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB:stop_periods=-1:stop_silence=0.08:stop_threshold=-45dB",
            "-ar", "48000", "-ac", "2", str(out_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    mp3.unlink(missing_ok=True)


async def build_part(part_num: int):
    p = PARTS[part_num]
    pdir = p["dir"]
    pdir.mkdir(parents=True, exist_ok=True)
    wav = pdir / "audio.wav"
    timings_path = pdir / "timings.json"

    segs = []
    t_cur = 0.0
    slides_out = []

    for s_idx, sl in enumerate(p["slides"]):
        sl_t0 = t_cur
        rows_out = []
        for r_idx, row in enumerate(sl["rows"]):
            r_wav = pdir / f"s{s_idx:02d}_r{r_idx:02d}.wav"
            await gen_tts(row["speak"], r_wav)
            d = probe_duration(r_wav)
            rows_out.append({
                "tag": row["tag"],
                "col": row["col"],
                "tagCol": row.get("tagCol", "#38bdf8"),
                "text": row["text"],
                "t0": round(t_cur, 3),
                "t1": round(t_cur + d, 3),
            })
            segs.append(r_wav)
            t_cur += d

            gap = pdir / f"s{s_idx:02d}_g{r_idx:02d}.wav"
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.30", str(gap)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            segs.append(gap)
            t_cur += 0.30

        sp = pdir / f"s{s_idx:02d}_end.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.80", str(sp)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        segs.append(sp)
        t_cur += 0.80

        slides_out.append({
            "mode": sl["mode"],
            "badge": sl["badge"],
            "title": sl["title"],
            "sub": sl["sub"],
            "diag": sl["diag"],
            "diag_title": sl.get("diag_title", ""),
            "diag_data": sl.get("diag_data", {}),
            "t0": round(sl_t0, 3),
            "t1": round(t_cur, 3),
            "rows": rows_out,
        })

    concat_txt = pdir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{x.name}'" for x in segs))
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    dur = probe_duration(wav)
    timings_path.write_text(json.dumps(slides_out, indent=2), encoding="utf-8")

    cut_mp4 = pdir / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={dur:.3f}",
            "-i", str(wav),
            "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(cut_mp4),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    story_js = make_story_js(slides_out, dur, p["title"], part_num)
    (pdir / "story.js").write_text(story_js, encoding="utf-8")

    edit_json = {
        "input": str(cut_mp4),
        "output": str(pdir / "final.mp4"),
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "style": "chalk-talk",
        "story": str(pdir / "story.js"),
        "duration": round(dur, 3),
    }
    (pdir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")
    print(f"[PART {part_num}] Built {len(slides_out)} slides, {dur:.2f}s ({dur/60:.1f} min) -> {pdir}")


async def main():
    parts = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else [1, 2, 3]
    for n in parts:
        await build_part(n)


if __name__ == "__main__":
    asyncio.run(main())
