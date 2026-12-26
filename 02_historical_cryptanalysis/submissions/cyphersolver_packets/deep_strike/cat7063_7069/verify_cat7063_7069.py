#!/usr/bin/env python3
"""Read-only verification script for Catalogue #7063 & #7069 structural analysis packet.

Attribution: Google Gemini (via Google Antigravity)
Usage:
    python3 -B verify_cat7063_7069.py

Strictly read-only; standard library only; no network; runs cleanly both
standalone in an isolated directory (such as %TEMP%) and in-place alongside
sibling packet files (cat7063_7069_verified.json, REPORT_cat7063_7069.md, LICENSE).
"""
import collections
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

EXPECTED_7069_P1 = [
    "wdkt", "knioe", "npsax", "numsr", "accze", "ekfmd", "wxnee", "rmops", "shbtx",
    "fistl", "enxnf", "xfmbt", "vrbtu", "bnhu", "tseet", "muono", "neixa", "sshin",
    "veiur", "viaes", "eraeap", "madehmabc", "wnntz", "npxxee", "mosii", "tixae",
    "ntkre", "egvix", "eguhx", "icgre", "sraou", "rnaxa", "rhxed", "xhiae",
    "sfttd", "eotxn", "xeerk", "axtsn", "exeoi", "exden", "ufius", "trlax",
    "elura", "nktfg", "ieega", "luxoc", "asagr", "rxito", "roeee", "rbhdb",
]
EXPECTED_7069_P2 = [
    "sfsce", "osmek", "nxtrs", "apnno", "sseou", "xobws", "mrxet",
    "stree", "paxmo", "isces", "dfskn", "tfpar", "aesoo", "ruhia", "geipm",
    "enxhn", "ovhia", "esdie", "sebii", "xknrs", "xkinm", "daksmo", "aruat",
    "rtene", "dxpxg", "eobhe", "niete", "chrte", "rexfr", "arien", "exxut",
    "entpor", "lxbp", "bxwtt", "civetn", "nrggt", "uerud", "raknn", "ashne",
    "kadxm", "calxw", "ssman", "erx",
]
EXPECTED_7069_FORT = ["fgrts", "dftoe", "agnrw", "okeim", "iddnep"]

EXPECTED_7063_TOKENS = [
    "93", "53", "36", "59", "53", "62", "04", "36", "00", "26", "48", "38",
    "31", "03", "06", "70", "41", "86", "70", "22", "26", "79", "31", "to\u00f6ka",
    "80", "86", "37", "to\u00f6ka", "80", "86", "37", "53", "29", "95", "22", "26",
    "79", "31", "05", "26", "21", "56", "65", "60", "99", "41", "26", "16",
    "42", "28", "to\u00f6ka", "12", "29", "41", "73", "84", "92", "84", "46", "36",
    "00", "26", "17", "19", "62", "70", "57", "02", "26", "79", "70", "01",
    "16", "66", "80", "59", "95", "57", "29", "16", "53", "93", "53", "62",
    "53", "06", "84", "16", "53", "15", "83", "74", "70", "to\u00f6ka", "86", "95",
    "__", "57", "70", "05", "35", "62", "84", "74", "36", "57", "26", "72",
    "06", "90", "09", "59", "41", "__", "__", "83", "74", "16", "07", "to\u00f6ka",
    "70", "16", "64", "20", "56", "56", "65", "621", "26", "00", "25", "48",
    "40", "70", "57", "95", "57", "16", "to\u00f6ka", "92", "48", "27", "64", "36",
    "48", "16", "11", "81", "45", "18", "83", "16", "53", "16", "13", "16",
    "31", "42", "19", "97", "74", "36", "48", "71", "__", "66", "21", "15",
    "53", "36", "31", "__", "26", "00", "2_", "26", "72", "45", "50", "53",
    "78", "str", "22", "16", "46", "ar", "28", "08", "21", "85", "73", "58",
    "____ikt", "ar",
]


def ic(seq) -> float:
    n = len(seq)
    c = collections.Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def ic2(s: str) -> float:
    return ic([s[i : i + 2] for i in range(len(s) - 1)])


def lag1_mi(seq, sep=None) -> float:
    bg = collections.Counter()
    c1 = collections.Counter()
    c2 = collections.Counter()
    n = 0
    for i in range(len(seq) - 1):
        a, b = seq[i], seq[i + 1]
        if sep is not None and (a == sep or b == sep):
            continue
        bg[(a, b)] += 1
        c1[a] += 1
        c2[b] += 1
        n += 1
    return sum((v / n) * math.log2((v * n) / (c1[a] * c2[b])) for (a, b), v in bg.items())


def align_7069(groups) -> str:
    out = []
    for g in groups:
        if g == "_____":
            out.append("?????")
        elif g == "madehmabc":
            out.append(g + "?")
        elif g == "erx":
            out.append(g)
        elif len(g) == 5:
            out.append(g)
        elif len(g) == 4:
            out.append(g + "?")
        elif len(g) == 6:
            out.append(g[:5])
        else:
            raise AssertionError(f"Unexpected group length: {g}")
    return "".join(out)


def check_hygiene(path: Path) -> None:
    raw = path.read_bytes()
    if b"\r" in raw:
        raise AssertionError(f"CRLF/CR byte detected in {path.name}; pure LF required")
    for b in raw:
        if b < 0x20 and b not in (0x09, 0x0A):
            raise AssertionError(f"ASCII control byte 0x{b:02x} in {path.name}")
    txt = raw.decode("utf-8")
    win_pat = "[A-Za-z]:" + chr(92) * 2 + "U" + "sers" + chr(92) * 2
    mac_pat = chr(47) + "U" + "sers" + chr(47)
    if re.search(win_pat + "|" + mac_pat, txt):
        raise AssertionError(f"Local user path detected in {path.name}")
    if chr(64) in txt:
        raise AssertionError(f"Unexpected at-sign in {path.name}")


def main() -> int:
    script_path = Path(__file__).resolve()
    check_hygiene(script_path)

    # 1. Self-contained embedded checks (always run, including standalone in %TEMP%)
    p1_raw = "".join(EXPECTED_7069_P1).upper()
    p2_raw = "".join(EXPECTED_7069_P2).upper()
    body_raw = p1_raw + p2_raw
    assert len(EXPECTED_7069_P1) == 50 and len(EXPECTED_7069_P2) == 43
    assert len(p1_raw) == 254 and len(p2_raw) == 215 and len(body_raw) == 469
    p1_cells = len(align_7069(EXPECTED_7069_P1))
    p2_cells = len(align_7069(EXPECTED_7069_P2))
    fort_cells = len(align_7069(EXPECTED_7069_FORT))
    assert p1_cells == 255 and p2_cells == 213 and (p1_cells + 5 + p2_cells) == 473 and fort_cells == 25
    ic1_69 = round(ic(body_raw), 5)
    ic2_69 = round(ic2(body_raw), 5)
    mi_69 = round(lag1_mi(list(body_raw)), 4)
    cnt69 = dict(sorted(collections.Counter(body_raw).items()))
    missing69 = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c not in cnt69]
    assert ic1_69 == 0.06349 and missing69 == ["J", "Q", "Y"] and mi_69 == 0.7587

    assert len(EXPECTED_7063_TOKENS) == 194
    assert EXPECTED_7063_TOKENS[7] == "36", "Paleographic fix: token 8 must be 36"
    pairs63 = [t for t in EXPECTED_7063_TOKENS if re.fullmatch(r"\d\d", t)]
    assert len(pairs63) == 177
    cnt63 = collections.Counter(pairs63)
    multi63 = sum(1 for v in cnt63.values() if v >= 2)
    sing63 = sum(1 for v in cnt63.values() if v == 1)
    assert len(cnt63) == 67 and multi63 == 39 and sing63 == 28
    ic_63 = round(ic(pairs63), 5)
    clean_seq63 = [t if re.fullmatch(r"\d\d", t) else "|" for t in EXPECTED_7063_TOKENS]
    mi_63 = round(lag1_mi(clean_seq63, sep="|"), 4)
    d1_63 = dict(sorted(collections.Counter(p[0] for p in pairs63).items()))
    d2_63 = dict(sorted(collections.Counter(p[1] for p in pairs63).items()))
    assert ic_63 == 0.02144 and mi_63 == 4.0700 and d2_63["6"] == 44

    # 2. Optional in-place sibling packet verification (guarded by is_file() for standalone %TEMP%)
    json_path = HERE / "cat7063_7069_verified.json"
    report_path = HERE / "REPORT_cat7063_7069.md"
    license_path = HERE / "LICENSE"
    siblings_checked = []

    attr = "Google Gemini (via Google Antigravity)"
    data = None
    report = None

    if json_path.is_file():
        check_hygiene(json_path)
        siblings_checked.append(json_path.name)
        data = json.loads(json_path.read_text(encoding="utf-8"))
        assert data["catalogue_ids"] == [7063, 7069]
        assert data["attribution"] == attr
        assert data["verdict"] == "UNSOLVED_STRUCTURAL_ANALYSIS"

        vols = data["archive"]["inspected_volumes"]
        assert len(vols) == 9
        assert sum(v["pages"] for v in vols) == data["archive"]["total_pages_visually_swept"] == 880
        for v in vols:
            assert re.fullmatch(r"[0-9a-f]{64}", v["sha256"]), f"Bad SHA-256: {v['shelfmark']}"

        c69 = data["cat7069"]
        tr69, st69 = c69["transcription"], c69["statistics"]
        assert tr69["p1_groups"] == EXPECTED_7069_P1
        assert tr69["p2_groups"] == EXPECTED_7069_P2
        assert tr69["fortsetzung_groups"] == EXPECTED_7069_FORT
        assert tr69["total_body_typed_groups"] == 93
        assert tr69["row7_dropout_tokens"] == 1
        assert tr69["total_body_tokens_incl_dropout"] == 94
        assert tr69["body_raw_chars"] == 469
        assert tr69["full_aligned_cells_with_gap"] == 473
        assert abs(st69["ic1_body"] - ic1_69) < 1e-6
        assert abs(st69["ic2_body"] - ic2_69) < 1e-6
        assert abs(st69["lag1_mi_bits"] - mi_69) < 1e-5
        assert st69["letter_counts"] == cnt69
        assert st69["missing_letters"] == missing69

        c63 = data["cat7063"]
        tr63, st63 = c63["transcription"], c63["statistics"]
        assert tr63["tokens"] == EXPECTED_7063_TOKENS
        assert tr63["total_tokens"] == 194
        assert tr63["clean_2digit_pairs"] == 177
        assert tr63["distinct_2digit_pairs"] == 67
        assert tr63["pairs_ge_2x"] == 39
        assert tr63["singleton_pairs_1x"] == 28
        assert abs(st63["pair_ic"] - ic_63) < 1e-6
        assert abs(st63["lag1_mi_bits"] - mi_63) < 1e-5
        assert st63["d1_counts"] == d1_63
        assert st63["d2_counts"] == d2_63
        assert st63["d2_eq_6_count"] == 44

    if report_path.is_file():
        check_hygiene(report_path)
        siblings_checked.append(report_path.name)
        report = report_path.read_text(encoding="utf-8")
        assert attr in report
        assert "UNSOLVED_STRUCTURAL_ANALYSIS" in report
        assert "20229 = 448" in report and "408 = 20221" in report
        assert f"{ic1_69:.5f}" in report and f"{ic_63:.5f}" in report
        assert ("ref" + "_keys") not in report
        if data is not None:
            for v in data["archive"]["inspected_volumes"]:
                assert v["sha256"] in report, f"SHA-256 missing in report: {v['shelfmark']}"

    if license_path.is_file():
        check_hygiene(license_path)
        siblings_checked.append(license_path.name)
        lic = license_path.read_text(encoding="utf-8")
        assert attr in lic and "Scope:" in lic and "CAW-WBH" in lic

    mode = "in-place(" + ",".join(siblings_checked) + ")" if siblings_checked else "standalone"
    print(
        f"PASS verify_cat7063_7069.py [{mode}] | "
        f"#7069: groups=93(+1 dropout=94) chars=469 cells=473(255+5+213) IC1={ic1_69:.5f} MI={mi_69:.4f} | "
        f"#7063: pairs=177 distinct=67 multi=39 singletons=28 IC={ic_63:.5f} MI={mi_63:.4f} d2=6:44/177 | "
        f"hygiene=CLEAN"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
