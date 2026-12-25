#!/usr/bin/env python3
"""Reproducible paleographic & statistical analysis for Catalogue #3761.

Royal Irish Academy, MS 1243 (23 Q 6), section D (1565-1566), pp. 45 and 50.
Irish Script on Screen (ISOS) digital canvases 51.tif (p. 45) and 56.tif (p. 50).

Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
License: MIT.
"""
import json
import math
import sys
from collections import Counter

# Tentative diplomatic reading of p. 50 col. 2 cipher passage (after "gurab do na cethre sabha sibh")
# Five-stroke curved repeat transcribed as "sssss" (RIA catalogue prints "ggggg")
P50_CIPHER_TOKENS = ["dftg", "btm", "mp", "dremf", "ra", "hbmgstriftg", "din", "sssss", "sp"]
P50_NO_REPEAT = "".join(t for t in P50_CIPHER_TOKENS if t != "sssss")
P50_ALL = "".join(P50_CIPHER_TOKENS)
P50_FOLLOWING_PLAIN = "facbisc misi Semus"

# Same-column clear Early Modern Irish colophon immediately above on p. 50 col. 2
CLEAR_COLOPHON_P50 = (
    "finit eir sin o domnull o dubhdaboirann is olc lium nach fuil tri duillog "
    "a memraim agum go ndernainn cethre sabha roniatha is si ais in tigarna "
    "in tan so se bliadhna"
)

# p. 45 col. 1 foot interlinear passage below "Misi Domnall."
P45_INTERLINEAR_TOP = "agbtaemocin"
P45_INTERLINEAR_BOT = "raliricenre"

A18 = "abcdefghilmnoprstu"
A19 = "abcdefghilmnopqrstu"
A20 = "abcdefghiklmnoprstux"
A26 = "abcdefghijklmnopqrstuvwxyz"


def binom_le(n, k, p):
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k + 1))


def binom_ge(n, k, p):
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def run_replay():
    c_no = Counter(P50_NO_REPEAT)
    n_no = len(P50_NO_REPEAT)
    vow_no = sum(c_no[v] for v in "aeiou")
    bfp_no = sum(c_no[x] for x in "bfp")

    clear_letters = "".join(ch for ch in CLEAR_COLOPHON_P50 if ch.isalpha())
    clear_vow_rate = sum(1 for ch in clear_letters if ch in "aeiou") / len(clear_letters)
    clear_bfp_count = sum(1 for ch in clear_letters if ch in "bfp")
    clear_bfp_rate = clear_bfp_count / len(clear_letters)

    p_vow_same_col = binom_le(n_no, vow_no, clear_vow_rate)
    p_vow_041 = binom_le(n_no, vow_no, 0.41)
    p_vow_035 = binom_le(n_no, vow_no, 0.35)
    p_bfp_same_col = binom_ge(n_no, bfp_no, clear_bfp_rate)

    # Test classic Irish next-consonant vowel-substitution hypothesis (a->b, e->f, o->p, ...)
    vs_map = {"b": "a", "f": "e", "p": "o"}
    p50_bfp_decoded = " ".join("".join(vs_map.get(ch, ch) for ch in t) for t in P50_CIPHER_TOKENS)

    # Classic Caesar-1 in 18-letter Gaelic alphabet (a..u without j,k,q,v,w,x,y,z)
    p50_caesar_m1_a18 = " ".join(
        "".join(A18[(A18.index(ch) - 1) % 18] if ch in A18 else ch for ch in t)
        for t in P50_CIPHER_TOKENS
    )

    return {
        "p50_cipher_tokens": P50_CIPHER_TOKENS,
        "p50_following_plain": P50_FOLLOWING_PLAIN,
        "p50_no_repeat_len": n_no,
        "p50_all_len": len(P50_ALL),
        "p50_unique_letters": len(c_no),
        "p50_ic_no_repeat": round(ic(P50_NO_REPEAT), 5),
        "p50_ic_all": round(ic(P50_ALL), 5),
        "p50_frequencies_no_repeat": dict(c_no.most_common()),
        "p50_vowels_no_repeat": vow_no,
        "p50_vowel_pct_no_repeat": round(100.0 * vow_no / n_no, 1),
        "clear_colophon_len": len(clear_letters),
        "clear_colophon_vowel_pct": round(100.0 * clear_vow_rate, 1),
        "clear_colophon_bfp_count": clear_bfp_count,
        "clear_colophon_bfp_pct": round(100.0 * clear_bfp_rate, 1),
        "p50_bfp_count": bfp_no,
        "p50_bfp_pct": round(100.0 * bfp_no / n_no, 1),
        "binom_p_vowels_vs_same_col": round(p_vow_same_col, 6),
        "binom_p_vowels_vs_041": round(p_vow_041, 6),
        "binom_p_vowels_vs_035": round(p_vow_035, 6),
        "binom_p_bfp_vs_same_col": round(p_bfp_same_col, 6),
        "binom_p_bfp_bonf_x5": round(min(1.0, p_bfp_same_col * 5), 6),
        "p50_bfp_decoded_preview": p50_bfp_decoded,
        "p50_caesar_m1_a18_preview": p50_caesar_m1_a18,
        "p45_interlinear_top": P45_INTERLINEAR_TOP,
        "p45_interlinear_bot": P45_INTERLINEAR_BOT,
        "alphabets_tested": {"a18": len(A18), "a19": len(A19), "a20": len(A20), "a26": len(A26)},
    }


if __name__ == "__main__":
    r = run_replay()
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        print(f"p.50 no-repeat: len={r['p50_no_repeat_len']}, uniq={r['p50_unique_letters']}, IC={r['p50_ic_no_repeat']}")
        print(f"p.50 vowels: {r['p50_vowels_no_repeat']}/{r['p50_no_repeat_len']} ({r['p50_vowel_pct_no_repeat']}%) vs same-col clear {r['clear_colophon_vowel_pct']}% | binom p={r['binom_p_vowels_vs_same_col']}")
        print(f"p.50 b/f/p: {r['p50_bfp_count']}/{r['p50_no_repeat_len']} ({r['p50_bfp_pct']}%) vs same-col clear {r['clear_colophon_bfp_pct']}% | binom p={r['binom_p_bfp_vs_same_col']} (Bonf x5={r['binom_p_bfp_bonf_x5']})")
        print(f"b->a,f->e,p->o preview: {r['p50_bfp_decoded_preview']}")
        print(f"18-letter Caesar -1:   {r['p50_caesar_m1_a18_preview']}")
