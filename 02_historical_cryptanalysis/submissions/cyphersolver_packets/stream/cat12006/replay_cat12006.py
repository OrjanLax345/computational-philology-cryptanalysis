#!/usr/bin/env python3
"""Deterministic stdlib-only replay verifier for cat12006 (S.M.S. Breslau T1022 r380 ff. 60, 63-65).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import math
from collections import Counter

ALPHA = list("abcdefghijklmnopqrstuvwxyzäöüß")

MESSAGES = [
    ("M1_f60L_0700", "f060L", "1916-04-04 (before 07:43)", "", "", "0700?", "", "", "Nordöstliches Schwarzes Meer; ends ve kk", [
        "tgbr", "gicp", "tkvn", "fiüy", "moüx", "ahbv", "tgfm", "fpcy", "tnkz", "yikn",
        "lbjy", "aütw", "alct", "mfbp", "mnka", "mtoä", "pgnf", "lvio", "nabx", "mtää",
        "mfbp", "ämsd", "fthl", "lbji", "mäyp", "agtä", "rlce",
    ]),
    ("M2_f60R_0815", "f060R", "1916-04-04 09:05", "sf", "au", "0815", "ßdä", "ßaz", "Faint pencil; ends yß ßaz um dd", [
        "ingo", "mcxr", "jäle", "fiky", "jgdä", "mifb", "öfsi", "mdeg", "jnit",
    ]),
    ("M3_f60R_0920", "f060R", "1916-04-04 09:37", "os", "vv", "0920", "", "", "Nr. 8; 13 body groups on f060R", [
        "mhrl", "mäbo", "ymfa", "ahbn", "mgsn", "yüon", "lfgb", "myja", "mruw", "mgwi",
        "jdgh", "mügz", "mafi",
    ]),
    ("M4_f63LR_1325", "f063L-R", "1916-04-04 13:40-13:43", "os", "", "1325", "", "ßbg", "Nr. 9; Cap Kerempeh; ends acgr ar eb eb.", [
        "mkyg", "öhäb", "meaä", "fktr", "lfjg", "yiöm", "nöcä", "gnyf", "jtur", "acgr",
    ]),
    ("M5_f64L_top", "f064L", "1916-04-04 Nachm.", "", "", "", "", "ßfl", "Querab von Amastra; ends yß ßfl aciu ar", [
        "äboä", "äboä", "ykij", "lägc", "grqc", "füzf", "ykpn", "tägn", "lakv", "füjf",
        "glia", "aciu",
    ]),
    ("M6_f64LR_1620", "f064L-R", "1916-04-04 16:35-16:50", "ux", "ox", "1620", "", "ßux", "Nr. 8; ar 1600 ve; ends yß ßux ar", [
        "acfg", "ingo", "äfst", "ahbv", "mzvl", "gdäx", "tkvn", "höam", "mnay", "mvyo",
        "miew", "ficn", "mpfo", "äfpr", "mvyt", "äfpn", "lcoe", "lbjt",
        "fujk", "äfpq", "ygom", "yüxf", "lärf", "äfxm", "gvbi", "agtä",
    ]),
    ("M7_f65L_pre0554", "f065L", "1916-04-04 Nachm. (before 05:54)", "", "", "", "", "ßmft", "Querab von Songuldak; ends yß ßmft ar von ßol", [
        "mäbo", "äfsm", "lcoe", "mjlt", "mdfy", "näca", "gnyf", "mvyt", "mgqv", "äökn",
        "noid", "jlgh", "öülx", "yofc", "aßäm", "yhjl", "mltd", "yoih", "lbjä", "mdwn",
        "yfäm", "agxc", "aääy",
    ]),
    ("M8_f65R_1800", "f065R", "1916-04-04 19:06", "dä", "ol", "1800", "ßol", "aipä", "Faint pencil; ends yß aipä", [
        "ingo", "mäbo", "lcuä", "mflg", "lfij", "agüt", "lvcö",
    ]),
    ("M9_f65R_1805", "f065R", "1916-04-04 19:08", "dä", "ol", "1805", "ßol", "ßfl", "Faint pencil; ends yß ßfl ve ol dd", [
        "ingo", "mcxr", "yübt", "töpw", "mkyz", "mupw", "möxw", "mopv", "tkuc", "mflg",
        "yhva",
    ]),
]


def run_stats() -> dict:
    toks = [t for m in MESSAGES for t in m[9]]
    n_tok = len(toks)
    uniq = sorted(set(toks))
    n_uniq = len(uniq)
    n_ch = sum(len(t) for t in toks)
    assert all(len(t) == 4 and all(c in ALPHA for c in t) for t in toks)

    cnt = Counter(toks)
    repeated = {
        k: {"count": v, "messages": [m[0] for m in MESSAGES if k in m[9]]}
        for k, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))
        if v >= 2
    }

    cc = Counter("".join(toks))
    chi2_all = round(sum((cc.get(ch, 0) - n_ch / 30.0) ** 2 / (n_ch / 30.0) for ch in ALPHA), 2)
    ic_all = round(sum(v * (v - 1) for v in cc.values()) / (n_ch * (n_ch - 1)), 4)

    pos_distinct = [len(set(t[p] for t in toks)) for p in range(4)]
    pos0_counts = dict(Counter(t[0] for t in toks).most_common())
    pos0_chi2 = round(sum((Counter(t[0] for t in toks).get(ch, 0) - n_tok / 30.0) ** 2 / (n_tok / 30.0) for ch in ALPHA), 2)

    internal_rep_list = [t for t in toks if len(set(t)) < 4]
    p_rep_u = 1.0 - (30 * 29 * 28 * 27) / (30 ** 4)
    exp_internal_rep = round(n_tok * p_rep_u, 1)

    # Exact binomial lower tail for <=6 internal repeated-letter groups out of 138
    p_internal_rep_le = sum(
        math.comb(n_tok, k) * (p_rep_u ** k) * ((1.0 - p_rep_u) ** (n_tok - k))
        for k in range(len(internal_rep_list) + 1)
    )

    hd1_pairs = []
    hd1_by_pos = [0, 0, 0, 0]
    for i in range(n_uniq):
        for j in range(i + 1, n_uniq):
            diffs = [k for k in range(4) if uniq[i][k] != uniq[j][k]]
            if len(diffs) == 1:
                hd1_by_pos[diffs[0]] += 1
                hd1_pairs.append([diffs[0], uniq[i], uniq[j]])
    exp_hd1 = round((n_uniq * (n_uniq - 1) / 2.0) * (4 * 29) / (30 ** 4 - 1), 2)

    return {
        "script": "replay_cat12006.py",
        "stdlib_only": True,
        "message_count": len(MESSAGES),
        "total_body_groups": n_tok,
        "unique_body_groups": n_uniq,
        "total_chars": n_ch,
        "alphabet_size_observed": len(cc),
        "alphabet_size_expected": 30,
        "chi2_df29": chi2_all,
        "ic": ic_all,
        "ic_uniform_30": round(1.0 / 30.0, 4),
        "top10_letters": [[ch, n] for ch, n in cc.most_common(10)],
        "bottom10_letters": [[ch, cc.get(ch, 0)] for ch in sorted(ALPHA, key=lambda c: (cc.get(c, 0), c))[:10]],
        "pos_distinct_of_30": pos_distinct,
        "pos0_chi2_df29": pos0_chi2,
        "pos0_m_count": pos0_counts.get("m", 0),
        "pos0_counts": pos0_counts,
        "internal_repeat_groups": len(internal_rep_list),
        "internal_repeat_expected": exp_internal_rep,
        "internal_repeat_p_le": float(f"{p_internal_rep_le:.3e}"),
        "internal_repeat_tokens": internal_rep_list,
        "repeated_group_count": len(repeated),
        "repeated_groups": repeated,
        "hd1_pair_count": len(hd1_pairs),
        "hd1_expected_uniform": exp_hd1,
        "hd1_enrichment_ratio": round(len(hd1_pairs) / exp_hd1, 1),
        "hd1_by_diff_pos": hd1_by_pos,
        "hd1_pairs": hd1_pairs,
    }


if __name__ == "__main__":
    print(json.dumps(run_stats(), indent=2, ensure_ascii=False))
