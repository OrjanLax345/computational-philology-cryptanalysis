#!/usr/bin/env python3
"""Standalone integrity verifier for the Catalogue #3761 archive packet.

Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
License: MIT.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat3761.md",
    "cat3761_verified.json",
    "replay_cat3761.py",
    "verify_cat3761.py",
]


def has_ctrl_chars(data):
    for i, b in enumerate(data):
        if (0 <= b <= 8) or (11 <= b <= 31 and b != 13) or b == 127:
            return i, b
    return None


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    for name in STATIC_WHITELIST:
        p = os.path.join(HERE, name)
        if not os.path.isfile(p):
            raise SystemExit(f"FAIL missing {name}")
        bad = has_ctrl_chars(open(p, "rb").read())
        if bad is not None:
            raise SystemExit(f"FAIL control char in {name} at {bad[0]}: 0x{bad[1]:02x}")
    print(f"OK whitelist={len(STATIC_WHITELIST)} ctrl_chars=0")

    data = json.load(open(os.path.join(HERE, "cat3761_verified.json"), encoding="utf-8"))
    assert data["catalog_id"] == 3761
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    assert len(data["escalation_checklist"]) == 5
    assert data["escalation_nomination"]["nominate"] is True

    ia_dir = os.path.join(HERE, "_ia")
    checked = 0
    if os.path.isdir(ia_dir):
        for art in data.get("source_artifacts", []):
            ap = os.path.join(ia_dir, art["file"])
            if os.path.isfile(ap):
                assert os.path.getsize(ap) == art["bytes"], art["file"]
                assert sha256_file(ap) == art["sha256"], art["file"]
                checked += 1
    print(f"OK _ia_sha256_checked={checked}/{len(data.get('source_artifacts', []))}")

    sys.path.insert(0, HERE)
    import replay_cat3761 as rep
    r = rep.run_replay()
    st = data["stats"]
    assert r["p50_no_repeat_len"] == st["p50_no_repeat_len"]
    assert r["p50_vowels_no_repeat"] == st["p50_vowels_no_repeat"]
    assert r["p50_bfp_count"] == st["p50_bfp_count"]
    assert r["binom_p_vowels_vs_same_col"] == st["binom_p_vowels_vs_same_col"]
    assert r["binom_p_bfp_vs_same_col"] == st["binom_p_bfp_vs_same_col"]
    assert r["binom_p_bfp_bonf_x5"] == st["binom_p_bfp_bonf_x5"]
    print("OK replay_match=True")


if __name__ == "__main__":
    main()
