#!/usr/bin/env python3
"""Strike 1: Wildcard-preserving copy-jam / hyphen-jitter / drop-insert / shift repair on all 6 open 1918 ADFGVX msgs."""
from __future__ import annotations

import json
import pathlib
import numpy as np

WORKDIR = pathlib.Path(__file__).resolve().parent
D22 = WORKDIR.parent.parent / "sortie22" / "hunt22a_wwi_targets"
LM_PATH = WORKDIR.parent.parent / "sortie20" / "hunt20a_wwi_domain_lm" / "wwi_de_nosp_qg_f32.bin"
HDR = "ADFGVX"

QG = np.fromfile(LM_PATH, dtype=np.float32)
assert QG.size == 26**4


def build_sq_lut(sq36: str) -> dict[str, int]:
    d = {}
    for i, ch in enumerate(sq36):
        code = ord(ch) - 65 if "A" <= ch <= "Z" else (26 + ord(ch) - 48 if "0" <= ch <= "9" else 36)
        d[HDR[i // 6] + HDR[i % 6]] = code
    return d


def dec_adfgvx(ct: str, ord0: list[int], sq_lut: dict[str, int]) -> list[int]:
    k = len(ord0)
    n = len(ct)
    rows = n // k
    rem = n - rows * k
    cols = {}
    pos = 0
    for c in ord0:
        ln = rows + (1 if c < rem else 0)
        cols[c] = ct[pos : pos + ln]
        pos += ln
    mid = []
    for r in range(rows):
        for c in range(k):
            mid.append(cols[c][r])
    for c in range(rem):
        mid.append(cols[c][rows])
    out = []
    for i in range(0, len(mid) - 1, 2):
        out.append(sq_lut.get(mid[i] + mid[i + 1], 36))
    return out


def codes_to_str(codes: list[int]) -> str:
    return "".join(chr(65 + c) if c < 26 else (chr(48 + c - 26) if c < 36 else "?") for c in codes)


def score_qg_strict(codes: list[int]) -> float:
    """Real German QG with strong penalty for excessive digits/unknowns (zero warmup cheating)."""
    tot = len(codes)
    if tot < 6:
        return -10.0
    s = 0.0
    cnt = 0
    bad = 0
    run = 0
    idx = 0
    for ch in codes:
        if ch < 26:
            if run < 3:
                idx = idx * 26 + ch
            else:
                idx = (idx % 17576) * 26 + ch
                s += float(QG[idx])
                cnt += 1
            run += 1
        else:
            bad += 1
            run = 0
            idx = 0
    if cnt < 4:
        return -10.0
    # Allow ~15% natural digits/hyphens in genuine military ADFGVX
    return (s / cnt) - 2.0 * max(0.0, (bad / tot) - 0.15)


def score_bg_letters_fast(codes: list[int]) -> float:
    """Count frequent German bigrams & penalize impossible QG for ultra-fast pre-screening."""
    return score_qg_strict(codes)


def run_runs_split(raw: str) -> list[tuple[bool, str]]:
    out = []
    i = 0
    while i < len(raw):
        is_h = raw[i] == "-"
        j = i
        while j < len(raw) and (raw[j] == "-") == is_h:
            j += 1
        out.append((is_h, raw[i:j]))
        i = j
    return out


def main() -> None:
    ad = json.loads((D22 / "open_adfgvx_clusters.json").read_text(encoding="utf-8"))
    hk = json.loads((D22 / "known_adfgvx_halfkeys.json").read_text(encoding="utf-8"))
    msgs = {m["slug"]: m for m in ad["open_messages"]}
    keys = hk["keys"]
    sq_luts = {k["key_day"]: build_sq_lut(k["square_36"]) for k in keys}

    # Verify positive control scoring benchmark first!
    ctrl_info = []
    for kday, cobj in ad["positive_controls"].items():
        p0 = cobj["parts"][0]
        ct = p0["ct"] if isinstance(p0, dict) else str(p0)
        codes = dec_adfgvx(ct, cobj["order_0based"], build_sq_lut(cobj["square_36"]))
        sc = score_qg_strict(codes)
        print(f"CTRL {kday}: QG_strict={sc:.4f} | {codes_to_str(codes)[:70]}")
        ctrl_info.append({"key_day": kday, "qg_strict": round(sc, 4)})

    report = {"controls": ctrl_info, "p70b_deep": {}, "all_open_exact_and_shift": [], "all_open_single_indel": []}

    # --- 1. DEEP COPY-JAM REPAIR ON p70b UNDER key-1918-10-04 ---
    p70b_raw = msgs["childs-ef-p70b-adfgvx"]["raw_ct_with_hyphens"]
    k04 = [k for k in keys if k["key_day"] == "key-1918-10-04"][0]
    ord04 = k04["order_0based"]
    inv04 = [0] * 22
    for j, c in enumerate(ord04):
        inv04[c] = j
    lut04 = sq_luts["key-1918-10-04"]

    # 1a. Hyphen-run jitter: p70b has 4 hyphen runs: '--', '--', '-', '--'
    segs = run_runs_split(p70b_raw)
    h_idx = [i for i, (is_h, _) in enumerate(segs) if is_h]
    print(f"\n=== p70b HYPHEN RUNS: {[(i, len(segs[i][1])) for i in h_idx]} ===")
    best_jit = []
    # Test delta in {-2, -1, 0, +1, +2} clamped to >= 0 for each of the 4 runs (5^4 = 625)
    from itertools import product
    for deltas in product([-2, -1, 0, 1, 2], repeat=len(h_idx)):
        parts = [s for _, s in segs]
        for idx, dl in zip(h_idx, deltas):
            nl = max(0, len(parts[idx]) + dl)
            parts[idx] = "-" * nl
        cand = "".join(parts)
        for tag, o in [("ord", ord04), ("inv", inv04)]:
            codes = dec_adfgvx(cand, o, lut04)
            sc = score_qg_strict(codes)
            best_jit.append((sc, tag, deltas, len(cand), codes_to_str(codes)))
    best_jit.sort(key=lambda x: x[0], reverse=True)
    print("Top 5 p70b hyphen-jitter under key-1918-10-04:")
    for row in best_jit[:5]:
        print(f"  QG={row[0]:.4f} {row[1]} deltas={row[2]} len={row[3]}  {row[4]}")
    report["p70b_deep"]["hyphen_jitter_top5"] = [
        {"qg": round(r[0], 4), "dir": r[1], "deltas": list(r[2]), "len": r[3], "pt": r[4]} for r in best_jit[:5]
    ]

    # 1b. Exact leading/trailing pad/drop + single char shift (0..12 pad, 0..8 drop) under ALL 21 keys (ord + inv)
    print("\n=== ALL 6 OPEN MSGS: EXACT + LEAD/TRAIL PAD/DROP (0..10) x ALL 21 KEYS ===")
    for slug, m in msgs.items():
        raw = m["raw_ct_with_hyphens"]
        best = (-10.0, "", "", 0, 0, "")
        for kk in keys:
            kday = kk["key_day"]
            ord0 = kk["order_0based"]
            inv0 = [0] * len(ord0)
            for j, c in enumerate(ord0):
                inv0[c] = j
            lut = sq_luts[kday]
            for tag, o in [("ord", ord0), ("inv", inv0)]:
                # Exact raw + lead pad 0..8 + trail pad 0..4 + lead drop 0..4
                for lp in range(0, 9):
                    for tp in range(0, 5):
                        if (len(raw) + lp + tp) % 2 != 0:
                            continue
                        cand = ("-" * lp) + raw + ("-" * tp)
                        sc = score_qg_strict(dec_adfgvx(cand, o, lut))
                        if sc > best[0]:
                            best = (sc, kday, f"{tag}_lp{lp}_tp{tp}", lp, tp, codes_to_str(dec_adfgvx(cand, o, lut)))
                for ld in range(1, 7):
                    cand = raw[ld:]
                    sc = score_qg_strict(dec_adfgvx(cand, o, lut))
                    if sc > best[0]:
                        best = (sc, kday, f"{tag}_ld{ld}", -ld, 0, codes_to_str(dec_adfgvx(cand, o, lut)))
                for td in range(1, 7):
                    cand = raw[:-td]
                    sc = score_qg_strict(dec_adfgvx(cand, o, lut))
                    if sc > best[0]:
                        best = (sc, kday, f"{tag}_td{td}", 0, -td, codes_to_str(dec_adfgvx(cand, o, lut)))
        print(f"  {slug:24s} best={best[1]:15s} {best[2]:14s} QG={best[0]:.4f}  {best[5][:72]}")
        report["all_open_exact_and_shift"].append({
            "slug": slug, "best_key": best[1], "edit": best[2], "qg": round(best[0], 4), "pt": best[5],
        })

    # 1c. Exact single-position INSERTION ('-') or DELETION across EVERY position of p70b, p73a, p145a, p198d, p194d, p170a
    print("\n=== ALL 6 OPEN MSGS: SINGLE-POSITION INSERT/DELETE x TOP 5 CHI2 KEYS (incl. key-1918-10-04) ===")
    for slug, m in msgs.items():
        raw = m["raw_ct_with_hyphens"]
        cand_days = list({x["key_day"] for x in m["top_3_solved_keyday_chi2"]} | {"key-1918-10-04", "key-1918-11-04", "key-1918-11-07", "key-1918-11-13a", "key-1918-11-13b"})
        best = (-10.0, "", "", -1, "")
        for kk in keys:
            if kk["key_day"] not in cand_days:
                continue
            ord0 = kk["order_0based"]
            lut = sq_luts[kk["key_day"]]
            # Insert 1 or 2 '-' at every position (stride 1)
            for ins_len in (1, 2):
                pad = "-" * ins_len
                for pos in range(0, len(raw) + 1):
                    cand = raw[:pos] + pad + raw[pos:]
                    sc = score_qg_strict(dec_adfgvx(cand, ord0, lut))
                    if sc > best[0]:
                        best = (sc, kk["key_day"], f"ins{ins_len}", pos, codes_to_str(dec_adfgvx(cand, ord0, lut)))
            # Delete 1 char at every position
            for pos in range(len(raw)):
                cand = raw[:pos] + raw[pos + 1 :]
                sc = score_qg_strict(dec_adfgvx(cand, ord0, lut))
                if sc > best[0]:
                    best = (sc, kk["key_day"], "del1", pos, codes_to_str(dec_adfgvx(cand, ord0, lut)))
        print(f"  {slug:24s} best={best[1]:15s} {best[2]}@{best[3]:3d} QG={best[0]:.4f}  {best[4][:72]}")
        report["all_open_single_indel"].append({
            "slug": slug, "best_key": best[1], "op": best[2], "pos": best[3], "qg": round(best[0], 4), "pt": best[4],
        })

    # 1d. Column-swap / 1-column-rotation / cyclic shift of key-1918-10-04 on p70b (206 chars)
    print("\n=== p70b UNDER key-1918-10-04: ALL 22 CYCLIC SHIFTS + ALL 231 1-SWAP + REVERSED KEY ===")
    best_mut = (-10.0, "", "")
    for sh in range(22):
        o = ord04[sh:] + ord04[:sh]
        sc = score_qg_strict(dec_adfgvx(p70b_raw, o, lut04))
        if sc > best_mut[0]:
            best_mut = (sc, f"rol_{sh}", codes_to_str(dec_adfgvx(p70b_raw, o, lut04)))
    for i in range(22):
        for j in range(i + 1, 22):
            o = list(ord04)
            o[i], o[j] = o[j], o[i]
            sc = score_qg_strict(dec_adfgvx(p70b_raw, o, lut04))
            if sc > best_mut[0]:
                best_mut = (sc, f"swap_{i}_{j}", codes_to_str(dec_adfgvx(p70b_raw, o, lut04)))
    o_rev = list(reversed(ord04))
    sc_rev = score_qg_strict(dec_adfgvx(p70b_raw, o_rev, lut04))
    if sc_rev > best_mut[0]:
        best_mut = (sc_rev, "rev", codes_to_str(dec_adfgvx(p70b_raw, o_rev, lut04)))
    print(f"  Best p70b key-1918-10-04 mutation: {best_mut[1]} QG={best_mut[0]:.4f}  {best_mut[2]}")
    report["p70b_deep"]["key_oct04_mutations_best"] = {"op": best_mut[1], "qg": round(best_mut[0], 4), "pt": best_mut[2]}

    # 1e. Alternate read orders (phases 0 & 1, col_enc, transposed 6x6 square, rev_ct) on p70b under key-1918-10-04
    def dec_mid_raw(ct: str, ord0: list[int]) -> str:
        k = len(ord0)
        n = len(ct)
        rows = n // k
        rem = n - rows * k
        cols = {}
        pos = 0
        for c in ord0:
            ln = rows + (1 if c < rem else 0)
            cols[c] = ct[pos : pos + ln]
            pos += ln
        return "".join(cols[c][r] for r in range(rows) for c in range(k)) + "".join(cols[c][rows] for c in range(rem))

    def col_enc_raw(ct: str, ord0: list[int]) -> str:
        k = len(ord0)
        n = len(ct)
        rows = n // k
        rem = n - rows * k
        return "".join(ct[r * k + c] for c in ord0 for r in range(rows + (1 if c < rem else 0)))

    def mid_to_codes(mid: str, lut: dict[str, int], phase: int = 0) -> list[int]:
        return [lut.get(mid[i : i + 2], 36) for i in range(phase, len(mid) - 1, 2)]

    sq04_str = k04["square_36"]
    lut04_T = {}
    for i, ch in enumerate(sq04_str):
        code = ord(ch) - 65 if "A" <= ch <= "Z" else (26 + ord(ch) - 48 if "0" <= ch <= "9" else 36)
        lut04_T[HDR[i % 6] + HDR[i // 6]] = code

    mid_dec = dec_mid_raw(p70b_raw, ord04)
    mid_enc = col_enc_raw(p70b_raw, ord04)
    mid_rev = dec_mid_raw(p70b_raw[::-1], ord04)
    alt_rows = []
    for tag, m_str, lut in [
        ("dec_sq_ph0", mid_dec, lut04),
        ("dec_sq_ph1", mid_dec[1:], lut04),
        ("dec_sqT_ph0", mid_dec, lut04_T),
        ("dec_sqT_ph1", mid_dec[1:], lut04_T),
        ("enc_sq_ph0", mid_enc, lut04),
        ("enc_sq_ph1", mid_enc[1:], lut04),
        ("enc_sqT_ph0", mid_enc, lut04_T),
        ("enc_sqT_ph1", mid_enc[1:], lut04_T),
        ("rev_ct_ph0", mid_rev, lut04),
        ("rev_ct_ph1", mid_rev[1:], lut04),
    ]:
        cds = mid_to_codes(m_str, lut, 0)
        sc = score_qg_strict(cds)
        alt_rows.append({"mode": tag, "qg_strict": round(sc, 4), "pt": codes_to_str(cds)})
    alt_rows.sort(key=lambda x: x["qg_strict"], reverse=True)
    print(f"  Best p70b alt read order: {alt_rows[0]['mode']} QG_strict={alt_rows[0]['qg_strict']:.4f}  {alt_rows[0]['pt']}")
    report["p70b_deep"]["alt_read_orders"] = alt_rows

    # 1f. Deterministic square-independent IC_36 alignment summary for p70b across all 21 keys + hyphen jitters
    from collections import Counter

    def ic36_of(ct: str, ord0: list[int], phase: int = 0) -> float:
        m_str = dec_mid_raw(ct, ord0)
        cnt: Counter[str] = Counter()
        tot = 0
        for i in range(phase, len(m_str) - 1, 2):
            if m_str[i] != "-" and m_str[i + 1] != "-":
                cnt[m_str[i : i + 2]] += 1
                tot += 1
        return sum(v * (v - 1) for v in cnt.values()) / (tot * (tot - 1)) if tot > 1 else 0.0

    raw_ph0_ranking = sorted(
        [(ic36_of(p70b_raw, kk["order_0based"], 0), kk["key_day"]) for kk in keys],
        reverse=True,
    )
    lp1_ph0_ranking = sorted(
        [(ic36_of("-" + p70b_raw, kk["order_0based"], 0), kk["key_day"]) for kk in keys],
        reverse=True,
    )
    raw_oct04_ph0 = ic36_of(p70b_raw, ord04, 0)
    raw_oct04_ph1 = ic36_of(p70b_raw, ord04, 1)
    lp1_oct04_ph0 = ic36_of("-" + p70b_raw, ord04, 0)
    rank_raw_ph0 = 1 + sum(1 for v, _ in raw_ph0_ranking if v > raw_oct04_ph0)
    rank_lp1_ph0 = 1 + sum(1 for v, _ in lp1_ph0_ranking if v > lp1_oct04_ph0)

    best_jit_ic = (-1.0, (), 0)
    for deltas in product([-2, -1, 0, 1, 2], repeat=len(h_idx)):
        parts = [s for _, s in segs]
        for idx, dl in zip(h_idx, deltas):
            parts[idx] = "-" * max(0, len(parts[idx]) + dl)
        cand = "".join(parts)
        val = ic36_of(cand, ord04, 0)
        if val > best_jit_ic[0]:
            best_jit_ic = (val, deltas, len(cand))

    p70b_clean_cnt = Counter(ch for ch in p70b_raw if ch != "-")
    tot_p70b_clean = sum(p70b_clean_cnt.values())
    ctrl_ic = {}
    for kday, cobj in ad["positive_controls"].items():
        p0 = cobj["parts"][0]
        ct = p0["ct"] if isinstance(p0, dict) else str(p0)
        ctrl_ic[kday] = round(ic36_of(ct, cobj["order_0based"], 0), 4)

    report["p70b_ic36_alignment_summary"] = {
        "raw_len_206_key_oct04_ph0_ic36": round(raw_oct04_ph0, 4),
        "raw_len_206_key_oct04_ph0_rank_of_21": rank_raw_ph0,
        "raw_len_206_top3_ph0": [{"key_day": kd, "ic36": round(v, 4)} for v, kd in raw_ph0_ranking[:3]],
        "raw_len_206_key_oct04_ph1_ic36": round(raw_oct04_ph1, 4),
        "lead_pad1_len_207_key_oct04_ph0_ic36": round(lp1_oct04_ph0, 4),
        "lead_pad1_len_207_key_oct04_ph0_rank_of_21": rank_lp1_ph0,
        "lead_pad1_top3_ph0": [{"key_day": kd, "ic36": round(v, 4)} for v, kd in lp1_ph0_ranking[:3]],
        "best_hyphen_jitter_deltas": list(best_jit_ic[1]),
        "best_hyphen_jitter_len": best_jit_ic[2],
        "best_hyphen_jitter_ph0_ic36": round(best_jit_ic[0], 4),
        "positive_control_ic36": ctrl_ic,
        "even_odd_symbol_pct_p70b": {ch: round(100.0 * p70b_clean_cnt[ch] / tot_p70b_clean, 1) for ch in HDR},
    }
    print(f"  IC36 summary: raw206_ph0={raw_oct04_ph0:.4f} (#{rank_raw_ph0}/21), raw206_ph1={raw_oct04_ph1:.4f}, lp1_207_ph0={lp1_oct04_ph0:.4f} (#{rank_lp1_ph0}/21), jit{list(best_jit_ic[1])}_len{best_jit_ic[2]}={best_jit_ic[0]:.4f}")

    dest = WORKDIR / "strike1_copyjam_results.json"
    dest.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"\nWROTE {dest}")


if __name__ == "__main__":
    main()
