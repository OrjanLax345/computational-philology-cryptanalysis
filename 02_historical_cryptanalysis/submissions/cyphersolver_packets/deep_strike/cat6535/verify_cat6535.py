#!/usr/bin/env python3
"""Standalone read-only verifier for Catalogue #6535 (SWET Nr 406, 20 May 1921).

Runs with Python 3 stdlib only under `python -W error -B verify_cat6535.py`:
  - Standalone (copied alone into an empty temp directory): replays the full
    embedded bare-ink transcription on the frozen targets/swet1921/key.tsv
    substitution table, decimal.txt indicator map, and 20-column Order 073a,
    verifying exact indicator unpacking, column lengths, raw unedited decode,
    strict unmodified whole-word accuracy (32/47), and intact-pair counts.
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
PERM_073A = [0, 10, 4, 6, 14, 2, 12, 9, 8, 3, 13, 15, 1, 11, 16, 5, 17, 18, 19, 7]
RAW_GROUPS = ["80626", "94104", "09904", "93101", "99173", "13208", "07124", "89014", "39504", "43006", "52725", "04028", "90443", "62492", "43441", "10190", "07594", "47733", "13023", "31016", "64929", "275.0", "34314", "09924", "98731", "00025", "81993", "43043", "74977", "75840", "40044", "83344", "66569", "18843", "63244", "97969", "2.280", "47709", "18298", "25127", "48782", "11712", "475", "72071", "7549", "71811", "57535", "74710", "97160", "34991", "57383", "00050", "51217", "20611", "14812", "32313", "72647", "83307", "13892", "38733", "87211", "87419", "05075", "67387", "77107", "10873", "57537", "24582", "64157", "57131", "78475", "90486", "30496", "47314", "19298", "37281", "1899", "0075", "38259", "73413", "23739", "55772", "08158", "40906", "92963", "30000"]
SKIP_INDICES = [0, 25, 51, 77]
MASK_SHORT = {"21": "275?0", "36": "2?280", "42": "475??", "44": "7549?", "76": "1899?"}
NON_EXACT_WORDS = {"1": ["пр[0?]нять", "missing_digit"], "4": ["внешкарг", "morse_slip"], "10": ["оспвеявляя", "morse_garble"], "12": ["сел", "morse_slip"], "14": ["тор[?5]тделом", "missing_digit"], "15": ["совнаипиза", "morse_slip"], "21": ["хорошв", "morse_slip"], "24": ["птьдседатель", "morse_slip"], "25": ["совнар[8?]за", "missing_digit"], "28": ["в[4?]ду", "missing_digit"], "29": ["большви", "morse_slip"], "30": ["нуждсе", "morse_slip"], "32": ["персонаш", "morse_slip"], "37": ["сообщи[?9]", "missing_digit"], "46": ["ствмоня[3?]в", "morse_slip+missing_digit"]}
EXPECTED_RAW_SEG = "просит пр[0?]нять на службу внешкарг берлин инженер гинис лев петрович оспвеявляя что сел заведующим тор[?5]тделом совнаипиза в баку и что его хорошв знает бывшии птьдседатель совнар[8?]за баку соловьев. в[4?]ду большви нуждсе в персонаш прошу проверить и срочно сообщи[?9] могу ли взять гиниса инженером во внешторг берлин ствмоня[3?]в"
EXPECTED_STATS = {"raw_groups": 86, "body_groups": 82, "payload_digits": 386, "total_pairs": 193, "missing_digit_pairs": 6, "intact_pairs": 187, "exact_intact_pairs": 174, "exact_words": 32, "total_words": 47, "exact_intact_chars": 246, "intact_chars": 266}
EXPECTED_HASHES = {"transcription.txt": "2952815662feadb7b76ffa5e2803f97433379b20bdacffa13244d07e7a12ef0a", "orders_used.tsv": "8b337338596b86884f0a23d26b5492630bc45beb59202fedc82fbb7932ca9f55", "decode_positions.tsv": "3fffbb741315f1d79ab5126fee8e21686a611c030f7166f3eea05b21942700b8", "REPORT_cat6535.md": "7a32e06c97152b9f872fdecac86f34bd9aab151be57e3d41e1aecdca8429ddc8", "ISSUE_DRAFT_cat6535.md": "55e18dc714b8e54396b149344c095339dec4f45851bb64dc1ca2fe49d3a854d5", "LICENSE": "dee446e04a4e82fadcd773d4bf1d1731d70858fc5cbce1af6739f2bff77e80cd", "cat6535_verified.json": "ca7fdd123533879709a1d41c17ac438c11d049834e757b86d67a067fc859edbc"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def dec_ind5(s: str) -> str:
    return DEC_MAP[s[:2]] + DEC_MAP[s[2:4]] + s[4]


def verify_embedded() -> dict:
    assert len(SUB_MAP) == 100 and len(DEC_MAP) == 100
    assert len(PERM_073A) == 20 and sorted(PERM_073A) == list(range(20))
    assert len(RAW_GROUPS) == EXPECTED_STATS["raw_groups"]

    skip = set(SKIP_INDICES)
    body = [MASK_SHORT.get(str(i), g) for i, g in enumerate(RAW_GROUPS) if i not in skip]
    assert len(body) == EXPECTED_STATS["body_groups"]

    early = "".join(g[2] for g in body[:10])
    late = body[-3] + body[-2]
    assert early == "1911210507" and late == "4090692963"
    assert (dec_ind5(early[:5]), dec_ind5(early[5:])) == ("072", "387")
    assert (dec_ind5(late[:5]), dec_ind5(late[5:])) == ("386", "073")

    chunks = []
    for bi, g in enumerate(body):
        if bi < 10:
            chunks.append(g[:2] + g[3:])
        elif 79 <= bi < 81:
            continue
        else:
            chunks.append(g)
    stream_full = "".join(chunks)
    assert len(stream_full) == 390 and stream_full.endswith("0000")
    stream = stream_full[:-4]
    n = len(stream)
    assert n == EXPECTED_STATS["payload_digits"]

    grid = ["?"] * n
    pos = 0
    for col in PERM_073A:
        for idx in range(col, n, 20):
            grid[idx] = stream[pos]
            pos += 1
    assert pos == n

    pairs = [grid[2 * i] + grid[2 * i + 1] for i in range(n // 2)]
    decoded = "".join(SUB_MAP.get(p, f"[{p}]") for p in pairs)
    assert decoded == EXPECTED_RAW_SEG.replace(" ", "")

    words = EXPECTED_RAW_SEG.split()
    assert len(words) == EXPECTED_STATS["total_words"]
    for idx_s, (ew, _) in NON_EXACT_WORDS.items():
        assert words[int(idx_s)] == ew
    assert len(words) - len(NON_EXACT_WORDS) == EXPECTED_STATS["exact_words"]
    miss_p = sum(1 for p in pairs if "?" in p)
    assert miss_p == EXPECTED_STATS["missing_digit_pairs"]
    assert len(pairs) - miss_p == EXPECTED_STATS["intact_pairs"]
    return {"decoded": decoded, "pairs": pairs}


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

    # Verify transcription.txt parses to exact RAW_GROUPS
    with open(os.path.join(here, "transcription.txt"), encoding="utf-8") as fh:
        tx_raw = fh.read()
    parsed = [g for ln in tx_raw.splitlines() if ln.strip() and not ln.strip().startswith("#") for g in ln.split()]
    assert parsed == RAW_GROUPS, "transcription.txt mismatch"

    # Verify decode_positions.tsv row count, parity, and exact intact pair/char metrics
    with open(os.path.join(here, "decode_positions.tsv"), encoding="utf-8") as fh:
        dp_raw = fh.read()
    dp_lines = dp_raw.splitlines()
    assert len(dp_lines) == 1 + EXPECTED_STATS["total_pairs"]
    dp_rows = [ln.split("\t") for ln in dp_lines[1:]]
    rebuilt = "".join(r[3] for r in dp_rows)
    assert rebuilt == emb["decoded"], "decode_positions.tsv mismatch"
    intact_rows = [r for r in dp_rows if not r[6].startswith("missing_digit")]
    ok_rows = [r for r in intact_rows if r[6] == "ok"]
    assert len(intact_rows) == EXPECTED_STATS["intact_pairs"], "intact_pairs mismatch"
    assert len(ok_rows) == EXPECTED_STATS["exact_intact_pairs"], "exact_intact_pairs mismatch"
    assert sum(len(r[3]) for r in intact_rows) == EXPECTED_STATS["intact_chars"], "intact_chars mismatch"
    assert sum(len(r[3]) for r in ok_rows) == EXPECTED_STATS["exact_intact_chars"], "exact_intact_chars mismatch"

    # Verify ISSUE_DRAFT_cat6535.md length & byte-identical inline <details> blocks
    with open(os.path.join(here, "ISSUE_DRAFT_cat6535.md"), encoding="utf-8") as fh:
        issue = fh.read()
    assert len(issue) <= 65536, f"ISSUE_DRAFT too long: {len(issue)}"
    blocks = re.findall(r"```(?:text|tsv)\n(.*?)\n```", issue, flags=re.S)
    with open(os.path.join(here, "orders_used.tsv"), encoding="utf-8") as fh:
        ord_raw = fh.read()
    assert tx_raw.rstrip("\n") in blocks, "Inline transcription.txt mismatch"
    assert ord_raw.rstrip("\n") in blocks, "Inline orders_used.tsv mismatch"
    assert dp_raw.rstrip("\n") in blocks, "Inline decode_positions.tsv mismatch"

    # Verify verified.json parity
    with open(os.path.join(here, "cat6535_verified.json"), encoding="utf-8") as fh:
        vj = json.load(fh)
    assert vj["catalogue_id"] == 6535 and vj["order_code"] == "073a"
    assert vj["accuracy"]["strict_exact_words"] == EXPECTED_STATS["exact_words"]
    assert vj["accuracy"]["total_words"] == EXPECTED_STATS["total_words"]
    assert vj["accuracy"]["exact_intact_pairs"] == EXPECTED_STATS["exact_intact_pairs"]
    assert vj["accuracy"]["intact_pairs"] == EXPECTED_STATS["intact_pairs"]
    assert vj["accuracy"]["exact_intact_chars"] == EXPECTED_STATS["exact_intact_chars"]
    assert vj["accuracy"]["intact_chars"] == EXPECTED_STATS["intact_chars"]


def main() -> int:
    emb = verify_embedded()
    here = os.path.dirname(os.path.abspath(__file__))
    if os.path.isfile(os.path.join(here, "cat6535_verified.json")):
        verify_in_place(here, emb)
        mode = "in-place+embedded"
    else:
        mode = "standalone-embedded"
    print(f"OK cat6535 ({mode}): 86 raw groups, 386 digits, Order 073a w=20, 32/47 (68.1%) exact words, 174/187 (93.0%) intact pairs, 246/266 (92.5%) intact chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
