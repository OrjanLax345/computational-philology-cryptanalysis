#!/usr/bin/env python3
"""Standalone integrity verifier for the Catalogue #11454 archive packet.

Checks:
  1. All STATIC_WHITELIST files exist with 0 ASCII control chars (0x00-0x08, 0x0B-0x1F, 0x7F).
  2. JSON parses cleanly with required schema and 5 escalation_checklist entries.
  3. Conditional _ia/ SHA-256 verification when local source scans are present.
  4. replay_cat11454.py reproduces exact IC, length, unique count, and MC stats.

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
    "REPORT_cat11454.md",
    "cat11454_verified.json",
    "replay_cat11454.py",
    "verify_cat11454.py",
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
    # 1. Check whitelist & control chars
    for name in STATIC_WHITELIST:
        p = os.path.join(HERE, name)
        if not os.path.isfile(p):
            raise SystemExit(f"FAIL missing {name}")
        raw = open(p, "rb").read()
        bad = has_ctrl_chars(raw)
        if bad is not None:
            raise SystemExit(f"FAIL control char in {name} at offset {bad[0]}: 0x{bad[1]:02x}")
    print(f"OK whitelist={len(STATIC_WHITELIST)} ctrl_chars=0")

    # 2. Check verified JSON
    vpath = os.path.join(HERE, "cat11454_verified.json")
    data = json.load(open(vpath, encoding="utf-8"))
    assert data["catalog_id"] == 11454
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    ec = data["escalation_checklist"]
    assert len(ec) == 5, f"expected 5 escalation checks, got {len(ec)}"
    assert "escalation_nomination" in data and "nominate" in data["escalation_nomination"]

    # 3. Conditional _ia/ SHA-256 verification
    ia_dir = os.path.join(HERE, "_ia")
    checked_ia = 0
    if os.path.isdir(ia_dir):
        for art in data.get("source_artifacts", []):
            ap = os.path.join(ia_dir, art["file"])
            if os.path.isfile(ap):
                got_bytes = os.path.getsize(ap)
                got_sha = sha256_file(ap)
                assert got_bytes == art["bytes"], f"{art['file']} bytes {got_bytes} != {art['bytes']}"
                assert got_sha == art["sha256"], f"{art['file']} sha {got_sha} != {art['sha256']}"
                checked_ia += 1
    print(f"OK _ia_sha256_checked={checked_ia}/{len(data.get('source_artifacts', []))}")

    # 4. Replay consistency
    sys.path.insert(0, HERE)
    import replay_cat11454 as rep
    res = rep.run_replay()
    assert res["cipher_groups"] == data["transcription"]["cipher_groups"]
    assert res["length"] == data["stats"]["length"]
    assert res["unique_letters"] == data["stats"]["unique_letters"]
    assert res["ic"] == data["stats"]["ic"]
    assert res["sibling_shift_complete_trials"] == data["stats"]["sibling_shift_complete_trials"]
    assert res["mc_20k_seed42"]["uniform26_p_ic_ge"] == data["stats"]["mc_20k_seed42"]["uniform26_p_ic_ge"]
    assert res["mc_20k_seed42"]["spanish1gram_p_ic_ge"] == data["stats"]["mc_20k_seed42"]["spanish1gram_p_ic_ge"]
    print("OK replay_match=True")


if __name__ == "__main__":
    main()
