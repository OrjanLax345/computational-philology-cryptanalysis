#!/usr/bin/env python3
"""Build pixel-verified Cat #352 (Sir Edward Hyde -> Good Mr. Mills, 1 Nov 1659) dataset."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

SCREENSHOT_META = [
    ("Skärmbild (1365).png", 239703, "f57ab4b2306e6b08897dd9e920bc7a971698774d7f5a378a3f37a8f8a1bcec3b"),
    ("Skärmbild (1366).png", 167313, "490dd1ae021e570f68580b840a49568c2b6418cde6cca8801010bfec5443e925"),
    ("Skärmbild (1367).png", 197837, "6b5a89b8f451511c8f4fb5db8221c297d6d9deff3e32f8bef5f0049c9fb21622"),
]

OPENING_CLEAR = (
    "I Received not yours of the 26th, if sent, until the 28th of the last; but it was most welcome to me, "
    "as are all, that come from you, and any of my friends with you. I kindly thank you for your friendly care "
    "of my business in chancery, and desire you, that my answer to the bill put into that court against me, "
    "may be as full, and as warily drawn, as may be, and that there may be a dedimus potestatem sent over hither "
    "to some English merchants, how to take my answer. I can add little to the former directions I sent you "
    "concerning it; only I pray, let what is contained in the little note inclosed be fully expressed. I have "
    "gotten your countryman to put it into his cypher, which he hath with [Page 776] honest Tom. S. Your cousin "
    "Ch. Stuart follows his business close, and is in hopes to bring it to a good issue, his two cousins being "
    "resolved to stick close to him in his honest cause. As for news, we hear peace between France and Spain is "
    "now fully perfected. I pray let me hear how my business proceeds in chancery, and continue your care thereof, "
    "as I remain unalterably, &c."
)

INTRO_LINES = [
    "I pray direct 966 232 to 925 794 920 932.",
    "925 774 101 953 18 am 404 583 891 923 12 419 14 16 47 you may use 499 368 10 469 601 848 628 or the 890 800 37 that 691 5 772 25 as 670.",
]

# All 39 pixel-verified directory entries (from BHO Thurloe VII pp. 775-776)
ENTRIES = [
    {"idx":  1, "codes": [220, 101, 25, 12, 741, 8], "name": "Mr. Perkins.", "has_mr": True},
    {"idx":  2, "codes": [670, 333, 159],           "name": "Mr. Tush.",    "has_mr": True},
    {"idx":  3, "codes": [773, 15, 772, 25],        "name": "Mr. Craft.",   "has_mr": True},
    {"idx":  4, "codes": [264, 491],                "name": "Mr. Knots.",   "has_mr": True},
    {"idx":  5, "codes": [724, 890, 863, 19],       "name": "Mr. Botts.",   "has_mr": True},
    {"idx":  6, "codes": [670, 295],                "name": "Mr. Dantrey.", "has_mr": True},
    {"idx":  7, "codes": [670, 60, 101],            "name": "Mr. Harle.",   "has_mr": True},
    {"idx":  8, "codes": [141, 332],                "name": "Flamton.",     "has_mr": False},
    {"idx":  9, "codes": [154, 671],                "name": "Bruton.",      "has_mr": False},
    {"idx": 10, "codes": [384, 641],                "name": "Barton.",      "has_mr": False},
    {"idx": 11, "codes": [101, 933, 811],           "name": "Mr. Carle.",   "has_mr": True},
    {"idx": 12, "codes": [670, 311],                "name": "Mr. Fuller.",  "has_mr": True},
    {"idx": 13, "codes": [896, 36],                 "name": "Mr. Sharpe.",  "has_mr": True},
    {"idx": 14, "codes": [237, 406],                "name": "Mr. Popple.",  "has_mr": True},
    {"idx": 15, "codes": [670, 220],                "name": "Mr. Hespin.",  "has_mr": True},
    {"idx": 16, "codes": [156, 409],                "name": "Bobley.",      "has_mr": False},
    {"idx": 17, "codes": [280, 491],                "name": "Mr. Suson.",   "has_mr": True},
    {"idx": 18, "codes": [194, 332],                "name": "Mr. Bring.",   "has_mr": True},
    {"idx": 19, "codes": [544, 467],                "name": "Mr. Day.",     "has_mr": True},
    {"idx": 20, "codes": [175, 336],                "name": "Mr. Cauton.",  "has_mr": True},
    {"idx": 21, "codes": [224, 333],                "name": "Mr. Bright.",  "has_mr": True},
    {"idx": 22, "codes": [267, 660],                "name": "Mr. Yole.",    "has_mr": True},
    {"idx": 23, "codes": [281, 650],                "name": "Mr. Rower.",   "has_mr": True},
    {"idx": 24, "codes": [193, 450],                "name": "Mr. Brave.",   "has_mr": True},
    {"idx": 25, "codes": [106, 431],                "name": "Mr. Prag.",    "has_mr": True},
    {"idx": 26, "codes": [484, 182],                "name": "Manton.",      "has_mr": False},
    {"idx": 27, "codes": [394, 467],                "name": "Mr. Switon.",  "has_mr": True},
    {"idx": 28, "codes": [239, 451],                "name": "Mr. Clun.",    "has_mr": True},
    {"idx": 29, "codes": [207, 407],                "name": "Cotton.",      "has_mr": False},
    {"idx": 30, "codes": [242, 479],                "name": "Mr. Lark.",    "has_mr": True},
    {"idx": 31, "codes": [599, 5, 769, 740],        "name": "Mr. Chance.",  "has_mr": True},
    {"idx": 32, "codes": [125, 101, 331],           "name": "Dorme.",       "has_mr": False},
    {"idx": 33, "codes": [336, 249],                "name": "Mr. Shent.",   "has_mr": True},
    {"idx": 34, "codes": [526, 492],                "name": "Bosrey.",      "has_mr": False},
    {"idx": 35, "codes": [369, 451],                "name": "Mr. Payne.",   "has_mr": True},
    {"idx": 36, "codes": [325, 337],                "name": "Mr. Bray.",    "has_mr": True},
    {"idx": 37, "codes": [867, 863, 598],           "name": "Mr. Frith.",   "has_mr": True},
    {"idx": 38, "codes": [101, 953, 740],           "name": "Mr. Frith.",   "has_mr": True},
    {"idx": 39, "codes": [9, 20, 23, 12, 772, 25],  "name": "Mr. Holt.",    "has_mr": True},
]

CLOSING_CLEAR = (
    "Sir, The fear I apprehend of interception for this letter (wherein I send you a cypher) hinders me at present "
    "to write to you of any thing, other than to intreat you to send me a punctual account of the transactions of "
    "affairs there, the success of both the armies, with your own opinion of their settlement in the future. "
    "Send me Monck's declaration, with a list of the chiefest men, that stick to him, and of such towns, as he took, "
    "or declare for him, in England."
)

# Collect all numeric tokens
intro_nums = [int(x) for ln in INTRO_LINES for x in re.findall(r"\b\d+\b", ln)]
entry_nums = [c for e in ENTRIES for c in e["codes"]]
all_nums = intro_nums + entry_nums
cnt = Counter(all_nums)

low = [x for x in all_nums if x < 100]
high = [x for x in all_nums if x >= 100]

# Repeated numbers
repeats = {str(k): v for k, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])) if v >= 2}

# Check 2-token pairs in directory (exact 2-code entries!)
two_tok = [e for e in ENTRIES if len(e["codes"]) == 2]
pos0_vals = [e["codes"][0] for e in two_tok]
pos1_vals = [e["codes"][1] for e in two_tok]

print(f"=== CAT #352 INVENTORY ===")
print(f"Intro nums: {len(intro_nums)} | Directory entries: {len(ENTRIES)} ({sum(1 for e in ENTRIES if e['has_mr'])} with 'Mr.', {sum(1 for e in ENTRIES if not e['has_mr'])} bare) | Dir nums: {len(entry_nums)}")
print(f"Total nums: {len(all_nums)} | Unique: {len(cnt)} | Min..Max: {min(all_nums)}..{max(all_nums)}")
print(f"Low (<100): N={len(low)}, S={len(set(low))}, vals={sorted(set(low))}")
print(f"High (>=100): N={len(high)}, S={len(set(high))}, min..max={min(high)}..{max(high)}")
print(f"Repeated numbers ({len(repeats)}):", repeats)
print(f"\n2-code entries: {len(two_tok)}/39")
print(f"  pos0 repeated: {[(k, v) for k, v in Counter(pos0_vals).most_common() if v >= 2]}")
print(f"  pos1 repeated: {[(k, v) for k, v in Counter(pos1_vals).most_common() if v >= 2]}")
print(f"  pos0 range: {min(pos0_vals)}..{max(pos0_vals)} (mean={sum(pos0_vals)/len(pos0_vals):.1f})")
print(f"  pos1 range: {min(pos1_vals)}..{max(pos1_vals)} (mean={sum(pos1_vals)/len(pos1_vals):.1f})")
print(f"  pos0 < pos1: {sum(1 for a, b in zip(pos0_vals, pos1_vals) if a < b)}/{len(two_tok)}")
# Look closely at the 2-code entries whose pos1 is in {332, 333, 336, 337, 450, 451, 467, 479, 491, 492}!
print("\n=== ALL 2-CODE ENTRIES SORTED BY pos1 (LOOK FOR CLUSTERED SECOND WORDS!) ===")
for e in sorted(two_tok, key=lambda x: (x["codes"][1], x["codes"][0])):
    print(f"  {e['codes'][0]:3d} {e['codes'][1]:3d}  {e['name']:14s}  (idx={e['idx']:2d})")

# Check monotonicity of pos0 or pos1 vs cover-name alphabet!
print("\n=== CHECK IF cover-name FIRST LETTER IS ALPHABETICAL / ORDERED? ===")
print("  Cover-names in order:", [e["name"].replace("Mr. ","").rstrip(".") for e in ENTRIES])

out = {
    "catalogue_id": 352,
    "cryptoole_id": "XX1659-1",
    "source": "Thurloe State Papers, Vol. VII, pp. 775-776 (BHO: british-history.ac.uk/thurloe-papers/vol7/pp771-781#h3-s5)",
    "date": "1659-11-01",
    "sender": "Sir Edward Hyde",
    "recipient": "Good Mr. Mills (and loving Freind)",
    "provenance": "In the possession of Joseph Jekyll, esq;",
    "screenshots_local_only": [
        {"file": f, "bytes": b, "sha256": h} for f, b, h in SCREENSHOT_META
    ],
    "opening_clear": OPENING_CLEAR,
    "intro_cipher_lines": INTRO_LINES,
    "directory_entries": ENTRIES,
    "closing_clear": CLOSING_CLEAR,
    "stats": {
        "N_total_tokens": len(all_nums),
        "N_intro_tokens": len(intro_nums),
        "N_directory_tokens": len(entry_nums),
        "N_directory_entries": len(ENTRIES),
        "N_entries_with_Mr": sum(1 for e in ENTRIES if e["has_mr"]),
        "N_entries_bare": sum(1 for e in ENTRIES if not e["has_mr"]),
        "S_unique": len(cnt),
        "range": f"{min(all_nums)}..{max(all_nums)}",
        "low_lt100_N": len(low),
        "low_lt100_S": len(set(low)),
        "low_lt100_unique": sorted(set(low)),
        "high_ge100_N": len(high),
        "high_ge100_S": len(set(high)),
        "repeated_codes": repeats,
        "two_code_entries_count": len(two_tok),
        "two_code_pos0_lt_pos1": f"{sum(1 for a, b in zip(pos0_vals, pos1_vals) if a < b)}/{len(two_tok)}",
    },
}
(HERE / "hyde1659_verified.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"\nWROTE hyde1659_verified.json")
