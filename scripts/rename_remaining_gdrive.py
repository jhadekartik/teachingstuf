import sys
from pathlib import Path
ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
sys.path.insert(0, str(ROOT / "scripts"))
from gdrive_upload import get_service

svc = get_service()

renames = [
    ("15qQoZKYv702gmfxHwHmliLG9Kek4YSS_", "Class8_Part2_Ch7_Part5_Area_1080p.mp4"),
    ("1jKpOOzQQXaQypesKFqxgPRu9xWakDJZe", "Class8_Part2_Ch7_Part4_Area_1080p.mp4"),
    ("18ePAMEz_wjVpT7l7tuswivM78reTcu3-", "Class8_Part2_Ch7_Part3_Area_1080p.mp4"),
    ("1AjxXtBHRSf1CL4btGptoJkmc5mTHs1x1", "Class8_Part2_Ch7_Part2_Area_1080p.mp4"),
    ("1uOJJgTkogQJbtnoHqVNM2fNVTc9I8oGP", "Class8_Part2_Ch7_Part1_Area_1080p.mp4"),
    ("11GkXaU2jOrx0c7LirdAgxLEp9T068Lef", "Class8_Part2_Ch7_Area_Full_1080p.mp4"),
    ("1rcWIBefuMw051mGFgRCHPzy6MmTZLHQi", "Class8_Part2_Ch6_AlgebraPlay_1080p.mp4"),
    ("11p3pPIJs05fBrmReBpWxEeHg6BsKrcNz", "Class8_Part2_Ch5_TalesByDotsAndLines_1080p.mp4"),
    ("1ld6zafWd6IsPC7ONJDrY6vCMVXIlNQMq", "Class8_Part2_Ch4_GeometricThemes_1080p.mp4"),
    ("1Vsp0p3v47tC-OHcxdFfKkURP7l85ZNG0", "Class9_Maths_Ch9_Propositions_1080p.mp4"),
    ("1oWCG2LFDVwfrZeoPSM8O5c7hXlhoYM6V", "Class9_Maths_Ch8_Sequences_1080p.mp4"),
    ("1RNGRMOkUifq447lf2zBGisjLZPuPB1S2", "Class9_Maths_Ch2_Short_LinearPolynomials.mp4"),
]

for fid, new_name in renames:
    try:
        svc.files().update(fileId=fid, body={"name": new_name}, fields="id, name").execute()
        print(f"Renamed {fid} -> {new_name}")
    except Exception as e:
        print(f"Error {fid}: {e}")

print("Done renaming all remaining generic files!")
