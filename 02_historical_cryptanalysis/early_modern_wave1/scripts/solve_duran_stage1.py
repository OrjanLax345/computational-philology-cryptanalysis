import re, sys, numpy as np
from collections import Counter
from pathlib import Path

BASE = Path(".")
sys.path.insert(0, str(BASE))
from analyze_duran_and_catinat import DURAN_LINES

toks = [int(x) for ln in DURAN_LINES for x in ln.split()]
lm = np.load(BASE / "es16_lm.npz")
logp4 = lm["logp4"]

# Initial confirmed + strong candidate 1-part alphabetical assignments
# Note: all numbers ending in 0 (10, 40, 60, 80) are NULLS!
KEY = {
    # Nulls (ending in 0)
    10: "", 40: "", 60: "", 80: "",
    # A (~31-49)
    32: "a", 31: "a", 36: "al", 37: "an", 39: "ar",
    # B (~51-75)
    51: "b", 54: "ba", 56: "be", 62: "bi", 65: "bo",
    # C (~81-112)
    91: "c", 92: "ca",
    101: "ca", 102: "ce", 103: "ci", 104: "co", 105: "cu",
    # D (~149-189)
    161: "d", 162: "da", 163: "de", 164: "di", 165: "do", 167: "du",
    # E (~201-248)
    216: "e", 218: "el", 219: "el", 222: "en", 223: "er", 224: "es",
    # G (~307-311)
    307: "ga", 309: "go",
    # L (~327-370)
    327: "l", 328: "la", 329: "le", 331: "li", 332: "lo", 369: "los",
    # M (~375-399)
    375: "m", 376: "ma", 377: "me", 378: "mi", 379: "mo",
    # N (~422-453)
    422: "n", 424: "ne", 426: "no",
    # O (~473-498)
    473: "o", 477: "on", 481: "os",
    # P (~523-538)
    526: "pa", 538: "po",
    # Q (~544)
    544: "que",
    # R (~549-589)
    549: "r", 551: "re", 552: "ra",
    # S (~594-639)
    594: "s", 595: "sa", 596: "se", 597: "si", 598: "so", 599: "su",
    # T (~649-699)
    649: "t", 651: "te", 652: "ti", 653: "to", 654: "tu",
    # U/V/Y (~744-774)
    749: "y", 751: "u", 766: "v",
}

def show_decode(kmap):
    for i, ln in enumerate(DURAN_LINES, 1):
        parts = []
        for x in ln.split():
            n = int(x)
            if n in kmap:
                v = kmap[n]
                parts.append(v if v else "·")
            else:
                parts.append(f"[{n}]")
        print(f"L{i:02d}: " + " ".join(parts))

show_decode(KEY)
