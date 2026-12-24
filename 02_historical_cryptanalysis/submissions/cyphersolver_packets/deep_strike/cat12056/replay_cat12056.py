#!/usr/bin/env python3
"""Standalone deterministic replay for Catalogue #12056 (NARA M316, 3 Soviet four-figure radiograms).

Reproduces:
  1. Triple-marker framing law M [8 groups] M [body] M [trailer].
  2. Exact group-count trailer law (7533 9933 -> 75 groups = 74 visible + 1 dropped in gap; 4533 9933 -> 45 groups).
  3. Period-2 phase bands, IC values, and exact even/odd phase flip across the 046-0258b gap.
  4. Locked single-table cross-correlation across all 12 streams (mod 100 and non-carrying digit-wise mod 10),
     including 047-0161c period-2 proof and 0258_p1_12 mod-10 jump (0.658 -> 0.812).
  5. Within-group mod-10 identity excess in 046-0258b (11/71) and lag-1 adjacent-pair same-rate / bigram-IC paradox.

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ic(vals: list[int]) -> float:
    n = len(vals)
    if n < 2:
        return 0.0
    c = Counter(vals)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def circ_span(vals: list[int]) -> tuple[int, int]:
    s = sorted(set(vals))
    if len(s) <= 1:
        return 0, s[0] if s else 0
    gaps = [(s[(i + 1) % len(s)] - s[i]) % 100 for i in range(len(s))]
    mg = max(gaps)
    mi = gaps.index(mg)
    return 100 - mg, s[(mi + 1) % len(s)]


def hist100(vals: list[int]) -> list[float]:
    h = [0.0] * 100
    for v in vals:
        h[v % 100] += 1.0
    return h


def cos_sim(a: list[float], b: list[float]) -> float:
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / (na * nb)


def max_xcorr_mod100(h1: list[float], h2: list[float]) -> tuple[float, int]:
    best = (-1.0, 0)
    for s in range(100):
        # shift h2 by -s: h2[(x + s) % 100] aligned to h1[x]
        h2s = [h2[(i + s) % 100] for i in range(100)]
        c = cos_sim(h1, h2s)
        if c > best[0]:
            best = (c, s)
    return best


def max_xcorr_mod10(m1: list[float], m2: list[float]) -> tuple[float, int, int]:
    best = (-1.0, 0, 0)
    for dt in range(10):
        for du in range(10):
            m2s = [0.0] * 100
            for t in range(10):
                for u in range(10):
                    m2s[t * 10 + u] = m2[((t + dt) % 10) * 10 + ((u + du) % 10)]
            c = cos_sim(m1, m2s)
            if c > best[0]:
                best = (c, dt, du)
    return best


def main() -> int:
    with (HERE / "cat12056_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    by_frame: dict[str, list[dict[str, str]]] = {}
    for r in rows:
        by_frame.setdefault(r["frame"], []).append(r)

    summary: dict[str, object] = {"total_groups": len(rows), "frames": {}}
    frames_out: dict[str, object] = {}

    for fr, frows in sorted(by_frame.items()):
        markers = [r for r in frows if r["section"] == "marker"]
        hdr8 = [r for r in frows if r["section"] == "hdr8"]
        payload = [r for r in frows if r["section"] in ("hdr8", "body", "body_pre", "body_post")]
        trailer = [r["group"] for r in frows if r["section"] == "trailer"]
        info: dict[str, object] = {
            "total": len(frows),
            "marker_values": sorted({r["group"] for r in markers}),
            "marker_count": len(markers),
            "hdr8_count": len(hdr8),
            "visible_payload_groups": len(payload),
            "trailer": trailer,
        }
        if fr == "046-0258b":
            pre_all = [r["group"] for r in frows if r["section"] in ("hdr8", "body_pre")]
            pre = [g for g in pre_all if g.isdigit()]
            post = [r["group"] for r in frows if r["section"] == "body_post" and r["group"].isdigit()]
            info["trailer_declared_count"] = int(trailer[0][:2])
            info["implied_missing_gap_groups"] = int(trailer[0][:2]) - len(payload)
            info["pre_phase0_ic_d12"] = round(ic([int(g[:2]) for g in pre[0::2]]), 4)
            info["pre_phase1_ic_d12"] = round(ic([int(g[:2]) for g in pre[1::2]]), 4)
            info["pre_phase0_ic_d34"] = round(ic([int(g[2:]) for g in pre[0::2]]), 4)
            info["pre_phase1_ic_d34"] = round(ic([int(g[2:]) for g in pre[1::2]]), 4)
            info["post_even_d12_in_pre_odd_band"] = all(10 <= int(g[:2]) <= 39 for g in post[0::2])
            info["post_odd_d12_in_pre_even_band"] = all(30 <= int(g[:2]) <= 60 for g in post[1::2])
        elif fr == "046-1164b":
            hb = [r["group"] for r in frows if r["section"] in ("hdr8", "body") and r["group"].isdigit()]
            info["p0_d12_span"] = list(circ_span([int(g[:2]) for g in hb[0::2]]))
            info["p1_d12_span"] = list(circ_span([int(g[:2]) for g in hb[1::2]]))
            info["p0_d34_span"] = list(circ_span([int(g[2:]) for g in hb[0::2]]))
            info["p1_d34_span"] = list(circ_span([int(g[2:]) for g in hb[1::2]]))
            info["p1_d34_span_no_pad00"] = list(circ_span([int(g[2:]) for g in hb[1::2][:-1]]))
        elif fr == "047-0161c":
            hb_all = [r["group"] for r in frows if r["section"] in ("hdr8", "body")]
            hb = [g for g in hb_all if g.isdigit()]
            body = [r["group"] for r in frows if r["section"] == "body" and r["group"].isdigit()]
            info["trailer_declared_count"] = int(trailer[0][:2])
            info["trailer_count_matches_payload"] = int(trailer[0][:2]) == len(payload)
            info["d12_span"] = list(circ_span([int(g[:2]) for g in hb]))
            info["d34_span"] = list(circ_span([int(g[2:]) for g in hb]))
            info["d34_body_ic"] = round(ic([int(g[2:]) for g in body]), 4)
            info["oscillating_9203_9412"] = "9203 9412 9203 9412 9203" in " ".join(body)
        frames_out[fr] = info

    summary["frames"] = frames_out

    # Deep structural cross-stream proofs (12 streams)
    f0258 = by_frame["046-0258b"]
    pre0258 = [r["group"] for r in f0258 if r["section"] in ("hdr8", "body_pre")]
    post0258 = [r["group"] for r in f0258 if r["section"] == "body_post"]
    p0_0258 = [g for g in pre0258[0::2] if g.isdigit()] + [g for g in post0258[1::2] if g.isdigit()]
    p1_0258 = [g for g in pre0258[1::2] if g.isdigit()] + [g for g in post0258[0::2] if g.isdigit()]

    hb1164 = [r["group"] for r in by_frame["046-1164b"] if r["section"] in ("hdr8", "body") and r["group"].isdigit()]
    hb0161 = [r["group"] for r in by_frame["047-0161c"] if r["section"] in ("hdr8", "body")]

    s12 = {
        "0258_p0_12": [int(g[:2]) for g in p0_0258],
        "0258_p0_34": [int(g[2:]) for g in p0_0258[:-1]],
        "0258_p1_12": [int(g[:2]) for g in p1_0258],
        "0258_p1_34": [int(g[2:]) for g in p1_0258],
        "1164_p0_12": [int(g[:2]) for g in hb1164[0::2]],
        "1164_p0_34": [int(g[2:]) for g in hb1164[0::2]],
        "1164_p1_12": [int(g[:2]) for g in hb1164[1::2]],
        "1164_p1_34": [int(g[2:]) for g in hb1164[1::2][:-1]],
        "0161_p0_12": [int(g[:2]) for g in hb0161[0::2] if g.isdigit()],
        "0161_p0_34": [int(g[2:]) for g in hb0161[0::2] if g.isdigit()],
        "0161_p1_12": [int(g[:2]) for g in hb0161[1::2] if g.isdigit()],
        "0161_p1_34": [int(g[2:]) for g in hb0161[1::2] if g.isdigit()],
    }

    h_0258_p0_12 = hist100(s12["0258_p0_12"])
    h_0258_p0_34 = hist100(s12["0258_p0_34"])
    c_p0, sh_p0 = max_xcorr_mod100(h_0258_p0_12, h_0258_p0_34)
    pooled_p0_vals = s12["0258_p0_12"] + [(v - sh_p0) % 100 for v in s12["0258_p0_34"]]

    # Locked n=73 templates under mod 100 (s=23) and non-carrying mod 10 (dt=2, du=3)
    h_ref_100 = hist100(pooled_p0_vals)
    c10_p0, dt_p0, du_p0 = max_xcorr_mod10(h_0258_p0_12, h_0258_p0_34)
    h_ref_10 = [0.0] * 100
    for v in s12["0258_p0_12"]:
        h_ref_10[v] += 1.0
    for v in s12["0258_p0_34"]:
        t = (v // 10 - dt_p0) % 10
        u = (v % 10 - du_p0) % 10
        h_ref_10[t * 10 + u] += 1.0

    # Key template matches across all 10 other streams
    m100_0161_p0_34 = max_xcorr_mod100(h_ref_100, hist100(s12["0161_p0_34"]))
    m10_0161_p0_34 = max_xcorr_mod10(h_ref_10, hist100(s12["0161_p0_34"]))
    m100_0258_p1_12 = max_xcorr_mod100(h_ref_100, hist100(s12["0258_p1_12"]))
    m10_0258_p1_12 = max_xcorr_mod10(h_ref_10, hist100(s12["0258_p1_12"]))
    m100_0258_p1_34 = max_xcorr_mod100(h_ref_100, hist100(s12["0258_p1_34"]))
    m100_1164_p0_34_vs_0258_p1_34 = max_xcorr_mod100(hist100(s12["0258_p1_34"]), hist100(s12["1164_p0_34"]))

    # 047-0161c internal period-2 proof (p0 vs p1)
    c0161_d12_0 = cos_sim(hist100(s12["0161_p0_12"]), hist100(s12["0161_p1_12"]))
    c0161_d12_best = max_xcorr_mod100(hist100(s12["0161_p0_12"]), hist100(s12["0161_p1_12"]))
    c0161_d34_0 = cos_sim(hist100(s12["0161_p0_34"]), hist100(s12["0161_p1_34"]))
    c0161_d34_best = max_xcorr_mod100(hist100(s12["0161_p0_34"]), hist100(s12["0161_p1_34"]))

    # Mean cross-correlation over all 10 other streams: mod 100 vs non-carrying mod 10
    others = [k for k in s12 if k not in ("0258_p0_12", "0258_p0_34")]
    mean_m100 = sum(max_xcorr_mod100(h_ref_100, hist100(s12[k]))[0] for k in others) / len(others)
    mean_m10 = sum(max_xcorr_mod10(h_ref_10, hist100(s12[k]))[0] for k in others) / len(others)

    # Within-group mod-10 identity count in 046-0258b (K0=3053, K1=1792, excluding damaged/smudge 6055 & pad 4011)
    def dec_m10_pair(g: str, k: tuple[int, int, int, int]) -> tuple[int, int]:
        a = ((int(g[0]) - k[0]) % 10) * 10 + ((int(g[1]) - k[1]) % 10)
        b = ((int(g[2]) - k[2]) % 10) * 10 + ((int(g[3]) - k[3]) % 10)
        return a, b

    w_0258 = []
    for g in p0_0258[:-1]:
        if g != "6055":
            w_0258.append(dec_m10_pair(g, (3, 0, 5, 3)))
    for g in p1_0258:
        w_0258.append(dec_m10_pair(g, (1, 7, 9, 2)))
    same_within_0258_m10 = sum(1 for a, b in w_0258 if a == b)

    # Locked 0258_p0 within-group mod-100 same count (shift=23 only, n=36)
    p0_pairs_100 = [((int(g[:2]) - 30) % 100, (int(g[2:]) - 53) % 100) for g in p0_0258[:-1]]
    same_within_0258_p0_100 = sum(1 for a, b in p0_pairs_100 if a == b)

    summary["deep_structural_proofs"] = {
        "0258_p0_d12_vs_d34_mod100_cos": round(c_p0, 4),
        "0258_p0_d12_vs_d34_mod100_shift": sh_p0,
        "0258_p0_pooled_uniq": len(set(pooled_p0_vals)),
        "0258_p0_pooled_ic": round(ic(pooled_p0_vals), 4),
        "0161_p0_34_vs_href_mod100": [round(m100_0161_p0_34[0], 4), m100_0161_p0_34[1]],
        "0161_p0_34_vs_href_mod10": [round(m10_0161_p0_34[0], 4), m10_0161_p0_34[1], m10_0161_p0_34[2]],
        "0258_p1_12_vs_href_mod100": [round(m100_0258_p1_12[0], 4), m100_0258_p1_12[1]],
        "0258_p1_12_vs_href_mod10": [round(m10_0258_p1_12[0], 4), m10_0258_p1_12[1], m10_0258_p1_12[2]],
        "0258_p1_34_vs_href_mod100": [round(m100_0258_p1_34[0], 4), m100_0258_p1_34[1]],
        "1164_p0_34_vs_0258_p1_34_mod100": [round(m100_1164_p0_34_vs_0258_p1_34[0], 4), m100_1164_p0_34_vs_0258_p1_34[1]],
        "0161_p0_vs_p1_d12_cos0_vs_best": [round(c0161_d12_0, 4), round(c0161_d12_best[0], 4), c0161_d12_best[1]],
        "0161_p0_vs_p1_d34_cos0_vs_best": [round(c0161_d34_0, 4), round(c0161_d34_best[0], 4), c0161_d34_best[1]],
        "mean_10stream_cos_mod100": round(mean_m100, 4),
        "mean_10stream_cos_mod10": round(mean_m10, 4),
        "0258_within_group_same_mod10": [same_within_0258_m10, len(w_0258)],
        "0258_p0_within_group_same_mod100": [same_within_0258_p0_100, len(p0_pairs_100)],
    }

    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
