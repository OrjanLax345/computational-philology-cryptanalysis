"""Test all 120 intra-5-group column permutations on no889 (Vigenere, Beaufort, and 5-col bigram/4gram)."""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM4_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"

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
    alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"
    alpha_low = alpha.lower()
    allowed = set(alpha_low)
    freq = Counter(c for c in raw_txt if c in allowed)
    tot = sum(freq.values())
    exp_vec = [freq[c] / tot for c in alpha_low]

    tokens = expand_groups(GROUPS)
    c_idx = {c: i for i, c in enumerate(alpha)}

    # Best shifts for each column under Vigenere / Beaufort on several standard 29-alphabets
    for aname, al in [
        ("AZ_AOU", "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"),
        ("AZ_UOA", "ABCDEFGHIJKLMNOPQRSTUVWXYZÜÖÄ"),
        ("COLLATE", "AÄBCDEFGHIJKLMNOÖPQRSTUÜVWXYZ"),
    ]:
        ai = {c: i for i, c in enumerate(al)}
        ev = [freq[c.lower()] / tot for c in al]
        for mode in ("vig", "beau"):
            col_best = []
            for col in range(5):
                cc = Counter(tokens[i] for i in range(col, len(tokens), 5) if tokens[i] != "?")
                n = sum(cc.values())
                bs, bc = 0, 1e18
                for s in range(29):
                    chi = sum(
                        ((cc.get(al[(pi + s) % 29 if mode == "vig" else (s - pi) % 29], 0) - n * ev[pi]) ** 2)
                        / (n * ev[pi] + 1e-9)
                        for pi in range(29)
                    )
                    if chi < bc:
                        bc, bs = chi, s
                col_best.append(bs)
            # Decode each column once
            col_dec = []
            for i, t in enumerate(tokens):
                if t == "?":
                    col_dec.append("?")
                else:
                    s = col_best[i % 5]
                    ci = ai[t]
                    pi = (ci - s) % 29 if mode == "vig" else (s - ci) % 29
                    col_dec.append(al[pi].lower())

            best_m4 = -99.0
            best_p = None
            best_str = ""
            for perm in itertools.permutations(range(5)):
                arr = []
                for g in range(len(tokens) // 5):
                    for k in perm:
                        arr.append(col_dec[g * 5 + k])
                s = "".join(arr)
                tot4, cnt4 = 0.0, 0
                for i in range(len(s) - 3):
                    g4 = s[i : i + 4]
                    if "?" not in g4:
                        tot4 += log4.get(g4, floor4)
                        cnt4 += 1
                m4 = tot4 / cnt4
                if m4 > best_m4:
                    best_m4, best_p, best_str = m4, perm, s
            print(f"[{aname} {mode}] best_perm={best_p} mean4={best_m4:.4f} | {best_str[:90]}")


if __name__ == "__main__":
    main()
