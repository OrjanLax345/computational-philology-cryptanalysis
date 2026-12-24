#!/usr/bin/env python3
"""Standalone verification suite for Catalogue ID 7081 (PARTIAL_BREAK packet).

License: MIT
Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
"""

import csv
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat7081.md",
    "STAGED_ISSUE_CAT7081.md",
    "cat7081_groups.tsv",
    "cat7081_key_reconstructed.tsv",
    "cat7081_surtuk_stripped.tsv",
    "cat7081_verified.json",
    "replay_cat7081.py",
    "verify_cat7081.py",
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for ch in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(ch)
    return h.hexdigest()


def load_tsv(path):
    with open(path, encoding="utf-8", newline="") as fh:
        lines = [ln for ln in fh if ln.strip() and not ln.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    manifest_path = os.path.join(HERE, "packet_manifest.json")
    if os.path.exists(manifest_path):
        manifest = json.load(open(manifest_path, encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
    else:
        whitelist = STATIC_WHITELIST

    # 1. Verify all whitelisted files exist and are non-empty
    for rel in whitelist:
        p = os.path.join(HERE, rel)
        assert os.path.isfile(p) and os.path.getsize(p) > 0, f"Missing/empty file: {rel}"

    # 2. Verify cat7081_groups.tsv
    groups = load_tsv(os.path.join(HERE, "cat7081_groups.tsv"))
    assert len(groups) == 45, f"Expected 45 groups, got {len(groups)}"
    five_d = [r for r in groups if len(r["raw_token"]) == 5]
    four_d = [r for r in groups if len(r["raw_token"]) == 4]
    assert len(five_d) == 44 and len(four_d) == 1
    assert sum(len(r["raw_token"]) for r in groups) == 224

    # 3. Verify cat7081_surtuk_stripped.tsv exact parity with cat7081_groups.tsv
    stripped = load_tsv(os.path.join(HERE, "cat7081_surtuk_stripped.tsv"))
    assert len(stripped) == 45
    for g_row, s_row in zip(groups, stripped):
        assert g_row["token_id"] == s_row["token_id"]
        tok = g_row["raw_token"]
        assert tok == s_row["raw_token"]
        if len(tok) == 5:
            d = int(tok[2])
            p1 = f"{(int(tok[0:2]) - d) % 100:02d}"
            p2 = f"{(int(tok[3:5]) - d) % 100:02d}"
            assert s_row["dummy_pos2"] == str(d)
            assert s_row["pair1_sub_m100"] == p1
            assert s_row["pair2_sub_m100"] == p2
            assert s_row["reencrypted_token"] == tok
            assert s_row["roundtrip_ok"] == "YES"

    # 4. Verify cat7081_key_reconstructed.tsv (Fortuna key)
    key_rows = load_tsv(os.path.join(HERE, "cat7081_key_reconstructed.tsv"))
    assert len(key_rows) == 38, f"Expected 38 Fortuna key rows, got {len(key_rows)}"
    seen_pairs = set()
    for r in key_rows:
        assert r["pair"] not in seen_pairs, f"Duplicate pair: {r['pair']}"
        seen_pairs.add(r["pair"])

    # 5. Verify cat7081_verified.json schema, checklist, and source SHA-256s (if _ia/ present)
    vj = json.load(open(os.path.join(HERE, "cat7081_verified.json"), encoding="utf-8"))
    assert vj["catalog_id"] == 7081
    assert vj["verdict"] == "PARTIAL_BREAK"
    req_checks = {
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    }
    assert req_checks.issubset(set(vj["escalation_checklist"].keys()))

    ia_dir = os.path.join(HERE, "_ia")
    checked_ia = 0
    if os.path.isdir(ia_dir):
        for art in vj["source_artifacts"]:
            ap = os.path.join(ia_dir, art["file"])
            if os.path.isfile(ap):
                assert os.path.getsize(ap) == art["bytes"], f"Size mismatch: {art['file']}"
                assert sha256_file(ap) == art["sha256"], f"SHA-256 mismatch: {art['file']}"
                checked_ia += 1

    # 6. Execute replay_cat7081.py and cross-check key statistical assertions
    proc = subprocess.run(
        [sys.executable, "-B", os.path.join(HERE, "replay_cat7081.py")],
        capture_output=True, text=True, check=True
    )
    out = json.loads(proc.stdout)
    assert out["layer2_roundtrip_exact"] == "44/44"
    assert out["mc_all44"]["obs_uniq_pairs"] == 43
    assert out["mc_all44"]["le_uniq_pairs"] == 0
    assert out["mc_s34"]["obs_uniq_pairs"] == 28
    assert out["mc_all44"]["obs_max_distinct_4d_collapse"] == 3
    assert out["fortuna_p83_check"] == "81/81"
    assert out["fortuna_p85_red_ink_aborted_trial"] == "осее"

    print(
        f"PASS verify_cat7081.py | files={len(whitelist)} | groups=45 (44x5d+1x4d) | "
        f"Layer2=44/44 roundtrip | uniq=43/88 (0/20000 MC) | Fortuna=81/81 | _ia_sha256={checked_ia}"
    )


if __name__ == "__main__":
    main()
