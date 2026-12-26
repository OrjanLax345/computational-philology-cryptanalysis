#!/usr/bin/env python3
"""Mirror-safe standalone read-only verifier for Catalogue #9479 structural analysis.

Requires only Python 3 + NumPy and the companion cat9479_verified.json in the same
directory. Does NOT require raw archival scans, PDFs, or external corpora.
Attribution: Google Gemini (via Google Antigravity).
"""
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA_PATH = HERE / "cat9479_verified.json"


def vec_q(s: str) -> np.ndarray:
    return np.array([ord(c) - 97 if "a" <= c <= "z" else -1 for c in s.lower()], dtype=np.int32)


def shuf_keep_q(s: str, rng: np.random.Generator) -> str:
    chars = list(s)
    idx = [i for i, c in enumerate(chars) if c != "?"]
    vals = [chars[i] for i in idx]
    rng.shuffle(vals)
    for i, v in zip(idx, vals):
        chars[i] = v
    return "".join(chars)


def mean_best_z(arr2d: np.ndarray, llr2: np.ndarray, mu0: float, sd0: float) -> float:
    mat = np.full((20, 20), -1e9)
    for i in range(20):
        for j in range(20):
            if i == j:
                continue
            m = (arr2d[i] >= 0) & (arr2d[j] >= 0)
            c = int(m.sum())
            mat[i, j] = (llr2[arr2d[i, m], arr2d[j, m]].sum() - c * mu0) / (np.sqrt(c) * sd0)
    return float(mat.max(axis=1).mean())


def d1_llr(s: str, llr2: np.ndarray) -> float:
    a = vec_q(s)
    m = (a[:-1] >= 0) & (a[1:] >= 0)
    return float(llr2[a[:-1][m], a[1:][m]].mean())


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 9479
    assert data["verdict"] == "UNSOLVED_STRUCTURAL_ANALYSIS"
    assert data["plaintext_claimed"] is False
    assert data["attribution"] == "Google Gemini (via Google Antigravity)"

    tr = data["transcription"]
    g_v1 = tr["groups_v1"]
    g_v2 = tr["groups_v2"]
    edits = tr["bare_ink_corrections_v1_to_v2"]
    assert len(g_v1) == 86 and len(g_v2) == 86
    assert len(edits) == 12

    # 1. Exact parity check between V1 + 12 bare-ink edits == V2
    rebuilt = list(g_v1)
    for e in edits:
        assert rebuilt[e["index"]] == e["v1"], f"Mismatch at {e['index']}"
        rebuilt[e["index"]] = e["v2"]
    assert rebuilt == g_v2
    raw5_v2 = "".join(g[:5] for g in g_v2)
    rawfull_v2 = "".join(g_v2)
    rawnoq_v2 = rawfull_v2.replace("?", "")
    assert raw5_v2 == tr["v2_raw5_430"]
    assert rawfull_v2 == tr["v2_raw_full_431"]
    assert len(raw5_v2) == 430 and raw5_v2.count("?") == 13 and len(rawnoq_v2) == 418
    assert hashlib.sha256(raw5_v2.encode("ascii")).hexdigest() == data["document"]["source_hashes"]["v2_raw5_sha256"]
    wc = data["document"]["word_count_reconciliation"]
    assert wc["clear_header_words"] + wc["cipher_groups"] + wc["clear_footer_words"] == wc["total"] == 103
    print("[PASS] Transcription parity: 86 groups (15+86+2=103), 12 bare-ink edits verified, SHA-256 exact.")

    # 2. Unigram Russian match & IC (using embedded frozen caw6241 model)
    p1 = np.array(data["frozen_nkid_model"]["p1"], dtype=np.float64)
    llr2 = np.array(data["frozen_nkid_model"]["llr2"], dtype=np.float64)
    assert p1.shape == (26,) and llr2.shape == (26, 26)

    cnt = Counter(rawnoq_v2)
    n = len(rawnoq_v2)
    ic = sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1))
    vowels = sum(cnt[c] for c in "aeiouy") / n
    obs = np.array([cnt.get(chr(97 + i), 0) / n for i in range(26)])
    r0 = float(np.corrcoef(obs, p1)[0, 1])
    r_next = max(float(np.corrcoef(np.roll(obs, -sh), p1)[0, 1]) for sh in range(1, 26))
    assert abs(ic - data["structural_metrics"]["v2"]["ic"]) < 1e-4
    assert abs(r0 - data["structural_metrics"]["v2"]["pearson_r_shift0"]) < 1e-3
    assert r0 > 0.89 and r_next < 0.36
    assert cnt["q"] == 0 and cnt["t"] == 13 and cnt["x"] == 7
    print(f"[PASS] V2 unigrams: IC={ic:.5f}, vowels={vowels*100:.1f}%, r(shift0)={r0:.4f} vs max other={r_next:.4f} (q=0, t=13, x=7).")

    # 3. Beam-free w=20, h=21 bigram mean_best_z vs global, within-slice, and circular-shift shuffles
    a420 = vec_q(raw5_v2[:420]).reshape(20, 21)
    vv = a420[a420 >= 0]
    r_mu = np.random.default_rng(1)
    nv = llr2[r_mu.choice(vv, 50000), r_mu.choice(vv, 50000)]
    mu0, sd0 = float(nv.mean()), float(nv.std())
    bz_real = mean_best_z(a420, llr2, mu0, sd0)

    rng = np.random.default_rng(2026)
    g_bz = [mean_best_z(vec_q(shuf_keep_q(raw5_v2[:420], rng)).reshape(20, 21), llr2, mu0, sd0) for _ in range(100)]
    ws_bz, cs_bz = [], []
    for _ in range(100):
        b = a420.copy()
        for i in range(20):
            idx = np.where(b[i] >= 0)[0]
            vals = b[i, idx].copy()
            rng.shuffle(vals)
            b[i, idx] = vals
        ws_bz.append(mean_best_z(b, llr2, mu0, sd0))
        c = a420.copy()
        for i in range(20):
            c[i] = np.roll(c[i], int(rng.integers(21)))
        cs_bz.append(mean_best_z(c, llr2, mu0, sd0))

    zg = (bz_real - np.mean(g_bz)) / np.std(g_bz)
    zw = (bz_real - np.mean(ws_bz)) / np.std(ws_bz)
    zc = (bz_real - np.mean(cs_bz)) / np.std(cs_bz)
    pg = (sum(x >= bz_real for x in g_bz) + 1) / 101
    pw = (sum(x >= bz_real for x in ws_bz) + 1) / 101
    pc = (sum(x >= bz_real for x in cs_bz) + 1) / 101
    assert zg > 2.2 and zw > 2.8 and zc > 2.4
    assert max(pg, pw, pc) <= 0.03
    print(f"[PASS] w=20,h=21 bigram mean_best_z={bz_real:.4f}: global Z={zg:+.2f} (p={pg:.4f}), within-slice Z={zw:+.2f} (p={pw:.4f}), circular-shift Z={zc:+.2f} (p={pc:.4f}).")

    # 4. Alignment collapse check on bigram mean_best_z (raw_full keeping 6-char raukeu & off=10)
    bz_full = mean_best_z(vec_q(rawfull_v2[:420]).reshape(20, 21), llr2, mu0, sd0)
    bz_off10 = mean_best_z(vec_q(raw5_v2[10:430]).reshape(20, 21), llr2, mu0, sd0)
    assert bz_full < bz_real - 0.15 and bz_off10 < bz_real - 0.15
    print(f"[PASS] 5-char alignment collapse: real={bz_real:.4f} vs raw_full={bz_full:.4f}, off=10={bz_off10:.4f}.")

    # 5. Split-half consistency on core chain tx05->tx07->tx11->tx19 and tx03->tx04
    for i, j in [(11, 19), (5, 7), (7, 11), (3, 4)]:
        for half_name, sl in [("top", slice(0, 10)), ("bot", slice(10, 21))]:
            x, y = a420[i, sl], a420[j, sl]
            m = (x >= 0) & (y >= 0)
            z = float((llr2[x[m], y[m]].sum() - m.sum() * mu0) / (np.sqrt(m.sum()) * sd0))
            assert z > 1.2, f"Split-half fail on tx{i:02d}->tx{j:02d} {half_name}: {z}"
    print("[PASS] Split-half consistency: core chain tx05->tx07->tx11->tx19 & tx03->tx04 positive in both top (r0-9) and bottom (r10-20) halves.")

    # 6. d=1 bigram LLR vs 2000 ?-preserving shuffles
    d1_real = d1_llr(raw5_v2, llr2)
    d1_sh = [d1_llr(shuf_keep_q(raw5_v2, rng), llr2) for _ in range(2000)]
    d1_z = (d1_real - np.mean(d1_sh)) / np.std(d1_sh)
    d1_p = (sum(x >= d1_real for x in d1_sh) + 1) / 2001
    assert d1_z > 2.0 and d1_p < 0.02
    print(f"[PASS] d=1 bigram LLR: real={d1_real:+.4f} vs 2000 shuffles {np.mean(d1_sh):+.4f}+/-{np.std(d1_sh):.4f}, Z={d1_z:+.2f}, p={d1_p:.5f}.")

    print("ALL STANDALONE VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
