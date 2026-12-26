#!/usr/bin/env python3
"""Read-only verification script for Catalogue #12223 structural analysis packet.

Attribution: Google Gemini (via Google Antigravity)
Usage:
    python3 verify_cat12223.py

Strictly read-only; standard library only; no network; runs cleanly both in the
full working packet and in an isolated 4-file standalone directory.
"""
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

KNOWN_1919_KEYS = {
    "kun1919_20204_W26": [
        15, 24, 10, 3, 5, 14, 17, 21, 25, 4, 11, 1, 9,
        13, 8, 16, 2, 22, 6, 7, 18, 0, 19, 20, 23, 12,
    ],
    "rakovsky1919_10003_W19": [
        7, 13, 3, 1, 10, 6, 18, 2, 0, 4, 5, 8, 17, 11, 14, 15, 16, 12, 9,
    ],
    "soviet1919_27001_W19": [
        1, 11, 16, 5, 0, 15, 6, 4, 14, 17, 18, 8, 10, 13, 2, 3, 7, 9, 12,
    ],
    "soviet1919_27003_W25": [
        0, 8, 1, 7, 10, 4, 11, 14, 24, 2, 5, 6, 13,
        12, 16, 9, 18, 21, 22, 15, 23, 17, 20, 3, 19,
    ],
}

EXPECTED_SEG1_GROUPS = [
    "aunpr", "eattl", "aieer", "innnr", "ithal", "hoaoh",
    "noegs", "iweso", "xsfni", "utcod", "inuii", "eiacc", "imhch",
    "epeeo", "seebnl", "msobi", "lniet", "beahe", "eldss", "ssfne", "noinu",
    "mlunu", "sngte", "oiuse", "fgiro", "rpriu",
]
EXPECTED_SEG2_GROUPS = [
    "estlo", "armrm", "eiiiu", "ilfiv", "flsbt", "ohnse", "evvte", "ekdon", "natnr",
    "eusid", "fsuse", "krlas", "kknap", "ttwor", "iniee", "tsnom",
]


def ic1(s: str) -> float:
    c = collections.Counter(s)
    n = len(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def ic2(s: str) -> float:
    bg = [s[i : i + 2] for i in range(len(s) - 1)]
    c = collections.Counter(bg)
    n = len(bg)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def check_hygiene(path: Path) -> None:
    raw = path.read_bytes()
    for b in raw:
        if b < 0x20 and b not in (0x09, 0x0A, 0x0D):
            raise AssertionError(f"ASCII control byte 0x{b:02x} in {path.name}")
    txt = raw.decode("utf-8")
    win_pat = "[A-Za-z]:" + chr(92) * 2 + "U" + "sers" + chr(92) * 2
    mac_pat = chr(47) + "U" + "sers" + chr(47)
    if re.search(win_pat + "|" + mac_pat, txt):
        raise AssertionError(f"Local user path detected in {path.name}")
    if chr(64) in txt:
        raise AssertionError(f"Unexpected at-sign in {path.name}")


def main() -> int:
    json_path = HERE / "cat12223_verified.json"
    report_path = HERE / "REPORT_cat12223.md"
    license_path = HERE / "LICENSE"
    script_path = Path(__file__).resolve()

    for p in (json_path, report_path, license_path, script_path):
        if not p.is_file():
            raise AssertionError(f"Missing required packet file: {p.name}")
        check_hygiene(p)

    data = json.loads(json_path.read_text(encoding="utf-8"))
    report = report_path.read_text(encoding="utf-8")
    lic = license_path.read_text(encoding="utf-8")

    # 1. Core metadata & attribution parity
    attr = "Google Gemini (via Google Antigravity)"
    assert data["catalogue_id"] == 12223
    assert data["attribution"] == attr
    assert data["verdict"] == "UNSOLVED_STRUCTURAL_ANALYSIS"
    assert attr in report, "Missing attribution in REPORT_cat12223.md"
    assert attr in lic, "Missing attribution in LICENSE"
    assert "UNSOLVED_STRUCTURAL_ANALYSIS" in report

    # 2. Exact verbatim transcription checks
    tr = data["transcription"]
    assert tr["seg1_groups"] == EXPECTED_SEG1_GROUPS, "seg1_groups mismatch"
    assert tr["seg2_groups"] == EXPECTED_SEG2_GROUPS, "seg2_groups mismatch"
    seg1 = "".join(tr["seg1_groups"]).upper()
    seg2 = "".join(tr["seg2_groups"]).upper()
    full = seg1 + seg2
    assert tr["seg1_raw"] == seg1 and len(seg1) == 131
    assert tr["seg2_raw"] == seg2 and len(seg2) == 80
    assert tr["full_raw"] == full and len(full) == 211
    assert tr["total_typed_groups"] == 42
    assert tr["seg1_typed_groups"] == 26
    assert tr["seg2_typed_groups"] == 16
    assert tr["total_typed_chars"] == 211
    assert tr["station6_five_cell_convention"]["seg1_cells"] == 130
    assert tr["station6_five_cell_convention"]["seg2_cells"] == 80
    assert tr["seg1_groups"][14] == "seebnl" and len(tr["seg1_groups"][14]) == 6

    # 3. Programmatic statistics recomputation (catches JSON tampering)
    st = data["statistics"]
    assert abs(st["ic1_full"] - round(ic1(full), 5)) < 1e-6
    assert abs(st["ic1_seg1"] - round(ic1(seg1), 5)) < 1e-6
    assert abs(st["ic1_seg2"] - round(ic1(seg2), 5)) < 1e-6
    assert abs(st["ic1_squared"] - round(ic1(full) ** 2, 5)) < 1e-6
    assert abs(st["ic2_full"] - round(ic2(full), 5)) < 1e-6
    counts = dict(sorted(collections.Counter(full).items()))
    assert st["letter_counts"] == counts, "letter_counts mismatch"
    assert sum(counts.values()) == 211
    missing = [ch for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if ch not in counts]
    assert st["missing_letters"] == missing == ["J", "Q", "Y", "Z"]
    vowels = sum(counts.get(v, 0) for v in "AEIOU")
    assert st["vowel_count"] == vowels == 89
    assert abs(st["vowel_ratio"] - round(vowels / 211, 4)) < 1e-6
    assert st["o_count"] == counts["O"] == 15
    assert abs(st["o_pct"] - round(100.0 * 15 / 211, 2)) < 1e-6

    # 4. Known 1919 sibling key bijectivity checks
    for kname, order in KNOWN_1919_KEYS.items():
        assert sorted(order) == list(range(len(order))), f"Invalid permutation: {kname}"

    # 5. Empirical truncation curve arithmetic parity
    pts = data["empirical_front_truncation_curve_kun1919"]["points"]
    assert len(pts) == 6
    for pt in pts:
        expected_delta = round(pt["true_p0_mean"] - pt["wrong_p11_mean"], 4)
        assert abs(pt["delta"] - expected_delta) < 1e-4, f"Delta mismatch at {pt['cols_kept']}"
        assert pt["cells"] == pt["cols_kept"] * 22

    # 6. Report cross-parity on hashes & key numbers
    src = data["source"]
    assert src["pdf_sha256"] in report
    assert src["p059_png_sha256"] in report
    assert f"{st['ic1_full']:.5f}" in report
    assert f"{st['ic2_full']:.5f}" in report

    print(
        f"PASS verify_cat12223.py | groups={tr['total_typed_groups']} chars={len(full)} "
        f"IC1={st['ic1_full']:.5f} IC2={st['ic2_full']:.5f} "
        f"known_keys={len(KNOWN_1919_KEYS)} trunc_pts={len(pts)} hygiene=CLEAN"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
