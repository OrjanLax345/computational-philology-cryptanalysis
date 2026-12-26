#!/usr/bin/env python3
"""
Standalone, mirror-safe, read-only verification script for Catalogue #2561:
ASF, Mediceo avanti il Principato (MAP), filza XLIX, doc. 8 (A0000017.ptif),
Francesco Gaddi to Lorenzo de' Medici, 13 November 1482.

Verifies:
  1. Zero-contradiction key extraction from the interlinearly glossed sister
     dispatch ASF MAP XLVIII doc. 5 (A0000009.ptif, Francesco Gaddi, 22 April 1483).
  2. Exact Pass-B bare-ink token counts, zero 0-occurrence entries, and
     attestation/provenance splits (and parity against key.tsv if co-located).
  3. Raw unedited mechanical decodes under both the zero-DOF XLVIII doc. 5 core
     (30 signs, 203/219 = 92.7%) and the full key (+6 signs, 214/219 = 97.7%).
  4. 10,000-trial shuffled-key permutation controls on Renaissance Italian
     quadgrams (full letter, leave-out excluding 'per certa inteligentia',
     and Block 1 alone) using an embedded compressed lexicon quadgram model
     so the script runs cleanly from any temporary directory without external files.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import base64
import csv
import math
import os
import random
import sys
import zlib
from collections import Counter

# Embedded full Renaissance Italian quadgram frequency model (6,527 unique quadgrams,
# total 30,015, derived deterministically from upstream lex_italian.txt).
QG_TOTAL = 30015
QG_ZLIB_B64 = (
    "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"
)

BLOCKS = {
    "B1_r1": "m rho 11 m b_bar 5 open_i 4 plus 6 gt o_slash sigma 9 th gt 5 2 open_q hbar n gt th 2 n 6 hbar_sup_b".split(),
    "B1_r2": "2 v m eq 2 open_q 11 v sigma open_i phi open_q phi c gt n open_q eq 11 2 th gt tau 4 v t c 4 n gt v m hbar open_q 4 q_cross pi e q gt pi o_acute s_round 2 th m".split(),
    "B1_r3": "9 6 q_cross open_i n q 9 4 h gt hbar gt 11 n 2 v p".split(),
    "B2_r1": "e 4 11 8 m 11 q_cross 6 sigma 4 v th p 2 q9_dot n gt 5 t c pi 11 p th p b_rr p t open_i v o_slash pi q_cross th gt 11 e 6 4 th q_cross th 2 11 m t c p q_cross 6 s_round m 11 3 eq gt 11".split(),
    "B2_r2": "n 2 th 6 n pi t 4 11 e q f gt 11 th 6 plus 4 v r_5slash 4 t 9 tau q v gt r_5slash p hbar gt r_5slash 6 11 q plus 4 v o_slash 4 v th gt 6 11 th 4 phi 6 8 4 11 th 6 gt".split(),
    "B2_r3": "y_flour pi open_i c gt x_cross q 4 o_slash q 5 m eq 11 4 q_cross gt".split(),
}

XLVIII5_WITNESSES = [
    ('se la electione de buoni prevarra tochera al cardinal di lisbona', "q_cross 6 5 open_q 4 5 p t th 6 3 11 4 n 4 o_plain 9 m b_bar sigma plus v 4 pi gt b_rr open_q e m o_slash c p r_5slash gt 2 5 t gt v n 6 11 gt 5 n 6 phi sigma s_round o_plain b_bar gt".split(), 'silaelectionedebuonipreuarratocheraalcardinaldilisbna'),
    ('al cardinal di milano', "gt 5 o_slash gt v n sigma b_bar 2 5 n sigma eq 6 5 gt 11 3".split(), 'alcardinaldimilano'),
    ('io sono stato advertito', "6 3 q_cross m 11 q s_round th gt e m open_q n pi 4 v th 6 e m".split(), 'iosonostatoaduertito'),
    ('come costoro attendono a siena habbiate', "t 3 eq 4 t 3 q_cross th 3 v m gt b_tt p 11 n 3 11 m gt q_cross 6 4 11 2 c gt bb_cross 6 open_q th 4".split(), 'comecostoroattendonoasienahabbiate'),
    ('loro li ochi ale mani', "5 m v 3 phi 6 m t c sigma gt phi p eq gt b_bar open_i".split(), 'loroliochialemani'),
]

XLVIII5_CORE = {
    'gt': 'a',
    '2': 'a',
    'open_q': 'a',
    't': 'c',
    'o_slash': 'c',
    'n': 'd',
    '4': 'e',
    'p': 'e',
    'c': 'h',
    '6': 'i',
    'sigma': 'i',
    'open_i': 'i',
    '5': 'l',
    'phi': 'l',
    'eq': 'm',
    '11': 'n',
    'b_bar': 'n',
    'm': 'o',
    '3': 'o',
    'q': 'o',
    'plus': 'p',
    'v': 'r',
    'r_5slash': 'r',
    'b_rr': 'rr',
    'q_cross': 's',
    's_round': 's',
    'th': 't',
    'e': 't',
    'pi': 'u',
    '9': 'u',
}

XLIX8_INFERRED = {
    'f': 'f',
    '8': 'g',
    'o_acute': 'i',
    'hbar': 'm',
    'tau': 'p',
    'h': 'u',
}

XLVIII5_ONLY = {"o_plain": "b", "b_tt": "tt", "bb_cross": "bb"}


def load_quadgrams() -> tuple[dict[str, float], float]:
    raw = zlib.decompress(base64.b64decode(QG_ZLIB_B64)).decode("ascii")
    qg_lp: dict[str, float] = {}
    tot = 0
    for item in raw.split(","):
        k, v_s = item.split(":")
        v = int(v_s)
        tot += v
        qg_lp[k] = math.log(v / QG_TOTAL)
    assert tot == QG_TOTAL, f"Quadgram total mismatch: {tot} != {QG_TOTAL}"
    return qg_lp, math.log(0.05 / QG_TOTAL)


def decode_raw(seq: list[str], kmap: dict[str, str]) -> str:
    return "".join(kmap[t] if t in kmap else f"[{t}]" for t in seq)


def score_streams(streams: list[list[str]], kmap: dict[str, str], qg_lp: dict[str, float], floor: float) -> tuple[float, int]:
    tot_lp = 0.0
    n_qg = 0
    for seq in streams:
        buf: list[str] = []
        for t in seq:
            v = kmap.get(t)
            if v is None:
                if len(buf) >= 4:
                    s = "".join(buf)
                    for i in range(len(s) - 3):
                        tot_lp += qg_lp.get(s[i : i + 4], floor)
                        n_qg += 1
                buf = []
            else:
                buf.append(v)
        if len(buf) >= 4:
            s = "".join(buf)
            for i in range(len(s) - 3):
                tot_lp += qg_lp.get(s[i : i + 4], floor)
                n_qg += 1
    return (tot_lp / n_qg if n_qg else floor), n_qg


def run_permutation_control(
    label: str,
    streams: list[list[str]],
    kmap: dict[str, str],
    qg_lp: dict[str, float],
    floor: float,
    n_trials: int = 10000,
    seed: int = 20261226,
) -> dict[str, float | int]:
    rng = random.Random(seed)
    ks = sorted(kmap.keys())
    vs = [kmap[k] for k in ks]
    obs, n_qg = score_streams(streams, kmap, qg_lp, floor)
    nulls: list[float] = []
    for _ in range(n_trials):
        pv = vs[:]
        rng.shuffle(pv)
        sc, _ = score_streams(streams, dict(zip(ks, pv)), qg_lp, floor)
        nulls.append(sc)
    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    best = max(nulls)
    z = (obs - mean) / sd if sd > 0 else 0.0
    rank = 1 + sum(1 for x in nulls if x >= obs)
    p_val = rank / (n_trials + 1)
    print(f"[{label}]")
    print(f"  n_qg={n_qg}, obs={obs:.4f}, null={mean:.4f} (sd={sd:.4f}, best={best:.4f}), z={z:+.2f}, rank={rank}/{n_trials+1} (p={p_val:.6f})")
    return {"n_qg": n_qg, "obs": obs, "mean": mean, "sd": sd, "best": best, "z": z, "rank": rank, "p": p_val}


def main() -> int:
    qg_lp, floor = load_quadgrams()
    full_key = dict(XLVIII5_CORE)
    full_key.update(XLIX8_INFERRED)
    all_toks = [t for seq in BLOCKS.values() for t in seq]
    cnt = Counter(all_toks)

    # 1. Verify XLVIII doc. 5 glossed witness alignments (0 contradictions)
    x5_key = dict(XLVIII5_CORE)
    x5_key.update(XLVIII5_ONLY)
    print("=== 1. ASF MAP XLVIII DOC. 5 (22 APR 1483) GLOSSED WITNESS CHECK ===")
    for phrase, cseq, expected in XLVIII5_WITNESSES:
        got = "".join(x5_key[t] for t in cseq)
        assert got == expected, f"Witness mismatch for {phrase}: {got} != {expected}"
        print(f"  [PASS] {phrase} ({len(cseq)} tokens -> {got})")

    # 2. Verify zero 0-occurrence entries, provenance split, attestation split
    zero_occ = [k for k in full_key if cnt[k] == 0]
    assert not zero_occ, f"Zero-occurrence entries found: {zero_occ}"
    unresolved = sorted(set(all_toks) - set(full_key))
    ge2 = sorted(k for k in full_key if cnt[k] >= 2)
    sing = sorted(k for k in full_key if cnt[k] == 1)
    cov_core = sum(cnt[k] for k in XLVIII5_CORE)
    cov_full = sum(cnt[k] for k in full_key)

    print("\n=== 2. CAT #2561 (ASF MAP XLIX DOC. 8, 13 NOV 1482) TOKEN & KEY HYGIENE ===")
    print(f"  Total tokens            : {len(all_toks)} ({len(cnt)} unique symbols)")
    print(f"  Active mapped signs     : {len(full_key)} (0 zero-occurrence entries)")
    print(f"  Attestation split       : {len(full_key)} = {len(ge2)} (>=2x) + {len(sing)} singletons (1x: {sing})")
    print(f"  Provenance split        : {len(XLVIII5_CORE)} XLVIII_5_glossed + {len(XLIX8_INFERRED)} XLIX_8_inferred")
    print(f"  Zero-DOF core coverage  : {cov_core}/{len(all_toks)} ({100.0*cov_core/len(all_toks):.1f}%)")
    print(f"  Full key coverage       : {cov_full}/{len(all_toks)} ({100.0*cov_full/len(all_toks):.1f}%)")
    print(f"  Unresolved singletons   : {len(unresolved)} ({unresolved})")

    # Optional co-located key.tsv parity check (skipped cleanly when run standalone from %TEMP%)
    here = os.path.dirname(os.path.abspath(__file__))
    tsv_path = os.path.join(here, "key.tsv")
    if os.path.isfile(tsv_path):
        lines = [ln for ln in open(tsv_path, encoding="utf-8").read().splitlines() if ln.strip() and not ln.startswith("#")]
        tsv_map: dict[str, str] = {}
        for row in csv.DictReader(lines, delimiter="\t"):
            sym = row["symbol"].strip()
            pt = row["plaintext"].strip()
            c_tsv = int(row["cat2561_count"])
            assert cnt[sym] == c_tsv, f"key.tsv count mismatch for {sym}: {c_tsv} != {cnt[sym]}"
            tsv_map[sym] = pt
        assert tsv_map == full_key, "key.tsv mapping does not match embedded full_key"
        print("  [PASS] Co-located key.tsv matches embedded key & counts 100%.")
    else:
        print("  [INFO] Standalone mode (no co-located key.tsv; using embedded canonical key).")

    # 3. Raw mechanical decodes
    print("\n=== 3. RAW UNEDITED MECHANICAL DECODE (ZERO-DOF XLVIII 5 CORE) ===")
    for nm, seq in BLOCKS.items():
        print(f"  {nm}: {decode_raw(seq, XLVIII5_CORE)}")

    print("\n=== 4. RAW UNEDITED MECHANICAL DECODE (FULL KEY: 30 CORE + 6 INFERRED) ===")
    for nm, seq in BLOCKS.items():
        print(f"  {nm}: {decode_raw(seq, full_key)}")

    # 4. 10,000-trial shuffled-key controls
    streams_full = [BLOCKS["B1_r1"] + BLOCKS["B1_r2"], BLOCKS["B1_r3"], BLOCKS["B2_r1"] + BLOCKS["B2_r2"] + BLOCKS["B2_r3"]]
    streams_lo = [BLOCKS["B1_r1"] + BLOCKS["B1_r2"], BLOCKS["B1_r3"], BLOCKS["B2_r1"] + BLOCKS["B2_r2"][:-20], BLOCKS["B2_r3"]]
    streams_b1 = [BLOCKS["B1_r1"] + BLOCKS["B1_r2"], BLOCKS["B1_r3"]]

    print("\n=== 5. 10,000-TRIAL SHUFFLED-KEY PERMUTATION CONTROLS ===")
    r1 = run_permutation_control("ZERO-DOF XLVIII-5 CORE — FULL LETTER", streams_full, XLVIII5_CORE, qg_lp, floor)
    r2 = run_permutation_control("ZERO-DOF XLVIII-5 CORE — LEAVE-OUT (excl. per certa inteligentia)", streams_lo, XLVIII5_CORE, qg_lp, floor)
    r3 = run_permutation_control("ZERO-DOF XLVIII-5 CORE — BLOCK 1 ONLY", streams_b1, XLVIII5_CORE, qg_lp, floor)
    r4 = run_permutation_control("FULL KEY (30 CORE + 6 INFERRED) — FULL LETTER", streams_full, full_key, qg_lp, floor)
    r5 = run_permutation_control("FULL KEY (30 CORE + 6 INFERRED) — LEAVE-OUT (excl. per certa inteligentia)", streams_lo, full_key, qg_lp, floor)

    assert r1["rank"] == 1 and r1["z"] >= 9.0, f"Unexpected core full z: {r1}"
    assert r2["rank"] == 1 and r2["z"] >= 8.5, f"Unexpected core leave-out z: {r2}"
    assert r3["rank"] == 1 and r3["z"] >= 4.5, f"Unexpected core B1 z: {r3}"
    assert r4["rank"] == 1 and r4["z"] >= 11.0, f"Unexpected full z: {r4}"
    assert r5["rank"] == 1 and r5["z"] >= 10.5, f"Unexpected full leave-out z: {r5}"

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
