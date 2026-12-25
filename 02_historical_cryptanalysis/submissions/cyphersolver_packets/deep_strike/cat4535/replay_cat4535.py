#!/usr/bin/env python3
"""Deterministic statistical & LEE replay for Cat #4535 pooled with #4533, #4534, and #4536.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK_CELLS = 23600  # 236 content pages (pp. 1-214 vocab + pp. 217-238 geography) x 100 rows
ANCHOR_POOL = 306   # evora1913 (191) + hintze1903 (50) + sabugosa1910 (87) unique cells


def binom_tail(k: int, n: int, p: float = 0.1) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def exact_span_p(n: int, w: int, m: int = 1000) -> float:
    """Exact probability that n uniform integers in 0..m-1 have max-min <= w."""
    return (m - w) * ((w + 1) / m) ** n - (m - w - 1) * (w / m) ** n


def main() -> int:
    with (HERE / "cat4535_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))

    by_doc: dict[str, list[dict[str, str]]] = {}
    for r in rows:
        by_doc.setdefault(r["doc_id"], []).append(r)

    # 1. d3 == 1 anomaly on non-zero-lead 5-digit groups of #4534 and #4536_p4
    nz5_4534 = [r["num_token"] for r in by_doc["cat4534"] if len(r["num_token"]) == 5 and not r["num_token"].startswith("0")]
    nz5_p4 = [r["num_token"] for r in by_doc["cat4536_p4"] if len(r["num_token"]) == 5 and not r["num_token"].startswith("0")]
    k_4534 = sum(1 for x in nz5_4534 if x[2] == "1")
    k_p4 = sum(1 for x in nz5_p4 if x[2] == "1")
    k_pool = k_4534 + k_p4
    n_pool = len(nz5_4534) + len(nz5_p4)
    p_d3_pool = binom_tail(k_pool, n_pool, 0.1)

    # 2. Exact d3d4d5 span laws on distinct 5-digit groups of #4533, #4534, #4536_p4
    span_stats = {}
    for doc_id in ("cat4533", "cat4534", "cat4536_p4"):
        d5 = sorted({int(r["num_token"][2:]) for r in by_doc[doc_id] if len(r["num_token"]) == 5})
        # Count distinct 5-digit tokens (not distinct pages)
        toks5 = sorted({r["num_token"] for r in by_doc[doc_id] if len(r["num_token"]) == 5})
        pvals = [int(t[2:]) for t in toks5]
        sp = max(pvals) - min(pvals)
        raw_p = exact_span_p(len(toks5), sp, 1000)
        span_stats[doc_id] = {
            "n_distinct_5d": len(toks5),
            "min": min(pvals),
            "max": max(pvals),
            "span": sp,
            "raw_p": f"{raw_p:.3e}",
            "bonf60_p": f"{min(1.0, raw_p * 60):.3e}",
        }

    # 3. Cross-doc (page=122, row=19) + plural -s collision between #4535 and #4536_p4
    c4535 = {(r["dc_page"], r["dc_row"], r["suffix"]): r["num_token"] for r in by_doc["cat4535"] if r["dc_page"]}
    cp4 = {(r["dc_page"], r["dc_row"], r["suffix"]): r["num_token"] for r in by_doc["cat4536_p4"] if r["dc_page"]}
    shared_exact = sorted([list(k) for k in set(c4535.keys()) & set(cp4.keys())])
    n_s_4535 = sum(1 for r in by_doc["cat4535"] if r["suffix"] == "s")
    n_s_p4 = sum(1 for r in by_doc["cat4536_p4"] if r["suffix"] == "s")
    p_coll_s = 1.0 - (1.0 - 1.0 / BOOK_CELLS) ** (n_s_4535 * n_s_p4)

    # 4. Valid additive offset bounds K for uniform 238-pp codebook
    all_p_4534 = [int(r["dc_page"]) for r in by_doc["cat4534"]]
    k_min_4534, k_max_4534 = max(all_p_4534) - 238, min(all_p_4534) - 1
    all_p_4533 = [int(r["dc_page"]) for r in by_doc["cat4533"]]
    k_min_4533_238, k_max_4533_238 = max(all_p_4533) - 238, min(all_p_4533) - 1
    k_min_4533_214 = max(all_p_4533) - 214

    # 5. Look-elsewhere expected random hits across valid offset grids
    p_cell = ANCHOR_POOL / BOOK_CELLS
    lee_4533_e = len({r["num_token"] for r in by_doc["cat4533"]}) * (k_max_4533_238 - k_min_4533_214 + 2) * p_cell
    lee_4534_e = len({r["num_token"] for r in by_doc["cat4534"]}) * (k_max_4534 - k_min_4534 + 1) * p_cell

    out = {
        "status": "REPLAY_OK",
        "total_pooled_groups": len(rows),
        "doc_counts": {k: len(v) for k, v in sorted(by_doc.items())},
        "d3_eq_1_cat4534": f"{k_4534}/{len(nz5_4534)}",
        "d3_eq_1_cat4536_p4": f"{k_p4}/{len(nz5_p4)}",
        "d3_eq_1_pooled": f"{k_pool}/{n_pool}",
        "raw_p_d3_pooled": f"{p_d3_pool:.3e}",
        "bonf50_p_d3_pooled": f"{min(1.0, p_d3_pool * 50):.3e}",
        "span_laws": span_stats,
        "shared_cell_and_suffix_4535_p4": shared_exact,
        "plural_s_counts_4535_p4": [n_s_4535, n_s_p4],
        "p_plural_s_collision": f"{p_coll_s:.3e}",
        "valid_K_4534_238pp": [k_min_4534, k_max_4534],
        "valid_K_4533_238pp": [k_min_4533_238, k_max_4533_238],
        "valid_K_4533_214pp_vocab": [k_min_4533_214, k_max_4533_238],
        "lee_expected_random_hits_4533_25K": round(lee_4533_e, 2),
        "lee_expected_random_hits_4534_4K": round(lee_4534_e, 2),
        "max_page_4535_pfirst": max(int(r["dc_page"]) for r in by_doc["cat4535"]),
        "max_page_4536p4_rfirst": max(int(r["dc_page"]) for r in by_doc["cat4536_p4"]),
    }
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
