"""Cryptanalysis solver for ww1_shd_19150207_no889 (period-5 polyalphabetic, de_umlaut29)."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"
NGRAM3_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_3gram.json"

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


def expand_groups(groups: list[str], ellipsis_len: int = 3) -> list[str]:
    tokens: list[str] = []
    for g in groups:
        i = 0
        while i < len(g):
            if g[i : i + 3] == "[…]":
                tokens.extend(["?"] * ellipsis_len)
                i += 3
            elif g[i : i + 4] == "[..]":
                tokens.extend(["?"] * 2)
                i += 4
            else:
                tokens.append(g[i])
                i += 1
    return tokens


def load_corpora():
    with open(NGRAM_PATH, encoding="utf-8") as f:
        d4 = json.load(f)
    with open(NGRAM3_PATH, encoding="utf-8") as f:
        d3 = json.load(f)
    raw_dir = ROOT / "cache" / "corpora" / "raw"
    text = ""
    for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt"):
        text += (raw_dir / fn).read_text(encoding="utf-8", errors="ignore") + " "
    allowed = set("abcdefghijklmnopqrstuvwxyzäöü")
    chars = [c for c in text.lower() if c in allowed]
    freq = Counter(chars)
    total = sum(freq.values())
    unigram_probs = {c: freq[c] / total for c in allowed}
    return d4, d3, unigram_probs


def main() -> None:
    print(f"Group count: {len(GROUPS)}")
    bad = [g for g in GROUPS if len(expand_groups([g], 3)) != 5]
    print(f"Groups != 5 chars (ellipsis=3): {bad}")
    tokens = expand_groups(GROUPS, 3)
    print(f"Total chars: {len(tokens)}, non-damaged: {sum(1 for t in tokens if t != '?')}")

    for p in range(2, 11):
        iocs = []
        for col in range(p):
            col_chars = [tokens[i] for i in range(col, len(tokens), p) if tokens[i] != "?"]
            n = len(col_chars)
            cnt = Counter(col_chars)
            ioc = sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1)) if n > 1 else 0
            iocs.append(ioc)
        print(f"p={p}: mean IoC = {sum(iocs)/len(iocs):.4f} {[round(x,4) for x in iocs]}")

    d4, d3, unigram_probs = load_corpora()
    log4 = d4["log10_probs"]
    floor4 = d4["floor_log10_prob"]

    alphabets = {
        "AZ_AOU": "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ",
        "AZ_UOA": "ABCDEFGHIJKLMNOPQRSTUVWXYZÜÖÄ",
        "GERMAN_COLLATE": "AÄBCDEFGHIJKLMNOÖPQRSTUÜVWXYZ",
        "AZ_AOUE": "ABCDEFGÄHIJKLMNOÖPQRSTUÜVWXYZ",
        "QWE_ROW": "QWERTZUIOPÜASDFGHJKLÖÄYXCVBNM",
    }
    for name, alpha in alphabets.items():
        A = len(alpha)
        idx = {c: i for i, c in enumerate(alpha)}
        exp_vec = [unigram_probs[c.lower()] for c in alpha]

        for mode in ("vigenere", "beaufort"):
            shifts = []
            chi2_cols = []
            for col in range(5):
                col_chars = [tokens[i] for i in range(col, len(tokens), 5) if tokens[i] != "?"]
                n = len(col_chars)
                cnt = Counter(col_chars)
                best_s, best_chi = 0, 1e18
                for s in range(A):
                    chi = 0.0
                    for pi in range(A):
                        ci = (pi + s) % A if mode == "vigenere" else (s - pi) % A
                        obs = cnt.get(alpha[ci], 0)
                        exp = n * exp_vec[pi]
                        if exp > 0:
                            chi += (obs - exp) ** 2 / exp
                    if chi < best_chi:
                        best_chi = chi
                        best_s = s
                shifts.append(best_s)
                chi2_cols.append(round(best_chi, 1))

            dec = []
            for i, t in enumerate(tokens):
                if t == "?":
                    dec.append("?")
                else:
                    ci = idx[t]
                    s = shifts[i % 5]
                    pi = (ci - s) % A if mode == "vigenere" else (s - ci) % A
                    dec.append(alpha[pi].lower())
            dec_str = "".join(dec)
            score = 0.0
            cnt4 = 0
            for i in range(len(dec_str) - 3):
                g4 = dec_str[i : i + 4]
                if "?" not in g4:
                    score += log4.get(g4, floor4)
                    cnt4 += 1
            mean4 = score / cnt4 if cnt4 else -99
            kw = "".join(alpha[s] for s in shifts)
            print(f"\n[{name} | {mode}] shifts={shifts} kw={kw} chi2={chi2_cols} 4gram={mean4:.3f}")
            print("  " + dec_str[:160])
            print("  " + dec_str[160:320])
            print("  " + dec_str[320:])

    print("\n--- Column letter frequencies ---")
    for col in range(5):
        col_chars = [tokens[i] for i in range(col, len(tokens), 5) if tokens[i] != "?"]
        print(f"Col {col} (n={len(col_chars)}):", Counter(col_chars).most_common(12))


if __name__ == "__main__":
    main()
