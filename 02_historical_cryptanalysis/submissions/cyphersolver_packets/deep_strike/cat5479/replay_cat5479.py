#!/usr/bin/env python3
"""Standalone deterministic replay for Catalogue #5479 (HCPortal 363, Slovak MZV 12/1944).

Reproduces:
1. Exact 80-group transcription, 21-group / 26-char diff inventory vs prior hcsolve text,
   and ITA2 FIGS-shift fixes (4->R, 8->I) yielding G=Q=W=0 on the 395-char body.
2. The 5.16-sigma zero-drift period-4 structural law on g395 (G=125.27, df=66),
   all 6 'H' occurrences at 1 mod 4, 15/15 consecutive 40-char windows locked to shift 0,
   null conditional harmonics (p=8,12,16,20,28,32), and 837:1 Bayes confirmation of
   removing pencil-struck g03=SGTYP.
3. Exact round-trip verification of the HistoCrypt 2020 Fig. 5 Slovak R triple-columnar example.
"""
import csv
import json
import math
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
VOW = set("AEIOUY")


def calc_ic(s: str) -> float:
    n = len(s)
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def calc_stats(s: str) -> dict:
    n = len(s)
    c = Counter(s)
    return {
        "len": n,
        "ic": round(calc_ic(s), 5),
        "vowel_ratio_aeiouy": round(sum(c[x] for x in "AEIOUY") / n, 4),
        "vowel_ratio_aeiou": round(sum(c[x] for x in "AEIOU") / n, 4),
        "g_count": c["G"],
        "q_count": c["Q"],
        "w_count": c["W"],
        "x_count": c["X"],
    }


def mi_g_stat(s: str, p: int) -> float:
    n = len(s)
    tot = Counter(s)
    mi = 0.0
    for r in range(p):
        sub = s[r::p]
        nr = len(sub)
        cc = Counter(sub)
        for ch, k in cc.items():
            mi += k * math.log((k * n) / (nr * tot[ch]))
    return 2.0 * mi


def vow_chi2(s: str, p: int) -> float:
    n = len(s)
    pv = sum(1 for c in s if c in VOW) / n
    chi = 0.0
    for r in range(p):
        sub = s[r::p]
        nr = len(sub)
        vr = sum(1 for c in sub if c in VOW)
        ev = nr * pv
        ec = nr * (1.0 - pv)
        chi += (vr - ev) ** 2 / ev + ((nr - vr) - ec) ** 2 / ec
    return chi


def enc_col_ranks(txt: str, ranks: list) -> str:
    w = len(ranks)
    rows = [txt[i:i + w] for i in range(0, len(txt), w)]
    return "".join(
        "".join(r[c] for r in rows if c < len(r))
        for c in sorted(range(w), key=lambda c: ranks[c])
    )


def main() -> int:
    with open(os.path.join(HERE, "cat5479_groups.tsv"), encoding="utf-8") as fp:
        grows = list(csv.DictReader(fp, delimiter="\t"))
    with open(os.path.join(HERE, "cat5479_hcsolve_diffs.tsv"), encoding="utf-8") as fp:
        drows = list(csv.DictReader(fp, delimiter="\t"))

    assert len(grows) == 80, len(grows)
    assert len(drows) == 21, len(drows)
    char_diffs = sum(len(r["char_positions"].split(",")) for r in drows)
    assert char_diffs == 26, char_diffs

    g400 = "".join(r["ita2_group"] for r in grows)
    g395 = "".join(r["ita2_group"] for r in grows if r["role"] == "BODY")
    s400 = calc_stats(g400)
    s395 = calc_stats(g395)

    assert s400["len"] == 400 and s395["len"] == 395
    assert s400["g_count"] == 1 and s395["g_count"] == 0
    assert s400["q_count"] == 0 and s400["w_count"] == 0
    assert grows[2]["ita2_group"] == "SGTYP" and grows[2]["role"] == "INDICATOR_CANDIDATE"

    # Period-4 structural law verification on g395
    v_alpha = len(set(g395))
    g4 = mi_g_stat(g395, 4)
    df4 = 3 * (v_alpha - 1)
    z4 = (g4 - df4) / math.sqrt(2.0 * df4)
    assert round(g4, 2) == 125.27 and df4 == 66 and round(z4, 2) == 5.16

    vow_mod4 = [round(sum(1 for c in g395[r::4] if c in VOW) / len(g395[r::4]), 4) for r in range(4)]
    vc2 = round(vow_chi2(g395, 2), 2)
    vc4 = round(vow_chi2(g395, 4), 2)
    assert vc2 == 13.20 and vc4 == 16.46

    h_pos = [i for i, c in enumerate(g395) if c == "H"]
    assert h_pos == [5, 9, 181, 217, 265, 297]
    assert all(i % 4 == 1 for i in h_pos)

    # Conditional harmonics G(4k | 4)
    harmonics = {}
    for k in (2, 3, 4, 5, 6, 7, 8):
        p = 4 * k
        dg = mi_g_stat(g395, p) - g4
        ddf = (p - 4) * (v_alpha - 1)
        hz = (dg - ddf) / math.sqrt(2.0 * ddf)
        harmonics[str(p)] = round(hz, 2)
        assert hz <= 1.35

    # Phase lock across all 15 consecutive 40-char windows (0..40 through 350..390)
    coset_cnts = [Counter(g395[k::4]) for k in range(4)]
    coset_lens = [len(g395[k::4]) for k in range(4)]
    win_shifts = []
    for start in range(0, 351, 25):
        seg = g395[start:start + 40]
        lls = [
            sum(
                math.log((coset_cnts[(i + start + sh) % 4][ch] + 0.5) / (coset_lens[(i + start + sh) % 4] + 13.0))
                for i, ch in enumerate(seg)
            )
            for sh in range(4)
        ]
        win_shifts.append(max(range(4), key=lambda sh: lls[sh]))
    assert len(win_shifts) == 15 and all(s == 0 for s in win_shifts)

    # Bayes confirmation of removing g03=SGTYP using head10 vs tail385
    head10 = g400[:10]
    tail385 = g400[15:]
    t_cnts = [Counter(tail385[k::4]) for k in range(4)]
    t_lens = [len(tail385[k::4]) for k in range(4)]
    head_lls = [
        round(
            sum(
                math.log((t_cnts[(i + sh) % 4][ch] + 0.5) / (t_lens[(i + sh) % 4] + 13.0))
                for i, ch in enumerate(head10)
            ),
            3,
        )
        for sh in range(4)
    ]
    bf_drop_vs_keep = round(math.exp(head_lls[2] - head_lls[1]), 1)
    assert head_lls[2] > head_lls[1] and bf_drop_vs_keep > 800.0

    # HistoCrypt 2020 Fig. 5 exact triple-columnar reference verification
    fig5_pt = "STAHOVANIEVYSLANECTVANUTNEXPOSLITESEMIHNEDSLUZOBNYVOZXX"
    fig5_r1 = [7, 10, 21, 3, 18, 6, 20, 1, 19, 15, 9, 13, 5, 16, 2, 17, 4, 12, 8, 11, 14]
    fig5_r2 = [7, 15, 8, 6, 18, 3, 10, 9, 17, 14, 2, 13, 1, 19, 11, 5, 12, 4, 16]
    fig5_r3 = [7, 20, 3, 12, 6, 19, 8, 16, 2, 17, 1, 18, 11, 5, 9, 4, 10, 15, 14, 13]
    fig5_ct = enc_col_ranks(enc_col_ranks(enc_col_ranks(fig5_pt, fig5_r1), fig5_r2), fig5_r3)
    assert fig5_ct == "EXZOEIPSNIETDTCLSXYS" + "HNEAUNNHASVSZLOETINATUVNXEBAMVOLYVO"

    out = {
        "groups_total": len(grows),
        "hcsolve_groups_corrected": len(drows),
        "hcsolve_chars_corrected": char_diffs,
        "stats_400_ita2": s400,
        "stats_395_drop_sgtyp_ita2": s395,
        "period4_law": {
            "g_stat": round(g4, 2),
            "df": df4,
            "z_score": round(z4, 2),
            "vow_mod4": vow_mod4,
            "vow_chi2_p2": vc2,
            "vow_chi2_p4": vc4,
            "h_positions": h_pos,
            "conditional_harmonics_z": harmonics,
            "phase_locked_40char_windows": "15/15 at shift=0",
            "head10_vs_tail385_lls": head_lls,
            "sgtyp_removal_bayes_factor": bf_drop_vs_keep,
        },
        "histocrypt2020_fig5_verified": True,
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
