"""Structural & statistical diagnostic on ww1_shd_19150207_no889."""

from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM4_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"
WORDLIST_PATH = ROOT / "cache" / "corpora" / "wordlists" / "de_words.txt"

GROUPS = (
    "OAUÜK IJF?F BIGQK WRHER OÄAKN IPNVF XKBHN QQI?I BRWEH "
    "SRTXA QEEUJ PCKH? XJVJV BYXUS BIGIL ?M?UR JÄTYN RMEJH "
    "KGNZ? XYKDU FOFJW QPADÜ QEAQQ HUTPZ QÄJYH OFÖQM PTRJW "
    "PGÖ?U BRNZO BETGA EENYP M?ELV OTVTW […]?F QAGQV CKÖLF "
    "QÄÖEN QQI?? BRWEH […]ON FMN?N ?GZKG ?PÖFY BNN[..] […]XV "
    "IÄAQD QPTRS XEAVB QPGVS EASYJ IIHQF QAGÜN CLU?V QASBE "
    "QPNQX BWIDA HERÄS TATÄW ÜNSE? CCK?F QAGQS KLLFC BNFMA "
    "?RTIV PTFJS XSGJN AEFQG QBHVN ÖIGPA IUÖNR KNGÄÄ NCTRR "
    "XPPIE BGOHN JÖXBE OFDHQ QÄIEN TÜGGV [..]ÄIN IÜGGV KÄNQW"
).split()

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"
ALPHA_LOW = ALPHA.lower()


def expand_groups(groups: list[str]) -> list[str]:
    tokens: list[str] = []
    for g in groups:
        i = 0
        while i < len(g):
            if g[i : i + 3] == "[…]":
                tokens.extend(["?"] * 3)
                i += 3
            elif g[i : i + 4] == "[..]":
                tokens.extend(["?"] * 2)
                i += 4
            else:
                tokens.append(g[i])
                i += 1
    return tokens


def main() -> None:
    d4 = json.loads(NGRAM4_PATH.read_text(encoding="utf-8"))
    log4, floor4 = d4["log10_probs"], d4["floor_log10_prob"]

    raw_dir = ROOT / "cache" / "corpora" / "raw"
    raw_txt = " ".join(
        (raw_dir / fn).read_text(encoding="utf-8", errors="ignore")
        for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt")
    ).lower()
    allowed = set(ALPHA_LOW)
    ug_cnt = Counter(c for c in raw_txt if c in allowed)
    ug_tot = sum(ug_cnt.values())
    P_STD = np.array([ug_cnt[c] / ug_tot for c in ALPHA_LOW], dtype=np.float64)

    tokens = expand_groups(GROUPS)
    N = len(tokens)
    c_idx = {c: i for i, c in enumerate(ALPHA)}

    C_COUNTS = np.zeros((5, 29), dtype=np.float64)
    for i, t in enumerate(tokens):
        if t != "?":
            C_COUNTS[i % 5, c_idx[t]] += 1.0
    C_PROBS = C_COUNTS / C_COUNTS.sum(axis=1, keepdims=True)

    # Sorted upper bound on log-likelihood (5 independent monoalphabetic columns)
    p_sorted = np.sort(P_STD)
    ll_indep_max = 0.0
    for col in range(5):
        c_sorted = np.sort(C_PROBS[col])
        ll_indep_max += float(np.sum(c_sorted * np.log(p_sorted + 1e-6)))
    ll_perfect = 5.0 * float(np.sum(P_STD * np.log(P_STD + 1e-6)))
    print(f"Perfect German 5-col LL: {ll_perfect:.3f}")
    print(f"Independent sorted 5-col max LL on no889: {ll_indep_max:.3f}")

    # Test ALL 29-letter shifts for Vigenere, Beaufort, Variant Beaufort, Atbash-Vigenere
    # Wait: also test what happens with 26 letters + 3 umlauts (any ordering of A-ZÄÖÜ vs German collation vs keyboard)
    # Wait: what about Quagmire I (standard cipher A-ZÄÖÜ, mixed plain)?
    # For Quagmire I, any 5-shift has the cipher distribution rotated!
    # Let's check pairwise cyclic correlation of C_PROBS[0] with C_PROBS[col] along ALPHA!
    print("\n--- Pairwise cyclic correlation along A-ZÄÖÜ (tests Quagmire I / standard cipher shifts) ---")
    for base_name, base in [
        ("A-ZÄÖÜ", "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"),
        ("AÄ..OÖ..UÜ..", "AÄBCDEFGHIJKLMNOÖPQRSTUÜVWXYZ"),
        ("A-ZÜÖÄ", "ABCDEFGHIJKLMNOPQRSTUVWXYZÜÖÄ"),
    ]:
        perm = [c_idx[ch] for ch in base]
        cp = C_PROBS[:, perm]
        best_corrs = []
        for col in range(1, 5):
            scores = [float(np.dot(cp[0], np.roll(cp[col], s))) for s in range(29)]
            bs = int(np.argmax(scores))
            best_corrs.append((bs, round(max(scores), 4)))
        print(f"  {base_name}: best shift vs col0 = {best_corrs}")

    # Check if 5 columns have different unique letter counts or if V=29 across all 5
    for col in range(5):
        used = [ALPHA[i] for i in range(29) if C_COUNTS[col, i] > 0]
        print(f"Col {col}: n={int(C_COUNTS[col].sum())}, V={len(used)}, missing={set(ALPHA)-set(used)}")

    # Check periodic IoCs for p=2..30
    print("\n--- Periodic IoC p=2..30 ---")
    for p in range(2, 31):
        iocs = []
        for col in range(p):
            col_c = [tokens[i] for i in range(col, N, p) if tokens[i] != "?"]
            n = len(col_c)
            if n > 1:
                cnt = Counter(col_c)
                iocs.append(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)))
        mean_ioc = sum(iocs) / len(iocs)
        if mean_ioc > 0.045 or p in (5, 10, 15, 20, 25):
            print(f"  p={p:2d}: mean_ioc={mean_ioc:.4f}")


if __name__ == "__main__":
    main()
