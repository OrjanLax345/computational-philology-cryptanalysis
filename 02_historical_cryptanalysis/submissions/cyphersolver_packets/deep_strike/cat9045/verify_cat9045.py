#!/usr/bin/env python3
"""Standalone, 100% stdlib, strictly read-only verifier for Catalogue #9045.

Target:  Georgy Chicherin (Moscow; relaying Pyotr Voikov Nr 2562) -> Viktor Kopp (Berlin),
         SWET radiogram nr 338, ref. 4298 s (17 July 1921).
Source:  CAW-WBH I.301.8.660 part 3, PDF p. 55 upper (pencil f. 334;
         source PDF SHA-256: 95591b1be6758f736ebe1835c55e6c913affd4855083a6fc350f77f9152ed579).
Cipher:  Frozen upstream SWET 1921 Russian (targets/swet1921/key.tsv + decimal.txt +
         frozen 22-column Order 089 from targets/swet1921/pool.tsv [P6485~1]; zero DOF).

Properties:
  - Pure Python standard library only; zero filesystem writes; zero network calls.
  - Exits 0 via `python -B` both in-place (with automatic sibling parity checks on
    key.tsv and cat9045_verified.json) and when copied standalone to any temp folder.
  - Strictly separates bare-ink transcription, scan-verified transcription, masked
    dropped-group null controls (b2 = "?????"), and editorial b2 restoration ("04336").
"""

from __future__ import annotations

import base64
import collections
import csv
import json
import math
import pathlib
import random
import sys
import zlib

ORD089: list[int] = [4, 15, 1, 5, 7, 20, 21, 16, 17, 11, 9, 12, 2, 19, 3, 10, 14, 13, 8, 18, 0, 6]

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

SCAN_VERIFIED_LINES: tuple[str, ...] = (
    '68224 28104 50561 31381 91922 81131 68836 34200 37519 22918 01947',
    '46619 63137 64033 93984 81019 21184 00112 64254 11684 62048 06135 69618',
    '00463 00025 11396 76436 51526 58688 31843 25996 89681 06221 11306 85231 08043',
    '84295 30121 54629 11129 04290 99036 30014 57545 44323 93733 81114 07109 25410',
    '99946 00050 51238 41201 60500 90389 1945 07008 40900',
)

PRE_SCAN_FIX_SUBS: dict[int, str] = {26: "74436", 32: "062?1", 37: "80121", 45: "937?3"}
ALL_4_MASKED_SUBS: dict[int, str] = {26: "7?436", 32: "062?1", 37: "?0121", 45: "937?3"}

EXPECTED_PT_PRE = 'от"воибва"нмрдвапятьшестдва.сообщите?ложениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструмеботысуммуодин??лионмарок.слу?евыдачизакавеус?рьтеприемку?правку'
EXPECTED_PT_MSK = 'от"вои?ва"нмрдвапятьшестдва.сообщите?ложениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструме?тысуммуодин??лионмарок.слу?евыдачизакавеус?рьтеприемку?правку'
EXPECTED_PT_SV = 'от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинми?лионмарок.слу?евыдачизакавеус?рьтеприемку?правку'
EXPECTED_PT_ED = 'от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинмиллионмарок.случаевыдачизакавеускорьтеприемкуотправку'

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


def unwrap_stream(groups: list[str], b2_group: str = "?????", b_pos: int = 2) -> tuple[list[str], str]:
    body_raw = [g for g in groups[1:] if g not in ("00025", "00050")]
    bg = body_raw[:b_pos] + [b2_group] + body_raw[b_pos:]
    stream = "".join(
        ch
        for i, field in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
        for d, ch in enumerate(field, 1)
        if i >= 10 or d != 3
    )[:258]
    assert len(stream) == 258
    return bg, stream


def decode_swet(stream: str, order: list[int]) -> tuple[list[str], str]:
    w = len(order)
    row = ["?"] * 258
    pos = 0
    for col in order:
        n = (258 - 1 - col) // w + 1
        for k in range(n):
            row[col + k * w] = stream[pos + k]
        pos += n
    rs = "".join(row)
    pairs = [rs[i : i + 2] for i in range(0, 258, 2)]
    pt = "".join(SWET_RU_KEY.get(pr, "?") if pr.isdigit() else "?" for pr in pairs)
    return pairs, pt


def score_stream(stream: str, order: list[int], pairs_mat: list[list[float]]) -> float:
    s_ints = [int(c) if c.isdigit() else -1 for c in stream]
    w = len(order)
    r = [-1] * 258
    pos = 0
    for col in order:
        n = (258 - 1 - col) // w + 1
        for k in range(n):
            r[col + k * w] = s_ints[pos + k]
        pos += n
    prev = 100
    s = 0.0
    for i in range(0, 258, 2):
        a, b = r[i], r[i + 1]
        cur = a * 10 + b if (a >= 0 and b >= 0) else 100
        s += pairs_mat[prev][cur]
        prev = cur
    return s / 129.0


def run_null_control(stream: str, pairs_mat: list[list[float]]) -> tuple[float, float, float, float, int]:
    real_s = score_stream(stream, ORD089, pairs_mat)
    rng = random.Random(9045)
    nulls = [score_stream(stream, rng.sample(ORD089, 22), pairs_mat) for _ in range(5000)]
    mn = sum(nulls) / len(nulls)
    sd = (sum((x - mn) ** 2 for x in nulls) / len(nulls)) ** 0.5
    ge = sum(1 for x in nulls if x >= real_s)
    return real_s, mn, sd, (real_s - mn) / sd, ge


def main() -> int:
    dmap = build_decimal_map()
    pairs_mat = build_pairs_matrix()

    groups_sv = [g for line in SCAN_VERIFIED_LINES for g in line.split()]
    assert len(groups_sv) == 58
    assert groups_sv[0] == "68224"
    assert groups_sv[24] == "00025"
    assert groups_sv[50] == "00050"
    assert groups_sv[55] == "1945" and groups_sv[56] == "07008" and groups_sv[57] == "40900"

    late_ord_prefix = dmap["19"] + dmap["45"]
    late_len = dmap["07"] + dmap["00"] + "8"
    assert late_ord_prefix == "08" and late_len == "258"

    pos_scores = []
    for bp in range(24):
        _, st_bp = unwrap_stream(groups_sv, "?????", bp)
        pos_scores.append((score_stream(st_bp, ORD089, pairs_mat), bp))
    pos_scores.sort(reverse=True)
    assert pos_scores[0][1] == 2, f"Expected b02 #1, got b{pos_scores[0][1]}"

    bg_b2, stream_sv = unwrap_stream(groups_sv, "?????", 2)
    early_b2 = "".join(g[2] for g in bg_b2[:10])
    assert early_b2 == "15?3918259"
    valid_d3 = [
        d for d in "0123456789"
        if (dmap[early_b2[:2]] + dmap[d + early_b2[3]] + early_b2[4]) == "089"
    ]
    assert valid_d3 == ["3"], f"Expected unique d3=['3'], got {valid_d3}"
    assert dmap[early_b2[5:7]] + dmap[early_b2[7:9]] + early_b2[9] == "259"

    groups_pre = groups_sv[:]
    for k, v in PRE_SCAN_FIX_SUBS.items():
        groups_pre[k] = v
    groups_msk = groups_sv[:]
    for k, v in ALL_4_MASKED_SUBS.items():
        groups_msk[k] = v

    _, stream_pre = unwrap_stream(groups_pre, "?????", 2)
    _, stream_msk = unwrap_stream(groups_msk, "?????", 2)
    _, stream_ed = unwrap_stream(groups_sv, "04336", 2)

    _, pt_pre = decode_swet(stream_pre, ORD089)
    _, pt_msk = decode_swet(stream_msk, ORD089)
    pairs_sv, pt_sv = decode_swet(stream_sv, ORD089)
    _, pt_ed = decode_swet(stream_ed, ORD089)

    assert pt_pre == EXPECTED_PT_PRE
    assert pt_msk == EXPECTED_PT_MSK
    assert pt_sv == EXPECTED_PT_SV
    assert pt_ed == EXPECTED_PT_ED
    assert "миллион" in pt_ed and "случае" in pt_ed and "ускорьте" in pt_ed and "отправку" in pt_ed

    obs_pairs = [p for p in pairs_sv if p.isdigit()]
    pcnt = collections.Counter(obs_pairs)
    assert len(obs_pairs) == 125 and len(pcnt) == 57
    assert sum(1 for c in pcnt.values() if c >= 2) == 27
    assert sum(1 for c in pcnt.values() if c == 1) == 30

    ctrl_pre = run_null_control(stream_pre, pairs_mat)
    ctrl_msk = run_null_control(stream_msk, pairs_mat)
    ctrl_sv = run_null_control(stream_sv, pairs_mat)
    for name, res in (("pre_scan_fix", ctrl_pre), ("all_4_masked", ctrl_msk), ("scan_verified", ctrl_sv)):
        assert res[4] == 0, f"Unexpected exceedances in {name}: {res[4]}"
        assert res[3] > 9.0, f"Unexpected z in {name}: {res[3]:.2f}"

    here = pathlib.Path(__file__).resolve().parent
    tsv_path = here / "key.tsv"
    if tsv_path.is_file():
        with tsv_path.open("r", encoding="utf-8", newline="") as f:
            tsv_rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(tsv_rows) == 22
        assert [int(r["plain_col_0based"]) for r in tsv_rows] == ORD089
        obs_counts = [int(r["observed_digits_b2_masked"]) for r in tsv_rows]
        assert obs_counts[0] == 8 and all(c in (11, 12) for c in obs_counts[1:]) and sum(obs_counts) == 254

    json_path = here / "cat9045_verified.json"
    if json_path.is_file():
        meta = json.loads(json_path.read_text(encoding="utf-8"))
        assert meta["catalogue_id"] == 9045
        assert meta["cipher_system"]["order_089"] == ORD089
        assert meta["raw_unedited_decodes"]["pre_scan_fix_b2_masked"] == pt_pre
        assert meta["raw_unedited_decodes"]["all_4_contested_masked_b2_masked"] == pt_msk
        assert meta["raw_unedited_decodes"]["scan_verified_b2_masked"] == pt_sv
        assert meta["raw_unedited_decodes"]["editorial_b2_04336_restored"] == pt_ed
        assert meta["framing_and_dropped_group"]["editorial_reconstructed_b2_group"] == "04336"

    print("PASS: Catalogue #9045 (SWET 1921 Russian, frozen Order 089, w=22)")
    print("  Framing: 58 raw groups, 00025 at idx 24, 00050 at idx 50, late 1945 (08?) + 07008 (258)")
    print("  Dropped group: uniquely b02 (#1/24 on SWET scorer; early 15?39 -> 089 uniquely fixes d3=3)")
    print("  Active pairs (b2 masked): 125/129 observed -> 57 active dinomes (27 >=2x, 30 1x)")
    print(f"  Raw decode (scan-verified, b2=?????): {pt_sv}")
    print(f"  Editorial b2=04336 check (separate):  {pt_ed}")
    print("  Stdlib null controls (5,000 random w=22 perms, b2 strictly masked):")
    print(f"    pre_scan_fix:  Real={ctrl_pre[0]:+.4f}, Null={ctrl_pre[1]:+.4f}+/-{ctrl_pre[2]:.4f}, z={ctrl_pre[3]:+.2f}, ge={ctrl_pre[4]}/5000")
    print(f"    all_4_masked:  Real={ctrl_msk[0]:+.4f}, Null={ctrl_msk[1]:+.4f}+/-{ctrl_msk[2]:.4f}, z={ctrl_msk[3]:+.2f}, ge={ctrl_msk[4]}/5000")
    print(f"    scan_verified: Real={ctrl_sv[0]:+.4f}, Null={ctrl_sv[1]:+.4f}+/-{ctrl_sv[2]:.4f}, z={ctrl_sv[3]:+.2f}, ge={ctrl_sv[4]}/5000")
    return 0


if __name__ == "__main__":
    sys.exit(main())
