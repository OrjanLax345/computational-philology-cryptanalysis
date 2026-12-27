#!/usr/bin/env python3
"""Standalone read-only verifier for Catalogue #11402 (Lu Zhengxiang Hague Telegram, 4 Nov 1907).

Runs cleanly BOTH in-place (verifying exact parity with sibling cat11402_verified.json,
key.tsv, and parallels_new.tsv) AND standalone from any temporary directory (using
embedded compressed fallbacks with zero external dependencies and zero disk writes).

Verifies:
1. Exact 4x5=5x4 framing and zero-conflict internal consistency of all 8 newly mined
   Qing Waiwubu Hong (洪) codebook parallel pairs (9 streams, 243 positions).
2. Exact 100-digit raw-ink ciphertext stream (20x5 -> 25x4-digit codes) of Cat #11402
   and strict active-key hygiene on key.tsv (25 active codes, 0 unused entries, 0 duplicates).
3. Strictly held-out Grade-C coverage counts (excluding Grand Council print JJC_v31 #360):
   - 19/25 (76.0%) strict raw ink (keeping raw ink R2C2=13248 -> 6132 unnormalized)
   - 20/25 (80.0%) strict raw ink + 7150 (Yuzhai cungao) 1-for-1 parallel 0701=南
   - 20/25 (80.0%) / 21/25 (84.0%) with single-digit telegraph slip repair 6132->6133 赴
   - 25/25 full character alignment against Grand Council clear copy JJC_v31 #360 (p. 167)
4. Deterministic 100,000-trial shuffled-key null-control Monte Carlo test (seed=19071104).
5. Full parity with cat11402_verified.json, key.tsv, and parallels_new.tsv.

Read-only: performs no writes and requires only the Python 3 standard library.
Run: python -B verify_cat11402.py
"""

import base64
import hashlib
import json
import os
import random
import re
import sys
import zlib
from collections import Counter

EXPECTED_KEY_SHA256 = "00e8d49e1ae8604070b10b18eafecbdaf2e9f35007a62f5cd5579e54a164d09f"

EMBEDDED_JSON_B64 = (
    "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"
    "a1R5Y3y4p6hv7Z50Eeq5d577PyBC/AU="
)

EMBEDDED_KEY_TSV_B64 = (
    "eNqFVc9v01gQPj//FSNFWjmKXd4vP9utilRy2N2KHxXsco0s55FGtHZkuyntaRGFFhDisAekpdtKoB4Qe1jo7gUk/hrSlv+CsVNI"
    "8kjUi2XPe/PNzDffjOO0rUm8GmWkk0X4WkRZRxetNI43skwnsc5JN2nrnsZHUrQ2u0Wi8xytvSzt6yTCG5b0PEFOXzwkTcKIIIne"
    "tG9zl/nBpeXlphBhjSunNIRhafACWWPObeFyqspvhRdE3fKpEuTLy9cVCBuCTNxRdUspH+/8cVjdkWSjlxeZjtbtte17800Hn61e"
    "lNUX4LuzrJyZqDFlRAzqFvUkJYP7RxUa/572KEtp+IR1i3PukZM//zEz8JlH539h7hWw72Tptk7qztSkQvf3Wzd1Tj13qSY9xJOM"
    "k5O/3pKl6zeuISQlGKvVF6wmFAW7N8eUX4c0WdtaAH0vXtto6zZghHX4uWwXNKHsTDfpQK7jNGnDeYMsLJqTs///I7eu/rriXh6W"
    "iEaxiMZ5GKduPD+sP+BV25SP9S5AFm1CN7kLN3mTLyKmDOCu7hWwkSRpth6tdbd125KB5OT005vx3k0gMYp0+5SRwbMXZKVVslXd"
    "XE2TTvkBcYpqi4tumuSt6E6hs1ah82KuyPtg9/0e9aA3xyHz4gBzmkKRhcFCMnj1gFQR6SwqF2Cwf9hgDKogQxLdJqC3gMGrJ2AP"
    "jxFPKkkG/747F8csvkb9vFIVqbzQJ18evT1n4gc3S/ickpPdXWNWRqLzHEO5hggZRypFEJDPH1+Pg0xkYoybKX6G88Y498ng6PlM"
    "9fumk8TyJPbw7PjgQpbP3v/dCAySEYTB2fEu2OWpqjvQ/K20ihDshirL8rjAgTS5GcmIG3WFZoqlzGiIjXv45hxkVuMmOJYm5ygA"
    "HkhGTvb3KhzvBxwnjzhmMm2umUk/YwY+Dr5QEhfJzp4xMqOdKao+S+zRs+NxQpS71Mm6ASv7M+kgnEm2MApTISeDlwdT5DjfxGOf"
    "4tDsPzVr/LbNlmZsM6cQgiHAlOIFLlYpw5CcHg0Xa3jBmp6ogZk1eUZNkprccrN3gSkK45uzUmkBimTn8YU6/vzhY4MJsHlQrLrt"
    "aAuy1a11DegKiyDgetoHFlJc0ZNSL38tgL8W+AlKUePr7lDtVJRoDe5jEl8BL30LVQ=="
)

EMBEDDED_PARALLELS_TSV_B64 = (
    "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"
)


def _decompress(b64_str: str) -> bytes:
    return zlib.decompress(base64.b64decode(b64_str))


def parse_tsv(text: str):
    rows = []
    for line in text.splitlines():
        line = line.rstrip("\r\n")
        if not line or line.startswith("#"):
            continue
        rows.append(line.split("\t"))
    return rows


def lcs_len(a, b):
    dp = [0] * (len(b) + 1)
    for ca in a:
        prev = 0
        for j, cb in enumerate(b, 1):
            cur = dp[j]
            if ca == cb:
                dp[j] = prev + 1
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            prev = cur
    return dp[-1]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    here = os.path.dirname(os.path.abspath(__file__))
    verified_path = os.path.join(here, "cat11402_verified.json")
    key_path = os.path.join(here, "key.tsv")
    par_path = os.path.join(here, "parallels_new.tsv")

    emb_json_bytes = _decompress(EMBEDDED_JSON_B64)
    emb_key_bytes = _decompress(EMBEDDED_KEY_TSV_B64)
    emb_par_bytes = _decompress(EMBEDDED_PARALLELS_TSV_B64)
    assert hashlib.sha256(emb_key_bytes).hexdigest() == EXPECTED_KEY_SHA256

    if os.path.isfile(verified_path):
        sib_json = open(verified_path, "rb").read().replace(b"\r\n", b"\n")
        assert json.loads(sib_json.decode("utf-8")) == json.loads(emb_json_bytes.decode("utf-8")), (
            "Sibling cat11402_verified.json differs from embedded payload!"
        )
        data = json.loads(sib_json.decode("utf-8"))
        mode = "in-place (sibling JSON/TSV parity verified)"
    else:
        data = json.loads(emb_json_bytes.decode("utf-8"))
        mode = "standalone (embedded fallback)"

    if os.path.isfile(key_path):
        sib_key = open(key_path, "rb").read().replace(b"\r\n", b"\n")
        assert sib_key == emb_key_bytes, "Sibling key.tsv differs from embedded key.tsv!"
        key_text = sib_key.decode("utf-8")
    else:
        key_text = emb_key_bytes.decode("utf-8")

    if os.path.isfile(par_path):
        sib_par = open(par_path, "rb").read().replace(b"\r\n", b"\n")
        assert sib_par == emb_par_bytes, "Sibling parallels_new.tsv differs from embedded parallels_new.tsv!"
        par_text = sib_par.decode("utf-8")
    else:
        par_text = emb_par_bytes.decode("utf-8")

    # 1. Verify raw-ink 20x5 -> 25x4 stream
    groups = data["raw_ink_groups_20x5"]
    assert len(groups) == 5 and all(len(r) == 4 for r in groups), "Expected 5x4 layout of 5-digit groups"
    flat_groups = [g for row in groups for g in row]
    assert all(re.fullmatch(r"\d{5}", g) for g in flat_groups), "Every group must be 5 digits"
    stream = "".join(flat_groups)
    assert len(stream) == 100 and stream == data["raw_digit_stream_100"]
    codes = [stream[i : i + 4] for i in range(0, 100, 4)]
    assert len(codes) == 25 and codes == data["raw_4digit_codes_25"]

    # 2. Verify all 8 newly mined parallel telegrams (9 streams) & parity with parallels_new.tsv
    par_tsv = parse_tsv(par_text)
    assert par_tsv[0] == ["witness", "position", "code", "char", "status"]
    reconstructed_rows = []
    new_c = {}
    for p in data["new_parallels"]:
        s = "".join(p["groups"].split())
        clear = p["clear"]
        assert len(s) >= 4 * len(clear), f"Short stream in {p['id']}"
        pad = s[4 * len(clear) :]
        assert all(ch == "0" for ch in pad), f"Non-zero pad in {p['id']}: {pad}"
        p_codes = [s[i : i + 4] for i in range(0, 4 * len(clear), 4)]
        excl = {int(k): v for k, v in p["exclude"].items()}
        for idx, (ch, c) in enumerate(zip(clear, p_codes), 1):
            if idx in excl:
                reconstructed_rows.append([p["id"], str(idx), c, ch, "excluded: " + excl[idx]])
            else:
                if c in new_c:
                    assert new_c[c] == ch, f"Internal conflict on {c}: {new_c[c]} vs {ch}"
                new_c[c] = ch
                reconstructed_rows.append([p["id"], str(idx), c, ch, "value"])

    assert reconstructed_rows == par_tsv[1:], "parallels_new.tsv mismatch"
    used_cnt = sum(1 for r in reconstructed_rows if r[4] == "value")
    excl_cnt = len(reconstructed_rows) - used_cnt
    assert len(reconstructed_rows) == data["new_parallel_corpus_summary"]["total_positions"]
    assert used_cnt == data["new_parallel_corpus_summary"]["used_positions"]
    assert excl_cnt == data["new_parallel_corpus_summary"]["excluded_positions"]
    assert len(new_c) == data["new_parallel_corpus_summary"]["distinct_codes_in_new_pairs"]

    # 3. Verify key.tsv active-key hygiene (every key entry occurs >= 1 time in #11402; 0 unused; 0 duplicates)
    key_tsv = parse_tsv(key_text)
    assert key_tsv[0] == ["code", "char", "grade", "target_occurrences", "independent_witnesses", "provenance"]
    key_rows = key_tsv[1:]
    assert len(key_rows) == 25, f"Expected 25 active key rows, got {len(key_rows)}"
    key_codes = [r[0] for r in key_rows]
    assert len(set(key_codes)) == 25, "Duplicate codes in key.tsv"
    assert key_codes == codes, "key.tsv codes do not match #11402 raw-ink 4-digit stream"
    for r in key_rows:
        occ = codes.count(r[0])
        assert occ >= 1 and int(r[3]) == occ, f"Occurrence count mismatch for {r[0]}"

    # 4. Recompute exact held-out Grade-C counts and JJC_v31 #360 alignment
    jjc25 = data["full_reading_25_chars"]
    assert len(jjc25) == 25
    c_raw = sum(1 for r in key_rows if r[2] == "C")
    c_raw_7150 = sum(1 for r in key_rows if r[2] in ("C", "P_7150"))
    c_rep = sum(1 for r in key_rows if r[2] in ("C", "SLIP->C"))
    c_rep_7150 = sum(1 for r in key_rows if r[2] in ("C", "SLIP->C", "P_7150"))
    assert c_raw == data["counts"]["strict_held_out_raw_ink_grade_c"] == 19
    assert c_raw_7150 == data["counts"]["strict_held_out_raw_ink_plus_7150_print"] == 20
    assert c_rep == data["counts"]["held_out_with_slip_6132_to_6133_grade_c"] == 20
    assert c_rep_7150 == data["counts"]["held_out_with_slip_and_7150_print"] == 21

    # Verify every key_tsv character matches JJC360_25 and every Grade-C entry agrees with new_c if present
    for idx, (r, jch) in enumerate(zip(key_rows, jjc25), 1):
        code, ch, grade = r[0], r[1], r[2]
        assert ch == jch, f"Position {idx} char mismatch: {ch} vs {jch}"
        if grade == "C" and code in new_c:
            assert new_c[code] == ch, f"New parallel witness conflict at pos {idx} ({code})"

    # 5. Reproduce deterministic shuffled-key null-control Monte Carlo check on the 19 strict held-out positions.
    # Using the 174 distinct codes from parallels_new.tsv plus the 2 existing-repo-only codes appearing in
    # #11402 (醫, 回) -> 176-entry standalone pool (smaller than full 430-code pool -> strictly more
    # conservative upper bound on p!).
    docket = "病難速健請代奏賞假兩月"
    active_19 = [(i, r[0], r[1]) for i, r in enumerate(key_rows) if r[2] == "C"]
    assert len(active_19) == 19
    raw_seq = [r[1] if r[2] == "C" else "?" for r in key_rows]
    obs_exact = sum(1 for i, _, ch in active_19 if jjc25[i] == ch)
    obs_lcs = lcs_len(raw_seq, list(docket))
    assert obs_exact == 19 and obs_lcs == 9

    pool_map = dict(new_c)
    for _, code, ch in active_19:
        pool_map.setdefault(code, ch)
    assert len(pool_map) == 176, f"Expected 176-code standalone pool (174 + 2), got {len(pool_map)}"
    pool_chars = [pool_map[k] for k in sorted(pool_map)]
    rng = random.Random(19071104)
    n_trials = 100000
    ge_exact = 0
    ge_lcs = 0
    max_exact = 0
    max_lcs = 0
    for _ in range(n_trials):
        sampled = rng.sample(pool_chars, 19)
        ex = sum(1 for k, (i, _, _) in enumerate(active_19) if sampled[k] == jjc25[i])
        if ex >= obs_exact:
            ge_exact += 1
        if ex > max_exact:
            max_exact = ex
        lc = lcs_len(sampled, list(docket))
        if lc >= obs_lcs:
            ge_lcs += 1
        if lc > max_lcs:
            max_lcs = lc

    counts = Counter(pool_chars)
    p_analytic_cons = 1.0
    for _, _, ch in active_19:
        p_analytic_cons *= counts[ch] / len(pool_chars)

    assert ge_exact == 0 and ge_lcs == 0, f"Null control failed: ge_exact={ge_exact}, ge_lcs={ge_lcs}"

    print("CAT #11402 STANDALONE VERIFICATION: PASS")
    print(f"  Mode: {mode} | key.tsv SHA-256: {EXPECTED_KEY_SHA256[:16]}...")
    print(f"  Ciphertext: 20x5 = 100 digits = 25x4-digit codes (verified against key.tsv & JSON)")
    print(f"  New parallel corpus: 8 telegrams (9 streams), {len(reconstructed_rows)} positions ({used_cnt} used, {excl_cnt} excluded), {len(new_c)} distinct codes, 0 internal conflicts")
    print(f"  Strict held-out Grade-C (raw ink, excl. JJC360 & 7150): {c_raw}/25 ({100*c_raw/25:.1f}%)")
    print(f"  Strict held-out Grade-C (raw ink + 7150 print 0701=南): {c_raw_7150}/25 ({100*c_raw_7150/25:.1f}%)")
    print(f"  Held-out Grade-C (with 6132->6133 赴 slip): {c_rep}/25 ({100*c_rep/25:.1f}%) | +7150: {c_rep_7150}/25 ({100*c_rep_7150/25:.1f}%)")
    print(f"  Grand Council JJC_v31 #360 alignment: 25/25 chars ({jjc25})")
    print(f"  Raw held-out reading: {''.join(r[1] if r[2]=='C' else '<'+r[0]+'>' for r in key_rows)}")
    print(f"  Null control ({n_trials:,} shuffled-key trials, conservative {len(pool_chars)}-code standalone pool = 174 + 2):")
    print(f"    JJC360 positional matches: obs={obs_exact}/19, null max={max_exact}, >=obs={ge_exact}/{n_trials} (empirical p < 1e-5, analytic p = {p_analytic_cons:.2e})")
    print(f"    Waiwubu docket LCS:        obs={obs_lcs}/{len(docket)}, null max={max_lcs}, >=obs={ge_lcs}/{n_trials} (empirical p < 1e-5)")


if __name__ == "__main__":
    main()
