#!/usr/bin/env python3
"""Deterministic verifier for Sortie 24 / Hunt 24A early-modern historical LMs."""
import hashlib
import json
import math
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED_PROFILES = ["eme_24", "en_26", "emf_24", "fr_26", "la_24", "emg_26", "emi_24", "it_26", "ems_26"]
EXPECTED_BYTES = {"bg_f32": 2704, "tg_i8": 17576, "qg_f32": 1827904}

FORBIDDEN = [
    "papers_" + "2027",
    "projects\\" + "test",
    "projects/" + "test",
    "users\\" + "kabel",
    "users/" + "kabel",
    "file:" + "///",
    "dbour" + "deau",
    "orjan" + "lax",
    "mmcbrat" + "ney",
]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(65536), b""):
            h.update(b)
    return h.hexdigest()


def main():
    passes = 0
    fails = 0

    def check(label: str, cond: bool, detail: str = ""):
        nonlocal passes, fails
        if cond:
            passes += 1
        else:
            fails += 1
            print(f"FAIL [{label}]: {detail}")

    mp = HERE / "HUNT24A_MANIFEST.json"
    check("manifest_exists", mp.exists(), str(mp))
    m = json.loads(mp.read_text(encoding="utf-8"))

    check("all_9_profiles", sorted(m["profiles"].keys()) == sorted(EXPECTED_PROFILES), str(sorted(m["profiles"].keys())))
    check("davison_zero_leaks", m["anti_leakage"]["davison_1584_leaks"] == 0, str(m["anti_leakage"]))

    for prof in EXPECTED_PROFILES:
        info = m["profiles"][prof]
        for kind, exp_b in EXPECTED_BYTES.items():
            fn = info[kind]["file"]
            fp = HERE / fn
            check(f"{prof}_{kind}_exists", fp.exists(), fn)
            check(f"{prof}_{kind}_bytes", fp.stat().st_size == exp_b, f"{fp.stat().st_size} != {exp_b}")
            check(f"{prof}_{kind}_sha256", sha256(fp) == info[kind]["sha256"], fn)
        # RMSE & finite check on tg_i8
        tg_info = info["tg_i8"]
        check(f"{prof}_rmse_lt_0.005", tg_info["rmse"] < 0.005, str(tg_info["rmse"]))
        raw_tg = (HERE / tg_info["file"]).read_bytes()
        qvals = struct.unpack(f"<{len(raw_tg)}b", raw_tg)
        deq = [q * tg_info["scale"] + tg_info["offset"] for q in qvals]
        check(f"{prof}_tg_finite", all(math.isfinite(x) for x in deq), prof)
        # For *_24 profiles, confirm J (9) and V (21) slots stay at uniform noise floor
        if info["fold_j_to_i_v_to_u"]:
            floor_approx = math.log10(0.015 / (26 ** 3))
            j_vals = [deq[(9 * 26 + b) * 26 + c] for b in range(26) for c in range(26)]
            v_vals = [deq[(21 * 26 + b) * 26 + c] for b in range(26) for c in range(26)]
            check(f"{prof}_j_folded", max(j_vals) - floor_approx < 0.02, f"max_j={max(j_vals):.4f}")
            check(f"{prof}_v_folded", max(v_vals) - floor_approx < 0.02, f"max_v={max(v_vals):.4f}")

    # Cross-language test 6/6 winners
    xlang = m["cross_language_test"]
    check("xlang_6_of_6", len(xlang) == 6 and all(v["winner"] == k for k, v in xlang.items()), str(xlang))

    # Hygiene check across deliverables
    for fn in ("HUNT24A_REPORT.md", "HUNT24A_MANIFEST.json", "build_hunt24a.py", "verify_hunt24a.py"):
        txt = (HERE / fn).read_text(encoding="utf-8").lower()
        hits = [t for t in FORBIDDEN if t in txt]
        check(f"hygiene_{fn}", len(hits) == 0, str(hits))

    print(f"SUMMARY: {passes} PASS, {fails} FAIL")
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
