"""Standalone read-only verifier for Cat #12174 (no. 300 + sister no. 283) and Cat #12175 (no. 227).

Mirror-safe: uses only the Python standard library and local files
(`cat12174_verified.json`, `key.tsv`, `LICENSE`) in the script directory.
Exits 0 with no raw PDFs or scan images required.

Attribution: Google Gemini (via Google Antigravity).
"""
from collections import Counter
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ABC27 = "абвгдежзиклмнопрстуфхчшщыюя"
SERIES_G_ABC = "абвгдежзиклмнопрстуфхцчшщьыюяэ"


def ic(seq):
    c = Counter(seq)
    n = len(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def extract_pairs(groups):
    return [
        g[i:i + 2]
        for g in groups
        if len(g) == 6 and g.isdigit()
        for i in (0, 2, 4)
    ]


def decode_groups(groups, key_map, keep_null_dot=True):
    out = []
    for g in groups:
        if g.startswith("["):
            out.append(" " + g + " ")
        elif len(g) == 6 and g.isdigit():
            for k in (0, 2, 4):
                p = g[k:k + 2]
                entry = key_map[p]
                if entry["class"] == "null":
                    if keep_null_dot:
                        out.append("·")
                else:
                    out.append(entry["value"])
        else:
            out.append("[" + g + "]")
    return "".join(out)


def series_g_digraph(code3):
    v = int(code3) - 1
    return SERIES_G_ABC[v // 30] + SERIES_G_ABC[v % 30]


def kwadrat_reduce(g6):
    a, b, c, d, e, f = [int(ch) for ch in g6]
    return f"{(b - a) % 10}{(c - f) % 10} {(d - a) % 10}{(e - f) % 10}"


def main():
    json_path = os.path.join(HERE, "cat12174_verified.json")
    tsv_path = os.path.join(HERE, "key.tsv")
    lic_path = os.path.join(HERE, "LICENSE")

    for path in (json_path, tsv_path, lic_path):
        assert os.path.isfile(path), f"Missing required deliverable: {os.path.basename(path)}"

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data["attribution"] == "Google Gemini (via Google Antigravity)"
    assert data["verdict"] == "FULL_BREAK"
    assert data["cipher_system"]["alphabet_27"] == ABC27

    # 1. Load and cross-check key.tsv vs cat12174_verified.json
    active_key = data["cipher_system"]["active_key"]
    tsv_key = {}
    with open(tsv_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            code, val, cls, c283, c300, c227, tot, prov = line.split("\t")
            tsv_key[code] = {
                "value": val,
                "class": cls,
                "count_283": int(c283),
                "count_300": int(c300),
                "count_227": int(c227),
                "total": int(tot),
                "provenance": prov,
            }
    assert tsv_key == active_key, "Mismatch between key.tsv and cat12174_verified.json"

    # 2. Verify exact mod-27 alphabetical law and zero 0-occurrence entries
    targets = {str(t["catalogue_id"]): t for t in data["targets"]}
    g300_maj = targets["12174"]["collated_majority_groups"]
    g300_p75 = targets["12174"]["collated_p75_variant_groups"]
    g283 = targets["12174_sister"]["collated_groups"]
    g227 = targets["12175"]["collated_groups"]

    p283 = extract_pairs(g283)
    p300 = extract_pairs(g300_maj)
    p227 = extract_pairs(g227)
    all_pairs = p283 + p300 + p227
    assert len(p283) == 150 and len(p300) == 57 and len(p227) == 99
    assert len(all_pairs) == 306

    c283, c300, c227 = Counter(p283), Counter(p300), Counter(p227)
    ctot = c283 + c300 + c227
    assert set(ctot.keys()) == set(active_key.keys()), "Key set does not exactly match observed tokens"

    letter_codes = []
    null_codes = []
    for code, entry in active_key.items():
        assert entry["total"] >= 1, f"Zero-occurrence entry in key: {code}"
        assert entry["count_283"] == c283[code]
        assert entry["count_300"] == c300[code]
        assert entry["count_227"] == c227[code]
        assert entry["total"] == ctot[code]
        num = int(code)
        if entry["class"] == "letter":
            assert 1 <= num <= 54
            assert entry["value"] == ABC27[(num - 1) % 27], f"Mod-27 mismatch on {code}"
            letter_codes.append(code)
        else:
            assert entry["class"] == "null" and entry["value"] == "<NULL>"
            assert num == 0 or num > 54
            null_codes.append(code)

    ge2 = sum(1 for k in letter_codes if active_key[k]["total"] >= 2)
    sing = sum(1 for k in letter_codes if active_key[k]["total"] == 1)
    assert len(letter_codes) == 52 and ge2 == 44 and sing == 8 and len(null_codes) == 8
    print(f"PASS [key]: 60 active entries (52 letters = {ge2} >=2x + {sing} singletons; 8 nulls), 306/306 pairs covered, 0 unattested.")

    # 3. Verify mod-27 homophone correlation and folded IC
    cnum = Counter(int(p) for p in all_pairs)
    xs = [cnum[i] for i in range(1, 28)]
    ys = [cnum[i + 27] for i in range(1, 28)]
    mx, my = sum(xs) / 27.0, sum(ys) / 27.0
    r27 = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(
        sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)
    )
    folded = [(int(p) - 1) % 27 for p in all_pairs if 1 <= int(p) <= 54]
    fic = ic(folded)
    assert r27 > 0.83 and fic > 0.054
    assert abs(r27 - data["structural_statistics"]["homophone_count_correlation_r_1_to_27"]) < 0.001
    assert abs(fic - data["structural_statistics"]["folded_mod27_ic"]) < 0.0001
    print(f"PASS [structure]: mod-27 Pearson r(1..27) = {r27:+.4f}, raw pair IC = {ic(all_pairs):.5f}, folded mod-27 IC = {fic:.5f}.")

    # 4. Verify exact mechanical decodes match JSON verbatim
    d283_dot = decode_groups(g283, active_key, True)
    d283_str = decode_groups(g283, active_key, False)
    d300_dot = decode_groups(g300_maj, active_key, True)
    d300_str = decode_groups(g300_maj, active_key, False)
    d300_p75 = decode_groups(g300_p75, active_key, False)
    d227_dot = decode_groups(g227, active_key, True)
    d227_str = decode_groups(g227, active_key, False)

    assert d283_dot == targets["12174_sister"]["raw_mechanical_decode_with_nulls"]
    assert d283_str == targets["12174_sister"]["raw_mechanical_decode_stripped"]
    assert d300_dot == targets["12174"]["raw_mechanical_decode_with_nulls_maj"]
    assert d300_str == targets["12174"]["raw_mechanical_decode_stripped_maj"]
    assert d300_p75 == targets["12174"]["raw_mechanical_decode_stripped_p75"]
    assert d227_dot == targets["12175"]["raw_mechanical_decode_with_nulls"]
    assert d227_str == targets["12175"]["raw_mechanical_decode_stripped"]

    # Check key Russian phrases in unedited mechanical decodes
    for phrase in ("вмоемраспоряжениидвамоторнопарусныхсуднамогущихзаходитвовсезакордонныепорты", "чернморя", "еслиестлюдикпереправеипоручениясообщите"):
        assert phrase in d283_str, f"Missing expected phrase in no. 283: {phrase}"
    for phrase in ("сего", "синопвко", "антинопол"):
        assert phrase in d300_p75, f"Missing expected phrase in no. 300 (p.75): {phrase}"
    for phrase in ("восемдесятсообщикакпостукитснашеичастю",):
        assert phrase in d227_str, f"Missing expected phrase in no. 227: {phrase}"
    print("PASS [decode]: All 3 raw mechanical decodes match JSON verbatim and contain verified Russian plaintext.")

    # 5. Verify individual witness counts (6 copies of no. 300, 3 copies of no. 283, 1 copy of no. 227)
    assert len(targets["12174"]["witnesses"]) == 6
    assert len(targets["12174_sister"]["witnesses"]) == 3
    assert len(targets["12175"]["witnesses"]) == 1
    # Verify p.22 and p.77 both independently contain exact Russian anchor phrases
    d283_p22 = decode_groups(targets["12174_sister"]["witnesses"]["665_2_p22"]["groups"], active_key, False)
    d283_p77 = decode_groups(targets["12174_sister"]["witnesses"]["665_3_p77"]["groups"], active_key, False)
    assert "парусныхсу" in d283_p22 and "переправеипоручениясообщите" in d283_p22
    assert "распоряжениидвамоторнопарусныхсудна" in d283_p77
    print("PASS [witnesses]: 6 witnesses of no. 300, 3 of no. 283, 1 of no. 227 verified.")

    # 6. Verify Polish Bureau failed trial glosses (Series G & kwadrat1921) mathematically
    sg_checks = {
        "331": "ма", "036": "бе", "312": "лм", "140": "дф", "639": "ци",
        "160": "ек", "117": "гы", "154": "ег", "410": "оф", "223": "зн",
        "034": "бг", "314": "ло", "440": "пф", "411": "ох", "500": "сф",
        "031": "ба", "014": "ао", "281": "кл", "318": "лт", "461": "рл",
        "341": "мл", "151": "еа", "438": "пт",
    }
    for code3, expected in sg_checks.items():
        got = series_g_digraph(code3)
        assert got == expected, f"Series G check failed for {code3}: got {got}, expected {expected}"

    kw_checks = {
        "154309": "45 21",
        "129521": "18 41",
        "023828": "25 84",
        "371932": "49 61",
    }
    for g6, expected in kw_checks.items():
        got = kwadrat_reduce(g6)
        assert got == expected, f"kwadrat1921 check failed for {g6}: got {got}, expected {expected}"
    print("PASS [bureau_trials]: All 23 Series G pencil glosses and 4 kwadrat1921 trial reductions verified.")

    # 7. Print summary of recorded 10,000-trial shuffled-key controls
    val = data["statistical_validation_10000_shuffled_keys"]["results"]
    for label, row in val.items():
        assert row["z4"] > 6.0 and row["z3"] > 5.0
        print(f"PASS [control {label}]: z4={row['z4']:+.2f} (beat={row['beat4']}/10000), z3={row['z3']:+.2f} (beat={row['beat3']}/10000)")

    print("ALL VERIFICATION CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
