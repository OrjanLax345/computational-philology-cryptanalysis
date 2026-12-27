#!/usr/bin/env python3
"""Standalone read-only stdlib verifier for Cat #9085 (SWET 1921 wire 301, Order 045 / ind 046).

Runs both in-place (validating sibling key.tsv, order_045.tsv, cat9085_verified.json, and
byte-identical inline <details> blocks in ISSUE_DRAFT_cat9085.md) and standalone when copied
to %TEMP% with no sibling files. Performs zero file writes.

Usage:
    python -B verify_cat9085.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_ACTIVE_KEY_SHA256 = '00d038f49a56e4bb14a9beba0ebe918991a5f081b2fdd5e61bdf32077b4f5311'
COUNTERS = {"00025", "00050", "00075", "00100", "00125", "00150", "00175", "00200"}
ORDER_045 = [18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]

EMBEDDED_ACTIVE_KEY_TSV = 'pair\ttext\ttrain_N\tcat9085_count\n01\tи\t198\t23\n02\tны\t22\t3\n03\tр\t108\t12\n04\tся\t20\t1\n06\tте\t33\t3\n07\tл\t46\t3\n08\tни\t50\t7\n10\tме\t25\t2\n11\tу\t78\t8\n12\tс\t148\t11\n14\tт\t83\t6\n15\tз\t47\t7\n16\tра\t63\t8\n17\tла\t20\t3\n18\tиз\t7\t1\n19\tса\t9\t4\n20\tми\t42\t1\n21\tц\t40\t2\n22\tво\t46\t8\n23\tн\t89\t10\n24\tм\t69\t7\n25\tно\t77\t6\n27\tос\t6\t1\n28\tбо\t4\t2\n29\tти\t21\t2\n30\tет\t19\t3\n33\tпо\t71\t5\n34\tб\t12\t3\n35\tне\t37\t6\n36\tко\t49\t12\n37\tже\t17\t3\n38\tро\t36\t6\n39\tдо\t18\t3\n40\tе\t125\t14\n41\tша\t4\t2\n43\tбе\t8\t2\n44\tча\t10\t5\n45\tг\t39\t4\n46\tо\t50\t7\n47\tв\t85\t9\n48\tна\t32\t6\n49\tви\t15\t4\n50\tре\t46\t7\n55\tго\t36\t10\n56\tси\t21\t2\n57\tмо\t20\t1\n59\tть\t27\t3\n60\tло\t26\t5\n62\tму\t3\t2\n64\tле\t28\t6\n65\tта\t23\t2\n66\tот\t17\t1\n67\tан\t14\t1\n69\tк\t53\t3\n71\tбу\t6\t1\n72\tль\t50\t11\n73\tж\t17\t2\n74\tш\t40\t4\n77\tде\t41\t4\n78\tь\t30\t2\n80\tки\t30\t1\n82\tя\t93\t8\n83\tга\t9\t1\n84\t"\t51\t1\n85\tст\t50\t3\n87\tсе\t16\t5\n88\tбы\t12\t1\n90\t.\t60\t5\n91\tд\t78\t4\n92\tч\t22\t3\n93\tп\t94\t13\n94\tли\t21\t3\n96\tве\t20\t7\n97\tто\t36\t6\n98\tка\t13\t2\n99\tда\t13\t1\n'
EMBEDDED_ORDER_TSV = 'code\tindicator_family\tsource\twidth\torder\n045\t045/046\tP6334 (targets/swet1921/pool.tsv)\t26\t18 25 3 2 15 12 19 24 8 6 9 14 16 21 23 5 13 20 1 17 22 0 10 11 7 4\n'
EMBEDDED_DECIMAL_TXT = '15 19 27 37 65 78 80 83 85 92\n06 23 26 43 48 51 55 63 77 94\n07 18 21 34 42 57 66 74 91 98\n04 10 32 38 40 59 61 75 82 89\n02 22 29 36 44 52 62 73 86 93\n00 09 13 25 31 46 56 64 70 97\n05 14 24 30 41 53 58 72 84 95\n01 11 17 28 35 54 60 68 81 96\n16 33 39 45 50 76 79 87 90 99\n03 08 12 20 47 49 67 69 71 88'
EMBEDDED_RAW_LINES = json.loads('[{"page": "p57", "line": "L01", "groups": ["80426", "27364", "10797", "63483", "96416", "38679", "46101", "94141", "81431"]}, {"page": "p57", "line": "L02", "groups": ["11532", "45836", "68691", "16643", "56464", "79010", "82510", "44270", "52918"]}, {"page": "p57", "line": "L03", "groups": ["16527", "06236", "34473", "2372.", ".....", "41362", "21037", "59092", "54740", "92623"]}, {"page": "p57", "line": "L04", "groups": ["97603", "09121", "60813", "38732", "28417", "31406", "16039", "10340", "72102"]}, {"page": "p57", "line": "L05", "groups": ["46276", "51762", "21441", "96870", "22200", "19763", "00543", "50005", "30230"]}, {"page": "p57", "line": "L06", "groups": ["00050", "42733", "04243", "39482", "05129", "08731", "21071", "62449"]}, {"page": "p57", "line": "L07", "groups": ["67240", "74832", "34152", "24541", "50953", "40343", "99040", "36254"]}, {"page": "p57", "line": "L08", "groups": ["28552", "31736", "52074", "95476", "69706", "91063", "85341", "21986"]}, {"page": "p57", "line": "L09", "groups": ["41238", "95315", "00075", "05402", "06735", "32403", "31454", "03224"]}, {"page": "p58", "line": "L10", "groups": ["06882", "00910", "85647", "30367", "35067", "35853", "63267", "87370"]}, {"page": "p58", "line": "L11", "groups": ["05028", "30069", "67432", "29144", "36022", "45213", "86610", "77877", "6755?"]}, {"page": "p58", "line": "L12", "groups": ["09931", "56415", "31240", "77204", "00100", "41038", "28634", "89227", "24826"]}, {"page": "p58", "line": "L13", "groups": ["82121", "44511", "41231", "49429", "12244", "29900", "27529", "69898", "10566"]}, {"page": "p58", "line": "L14", "groups": ["32282", "44131", "02411", "55321", "45147", "15103", "50386", "85625", "56838"]}, {"page": "p58", "line": "L15", "groups": ["39395", "25187", "70044", "00125", "14184", "08142", "94014", "71180", "72441"]}, {"page": "p58", "line": "L16", "groups": ["91249", "10217", "76409", "09761", "15592", "41304", "10905", "99199"]}, {"page": "p58", "line": "L17", "groups": ["45930", "37959", "58442", "01304", "03775", "79438", "10381", "47303"]}, {"page": "p58", "line": "L18", "groups": ["92003", "15910", "33772", "07340", "00150", "86541", "70865", "11083"]}, {"page": "p58", "line": "L19", "groups": ["25652", "61997", "90443", "11534", "62995", "31?19", "07233"]}, {"page": "p58", "line": "L20", "groups": ["68998", "85736", "97800"]}]')
EMBEDDED_VERBATIM_CT = '# CAW-WBH, NDWP Division II, I.301.8.660/4, PDF pp. 57-58 (fols. VII. 476 - VIII. 477, blue pencil 3264)\n# Header (p. 57): nr 406 berlin 28 - tschitscherin moskau - funkspruch nr 301 vom 27 april 1921 swet.\n# p57\nL01: 80426 27364 10797 63483 96416 38679 46101 94141 81431\nL02: 11532 45836 68691 16643 56464 79010 82510 44270 52918\nL03: 16527 06236 34473 2372. ..... 41362 21037 59092 54740 92623\nL04: 97603 09121 60813 38732 28417 31406 16039 10340 72102\nL05: 46276 51762 21441 96870 22200 19763 00543 50005 30230\nL06: 00050 42733 04243 39482 05129 08731 21071 62449\nL07: 67240 74832 34152 24541 50953 40343 99040 36254\nL08: 28552 31736 52074 95476 69706 91063 85341 21986\nL09: 41238 95315 00075 05402 06735 32403 31454 03224\n# p58\nL10: 06882 00910 85647 30367 35067 35853 63267 87370\nL11: 05028 30069 67432 29144 36022 45213 86610 77877 6755?\nL12: 09931 56415 31240 77204 00100 41038 28634 89227 24826\nL13: 82121 44511 41231 49429 12244 29900 27529 69898 10566\nL14: 32282 44131 02411 55321 45147 15103 50386 85625 56838\nL15: 39395 25187 70044 00125 14184 08142 94014 71180 72441\nL16: 91249 10217 76409 09761 15592 41304 10905 99199\nL17: 45930 37959 58442 01304 03775 79438 10381 47303\nL18: 92003 15910 33772 07340 00150 86541 70865 11083\nL19: 25652 61997 90443 11534 62995 31?19 07233\nL20: 68998 85736 97800\n# Signature (p. 58): - kopp ar -\n'
EMBEDDED_RAW_DECODE = 'кароднмртринульнуль.ветомотношенииминоделполучилоизриг?толькоголословноеуве?ниечторижскоепра?всегдабылонеитральр?впо"тспоре.ввилево?комвопросепольпранес?лаетникакогоболеесерь?знагошагадоокончатель?горазрешенияверсиле??говопросанежелаянача?емпротивоковенскои?кциивозстановитьп?тивсебялигунации?преждевсегоанглии.?днакопслеокончатель?горазрешенияверсиле?коговопросапольпрабу?тиметьсвободныеру??дляокончательного?зрешениявилеосского?просаемуприьтсяп?ибетанутьксамостово?льнымимужественнымша?мневзираянатобудет?етоодобреновлондоне?женевеилириме.наети?точкезрениястоичабельведеривитос.раеласкии'
EMBEDDED_FROZEN_TRAIN_N = json.loads('{"00": 1, "01": 198, "02": 22, "03": 108, "04": 20, "05": 11, "06": 33, "07": 46, "08": 50, "09": 43, "10": 25, "11": 78, "12": 148, "13": 10, "14": 83, "15": 47, "16": 63, "17": 20, "18": 7, "19": 9, "20": 42, "21": 40, "22": 46, "23": 89, "24": 69, "25": 77, "26": 20, "27": 6, "28": 4, "29": 21, "30": 19, "31": 28, "32": 16, "33": 71, "34": 12, "35": 37, "36": 49, "37": 17, "38": 36, "39": 18, "40": 125, "41": 4, "42": 3, "43": 8, "44": 10, "45": 39, "46": 50, "47": 85, "48": 32, "49": 15, "50": 46, "51": 58, "52": 8, "53": 15, "54": 20, "55": 36, "56": 21, "57": 20, "58": 24, "59": 27, "60": 26, "61": 1, "62": 3, "63": 19, "64": 28, "65": 23, "66": 17, "67": 14, "68": 5, "69": 53, "70": 13, "71": 6, "72": 50, "73": 17, "74": 40, "75": 2, "76": 32, "77": 41, "78": 30, "79": 4, "80": 30, "81": 10, "82": 93, "83": 9, "84": 51, "85": 50, "86": 32, "87": 16, "88": 12, "89": 8, "90": 60, "91": 78, "92": 22, "93": 94, "94": 21, "95": 9, "96": 20, "97": 36, "98": 13, "99": 13}')


def load_active_key() -> tuple[dict[str, str], dict[str, int]]:
    kp = ROOT / "key.tsv"
    if kp.is_file():
        raw = kp.read_bytes().replace(b"\r", b"")
        src = "sibling key.tsv"
    else:
        raw = EMBEDDED_ACTIVE_KEY_TSV.encode("utf-8")
        src = "embedded key.tsv"
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == EXPECTED_ACTIVE_KEY_SHA256, f"key.tsv SHA-256 mismatch: {sha}"
    rows = list(csv.DictReader(raw.decode("utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))
    assert len(rows) == 76, f"Expected 76 active key entries, got {len(rows)}"
    key = {r["pair"]: r["text"] for r in rows}
    cnt = {r["pair"]: int(r["cat9085_count"]) for r in rows}
    assert all(v >= 1 for v in cnt.values()), "Found 0-occurrence entry in key.tsv"
    print(f"[OK] {src} verified (76 active entries, 0 unused, SHA-256 {sha[:16]}...)")
    return key, cnt


def unpack(raw_groups: list[str]) -> tuple[str, tuple[str, str, str, str]]:
    assert len(raw_groups) == 165 and raw_groups[0] == "80426"
    assert raw_groups[22] == "....." and raw_groups[82] == "35067"
    body: list[str] = []
    for idx in range(1, len(raw_groups)):
        tok = raw_groups[idx]
        if tok in COUNTERS or idx == 82:
            continue
        if idx == 22:
            body.extend(["?????"] * 5)
            continue
        body.append(tok.replace(".", "?"))
    assert len(body) == 162, f"Expected 162 body groups, got {len(body)}"
    digit = {x: str(i) for i, row in enumerate(EMBEDDED_DECIMAL_TXT.splitlines()) for x in row.split()}
    early = "".join(body[i][2] for i in range(10))
    late = body[-3] + body[-2]
    def dec_ind(s: str) -> str:
        return digit[s[:2]] + digit[s[2:4]] + s[4]
    inds = (dec_ind(early[:5]), dec_ind(early[5:]), dec_ind(late[:5]), dec_ind(late[5:]))
    assert inds == ("046", "788", "788", "046"), f"Indicator mismatch: {inds}"
    seq = "".join(
        ch if ch.isdigit() else "?"
        for i, f in enumerate(body) if i not in (len(body) - 3, len(body) - 2)
        for d, ch in enumerate(f, 1) if i >= 10 or d != 3
    )
    assert seq[-2:] == "00", "Expected fill=2 trailing 00"
    seq = seq[:-2]
    assert len(seq) == 788
    return seq, inds


def invert(seq: str, order: list[int]) -> str:
    w = len(order)
    sz = len(seq)
    row = ["?"] * sz
    pos = 0
    for col in order:
        n = (sz - 1 - col) // w + 1
        for k in range(n):
            row[col + k * w] = seq[pos + k]
        pos += n
    row_s = "".join(row)
    reenc = "".join(row_s[idx] for col in order for idx in range(col, sz, w))
    assert reenc == seq, "Forward re-encryption parity failed"
    return row_s


def stdlib_dinome_ll(row_s: str, logp: list[float]) -> float:
    tot = 0.0
    cnt = 0
    for i in range(0, len(row_s), 2):
        p = row_s[i : i + 2]
        if p.isdigit():
            tot += logp[int(p)]
            cnt += 1
    return tot / cnt


def run_stdlib_mc(seq: str, order: list[int], n_draws: int = 5000, seed: int = 9085045) -> None:
    counts = [EMBEDDED_FROZEN_TRAIN_N[f"{i:02d}"] + 1 for i in range(100)]
    total = float(sum(counts))
    # Pair log-likelihood vs independent-digit null (exact frozen train_N baseline)
    dig = [0.0] * 10
    for i, c in enumerate(counts):
        dig[i // 10] += c
        dig[i % 10] += c
    dig = [d / (2.0 * total) for d in dig]
    logp = [math.log((counts[i] / total) / (dig[i // 10] * dig[i % 10])) for i in range(100)]

    real_sc = stdlib_dinome_ll(invert(seq, order), logp)

    # Ctrl 1a: random width-26 permutations
    rng = random.Random(seed)
    s1a: list[float] = []
    for _ in range(n_draws):
        o = list(range(26))
        rng.shuffle(o)
        s1a.append(stdlib_dinome_ll(invert(seq, o), logp))
    m1a = sum(s1a) / n_draws
    sd1a = math.sqrt(sum((x - m1a) ** 2 for x in s1a) / n_draws)
    z1a = (real_sc - m1a) / sd1a
    ge1a = sum(1 for x in s1a if x >= real_sc - 1e-12)

    # Ctrl 1b: shuffled ciphertext preserving fixed '?' mask
    rng2 = random.Random(seed + 1)
    kpos = [i for i, ch in enumerate(seq) if ch.isdigit()]
    kdig = [seq[i] for i in kpos]
    s1b: list[float] = []
    for _ in range(n_draws):
        sh = list(kdig)
        rng2.shuffle(sh)
        arr = list(seq)
        for p_i, ch in zip(kpos, sh):
            arr[p_i] = ch
        s1b.append(stdlib_dinome_ll(invert("".join(arr), order), logp))
    m1b = sum(s1b) / n_draws
    sd1b = math.sqrt(sum((x - m1b) ** 2 for x in s1b) / n_draws)
    z1b = (real_sc - m1b) / sd1b
    ge1b = sum(1 for x in s1b if x >= real_sc - 1e-12)

    assert ge1a == 0 and z1a > 10.0, f"Ctrl 1a failed: z={z1a}, ge={ge1a}"
    assert ge1b == 0 and z1b > 10.0, f"Ctrl 1b failed: z={z1b}, ge={ge1b}"
    print(f"[OK] Live stdlib dinome-LL MC (N={n_draws}): real={real_sc:+.4f} | Ctrl 1a z={z1a:+.2f} ({ge1a}/{n_draws}) | Ctrl 1b z={z1b:+.2f} ({ge1b}/{n_draws})")


def main() -> int:
    key, key_cnt = load_active_key()
    assert len(ORDER_045) == 26 and sorted(ORDER_045) == list(range(26))

    op = ROOT / "order_045.tsv"
    if op.is_file():
        orows = list(csv.DictReader(op.read_text(encoding="utf-8").splitlines(), delimiter="\t"))
        assert len(orows) == 1 and orows[0]["code"] == "045" and int(orows[0]["width"]) == 26
        assert [int(x) for x in orows[0]["order"].split()] == ORDER_045
        print("[OK] Sibling order_045.tsv verified.")

    raw_groups = [g for ln in EMBEDDED_RAW_LINES for g in ln["groups"]]
    seq, inds = unpack(raw_groups)
    row_s = invert(seq, ORDER_045)
    pairs = [row_s[i : i + 2] for i in range(0, len(row_s), 2)]
    dec = "".join(key[p] if p.isdigit() else "?" for p in pairs)
    assert dec == EMBEDDED_RAW_DECODE, "Raw decode parity mismatch"

    obs_cnt = Counter(p for p in pairs if p.isdigit())
    assert dict(obs_cnt) == key_cnt, "Dinome count mismatch vs key.tsv"
    ge2 = sum(1 for v in obs_cnt.values() if v >= 2)
    eq1 = sum(1 for v in obs_cnt.values() if v == 1)
    assert len(obs_cnt) == 76 and ge2 == 63 and eq1 == 13
    print(f"[OK] Cat #9085 indicators {inds[0]}/{inds[1]} . {inds[2]}/{inds[3]}, len=788, 100% forward re-encryption parity.")
    print(f"[OK] Dinome attestation: 76 active = 63 (>=2x) + 13 (1x), 0 unused in key.tsv (366/394 known pairs).")

    jp = ROOT / "cat9085_verified.json"
    if jp.is_file():
        ext = json.loads(jp.read_text(encoding="utf-8"))
        assert ext["raw_decode_bare_ink"] == dec
        assert ext["cipher_system"]["order"] == ORDER_045
        assert ext["dinome_attestation"]["counts"] == dict(sorted(obs_cnt.items()))
        print("[OK] Sibling cat9085_verified.json parity verified.")

    ip = ROOT / "ISSUE_DRAFT_cat9085.md"
    if ip.is_file():
        itxt = ip.read_text(encoding="utf-8")
        assert EMBEDDED_ORDER_TSV.rstrip() in itxt, "Inline order_045.tsv mismatch in ISSUE_DRAFT"
        assert EMBEDDED_ACTIVE_KEY_TSV.rstrip() in itxt, "Inline key.tsv mismatch in ISSUE_DRAFT"
        assert EMBEDDED_VERBATIM_CT.rstrip() in itxt, "Inline verbatim ciphertext mismatch in ISSUE_DRAFT"
        assert dec in itxt, "Inline raw decode mismatch in ISSUE_DRAFT"
        print("[OK] Sibling ISSUE_DRAFT_cat9085.md byte-identical inline <details> blocks verified.")

    run_stdlib_mc(seq, ORDER_045, n_draws=5000, seed=9085045)
    print(f"Raw bare-ink decode: {dec}")
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
