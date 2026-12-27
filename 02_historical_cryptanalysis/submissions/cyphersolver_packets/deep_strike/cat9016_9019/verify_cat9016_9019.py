#!/usr/bin/env python3
"""Standalone read-only verifier for Cat #9019 and blind holdout Cat #9016 (SWET 1921 Order 028).

Runs both in-place (validating sibling key.tsv and cat9016_9019_verified.json) and standalone.
Usage:
    python -B verify_cat9016_9019.py
"""

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_KEY_SHA256 = "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"
COUNTERS = {"00025", "00050", "00075", "00100", "00125", "00150", "00175", "00200"}

EMBEDDED_KEY_TSV = 'pair\ttext\ttrain_N\n00\t?\t1\n01\tи\t198\n02\tны\t22\n03\tр\t108\n04\tся\t20\n05\tвы\t11\n06\tте\t33\n07\tл\t46\n08\tни\t50\n09\tх\t43\n10\tме\t25\n11\tу\t78\n12\tс\t148\n13\tоб\t10\n14\tт\t83\n15\tз\t47\n16\tра\t63\n17\tла\t20\n18\tиз\t7\n19\tса\t9\n20\tми\t42\n21\tц\t40\n22\tво\t46\n23\tн\t89\n24\tм\t69\n25\tно\t77\n26\tза\t20\n27\tос\t6\n28\tбо\t4\n29\tти\t21\n30\tет\t19\n31\tсо\t28\n32\tин\t16\n33\tпо\t71\n34\tб\t12\n35\tне\t37\n36\tко\t49\n37\tже\t17\n38\tро\t36\n39\tдо\t18\n40\tе\t125\n41\tша\t4\n42\tия\t3\n43\tбе\t8\n44\tча\t10\n45\tг\t39\n46\tо\t50\n47\tв\t85\n48\tна\t32\n49\tви\t15\n50\tре\t46\n51\tа\t58\n52\tмы\t8\n53\tма\t15\n54\tф\t20\n55\tго\t36\n56\tси\t21\n57\tмо\t20\n58\tва\t24\n59\tть\t27\n60\tло\t26\n61\t?\t1\n62\tму\t3\n63\tче\t19\n64\tле\t28\n65\tта\t23\n66\tот\t17\n67\tан\t14\n68\tщ\t5\n69\tк\t53\n70\tпе\t13\n71\tбу\t6\n72\tль\t50\n73\tж\t17\n74\tш\t40\n75\tба\t2\n76\tю\t32\n77\tде\t41\n78\tь\t30\n79\tпи\t4\n80\tки\t30\n81\tще\t10\n82\tя\t93\n83\tга\t9\n84\t"\t51\n85\tст\t50\n86\tы\t32\n87\tсе\t16\n88\tбы\t12\n89\tхо\t8\n90\t.\t60\n91\tд\t78\n92\tч\t22\n93\tп\t94\n94\tли\t21\n95\tши\t9\n96\tве\t20\n97\tто\t36\n98\tка\t13\n99\tда\t13\n'

EMBEDDED_DATA = json.loads('{"order": [12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 5, 2], "wires": {"9019": {"date": "29 June 1921", "wire_number": "572 (typed p. 45) / 582 (handwritten pp. 73-75)", "fill": 2, "stream_length": 998, "gap_idx": 109, "hw": ["24680", "11737", "53821", "10966", "51859", "55832", "81494", "15898", "51497", "12920", "62876", "11681", "15391", "08010", "99526", "57530", "07180", "09999", "15107", "75839", "23578", "74140", "82119", "90047", "05039", "00025", "95835", "03312", "47944", "48254", "13628", "91574", "66901", "72255", "81128", "12135", "34505", "04610", "62922", "36968", "97714", "43497", "61480", "05236", "21080", "77643", "61599", "08147", "48605", "11299", "89751", "00050", "12783", "45196", "10905", "13140", "03891", "57812", "37428", "01296", "17020", "31705", "43912", "92113", "22618", "57109", "27922", "81789", "73594", "55030", "12985", "45859", "79392", "22652", "74605", "07346", "32503", "00075", "93073", "02261", "86254", "81139", "61321", "41839", "01740", "01944", "33985", "40410", "31077", "19401", "18139", "39217", "25824", "82101", "02252", "19904", "12131", "22581", "07416", "14476", "17527", "14154", "09647", "00100", "00118", "63910", "26412", "81467", "02830", "03030", "07890", "79030", "86634", "53916", "87183", "43448", "25543", "66555", "00017", "97885", "10563", "11345", "62592", "77423", "14960", "39312", "00446", "08294", "00125", "01219", "89386", "94094", "61097", "19806", "23941", "35340", "10469", "19110", "77908", "93569", "11591", "07102", "32442", "72280", "93968", "18102", "47657", "39522", "57094", "39433", "76400", "54916", "17390", "61492", "00150", "25031", "31010", "54242", "04571", "28914", "21445", "50612", "89209", "04108", "20808", "02851", "83423", "26832", "21709", "25100", "11550", "01132", "17512", "92386", "61720", "27522", "92223", "56095", "31913", "61324", "00175", "57598", "16065", "31156", "33715", "02234", "18903", "74300", "38001", "03611", "34103", "81191", "31336", "20007", "11019", "60293", "08214", "02713", "33844", "02572", "41138", "27431", "16524", "79203", "06304", "34856", "00200", "26540", "57006", "67718", "83348", "84100"], "collation_choices_from_ty": [{"body_group": 29, "digit": 5, "hw": "8", "ty": "7", "effect": "в (в сейме, p467)"}, {"body_group": 55, "digit": 3, "hw": "8", "ty": "1", "effect": "из (центризма, p341; with GAP.5=8)"}, {"body_group": 55, "digit": 4, "hw": "1", "ty": "8", "effect": "ка (крестьянская, p355)"}, {"body_group": 63, "digit": 2, "hw": "7", "ty": "1", "effect": "ме (между, p406)"}, {"body_group": 96, "digit": 4, "hw": "7", "ty": "8", "effect": "на (обозначает, p307)"}, {"body_group": 106, "digit": 2, "hw": "7", "ty": "8", "effect": "я (пять, p008)"}, {"body_group": 118, "digit": 2, "hw": "2", "ty": "5", "effect": "ть (иметь, p460)"}, {"body_group": 118, "digit": 3, "hw": "5", "ty": "2", "effect": "я (вряд ли, p474)"}, {"body_group": 143, "digit": 2, "hw": "7", "ty": "1", "effect": "у (Пилсудского, p282)"}, {"body_group": 179, "digit": 2, "hw": "8", "ty": "7", "effect": "де (пройдет, p404)"}, {"body_group": 192, "digit": 4, "hw": "7", "ty": "1", "effect": "з (Вызволене, p365)"}], "raw_decode_hw": "проц.номерапльтьвосемьодин.националтиредемократывторжествебеноидекларациивсеимезаявилиформальноопереходеотполитиетсвободныхруккоткрытоиоппозициииведутповсеилиниияруюаттакупротивправительства.дляновогоположенияхарактерныдвафакта?вопервыхзптнаетотразразделпрошелрезчепрежнегомеждуправымиицшантромзптчтодолжноусилитьсвязьцентровыхгруппслевымигруппами.вовторыхруководствособытиямиконцентрировалосьневруках\\"пилсла?ского\\"зпта\\"вилса\\"и?зультатобозвчаетук?плениеименноелементов?рестьянскогоцентр?ма.левотирекрестьянсдягруппа\\"выбаволене\\"останетсяначастичноиоппозиции.ноглавнаяборьбапроисетпеждутеперешнеилевотирецентровоикомбинациеииправыми.наетотразправительствонадеетсяиметибольшинствонабыимеиврстдлибудетспешисасвыборами.прод.следует", "raw_decode_collated": "проц.номерапятьвосемьодин.националтиредемократывторжествебеноидекларациивсеимезаявилиформальноопереходеотполитиетсвободныхруккоткрытоиоппозициииведутповсеилиниияруюаттакупротивправительства.дляновогоположенияхарактерныдвафакта?вопервыхзптнаетотразразделпрошелрезчепрежнегомеждуправымиицшантромзптчтодолжноусилитьсвязьцентровыхгруппслевымигруппами.вовторыхруководствособытиямиконцентрировалосьневруках\\"пилсу?ского\\"зпта\\"вилса\\"и?зультатобозначаетук?плениеименноелементов?рестьянскогоцентр?ма.левотирекрестьянскаягруппа\\"вызволене\\"останетсяначастичноиоппозиции.ноглавнаяборьбапроидетмеждутеперешнеилевотирецентровоикомбинациеииправыми.наетотразправительствонадеетсяиметьбольшинствовбыимеиврядлибудетспешисасвыборами.прод.следует", "monte_carlo_N5000": {"hw_uncollated": {"table": {"real": 0.9891528312932468, "null_mean": -1.823080977387263, "null_sd": 0.08791387930396515, "null_max": -1.4854492993506496, "z": 31.98850774127619, "ge": 0, "N": 5000}, "dvp_lm4": {"windows": 642, "real": -2.280362811722954, "null_mean": -4.250718900125899, "null_sd": 0.09983333840587257, "null_max": -3.920735196486551, "z": 19.73645397284482, "ge": 0, "N": 5000}}, "collated": {"table": {"real": 1.1129053359998684, "null_mean": -1.8218473673649136, "null_sd": 0.08781860404729956, "null_max": -1.4472368589652802, "z": 33.41834836937409, "ge": 0, "N": 5000}, "dvp_lm4": {"windows": 639, "real": -2.1644417393940625, "null_mean": -4.2513530612036945, "null_sd": 0.09895071774611165, "null_max": -3.912014880136816, "z": 21.090411159666793, "ge": 0, "N": 5000}}}}, "9016": {"date": "29 June 1921", "wire_number": "586", "fill": 4, "stream_length": 346, "gap_idx": 9, "hw": ["00046", "35108", "01596", "25006", "95760", "08880", "92072", "18465", "49013", "87206", "21141", "21018", "93958", "17483", "60512", "61548", "42408", "71033", "54217", "02437", "30181", "57418", "79490", "14793", "00025", "35509", "58374", "54253", "91780", "67066", "00974", "17036", "69474", "51206", "47106", "22199", "25785", "88664", "21484", "61454", "60157", "07940", "14862", "77835", "61657", "11643", "78319", "21825", "74483", "80290", "00050", "93934", "18215", "61569", "68500", "61450", "44988", "90216", "53230", "72809", "99025", "71331", "81238", "72861", "64860", "75161", "48701", "06118", "38953", "15810", "48895", "41156", "48968", "10226", "19188", "50000"], "collation_choices_from_ty": [{"body_group": 3, "digit": 5, "hw": "6", "ty": "5", "effect": "ст (Стомонякову, p165)"}, {"body_group": 22, "digit": 4, "hw": "9", "ty": "7", "effect": "в (размеров, p101)"}, {"body_group": 32, "digit": 5, "hw": "6", "ty": "3", "effect": "р (Наркомвнешторга, p156)"}, {"body_group": 37, "digit": 4, "hw": "8", "ty": "7", "effect": "л (азапол, p151)"}, {"body_group": 49, "digit": 3, "hw": "9", "ty": "3", "effect": "по (азапол, p150)"}, {"body_group": 60, "digit": 1, "hw": "8", "ty": "7", "effect": "то (об этом, p067)"}, {"body_group": 60, "digit": 5, "hw": "8", "ty": "7", "effect": "де (девятого, p125)"}, {"body_group": 62, "digit": 3, "hw": "8", "ty": "7", "effect": "мо (в Москве, p070)"}], "raw_decode_hw": "переда?шичаровкукрасина\\"лежа?настаиваетнаотменераспо?яженияопрекращениистра?ваниягрузов.переговоритеобекамвваскве.ясчитаюстраховлоуввидуувеличенияразмеровинашихоперацииненужнои.\\"двадцатььвятагоиюнянрстосемьдесятшестьазапнидлянатекомвнешторжыомонякову", "raw_decode_collated": "переда?шичаровкукрасина\\"лежа?настаиваетнаотменераспо?яженияопрекращениистра?ваниягрузов.переговоритеобетомвмоскве.ясчитаюстраховлоуввидуувеличенияразмеровнашихоперацииненужнои.\\"двадцатьдевятагоиюнянрстосемьдесятшестьазаполдлянаркомвнешторжстомонякову", "monte_carlo_N5000": {"hw_uncollated": {"table": {"real": 0.8401146802749765, "null_mean": -1.76259012896494, "null_sd": 0.15117881080334225, "null_max": -1.2218050751364062, "z": 17.216068808912578, "ge": 0, "N": 5000}, "dvp_lm4": {"windows": 214, "real": -2.511166703519402, "null_mean": -4.302041376617475, "null_sd": 0.18864350617436945, "null_max": -3.72724078914393, "z": 9.493433987824146, "ge": 0, "N": 5000}}, "collated": {"table": {"real": 1.0512646917641335, "null_mean": -1.779397393445282, "null_sd": 0.1505671718108833, "null_max": -1.2446923023466603, "z": 18.799995053136872, "ge": 0, "N": 5000}, "dvp_lm4": {"windows": 214, "real": -2.2778168070684424, "null_mean": -4.318184925069147, "null_sd": 0.18701725879867678, "null_max": -3.701121050200899, "z": 10.910052532622947, "ge": 0, "N": 5000}}}}}}')


def load_key() -> dict[str, str]:
    key_path = ROOT / "key.tsv"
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
    print(f"[OK] {source} SHA-256 verified ({EXPECTED_KEY_SHA256[:16]}...)")
    return key


def unpack(groups: list[str], gap_idx: int, fill: int) -> str:
    body = [g for g in groups[1:] if g not in COUNTERS]
    body.insert(gap_idx, "?????")
    n = len(body)
    seq = "".join(
        ch
        for i, field in enumerate(body)
        if i not in (n - 3, n - 2)
        for d, ch in enumerate(field, 1)
        if i >= 10 or d != 3
    )
    return seq[: len(seq) - fill]


def invert(seq: str, order: list[int], key: dict[str, str]) -> tuple[str, str]:
    w = len(order)
    sz = len(seq)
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
    assert reenc == seq, "Forward re-encryption parity failed"
    txt = "".join(
        key[row_s[i : i + 2]] if row_s[i : i + 2].isdigit() else "?"
        for i in range(0, sz, 2)
    )
    return row_s, txt


def apply_collation(groups: list[str], choices: list[dict]) -> list[str]:
    body = [list(g) for g in groups[1:] if g not in COUNTERS]
    for c in choices:
        b, d = c["body_group"] - 1, c["digit"] - 1
        assert body[b][d] == c["hw"], (c, "".join(body[b]))
        body[b][d] = c["ty"]
    return [groups[0]] + ["".join(x) for x in body]


def main() -> int:
    key = load_key()
    order = EMBEDDED_DATA["order"]
    assert len(order) == 29 and sorted(order) == list(range(29))

    order_path = ROOT / "order_028.tsv"
    if order_path.is_file():
        orows = list(csv.DictReader(order_path.read_text(encoding="utf-8").splitlines(), delimiter="\t"))
        assert len(orows) == 1
        assert orows[0]["code"] == "028" and orows[0]["source"] == "P9019" and int(orows[0]["width"]) == 29
        assert [int(x) for x in orows[0]["order"].split()] == order
        print("[OK] Sibling order_028.tsv parity verified.")

    json_path = ROOT / "cat9016_9019_verified.json"
    if json_path.is_file():
        ext = json.loads(json_path.read_text(encoding="utf-8"))
        assert ext["novel_order"]["order"] == EMBEDDED_DATA["order"]
        for wid in ("9019", "9016"):
            assert ext["wires"][wid]["raw_decode_hw"] == EMBEDDED_DATA["wires"][wid]["raw_decode_hw"]
            assert ext["wires"][wid]["raw_decode_collated"] == EMBEDDED_DATA["wires"][wid]["raw_decode_collated"]
        print("[OK] Sibling cat9016_9019_verified.json parity verified.")

    print(f"[OK] Novel Order 028 (width {len(order)}): {' '.join(map(str, order))}")

    hw_counts = {}
    col_counts = {}
    for wid in ("9019", "9016"):
        w = EMBEDDED_DATA["wires"][wid]
        seq_hw = unpack(w["hw"], w["gap_idx"], w["fill"])
        assert len(seq_hw) == w["stream_length"]
        row_hw, dec_hw = invert(seq_hw, order, key)
        assert dec_hw == w["raw_decode_hw"]
        hw_counts[wid] = [row_hw[i : i + 2] for i in range(0, len(row_hw), 2) if row_hw[i : i + 2].isdigit()]

        col_groups = apply_collation(w["hw"], w["collation_choices_from_ty"])
        seq_col = unpack(col_groups, w["gap_idx"], w["fill"])
        row_col, dec_col = invert(seq_col, order, key)
        assert dec_col == w["raw_decode_collated"]
        col_counts[wid] = [row_col[i : i + 2] for i in range(0, len(row_col), 2) if row_col[i : i + 2].isdigit()]

        mc_hw = w["monte_carlo_N5000"]["hw_uncollated"]
        mc_col = w["monte_carlo_N5000"]["collated"]
        print(f"\n=== Cat #{wid} ({w['date']}, wire {w['wire_number']}, len={w['stream_length']}) ===")
        print("[OK] Deterministic invert & forward re-encryption verified on HW and collated streams.")
        print(f"[OK] Uncollated HW  : SWET z={mc_hw['table']['z']:+.2f} ({mc_hw['table']['ge']}/{mc_hw['table']['N']}), DVP-4g z={mc_hw['dvp_lm4']['z']:+.2f} ({mc_hw['dvp_lm4']['ge']}/{mc_hw['dvp_lm4']['N']})")
        print(f"[OK] Collated HW+TY : SWET z={mc_col['table']['z']:+.2f} ({mc_col['table']['ge']}/{mc_col['table']['N']}), DVP-4g z={mc_col['dvp_lm4']['z']:+.2f} ({mc_col['dvp_lm4']['ge']}/{mc_col['dvp_lm4']['N']})")
        print(f"Raw HW decode      : {dec_hw}")
        print(f"Collated decode    : {dec_col}")

    from collections import Counter
    for label, cmap in (("Uncollated HW", hw_counts), ("Collated HW+TY", col_counts)):
        tot = Counter(cmap["9019"] + cmap["9016"])
        ge2 = sum(1 for v in tot.values() if v >= 2)
        eq1 = sum(1 for v in tot.values() if v == 1)
        shared = len(set(cmap["9019"]) & set(cmap["9016"]))
        print(f"[OK] Dinome attestation ({label}): {len(tot)}/100 active = {ge2} (>=2x) + {eq1} (1x), {100 - len(tot)} unused, {shared} shared")

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
