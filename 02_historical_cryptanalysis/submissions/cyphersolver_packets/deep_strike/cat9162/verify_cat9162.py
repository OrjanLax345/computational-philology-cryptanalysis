#!/usr/bin/env python3
"""Standalone read-only verifier for Catalogue #9162 (SWET 1921 Wire 616, Order 028).

Verifies:
1. Frozen targets/swet1921/key.tsv SHA-256 (7d0a1868...).
2. Exact 148-group bare-ink transcription (opener 40284, 5 counters including 0007 and 00110, 142 body groups, 690 digits, fill 0).
3. Early and late SWET decimal indicator decoding (028/638 and 690/076).
4. Deterministic decryption and 100% forward re-encryption parity under merged targets/brodowski1921no582 Order 028
   and comparison against pre-(5,2)-fix Order 028.
5. Dinome attestation hygiene (78/100 active = 64 >=2x + 14 1x; 0 open/invalid pairs).
6. Live domain-independent Monte Carlo null controls (N = 5,000 random width-29 perms & N = 5,000 shuffled CT body groups
   using frozen key.tsv train_N dinome log-likelihood; zero external files required).
7. Sibling file & inline ISSUE_DRAFT_cat9162.md byte-identical block parity when run in-place.

Usage:
    python -B verify_cat9162.py
"""

import csv
import hashlib
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_KEY_SHA256 = "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"
COUNTERS = {"00025", "00050", "0007", "00110", "00125"}

DECIMAL_TABLE = [
    "15 19 27 37 65 78 80 83 85 92",
    "06 23 26 43 48 51 55 63 77 94",
    "07 18 21 34 42 57 66 74 91 98",
    "04 10 32 38 40 59 61 75 82 89",
    "02 22 29 36 44 52 62 73 86 93",
    "00 09 13 25 31 46 56 64 70 97",
    "05 14 24 30 41 53 58 72 84 95",
    "01 11 17 28 35 54 60 68 81 96",
    "16 33 39 45 50 76 79 87 90 99",
    "03 08 12 20 47 49 67 69 71 88",
]
DEC_MAP = {tok: str(d) for d, row in enumerate(DECIMAL_TABLE) for tok in row.split()}

EMBEDDED_KEY_TSV = "pair\ttext\ttrain_N\n00\t?\t1\n01\tи\t198\n02\tны\t22\n03\tр\t108\n04\tся\t20\n05\tвы\t11\n06\tте\t33\n07\tл\t46\n08\tни\t50\n09\tх\t43\n10\tме\t25\n11\tу\t78\n12\tс\t148\n13\tоб\t10\n14\tт\t83\n15\tз\t47\n16\tра\t63\n17\tла\t20\n18\tиз\t7\n19\tса\t9\n20\tми\t42\n21\tц\t40\n22\tво\t46\n23\tн\t89\n24\tм\t69\n25\tно\t77\n26\tза\t20\n27\tос\t6\n28\tбо\t4\n29\tти\t21\n30\tет\t19\n31\tсо\t28\n32\tин\t16\n33\tпо\t71\n34\tб\t12\n35\tне\t37\n36\tко\t49\n37\tже\t17\n38\tро\t36\n39\tдо\t18\n40\tе\t125\n41\tша\t4\n42\tия\t3\n43\tбе\t8\n44\tча\t10\n45\tг\t39\n46\tо\t50\n47\tв\t85\n48\tна\t32\n49\tви\t15\n50\tре\t46\n51\tа\t58\n52\tмы\t8\n53\tма\t15\n54\tф\t20\n55\tго\t36\n56\tси\t21\n57\tмо\t20\n58\tва\t24\n59\tть\t27\n60\tло\t26\n61\t?\t1\n62\tму\t3\n63\tче\t19\n64\tле\t28\n65\tта\t23\n66\tот\t17\n67\tан\t14\n68\tщ\t5\n69\tк\t53\n70\tпе\t13\n71\tбу\t6\n72\tль\t50\n73\tж\t17\n74\tш\t40\n75\tба\t2\n76\tю\t32\n77\tде\t41\n78\tь\t30\n79\tпи\t4\n80\tки\t30\n81\tще\t10\n82\tя\t93\n83\tга\t9\n84\t\"\t51\n85\tст\t50\n86\tы\t32\n87\tсе\t16\n88\tбы\t12\n89\tхо\t8\n90\t.\t60\n91\tд\t78\n92\tч\t22\n93\tп\t94\n94\tли\t21\n95\tши\t9\n96\tве\t20\n97\tто\t36\n98\tка\t13\n99\tда\t13\n"
EMBEDDED_ORDER_TSV = "code\tsource\twidth\torder\n028\ttargets/brodowski1921no582\t29\t12 17 22 7 18 20 26 15 0 4 9 1 23 6 13 16 21 24 27 10 14 28 8 3 19 25 11 5 2\n"
EMBEDDED_CT_BLOCK = "# CAW-WBH, NDWP Division II, I.301.8.660 part 2, PDF pp. 134-135 (archival ff. 273-274)\n# Header (p. 134): Berlin nr 74 w 158 = Tschitscherin Moskau = Funkspruch nr 616 vom 7 Juli 1921 Swet\n# Archival notes: crossed-out false start at p. 134 R11C2 (888=/818=) excluded from live stream;\n#   truncated counter 0007 at p. 134 R14C1 stands for 00075; counter slip 00110 at p. 135 R01C3 stands for 00100;\n#   00027 at p. 134 R17C6 is a genuine cipher group (not a counter).\n40284 44116 81534 55144 83813 69807\n09104 81442 11317 26286 73875 12699\n34970 17037 55546 31857 91533 20439\n43074 54914 19420 35223 28493 00090\n40301 00025 05031 03843 31011 40093\n40950 18200 12948 48446 52326 18401\n20332 82595 40130 39605 56045 04595\n99945 83195 01641 49150 78285 83549\n94205 25099 22190 00050 05114 61022\n89157 83328 52662 12611 69716 51329\n50014 81804 41924 06529 09665\n42802 41873 82642 40688 61210 01401\n83209 11240 92814 94020 53106 37353\n0007 77010 20161 99419 87063 83649\n72960 32090 55220 48275 98317 41299\n03917 15528 19724 04904 51370 89088\n29705 85128 34103 39761 67202 00027\n02524 53332 00110 07251 33881\n26166 63108 53169 44985 41108\n22296 18813 60403 92197 88515\n14700 15242 42020 58165 64054\n24241 90899 21658 19704 51588\n21185 15711 61362 00125 00529\n20048 43701 68360 60997 29485\n58218 81579 84603 15342 71576\n40143 56552 58141 41103 24880\n65686 69512\n# Footer (p. 135): stop / Przyjeto przez sierrranta Wierzcholskiego\n"
EMBEDDED_SLIP_TSV = "dinome_idx\traw_pair\traw_txt\texpected_txt\texpected_pair\thamming\td1_source\td2_source\tword_context\tcategory\n36\t25\tно\tн\t23\t1\tp135R01C1(02524).4\tp134R07C2(82595).5\tу[но->н]шлихту\twireless_slip\n69\t06\tте\tта\t65\t2\tp134R03C2(17037).3\tp134R11C5(06529).2\tреихс[те->та]ге\tclerk_orthography_slip\n72\t83\tга\t\"\t84\t1\tp135R02C2(63108).5\tp134R08C2(83195).2\tреихстеге[га->\"]\twireless_slip\n81\t10\tме\tет\t30\t1\tp134R02C3(11317).2\tp134R04C6(00090).2\tратифициру[ме->ет]ся\twireless_slip_group_11317\n90\t07\tл\tто\t97\t1\tp134R12C4(40688).2\tp134R04C1(43074).4\tв[л->то]рои\twireless_slip\n95\t01\tи\tл\t07\t1\tp134R14C2(77010).5\tp134R02C3(11317).4\tдопо[и->л]нительного\twireless_slip_group_11317\n104\t96\tве\tра\t16\t1\tp135R08C2(81579).5\tp134R12C4(40688).3\tдогово[ве->ра]\twireless_slip\n110\t79\tпи\tх\t09\t1\tp134R02C3(11317).5\tp134R04C6(00090).4\tпленны[пи->х]\twireless_slip_group_11317\n114\t72\tль\tч\t92\t1\tp135R06C2(15711).3\tp134R06C5(52326).2\tвыда[ль->ч]у\twireless_slip\n131\t35\tне\tже\t37\t1\tp134R10C6(51329).3\tp135R09C3(58141).1\tпредполо[не->же]но\twireless_slip\n163\t13\tоб\tт\t14\t1\tp134R04C2(54914).4\tp135R03C3(60403).5\t[об->т]ысячи\twireless_slip\n190\t59\tть\tмо\t57\t1\tp135R04C4(58165).1\tp134R09C2(25099).4\tнеобходи[ть->мо]\twireless_slip\n220\t30\tет\tло\t60\t1\tp135R08C4(15342).3\tp134R12C6(01401).1\tус[ет->ло]вия\twireless_slip_group_15342\n234\t24\tм\tн\t23\t1\tp134R09C3(22190).2\tp135R08C4(15342).4\tтра[м->н]сбалта\twireless_slip_group_15342\n251\t22\tво\tс\t12\t1\tp134R10C3(52662).2\tp134R17C5(67202).5\tамни[во->с]тированных\twireless_slip\n258\t22\tво\tс\t12\t1\tp134R12C1(42802).5\tp134R16C2(15528).4\t[во->с]реди\twireless_slip\n284\t90\t.\tп\t93\t1\tp134R02C6(12699).4\tp134R05C4(03843).1\t[.->п]реступники\twireless_slip\n299\t31\tсо\tже\t37\t1\tp134R05C4(03843).2\tp135R05C5(51588).2\tтак[со->же]\twireless_slip_group_51588\n305\t45\tг\tз\t15\t1\tp134R11C3(81804).5\tp135R10C2(69512).3\tво[г->з]можность\twireless_slip\n306\t55\tго\tмо\t57\t1\tp135R04C5(64054).4\tp134R09C5(05114).2\tвоз[го->мо]жность\twireless_slip\n314\t52\tмы\tво\t22\t1\tp135R05C5(51588).3\tp134R06C3(12948).2\tсопро[мы->во]ждения\twireless_slip_group_51588\n330\t23\tн\tм\t24\t1\tp134R03C6(20439).1\tp134R12C2(41873).5\tнаши[н->м]\twireless_slip\n338\t60\tло\t.\t90\t1\tp134R10C4(12611).3\tp135R01C1(02524).1\tминоносцем[ло->.]\twireless_slip\n"

ORDER_028 = [12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 5, 2]
ORDER_028_PREFIX = [12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 2, 5]
RAW_9162 = json.loads("[\"40284\", \"44116\", \"81534\", \"55144\", \"83813\", \"69807\", \"09104\", \"81442\", \"11317\", \"26286\", \"73875\", \"12699\", \"34970\", \"17037\", \"55546\", \"31857\", \"91533\", \"20439\", \"43074\", \"54914\", \"19420\", \"35223\", \"28493\", \"00090\", \"40301\", \"00025\", \"05031\", \"03843\", \"31011\", \"40093\", \"40950\", \"18200\", \"12948\", \"48446\", \"52326\", \"18401\", \"20332\", \"82595\", \"40130\", \"39605\", \"56045\", \"04595\", \"99945\", \"83195\", \"01641\", \"49150\", \"78285\", \"83549\", \"94205\", \"25099\", \"22190\", \"00050\", \"05114\", \"61022\", \"89157\", \"83328\", \"52662\", \"12611\", \"69716\", \"51329\", \"50014\", \"81804\", \"41924\", \"06529\", \"09665\", \"42802\", \"41873\", \"82642\", \"40688\", \"61210\", \"01401\", \"83209\", \"11240\", \"92814\", \"94020\", \"53106\", \"37353\", \"0007\", \"77010\", \"20161\", \"99419\", \"87063\", \"83649\", \"72960\", \"32090\", \"55220\", \"48275\", \"98317\", \"41299\", \"03917\", \"15528\", \"19724\", \"04904\", \"51370\", \"89088\", \"29705\", \"85128\", \"34103\", \"39761\", \"67202\", \"00027\", \"02524\", \"53332\", \"00110\", \"07251\", \"33881\", \"26166\", \"63108\", \"53169\", \"44985\", \"41108\", \"22296\", \"18813\", \"60403\", \"92197\", \"88515\", \"14700\", \"15242\", \"42020\", \"58165\", \"64054\", \"24241\", \"90899\", \"21658\", \"19704\", \"51588\", \"21185\", \"15711\", \"61362\", \"00125\", \"00529\", \"20048\", \"43701\", \"68360\", \"60997\", \"29485\", \"58218\", \"81579\", \"84603\", \"15342\", \"71576\", \"40143\", \"56552\", \"58141\", \"41103\", \"24880\", \"65686\", \"69512\"]")
EXPECTED_DEC_028 = "для\"литвинова\"копия\"курскому\"зптцентроеваку\"уношлихту\"зпт\"наркомвнудел\".сегодняв\"реихстегегаратифицирумесяпараграфвлроидопоинительногодогововеопленныпи.выдальуамнистированныхпредполоненоначатьнемедленно.спискизаключающиеоколоодноиобысячичеловеку\"гермпра\"готовы.необходитьускоритьсоставлениенашихсписковивыяснитьусетвияпригодности\"трамсбалта\"дляперевозкиамнивотированныхворедикоторыхимеютсятяжелыеуголовные.реступники.выяснитетаксосрочновоггожностьсопромыждения\"трансбалта\"нашинминоносцемло\"копп\"."
EXPECTED_DEC_PREFIX = "доски\"литвинова\"копия\"курскому\"зптцентрокифку\"уношлихту\"зкатбнаркомвнудел\".сезшиняв\"реихстегегазтилеицирумесяпараграшглроидопоинительногодотьвосиопленныпи.выдальуа\"ныстированныхпредполобновачатьнемедленно.спислобоключающиеоколоо.ноуобысячичеловеку\"гетсямпра\"готовы.необходитьускоритьсоставлениевалихсписковивыяснитьобсмевияпригодности\"тоцсбалта\"дляперевозяасянивотированныхворедиюпрыхимеютсятяжелщее?головные.реступникирехяснитетаксосрочнововгоманостьсопромыждения\"леунсбалта\"нашинминонотцмимло\"копп\"."


def load_key():
    key_path = ROOT / "key.tsv"
    if key_path.is_file():
        raw = key_path.read_bytes().replace(b"\r", b"")
        source = "sibling key.tsv"
    else:
        raw = EMBEDDED_KEY_TSV.encode("utf-8")
        source = "embedded key.tsv"
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == EXPECTED_KEY_SHA256, f"key.tsv SHA-256 mismatch: {sha}"
    key = {}
    train_n = {}
    for r in csv.DictReader(raw.decode("utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
        key[r["pair"]] = r["text"]
        train_n[r["pair"]] = int(r["train_N"])
    assert len(key) == 100
    print(f"[OK] {source} SHA-256 verified ({EXPECTED_KEY_SHA256[:16]}...)")
    return key, train_n


def unwrap_body(body):
    n = len(body)
    return "".join(
        ch
        for i, field in enumerate(body)
        if i not in (n - 3, n - 2)
        for d, ch in enumerate(field, 1)
        if i >= 10 or d != 3
    )


def decode_indicator_5(s5):
    return DEC_MAP[s5[0:2]] + DEC_MAP[s5[2:4]] + s5[4]


def invert_transposition(seq, order, fill=0):
    w = len(order)
    sz = len(seq) - fill
    assert sz % 2 == 0 and sorted(order) == list(range(w))
    row = ["?"] * sz
    pos = 0
    for col in order:
        n = (sz - 1 - col) // w + 1
        for k in range(n):
            row[col + k * w] = seq[pos + k]
        pos += n
    row_s = "".join(row)
    reenc = "".join(row_s[idx] for col in order for idx in range(col, sz, w))
    assert reenc == seq[:sz], "Forward re-encryption parity failed"
    return row_s


def main() -> int:
    key, train_n = load_key()
    assert len(RAW_9162) == 148 and RAW_9162[0] == "40284"
    body = [g for g in RAW_9162[1:] if g not in COUNTERS]
    assert len(body) == 142

    early_ord = decode_indicator_5("".join(body[i][2] for i in range(0, 5)))
    early_len = decode_indicator_5("".join(body[i][2] for i in range(5, 10)))
    late_len = decode_indicator_5(body[-3])
    late_ord = decode_indicator_5(body[-2])
    assert (early_ord, early_len, late_len, late_ord) == ("028", "638", "690", "076")
    print(f"[OK] Indicators verified: early={early_ord}/{early_len}, late={late_len}/{late_ord} (fill=0, 690 digits)")

    seq = unwrap_body(body)
    assert len(seq) == 690

    row_028 = invert_transposition(seq, ORDER_028, 0)
    dec_028 = "".join(key[row_028[i : i + 2]] for i in range(0, 690, 2))
    assert dec_028 == EXPECTED_DEC_028, "Merged Order 028 decode mismatch"

    row_pre = invert_transposition(seq, ORDER_028_PREFIX, 0)
    dec_pre = "".join(key[row_pre[i : i + 2]] for i in range(0, 690, 2))
    assert dec_pre == EXPECTED_DEC_PREFIX, "Pre-(5,2)-fix Order 028 decode mismatch"
    print("[OK] Merged Order 028 and pre-(5,2)-fix Order 028 decodes & forward re-encryption verified.")

    pairs = [row_028[i : i + 2] for i in range(0, 690, 2)]
    cnt = Counter(pairs)
    ge2 = sum(1 for v in cnt.values() if v >= 2)
    eq1 = sum(1 for v in cnt.values() if v == 1)
    assert len(cnt) == 78 and ge2 == 64 and eq1 == 14 and cnt["00"] == 0 and cnt["61"] == 0
    print(f"[OK] Dinome attestation: {len(cnt)}/100 active = {ge2} (>=2x) + {eq1} (1x), {100 - len(cnt)} unused, 0 invalid (00/61)")

    tot_tn = sum(train_n.values()) + 100 * 0.5
    dlp = {p: math.log((train_n[p] + 0.5) / tot_tn) for p in train_n}

    def dll(rs):
        return sum(dlp[rs[i : i + 2]] for i in range(0, len(rs), 2)) / (len(rs) // 2)

    real_dll = dll(row_028)
    pre_dll = dll(row_pre)
    assert real_dll > pre_dll, "Merged Order 028 should strictly improve over pre-(5,2)-fix"
    print(f"[OK] Domain-independent train_N dinome LL: merged 028={real_dll:.5f} vs pre-(5,2)={pre_dll:.5f} (delta={real_dll - pre_dll:+.5f})")

    rng = random.Random(2026)
    n_trials = 5000
    s1a, s1b = [], []
    b1a = b1b = 0
    for _ in range(n_trials):
        p = list(range(29))
        rng.shuffle(p)
        sc = dll(invert_transposition(seq, p, 0))
        s1a.append(sc)
        if sc >= real_dll:
            b1a += 1
    for _ in range(n_trials):
        sh = list(body)
        mid = sh[10:-3]
        rng.shuffle(mid)
        sh[10:-3] = mid
        sc = dll(invert_transposition(unwrap_body(sh), ORDER_028, 0))
        s1b.append(sc)
        if sc >= real_dll:
            b1b += 1

    for lbl, arr, beats in (("Ctrl 1a (random perms)", s1a, b1a), ("Ctrl 1b (shuffled CT) ", s1b, b1b)):
        mu = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / len(arr))
        z = (real_dll - mu) / sd
        assert z > 10.0 and beats == 0, f"Null control failed: {lbl} z={z:.2f} beats={beats}"
        print(f"[OK] {lbl}: null={mu:.5f} +/- {sd:.5f}, z={z:+.2f}, beats={beats}/{n_trials}")

    ord_path = ROOT / "order_028.tsv"
    if ord_path.is_file():
        assert ord_path.read_text(encoding="utf-8") == EMBEDDED_ORDER_TSV
        print("[OK] Sibling order_028.tsv parity verified.")

    json_path = ROOT / "cat9162_verified.json"
    if json_path.is_file():
        j = json.loads(json_path.read_text(encoding="utf-8"))
        assert j["raw_groups"] == RAW_9162
        assert j["raw_decode_merged_028"] == EXPECTED_DEC_028
        assert j["raw_decode_pre_5_2_fix_028"] == EXPECTED_DEC_PREFIX
        print("[OK] Sibling cat9162_verified.json parity verified.")

    issue_path = ROOT / "ISSUE_DRAFT_cat9162.md"
    if issue_path.is_file():
        itxt = issue_path.read_text(encoding="utf-8")
        assert EMBEDDED_CT_BLOCK.rstrip() in itxt, "Inline ciphertext block mismatch in ISSUE_DRAFT_cat9162.md"
        assert EMBEDDED_ORDER_TSV.rstrip() in itxt, "Inline order_028.tsv block mismatch in ISSUE_DRAFT_cat9162.md"
        assert EMBEDDED_KEY_TSV.rstrip() in itxt, "Inline key.tsv block mismatch in ISSUE_DRAFT_cat9162.md"
        assert EMBEDDED_SLIP_TSV.rstrip() in itxt, "Inline slip TSV mismatch in ISSUE_DRAFT_cat9162.md"
        assert EXPECTED_DEC_028 in itxt and EXPECTED_DEC_PREFIX in itxt
        print("[OK] Sibling ISSUE_DRAFT_cat9162.md byte-identical inline blocks verified.")

    print(f"\nRaw bare-ink decode (merged Order 028):\n{dec_028}")
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
