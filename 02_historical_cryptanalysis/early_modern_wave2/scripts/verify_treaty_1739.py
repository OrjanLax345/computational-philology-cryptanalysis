import json, numpy as np
from pathlib import Path

BASE = Path(r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\early_modern_wave2")
lm = np.load(BASE / "lms" / "la_lm.npz")
logp4 = lm["logp4"]

# Complete 22-letter 1739 Secret Latin Treaty Reversed-Block Key (R0003582_00287-00293)
# A-F reversed: 15=A, 14=B, 13=C, 12=D, 11=E, 10=F
# G-L forward:  16=G, 17=H, 18=I, 19=K, 20=L, 21=X
# M-U reversed: 30=M, 29=N, 28=O, 27=P, 26=Q, 25=R, 24=S, 23=T, 22=U/V
# Extra:        40=Z
KEY = {
    15: "A", 14: "B", 13: "C", 12: "D", 11: "E", 10: "F",
    16: "G", 17: "H", 18: "I", 19: "K", 20: "L", 21: "X",
    30: "M", 29: "N", 28: "O", 27: "P", 26: "Q", 25: "R", 24: "S", 23: "T", 22: "U",
    40: "Z",
}
INV_KEY = {v: k for k, v in KEY.items()}

def verify_latin(name, lines):
    tokens = []
    dec_lines = []
    for i, line in enumerate(lines, 1):
        words = [w.strip().split() for w in line.split("  ") if w.strip()]
        dw = []
        for w in words:
            nums = [int(x) for x in w]
            tokens.extend(nums)
            dw.append("".join(KEY[n] for n in nums))
        dec_lines.append(" ".join(dw))
        print(f"  L{i:02d}: {' '.join(dw)}")
    plain = "".join(KEY[t] for t in tokens)
    re_enc = [INV_KEY[ch] for ch in plain]
    exact = (re_enc == tokens)
    norm = plain.lower().replace("j", "i").replace("v", "u")
    arr = np.frombuffer(norm.encode("ascii"), dtype=np.uint8) - ord("a")
    ix = arr[:-3].astype(np.int32)*17576 + arr[1:-2].astype(np.int32)*676 + arr[2:-1].astype(np.int32)*26 + arr[3:]
    real_q4 = float(logp4[ix].mean())
    rng = np.random.default_rng(42)
    perms = np.empty(1000, dtype=np.float64)
    for k in range(1000):
        p = rng.permutation(arr)
        pix = p[:-3].astype(np.int32)*17576 + p[1:-2].astype(np.int32)*676 + p[2:-1].astype(np.int32)*26 + p[3:]
        perms[k] = float(logp4[pix].mean())
    mu, sd = float(perms.mean()), float(perms.std())
    z = (real_q4 - mu) / sd
    print(f"=== {name} ===")
    print(f"Tokens: {len(tokens)}, Exact 100% Re-enc: {exact}")
    print(f"Latin 4-gram LM: real={real_q4:.4f}/char | perm={mu:.4f} +/- {sd:.4f} (N=1000) | z={z:+.2f} sigma\n")
    return {
        "name": name,
        "token_count": len(tokens),
        "exact_reencryption": exact,
        "q4_per_char": round(real_q4, 4),
        "perm_mu": round(mu, 4),
        "perm_sd": round(sd, 4),
        "perm_n": 1000,
        "z_score": round(z, 2),
        "decoded_lines": dec_lines,
        "tokens": tokens,
    }

# R0003582_00288 Left: Preamble ending + Article 1 (ART: PRIMUS) — visually transcribed from 288_L_art1.jpg!
# Note: L4 has scribe's own superscript insertion (25 18) = RI above "12 11 13 22 30" -> FRI-DE-RI-CUM!
# Note: L10 has scribe's "22 11 25 11" (VERE -> VERA)
LINES_288L = [
    "15 25 23 18 13 22 20 28 24  24 11 26 22 11 29 23 11 24  13 28 29 13 20 22",
    "12 11 25 11  24 23 15 23 22 18 30 22 24  15 25 23  27 25 18 30 22 24",
    "18 29 23 11 25  24 11 25  11 23  27 28 23 11 29 23  25 11 16 11 30  10 25 18",
    "12 11 25 18 13 22 30  25 11 16 29 22 30 26 22 11  24 22 11 13 18 15 11  11 23",
    "24 11 25  15 13  27 28 23 11 29 23  24 22 20 23 15 29  30 15 17 30 28",
    "22 12  19 15 29  18 30 27 11 25 15 23 28 25 11 30  23 22 25 13 15",
    "25 22 30  15 23 26 22 11  27 25 15 11 10 22 20 16 18 12 15 30",
    "27 28 25 23 15 30  28 23 23 28 30 15 29 29 18 13 15 30  15 30 18",
    "13 18 23 18 15  26 22 15 11  17 22 18 22 24 26 22 11  10 22 18 23",
    "22 11 25 11  13 28 29 24 23 15 29 23 11 25  11 23  27 11 25 27 11 23 22 28",
    "13 28 29 23 18 29 22 15 14 18 23 22 25  18 23 15 26 22 11  27 25 28",
    "30 18 23 23 22 29 23  24 11 25  13 28 29 10 28 11 12 11 25 15 23 15 11",
    "15 30 14 15 11  27 15 25 23 11 24  24 18 29 13 11 25 11  11 23  10 18 25 30 18",
    "23 11 25  24 11  13 28 25 12 18 24 11 30 27 11 25  13 22 25 15 11 26 22 11",
]

# R0003582_00293 Left + Right (with scribe's own superscript (29) insertion in SPONDEMUS and (28) in MAIOREM)
LINES_293 = [
    "12 11 30 26 22 11  12 30 30 22 29 18 23 15 23 18 14 22 24  10 25 22",
    "15 29 23 22 25",
    "17 22 18 22 24  18 29 18 23 18  10 28 11 12 11 25 18 24  23 25 15",
    "13 23 15 23 22 24  13 15 27 18 23 22 20 15 23 18 28 29 18  24 11 23",
    "25 15 23 18 10 18 13 15 23 18 28 29 18 24  18 29 23 25 15  26 22 15",
    "23 22 28 25  30 11 29 24 11 24  15 22 23  13 18 23 18 22 24  13 28 29",
    "24 23 15 29 23 18 29 28 27 28 20 18  10 18 11 25 18  27 11 25 30 22",
    "23 15 23 18 28 29 11 30  15 23 26 22 11  17 22 18 22 24  12 11",
    "10 11 29 24 18 22 18  10 28 11 12 11 25 18 24  23 25 15 13 23 15 23 22 30",
    "18 30 27 11 25 18 28  25 22 24 24 18 15 11  15 30 18 13 15 14 18 20 18",
    "23 11 25  24 18 16 29 18 10 18 13 15 25 11  24 27 28 29 12 11 30 22 24",
    "18 29  26 22 28 25 22 30  30 15 18 28 25 11 30  10 18 12 11 30  29 28 24  18 29",
    "10 25 15 24 13 25 18 27 23 18  24 11 25 11 29 18 24  25 11 16 18 24  24 22 11",
    "13 18 15 11  15 12  27 25 15 11 10 22 20 16 18 12 15 30  27 28 25 23 15 30",
    "15 14 20 11 16 15 23 18  11 21 23 25 15 28 25 12 18 29 15 25 18 18  15 13",
    "27 20 11 29 18 27 28 23 11 29 23 18 15 25 18 18  18 22 21 23 15  27 20 11",
    "29 15 30  10 15 13 22 20 23 15 23 11 30  29 28 24 23 25 15 30  24 18",
    "16 18 20 20 22 30  11 23  24 22 14 24 13 25 18 27 23 18 28 29 11 30",
    "29 28 24 23 25 15 30  15 27 27 28 24 22 18 30 22 24  11 23  13 28 29",
    "23 25 15  11 21 11 30 27 20 15 25 11  23 22 25 13 18 13 28  18 12 18 28",
    "30 15 23 11  24 13 25 18 27 23 22 30  11 23  15  30 15 16 29 18 10 18",
    "13 28  11 23  11 21 11 20 20 11 29 23 18 24 24 18 30 28  18 30 27 11 25 18 18",
    "28 23 23 28 30 15 29 29 18 13 18  24 22 27 25 11 30 28  22 18 11 40 18 25 18 28",
    "22 18 25 23 22 23 11  27 20 11 29 15 11  27 25 28 30 22 29 11 25 11  24 22 28",
    "10 15 13 22 20 23 15 23 18 24  24 22 14 24 13 25 18 27 23 22 30  11 23",
    "24 18 16 18 20 20 15 23 22 30  27 11 25 30 22 23 15 22 18 30 22 24",
    "13 23  27 25 15 11 10 22 20 16 18 12 15 11  27 28 25 23 15 11  28 23 23 28",
    "30 15 29 29 18 13 15 11  30 18 29 18 24 23 25 18 24  23 25 15 12 18",
    "12 18 30 22 24  14 28 29 24 23 15 29 23 18 29 28 27 28 20 18  12 18 11",
    "30 11 29 24 18 24  12 11 13 11 30 14 25 18 24  15 29 29 28  24 15 20 22 15",
    "23 28 25 18 24",
]

verify_latin("R0003582_00288 Left (Article 1 — Frederick I & Sultan Mahmud Khan)", LINES_288L)
verify_latin("R0003582_00293 Left+Right (Ratification & Signature Clause, Dec 1739)", LINES_293)
