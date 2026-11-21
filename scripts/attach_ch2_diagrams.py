#!/usr/bin/env python3
"""
Attach tailored animated vector diagrams (diag, diag_title, diag_data) to ALL 66 slides
of Class 8 Maths Chapter 2 (Parts 1, 2, 3) and regenerate story.js without re-running TTS.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths8_ch2_engine import make_story_js
from build_maths8_ch2_parts import PARTS

DIAGS = {
    1: [
        ("paper_fold_growth", "Paper Folding to the Moon (2⁴⁶)", {}),
        ("paper_fold_growth", "Folds 1–17 Thickness Growth", {}),
        ("fold_table_zoom", "Burj Khalifa, Planes & Mariana Trench", {}),
        ("fold_table_zoom", "1024× Growth Every 10 Folds", {}),
        ("exponent_blocks", "Base & Exponent Notation (nᵃ)", {}),
        ("exponent_blocks", "10-Fold Expression & 4+4+4 vs 4³", {"items": [["v × 2¹⁰ (10 folds)", "2¹⁰v", "#4ade80"], ["4 + 4 + 4", "3 × 4 = 12", "#38bdf8"], ["4 × 4 × 4", "4³ = 64", "#fde047"]]}),
        ("factor_tree", "Prime Factorisation Ladder: 32,400", {}),
        ("exponent_blocks", "Negative Bases & Powers of Zero", {"items": [["(-1)⁵ (odd)", "-1 (Negative)", "#fb7185"], ["(-1)⁵⁶ (even)", "+1 (Positive)", "#38bdf8"], ["(-2)⁴", "(-2)×(-2)×(-2)×(-2) = 16", "#fde047"], ["0², 0⁵, 0ⁿ", "0 (for n > 0)", "#4ade80"]]}),
        ("exponent_blocks", "Exponential Form (p. 22 Q1)", {"items": [["(i) 6×6×6×6", "6⁴", "#38bdf8"], ["(ii) y×y | (iii) b×b×b×b", "y²  |  b⁴", "#fde047"], ["(iv) 5×5×7×7×7", "5² × 7³", "#a855f7"], ["(v) 2²a² | (vi) a³c⁴d", "a³ × c⁴ × d", "#4ade80"]]}),
        ("factor_tree", "Prime Factorisation (p. 23 Q2)", {"items": [["(i) 648 = 8 × 81", "2³ × 3⁴", "#38bdf8"], ["(ii) 405 = 5 × 81", "3⁴ × 5", "#fde047"], ["(iii) 540 = 4 × 27 × 5", "2² × 3³ × 5", "#a855f7"], ["(iv) 3600 = 36 × 100", "2⁴ × 3² × 5²", "#4ade80"]]}),
        ("exponent_blocks", "Numerical Values (p. 23 Q3)", {"items": [["(i) 2×10³ | (ii) 7²×2³", "2,000  |  392", "#38bdf8"], ["(iii) 3×4⁴ | (iv) (-3)²(-5)²", "768  |  225", "#fde047"], ["(v) 3² × 10⁴", "90,000", "#a855f7"], ["(vi) (-2)⁵ × (-10)⁶", "-3,20,00,000", "#4ade80"]]}),
        ("exponent_tree_stones", "3-Way Branching Tree (3⁴ & 3⁷)", {}),
        ("law_regroup", "Product Law Regrouping (nᵃ × nᵇ = nᵃ⁺ᵇ)", {"items": [["3⁷ = (3×3) × (3×3×3×3×3)", "3² × 3⁵ = 3⁷", "#38bdf8"], ["p⁴ × p⁶", "p⁴⁺⁶ = p¹⁰", "#fde047"], ["General Law 1", "nᵃ × nᵇ = nᵃ⁺ᵇ", "#4ade80"]]}),
        ("law_regroup", "Computing via Product Law", {"items": [["(i) 2⁹ = 2⁴ × 2⁵", "16 × 32 = 512", "#38bdf8"], ["(ii) 5⁷ = 5³ × 5⁴", "125 × 625 = 78,125", "#fde047"], ["(iii) 4⁶ = 4³ × 4³", "64 × 64 = 4,096", "#4ade80"]]}),
        ("law_regroup", "Power of a Power Law ((nᵃ)ᵇ = nᵃᵇ)", {"items": [["4⁶ = 4³×4³ = 4²×4²×4²", "(4³)² = (4²)³ = 4096", "#38bdf8"], ["2¹⁰ = (2⁵) × (2⁵)", "(2⁵)² = (2²)⁵", "#fde047"], ["General Law 2", "(nᵃ)ᵇ = (nᵇ)ᵃ = nᵃᵇ", "#4ade80"]]}),
        ("law_regroup", "Power of a Power in Two Ways", {"items": [["(i) 8⁶", "(8²)³ = (8³)² = (2³)⁶", "#38bdf8"], ["(ii) 7¹⁵", "(7³)⁵ = (7⁵)³", "#fde047"], ["(iii) 9¹⁴", "(9²)⁷ = (9⁷)² = (3²)¹⁴", "#a855f7"], ["(iv) 5⁸", "(5²)⁴ = (5⁴)²", "#4ade80"]]}),
        ("pond_lotus", "Magical Pond: Day 29 (2²⁹) vs Day 30 (2³⁰)", {}),
        ("law_regroup", "Same Exponent Product Law: mᵃ × nᵃ = (mn)ᵃ", {"items": [["Doubling + Tripling", "2⁴ × 3⁴ = (2×3)⁴ = 6⁴", "#38bdf8"], ["General Law 3", "mᵃ × nᵃ = (mn)ᵃ", "#fde047"], ["Compute 2⁵ × 5⁵", "(2 × 5)⁵ = 10⁵ = 1,00,000", "#4ade80"]]}),
        ("law_regroup", "Same Exponent Quotient Law: mᵃ/nᵃ = (m/n)ᵃ", {"items": [["Expand 10⁴ / 5⁴", "(10/5)×(10/5)×(10/5)×(10/5)", "#38bdf8"], ["Simplify", "(10/5)⁴ = 2⁴ = 16", "#fde047"], ["General Law 4", "mᵃ / nᵃ = (m / n)ᵃ", "#4ade80"]]}),
        ("comb_lock", "Outfit Combinations (Estu & Roxie)", {"slots": 3, "choice": "7|2|3", "eq": "Estu: 4×3 = 12 | Roxie: 7×2×3 = 42", "note": "Multiply choices at each independent step!"}),
        ("comb_lock", "5-Digit Safe Lock (10⁵ Passwords)", {"slots": 5, "choice": "0–9", "eq": "10 × 10 × 10 × 10 × 10 = 10⁵ = 1,00,000", "note": "2-digit: 100 | 3-digit: 1,000 | 5-digit: 1,00,000"}),
        ("comb_lock", "6-Letter Lock (26⁶) & Real-World Codes", {"slots": 6, "choice": "A–Z", "eq": "26⁶ = 30,89,15,776 passwords!", "note": "Pincodes (8×10⁵) | Mobile (4×10⁹) | Vehicle Plates"}),
    ],
    2: [
        ("power_line_4_7", "Halving 2⁴ Line & Quotient Law", {"base": 4, "note": "2⁴÷2=2³ | 2⁴÷2²=2² | nᵃ÷nᵇ = nᵃ⁻ᵇ"}),
        ("power_line_4_7", "Zero Exponent (x⁰ = 1) & Why n ≠ 0", {"base": 4, "note": "2¹⁰⁰÷2²⁵ = 2⁷⁵ | x⁰ = 1 (x≠0) | 0÷0 undefined"}),
        ("power_line_4_7", "Negative Exponents & Integer Laws", {"base": 4, "note": "n⁻ᵃ = 1/nᵃ | 10³ = 1/10⁻³ | Laws hold for all Z"}),
        ("exponent_blocks", "Equivalent Forms (p. 29)", {"items": [["(i) 2⁻⁴ | (ii) 10⁻⁵", "1/2⁴  |  1/10⁵", "#38bdf8"], ["(iii) (-7)⁻²", "1 / (-7)²", "#fde047"], ["(iv) (-5)⁻³", "1 / (-5)³", "#a855f7"], ["(v) 10⁻¹⁰⁰", "1 / 10¹⁰⁰", "#4ade80"]]}),
        ("law_regroup", "Simplifying Negative Exponents (p. 29)", {"items": [["(i) 2⁻⁴×2⁷ | (ii) 3²×3⁻⁵×3⁶", "2³  |  3³", "#38bdf8"], ["(iii) p³ × p⁻¹⁰", "p⁻⁷", "#fde047"], ["(iv) 2⁴ × (-4)⁻²", "2⁴ × 2⁻⁴ = 2⁰ = 1", "#a855f7"], ["(v) 8ᵖ × 8ᵠ", "8ᵖ⁺ᵠ", "#4ade80"]]}),
        ("power_line_4_7", "Power Line for Base 4", {"base": 4, "note": "4⁷÷4⁵ = 4² (16×) | 4²÷4⁻² = 4⁴ (256× larger!)"}),
        ("power_line_4_7", "Power Line for Base 7 (Q1–Q4)", {"base": 7, "note": "2401×49=7⁶ | 49³=7⁶ | 343×2401=7⁷ | 16807÷49=7³"}),
        ("power_line_4_7", "Power Line for Base 7 (Q5–Q8)", {"base": 7, "note": "7/343=7⁻² | 16807/823543=7⁻² | 7⁶×7⁻³=7³ | 7⁻³×7⁻³=7⁻⁶"}),
        ("decimal_shift", "Expanded Form in Powers of 10", {"items": [["47561", "4×10⁴ + 7×10³ + 5×10² + 6×10¹ + 1×10⁰", "#fde047"], ["(i) 172", "(1×10²) + (7×10¹) + (2×10⁰)", "#38bdf8"], ["(ii) 5642", "(5×10³) + (6×10²) + (4×10¹) + (2×10⁰)", "#a855f7"], ["(iii) 6374", "(6×10³) + (3×10²) + (7×10¹) + (4×10⁰)", "#4ade80"]]}),
        ("decimal_shift", "Decimal Expanded Form: 561.903", {"items": [["Integer Part: 561", "(5×10²) + (6×10¹) + (1×10⁰)", "#38bdf8"], ["Decimal: .903", "(9×1/10) + (0×1/100) + (3×1/1000)", "#fde047"], ["Negative Powers", "+ (9×10⁻¹) + (0×10⁻²) + (3×10⁻³)", "#4ade80"]]}),
        ("scale_bars_10", "Cosmic Facts in Scientific Form", {"items": [["Sun–Galaxy", "3 × 10²⁰ m (20 zeroes)", "#38bdf8"], ["Milky Way Stars", "1 × 10¹¹ stars (11 zeroes)", "#fde047"], ["Mass of Earth", "5.976 × 10²⁴ kg", "#4ade80"]]}),
        ("decimal_shift", "Standard Form: Exponent vs Coefficient", {"items": [["Standard Form", "x × 10ʸ  where  1 ≤ x < 10", "#fde047"], ["Mumbai: 2 × 10⁷", "y=7→8 jumps 10× (2 Cr → 20 Cr!)", "#38bdf8"], ["Precision", "1.42×10⁵ (3 digits) vs 1.4×10⁵ (2 digits)", "#4ade80"]]}),
        ("sci_notation_line", "Sun–Earth–Saturn–Uranus Number Line", {}),
        ("decimal_shift", "Standard Form Practice (p. 32)", {"items": [["(i) 59,853", "5.9853 × 10⁴  (4 places left)", "#38bdf8"], ["(ii) 65,950", "6.595 × 10⁴  (4 places left)", "#fde047"], ["(iii) 34,30,000", "3.43 × 10⁶  (6 places left)", "#a855f7"], ["(iv) 70,04,00,00,000", "7.004 × 10¹⁰  (10 places left)", "#4ade80"]]}),
        ("tulabhara_scale", "Tulābhāra: Jaggery & Wheat", {"rhs": "45 kg Jaggery", "line1": "Jaggery: 45×70 = ₹3,150 | Wheat: 50×50 = ₹2,500", "line2": "Relate quantities → Assume → Compute"}),
        ("tulabhara_scale", "1-Rupee Coins for Roxie's Weight", {"rhs": "15,000 Coins", "line1": "45,000 g ÷ 3 g/coin ≈ 15,000 ₹1 coins", "line2": "Guess → Relate → Assume → Compute"}),
        ("tulabhara_scale", "Coins, Annadāna & Pādayātra (400 km)", {"rhs": "₹5 / ₹10 / Meals", "line1": "7,500 ₹5 coins (₹37,500) | 45,000 ₹10 notes", "line2": "300 notebooks | 400 meals | 400 km ≈ 16 days"}),
        ("linear_vs_exp", "Linear Ladder vs Exponential Folds", {}),
        ("scale_bars_10", "Scale of Life: 10⁰ to 10⁹", {"items": [["10⁰ – 10²", "2 Rhinos | 42 Gibbons | 242 Kakapo", "#94a3b8"], ["10³ – 10⁴", "<3000 Komodo | 1.7×10⁴ Maned Wolves", "#38bdf8"], ["10⁵ – 10⁷", "4.15L Elephants | 5M Alligators | 58M Horses", "#fbbf24"], ["10⁸ – 10⁹", "2×10⁸ Buffaloes | 1.3×10⁹ Starlings | 8.2×10⁹ Humans", "#4ade80"]]}),
        ("scale_bars_10", "Cosmic & Earthly Scale: 10¹⁰ to 10²⁵", {"items": [["8×10⁹ ÷ 4×10⁵", "2 × 10⁴ = 20,000 people/elephant", "#fde047"], ["10¹⁰ – 10¹⁴", "3.3×10¹⁰ Chickens | 3×10¹² Trees | 1.1×10¹⁴ Mosquitoes", "#38bdf8"], ["10¹⁶ – 10²¹", "2×10¹⁶ Ants | 10²¹ Grains of Sand", "#a855f7"], ["10²³ – 10²⁵", "2×10²³ Stars | 2×10²⁵ Water Drops", "#4ade80"]]}),
        ("scale_bars_10", "Scientific Notation Ratios (p. 38 i–ii)", {"items": [["(i) Ants / Human", "(2 × 10¹⁶) ÷ (8 × 10⁹)", "#38bdf8"], ["(i) Result", "0.25 × 10⁷ = 2.5 × 10⁶ ants/human", "#4ade80"], ["(ii) Starling Flocks", "(1.3 × 10⁹) ÷ 10⁴", "#fde047"], ["(ii) Result", "1.3 × 10⁵ flocks", "#4ade80"]]}),
        ("scale_bars_10", "Scientific Notation (p. 39 iii–iv)", {"items": [["(iii) All Leaves", "(3 × 10¹²) × 10⁴ = 3 × 10¹⁶ leaves", "#38bdf8"], ["(iv) Moon in cm", "3,84,400 km = 3.844 × 10¹⁰ cm", "#fde047"], ["(iv) Sheet = 10⁻³ cm", "(3.844 × 10¹⁰) ÷ 10⁻³ = 3.844 × 10¹³ sheets", "#4ade80"]]}),
    ],
    3: [
        ("time_scale_10", "Age in Days, Hours & Million Seconds", {"items": [["Roxie (4840 d)", "4840 × 24 = 1,16,160 hours", "#38bdf8"], ["69,70,710...", "Age in minutes (≈ 13.26 yrs)", "#fde047"], ["Estu (4070 d)", "≈ 11 years 55 days old", "#a855f7"], ["10⁶ Seconds", "10⁶ ÷ 86,400 ≈ 12 days old!", "#4ade80"]]}),
        ("time_scale_10", "Powers of 10 in Time (10⁰–10⁴ s)", {"items": [["10⁰ s (1 s)", "Ball thrown up falls back", "#94a3b8"], ["10¹ s (10 s)", "Blood circulation (10–20 s)", "#38bdf8"], ["10² s (≈1.6 m)", "Sunlight Earth–Sun (5×10² s)", "#fde047"], ["10³–10⁴ s", "Satellite (5.5×10³ s) | Mayfly (9×10⁴ s)", "#4ade80"]]}),
        ("time_scale_10", "Powers of 10 in Time (10⁵–10⁹ s)", {"items": [["10⁵ s (1.16 d)", "2-day train trip = 1.728 × 10⁵ s", "#38bdf8"], ["10⁶ s (11.6 d)", "15-day break = 1.3 × 10⁶ s", "#fde047"], ["10⁷ s (3.8 mo)", "Mangalyaan to Mars (2.65×10⁷ s)", "#a855f7"], ["10⁸–10⁹ s", "Dog life | Halley's Comet (2.4×10⁹ s)", "#4ade80"]]}),
        ("time_scale_10", "Deep Time (10¹⁰–10¹⁷ s)", {"items": [["10¹⁰–10¹² s", "Chola (3×10¹⁰) | Tree | Homo sapiens", "#38bdf8"], ["Terror Bird (15M yr)", "≈ 4.7 × 10¹⁴ seconds", "#fde047"], ["Land Plants (470M yr)", "≈ 1.48 × 10¹⁶ seconds", "#a855f7"], ["10¹⁷ s", "Earth 4.5B yr | Universe 13.8B yr", "#4ade80"]]}),
        ("time_scale_10", "Try This (p. 42): Stars & Earth's Water", {"items": [["(i) Count Stars", "2×10²³ stars @ 1/s = 2.0 × 10²³ s", "#38bdf8"], ["Water Volume", "(2×10²⁵ drops) ÷ 16 = 1.25 × 10²⁴ ml", "#fde047"], ["200 ml Glasses", "(1.25×10²⁴) ÷ 200 = 6.25 × 10²¹ glasses", "#a855f7"], ["(ii) @ 10 s/glass", "6.25×10²¹ × 10 = 6.25 × 10²² s!", "#4ade80"]]}),
        ("history_systems", "Ancient Indian Powers (10⁵³ to 10¹⁴⁰)", {}),
        ("history_systems", "Indian vs International Systems & Currency", {"items": [["Indian (×100)", "Lakh(10⁵) → Crore(10⁷) → ... → Maha Shankh(10¹⁹)", "#38bdf8"], ["Intl (×1000)", "Million(10⁶) → Billion(10⁹) → Decillion(10³³)", "#fde047"], ["Googol", "10¹⁰⁰  |  Googolplex = 10^googol", "#a855f7"], ["Banknotes", "Hungary 10²¹ pengő | Zimbabwe 10¹⁴ $", "#4ade80"]]}),
        ("units_cycle", "Units Digit Cycle of Powers of 2 (Q1)", {}),
        ("exponent_blocks", "Bottles After 40 Days (Q2)", {"items": [["1 Container", "5 bottles", "#38bdf8"], ["40 Days", "40 containers", "#fde047"], ["Total Bottles", "5 × 40 = 200 = 2 × 10²", "#4ade80"]]}),
        ("factor_tree", "Product of Powers in 3 Ways (Q3)", {"items": [["(i) 64³ = 2¹⁸", "2¹⁰×2⁸ | 4⁵×4⁴ | 8³×8³", "#38bdf8"], ["(ii) 192⁸ = 2⁴⁸×3⁸", "2⁴⁸×3⁸ | 2⁴⁰×2⁸×3⁸ | 2⁴⁰×6⁸", "#fde047"], ["(iii) 32⁻⁵ = 2⁻²⁵", "2⁻¹⁰×2⁻¹⁵ | 2⁻⁵×2⁻²⁰ | 4⁻¹²×2⁻¹", "#4ade80"]]}),
        ("venn_sq_cube", "Always / Sometimes / Never True (Q4)", {}),
        ("law_regroup", "Simplifying Exponential Forms (Q5)", {"items": [["(i) 10⁻²×10⁻⁵ | (ii) 5⁷÷5⁴", "10⁻⁷  |  5³", "#38bdf8"], ["(iii) 9⁻⁷÷9⁴ | (iv) (13⁻²)⁻³", "9⁻¹¹  |  13⁶", "#fde047"], ["(v) m⁵n¹²(mn)⁹", "m⁵⁺⁹ n¹²⁺⁹ = m¹⁴n²¹", "#4ade80"]]}),
        ("decimal_shift", "Decimal Squares from 12² = 144 (Q6)", {"items": [["(i) (1.2)²", "144 × 10⁻² = 1.44", "#38bdf8"], ["(ii) (0.12)²", "144 × 10⁻⁴ = 0.0144", "#fde047"], ["(iii) (0.012)²", "144 × 10⁻⁶ = 0.000144", "#a855f7"], ["(iv) (120)²", "144 × 10² = 14,400", "#4ade80"]]}),
        ("factor_tree", "Matching Prime Factorisations (Q7)", {"items": [["2⁴ × 3⁶", "2⁴ × 3⁶  (Match!)", "#4ade80"], ["6⁴ × 3² = (2×3)⁴×3²", "2⁴ × 3⁶  (Match!)", "#4ade80"], ["18² × 6² = (2×3²)²(2×3)²", "2⁴ × 3⁶  (Match!)", "#4ade80"], ["6¹⁰  |  6²⁴", "2¹⁰×3¹⁰  |  2²⁴×3²⁴ (No)", "#fb7185"]]}),
        ("exponent_blocks", "Identify the Greater Number (Q8)", {"items": [["(i) 4³ vs 3⁴", "64 vs 81 → 3⁴ is greater", "#38bdf8"], ["(ii) 2⁸ vs 8²", "256 vs 64 → 2⁸ is greater", "#fde047"], ["(iii) 100² vs 2¹⁰⁰", "10⁴ vs 2¹⁰⁰ (> 2¹⁴=16384) → 2¹⁰⁰!", "#4ade80"]]}),
        ("comb_lock", "10-Digit Dairy ID Codes (Q9)", {"slots": 10, "choice": "0–9", "eq": "10¹⁰ = 10 Billion ≥ 8.5 Billion!", "note": "10⁹ = 1B (too small) → Need at least 10 digits!"}),
        ("venn_sq_cube", "Both Squares & Cubes: n⁶ (Q10)", {}),
        ("comb_lock", "Alphanumeric Locker Passcodes (Q11)", {"slots": 5, "choice": "36", "eq": "36⁵ = 6,04,66,176 codes", "note": "26 letters (A–Z) + 10 digits (0–9) = 36 choices/slot"}),
        ("exponent_blocks", "Sheep + Goats Population (Q12)", {"items": [["Sheep + Goats", "10⁹ + 10⁹", "#38bdf8"], ["Combined", "2 × 10⁹", "#4ade80"], ["Trap to Avoid", "NOT 10¹⁸ and NOT 20⁹!", "#fb7185"]]}),
        ("scale_bars_10", "World-Scale Calculations (Q13)", {"items": [["(i) Clothing", "8.2×10⁹ × 30 = 2.46 × 10¹¹", "#38bdf8"], ["(ii) Honeybees", "10⁸ × 50,000 = 5.0 × 10¹²", "#fde047"], ["(iii) Bacteria", "38×10¹² × 8.2×10⁹ = 3.116 × 10²³", "#a855f7"], ["(iv) Eating Time", "3600×365×70 = 9.198 × 10⁷ s", "#4ade80"]]}),
        ("time_scale_10", "1 Arab / 1 Billion Seconds Ago (Q14)", {"items": [["1 Billion Seconds", "10⁹ seconds", "#38bdf8"], ["In Days", "10⁹ ÷ 86,400 ≈ 11,574 days", "#fde047"], ["In Years", "11,574 ÷ 365.25 ≈ 31.7 years ago", "#4ade80"]]}),
        ("puzzle_compare", "Puzzle Time: Tremendous in Ten!", {}),
    ],
}

for n in (1, 2, 3):
    pdir = PARTS[n]["dir"]
    tpath = pdir / "timings.json"
    slides = json.loads(tpath.read_text(encoding="utf-8"))
    assert len(slides) == len(DIAGS[n]) == 22, f"Part {n} mismatch"
    for idx, sl in enumerate(slides):
        d, dtitle, ddata = DIAGS[n][idx]
        sl["diag"] = d
        sl["diag_title"] = dtitle
        sl["diag_data"] = ddata
    tpath.write_text(json.dumps(slides, indent=2, ensure_ascii=False), encoding="utf-8")
    dur = json.loads((pdir / "edit.json").read_text(encoding="utf-8"))["duration"]
    (pdir / "story.js").write_text(make_story_js(slides, dur, PARTS[n]["title"], n), encoding="utf-8")
    print(f"[PART {n}] Attached 22 animated diagrams & regenerated story.js")
