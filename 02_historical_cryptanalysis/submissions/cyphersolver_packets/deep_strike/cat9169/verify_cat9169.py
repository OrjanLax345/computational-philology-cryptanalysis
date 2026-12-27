#!/usr/bin/env python3
"""Standalone, 100% stdlib, strictly read-only verifier for Catalogue #9169.

Target:  Viktor Kopp (Berlin) -> Georgy Chicherin (Moscow), SWET radiogram 685,
         relay 248, count 167 (21 July 1921; intercepted 23 July 1921 20:00).
Source:  CAW-WBH I.301.8.660 part 1, PDF p. 120 (pencil f. 119, L. 681;
         source PDF SHA-256: 87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20).
Cipher:  Frozen upstream SWET 1921 Russian dinome table (targets/swet1921/key.tsv,
         decimal.txt) + exact frozen pool.tsv Order 005 with a single clerical
         column move (plain col 0 moved readout block 9 -> 19, 1-based 10 -> 20).

Properties:
  - Pure Python standard library only; zero filesystem writes; zero network calls.
  - Exits 0 via `python -B` both in-place (with automatic sibling parity checks on
    key.tsv, order_005b.tsv, cat9169_verified.json, and inline TSV blocks in
    ISSUE_DRAFT_cat9169.md) and when copied standalone to any temp folder.
  - Recomputes live N=5,000 random width-30 permutation null controls using the
    embedded frozen targets/swet1921 pair+contact matrix across scan-verified,
    all-3-contested-masked, and pre-audit variants, plus unmodified pool Order 005.
"""

from __future__ import annotations

import base64
import collections
import csv
import hashlib
import json
import math
import pathlib
import random
import re
import sys
import zlib

EXPECTED_KEY_SHA256 = "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"

ORD005_POOL: list[int] = [11, 12, 7, 1, 15, 24, 2, 6, 23, 0, 10, 16, 25, 28, 8, 5, 13, 27, 9, 22, 3, 19, 21, 17, 14, 26, 29, 4, 18, 20]
ORD005B: list[int] = [11, 12, 7, 1, 15, 24, 2, 6, 23, 10, 16, 25, 28, 8, 5, 13, 27, 9, 22, 0, 3, 19, 21, 17, 14, 26, 29, 4, 18, 20]

EMBEDDED_KEY_TSV: str = 'pair\ttext\ttrain_N\n00\t?\t1\n01\tи\t198\n02\tны\t22\n03\tр\t108\n04\tся\t20\n05\tвы\t11\n06\tте\t33\n07\tл\t46\n08\tни\t50\n09\tх\t43\n10\tме\t25\n11\tу\t78\n12\tс\t148\n13\tоб\t10\n14\tт\t83\n15\tз\t47\n16\tра\t63\n17\tла\t20\n18\tиз\t7\n19\tса\t9\n20\tми\t42\n21\tц\t40\n22\tво\t46\n23\tн\t89\n24\tм\t69\n25\tно\t77\n26\tза\t20\n27\tос\t6\n28\tбо\t4\n29\tти\t21\n30\tет\t19\n31\tсо\t28\n32\tин\t16\n33\tпо\t71\n34\tб\t12\n35\tне\t37\n36\tко\t49\n37\tже\t17\n38\tро\t36\n39\tдо\t18\n40\tе\t125\n41\tша\t4\n42\tия\t3\n43\tбе\t8\n44\tча\t10\n45\tг\t39\n46\tо\t50\n47\tв\t85\n48\tна\t32\n49\tви\t15\n50\tре\t46\n51\tа\t58\n52\tмы\t8\n53\tма\t15\n54\tф\t20\n55\tго\t36\n56\tси\t21\n57\tмо\t20\n58\tва\t24\n59\tть\t27\n60\tло\t26\n61\t?\t1\n62\tму\t3\n63\tче\t19\n64\tле\t28\n65\tта\t23\n66\tот\t17\n67\tан\t14\n68\tщ\t5\n69\tк\t53\n70\tпе\t13\n71\tбу\t6\n72\tль\t50\n73\tж\t17\n74\tш\t40\n75\tба\t2\n76\tю\t32\n77\tде\t41\n78\tь\t30\n79\tпи\t4\n80\tки\t30\n81\tще\t10\n82\tя\t93\n83\tга\t9\n84\t"\t51\n85\tст\t50\n86\tы\t32\n87\tсе\t16\n88\tбы\t12\n89\tхо\t8\n90\t.\t60\n91\tд\t78\n92\tч\t22\n93\tп\t94\n94\tли\t21\n95\tши\t9\n96\tве\t20\n97\tто\t36\n98\tка\t13\n99\tда\t13\n'
EMBEDDED_ORDER_005B_TSV: str = 'code\tsource\twidth\torder\n005b\tP9169\t30\t11 12 7 1 15 24 2 6 23 10 16 25 28 8 5 13 27 9 22 0 3 19 21 17 14 26 29 4 18 20\n'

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
    '40604 18174 33557 10286 33772 81543 60179 73121 51784 51524',
    '01020 78512 19102 22432 96754 19503 70641 04161 61382 37078 55588 27575 31226',
    '13837 46216 00025 10110 19118 20424 46002 98141 32991 00097 31547 45801 28155',
    '14820 33327 62738 82652 04804 24093 28969 13077 48346 41223 39729 43237 51859',
    '96406 44321 00050 15159 14463 74251 92240 04084 59160 65365 77671 20320 68130',
    '21817 27305 51803 71405 30128 33306 40926 82200 84386 92800 15232 34517 66388',
    '74124 26202 00075 65383 12446 16494 21532 37051 43541 17241 17334 93521 17926',
    '99289 02141 34890 52434 61454 53900 27085 02165 06923 42260 93069 60001 78244',
    '29409 24594 00100 71148 66140 11545 79772 47188 56453 13105 21243 24402 25028',
    '18322 10836 37430 26581 73308 96261 44233 01841 44534 91393 17024 39612 01181',
    '15161 24899 00125 78801 79316 31101 52179 31027 98043 82107 01129 26607 90829',
    '09105 97909 81314 87558 39539 30521 26868 85429 75800 32733 42939 78242 13300',
    '17320 19375 99443',
)

PRE_AUDIT_SUBS: dict[int, str] = {10: "01080", 36: "14826", 60: "30320"}
ALL_3_MASKED_SUBS: dict[int, str] = {10: "010?0", 36: "1482?", 60: "?0320"}

EXPECTED_PT_SV = 'отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленскомвопросеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласноплану"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостиявляетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует'
EXPECTED_PT_MSK = 'отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленском?просеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласнопла?у"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостияв?яетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует'
EXPECTED_PT_PRE = 'отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленскомнпросеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласноплагау"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостияваняетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует'

DIVISION_TEXT = 'отт~От «Михальского» нр один два ноль. Из бюль Польминодел от один восем~восемь и один девять июля ?=:\nФранцпосол в «Варшаве» «Панафие» от имени францпра потребовал у «Скирмунта» точно придерживаться в виленском вопросе указаний францпра. Польминодел холо~дало своему делегату в «Лиге наций» «Аскенази» неограниченные полномочия, поручая ему разрешить «виленский» вопрос согласно плану «Франции», ни в коем случае не допуская срыва переговоров. Мотивом этой уступчивости является факт балтийского союза зпт, укреплению которого «Франция» придает громадное значение, что должно было повлиять и на польскую политику. породолжение~Продолжение следует'

# Frozen targets/swet1921/key.tsv (train_N) + targets/swet1921/contacts.tsv, zlib+base64.
SWET_PAIR_CONTACT_B64 = (
    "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"
    "vtJW+f1Sr2ig1e9neIi1/PF//w+V2U9l"
)

COUNTERS = {"00025", "00050", "00075", "00100", "00125"}


def build_decimal_map() -> dict[str, str]:
    dmap: dict[str, str] = {}
    for digit, line in enumerate(DECIMAL_ROWS):
        for tok in line.split():
            dmap[tok] = str(digit)
    assert len(dmap) == 100
    return dmap


def load_key(here: pathlib.Path) -> tuple[dict[str, str], str]:
    key_path = here / "key.tsv"
    if key_path.is_file():
        raw = key_path.read_bytes().replace(b"\r", b"")
        source = "sibling key.tsv"
    else:
        raw = EMBEDDED_KEY_TSV.encode("utf-8")
        source = "embedded key.tsv"
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == EXPECTED_KEY_SHA256, f"key.tsv SHA-256 mismatch: {sha}"
    rows = csv.DictReader(raw.decode("utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
    key = {r["pair"]: r["text"] for r in rows}
    assert len(key) == 100
    return key, source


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


def unwrap_stream(groups: list[str]) -> tuple[list[str], str]:
    body = [g for g in groups[1:] if g not in COUNTERS]
    assert len(body) == 150
    stream = "".join(
        ch
        for i, field in enumerate(body)
        if i not in (len(body) - 3, len(body) - 2)
        for d, ch in enumerate(field, 1)
        if i >= 10 or d != 3
    )
    assert len(stream) == 730
    return body, stream


def decode_swet(stream: str, order: list[int], ru_key: dict[str, str]) -> tuple[list[str], str]:
    w = len(order)
    sz = len(stream)
    assert sz == 730 and w == 30 and sorted(order) == list(range(30))
    row = ["?"] * sz
    pos = 0
    for col in order:
        n = (sz - 1 - col) // w + 1
        for k in range(n):
            row[col + k * w] = stream[pos + k]
        pos += n
    row_s = "".join(row)
    # Forward re-encryption round-trip check
    reenc = "".join(row_s[idx] for col in order for idx in range(col, sz, w))
    assert reenc == stream, "Forward re-encryption round-trip parity failed"
    pairs = [row_s[i : i + 2] for i in range(0, sz, 2)]
    pt = "".join(ru_key[pr] if pr.isdigit() else "?" for pr in pairs)
    return pairs, pt


def score_stream(s_ints: list[int], order: list[int], pairs_mat: list[list[float]]) -> float:
    w = 30
    r = [-1] * 730
    pos = 0
    for col in order:
        n = (729 - col) // w + 1
        for k in range(n):
            r[col + k * w] = s_ints[pos + k]
        pos += n
    prev = 100
    s = 0.0
    for i in range(0, 730, 2):
        a, b = r[i], r[i + 1]
        cur = a * 10 + b if (a >= 0 and b >= 0) else 100
        s += pairs_mat[prev][cur]
        prev = cur
    return s / 365.0


def run_null_control(stream: str, pairs_mat: list[list[float]]) -> tuple[float, float, float, float, float, int, float, float]:
    s_ints = [int(c) if c.isdigit() else -1 for c in stream]
    real_005b = score_stream(s_ints, ORD005B, pairs_mat)
    real_005 = score_stream(s_ints, ORD005_POOL, pairs_mat)
    rng = random.Random(9169)
    o = list(range(30))
    nulls = []
    for _ in range(5000):
        rng.shuffle(o)
        nulls.append(score_stream(s_ints, o, pairs_mat))
    mn = sum(nulls) / len(nulls)
    sd = (sum((x - mn) ** 2 for x in nulls) / len(nulls)) ** 0.5
    mx = max(nulls)
    ge = sum(1 for x in nulls if x >= real_005b)
    return real_005b, mn, sd, mx, (real_005b - mn) / sd, ge, real_005, (real_005 - mn) / sd


def fold_ru(text: str) -> str:
    return re.sub(r"[^а-я?]", "", text.lower().replace("ё", "е").replace("й", "и").replace("э", "е"))


def verify_replay_word_count(division: str, literal: str) -> tuple[int, int, int]:
    items = []
    for line in division.splitlines():
        for tok in line.split():
            sp = re.split(r"([=~])", tok, maxsplit=1)
            if len(sp) == 1:
                assert "?" not in tok
                items.append((fold_ru(tok), tok, "literal"))
            else:
                old, mark, prop = sp
                core = prop.rstrip(".,»")
                shown = "[?:]" if core == ":" else ("[" + ("?" if mark == "~" else "") + core + "]" if core else "[…]")
                kind = "hole" if shown not in ("[.]", "[?:]") else "stop?"
                items.append((fold_ru(old), shown, kind))
    assert "".join(x[0] for x in items) == fold_ru(literal), "Division text does not fold identically to literal decode"
    total = sum(k in ("literal", "hole") for _, _, k in items)
    holes = sum(k == "hole" for _, _, k in items)
    return total - holes, total, holes


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    ru_key, key_src = load_key(here)
    dmap = build_decimal_map()
    pairs_mat = build_pairs_matrix()

    # 1. Exact single-column clerical shift check (pool 005 -> 005b)
    shifted = list(ORD005_POOL)
    col_moved = shifted.pop(9)
    shifted.insert(19, col_moved)
    assert col_moved == 0 and shifted == ORD005B

    # 2. Framing, counters, and early/late indicators
    groups_sv = [g for ln in SCAN_VERIFIED_LINES for g in ln.split()]
    assert len(groups_sv) == 156
    assert groups_sv[0] == "40604"
    counter_idxs = [i for i, g in enumerate(groups_sv) if g in COUNTERS]
    assert counter_idxs == [25, 51, 77, 103, 129]
    assert [groups_sv[i] for i in counter_idxs] == ["00025", "00050", "00075", "00100", "00125"]

    body_sv, stream_sv = unwrap_stream(groups_sv)
    early_raw = "".join(g[2] for g in body_sv[:10])
    assert early_raw == "1527511750"
    early_ord = dmap[early_raw[0:2]] + dmap[early_raw[2:4]] + early_raw[4]
    early_len = dmap[early_raw[5:7]] + dmap[early_raw[7:9]] + early_raw[9]
    assert early_ord == "005" and early_len == "730"

    late_len_raw, late_ord_raw, term_grp = body_sv[-3], body_sv[-2], body_sv[-1]
    assert (late_len_raw, late_ord_raw, term_grp) == ("17320", "19375", "99443")
    late_len = dmap[late_len_raw[0:2]] + dmap[late_len_raw[2:4]] + late_len_raw[4]
    late_ord = dmap[late_ord_raw[0:2]] + dmap[late_ord_raw[2:4]] + late_ord_raw[4]
    assert late_len == "730" and late_ord == "005"

    # 3. Decode & forward re-encrypt all 3 variants
    groups_msk = groups_sv[:]
    for idx, val in ALL_3_MASKED_SUBS.items():
        groups_msk[idx] = val
    groups_pre = groups_sv[:]
    for idx, val in PRE_AUDIT_SUBS.items():
        groups_pre[idx] = val

    _, stream_msk = unwrap_stream(groups_msk)
    _, stream_pre = unwrap_stream(groups_pre)

    pairs_sv, pt_sv = decode_swet(stream_sv, ORD005B, ru_key)
    _, pt_msk = decode_swet(stream_msk, ORD005B, ru_key)
    _, pt_pre = decode_swet(stream_pre, ORD005B, ru_key)
    assert pt_sv == EXPECTED_PT_SV
    assert pt_msk == EXPECTED_PT_MSK
    assert pt_pre == EXPECTED_PT_PRE

    # 4. Exact dinome attestation split
    pcnt = collections.Counter(pairs_sv)
    assert len(pairs_sv) == 365 and len(pcnt) == 83
    ge2 = sum(1 for c in pcnt.values() if c >= 2)
    eq1 = sum(1 for c in pcnt.values() if c == 1)
    assert (ge2, eq1) == (62, 21)

    # 5. Exact replay.py strict literal word count
    lit_w, tot_w, holes_w = verify_replay_word_count(DIVISION_TEXT, pt_sv)
    assert (lit_w, tot_w, holes_w) == (79, 83, 4)

    # 6. Exhaustive 870 single-column move uniqueness from pool 005
    s_sv_ints = [int(c) for c in stream_sv]
    best_move = (-1e9, -1, -1)
    for i in range(30):
        for j in range(30):
            if i == j:
                continue
            cand = list(ORD005_POOL)
            v = cand.pop(i)
            cand.insert(j, v)
            sc = score_stream(s_sv_ints, cand, pairs_mat)
            if sc > best_move[0]:
                best_move = (sc, i, j)
    assert best_move[1:] == (9, 19), f"Expected unique #1 move (9->19), got {best_move}"

    # 7. Live N=5,000 stdlib pair+contact Monte Carlo null controls
    ctrl_sv = run_null_control(stream_sv, pairs_mat)
    ctrl_msk = run_null_control(stream_msk, pairs_mat)
    ctrl_pre = run_null_control(stream_pre, pairs_mat)
    for label, res in (("scan_verified", ctrl_sv), ("all_3_masked", ctrl_msk), ("pre_audit", ctrl_pre)):
        assert res[5] == 0, f"Unexpected exceedances in {label}: {res[5]}"
        assert res[4] > 23.0, f"Unexpected z in {label}: {res[4]:.2f}"
        assert res[7] > 5.0, f"Unexpected pool 005 residual z in {label}: {res[7]:.2f}"

    # 8. Automatic sibling parity checks when run in-place
    order_path = here / "order_005b.tsv"
    if order_path.is_file():
        obytes = order_path.read_bytes()
        assert b"\r" not in obytes
        assert obytes.decode("utf-8") == EMBEDDED_ORDER_005B_TSV
        orows = list(csv.DictReader(obytes.decode("utf-8").splitlines(), delimiter="\t"))
        assert len(orows) == 1 and orows[0]["code"] == "005b" and orows[0]["source"] == "P9169"
        assert int(orows[0]["width"]) == 30 and [int(x) for x in orows[0]["order"].split()] == ORD005B

    json_path = here / "cat9169_verified.json"
    if json_path.is_file():
        meta = json.loads(json_path.read_text(encoding="utf-8"))
        assert meta["catalogue_id"] == 9169
        assert meta["cipher_system"]["order_005_pool"] == ORD005_POOL
        assert meta["cipher_system"]["order_005b"] == ORD005B
        assert meta["ciphertext_scan_verified_groups"] == groups_sv
        assert meta["raw_unedited_decodes"]["scan_verified"] == pt_sv
        assert meta["raw_unedited_decodes"]["all_3_contested_masked"] == pt_msk
        assert meta["raw_unedited_decodes"]["pre_audit_initial_draft"] == pt_pre
        assert meta["word_count_strict_replay_rule"]["literal_words"] == lit_w
        assert meta["word_count_strict_replay_rule"]["total_words"] == tot_w
        assert meta["dinome_attestation"]["attested_ge_2x"] == ge2
        assert meta["dinome_attestation"]["singletons_1x"] == eq1

    issue_path = here / "ISSUE_DRAFT_cat9169.md"
    if issue_path.is_file():
        itxt = issue_path.read_bytes()
        assert b"\r" not in itxt
        istr = itxt.decode("utf-8")
        assert ("```tsv\n" + EMBEDDED_ORDER_005B_TSV + "```") in istr, "Inline order_005b.tsv block mismatch"
        assert ("```tsv\n" + EMBEDDED_KEY_TSV + "```") in istr, "Inline key.tsv block mismatch"

    print(f"PASS: Catalogue #9169 (SWET 1921 Russian, Order 005b = pool 005 + col 0 move 9->19, w=30)")
    print(f"  Key table    : {key_src} verified (SHA-256 {EXPECTED_KEY_SHA256[:16]}...)")
    print(f"  Framing      : 156 raw groups (opener 40604, 150 body, 5 counters at [25, 51, 77, 103, 129])")
    print(f"  Indicators   : early=15275/11750 -> 005/730 | late=17320/19375 -> 730/005 (0 trailing fill)")
    print(f"  Shift proof  : plain col 0 moved block 9->19 (1-based 10->20); #1 / 870 single-column moves")
    print(f"  Attestation  : 365/365 pairs -> 83/100 active dinomes ({ge2} >=2x + {eq1} 1x, 17 unused); 30/30 cols (24-25x)")
    print(f"  Strict words : {lit_w}/{tot_w} literal ({lit_w/tot_w*100:.1f}%), {holes_w} holes (replay.py rule; qualifies read >=95%)")
    print(f"  Raw decode   : {pt_sv}")
    print(f"  Stdlib N=5,000 random w=30 null controls (frozen swet1921 pair+contact scorer):")
    print(f"    scan_verified: 005b={ctrl_sv[0]:+.4f} (Null={ctrl_sv[1]:+.4f}+/-{ctrl_sv[2]:.4f}, z={ctrl_sv[4]:+.2f}, ge={ctrl_sv[5]}/5000) | pool 005={ctrl_sv[6]:+.4f} (z={ctrl_sv[7]:+.2f})")
    print(f"    all_3_masked : 005b={ctrl_msk[0]:+.4f} (Null={ctrl_msk[1]:+.4f}+/-{ctrl_msk[2]:.4f}, z={ctrl_msk[4]:+.2f}, ge={ctrl_msk[5]}/5000) | pool 005={ctrl_msk[6]:+.4f} (z={ctrl_msk[7]:+.2f})")
    print(f"    pre_audit    : 005b={ctrl_pre[0]:+.4f} (Null={ctrl_pre[1]:+.4f}+/-{ctrl_pre[2]:.4f}, z={ctrl_pre[4]:+.2f}, ge={ctrl_pre[5]}/5000) | pool 005={ctrl_pre[6]:+.4f} (z={ctrl_pre[7]:+.2f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
