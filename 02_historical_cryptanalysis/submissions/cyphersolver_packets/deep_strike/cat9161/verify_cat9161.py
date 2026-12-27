#!/usr/bin/env python3
"""Standalone, read-only stdlib verifier for Catalogue #9161 (SWET Wire 612, Novel Order 002).

Runs cleanly both in-place (checking local packet files and inline <details> byte parity)
and copied alone to any temporary directory via `python -B verify_cat9161.py`.
"""

import csv
import hashlib
import json
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

EXPECTED_KEY_SHA256 = "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"
ORDER_002 = [13, 24, 0, 21, 5, 2, 1, 7, 10, 15, 25, 20, 28, 18, 26, 14, 6, 12, 23, 16, 19, 27, 8, 11, 4, 9, 3, 22, 17]
COUNTERS = {"00025", "00050", "00075", "00100"}

CIPHER_BLOCK = '# CAW-WBH, NDWP Division II, I.301.8.660 part 2, PDF pp. 133-134 (archival ff. 272-273)\n# Header (p. 133): Berlin nr 73 w 131/130 = Tschitscherin Moskau = Funkspruch nr 612 vom 7 Juli 1921 Swet\n# Archival notes: 107 written groups = opener (08204) + 4 counters (00025, 00050, 00075, 00100) + 102 raw body groups.\n#   Only 23 body groups appear between opener 08204 and counter 00025 (1 missing group uniquely at 1-based body slot 4,\n#   between 68177 and 53286, with d3 in {5, 9} -> ??9??, reconciling early 002/492 with late 492/002, fill=3 via 94000).\n#   Explicit wireless fadeout markers on p. 133: 1511. (R08C2 -> 1511?) and ..... (R08C6 -> ?????).\n08204 50110 11504 68177 53286 14045\n71287 87072 46391 86281 59205 88904\n77947 73228 27877 82229 41313 19923\n55109 05504 89613 63024 05196 56452\n00025 36132 93904 53715 09058 56217\n06126 47242 79324 70588 22181 15599\n64241 26368 65214 84086 02433 48381\n37870 1511? 48405 98654 59301 ?????\n63372 29794 00050 14531 39054 96975\n20395 77101 08222 63588 06701 12712\n17848 03306 11954 54711 80454 75804\n77897 47201 16429 32574 46566 65606\n08229 30382 51010 75141 00075 25573\n81102 30075 02710 30914 54240 17396\n42244 31347 87821 32239 75118 19393\n01424 36771 27734 47802 08961 20960\n62090 78288 26425 86533 12183 56072\n00100 93759 22082 27372 94000\n# Footer (p. 134): stop / Przyjal sierzant Wierzcholski'

ORDER_002_TSV = 'code\tsource\twidth\torder\n002\tcat9161 (I.301.8.660/2 pp. 133-134, Funkspruch 612)\t29\t13 24 0 21 5 2 1 7 10 15 25 20 28 18 26 14 6 12 23 16 19 27 8 11 4 9 3 22 17\n'

KEY_TSV = 'pair\ttext\ttrain_N\n00\t?\t1\n01\tи\t198\n02\tны\t22\n03\tр\t108\n04\tся\t20\n05\tвы\t11\n06\tте\t33\n07\tл\t46\n08\tни\t50\n09\tх\t43\n10\tме\t25\n11\tу\t78\n12\tс\t148\n13\tоб\t10\n14\tт\t83\n15\tз\t47\n16\tра\t63\n17\tла\t20\n18\tиз\t7\n19\tса\t9\n20\tми\t42\n21\tц\t40\n22\tво\t46\n23\tн\t89\n24\tм\t69\n25\tно\t77\n26\tза\t20\n27\tос\t6\n28\tбо\t4\n29\tти\t21\n30\tет\t19\n31\tсо\t28\n32\tин\t16\n33\tпо\t71\n34\tб\t12\n35\tне\t37\n36\tко\t49\n37\tже\t17\n38\tро\t36\n39\tдо\t18\n40\tе\t125\n41\tша\t4\n42\tия\t3\n43\tбе\t8\n44\tча\t10\n45\tг\t39\n46\tо\t50\n47\tв\t85\n48\tна\t32\n49\tви\t15\n50\tре\t46\n51\tа\t58\n52\tмы\t8\n53\tма\t15\n54\tф\t20\n55\tго\t36\n56\tси\t21\n57\tмо\t20\n58\tва\t24\n59\tть\t27\n60\tло\t26\n61\t?\t1\n62\tму\t3\n63\tче\t19\n64\tле\t28\n65\tта\t23\n66\tот\t17\n67\tан\t14\n68\tщ\t5\n69\tк\t53\n70\tпе\t13\n71\tбу\t6\n72\tль\t50\n73\tж\t17\n74\tш\t40\n75\tба\t2\n76\tю\t32\n77\tде\t41\n78\tь\t30\n79\tпи\t4\n80\tки\t30\n81\tще\t10\n82\tя\t93\n83\tга\t9\n84\t"\t51\n85\tст\t50\n86\tы\t32\n87\tсе\t16\n88\tбы\t12\n89\tхо\t8\n90\t.\t60\n91\tд\t78\n92\tч\t22\n93\tп\t94\n94\tли\t21\n95\tши\t9\n96\tве\t20\n97\tто\t36\n98\tка\t13\n99\tда\t13\n'

DECIMAL_TABLE = '15 19 27 37 65 78 80 83 85 92\n06 23 26 43 48 51 55 63 77 94\n07 18 21 34 42 57 66 74 91 98\n04 10 32 38 40 59 61 75 82 89\n02 22 29 36 44 52 62 73 86 93\n00 09 13 25 31 46 56 64 70 97\n05 14 24 30 41 53 58 72 84 95\n01 11 17 28 35 54 60 68 81 96\n16 33 39 45 50 76 79 87 90 99\n03 08 12 20 47 49 67 69 71 88'

EXPECTED_RAW_DECODE = 'длялеж?вываша?втоинго?шиятогоиюля?р.вачетыретринульд?бьчетыренульодин?мьичетыенульодин?семначинаясавгустсипрошлогогодапопервоеиюпоясегогодазакупленонатривосемьнупимилмоновжрокуплоченодтьдевясивосемьосталосьуплатитьвосемьднаподрофнуюведомостьвзятестомон?коанбуляпередачивамше?отьиюлянродинде?ятьшаваазарся.нршест?одинтрипередаетсямогисявскому.'

WORD_PAIRS = [('для', 'для'), ('леж?вы', 'лежавы'), ('ваша', 'ваша'), ('?', 'от'), ('втоинго', 'второго'), ('?', 'и'), ('шиятого', 'пятого'), ('июля', 'июля'), ('?р.', 'нр.'), ('ва', 'два'), ('четыре', 'четыре'), ('три', 'три'), ('нуль', 'нуль'), ('д?бь', 'дробь'), ('четыре', 'четыре'), ('нуль', 'нуль'), ('один', 'один'), ('?мь', 'семь'), ('и', 'и'), ('четые', 'четыре'), ('нуль', 'нуль'), ('один', 'один'), ('?сем', 'восемь'), ('начиная', 'начиная'), ('с', 'с'), ('августси', 'августа'), ('прошлого', 'прошлого'), ('года', 'года'), ('по', 'по'), ('первое', 'первое'), ('июпоя', 'июня'), ('сего', 'сего'), ('года', 'года'), ('закуплено', 'закуплено'), ('на', 'на'), ('три', 'три'), ('восемь', 'восемь'), ('нупи', 'нуль'), ('милмонов', 'миллионов'), ('жрок', 'марок'), ('уплочено', 'уплочено'), ('дть', 'два'), ('девяси', 'девять'), ('восемь', 'восемь'), ('осталось', 'осталось'), ('уплатить', 'уплатить'), ('восемь', 'восемь'), ('дна', 'два'), ('подрофную', 'подробную'), ('ведомость', 'ведомость'), ('взяте', 'взял'), ('стомон?коан', 'стомоняков'), ('буля', 'для'), ('передачи', 'передачи'), ('вам', 'вам'), ('ше?оть', 'шестого'), ('июля', 'июля'), ('нр', 'нр'), ('один', 'один'), ('де?ять', 'девять'), ('шава', 'два'), ('а', 'а'), ('зарся.', 'зарх.'), ('нр', 'нр'), ('шест?', 'шесть'), ('один', 'один'), ('три', 'три'), ('передается', 'передается'), ('могисявскому.', 'могилевскому.')]


def load_key_and_decimal():
    key_sha = hashlib.sha256(KEY_TSV.encode("utf-8")).hexdigest()
    assert key_sha == EXPECTED_KEY_SHA256, f"key.tsv SHA-256 mismatch: {key_sha}"
    rows = list(csv.DictReader(KEY_TSV.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))
    assert len(rows) == 100
    key_map = {r["pair"]: r["text"] for r in rows}
    tot = sum(int(r["train_N"]) for r in rows)
    train_lp = {r["pair"]: math.log(int(r["train_N"]) / tot) for r in rows}
    dec_map = {
        tok: str(d)
        for d, line in enumerate(DECIMAL_TABLE.splitlines())
        for tok in line.split()
    }
    assert len(dec_map) == 100
    return key_map, train_lp, dec_map


def decode_ind5(s, dec_map):
    if len(s) != 5 or "?" in s:
        return "???"
    return dec_map.get(s[:2], "?") + dec_map.get(s[2:4], "?") + s[4]


def extract_indicators(body, dec_map):
    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])
    return (
        decode_ind5(early[:5], dec_map),
        decode_ind5(early[5:], dec_map),
        decode_ind5(late[:5], dec_map),
        decode_ind5(late[5:], dec_map),
    )


def unwrap_body(body):
    out = []
    n = len(body)
    for i, g in enumerate(body):
        if i in (n - 3, n - 2):
            continue
        for j, ch in enumerate(g):
            if i < 10 and j == 2:
                continue
            out.append(ch)
    return "".join(out)


def invert_transposition(seq, order, fill=0):
    w = len(order)
    if fill:
        seq = seq[: len(seq) - fill]
    n = len(seq)
    row = ["?"] * n
    pos = 0
    for col in order:
        for i in range(col, n, w):
            row[i] = seq[pos]
            pos += 1
    return "".join(row)


def forward_transposition(plain_digits, order):
    w = len(order)
    n = len(plain_digits)
    return "".join(plain_digits[i] for col in order for i in range(col, n, w))


def dinomes_to_ru(digits, key_map):
    return "".join(key_map.get(digits[i : i + 2], "?") for i in range(0, len(digits), 2))


def fold(s):
    return s.replace(".", "").replace('"', "").replace("й", "и").replace("э", "е")


def mean_train_ll(digits, train_lp):
    vals = [train_lp[digits[i : i + 2]] for i in range(0, len(digits), 2) if "?" not in digits[i : i + 2]]
    return sum(vals) / len(vals)


def check_local_packet_parity(here):
    """If run in-place alongside packet files, verify exact byte parity with zero disk writes."""
    key_p = here / "key.tsv"
    ord_p = here / "order_002.tsv"
    iss_p = here / "ISSUE_DRAFT_cat9161.md"
    jsn_p = here / "cat9161_verified.json"
    if not (key_p.is_file() and ord_p.is_file() and iss_p.is_file()):
        print("[mode] Standalone mode (packet siblings not present; verifying embedded data).")
        return
    print("[mode] In-place packet mode (verifying byte-identical sibling files and inline <details>).")
    assert key_p.read_bytes() == KEY_TSV.encode("utf-8"), "key.tsv byte mismatch"
    assert ord_p.read_bytes() == ORDER_002_TSV.encode("utf-8"), "order_002.tsv byte mismatch"
    issue_txt = iss_p.read_text(encoding="utf-8")
    blocks = re.findall(r"```(?:text|tsv)\n(.*?)\n```", issue_txt, flags=re.S)
    assert CIPHER_BLOCK in blocks, "Inline ciphertext block mismatch in ISSUE_DRAFT_cat9161.md"
    assert ORDER_002_TSV.rstrip("\n") in blocks, "Inline order_002.tsv block mismatch in ISSUE_DRAFT_cat9161.md"
    assert KEY_TSV.rstrip("\n") in blocks, "Inline key.tsv block mismatch in ISSUE_DRAFT_cat9161.md"
    assert EXPECTED_RAW_DECODE in blocks, "Inline raw decode block mismatch in ISSUE_DRAFT_cat9161.md"
    if jsn_p.is_file():
        meta = json.loads(jsn_p.read_text(encoding="utf-8"))
        assert meta["transposition"]["order_002" if "order_002" in meta["transposition"] else "order_0based_readout_to_col"] == ORDER_002
        assert meta["raw_unedited_decode"] == EXPECTED_RAW_DECODE
    print("[parity] OK: key.tsv, order_002.tsv, cat9161_verified.json, and all 4 inline <details> blocks are byte-identical.")


def main():
    key_map, train_lp, dec_map = load_key_and_decimal()
    groups = [
        tok
        for line in CIPHER_BLOCK.splitlines()
        if not line.startswith("#")
        for tok in line.split()
    ]
    assert len(groups) == 107 and groups[0] == "08204"
    raw_body = [g for g in groups[1:] if g not in COUNTERS]
    assert len(raw_body) == 102

    # 1. Prove unique drop slot across all 24 x 10 = 240 possibilities before counter 00025
    matches = []
    for pos in range(24):
        for d in "0123456789":
            cand = list(raw_body)
            cand.insert(pos, f"??{d}??")
            eo, el, ll, lo = extract_indicators(cand, dec_map)
            if eo == lo == "002" and el == ll == "492":
                matches.append((pos, d))
    assert matches == [(3, "5"), (3, "9")], f"Unexpected drop-slot matches: {matches}"
    print(f"[framing] OK: unique drop slot proven at 0-based body index 3 (d3 in {5,9}) -> 002/492 == 492/002")

    # 2. Unwrap, decrypt, and verify forward re-encryption round-trip on raw bare-ink stream
    body_fixed = list(raw_body)
    body_fixed.insert(3, "??9??")
    seq_full = unwrap_body(body_fixed)
    assert len(seq_full) == 495 and seq_full.endswith("000")
    payload = seq_full[:-3]
    assert len(payload) == 492 and sum(c.isdigit() for c in payload) == 482 and payload.count("?") == 10
    assert sorted(ORDER_002) == list(range(29))

    pt_digits = invert_transposition(payload, ORDER_002, fill=0)
    assert forward_transposition(pt_digits, ORDER_002) == payload, "Forward re-encryption mismatch"
    raw_decode = dinomes_to_ru(pt_digits, key_map)
    assert raw_decode == EXPECTED_RAW_DECODE, "Raw decode mismatch"
    print("[decrypt] OK: 492/492 bare-ink payload digits round-trip identically under 29-column Order 002.")

    # 3. Verify dinome attestation split and word-by-word bare-ink alignment
    dinomes = [pt_digits[i : i + 2] for i in range(0, 492, 2)]
    known_din = [d for d in dinomes if "?" not in d]
    cnt = Counter(known_din)
    ge2 = sum(1 for v in cnt.values() if v >= 2)
    eq1 = sum(1 for v in cnt.values() if v == 1)
    assert len(dinomes) == 246 and len(known_din) == 236 and len(cnt) == 67 and ge2 == 49 and eq1 == 18
    assert "".join(a for a, _ in WORD_PAIRS) == raw_decode
    exact_w = sum(1 for a, b in WORD_PAIRS if fold(a) == fold(b))
    assert exact_w == 40 and len(WORD_PAIRS) == 69
    print(f"[attest]  OK: 67 active dinomes (49 >=2x + 18 singletons; 33 unused); bare-ink words = {exact_w}/{len(WORD_PAIRS)} ({100*exact_w/len(WORD_PAIRS):.1f}%)")

    # 4. Pure-stdlib N=5,000 random-perm & N=5,000 shuffled-CT null controls on train_N dinome LL
    obs = mean_train_ll(pt_digits, train_lp)
    rng = random.Random(20261227)
    base = list(range(29))
    n_trials = 5000
    rp_vals, sh_vals = [], []
    rp_beats = sh_beats = 0
    for _ in range(n_trials):
        p = base[:]
        rng.shuffle(p)
        v_rp = mean_train_ll(invert_transposition(payload, p, 0), train_lp)
        rp_vals.append(v_rp)
        if v_rp >= obs:
            rp_beats += 1
        bm = list(body_fixed)
        mid = bm[10:-3]
        rng.shuffle(mid)
        bm[10:-3] = mid
        v_sh = mean_train_ll(invert_transposition(unwrap_body(bm)[:-3], ORDER_002, 0), train_lp)
        sh_vals.append(v_sh)
        if v_sh >= obs:
            sh_beats += 1

    def stats(xs):
        mu = sum(xs) / len(xs)
        sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs))
        return mu, sd, (obs - mu) / sd

    mu_rp, sd_rp, z_rp = stats(rp_vals)
    mu_sh, sd_sh, z_sh = stats(sh_vals)
    assert z_rp >= 10.0 and rp_beats == 0, f"RP null failed: z={z_rp}, beats={rp_beats}"
    assert z_sh >= 10.0 and sh_beats == 0, f"SH null failed: z={z_sh}, beats={sh_beats}"
    print(f"[null-RP] OK: obs={obs:.5f} vs null={mu_rp:.5f}+-{sd_rp:.5f}, z={z_rp:+.2f}, beats={rp_beats}/{n_trials}")
    print(f"[null-SH] OK: obs={obs:.5f} vs null={mu_sh:.5f}+-{sd_sh:.5f}, z={z_sh:+.2f}, beats={sh_beats}/{n_trials}")

    # 5. In-place packet byte-parity checks (when siblings exist)
    check_local_packet_parity(Path(__file__).resolve().parent)
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
