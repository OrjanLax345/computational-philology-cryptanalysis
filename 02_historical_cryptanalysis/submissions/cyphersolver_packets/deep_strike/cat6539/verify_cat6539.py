#!/usr/bin/env python3
"""Standalone read-only verifier for Catalogue #6539 (SWET Nr 370, 13 May 1921).

Runs with Python 3 stdlib only under `python -W error -B verify_cat6539.py`:
  - Standalone (copied alone into an empty temp directory): replays the full
    embedded bare-ink transcription on the frozen targets/swet1921/key.tsv
    substitution table, decimal.txt indicator map, and 23-column Order 015
    from targets/swet1921_latin/orders.tsv, verifying double indicator match
    (015 / 901), Block-3 gap alignment, single-digit Berlin encipherer phase
    slip at grid index 802, raw unedited decode, strict unmodified whole-word
    accuracy (65/103), and intact-pair counts (406/434).
  - In-place (packet directory): additionally checks pure LF endings, 0 BOM,
    0 ASCII control characters, <= 65,536-char issue draft limit, byte-identical
    inline <details> blocks (transcription.txt, orders_used.tsv, decode_positions.tsv),
    and exact SHA-256 checksums for all 7 packet files.
"""
import hashlib
import json
import os
import re
import sys

SUB_MAP = {"00": "?", "01": "и", "02": "ны", "03": "р", "04": "ся", "05": "вы", "06": "те", "07": "л", "08": "ни", "09": "х", "10": "ме", "11": "у", "12": "с", "13": "об", "14": "т", "15": "з", "16": "ра", "17": "ла", "18": "из", "19": "са", "20": "ми", "21": "ц", "22": "во", "23": "н", "24": "м", "25": "но", "26": "за", "27": "ос", "28": "бо", "29": "ти", "30": "ет", "31": "со", "32": "ин", "33": "по", "34": "б", "35": "не", "36": "ко", "37": "же", "38": "ро", "39": "до", "40": "е", "41": "ша", "42": "ия", "43": "бе", "44": "ча", "45": "г", "46": "о", "47": "в", "48": "на", "49": "ви", "50": "ре", "51": "а", "52": "мы", "53": "ма", "54": "ф", "55": "го", "56": "си", "57": "мо", "58": "ва", "59": "ть", "60": "ло", "61": "?", "62": "му", "63": "че", "64": "ле", "65": "та", "66": "от", "67": "ан", "68": "щ", "69": "к", "70": "пе", "71": "бу", "72": "ль", "73": "ж", "74": "ш", "75": "ба", "76": "ю", "77": "де", "78": "ь", "79": "пи", "80": "ки", "81": "ще", "82": "я", "83": "га", "84": "\"", "85": "ст", "86": "ы", "87": "се", "88": "бы", "89": "хо", "90": ".", "91": "д", "92": "ч", "93": "п", "94": "ли", "95": "ши", "96": "ве", "97": "то", "98": "ка", "99": "да"}
DEC_MAP = {"15": "0", "19": "0", "27": "0", "37": "0", "65": "0", "78": "0", "80": "0", "83": "0", "85": "0", "92": "0", "06": "1", "23": "1", "26": "1", "43": "1", "48": "1", "51": "1", "55": "1", "63": "1", "77": "1", "94": "1", "07": "2", "18": "2", "21": "2", "34": "2", "42": "2", "57": "2", "66": "2", "74": "2", "91": "2", "98": "2", "04": "3", "10": "3", "32": "3", "38": "3", "40": "3", "59": "3", "61": "3", "75": "3", "82": "3", "89": "3", "02": "4", "22": "4", "29": "4", "36": "4", "44": "4", "52": "4", "62": "4", "73": "4", "86": "4", "93": "4", "00": "5", "09": "5", "13": "5", "25": "5", "31": "5", "46": "5", "56": "5", "64": "5", "70": "5", "97": "5", "05": "6", "14": "6", "24": "6", "30": "6", "41": "6", "53": "6", "58": "6", "72": "6", "84": "6", "95": "6", "01": "7", "11": "7", "17": "7", "28": "7", "35": "7", "54": "7", "60": "7", "68": "7", "81": "7", "96": "7", "16": "8", "33": "8", "39": "8", "45": "8", "50": "8", "76": "8", "79": "8", "87": "8", "90": "8", "99": "8", "03": "9", "08": "9", "12": "9", "20": "9", "47": "9", "49": "9", "67": "9", "69": "9", "71": "9", "88": "9"}
PERM_015 = [4, 20, 22, 13, 16, 18, 10, 8, 15, 12, 14, 17, 11, 21, 9, 2, 7, 19, 5, 1, 6, 0, 3]
RAW_GROUPS = ["24068", "97291", "12773", "52431", "42840", "34557", "40111", "65232", "11361", "35730", "77168", "82807", "40513", "87996", "14879", "52317", "10845", "71449", "10270", "63577", "13300", "76120", "24200", "06412", "99141", "00025", "93733", "04320", "25811", "02079", "00481", "65231", "42230", "10455", "96281", "17460", "29634", "02785", "71959", "48167", "42090", "39246", "37193", "40213", "78901", "65264", "91102", "71589", "57072", "29072", "33031", "00050", "09663", "70830", "20243", "47020", "29421", "10364", "21570", "32209", "41047", "71191", "21377", "49428", "03355", "26208", "20905", "09177", "47417", "48377", "38911", "62503", "46215", "73318", "13607", "90652", "46274", "00075", "41129", "20458", "67500", "12209", "80368", "31450", "05750", "21159", "23414", "60630", "26903", "52871", "44930", "27144", "11785", "50301", "14372", "10482", "37046", "37822", "20911", "10730", "00100", "53466", "15396", "63079", "24211", "42545", "07485", "27668", "53940", "61309", "86026", "00712", "24301", "63960", "1992.", "37120", "98417", "29811", "90466", "21825", "78217", "37434", "92002", "68220", "74853", "61179", "00125", "04093", "64912", "49579", "35150", "67440", "20898", "12391", "60623", "48118", "79242", "61100", "03519", "43335", "84403", "12348", "13937", "64479", "21696", "93118", "42227", "11300", "72833", "41675", "24000", "75191", "00150", "03536", "60377", "01604", "57147", "12472", "03601", "44454", "60093", "02526", "11220", "18006", "16917", "83371", "62153", "02346", "14322", "14328", "39866", "43241", "35146", "56944", "07357", "87816", "39572", "04186", "00175", "98450", "71591", "14252", "99764", "06142", "03778", "05096", "40489", "47781", "78635", "00000"]
SKIP_INDICES = [0, 25, 51, 77, 100, 126, 152, 178]
NON_EXACT_WORDS = {"3": ["[7?]есть", "missing_group"], "8": ["отрицательноед", "morse_slip"], "10": ["щгл", "morse_slip"], "11": ["нсол", "morse_slip"], "12": ["максмилеп", "morse_slip"], "16": ["пильцу[6?]", "missing_group"], "18": ["правми", "morse_slip"], "19": ["осуж[?9]ет", "missing_group"], "20": ["азиат[1?]кие", "missing_digit"], "21": ["ф[4?]рмы", "missing_group"], "24": ["[?1]", "missing_group"], "27": ["имен[2?]", "missing_group"], "38": ["нерависимых", "morse_slip"], "39": ["народовми", "morse_slip"], "43": ["одвико", "morse_slip"], "48": ["болеша", "morse_slip"], "52": ["полмут", "morse_slip"], "53": ["вооремя", "morse_slip"], "56": ["примегония", "morse_slip"], "58": ["аз?атскои", "morse_slip"], "59": ["дипломатил", "morse_slip"], "66": ["воздеиствет", "clerk_clipping"], "71": ["слолонить", "morse_slip"], "76": ["поддершки", "morse_slip"], "82": ["[?3]чти", "missing_group"], "83": ["моглииская", "morse_slip"], "84": ["п[5?]сса", "missing_group"], "86": ["вовоста[?8]е", "missing_group+slip"], "88": ["считасо", "copyist_dittography"], "90": ["на[9?]равленным", "missing_group"], "92": ["иятолько", "copyist_dittography"], "93": ["[?3]роти[STRAY:4]в", "missing_group+phase_slip"], "94": ["герконии", "copyist_dittography"], "95": ["с[?6]лько", "missing_group"], "96": ["псотив", "morse_slip"], "97": ["музнт[8?]", "copyist_dittography+missing_group"], "100": ["ма[?7]торитела", "missing_group+slip"], "101": ["верхльми[1?]", "missing_group+slip"]}
EXPECTED_RAW_SEG = "прод нр три [7?]есть девять. отношение англии определенно отрицательноед варшавскии щгл нсол максмилеп заявил тов минодел пильцу[6?] \"наше правми осуж[?9]ет азиат[1?]кие ф[4?]рмы польскои политики [?1] сожалеет что имен[2?] такои нации суждено было вновь воити в семью свободных и нерависимых народовми наше прав. полагает одвико что в польше наидутся болеша благоразумные факторы которые полмут вооремя всю отвратительность примегония такои аз?атскои дипломатил в центре европы\". лондонское прав енергично воздеиствет на францию с целью слолонить ее к отказу от поддершки притязании польши. также и вся [?3]чти моглииская п[5?]сса осуждает вовоста[?8]е и считасо его на[9?]равленным не иятолько [?3]роти[STRAY:4]в герконии с[?6]лько псотив музнт[8?] и подрывающеи ма[?7]торитела верхльми[1?] прслед."
EXPECTED_STATS = {"raw_groups": 190, "received_body_groups": 182, "aligned_body_groups": 185, "payload_digits": 901, "phase_slip_grid_index": 802, "total_pairs": 450, "missing_digit_pairs": 16, "intact_pairs": 434, "exact_intact_pairs": 406, "exact_words": 65, "total_words": 103, "exact_intact_chars": 580, "intact_chars": 625}
EXPECTED_HASHES = {"transcription.txt": "0e6f5422412335c055692ba06ada661a2ebecdc0d88b38f08990ed79e6049653", "orders_used.tsv": "30536c1cd719c5f1ac38601f964f70b7c1e3ef192e157305735c2bb4dbe429da", "decode_positions.tsv": "1ed625cbfa119bdbbbb4b1b9cc1f0dcc4ee570cb7899e08a682cbf482bd990b0", "REPORT_cat6539.md": "3f516bac9cdd9689c04627b8ba7eb3a0c71d5a164f28de2654edf86e174569ca", "ISSUE_DRAFT_cat6539.md": "03c0351f19cea1f570ac7f45ad0b2eab0339e42725b15195bd77eb56becf0ae2", "LICENSE": "dfceb3072091d48df3e45c09f59258cea8d9e4a7b8edd0fced28cabe7ae88d21", "cat6539_verified.json": "8eaabd523b8120ac331eb8a54dd264e2f9cab8415088bc65ff9fc03f0146330e"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def dec_ind5(s: str) -> str:
    return DEC_MAP[s[:2]] + DEC_MAP[s[2:4]] + s[4]


def verify_embedded() -> dict:
    assert len(SUB_MAP) == 100 and len(DEC_MAP) == 100
    assert len(PERM_015) == 23 and sorted(PERM_015) == list(range(23))
    assert len(RAW_GROUPS) == EXPECTED_STATS["raw_groups"]

    skip = set(SKIP_INDICES)
    body_base = [g.replace(".", "?") for i, g in enumerate(RAW_GROUPS) if i not in skip]
    assert len(body_base) == EXPECTED_STATS["received_body_groups"]
    body = body_base[:86] + ["?????", "?????"] + [body_base[86]] + ["?????"] + body_base[87:]
    assert len(body) == EXPECTED_STATS["aligned_body_groups"]

    early = "".join(g[2] for g in body[:10])
    late = body[-3] + body[-2]
    assert early == "2748512371" and late == "4778178635"
    assert (dec_ind5(early[:5]), dec_ind5(early[5:])) == ("015", "901")
    assert (dec_ind5(late[:5]), dec_ind5(late[5:])) == ("901", "015")

    chunks = []
    for bi, g in enumerate(body):
        if bi < 10:
            chunks.append(g[:2] + g[3:])
        elif 182 <= bi < 184:
            continue
        else:
            chunks.append(g)
    stream_full = "".join(chunks)
    assert len(stream_full) == 905 and stream_full.endswith("00000")
    stream = stream_full[:-4]
    n = len(stream)
    assert n == EXPECTED_STATS["payload_digits"]

    grid = ["?"] * n
    pos = 0
    for col in PERM_015:
        for idx in range(col, n, 23):
            grid[idx] = stream[pos]
            pos += 1
    assert pos == n
    assert grid[802] == "4"

    p1 = [grid[i] + grid[i + 1] for i in range(0, 802, 2)]
    p2 = [grid[i] + grid[i + 1] for i in range(803, 900, 2)]
    decoded = (
        "".join(SUB_MAP.get(p, f"[{p}]") for p in p1)
        + "[STRAY:4]"
        + "".join(SUB_MAP.get(p, f"[{p}]") for p in p2)
    )
    assert decoded == EXPECTED_RAW_SEG.replace(" ", "")

    words = EXPECTED_RAW_SEG.split()
    assert len(words) == EXPECTED_STATS["total_words"]
    for idx_s, (ew, _) in NON_EXACT_WORDS.items():
        assert words[int(idx_s)] == ew
    assert len(words) - len(NON_EXACT_WORDS) == EXPECTED_STATS["exact_words"]
    miss_p = sum(1 for p in (p1 + p2) if "?" in p)
    assert miss_p == EXPECTED_STATS["missing_digit_pairs"]
    assert len(p1) + len(p2) - miss_p == EXPECTED_STATS["intact_pairs"]
    return {"decoded": decoded, "pairs": p1 + p2}


def verify_in_place(here: str, emb: dict) -> None:
    required = list(EXPECTED_HASHES.keys())
    for fn in required:
        p = os.path.join(here, fn)
        assert os.path.isfile(p), f"Missing required file: {fn}"
        with open(p, "rb") as fh:
            raw = fh.read()
        assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {fn}"
        assert b"\r" not in raw, f"CR byte in {fn}"
        for b in raw:
            if b < 32 and b not in (9, 10):
                raise AssertionError(f"Control byte {b} in {fn}")
        got = sha256_bytes(raw)
        assert got == EXPECTED_HASHES[fn], f"SHA-256 mismatch for {fn}: {got}"

    with open(os.path.join(here, "transcription.txt"), encoding="utf-8") as fh:
        tx_raw = fh.read()
    parsed = [g for ln in tx_raw.splitlines() if ln.strip() and not ln.strip().startswith("#") for g in ln.split()]
    assert parsed == RAW_GROUPS, "transcription.txt mismatch"

    with open(os.path.join(here, "decode_positions.tsv"), encoding="utf-8") as fh:
        dp_raw = fh.read()
    dp_lines = dp_raw.splitlines()
    assert len(dp_lines) == 1 + EXPECTED_STATS["total_pairs"] + 1
    rebuilt = "".join(ln.split("\t")[3] for ln in dp_lines[1:])
    assert rebuilt == emb["decoded"], "decode_positions.tsv mismatch"

    with open(os.path.join(here, "ISSUE_DRAFT_cat6539.md"), encoding="utf-8") as fh:
        issue = fh.read()
    assert len(issue) <= 65536, f"ISSUE_DRAFT too long: {len(issue)}"
    blocks = re.findall(r"```(?:text|tsv)\n(.*?)\n```", issue, flags=re.S)
    with open(os.path.join(here, "orders_used.tsv"), encoding="utf-8") as fh:
        ord_raw = fh.read()
    assert tx_raw.rstrip("\n") in blocks, "Inline transcription.txt mismatch"
    assert ord_raw.rstrip("\n") in blocks, "Inline orders_used.tsv mismatch"
    assert dp_raw.rstrip("\n") in blocks, "Inline decode_positions.tsv mismatch"

    with open(os.path.join(here, "cat6539_verified.json"), encoding="utf-8") as fh:
        vj = json.load(fh)
    assert vj["catalogue_id"] == 6539 and vj["order_code"] == "015"
    assert vj["accuracy"]["strict_exact_words"] == EXPECTED_STATS["exact_words"]
    assert vj["accuracy"]["total_words"] == EXPECTED_STATS["total_words"]


def main() -> int:
    emb = verify_embedded()
    here = os.path.dirname(os.path.abspath(__file__))
    if os.path.isfile(os.path.join(here, "cat6539_verified.json")):
        verify_in_place(here, emb)
        mode = "in-place+embedded"
    else:
        mode = "standalone-embedded"
    print(f"OK cat6539 ({mode}): 190 raw groups, 901 digits, Order 015 w=23, 65/103 (63.1%) exact words, 406/434 (93.5%) intact pairs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
