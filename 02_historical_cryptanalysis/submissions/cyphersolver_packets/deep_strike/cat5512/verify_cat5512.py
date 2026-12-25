#!/usr/bin/env python3
"""Read-only stdlib-only verifier for Catalogue #5512 deliverables (standalone and mirror-safe).

Author: Google Gemini (via Google Antigravity)
License: MIT (see LICENSE)

Never writes or mutates any file on disk. Independently verifies:
  1. Presence, zero ASCII control characters, and zero at-sign leaks across
     LICENSE, REPORT_cat5512.md, replay_cat5512.py, verify_cat5512.py, and cat5512_verified.json.
  2. Exact byte-for-byte parity between cat5512_verified.json and deterministic recomputation from replay_cat5512.py.
  3. Independent checks on all 93 groups, payload_450 SHA-256, letter counts, QTIIO II check,
     tail-300 w=15 col 9 (0/20 vowels), and key metric parity in REPORT_cat5512.md.
  4. Optional SHA-256 verification of raw source files (blog.html, Resistance-*.png) when present locally.
"""
import collections
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import replay_cat5512  # noqa: E402


def check_clean_text(path):
    with open(path, "rb") as f:
        raw = f.read()
    bad = [b for b in raw if (b < 0x20 and b not in (0x09, 0x0A, 0x0D)) or b == 0x7F]
    assert not bad, f"ASCII control bytes found in {path}: {bad[:5]}"
    txt = raw.decode("utf-8")
    assert chr(64) not in txt, f"Unexpected at-sign symbol in {path}"
    return txt


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    json_path = os.path.join(HERE, "cat5512_verified.json")
    report_path = os.path.join(HERE, "REPORT_cat5512.md")
    replay_path = os.path.join(HERE, "replay_cat5512.py")
    verify_path = os.path.join(HERE, "verify_cat5512.py")
    lic_path = os.path.join(HERE, "LICENSE")

    texts = {}
    for p in (json_path, report_path, replay_path, verify_path, lic_path):
        assert os.path.exists(p), f"Missing deliverable: {p}"
        texts[os.path.basename(p)] = check_clean_text(p)

    # Attribution & license checks
    for fname in ("LICENSE", "REPORT_cat5512.md", "replay_cat5512.py", "verify_cat5512.py"):
        assert "Google Gemini (via Google Antigravity)" in texts[fname], f"Missing attribution in {fname}"
    assert "MIT License" in texts["LICENSE"], "LICENSE must be MIT License"

    # Exact read-only parity with deterministic replay
    data = json.loads(texts["cat5512_verified.json"])
    recomputed = replay_cat5512.build_verified_record()
    assert data == recomputed, "cat5512_verified.json does not match deterministic recomputation"
    expected_bytes = (json.dumps(recomputed, indent=2, ensure_ascii=True) + "\n").encode("utf-8")
    with open(json_path, "rb") as f:
        actual_bytes = f.read()
    assert actual_bytes == expected_bytes, "cat5512_verified.json serialization differs from replay_cat5512.py"

    # Structural & cryptographic assertions
    assert data["catalogue_id"] == 5512
    assert data["classification"] == "PROMISING_DEEP_STRIKE"
    groups = data["groups"]
    assert len(groups) == 93 and all(len(g) == 5 and g.isalpha() and g.isupper() for g in groups)
    assert groups[0] == "JFGEU" and groups[-1] == "JFGEU" and groups[1] == "QTIIO"
    assert groups[28] == "ERUOE" and groups[35] == "CMENE"
    assert groups[41] == "TAPCN" and groups[42] == "LTEIS" and groups[75] == "JNAAP"
    assert groups[1][2:4] == "II"

    payload = "".join(groups[2:-1])
    assert len(payload) == 450 and payload == data["payload_450"]
    assert hashlib.sha256(payload.encode("ascii")).hexdigest() == data["payload_450_sha256"]

    c450 = collections.Counter(payload)
    assert dict(sorted(c450.items())) == data["statistics"]["letter_counts"]
    assert c450["N"] == 44 and c450["M"] == 14 and c450["Q"] == 5 and c450["U"] == 25
    assert payload.count("QU") == 0 and payload.count("UQ") == 0

    col9 = payload[150:][9::15]
    assert len(col9) == 20 and col9 == "QNLSTVNSNSDLTRPNVMRT"
    assert sum(ch in "AEIOUY" for ch in col9) == 0

    # Report number parity checks
    rep = texts["REPORT_cat5512.md"]
    st = data["statistics"]
    an = data["structural_anomalies"]
    cond = an["conditional_given_mod3_pools_mc_2000"]
    must_appear = [
        data["payload_450_sha256"],
        f"{st['ct_450_ioc']:.5f}",
        f"{st['language_chi2']['FR']:.2f}",
        f"{st['fr_chi2_excluding_yw_df23']:.2f}",
        f"{st['head150_vs_tail300_homogeneity_chi2_df25']:.2f}",
        f"{st['lag180_kappa_matches']}/270",
        f"{st['lag180_kappa_z']:.2f}",
        f"{an['w3_full_vowel_z']:.3f}",
        f"{an['w11_full_vowel_z']:.3f}",
        f"{an['w33_full_vowel_z']:.3f}",
        f"{an['tail300_mod3_chi2_aeiou']:.2f}",
        f"{an['tail300_mod3_look_elsewhere_30aligned_mc_p']:.4f}",
        f"{cond['tail300_w15_any_zero_cond_p']:.4f}",
        f"{cond['w33_vowel_z_cond_p']:.4f}",
        f"{cond['w11_vowel_z_cond_p']:.4f}",
        col9,
    ]
    for tok in must_appear:
        assert tok in rep, f"Report parity failure: expected token {tok!r} in REPORT_cat5512.md"

    # Optional local source file SHA-256 verification (mirror-safe: skips cleanly if binaries absent)
    checked_sources = 0
    for fname, meta in data["source_files"].items():
        fp = os.path.join(HERE, fname)
        if os.path.exists(fp):
            assert os.path.getsize(fp) == meta["bytes"], f"Size mismatch for {fname}"
            assert sha256_file(fp) == meta["sha256"], f"SHA-256 mismatch for {fname}"
            checked_sources += 1

    print("PASS: All Catalogue #5512 read-only verification checks succeeded.")
    print(f"  groups=93 payload=450 sha256={data['payload_450_sha256']}")
    print(f"  classification={data['classification']} local_sources_checked={checked_sources}")
    print(f"  IoC={st['ct_450_ioc']} chi2_FR={st['language_chi2']['FR']} chi2_FR_excl_YW={st['fr_chi2_excluding_yw_df23']:.2f}")
    print(f"  tail300_w15_col9={col9} (0/20 vowels, cond_p={cond['tail300_w15_any_zero_cond_p']:.4f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
