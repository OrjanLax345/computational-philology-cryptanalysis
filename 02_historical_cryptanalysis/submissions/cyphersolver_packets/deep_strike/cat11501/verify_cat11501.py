#!/usr/bin/env python3
"""Standalone strictly read-only verifier for Catalogue #11501 structural analysis.

Attribution: Google Gemini (via Google Antigravity)
"""

import argparse
import collections
import hashlib
import json
import math
import pathlib
import re
import sys

CORE_FILES = [
    "REPORT_cat11501.md",
    "cat11501_verified.json",
    "verify_cat11501.py",
    "LICENSE",
]

EXPECTED_ATTRIBUTION = "Google Gemini (via Google Antigravity)"


def compute_ic(seq):
    n = len(seq)
    c = collections.Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def verify_variant_stats(lines, stats, label):
    p1 = [t.lower() for t in lines["L1"] + lines["L2"]]
    p2 = [t.lower() for t in lines["L3_tail"] + lines["L4"] + lines["L5"] + lines["L6"]]
    full = p1 + p2

    assert stats["passage1_tokens"] == p1, f"{label}: P1 token mismatch"
    assert stats["passage2_tokens"] == p2, f"{label}: P2 token mismatch"
    assert stats["passage1_len"] == len(p1) == 22, f"{label}: P1 len mismatch"
    assert stats["passage2_len"] == len(p2) == 31, f"{label}: P2 len mismatch"
    assert stats["total_tokens"] == len(full) == 53, f"{label}: total token mismatch"

    cnt = collections.Counter(full)
    expected_freq = dict(sorted(cnt.items(), key=lambda x: (-x[1], x[0])))
    assert stats["freq_full"] == expected_freq, f"{label}: freq_full mismatch"
    assert stats["unique_tokens"] == len(cnt), f"{label}: unique_tokens mismatch"

    multi = sorted(k for k, v in cnt.items() if v >= 2)
    sings = sorted(k for k, v in cnt.items() if v == 1)
    assert stats["multi_occurrence_tokens"] == len(multi), f"{label}: multi count mismatch"
    assert stats["multi_occurrence_positions"] == sum(cnt[k] for k in multi), f"{label}: multi pos mismatch"
    assert stats["singleton_tokens"] == len(sings), f"{label}: singleton count mismatch"
    assert stats["singleton_list"] == sings, f"{label}: singleton list mismatch"
    assert stats["shared_p1_p2"] == sorted(set(p1) & set(p2)), f"{label}: shared_p1_p2 mismatch"

    assert stats["ic_full"] == compute_ic(full), f"{label}: ic_full mismatch"
    assert stats["ic_p1"] == compute_ic(p1), f"{label}: ic_p1 mismatch"
    assert stats["ic_p2"] == compute_ic(p2), f"{label}: ic_p2 mismatch"
    assert stats["ic_without_b"] == compute_ic([t for t in full if t != "b"]), f"{label}: ic_without_b mismatch"

    lag1 = round(sum(1 for s in (p1, p2) for i in range(len(s) - 1) if s[i] == s[i + 1]) / (len(p1) - 1 + len(p2) - 1), 4)
    lag2 = round(sum(1 for s in (p1, p2) for i in range(len(s) - 2) if s[i] == s[i + 2]) / (len(p1) - 2 + len(p2) - 2), 4)
    assert stats["lag1_adj"] == lag1, f"{label}: lag1_adj mismatch"
    assert stats["lag2_aba"] == lag2, f"{label}: lag2_aba mismatch"

    for n in (2, 3, 4, 5):
        gc = collections.Counter()
        for s in (p1, p2):
            for i in range(len(s) - n + 1):
                gc[".".join(s[i : i + n])] += 1
        exp_rep = dict(sorted(((k, v) for k, v in gc.items() if v >= 2), key=lambda x: (-x[1], x[0])))
        assert stats["repeated_ngrams"][str(n)] == exp_rep, f"{label}: repeated {n}-grams mismatch"

    # Confirm exact 5-gram r.h.r.j.b closes both passages
    assert p1[-5:] == ["r", "h", "r", "j", "b"], f"{label}: P1 ending mismatch"
    assert p2[-5:] == ["r", "h", "r", "j", "b"], f"{label}: P2 ending mismatch"


def verify_bandala_negative(data):
    pairs = [("a", "b"), ("c", "m"), ("d", "s"), ("e", "f"), ("g", "t"), ("h", "r"), ("i", "x"), ("j", "l"), ("n", "v"), ("o", "p"), ("u", "z")]
    bmap = {}
    for x, y in pairs:
        bmap[x] = y
        bmap[y] = x
    bmap["q"] = "y"
    bmap["y"] = "q"
    bmap["ll"] = "ll"
    bmap["ñ"] = "ñ"
    bmap["w"] = "w"

    bt = data["cryptanalysis_results"]["bandala_4021_key_test"]
    for tag, st_key in [("v0", "stats_v0_conservative"), ("v1", "stats_v1_ink_revised")]:
        st = data[st_key]
        dec1 = "".join(bmap[t] for t in st["passage1_tokens"])
        dec2 = "".join(bmap[t] for t in st["passage2_tokens"])
        assert bt[f"{tag}_p1"] == dec1, f"Bandala {tag} P1 mismatch"
        assert bt[f"{tag}_p2"] == dec2, f"Bandala {tag} P2 mismatch"
    assert bt["readable"] is False


def verify_affine_sanity(p1, p2):
    # Quick exact check that no Caesar/Atbash/Affine shift on ES27_rae yields common Spanish bigrams at high rate
    alph = ["a", "b", "c", "ch", "d", "e", "f", "g", "h", "i", "j", "l", "ll", "m", "n", "ñ", "o", "p", "q", "r", "s", "t", "u", "v", "x", "y", "z"]
    M = len(alph)
    ai = {ch: i for i, ch in enumerate(alph)}
    common_bg = {"de", "en", "es", "el", "la", "os", "as", "ar", "er", "ra", "on", "an", "nt", "co", "re", "se", "al", "lo", "ue", "qu", "te", "st", "do", "or", "ad", "ta", "no", "in", "ci", "io"}
    max_hits = 0
    for a in range(1, M):
        if math.gcd(a, M) != 1:
            continue
        for b in range(M):
            s1 = "".join(alph[(a * ai[t] + b) % M].replace("ñ", "n") for t in p1)
            s2 = "".join(alph[(a * ai[t] + b) % M].replace("ñ", "n") for t in p2)
            hits = sum(1 for s in (s1, s2) for i in range(len(s) - 1) if s[i : i + 2] in common_bg)
            if hits > max_hits:
                max_hits = hits
    # Real 53-char Spanish typically hits >=26/51 common bigrams; affine noise stays well below
    assert max_hits < 24, f"Unexpectedly high affine bigram hit rate: {max_hits}"
    return max_hits


def verify_hygiene(root):
    win_user_re = re.compile(r"[A-Za-z]:" + r"\\Us" + r"ers\\")
    unix_user_re = re.compile(r"/(?:ho" + r"me|Us" + r"ers)/[A-Za-z0-9_]+/")
    for fname in CORE_FILES:
        fpath = root / fname
        assert fpath.exists(), f"Missing core file: {fname}"
        raw = fpath.read_bytes()
        for idx, b in enumerate(raw):
            if b < 0x20 and b not in (0x09, 0x0A, 0x0D):
                raise AssertionError(f"ASCII control char 0x{b:02x} at byte {idx} in {fname}")
        txt = raw.decode("utf-8")
        assert EXPECTED_ATTRIBUTION in txt, f"Missing exact attribution in {fname}"
        assert not win_user_re.search(txt), f"Windows path leak detected in {fname}"
        assert not unix_user_re.search(txt), f"Unix path leak detected in {fname}"


def verify_archival_pdfs_if_present(root, data):
    witnesses = data["archival_witnesses_checked"]
    checked = 0
    for w in witnesses:
        fn = w["filename"]
        candidates = [
            root / fn,
            root / "archival" / fn,
        ]
        found = next((p for p in candidates if p.is_file()), None)
        if found is None:
            continue
        raw = found.read_bytes()
        assert len(raw) == w["bytes"], f"Byte size mismatch for {fn}"
        digest = hashlib.sha256(raw).hexdigest()
        assert digest == w["sha256"], f"SHA-256 mismatch for {fn}"
        checked += 1
    return checked, len(witnesses)


def main():
    parser = argparse.ArgumentParser(description="Read-only verifier for Catalogue #11501.")
    parser.add_argument("--write", action="store_true", help="Unused opt-in flag (verifier is strictly read-only).")
    parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent
    json_path = root / "cat11501_verified.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))

    assert data["catalogue_id"] == 11501
    assert data["verdict"] == "UNSOLVED_STRUCTURAL_ANALYSIS"
    assert data["attribution"] == EXPECTED_ATTRIBUTION

    verify_variant_stats(data["cipher_lines_v0_conservative"], data["stats_v0_conservative"], "V0")
    verify_variant_stats(data["cipher_lines_v1_ink_revised"], data["stats_v1_ink_revised"], "V1")
    verify_bandala_negative(data)
    max_aff = verify_affine_sanity(
        data["stats_v1_ink_revised"]["passage1_tokens"],
        data["stats_v1_ink_revised"]["passage2_tokens"],
    )
    verify_hygiene(root)
    pdfs_checked, pdfs_total = verify_archival_pdfs_if_present(root, data)

    print(
        f"PASS: cat11501 verified (V0 IC={data['stats_v0_conservative']['ic_full']}, "
        f"V1 IC={data['stats_v1_ink_revised']['ic_full']}, "
        f"max_affine_bg={max_aff}, pdfs_checked={pdfs_checked}/{pdfs_total}, "
        f"hygiene=CLEAN, mode=read-only)"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
