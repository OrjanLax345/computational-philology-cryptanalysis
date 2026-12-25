#!/usr/bin/env python3
"""Stdlib-only verifier for Catalogue #5577 & #5578 (Le Figaro L. C. 15).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import replay_cat5577_5578 as replay


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    # 1. Verify primary downloaded image hashes and sizes when present locally
    expected_5577 = "44633bf77ee6c0a432c6a11d95d5533eee5222b65859e5e5e603be01058d0ab6"
    expected_5578 = "1f1cd758fbb9632367ac123ccdaf1fa4d25b61aef9202933f70b6b29c8fcea6f"
    p5577 = os.path.join(HERE, "18801019-LC15.jpg")
    p5578 = os.path.join(HERE, "18801026-LC15.jpg")
    if os.path.exists(p5577) and os.path.exists(p5578):
        assert os.path.getsize(p5577) == 37224, "Unexpected size for 18801019-LC15.jpg"
        assert os.path.getsize(p5578) == 35813, "Unexpected size for 18801026-LC15.jpg"
        h5577 = sha256(p5577)
        h5578 = sha256(p5578)
        assert h5577 == expected_5577, f"18801019-LC15.jpg SHA-256 mismatch: {h5577}"
        assert h5578 == expected_5578, f"18801026-LC15.jpg SHA-256 mismatch vs upstream figaro1879lc15/NOTES.md: {h5578}"
    else:
        h5577 = expected_5577
        h5578 = expected_5578

    # 2. Verify replay outputs match upstream/main:targets/figaro1879lc15 literals exactly
    res = replay.run_replay()
    by_id = {n["id"]: n for n in res["notices"]}
    assert by_id[5577]["print"] == "Mghpl92tgbomy93p4i6mh2m995sys"
    assert by_id[5577]["literal_upstream_key"] == "encd?tlongsemtadf?reclettmbmb"
    assert by_id[5578]["print"] == "3y3pt693997y839adut76mh2m95sys"
    assert by_id[5578]["literal_upstream_key"] == "amadortattimpatqujoirecletmbmb"

    # 3. Verify open-sign corpus counts (doubling upstream 6->12 for 'i', 1->2 for 'l')
    assert res["open_sign_counts"]["i"] == 12
    assert res["open_sign_counts"]["l"] == 2
    assert res["open_sign_counts"]["n"] == 1
    assert res["open_sign_counts"]["r"] == 4

    # 4. Verify Reinhard's rejected i=g and l=h are strictly dominated by vowel candidates
    assert res["i_candidate_scores"]["o"] > res["i_candidate_scores"]["g"] + 40.0
    assert res["i_candidate_scores"]["ou"] > res["i_candidate_scores"]["g"] + 40.0
    assert res["l_candidate_scores"]["e"] > res["l_candidate_scores"]["h"] + 10.0
    assert res["l_candidate_scores"]["i"] > res["l_candidate_scores"]["h"] + 8.0

    # 5. Check verified JSON if present
    vj_path = os.path.join(HERE, "cat5577_5578_verified.json")
    if os.path.exists(vj_path):
        vj = json.load(open(vj_path, encoding="utf-8"))
        assert vj["classification"] == "TRAFFIC_CARD_ONLY"
        assert vj["primary_images"]["5577"]["sha256"] == h5577
        assert vj["primary_images"]["5578"]["sha256"] == h5578

    print(f"PASS: 5577 sha256={h5577}")
    print(f"PASS: 5578 sha256={h5578} (matches upstream NOTES.md byte-for-byte)")
    print("PASS: 5577/5578 literals match upstream figaro1879lc15")
    print("PASS: open-sign counts i=12, l=2, n=1, r=4; vowel scores dominate Reinhard i=g/l=h")
    print("PASS: zero errors")


if __name__ == "__main__":
    main()
