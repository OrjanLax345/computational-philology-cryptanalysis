#!/usr/bin/env python3
"""Programmatic replay & table generator for catalogue #11836 (Heinsius Rumpf ciphers 1712-1718).

Verdict: TRAFFIC_CARD_ONLY (unbroken 208+27=235-token numeric homophonic cipher corpus;
pixel-verified printed transcripts, catalog cross-reference correction for 18 no. 309 ->
18 no. 743 [H.A. 2030], and calibrated homophonic overfitting analysis).

Read-only by default; pass --write to regenerate verified_cat11836.json,
cat11836_codes.tsv, and cat11836_blocks.tsv.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

SOURCE_FILES = [
    {
        "file": "v18_p103.jpg",
        "portal_name": "heinsius_18_GS244_094.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_heinsius/18_244/images/heinsius_18_GS244_094.jpg",
        "role": "vol18_no142_start_p94",
        "dimensions": "872x1379",
        "bytes": 209505,
        "sha256": "5b42c95fe803feb17ea2dc9e8ccab4815e990914ca1c50290ec1b0343181e2dd",
    },
    {
        "file": "v18_p104.jpg",
        "portal_name": "heinsius_18_GS244_095.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_heinsius/18_244/images/heinsius_18_GS244_095.jpg",
        "role": "vol18_no142_cipher_p95",
        "dimensions": "864x1376",
        "bytes": 214363,
        "sha256": "142f7eae4cc8b902f19bb20f09903bbccc00d495139512b5cc2f348415e5fc22",
    },
    {
        "file": "v13_p164.jpg",
        "portal_name": "heinsius_13_GS224_156.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_heinsius/13_224/images/heinsius_13_GS224_156.jpg",
        "role": "vol13_no219_cipher_p156",
        "dimensions": "868x1378",
        "bytes": 227678,
        "sha256": "d7766a8572bc2470b1ed2c899fba7020ed19359bc6bef9906aad95d30df16b97",
    },
    {
        "file": "v18_p456.jpg",
        "portal_name": "heinsius_18_GS244_447.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_heinsius/18_244/images/heinsius_18_GS244_447.jpg",
        "role": "vol18_no743_ha2030_p447",
        "dimensions": "864x1376",
        "bytes": 184031,
        "sha256": "ac048b004c2af4ea83223f91da55f1e497a711f17bf5aa1fd7c12f17e1dde73a",
    },
    {
        "file": "v18_p457.jpg",
        "portal_name": "heinsius_18_GS244_448.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_heinsius/18_244/images/heinsius_18_GS244_448.jpg",
        "role": "vol18_no743_ha2030_p448",
        "dimensions": "872x1379",
        "bytes": 190448,
        "sha256": "21e5f77f7a41b968ca13849903a2ce599d9bf99ce8a8f8edfe0dccb3a54838ff",
    },
]

# Pixel-verified ciphertext blocks (208 tokens in vol. 18 no. 142 + 27 tokens in vol. 13 no. 219 = 235 total).
BLOCKS = [
    ("L142_B1", "18 no. 142 (p. 95, H.A. 1969, 14 Nov 1716)", "ce qui nous fait croire", "de",
     [70, 33, 67, 17, 31, 19, 49, 39, 46, 16, 22, 4, 66, 18, 26, 36, 25, 28, 42, 72, 29, 52, 65, 74, 46, 53, 44, 37]),
    ("L142_B2", "18 no. 142 (p. 95, H.A. 1969, 14 Nov 1716)", "de", "come l'on a fait",
     [68, 55, 46, 54, 49, 58, 52, 25, 1, 28, 51]),
    ("L142_B3", "18 no. 142 (p. 95, H.A. 1969, 14 Nov 1716)", "come l'on a fait", "de toutes les",
     [22, 74, 46, 37, 44, 37, 70, 74, 68, 5, 28, 35, 20, 54, 44, 74, 2, 49, 39, 63, 72]),
    ("L142_B4", "18 no. 142 (p. 95, H.A. 1969, 14 Nov 1716)", "de toutes les", ". J'avois",
     [67, 31, 65, 73, 37, 68, 60, 66, 11, 29, 74, 49, 19, 67, 2, 23, 8, 46, 17, 70, 74, 45, 60, 28, 9, 42, 74, 15, 46, 19, 51, 66, 34]),
    ("L142_B5", "18 no. 142 (p. 95, H.A. 1969, 14 Nov 1716)", "J'avois", "d'ou il semble que",
     [25, 34, 43, 6, 22, 72, 61, 55, 64, 8, 77, 35, 47, 15, 42, 19, 68, 6, 22, 32, 70, 58, 44, 37, 48, 16, 66, 18, 69, 16, 25, 33, 27, 9, 29, 74, 45, 75, 44, 31, 68, 53, 55, 28, 18, 49, 74, 29, 31, 44, 72, 44, 55, 26, 31, 19, 28, 74, 44, 37, 69, 16, 26, 54, 49, 76, 47, 53, 9, 65, 74, 29, 39]),
    ("L142_B6", "18 no. 142 (p. 95, H.A. 1969, 14 Nov 1716)", "d'ou il semble que", ".",
     [65, 76, 47, 53, 26, 59, 28, 16, 63, 34, 47, 53, 22, 33, 48, 57, 70, 52, 49, 32, 47, 53, 54, 26, 54, 66, 3, 42, 74, 68, 67, 2, 25, 60, 44, 54, 48, 13, 65, 38, 42, 19]),
    ("L219_C1", "13 no. 219 (p. 156, H.A. 1725, 16 Mar 1712)", "le comte", "est venu me trouver",
     [27, 33, 57, 25, 47, 28, 59, 19, 60, 11, 40, 25, 47, 15, 52]),
    ("L219_C2", "13 no. 219 (p. 156, H.A. 1725, 16 Mar 1712)", "que le c.te", "avoit pronee",
     [15, 42, 25, 47, 14, 35, 28, 59, 19, 45, 15, 52]),
]


def calc_ic(seq: list[int]) -> float:
    c = Counter(seq)
    n = len(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def build_payload() -> tuple[dict, list[dict], list[dict]]:
    for sf in SOURCE_FILES:
        lp = HERE / "_ia" / sf["file"]
        if lp.is_file():
            actual = hashlib.sha256(lp.read_bytes()).hexdigest()
            if actual != sf["sha256"]:
                raise RuntimeError(f"SHA-256 mismatch for {sf['file']}: {actual} != {sf['sha256']}")

    b142 = [b for b in BLOCKS if b[0].startswith("L142_")]
    b219 = [b for b in BLOCKS if b[0].startswith("L219_")]
    seq142 = [x for _, _, _, _, s in b142 for x in s]
    seq219 = [x for _, _, _, _, s in b219 for x in s]
    seq_all = seq142 + seq219

    c142 = Counter(seq142)
    c219 = Counter(seq219)
    c_all = Counter(seq_all)

    bg142 = Counter((s[i], s[i + 1]) for _, _, _, _, s in b142 for i in range(len(s) - 1))
    tg142 = Counter((s[i], s[i + 1], s[i + 2]) for _, _, _, _, s in b142 for i in range(len(s) - 2))
    rep_bg142 = [{"bigram": f"{a} {b}", "count": v} for (a, b), v in bg142.most_common() if v >= 3]
    rep_tg142 = [{"trigram": f"{a} {b} {c}", "count": v} for (a, b, c), v in tg142.most_common() if v >= 2]

    overlap_219_142 = sorted(set(seq219) & set(seq142))
    only_219 = sorted(set(seq219) - set(seq142))
    missing_142 = sorted(set(range(1, 78)) - set(seq142))

    # Build code TSV (only active codes occurring >= 1 time in combined corpus)
    code_rows: list[dict] = []
    for code in sorted(c_all):
        code_rows.append({
            "code": str(code),
            "count_total": str(c_all[code]),
            "count_142": str(c142[code]),
            "count_219": str(c219[code]),
            "in_142": "yes" if c142[code] > 0 else "no",
            "in_219": "yes" if c219[code] > 0 else "no",
        })

    block_rows: list[dict] = []
    for bid, src, ctx_l, ctx_r, seq in BLOCKS:
        block_rows.append({
            "block_id": bid,
            "source_letter": src,
            "token_count": str(len(seq)),
            "context_before": ctx_l,
            "context_after": ctx_r,
            "tokens": " ".join(str(x) for x in seq),
        })

    vj = {
        "catalogue_id": 11836,
        "title": "H.W. Rumpf to Abel Tassin d'Alonne, cipher left unread, Stockholm, 14 November 1716, with letters of 1712 and 1718",
        "shelfmark": "Nationaal Archief, The Hague, 3.01.19 Heinsius, inv. 1969, 1725 and 2030; Briefwisseling Heinsius 18 no. 142 (p. 95), 13 no. 219 (p. 156), and 18 no. 743 (pp. 447-448, H.A. 2030)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "catalog_correction": "Catalogue cites '18 no. 309', which in Briefwisseling Heinsius vol. 18 (p. 194) is a Sauniere de l'Hermitage letter (16 March 1717). H.W. Rumpf's H.A. 2030 dispatch of 2 April 1718 (referencing his 19 and 23 March 1718 letters) is vol. 18 no. 743 (pp. 447-448), printed already deciphered in italics.",
        "source_files": SOURCE_FILES,
        "stats": {
            "blocks_142": len(b142),
            "tokens_142": len(seq142),
            "unique_142": len(c142),
            "min_code_142": min(seq142),
            "max_code_142": max(seq142),
            "ic_142": calc_ic(seq142),
            "blocks_219": len(b219),
            "tokens_219": len(seq219),
            "unique_219": len(c219),
            "ic_219": calc_ic(seq219),
            "total_tokens": len(seq_all),
            "total_unique_codes": len(c_all),
            "ic_combined": calc_ic(seq_all),
            "overlap_219_in_142": len(overlap_219_142),
            "codes_only_in_219": only_219,
            "missing_142_in_1_to_77": missing_142,
        },
        "repeated_bigrams_142_ge3": rep_bg142,
        "repeated_trigrams_142_ge2": rep_tg142,
        "shared_219_motifs": {
            "25 47": "C1 pos 4-5 & 12-13; C2 pos 3-4",
            "28 59 19": "C1 pos 6-8; C2 pos 7-9",
            "15 52": "C1 pos 14-15; C2 pos 11-12",
            "47 15 42 (cross-letter)": "219 C1->47 15 and C2->15 42; 142 B5 contains 47 15 42 19",
        },
        "negative_sweeps": [
            {"method": "real_french_calibration_p95", "result": "-3.87/quadgram on n=195 clear Rumpf French from same page"},
            {"method": "fr26_homophonic_sa_unconstrained_soft_lam3", "result": "-3.81/quadgram (overfits past real French -3.87/q without valid text)"},
            {"method": "fr26_homophonic_sa_drop74_lam3", "result": "-3.76/quadgram (overfits past real French -3.87/q without valid text)"},
            {"method": "fr26_homophonic_sa_cap_e6c3_lam8", "result": "-4.27/quadgram (non-French output)"},
            {"method": "fr26_homophonic_sa_b2_cribs_5", "result": "-4.53 to -4.77/quadgram (non-French output)"},
            {"method": "modular_collapse_and_shift_mod20_to_26", "result": "noise (-5.51 to -5.94/quadgram); no periodic IC spike"},
        ],
    }
    return vj, code_rows, block_rows


def write_tsv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    vj, code_rows, block_rows = build_payload()
    st = vj["stats"]
    vj_path = HERE / "verified_cat11836.json"
    c_path = HERE / "cat11836_codes.tsv"
    b_path = HERE / "cat11836_blocks.tsv"

    if args.write:
        vj_path.write_text(json.dumps(vj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_tsv(c_path, code_rows, ["code", "count_total", "count_142", "count_219", "in_142", "in_219"])
        write_tsv(b_path, block_rows, ["block_id", "source_letter", "token_count", "context_before", "context_after", "tokens"])
        print(f"WROTE outputs: 142={st['tokens_142']} tokens ({st['unique_142']} uniq, IC={st['ic_142']}), 219={st['tokens_219']} tokens ({st['unique_219']} uniq, IC={st['ic_219']}), combined={st['total_tokens']} ({st['total_unique_codes']} uniq, IC={st['ic_combined']})")
    else:
        if vj_path.is_file():
            existing = json.loads(vj_path.read_text(encoding="utf-8"))
            if existing != vj:
                print("REPLAY_MISMATCH: verified_cat11836.json differs", file=sys.stderr)
                return 1
        print(f"REPLAY_OK: cat11836 combined={st['total_tokens']} tokens, {st['total_unique_codes']} unique codes, IC_142={st['ic_142']}, IC_219={st['ic_219']}, IC_comb={st['ic_combined']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
