#!/usr/bin/env python3
"""Deterministic replay and artifact generator for Cat #12012.

SMS B 98 / II. Torpedobootsflottille F.T. log ("F.T. Auszug B 98", annex to
B.Nr.G.1198), 17 August 1915, four-letter wireless messages marked "nord"
on lambda = 740 m (NARA RG 242, T1022, roll 76, NAID 335942321, f. 104).

Read-only by default; pass --write to regenerate TSVs and JSON.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

SCANS: list[dict[str, Any]] = [
    {"frame": 97, "file": "T1022-0076-00097.tif", "bytes": 33169270, "sha256": "733ce02e6c5c3420ff7a23929565eafa7029b137bf1d657acf315b930484a6a3", "role": "B.Nr.G.1198 Gefechtsbericht p. 1 (18 Aug 1915)"},
    {"frame": 98, "file": "T1022-0076-00098.tif", "bytes": 33091318, "sha256": "35d75a67d25bcb4c8ee75d348875e746ace2ae6b9ce9039c4ff462822457eed9", "role": "B.Nr.G.1198 Gefechtsbericht p. 2"},
    {"frame": 99, "file": "T1022-0076-00099.tif", "bytes": 33169270, "sha256": "e799601eceb62d1c4779f00dc9ae1da5ba221cabf40e9034aae1433d07521b83", "role": "B.Nr.G.1198 Gefechtsbericht p. 3 (9:35 pm torpedo attack)"},
    {"frame": 100, "file": "T1022-0076-00100.tif", "bytes": 33091318, "sha256": "9c259637d95e6020dc709f1cfb96437dcc6329a0239d1444f51e80ff1946e6ea", "role": "B.Nr.G.1198 Gefechtsbericht p. 4"},
    {"frame": 101, "file": "T1022-0076-00101.tif", "bytes": 32982646, "sha256": "4df6b41d98ccc4e7dc7712338e293bed27b09124ae6d7d89d21ee60f237bb925", "role": "B.Nr.G.1198 Gefechtsbericht p. 5 (signed Schuur)"},
    {"frame": 102, "file": "T1022-0076-00102.tif", "bytes": 33169270, "sha256": "4a2d81f9872ecf11c118bc6b9004b8cf0f36198a32fca0b87692a1512e77dd5c", "role": "Skizze zum Gefechtsbericht B 98 (17 Aug 1915, Quadrats 118a-138a)"},
    {"frame": 103, "file": "T1022-0076-00103.tif", "bytes": 33060342, "sha256": "b68344b89f4fb3b96ef73e337d09456559e6a58631a791a5a4d712f6b2be16d1", "role": "Title page: Anlage zu G 1198, F.T. Auszug B 98"},
    {"frame": 104, "file": "T1022-0076-00104.tif", "bytes": 57024686, "sha256": "948325935463a3107e9273bb1338967b8e2ec12e4d4c6baf180b6e32426eadfb", "role": "Primary target: F.T. log 17 Aug 1915, 7:02-7:53 pm (lambda = 740 m)"},
    {"frame": 105, "file": "T1022-0076-00105.tif", "bytes": 57133614, "sha256": "5e68810501cd9b298cfc190c4b82ac3bf7524071fab09d2c1f659f00a64b3290", "role": "F.T. log continuation 7:53-10:05 pm (SKM 3-letter, lambda = 740/1000/1250 m)"},
    {"frame": 106, "file": "T1022-0076-00106.tif", "bytes": 57024686, "sha256": "e033e1e9612fc691b68d45e92fd4aa9f23a2f8e58c9c9c97bc49310214cfa6ad", "role": "F.T. log continuation 10:06-11:18 pm (lambda = 1000/900 m)"},
    {"frame": 107, "file": "T1022-0076-00107.tif", "bytes": 57024686, "sha256": "4ac8581e03942a026660561ae27fb02591b0e1fc1085ab811dc118493d162c33", "role": "F.T. log end 11:48-11:57 pm (certified copy, lambda = 900 m)"},
    {"frame": 108, "file": "T1022-0076-00108.tif", "bytes": 57024686, "sha256": "92b2c1984bc097726ca8bb00bde7cd19b3fe0d158b92444d846b56a0a68f5913", "role": "Kriegstagebuch G.1287 (II. T. Flottille & B 98, 16-18 Aug 1915)"},
    {"frame": 109, "file": "T1022-0076-00109.tif", "bytes": 56940334, "sha256": "f2857a0c39c7b73231ac697e17735b347c8aca2176e2fea8fe10e3b8c1c3b0ec", "role": "Kriegstagebuch G.1287 (19-28 Aug 1915)"},
]

MESSAGES: list[dict[str, Any]] = [
    {
        "msg_id": "m051_0647",
        "log_time": "19:02 (7:02 pm)",
        "msg_num": "0647",
        "sender": "tk",
        "recipient": "dk",
        "wavelength_m": 740,
        "all_tokens": ["ßir", "nord", "yrwk", "yxbd", "gzpw", "eglg", "ehdü", "znsr", "ehot", "gdyn", "zbom", "sp", "ßtk"],
        "body_groups": ["yrwk", "yxbd", "gzpw", "eglg", "ehdü", "znsr", "ehot", "gdyn", "zbom"],
        "notes": "9 clear 4-letter body groups; closes sp ßtk dd dk.",
    },
    {
        "msg_id": "m052_0653",
        "log_time": "19:15 (7:15 pm)",
        "msg_num": "0653",
        "sender": "nq",
        "recipient": "dk",
        "wavelength_m": 740,
        "all_tokens": ["ßak", "nord", "pseg", "esnk", "yorw", "esnd", "zfhn", "ykbp", "ehxf", "sp", "ßnq"],
        "body_groups": ["pseg", "esnk", "yorw", "esnd", "zfhn", "ykbp", "ehxf"],
        "notes": "7 clear 4-letter body groups; opens ßak (not ßir); closes sp ßnq dd.",
    },
    {
        "msg_id": "m053_0719",
        "log_time": "19:35 (7:35 pm)",
        "msg_num": "0719",
        "sender": "tn",
        "recipient": "dk",
        "wavelength_m": 740,
        "all_tokens": ["ßir", "nord", "yrwk", "yxbg", "ebop", "ehdü", "ehot", "gdyn", "zbom", "ypgn", "zfhn", "xtpn", "xwlb", "gzo?", "elb?", "pdgw", "twhr", "tfe?", "sp", "ßtn"],
        "body_groups": ["yrwk", "yxbg", "ebop", "ehdü", "ehot", "gdyn", "zbom", "ypgn", "zfhn", "xtpn", "xwlb", "gzo?", "elb?", "pdgw", "twhr", "tfe?"],
        "notes": "16 body groups (13 clear, 3 crease/faint 4th-letter doubtful: gzo[o/a/e?], elb[s/r/a?], tfe[b/t?]); pdgw (not pdgd), twhr (crossed t). Closes sp ßtn dd dk.",
    },
    {
        "msg_id": "m054_0730",
        "log_time": "19:48 (7:48 pm)",
        "msg_num": "0730",
        "sender": "tj",
        "recipient": "dk",
        "wavelength_m": 740,
        "all_tokens": ["ßir", "nord", "yxbr", "esld", "xtzü", "epur", "?hbw", "gdyn", "zbok", "sp", "ykhw", "yhwk", "sp", "ßtj"],
        "body_groups": ["yxbr", "esld", "xtzü", "epur", "?hbw", "gdyn", "zbok", "ykhw", "yhwk"],
        "notes": "9 body groups separated by internal sp prosign before ykhw yhwk; Kurrent n/u ambiguous in [n/u]hbw (marked ?hbw for pos0) and ep[u/n]r (pos2 u clear from context). Closes sp ßtj.",
    },
]


def binom_tail(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def compute_all() -> dict[str, Any]:
    total_all = sum(len(m["all_tokens"]) for m in MESSAGES)
    total_excl_sp = sum(1 for m in MESSAGES for t in m["all_tokens"] if t != "sp")
    total_excl_sp_nord = sum(1 for m in MESSAGES for t in m["all_tokens"] if t not in ("sp", "nord"))
    all_body = [g for m in MESSAGES for g in m["body_groups"]]
    clear_body = [g for g in all_body if "?" not in g]
    doubt_body = [g for g in all_body if "?" in g]

    pos_stats = {}
    for pos in range(4):
        chars = [g[pos] for g in all_body if g[pos] != "?"]
        cnt = Counter(chars)
        n = len(chars)
        ic = round(sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1)), 4)
        pos_stats[f"pos_{pos}"] = {
            "n_clear": n,
            "unique_letters": len(cnt),
            "ic": ic,
            "top": [[ch, c] for ch, c in cnt.most_common(6)],
        }

    p0_chars = [g[0] for g in all_body if g[0] != "?"]
    n0 = len(p0_chars)
    ey_cnt = sum(1 for ch in p0_chars if ch in ("e", "y"))
    eyzgx_cnt = sum(1 for ch in p0_chars if ch in ("e", "y", "z", "g", "x"))

    p_ey_26 = binom_tail(ey_cnt, n0, 2.0 / 26.0)
    p_ey_29 = binom_tail(ey_cnt, n0, 2.0 / 29.0)
    p_5_26 = binom_tail(eyzgx_cnt, n0, 5.0 / 26.0)
    p_5_29 = binom_tail(eyzgx_cnt, n0, 5.0 / 29.0)

    body_counts = Counter(all_body)
    exact_repeats = {k: v for k, v in sorted(body_counts.items()) if v > 1}
    p2_counts = Counter(g[:2] for g in all_body if "?" not in g[:2])

    uniq_clear = sorted(set(clear_body))
    h1_pairs = []
    for i in range(len(uniq_clear)):
        for j in range(i + 1, len(uniq_clear)):
            diffs = [k for k in range(4) if uniq_clear[i][k] != uniq_clear[j][k]]
            if len(diffs) == 1:
                h1_pairs.append({"a": uniq_clear[i], "b": uniq_clear[j], "pos": diffs[0]})

    # Build group inventory TSV rows
    grp_rows = []
    for g in sorted(body_counts):
        locs = []
        for m in MESSAGES:
            for idx, tok in enumerate(m["body_groups"]):
                if tok == g:
                    locs.append(f"{m['msg_num']}[{idx}]")
        grp_rows.append({
            "group": g,
            "count": body_counts[g],
            "clarity": "doubtful" if "?" in g else "clear",
            "prefix2": g[:2] if "?" not in g[:2] else "ambig",
            "locations": ", ".join(locs),
        })

    verified = {
        "catalogue_id": 12012,
        "verdict": "TRAFFIC_CARD_ONLY",
        "upstream_action": "archive_mirror_only",
        "shelfmark": "NARA, RG 242, T1022, roll 76, NAID 335942321, f. 104 (F.T. Auszug B 98, annex to B.Nr.G.1198, 17 August 1915)",
        "system": "Four-letter German naval wireless code marked 'nord' on lambda = 740 m (Kurrent prosigns ßir/ßak, sp, ßtk/ßnq/ßtn/ßtj; candidate HVB/Nordsee key; no codebook held)",
        "metrics": {
            "messages": len(MESSAGES),
            "total_tokens_with_sp_and_nord": total_all,
            "total_tokens_excl_sp": total_excl_sp,
            "total_tokens_excl_sp_and_nord": total_excl_sp_nord,
            "total_4letter_body_groups": len(all_body),
            "clear_4letter_body_groups": len(clear_body),
            "doubtful_4letter_body_groups": len(doubt_body),
            "unique_body_groups": len(body_counts),
            "exact_repeat_group_types": len(exact_repeats),
            "hamming_1_clear_pairs": len(h1_pairs),
            "pos0_clear_n": n0,
            "pos0_ey_count": ey_cnt,
            "pos0_ey_p_vs_2_26": float(f"{p_ey_26:.3e}"),
            "pos0_ey_p_vs_2_29": float(f"{p_ey_29:.3e}"),
            "pos0_eyzgx_count": eyzgx_cnt,
            "pos0_eyzgx_p_vs_5_26": float(f"{p_5_26:.3e}"),
            "pos0_eyzgx_p_vs_5_29": float(f"{p_5_29:.3e}"),
            "top_prefix2": [[k, v] for k, v in p2_counts.most_common(10)],
            "exact_repeats": exact_repeats,
            "position_stats": pos_stats,
        },
        "hamming_1_pairs": h1_pairs,
        "negative_checks": {
            "meaning_column_filled_ff104_107": False,
            "clear_copy_in_gefechtsbericht_or_ktb": False,
            "codebook_held_online": False,
        },
        "scans": SCANS,
    }
    return {"verified": verified, "grp_rows": grp_rows}


def write_outputs(res: dict[str, Any]) -> None:
    with (HERE / "cat12012_messages.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["msg_id", "log_time", "msg_num", "sender", "recipient", "wavelength_m", "token_count", "body_count", "tokens_separated", "notes"])
        for m in MESSAGES:
            w.writerow([
                m["msg_id"], m["log_time"], m["msg_num"], m["sender"], m["recipient"],
                m["wavelength_m"], len(m["all_tokens"]), len(m["body_groups"]),
                " ".join(m["all_tokens"]), m["notes"],
            ])

    with (HERE / "cat12012_groups.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["group", "count", "clarity", "prefix2", "locations"])
        for r in res["grp_rows"]:
            w.writerow([r["group"], r["count"], r["clarity"], r["prefix2"], r["locations"]])

    (HERE / "cat12012_verified.json").write_text(
        json.dumps(res["verified"], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay/generate Cat #12012 evidence artifacts.")
    parser.add_argument("--write", action="store_true", help="Write TSV and JSON outputs.")
    args = parser.parse_args()
    res = compute_all()
    if args.write:
        write_outputs(res)
        print("WROTE: cat12012_messages.tsv, cat12012_groups.tsv, cat12012_verified.json")
    m = res["verified"]["metrics"]
    print(
        f"REPLAY OK: cat12012 msgs={m['messages']}, all_tokens={m['total_tokens_with_sp_and_nord']}, "
        f"excl_sp_nord={m['total_tokens_excl_sp_and_nord']}, body={m['total_4letter_body_groups']} "
        f"(clear={m['clear_4letter_body_groups']}, doubtful={m['doubtful_4letter_body_groups']}), "
        f"pos0_IC={m['position_stats']['pos_0']['ic']}, ey={m['pos0_ey_count']}/{m['pos0_clear_n']} "
        f"(p={m['pos0_ey_p_vs_2_26']:.3e}), H1={m['hamming_1_clear_pairs']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
