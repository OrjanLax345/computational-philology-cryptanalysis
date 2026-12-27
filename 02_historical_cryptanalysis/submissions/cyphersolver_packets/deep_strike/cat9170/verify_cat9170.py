#!/usr/bin/env python3
"""Standalone, 100% stdlib, strictly read-only verifier for:
  Catalogue #9170 — SWET Wire Nr. 544 (18 June 1921, Lutovinov / Stomonyakov Nr. 152-a ->
  Chicherin / Lezhava / Yakubovich), 2nd-witness fuller reading & date correction from
  CAW-WBH I.301.8.660/1 p. 40 upper (L. 313) collated with p. 93 (L 328), frozen 21-column
  Order 076 (0 DOF, first_break: false).

Prior-art credits:
  - Cat #9170 initial single-witness (p. 93 only) submission: @joaocpst-code (open PR #4531).
  - Adjacent continuation Wire 545 on I.301.8.660/1 p. 40 lower is NOT claimed in this packet
    (first_break: false); it was already read on main by dbourdeau (22 Dec 2026,
    research/hunt_2026-12-22/wbh_a/) and is covered by live open PR #4560 (@bdudout, including
    the 2nd witness on I.301.8.660/1 pp. 137-139), cited here strictly as corroborating
    date/continuation/signature context.

Properties:
  - Pure Python standard library only; strictly read-only (0 writes, 0 network calls).
  - Exits 0 via `python -B` both in-place (performing automatic sibling parity checks on
    key.tsv, cat9170_verified.json, and inline <details> blocks in ISSUE_DRAFT_cat9170.md)
    and when copied standalone to any temporary directory.
  - Verifies mechanical deduplication/alignment, exact 8-position witness diffs, forward
    re-encryption round-trips (reenc == stream), exact 81-dinome attestation (55 >=2x + 26 1x,
    0 unused), and N = 5,000 random-permutation null controls using frozen targets/swet1921
    pair+contact statistics.
"""

from __future__ import annotations

import base64
import collections
import csv
import json
import math
import pathlib
import random
import re
import sys
import zlib

ORD076: list[int] = [0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]

SWET_RU_KEY: dict[str, str] = {'00': '?', '01': 'и', '02': 'ны', '03': 'р', '04': 'ся', '05': 'вы', '06': 'те', '07': 'л', '08': 'ни', '09': 'х', '10': 'ме', '11': 'у', '12': 'с', '13': 'об', '14': 'т', '15': 'з', '16': 'ра', '17': 'ла', '18': 'из', '19': 'са', '20': 'ми', '21': 'ц', '22': 'во', '23': 'н', '24': 'м', '25': 'но', '26': 'за', '27': 'ос', '28': 'бо', '29': 'ти', '30': 'ет', '31': 'со', '32': 'ин', '33': 'по', '34': 'б', '35': 'не', '36': 'ко', '37': 'же', '38': 'ро', '39': 'до', '40': 'е', '41': 'ша', '42': 'ия', '43': 'бе', '44': 'ча', '45': 'г', '46': 'о', '47': 'в', '48': 'на', '49': 'ви', '50': 'ре', '51': 'а', '52': 'мы', '53': 'ма', '54': 'ф', '55': 'го', '56': 'си', '57': 'мо', '58': 'ва', '59': 'ть', '60': 'ло', '61': '?', '62': 'му', '63': 'че', '64': 'ле', '65': 'та', '66': 'от', '67': 'ан', '68': 'щ', '69': 'к', '70': 'пе', '71': 'бу', '72': 'ль', '73': 'ж', '74': 'ш', '75': 'ба', '76': 'ю', '77': 'де', '78': 'ь', '79': 'пи', '80': 'ки', '81': 'ще', '82': 'я', '83': 'га', '84': '"', '85': 'ст', '86': 'ы', '87': 'се', '88': 'бы', '89': 'хо', '90': '.', '91': 'д', '92': 'ч', '93': 'п', '94': 'ли', '95': 'ши', '96': 'ве', '97': 'то', '98': 'ка', '99': 'да'}

DECIMAL_ROWS: tuple[str, ...] = (
    '15 19 27 37 65 78 80 83 85 92',
    '06 23 26 43 48 51 55 63 77 94',
    '07 18 21 34 42 57 66 74 91 98',
    '04 10 32 38 40 59 61 75 82 89',
    '02 22 29 36 44 52 62 73 86 93',
    '00 09 13 25 31 46 56 64 70 97',
    '05 14 24 30 41 53 58 72 84 95',
    '01 11 17 28 35 54 60 68 81 96',
    '16 33 39 45 50 76 79 87 90 99',
    '03 08 12 20 47 49 67 69 71 88',
)

P93_VERBATIM_LINES: tuple[str, ...] = (
    '80462 62193 00527 13178 41176 21603 27051 16033 83078 99954 12607 99420',
    '84014 49914 24110 24609 21857 24994 94080 81253 28157 06818 41137 19058',
    '62758 00025 89137 92290 91354 57478 69898 93251 54594 6106 58083 50396',
    '10770 95239 64980 10109 72301 91529 32023 28529 19212 16681 57957 72458',
    '38614 95084 10309 00050 84932 55435 00177 87300 20408 12801 23815 00177',
    '83300 20408 12801 23815 10931 11910 60898 06577 28827 52524 45860 51977',
    '34507 60516 70998 64049 11643 38437 04214 40548 84416 37546 00075 01001',
    '05189 80094 72741 93112 99423 33062 33184 45854 91951 11107 21087 91149',
    '62921 76004 76315 32141 04879 05582 81175 89190 84372 14617 11422 00100',
    '06208 14153 09930 09854 45481 06808 92428 02348 05834 84127 74881 64490',
    '15741 10439 25316 19176 00000',
)

P40U_VERBATIM_LINES: tuple[str, ...] = (
    '80462 62193 00527 13178 41176 21603 27051 16033 83078 99954 12607',
    '99420 84014 49914 24110 24609 21857 24994 94080 81253 28157 06818 41137 19068 62758 00025 89137 92290',
    '91354 57476 69898 93251 54594 69106 58083 50396 10770 95239 64980',
    '10109 72301 91529 32023 18529 19212 16681 57957 72458 38614 95084 10309',
    '00050 84932 55435 00177 87300 20408 12801 23815 10931 00177 87300 20408',
    '12801 23815 10931 11910 60898 06577 28827 52524 45860 51977 34507',
    '60516 70998 64049 11643 38437 04214 40548 84416 37546 00075 01001',
    '05189 80094 72741 93112 99423 33062 33194 45854 91951 11107 21087 91149',
    '62821 76004 04249 76315 32141 04879 05582 81175 89190 84372 14617 11422',
    '00100 06208 14153 09930 09854 45481 06808 92428 02348 05834 84127 74881',
    '64490 15741 10439 25316 19176 0000',
)

EXPECTED_PT_9170_P93 = 'лежавы"копия"якубовичу"нашедвачетыремаяномердевятьнольдевятьишифдовкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепивокимыотказалимеховщикампоездк?"москву"указа?чтомехабудут?родаватьсязаграниц?инааукциона?ичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввгарамеховваикисамиотказалисьпоездки.продслед'
EXPECTED_PT_9170_P40 = 'лежавы"копия"якубовичу"нашедтьчетыремаяномердевятьнольдевятьишифровкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепискимыотказалимеховщикампоездке"москву"указавчтомехабудутчродаватьсязаграницеинааукционахичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввчерамеховщикисамиотказалисьпоездки.продслед'
EXPECTED_PT_9170_COL = 'лежавы"копия"якубовичу"нашедвачетыремаяномердевятьнольдевятьишифровкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепискимыотказалимеховщикампоездке"москву"указавчтомехабудутчродаватьсязаграницеинааукционахичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввчерамеховщикисамиотказалисьпоездки.продслед'

COUNTERS = frozenset({"00025", "00050", "00075", "00100", "00125"})

# Frozen targets/swet1921/key.tsv (train_N) + targets/swet1921/contacts.tsv, zlib+base64.
SWET_PAIR_CONTACT_B64 = (
    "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"
    "vtJW+f1Sr2ig1e9neIi1/PF//w+V2U9l"
)


def build_decimal_map() -> dict[str, str]:
    dmap: dict[str, str] = {}
    for digit, line in enumerate(DECIMAL_ROWS):
        for tok in line.split():
            dmap[tok] = str(digit)
    assert len(dmap) == 100
    return dmap


def decode_indicator(s5: str, dmap: dict[str, str]) -> str:
    assert len(s5) == 5 and s5.isdigit()
    return dmap[s5[:2]] + dmap[s5[2:4]] + s5[4]


def build_pairs_matrix() -> list[list[float]]:
    data = json.loads(zlib.decompress(base64.b64decode(SWET_PAIR_CONTACT_B64)).decode("utf-8"))
    counts = [n + 1 for n in data["train_N"]]
    total = sum(counts)
    row_s = [sum(counts[i * 10 : (i + 1) * 10]) for i in range(10)]
    col_s = [sum(counts[i * 10 + j] for i in range(10)) for j in range(10)]
    dig_p = [(row_s[d] + col_s[d]) / (2.0 * total) for d in range(10)]
    p = [c / total for c in counts]
    base = [math.log(p[i] / (dig_p[i // 10] * dig_p[i % 10])) for i in range(100)]
    bi = [[0] * 100 for _ in range(100)]
    for i, j, c in data["contacts"]:
        bi[i][j] = c
    row_bi = [sum(bi[i]) for i in range(100)]
    mat = [[0.0] * 101 for _ in range(101)]
    for i in range(100):
        mat[100][i] = base[i]
        denom = row_bi[i] + 28.0
        for j in range(100):
            mat[i][j] = base[j] + 0.66 * math.log((bi[i][j] + 28.0 * p[j]) / denom / p[j])
    return mat


def unwrap_stream(groups: list[str], size: int) -> tuple[list[str], str]:
    bg = [g for g in groups[1:] if g not in COUNTERS]
    stream = "".join(
        ch
        for i, field in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
        for d, ch in enumerate(field, 1)
        if i >= 10 or d != 3
    )
    assert len(stream) >= size
    return bg, stream[:size]


def decode_swet(stream: str, order: list[int]) -> tuple[list[str], str]:
    size = len(stream)
    w = len(order)
    row = ["?"] * size
    pos = 0
    for col in order:
        n = (size - 1 - col) // w + 1
        for k in range(n):
            row[col + k * w] = stream[pos + k]
        pos += n
    rs = "".join(row)
    pairs = [rs[i : i + 2] for i in range(0, size, 2)]
    pt = "".join(SWET_RU_KEY.get(pr, "?") if pr.isdigit() else "?" for pr in pairs)
    return pairs, pt


def encode_swet(pairs: list[str], order: list[int]) -> str:
    rs = "".join(pairs)
    size = len(rs)
    w = len(order)
    out: list[str] = []
    for col in order:
        n = (size - 1 - col) // w + 1
        for k in range(n):
            out.append(rs[col + k * w])
    return "".join(out)


def score_stream(stream: str, order: list[int], pmat: list[list[float]]) -> float:
    size = len(stream)
    w = len(order)
    s_ints = [int(c) if c.isdigit() else -1 for c in stream]
    r = [-1] * size
    pos = 0
    for col in order:
        n = (size - 1 - col) // w + 1
        r[col:size:w] = s_ints[pos : pos + n]
        pos += n
    prev = 100
    s = 0.0
    for i in range(0, size, 2):
        a, b = r[i], r[i + 1]
        cur = a * 10 + b if (a >= 0 and b >= 0) else 100
        s += pmat[prev][cur]
        prev = cur
    return s / (size // 2)


def run_null_control(stream: str, order: list[int], seed: int, pmat: list[list[float]], n_trials: int = 5000) -> tuple[float, float, float, float, int]:
    w = len(order)
    real_s = score_stream(stream, order, pmat)
    rng = random.Random(seed)
    nulls = [score_stream(stream, rng.sample(order, w), pmat) for _ in range(n_trials)]
    mn = sum(nulls) / n_trials
    sd = (sum((x - mn) ** 2 for x in nulls) / n_trials) ** 0.5
    ge = sum(1 for x in nulls if x >= real_s)
    return real_s, mn, sd, (real_s - mn) / sd, ge


def main() -> int:
    dmap = build_decimal_map()
    pmat = build_pairs_matrix()

    # 1. Verify #9170 (Wire 544) framing, mechanical dedup/alignment, and witness diffs
    p93_raw = [g for ln in P93_VERBATIM_LINES for g in ln.split()]
    p40_raw = [g for ln in P40U_VERBATIM_LINES for g in ln.split()]
    assert len(p93_raw) == 125 and p93_raw[0] == "80462"
    assert len(p40_raw) == 127 and p40_raw[0] == "80462"

    # p.93 mechanical alignment: 4-digit overstruck 6106 -> 6?106, drop 5-group repeat, insert ?????
    assert p93_raw[33] == "6106"
    assert p93_raw[54:59] == ["00177", "87300", "20408", "12801", "23815"]
    assert p93_raw[59:64] == ["00177", "83300", "20408", "12801", "23815"]
    p93_aligned = p93_raw[:33] + ["6?106"] + p93_raw[34:59] + p93_raw[64:]
    i76 = p93_aligned.index("76004")
    assert p93_aligned[i76 + 1] == "76315"
    p93_aligned = p93_aligned[: i76 + 1] + ["?????"] + p93_aligned[i76 + 1 :]
    assert len(p93_aligned) == 121

    # p.40 upper mechanical deduplication: drop 6-group verbatim repeat after 00050
    assert p40_raw[54:60] == ["00177", "87300", "20408", "12801", "23815", "10931"]
    assert p40_raw[60:66] == ["00177", "87300", "20408", "12801", "23815", "10931"]
    p40_dedup = p40_raw[:60] + p40_raw[66:]
    assert len(p40_dedup) == 121

    for seq in (p93_aligned, p40_dedup):
        assert [seq.index(c) for c in ("00025", "00050", "00075", "00100")] == [25, 51, 77, 103]

    diffs = [(i, a, b) for i, (a, b) in enumerate(zip(p40_dedup, p93_aligned)) if a != b]
    assert diffs == [
        (23, "19068", "19058"),
        (29, "57476", "57478"),
        (33, "69106", "6?106"),
        (43, "18529", "28529"),
        (85, "33194", "33184"),
        (91, "62821", "62921"),
        (93, "04249", "?????"),
        (120, "0000", "00000"),
    ]

    collated = p40_dedup[:]
    collated[85] = "33184"
    collated[120] = "00000"

    bg_9170, st_col = unwrap_stream(collated, 556)
    _, st_p40 = unwrap_stream(p40_dedup, 556)
    _, st_p93 = unwrap_stream(p93_aligned, 556)
    early_9170 = "".join(g[2] for g in bg_9170[:10])
    late_9170 = "".join(bg_9170[-3:-1])
    assert decode_indicator(early_9170[:5], dmap) == "076"
    assert decode_indicator(early_9170[5:], dmap) == "556"
    assert decode_indicator(late_9170[:5], dmap) == "556"
    assert decode_indicator(late_9170[5:], dmap) == "076"

    pr_p93, pt_p93 = decode_swet(st_p93, ORD076)
    pr_p40, pt_p40 = decode_swet(st_p40, ORD076)
    pr_col, pt_col = decode_swet(st_col, ORD076)
    assert pt_p93 == EXPECTED_PT_9170_P93
    assert pt_p40 == EXPECTED_PT_9170_P40
    assert pt_col == EXPECTED_PT_9170_COL

    # 2. Explicit forward re-encryption round-trip check (reenc == stream)
    for label, stream, pairs in (
        ("p93_aligned", st_p93, pr_p93),
        ("p40_single", st_p40, pr_p40),
        ("collated", st_col, pr_col),
    ):
        reenc = encode_swet(pairs, ORD076)
        assert reenc == stream, f"Forward re-encryption round-trip mismatch on {label}"

    # 3. Active dinome attestation check (81 active = 55 >=2x + 26 1x, 0 unused in key.tsv)
    c_p40 = collections.Counter(p for p in pr_p40 if p.isdigit())
    c_col = collections.Counter(p for p in pr_col if p.isdigit())
    assert set(c_p40) == set(c_col)
    assert len(c_col) == 81
    assert sum(c_col.values()) == 278 and sum(c_p40.values()) == 278
    assert sum(1 for v in c_col.values() if v >= 2) == 55
    assert sum(1 for v in c_col.values() if v == 1) == 26

    # 4. Run standalone N = 5,000 random-permutation null controls (Pair+Contact scorer)
    ctrl_results = {
        "9170_p93_aligned": run_null_control(st_p93, ORD076, 917093, pmat),
        "9170_p40_single":  run_null_control(st_p40, ORD076, 917040, pmat),
        "9170_collated":    run_null_control(st_col, ORD076, 917000, pmat),
    }
    for name, res in ctrl_results.items():
        assert res[4] == 0, f"Unexpected exceedances in {name}: {res[4]}"
        assert res[3] > 15.0, f"Unexpected low z in {name}: {res[3]:.2f}"

    # 5. In-place sibling file parity checks (skipped automatically if copied standalone to TEMP)
    here = pathlib.Path(__file__).resolve().parent
    tsv_path = here / "key.tsv"
    if tsv_path.is_file():
        tsv_raw = tsv_path.read_bytes()
        assert b"\r" not in tsv_raw, "CR byte in key.tsv"
        tsv_text = tsv_raw.decode("utf-8")
        with tsv_path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
        assert len(rows) == 81
        assert [r["pair"] for r in rows] == sorted(c_col.keys())
        for r in rows:
            pr = r["pair"]
            assert r["text"] == SWET_RU_KEY[pr]
            assert int(r["cat9170_p40"]) == c_p40[pr] and c_p40[pr] >= 1
            assert int(r["cat9170_collated"]) == c_col[pr] and c_col[pr] >= 1
            expected_tier = ">=2x" if c_col[pr] >= 2 else "1x"
            assert r["attestation_tier"] == expected_tier
        issue_path = here / "ISSUE_DRAFT_cat9170.md"
        if issue_path.is_file():
            issue_raw = issue_path.read_bytes()
            assert b"\r" not in issue_raw, "CR byte in ISSUE_DRAFT_cat9170.md"
            issue_txt = issue_raw.decode("utf-8")
            tsv_blocks = re.findall(r"```tsv\n(.*?)```", issue_txt, flags=re.DOTALL)
            assert len(tsv_blocks) == 2, f"Expected 2 fenced tsv blocks in ISSUE_DRAFT_cat9170.md, got {len(tsv_blocks)}"
            assert tsv_blocks[0].encode("utf-8") == tsv_raw, "Inline key.tsv in ISSUE_DRAFT_cat9170.md is not byte-identical!"
            ord_line = " ".join(str(x) for x in ORD076)
            assert ord_line in tsv_blocks[1], "Order 076 missing from inline order TSV block!"

    json_path = here / "cat9170_verified.json"
    if json_path.is_file():
        meta = json.loads(json_path.read_text(encoding="utf-8"))
        assert meta["prior_art_and_openness"]["cat9170_wire544"]["first_break"] is False
        assert meta["prior_art_and_openness"]["corroborating_adjacent_wire545_prior_art"]["first_break"] is False
        assert meta["prior_art_and_openness"]["corroborating_adjacent_wire545_prior_art"]["claimed_in_this_packet"] is False
        assert meta["wires"]["cat9170_wire544"]["cipher"]["order"] == ORD076
        assert meta["wires"]["cat9170_wire544"]["cipher"]["forward_reencryption_verified"] is True
        assert meta["wires"]["cat9170_wire544"]["raw_unedited_decodes"]["p93_aligned"] == pt_p93
        assert meta["wires"]["cat9170_wire544"]["raw_unedited_decodes"]["p40_single_dedup"] == pt_p40
        assert meta["wires"]["cat9170_wire544"]["raw_unedited_decodes"]["collated_p40_p93"] == pt_col
        assert meta["key_attestation"]["active_dinomes"] == 81
        assert meta["key_attestation"]["attested_ge_2x"] == 55
        assert meta["key_attestation"]["singletons_1x"] == 26
        assert meta["key_attestation"]["unused_in_key_tsv"] == 0

    print("PASS: Cat #9170 (SWET Wire Nr. 544, 18 June 1921, Order 076, w=21, first_break=false)")
    print("  #9170 framing: 121 aligned groups, counters [25, 51, 77, 103], indicators 076/556 & 556/076")
    print("  #9170 witness diffs (p.40 vs p.93): 8 diffs verified (p.40 fixes 4 slips + 69106 + dropped 04249; p.93 fixes 33184)")
    print("  Forward re-encryption round-trip (reenc == stream): PASS on all 3 variants (p93, p40, collated)")
    print(f"  #9170 collated raw decode: {pt_col}")
    print("  Active dinomes (Cat #9170): 81 (55 >=2x + 26 1x, 0 unused in key.tsv, 278 pairs)")
    print("  Standalone stdlib Pair+Contact null controls (N = 5,000 random column perms):")
    for name, res in ctrl_results.items():
        print(f"    {name:18s}: Real={res[0]:+.4f}, Null={res[1]:+.4f}+/-{res[2]:.4f}, z={res[3]:+.2f}, ge={res[4]}/5000")
    return 0


if __name__ == "__main__":
    sys.exit(main())
