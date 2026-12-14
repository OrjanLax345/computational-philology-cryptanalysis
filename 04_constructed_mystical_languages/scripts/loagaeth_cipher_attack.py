import json, math, os, re, random, sys
from collections import Counter
import numpy as np

BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\enochian_work"
LOAG = json.load(open(os.path.join(BASE, "loagaeth_parsed.json"), encoding="utf-8"))
DEE_ENG = open(os.path.join(BASE, "dee_1584_english.txt"), encoding="utf-8").read().split()
OUT_PATH = os.path.join(BASE, "loagaeth_cipher_report.json")


def clean_alpha(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def build_quadgram_lm(words):
    """Build log10 quadgram language model from John Dee's own 1584 Early Modern English!"""
    stream = "".join(clean_alpha(w) for w in words)
    cnt = Counter(stream[i:i+4] for i in range(len(stream) - 3))
    tot = sum(cnt.values())
    floor = math.log10(0.01 / tot)
    lm = {k: math.log10(v / tot) for k, v in cnt.items()}
    return lm, floor


def quad_score(text, lm, floor):
    s = clean_alpha(text)
    if len(s) < 8:
        return -99.0
    sc = sum(lm.get(s[i:i+4], floor) for i in range(len(s) - 3))
    return sc / (len(s) - 3)


def index_of_coincidence(s):
    s = clean_alpha(s)
    n = len(s)
    if n < 20:
        return 0.0
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def periodic_ioc_scan(s, max_p=25):
    """Compute mean columnar IoC for periods p=1..max_p (detects Vigenere/Alberti/Trithemius polyalphabetic keys!)."""
    s = clean_alpha(s)
    res = {}
    for p in range(1, max_p + 1):
        cols = [s[i::p] for i in range(p)]
        res[p] = round(float(np.mean([index_of_coincidence(col) for col in cols])), 5)
    return res


def extract_geometric_paths(grid):
    """Extract row-fwd, row-rev, col-down, col-up, main-diagonals, anti-diagonals, boustrophedon, perimeter, and Trithemius initial-letter stream."""
    mc = Counter(len(r) for r in grid).most_common(1)[0][0]
    rect = [[clean_alpha(c) for c in r[:mc]] for r in grid if len(r) >= mc]
    if len(rect) < 15 or mc < 15:
        return {}
    R, C = len(rect), mc
    row_fwd = "".join(rect[r][c] for r in range(R) for c in range(C))
    row_rev = row_fwd[::-1]
    col_down = "".join(rect[r][c] for c in range(C) for r in range(R))
    col_up = col_down[::-1]
    boustro = "".join("".join(rect[r] if r % 2 == 0 else rect[r][::-1]) for r in range(R))
    # Main diagonals
    diags = []
    for k in range(-(R - 1), C):
        d = "".join(rect[r][r + k] for r in range(R) if 0 <= r + k < C)
        if len(d) >= 10:
            diags.append(d)
    diag_str = "".join(diags)
    # Anti-diagonals
    adiags = []
    for k in range(R + C - 1):
        d = "".join(rect[r][k - r] for r in range(R) if 0 <= k - r < C)
        if len(d) >= 10:
            adiags.append(d)
    adiag_str = "".join(adiags)
    # Perimeter / border acrostic
    perim = "".join(rect[0]) + "".join(rect[r][-1] for r in range(1, R)) + "".join(rect[-1][:-1][::-1]) + "".join(rect[r][0] for r in range(R - 2, 0, -1))
    # Trithemius Ave Maria / Polygraphia: initial letter of each cell (meaningful on multi-letter word tables!)
    initials_row = "".join(rect[r][c][0] for r in range(R) for c in range(C) if rect[r][c])
    initials_col = "".join(rect[r][c][0] for c in range(C) for r in range(R) if rect[r][c])
    # First-column acrostic & last-column telestic
    col0_acrostic = "".join(rect[r][0][0] for r in range(R) if rect[r][0])
    col_last_telestic = "".join(rect[r][-1][-1] for r in range(R) if rect[r][-1])
    return {
        "row_fwd": row_fwd, "row_rev": row_rev, "col_down": col_down, "col_up": col_up,
        "boustro": boustro, "diagonals": diag_str, "anti_diagonals": adiag_str,
        "perimeter": perim, "trithemius_init_row": initials_row, "trithemius_init_col": initials_col,
        "col0_acrostic": col0_acrostic, "col_last_telestic": col_last_telestic,
    }


def best_caesar_score(s, lm, floor):
    """Test all 26 Caesar shifts on a stream and return best quadgram score + shift + sample."""
    s = clean_alpha(s)[:2400]
    if len(s) < 20:
        return -99.0, 0, ""
    best_sc, best_sh, best_txt = -999.0, 0, ""
    for sh in range(26):
        shifted = "".join(chr((ord(c) - 97 - sh) % 26 + 97) for c in s)
        sc = quad_score(shifted, lm, floor)
        if sc > best_sc:
            best_sc, best_sh, best_txt = sc, sh, shifted
    return best_sc, best_sh, best_txt[:90]


def run_self_test(lm, floor):
    """
    Mandatory calibration gate:
    1) Recover synthetic Vigenere (period=7) hidden in a 49x49 grid -> peak IoC at p=7, 14, 21!
    2) Recover synthetic Trithemius initial-letter English stego hidden in a 49x49 word grid -> z > +5.0 sigma!
    """
    rng = random.Random(101)
    # 1. Synthetic Vigenere (period=7) on 2,401 chars of John Dee's 1584 English!
    pt = "".join(clean_alpha(w) for w in DEE_ENG[500:1200])[:2401]
    key = "angelus"  # len = 7
    ct = "".join(chr((ord(pt[i]) - 97 + ord(key[i % 7]) - 97) % 26 + 97) for i in range(len(pt)))
    pioc = periodic_ioc_scan(ct, max_p=21)
    p7 = pioc[7]
    non7 = [v for k, v in pioc.items() if k % 7 != 0]
    z_vig = (p7 - float(np.mean(non7))) / (float(np.std(non7)) + 1e-9)
    assert z_vig > 5.0, f"Vigenere self-test failed: z={z_vig}"

    # 2. Synthetic Trithemius initial-letter stego: wrap each letter of pt into a random 4-letter pseudo-Enochian word
    alpha = "abcdefghijklmnopqrstuvwxyz"
    trith_grid = []
    idx = 0
    for r in range(20):
        row = []
        for c in range(20):
            ch = pt[idx % len(pt)]
            idx += 1
            row.append(ch + "".join(rng.choice(alpha) for _ in range(3)))
        trith_grid.append(row)
    paths = extract_geometric_paths(trith_grid)
    obs_sc = quad_score(paths["trithemius_init_row"], lm, floor)
    # Shuffled null
    null_scs = []
    s0 = list(paths["trithemius_init_row"])
    for _ in range(100):
        rng.shuffle(s0)
        null_scs.append(quad_score("".join(s0), lm, floor))
    z_trith = (obs_sc - float(np.mean(null_scs))) / (float(np.std(null_scs)) + 1e-9)
    assert z_trith > 5.0, f"Trithemius self-test failed: z={z_trith}"
    print(f"SELF-TEST PASS: Synthetic Vigenere(p=7) IoC={p7:.4f} (z={z_vig:+.2f}s); Synthetic Trithemius stego quad={obs_sc:.3f} (z={z_trith:+.2f}s).")


def run():
    lm, floor = build_quadgram_lm(DEE_ENG)
    run_self_test(lm, floor)

    # Reference quadgram scores on real 1584 Dee English vs random letters
    eng_ref = quad_score("".join(DEE_ENG[2000:2600]), lm, floor)
    rng = random.Random(202)
    rand_ref = quad_score("".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(2400)), lm, floor)
    print(f"\nReference 1584 Dee English quadgram score: {eng_ref:.3f} | Random uniform: {rand_ref:.3f}")

    # Scan ALL 58 Loagaeth tables!
    all_single_iocs = []
    period_agg = {p: [] for p in range(1, 26)}
    path_best_z = {}
    anomalies = []

    for t in LOAG["tables"]:
        paths = extract_geometric_paths(t["grid"])
        if not paths:
            continue
        raw_s = paths["row_fwd"]
        ioc = index_of_coincidence(raw_s)
        all_single_iocs.append((t["label"], round(ioc, 5), len(raw_s)))

        # Periodic IoC scan (check for polyalphabetic period p=2..25)
        pioc = periodic_ioc_scan(raw_s, max_p=25)
        for p, v in pioc.items():
            period_agg[p].append(v)

        # Build empirical null for this table's exact unigram distribution!
        sample_s = list(raw_s[:1600])
        null_q = []
        for _ in range(40):
            rng.shuffle(sample_s)
            null_q.append(quad_score("".join(sample_s), lm, floor))
        null_mu, null_sd = float(np.mean(null_q)), float(np.std(null_q)) + 1e-6

        # Test every geometric path + Caesar shift 0..25
        for pname, pstr in paths.items():
            if len(pstr) < 35:
                continue
            sc0 = quad_score(pstr[:1600], lm, floor)
            best_sc, best_sh, best_txt = best_caesar_score(pstr, lm, floor)
            # Note: compute z of raw path vs shuffled null of SAME path!
            ps_l = list(pstr[:1600])
            pn = []
            for _ in range(25):
                rng.shuffle(ps_l)
                pn.append(quad_score("".join(ps_l), lm, floor))
            pmu, psd = float(np.mean(pn)), float(np.std(pn)) + 1e-6
            z_raw = (sc0 - pmu) / psd
            z_best = (best_sc - pmu) / psd

            cur = path_best_z.get(pname)
            if cur is None or z_best > cur["z_best"]:
                path_best_z[pname] = {
                    "table": t["label"], "raw_quad": round(sc0, 3), "best_quad": round(best_sc, 3),
                    "shift": best_sh, "z_raw": round(z_raw, 2), "z_best": round(z_best, 2),
                    "sample": best_txt[:75],
                }
            if best_sc > -4.55:  # Close to real English (-4.05)!
                anomalies.append({
                    "table": t["label"], "path": pname, "shift": best_sh,
                    "quad": round(best_sc, 3), "z": round(z_best, 2), "sample": best_txt[:85]
                })

    # Aggregate IoC & Periodicity across all Loagaeth tables
    mean_ioc = round(float(np.mean([x[1] for x in all_single_iocs])), 5)
    dee_ioc = round(index_of_coincidence("".join(DEE_ENG[:20000])), 5)
    mean_pioc = {p: round(float(np.mean(vs)), 5) for p, vs in period_agg.items() if vs}
    best_p = max((p for p in mean_pioc if p >= 2), key=lambda p: mean_pioc[p])
    # Z-score of best period vs all periods >= 2
    pvals = [mean_pioc[p] for p in range(2, 26)]
    z_period = round((mean_pioc[best_p] - float(np.mean(pvals))) / (float(np.std(pvals)) + 1e-9), 2)

    rep = {
        "reference_quadgrams": {"dee_1584_english": round(eng_ref, 3), "random_uniform": round(rand_ref, 3)},
        "ioc_summary": {
            "loagaeth_mean_ioc": mean_ioc,
            "dee_1584_english_ioc": dee_ioc,
            "uniform_random_ioc": round(1.0 / 26.0, 5),
            "top_period_2to25": best_p,
            "top_period_mean_ioc": mean_pioc[best_p],
            "z_period_spike": z_period,
            "mean_periodic_ioc_1to15": {p: mean_pioc[p] for p in range(1, 16)},
        },
        "best_path_hits": path_best_z,
        "english_like_anomalies_above_minus4_55": anomalies[:20],
    }
    json.dump(rep, open(OUT_PATH, "w", encoding="utf-8"), indent=2)

    print("\n=== WORKSTREAM 5: RENAISSANCE CIPHER & STEGO ATTACK ON LIBER LOAGAETH ===")
    print(f"  Mean IoC across {len(all_single_iocs)} tables: {mean_ioc:.5f} (Dee 1584 English={dee_ioc:.5f} | Random=0.03846)")
    print(f"  Polyalphabetic period scan (p=2..25): peak at p={best_p} (IoC={mean_pioc[best_p]:.5f}, z={z_period:+.2f}s)")
    print(f"  English-like plaintext anomalies (quad > -4.55 vs Dee Eng {eng_ref:.2f}): {len(anomalies)}")
    print("\n--- BEST QUADGRAM HIT PER GEOMETRIC / STEGO PATH (ACROSS ALL 58 TABLES) ---")
    for pname, info in sorted(path_best_z.items(), key=lambda x: x[1]["best_quad"], reverse=True):
        print(f"  {pname:<20} | {info['table']:<12} | quad={info['best_quad']:6.3f} (sh={info['shift']:2d}, z={info['z_best']:+5.2f}s) | {info['sample'][:50]}")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        lm, floor = build_quadgram_lm(DEE_ENG)
        run_self_test(lm, floor)
    else:
        run()
