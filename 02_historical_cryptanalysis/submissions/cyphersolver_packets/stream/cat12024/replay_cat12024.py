#!/usr/bin/env python3
"""Deterministic replay and artifact generator for Cat #12024.

Minensonderkommando Bulgarien (NARA RG 242, T1022, roll 278, NAID 336084781,
PG/63034): five-figure 52000-59999 code with Naval Attache Sofia (May 1917),
plus newly recovered parallel ciphertexts in full-range 00000-99999 code to
Admiralstab / S.K. Turkei, file index (Aktenverzeichnis f. 267), incoming
trigger telegrams, and Kriegstagebuch cross-checks.

Read-only by default; pass --write to regenerate TSVs and JSON.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

SCANS: list[dict[str, Any]] = [
    {"frame": 216, "file": "T1022-0278-00216.tif", "bytes": 47107238, "sha256": "d7235ac5cd979e3b0ef8a3231511d224d8b67c5ddbe2ab4380d3fcfb274be708", "role": "Kriegstagebuch 14 May 1917 (parallel plaintext for No. 526/525)"},
    {"frame": 217, "file": "T1022-0278-00217.tif", "bytes": 46691934, "sha256": "c3ffc362e1015e5521762d5650e5bbde7bb345e5cbd5a1b74e25b27714905895", "role": "Kriegstagebuch 14-15 May 1917 (mine-laying Q X / monitor sighting)"},
    {"frame": 225, "file": "T1022-0278-00225.tif", "bytes": 47344550, "sha256": "b7e6366e240d4d84564804d83d2dcd53676d54172bff17959db1a0ec6da5266e", "role": "Kriegstagebuch 19-22 May 1917 (20 May bombardment of Kavalla)"},
    {"frame": 226, "file": "T1022-0278-00226.tif", "bytes": 47166566, "sha256": "5962711cce87347c444f489b68df14193114a53ff9ce8dc83d226ae4b6628874", "role": "Kriegstagebuch 23-28 May 1917 (withdrawal / motorboat Fliege to Xanthi)"},
    {"frame": 267, "file": "T1022-0278-00267.tif", "bytes": 80442598, "sha256": "271751263dd3ca06664f7997cead3bedd5032e08aeed3f76782f6c6fe9a39f24", "role": "Aktenverzeichnis entries 99-156 (German summaries of telegrams)"},
    {"frame": 268, "file": "T1022-0278-00268.tif", "bytes": 43917710, "sha256": "b6b2df4aaa5cbd6e543bfe802a119199fcf9102d21b69036c90ebddb22b267cf", "role": "File index continuation (entry 147 / No. 595 context)"},
    {"frame": 269, "file": "T1022-0278-00269.tif", "bytes": 25675262, "sha256": "da58b5abaead04df080e3393ad454d0899c5d39af6135416033d4e3d0d0622b3", "role": "Incoming Sofia 1859 (25 May 1917, embedded 52xxx-59xxx groups)"},
    {"frame": 270, "file": "T1022-0278-00270.tif", "bytes": 25740926, "sha256": "b438d9fa8199eba458cec191792a359ee50ad1d5c9263504d1c21efa1ac92667", "role": "Target Cat #12024: No. 595 (25 May 1917, Sofia)"},
    {"frame": 272, "file": "T1022-0278-00272.tif", "bytes": 24570486, "sha256": "9dcbba2768e16bae7e0caa56f3e370716c4611dd036a556736719332170a8274", "role": "New parallel: No. 593 (25 May 1917, S.K. Turkei, full-range)"},
    {"frame": 278, "file": "T1022-0278-00278.tif", "bytes": 24669558, "sha256": "dcfa7b09b3dbe9092ea516799b16a6b0a042701dc7c684ad379e944c4cf8c20e", "role": "Target Cat #12024: No. 572 (20 May 1917, Sofia & II. bulg. Armee)"},
    {"frame": 279, "file": "T1022-0278-00279.tif", "bytes": 25740926, "sha256": "0f988d278946acfc3ff7cb324bb2ede6682ea7f9ea077f0016db7feb81b51685", "role": "New parallel: No. 570a (20 May 1917, Admiralstab/S.K./V.O., full-range)"},
    {"frame": 281, "file": "T1022-0278-00281.tif", "bytes": 25740926, "sha256": "a0030fc355f8bc219161c5840dba680f5b568ead0ce1820732671fb2b043d663", "role": "Incoming Arnim 1765 (17 May 1917, B.No. 560, prompt for No. 560)"},
    {"frame": 282, "file": "T1022-0278-00282.tif", "bytes": 25675262, "sha256": "9be750db2ee413fd538a372566cb1ed1a388d6fce1a34c0d46f1d9a8092c5153", "role": "Incoming Arnim 1756 (17 May 1917, B.No. 559, motorboat Xanthi)"},
    {"frame": 285, "file": "T1022-0278-00285.tif", "bytes": 25575166, "sha256": "d5b2844ea6dc748134301fc2fa2038c0f7d66e89a3cf3d37d380911189909888", "role": "New 52xxx-59xxx telegram: No. 560 (19 May 1917, Sofia)"},
    {"frame": 287, "file": "T1022-0278-00287.tif", "bytes": 26660230, "sha256": "ce8a0e0edb3b1bead8c9a42497b1db52ff659e08860a9b793decce9717684eff", "role": "Target Cat #12024: No. 559 (18 May 1917, Sofia)"},
    {"frame": 288, "file": "T1022-0278-00288.tif", "bytes": 25575166, "sha256": "25376481a1086430b6d46d13f71d1e607c6ecb516c3f52fdfb5ef825a346e99b", "role": "New 52xxx-59xxx telegram: No. 553 (ca. 17 May 1917, II. bulg. Armee)"},
    {"frame": 292, "file": "T1022-0278-00292.tif", "bytes": 24669558, "sha256": "5bde00dfe025ab66132798ebe064623ae655c960a823bc27722a620797631586", "role": "Incoming II. bulg. Armee 1126 (14 May 1917, B.No. 543)"},
    {"frame": 298, "file": "T1022-0278-00298.tif", "bytes": 25640574, "sha256": "6832f18544558adef60dd58e0c5e68d911f76db38a0b0718df770310a23373e4", "role": "New parallel: No. 567 (15/16 May 1917, Admiralstab/S.K., full-range)"},
    {"frame": 300, "file": "T1022-0278-00300.tif", "bytes": 25740926, "sha256": "0636cfd0f748e089bb1618f41f14346737364c7bddde8e569b83b1e0b5bef4dc", "role": "New 52xxx-59xxx telegram: No. 565 (15 May 1917, Sofia & II. bulg. Armee)"},
    {"frame": 304, "file": "T1022-0278-00304.tif", "bytes": 25575166, "sha256": "3d50afa1cfb2ce40d5cf599f1a6b83f8612bfa86e8a6858f3d1945fbb4de8b4d", "role": "Parallel: No. 527 (13 May 1917, Pola & MMD, full-range)"},
    {"frame": 305, "file": "T1022-0278-00305.tif", "bytes": 25575166, "sha256": "9062426a920d7f2f2d6dfa536c4c86acf67fb4820a686d90a1a7079954d0a232", "role": "Context 52xxx-59xxx telegram: No. 526 (13 May 1917, Sofia & II. bulg. Armee)"},
    {"frame": 306, "file": "T1022-0278-00306.tif", "bytes": 25575166, "sha256": "06df685200c70f4a7eaf678fe1716e5bf6753581f646d968ff29811893f74d2f", "role": "New parallel: No. 525 (13 May 1917, Admiralstab/S.K., full-range)"},
]

SOFIA_MESSAGES: list[dict[str, Any]] = [
    {
        "msg_id": "No_526",
        "frame": 305,
        "date": "1917-05-13",
        "direction": "outgoing",
        "in_cat12024": "context_cited",
        "recipient": "Marineattache Sofia und V.O. II. bulg. Armee",
        "index_summary": "Ueber ausgelegte Minen (KTB f. 216: Weitere 10 Minen im Quadrat VIII und 15 Minen im Quadrat IX ausgelegt)",
        "tokens": ["59942", "55670", "59810", "55818", "54908", "56671", "59808", "59815", "54908", "56671", "59809", "56456", "55513"],
        "notes": "Static codebook anchor paired with KTB f. 216 and No. 525 (f. 306).",
    },
    {
        "msg_id": "BNo_543_in",
        "frame": 292,
        "date": "1917-05-14",
        "direction": "incoming_embedded",
        "in_cat12024": "context_cited",
        "recipient": "M.S.B. from Deutscher Generalstabsoffizier 2. bulg. Armee (1126 op)",
        "index_summary": "Ueberweisung eines Planes von Agaischer Kueste (embedded cipher phrase)",
        "tokens": ["56671", "59808", "58343", "59809", "53471", "55820", "53670", "56456", "59334"],
        "notes": "High-res zoom confirms 53670 (faint ribbon, not 55670) and 59334 (two flat-top 3s, not 59354).",
    },
    {
        "msg_id": "No_565",
        "frame": 300,
        "date": "1917-05-15",
        "direction": "outgoing",
        "in_cat12024": "new_discovery",
        "recipient": "Marineattache Sofia und V.O. II. bulg. Armee",
        "index_summary": "Ueber ausgelegte Minen (Aktenverzeichnis f. 267 #116)",
        "tokens": ["52189", "55819", "55560", "56543", "5555", "56603", "52787", "55963", "52885", "59429", "52880", "5555", "58703", "54197"],
        "notes": "Previously uncatalogued 52xxx-59xxx telegram. 52787 4th digit overlapped by margin line (8/0/6 possible). Shares 55560, 55963; 1-off neighbors 55819, 56543, 52880.",
    },
    {
        "msg_id": "No_553",
        "frame": 288,
        "date": "1917-05-17",
        "direction": "outgoing",
        "in_cat12024": "new_discovery",
        "recipient": "Deutscher Generalstabsoffizier II. bulg. Armee",
        "index_summary": "Minenplan Kavalla uebersandt (Aktenverzeichnis f. 267 #145; draft Nr. 543 crossed out -> 553)",
        "tokens": ["56542", "55847", "56671", "59808", "53123", "59811", "58442"],
        "notes": "Previously uncatalogued 52xxx-59xxx telegram. Adds 59811 (=11) and links 56542 to No. 560 and 58442 to No. 560/572.",
    },
    {
        "msg_id": "No_559",
        "frame": 287,
        "date": "1917-05-18",
        "direction": "outgoing",
        "in_cat12024": "target_primary",
        "recipient": "Marineattache Sofia (Auf T. 1756)",
        "index_summary": "Zusendung eines Motorbootes an Seeflugstation Xanthi (Aktenverzeichnis f. 267 #151; pencil 146 on scan; duplicate clerk numbering)",
        "tokens": ["55963", "53804", "52145", "57655", "58216", "58712", "56317", "59451", "53478", "55289", "5555", "58793", "55855", "55986", "59191", "5555"],
        "notes": "Target telegram 3 of 3. Replies to Arnim 1756 (f. 282). Shares 53478 55289 with No. 572 and 55963 with No. 565.",
    },
    {
        "msg_id": "No_560",
        "frame": 285,
        "date": "1917-05-19",
        "direction": "outgoing",
        "in_cat12024": "new_discovery",
        "recipient": "Marineattache Sofia (Auf Telegr. 1765 Fuer Sonder Kommando)",
        "index_summary": "Wiederholung T. p. 515 (Aktenverzeichnis f. 267 #152; pencil 148 on scan)",
        "tokens": ["54403", "57622", "56542", "54983", "58442"],
        "notes": "Previously uncatalogued 52xxx-59xxx telegram. Replies to Arnim 1765 (f. 281). Shares 56542 with No. 553 and 58442 with No. 553/572.",
    },
    {
        "msg_id": "No_572",
        "frame": 278,
        "date": "1917-05-20",
        "direction": "outgoing",
        "in_cat12024": "target_primary",
        "recipient": "Marineattache Sofia und V.O. II. bulg. Armee",
        "index_summary": "Beschiessung Kavallas (Aktenverzeichnis f. 267 #155; KTB f. 225)",
        "tokens": [
            "54596", "55111", "58509", "55431", "55442", "53478", "55289", "53598", "55754", "55897",
            "52903", "55186", "58627", "55912", "56360", "53172", "52430", "58897", "54915", "53441",
            "58361", "58774", "58151", "54908", "52133", "53172", "58140", "53965", "57583", "57648",
            "58982", "57182", "52879", "58442", "5555",
        ],
        "notes": "Target telegram 2 of 3. Parallel to No. 570a (f. 279, 33 groups). German crossed 7s throughout; 57648 4th digit overwritten.",
    },
    {
        "msg_id": "Sofia_1859_p1",
        "frame": 269,
        "date": "1917-05-25",
        "direction": "incoming_embedded",
        "in_cat12024": "context_cited",
        "recipient": "M.S.B. from Arnim Sofia 1859 (relaying Sonderkommando 2951 g)",
        "index_summary": "meldung ueber [cipher] hier nicht eingegangen",
        "tokens": ["52505", "55513", "55818", "56671", "59263"],
        "notes": "First embedded 52xxx-59xxx phrase in incoming Sofia 1859.",
    },
    {
        "msg_id": "Sofia_1859_p2",
        "frame": 269,
        "date": "1917-05-25",
        "direction": "incoming_embedded",
        "in_cat12024": "context_cited",
        "recipient": "M.S.B. from Arnim Sofia 1859 (relaying Sonderkommando 2951 g)",
        "index_summary": "wo sind die gemaesz telegramm 383 vom 13. roem 4. angeforderten [cipher] worden fragezeichen",
        "tokens": ["59840", "55818", "52505", "56456", "55513"],
        "notes": "Second embedded 52xxx-59xxx phrase in incoming Sofia 1859. 59840 = 40.",
    },
    {
        "msg_id": "No_595_p1",
        "frame": 270,
        "date": "1917-05-25",
        "direction": "outgoing",
        "in_cat12024": "target_primary",
        "recipient": "Marineattache Sofia (Auf T. 1859)",
        "index_summary": "Antwort auf 1859 (part 1, before embedded plaintext 'Die gemaess Telegr. 383 vom 13. IV. angeforderten')",
        "tokens": [
            "54908", "56671", "59810", "55281", "56189", "59263", "55281", "59944", "55670", "59802",
            "55281", "59945", "59801", "58149", "55281", "54880", "59810", "55818", "56456", "55560", "5555",
        ],
        "notes": "Target telegram 1 of 3 (part 1). Parallel to No. 593 part 1 (f. 272).",
    },
    {
        "msg_id": "No_595_p2",
        "frame": 270,
        "date": "1917-05-25",
        "direction": "outgoing",
        "in_cat12024": "target_primary",
        "recipient": "Marineattache Sofia (Auf T. 1859)",
        "index_summary": "Antwort auf 1859 (part 2, after embedded plaintext; followed by 'Kommando befindet sich auf Transport.')",
        "tokens": ["55818", "55560", "54880", "59820", "54908", "56671", "59808", "58343", "59809", "5555"],
        "notes": "Target telegram 1 of 3 (part 2). Parallel to No. 593 part 2 (f. 272). Marginal note: 'Gleichlautend an S. K. Tuerkei.'",
    },
]

PARALLEL_SK: list[dict[str, Any]] = [
    {
        "pair_id": "P1_526_vs_525",
        "sofia_id": "No_526 (f.305)",
        "sk_id": "No_525 (f.306)",
        "date": "1917-05-13",
        "recipient_sk": "Admiralstab und S.K. Tuerkei",
        "sofia_groups": 13,
        "sk_groups": 12,
        "indicator_sk": "58479:",
        "tokens_sk": ["58479", "62442", "33103", "66834", "68209", "59772", "36347", "33103", "00928", "41598", "34204", "15552"],
        "notes": "Both report 'Weitere 10 Minen im Quadrat VIII und 15 Minen im Quadrat IX ausgelegt'. Repeated 33103 in No. 525 aligns with repeated 54908 56671 ('im Quadrat') in No. 526. Faint leading digit in 00928.",
    },
    {
        "pair_id": "P2_565_vs_567",
        "sofia_id": "No_565 (f.300)",
        "sk_id": "No_567 (f.298)",
        "date": "1917-05-15",
        "recipient_sk": "Admiralstab und S.K. Tuerkei",
        "sofia_groups": 12,
        "sk_groups": 15,
        "indicator_sk": "90822",
        "tokens_sk": ["90822", "02868", "13185", "15354", "11127", "38078", "95979", "00043", "68477", "71069", "28181", "82906", "24173", "60564", "34911"],
        "notes": "Aktenverzeichnis f. 267 #116/#118 both state 'Ueber ausgelegte Minen'. No. 565 has 12 content groups + 2x 5555.",
    },
    {
        "pair_id": "P3_572_vs_570a",
        "sofia_id": "No_572 (f.278)",
        "sk_id": "No_570a (f.279)",
        "date": "1917-05-20",
        "recipient_sk": "Admiralstab, S.K. Tuerkei und V.O. II. bulg. Armee",
        "sofia_groups": 34,
        "sk_groups": 33,
        "indicator_sk": "93622 (bracketed)",
        "tokens_sk": [
            "93622", "64955", "08616", "90499", "11742", "47202", "64528", "93807", "81679", "24151",
            "05691", "38792", "27398", "86270", "98523", "75359", "37647", "14885", "57825", "40045",
            "20753", "79041", "79655", "98063", "30713", "42878", "33246", "27643", "20925", "94744",
            "75674", "73279", "14438",
        ],
        "notes": "Aktenverzeichnis f. 267 #154/#155 both state 'Beschiessung Kavallas' (KTB f. 225).",
    },
    {
        "pair_id": "P4_595_vs_593",
        "sofia_id": "No_595 (f.270)",
        "sk_id": "No_593 (f.272)",
        "date": "1917-05-25",
        "recipient_sk": "S.K. Tuerkei (Auf T. 2951)",
        "sofia_groups": 29,
        "sk_groups": 27,
        "indicator_sk": "11697 (underlined)",
        "tokens_sk": [
            "17610", "08140", "28351", "91065", "81347", "81458", "59265", "90213", "02872", "59208",
            "90274", "00604", "28351", "01200", "08102", "38343", "19991", "19934",
            "38320", "09850", "01200", "08157", "17610", "90267", "75616", "08176", "21314",
        ],
        "notes": "Exact parallel with identical embedded plaintext 'Die gemaess Telegr. 383 vom 13. IV. angeforderten'. Crossed-out duplicate 81458 omitted. Trailing plaintext differs slightly: No. 595 'auf Transport.' vs No. 593 'auf Ruecktransport bis Sofia.' Notice internal 100-block clusters in No. 593: 081xx (4x), 902xx (3x), 383xx (2x), 592xx (2x), 199xx (2x).",
    },
]

CONFIRMED_GLOSSES: dict[str, tuple[str, str]] = {
    "54908": ("im (in phrase 54908 56671 = im Quadrat)", "crib_prior_keycheck"),
    "56671": ("Quadrat (in 54908 56671, BNo_543, No_553, Sofia_1859)", "crib_prior_keycheck"),
    "55818": ("Minen (No_526, Sofia_1859, No_595)", "crib_prior_keycheck"),
    "56456": ("ausgelegt (No_526, BNo_543, Sofia_1859, No_595)", "crib_prior_keycheck"),
    "58343": ("und (likely; BNo_543, No_595_p2)", "crib_prior_keycheck"),
    "5555": ("[part/sentence separator]", "structural"),
    "59801": ("1 (numeric table 59800+n)", "numeric_block"),
    "59802": ("2 (numeric table 59800+n)", "numeric_block"),
    "59808": ("8 (numeric table 59800+n)", "numeric_block"),
    "59809": ("9 (numeric table 59800+n)", "numeric_block"),
    "59810": ("10 (numeric table 59800+n)", "numeric_block"),
    "59811": ("11 (numeric table 59800+n; newly attested in No_553)", "numeric_block_new"),
    "59815": ("15 (numeric table 59800+n)", "numeric_block"),
    "59820": ("20 (numeric table 59800+n)", "numeric_block"),
    "59840": ("40 (numeric table 59800+n)", "numeric_block"),
}


def compute_all() -> dict[str, Any]:
    occ: dict[str, list[str]] = defaultdict(list)
    for m in SOFIA_MESSAGES:
        for i, tok in enumerate(m["tokens"]):
            occ[tok].append(f"{m['msg_id']}[{i}]")

    total_tokens = sum(len(m["tokens"]) for m in SOFIA_MESSAGES)
    primary_msgs = [m for m in SOFIA_MESSAGES if m["in_cat12024"] == "target_primary"]
    primary_total = sum(len(m["tokens"]) for m in primary_msgs)
    primary_no_sep = sum(1 for m in primary_msgs for t in m["tokens"] if t != "5555")
    new_msgs = [m for m in SOFIA_MESSAGES if m["in_cat12024"] == "new_discovery"]
    new_total = sum(len(m["tokens"]) for m in new_msgs)

    five_digit_vals = sorted(int(k) for k in occ if len(k) == 5)
    min_code, max_code = min(five_digit_vals), max(five_digit_vals)
    assert 52000 <= min_code and max_code <= 59999

    prefix_hist = dict(sorted(Counter(str(v)[:2] for v in five_digit_vals).items()))
    near_neighbors = []
    for a, b in zip(five_digit_vals, five_digit_vals[1:]):
        if b - a <= 5:
            near_neighbors.append({
                "a": str(a),
                "b": str(b),
                "diff": b - a,
                "a_locs": occ[str(a)],
                "b_locs": occ[str(b)],
            })

    # Constant additive / sum tests on P4 part 2 (9 aligned groups)
    p4_a = ["55818", "55560", "54880", "59820", "54908", "56671", "59808", "58343", "59809"]
    p4_b = ["38320", "09850", "01200", "08157", "17610", "90267", "75616", "08176", "21314"]
    diffs_mod = [(int(x) - int(y)) % 100000 for x, y in zip(p4_a, p4_b)]
    sums_mod = [(int(x) + int(y)) % 100000 for x, y in zip(p4_a, p4_b)]
    const_diff_hits = 1 if len(set(diffs_mod)) == 1 else 0
    const_sum_hits = 1 if len(set(sums_mod)) == 1 else 0

    # Check if 52xxx-59xxx and S.K. Turkei full-range overlap at all
    sk_set = {t for p in PARALLEL_SK for t in p["tokens_sk"]}
    sofia_set = set(occ)
    cross_overlap = sorted(sk_set & sofia_set)

    # Check 598xx arithmetic linearity check
    num_checks = {
        "59801": 1, "59802": 2, "59808": 8, "59809": 9,
        "59810": 10, "59811": 11, "59815": 15, "59820": 20, "59840": 40,
    }
    num_base_ok = all(int(k) - 59800 == v for k, v in num_checks.items())

    codegroup_rows = []
    for tok in sorted(occ):
        gloss, status = CONFIRMED_GLOSSES.get(tok, ("[undeciphered]", "undeciphered"))
        codegroup_rows.append({
            "codegroup": tok,
            "count": len(occ[tok]),
            "status": status,
            "gloss": gloss,
            "locations": ", ".join(occ[tok]),
        })

    verified = {
        "catalogue_id": 12024,
        "verdict": "TRAFFIC_CARD_ONLY",
        "upstream_action": "archive_mirror_only",
        "shelfmark": "NARA, RG 242, T1022, roll 278, NAID 336084781 (PG/63034, Akten des Minensonderkommandos Bulgarien, 1917)",
        "system": "Static five-figure code 52000-59999 with 5555 separator (Naval Attache Sofia); parallel traffic to Admiralstab/S.K. Turkei uses separate full-range 00000-99999 code",
        "metrics": {
            "primary_target_messages": 3,
            "primary_target_tokens_with_5555": primary_total,
            "primary_target_tokens_without_5555": primary_no_sep,
            "extended_sofia_segments": len(SOFIA_MESSAGES),
            "new_sofia_messages_recovered": len(new_msgs),
            "new_sofia_tokens_recovered": new_total,
            "total_sofia_token_occurrences": total_tokens,
            "unique_sofia_tokens_including_5555": len(occ),
            "unique_sofia_5digit_groups": len(five_digit_vals),
            "codegroup_min": str(min_code),
            "codegroup_max": str(max_code),
            "prefix_histogram_5x": prefix_hist,
            "parallel_sk_pairs_recovered": len(PARALLEL_SK),
            "near_neighbor_pairs_diff_le_5": len(near_neighbors),
            "cross_system_exact_token_overlap": cross_overlap,
        },
        "negative_and_structural_tests": {
            "p4_const_additive_diff_hits": const_diff_hits,
            "p4_const_additive_sum_hits": const_sum_hits,
            "p4_distinct_diffs_mod_100000": len(set(diffs_mod)),
            "p4_distinct_sums_mod_100000": len(set(sums_mod)),
            "numeric_block_59800_plus_n_exact": num_base_ok,
            "codebook_held_in_archive_file": False,
        },
        "near_neighbors": near_neighbors,
        "scans": SCANS,
    }
    return {
        "verified": verified,
        "codegroup_rows": codegroup_rows,
    }


def write_outputs(res: dict[str, Any]) -> None:
    with (HERE / "cat12024_messages.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["msg_id", "frame", "date", "direction", "in_cat12024", "token_count", "tokens_separated", "recipient", "index_summary", "notes"])
        for m in SOFIA_MESSAGES:
            w.writerow([
                m["msg_id"], m["frame"], m["date"], m["direction"], m["in_cat12024"],
                len(m["tokens"]), " ".join(m["tokens"]), m["recipient"], m["index_summary"], m["notes"],
            ])

    with (HERE / "cat12024_codegroups.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["codegroup", "count", "status", "gloss", "locations"])
        for row in res["codegroup_rows"]:
            w.writerow([row["codegroup"], row["count"], row["status"], row["gloss"], row["locations"]])

    with (HERE / "cat12024_parallels.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pair_id", "sofia_id", "sk_id", "date", "sofia_groups", "sk_groups", "indicator_sk", "tokens_sk", "recipient_sk", "notes"])
        for p in PARALLEL_SK:
            w.writerow([
                p["pair_id"], p["sofia_id"], p["sk_id"], p["date"], p["sofia_groups"],
                p["sk_groups"], p["indicator_sk"], " ".join(p["tokens_sk"]), p["recipient_sk"], p["notes"],
            ])

    (HERE / "cat12024_verified.json").write_text(
        json.dumps(res["verified"], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay/generate Cat #12024 evidence artifacts.")
    parser.add_argument("--write", action="store_true", help="Write TSV and JSON outputs.")
    args = parser.parse_args()
    res = compute_all()
    if args.write:
        write_outputs(res)
        print("WROTE:", ", ".join([
            "cat12024_messages.tsv", "cat12024_codegroups.tsv",
            "cat12024_parallels.tsv", "cat12024_verified.json",
        ]))
    m = res["verified"]["metrics"]
    print(
        f"REPLAY OK: cat12024 segments={m['extended_sofia_segments']}, "
        f"total_tokens={m['total_sofia_token_occurrences']}, unique={m['unique_sofia_tokens_including_5555']}, "
        f"primary_with_5555={m['primary_target_tokens_with_5555']}, primary_no_5555={m['primary_target_tokens_without_5555']}, "
        f"new_msgs={m['new_sofia_messages_recovered']}, sk_parallels={m['parallel_sk_pairs_recovered']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
