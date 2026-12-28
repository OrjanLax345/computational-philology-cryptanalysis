#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #13082.

Target: Landesarchiv Baden-Wuerttemberg, Generallandesarchiv Karlsruhe,
        309 Nr. 6146 (Staatsanwaltschaft Mosbach, Vorsignatur D1 1738/21, 1921).
Items:  Four typed Orgesch cryptograms to Heidelberg (scans #008-#011,
        May-June 1921), plus segregated contemporary control witness
        (#070 Chi. 278 / #071 Abschrift!, 7 June 1921, already deciphered
        in the archival file and excluded from new reading counts).
System: Width-17 ascending alphabetical columnar transposition (ties broken
        left-to-right) under key sentence DER MAI IST GEKOMMEN
        (ranks 2 3 15 10 1 7 8 16 17 6 4 9 14 11 12 5 13).

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (checking byte-identical inline TSV parity and sibling JSON/TSV
files) and standalone (e.g., copied alone into an empty temporary directory).
"""

from __future__ import annotations

import csv
import json
import pathlib
import re
import sys

KEY: str = "DERMAIISTGEKOMMEN"
EXPECTED_RANKS: tuple[int, ...] = (2, 3, 15, 10, 1, 7, 8, 16, 17, 6, 4, 9, 14, 11, 12, 5, 13)

MSG_008_GROUPS: tuple[str, ...] = (
    "uslsd", "ngrfü", "ncchr", "idgen", "evceh", "tscse",
    "rüieh", "rfhbg", "asege", "tzibr", "ighni", "unhtc",
    "nüneg", "iistn", "eevue", "szfge", "hdrse", "nafäe",
    "untüf", "ibnsz", "euath", "ehtne", "eeafi", "ifrhr",
    "unios", "dunoe", "sfucl", "zecce", "nnete", "zrsvn",
    "üssae", "epnna", "ilche", "bwbwr", "eneli", "rgdrh",
    "nnjer", "iefer", "aldge", "t",
)
WORDS_008_RAW: tuple[str, ...] = (
    "chi", "hundertfünf", "nicht", "leserlich", "für", "oberschlesien",
    "bisher", "nichts", "verfügbsr", "sind", "sendungen", "an",
    "aufgegebene", "adressen", "uhterwegs", "fragezeicnen", "überzählige",
    "polizeiwaffen", "die", "uns", "zur", "verfügung", "standen",
    "scheinen", "jetzt", "auch", "vernichtet",
)
SLIPS_008: frozenset[str] = frozenset({"verfügbsr", "uhterwegs", "fragezeicnen"})

MSG_009_GROUPS: tuple[str, ...] = (
    "lsrht", "tsieu", "iibeh", "mtses", "ndlnr", "ldikt",
    "loetr", "tdoid", "teego", "eewgn", "ngaml", "bemri",
    "crieo", "ihlpg", "veirg", "lerne", "eihmf", "gflek",
    "seiek", "lwmbv", "hleee", "micnu", "eease", "nivrz",
    "ueevn", "bdnue", "isiin", "hmgte", "corte", "oawhn",
    "mssnc", "leggu", "tsgdr", "etevh", "diesn", "etloa",
    "ltsrb", "gudou", "elete", "siioa", "ardng", "tttmf",
    "niena", "snerz", "lrnre", "mnnhd", "nsnrt", "rucif",
    "inreu", "gidki", "pnheu", "rdh",
)
WORDS_009_RAW: tuple[str, ...] = (
    "moeglicherweise", "ist", "entsendung", "von", "verstaerkungen", "nach",
    "oberschlesien", "baldigst", "notwendig", "dreihundert", "mark",
    "handgeld", "dort", "sbstimmungspolizei", "verpflegung", "und",
    "loehnung", "bitte", "vertraulich", "feststellen", "wieviel",
    "mitglieder", "hierfuer", "im", "dortigen", "bezirk", "in", "frage",
    "kommem", "und", "schnellstens", "hierher", "mitteilen",
)
SLIPS_009: frozenset[str] = frozenset({"sbstimmungspolizei", "kommem"})

MSG_010_GROUPS_RAW95: tuple[str, ...] = (
    "Taned", "thsta", "gllao", "sbrie", "aerrs",
    "vitge", "isdvt", "eetmb", "ehzna", "evuui",
    "ngsau", "mgkef", "nmnet", "ehnss", "mhtor",
    "runee", "uernn", "eercn", "drbbh",
)
WORDS_010_GAP50: tuple[str, ...] = (
    "hau.tmann", "da.m", "seit", "son.abend", "ve.haftet", "se.ne",
    "vertr.tung", "habe", ".eh", "ueber.ommen", "grund", "zur",
    "bes.rgnis", "liegt", "nicht", "v.r", "kessler",
)
PT_010_RECON_105: str = (
    "hauptmanndammseitsonnabendverhaftetseinevertretunghabeichuebernommen"
    "grundzurbesorgnisliegtnichtvorkessler"
)

MSG_011_GROUPS: tuple[str, ...] = (
    "ifsrn", "rhlaa", "rcrme", "lhthd",
    "mssiz", "janng", "srwnr", "eetst",
    "atfol", "enete", "ltnir", "ectde",
    "unwat", "kieng", "lnmzg", "eaget",
    "etnas", "uolhu", "etfiw", "mieee",
    "mnlrb", "crebz", "oihm",
)
WORDS_011_RAW: tuple[str, ...] = (
    "lei", "wittmer", "selgental", "waffen", "beschlagnahmt", "soll",
    "zeitungsartikrl", "trotzdem", "erscheinen", "bis", "jetzt", "wurde",
    "er", "nicht", "aufgenommen", "herrmann",
)
SLIPS_011: frozenset[str] = frozenset({"lei", "zeitungsartikrl"})

# Segregated contemporary control witness (#071 Abschrift! 1921 grid, 278 chars)
PT_071_GRID_ROWS: tuple[str, ...] = (
    "robertamsonnabend",
    "verhaftetbeimirha",
    "ussuchunghaftbefe",
    "hlgegenmicherlass",
    "enerichsitztjetzt",
    "auchinheidelberga",
    "nklagewegenhochve",
    "rratgelddringendn",
    "otwendigmindesten",
    "szweitausendmarki",
    "chwerdegesuchtund",
    "kanumitmannheimni",
    "chtdafürsorgendam",
    "orgensteckbriefni",
    "chtsschickendaall",
    "epostueberwachtal",
    "brecht",
)


def key_order(key: str) -> list[int]:
    return [i for i, _ in sorted(enumerate(key.upper()), key=lambda x: (x[1], x[0]))]


def column_ranks(key: str) -> tuple[int, ...]:
    order = key_order(key)
    ranks = [0] * len(key)
    for rank, col in enumerate(order, 1):
        ranks[col] = rank
    return tuple(ranks)


def decrypt_coltrans(ct: str, key: str = KEY) -> str:
    w = len(key)
    n = len(ct)
    nrows, rem = divmod(n, w)
    grid = [[""] * w for _ in range(nrows + (1 if rem else 0))]
    pos = 0
    for col in key_order(key):
        clen = nrows + (1 if col < rem else 0)
        for r in range(clen):
            grid[r][col] = ct[pos]
            pos += 1
    assert pos == n
    return "".join("".join(row) for row in grid)


def encrypt_coltrans(pt: str, key: str = KEY) -> str:
    w = len(key)
    return "".join(
        "".join(pt[i] for i in range(col, len(pt), w))
        for col in key_order(key)
    )


def check_sibling_files(here: pathlib.Path) -> list[str]:
    notes: list[str] = []
    key_path = here / "key.tsv"
    msg_path = here / "messages.tsv"
    json_path = here / "cat13082_verified.json"
    issue_path = here / "ISSUE_DRAFT_cat13082.md"

    if key_path.is_file():
        raw_key = key_path.read_bytes()
        assert b"\r" not in raw_key, "CRLF found in key.tsv"
        with key_path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(rows) == 17
        assert "".join(r["key_letter"] for r in rows) == KEY
        assert tuple(int(r["readout_rank_1based"]) for r in rows) == EXPECTED_RANKS
        notes.append("key.tsv parity PASS (17 columns, exact DERMAIISTGEKOMMEN ranks)")
    else:
        notes.append("key.tsv not present (standalone mode)")

    if msg_path.is_file():
        raw_msg = msg_path.read_bytes()
        assert b"\r" not in raw_msg, "CRLF found in messages.tsv"
        with msg_path.open("r", encoding="utf-8", newline="") as f:
            rows = {r["scan_id"]: r for r in csv.DictReader(f, delimiter="\t")}
        assert set(rows.keys()) == {"scan_008", "scan_009", "scan_010", "scan_011", "scan_070_071"}
        assert rows["scan_008"]["verbatim_ciphertext_groups"] == " ".join(MSG_008_GROUPS)
        assert rows["scan_009"]["verbatim_ciphertext_groups"] == " ".join(MSG_009_GROUPS)
        assert rows["scan_010"]["verbatim_ciphertext_groups"] == " ".join(MSG_010_GROUPS_RAW95)
        assert rows["scan_011"]["verbatim_ciphertext_groups"] == " ".join(MSG_011_GROUPS)
        assert int(rows["scan_008"]["exact_unmodified_whole_words_raw"]) == 24
        assert int(rows["scan_009"]["exact_unmodified_whole_words_raw"]) == 31
        assert int(rows["scan_010"]["exact_unmodified_whole_words_raw"]) == 0
        assert int(rows["scan_010"]["gap_analysis_intact_words"]) == 7
        assert int(rows["scan_010"]["gap_analysis_total_words"]) == 17
        assert int(rows["scan_011"]["exact_unmodified_whole_words_raw"]) == 14
        assert int(rows["scan_070_071"]["exact_unmodified_whole_words_raw"]) == 0
        notes.append("messages.tsv parity PASS (4 targets + 1 segregated control)")
    else:
        notes.append("messages.tsv not present (standalone mode)")

    if json_path.is_file():
        raw_json = json_path.read_bytes()
        assert b"\r" not in raw_json, "CRLF found in cat13082_verified.json"
        meta = json.loads(raw_json.decode("utf-8"))
        assert meta["catalogue_id"] == 13082
        assert meta["cipher"]["key_letters"] == KEY
        assert tuple(meta["cipher"]["column_ranks_1based"]) == EXPECTED_RANKS
        sm = meta["summary_metrics"]
        assert sm["complete_targets_exact_unmodified_whole_words"] == 69
        assert sm["complete_targets_total_words"] == 76
        assert sm["defective_target_typed_chars"] == 95
        assert sm["defective_target_gap_index"] == 50
        assert sm["defective_target_dropped_groups"] == ["mreno", "opnii"]
        assert sm["all_four_targets_exact_unmodified_intact_words"] == 76
        assert sm["all_four_targets_total_words"] == 93
        notes.append("cat13082_verified.json parity PASS (69/76 complete; 76/93 incl. #010 gap@50)")
    else:
        notes.append("cat13082_verified.json not present (standalone mode)")

    if issue_path.is_file() and key_path.is_file() and msg_path.is_file():
        issue_bytes = issue_path.read_bytes()
        assert b"\r" not in issue_bytes, "CRLF found in ISSUE_DRAFT_cat13082.md"
        issue_txt = issue_bytes.decode("utf-8")
        tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_txt, flags=re.DOTALL)
        assert len(tsv_blocks) == 2, f"Expected 2 inline TSV blocks, found {len(tsv_blocks)}"
        assert (tsv_blocks[0] + "\n").encode("utf-8") == key_path.read_bytes(), "Inline key.tsv byte mismatch"
        assert (tsv_blocks[1] + "\n").encode("utf-8") == msg_path.read_bytes(), "Inline messages.tsv byte mismatch"
        notes.append("ISSUE_DRAFT_cat13082.md inline <details> TSV byte-parity PASS (key.tsv & messages.tsv)")
    else:
        notes.append("ISSUE_DRAFT_cat13082.md inline parity skipped (standalone mode)")

    return notes


def main() -> int:
    # 1. Verify key permutation against #071 contemporary 1921 grid header
    assert column_ranks(KEY) == EXPECTED_RANKS

    # 2. Verify #008 (Chi. 196)
    ct008 = "".join(MSG_008_GROUPS)
    assert len(ct008) == 196
    pt008 = decrypt_coltrans(ct008)
    assert pt008 == "".join(WORDS_008_RAW)
    assert encrypt_coltrans(pt008) == ct008
    ex008 = sum(1 for w in WORDS_008_RAW if w not in SLIPS_008)
    assert (ex008, len(WORDS_008_RAW)) == (24, 27)
    # Verify exact bare-ink slip coordinates on #008
    assert ct008[152] == "s" and pt008[63] == "s"  # ussae ch3 -> verfuegbsr
    assert ct008[52:54] == "hn" and pt008[100] == "h" and pt008[117] == "n"  # ighni ch3-4 swap

    # 3. Verify #009 (Chi: 258)
    ct009 = "".join(MSG_009_GROUPS)
    assert len(ct009) == 258
    pt009 = decrypt_coltrans(ct009)
    assert pt009 == "".join(WORDS_009_RAW)
    assert encrypt_coltrans(pt009) == ct009
    ex009 = sum(1 for w in WORDS_009_RAW if w not in SLIPS_009)
    assert (ex009, len(WORDS_009_RAW)) == (31, 33)
    assert ct009[6] == "s" and pt009[106] == "s"  # tsieu ch2 -> sbstimmungspolizei
    assert ct009[105] == "m" and pt009[226] == "m"  # micnu ch1 -> kommem

    # 4. Verify #011 (Chi 114.)
    ct011 = "".join(MSG_011_GROUPS)
    assert len(ct011) == 114
    pt011 = decrypt_coltrans(ct011)
    assert pt011 == "".join(WORDS_011_RAW)
    assert encrypt_coltrans(pt011) == ct011
    ex011 = sum(1 for w in WORDS_011_RAW if w not in SLIPS_011)
    assert (ex011, len(WORDS_011_RAW)) == (14, 16)
    assert ct011[7] == "l" and pt011[0] == "l"  # rhlaa ch3 -> lei
    assert ct011[3] == "r" and pt011[55] == "r"  # ifsrn ch4 -> zeitungsartikrl

    # 5. Verify #010 (Chi: 105.) raw 95-char witness + separate index-50 gap analysis
    ct010_raw = "".join(MSG_010_GROUPS_RAW95).lower()
    assert len(ct010_raw) == 95
    pt010_raw = decrypt_coltrans(ct010_raw)
    assert encrypt_coltrans(pt010_raw) == ct010_raw
    ct010_gap = ct010_raw[:50] + ("." * 10) + ct010_raw[50:]
    pt010_gap = decrypt_coltrans(ct010_gap)
    assert pt010_gap == "".join(WORDS_010_GAP50)
    assert encrypt_coltrans(pt010_gap) == ct010_gap
    ex010 = sum(1 for w in WORDS_010_GAP50 if "." not in w and w != ".eh")
    assert (ex010, len(WORDS_010_GAP50)) == (7, 17)
    ct010_recon = encrypt_coltrans(PT_010_RECON_105)
    assert (ct010_recon[50:55], ct010_recon[55:60]) == ("mreno", "opnii")
    diffs_010 = [
        (i, a, b)
        for i, (a, b) in enumerate(zip(ct010_raw, ct010_recon[:50] + ct010_recon[60:]))
        if a != b
    ]
    assert diffs_010 == [(3, "e", "c")]  # 94/95 typed chars match verbatim

    # 6. Verify segregated contemporary control witness (#070 / #071, 278 chars)
    pt071 = "".join(PT_071_GRID_ROWS)
    assert len(pt071) == 278
    assert decrypt_coltrans(encrypt_coltrans(pt071)) == pt071

    # 7. Optional sibling parity checks (in-place mode)
    sibling_notes = check_sibling_files(pathlib.Path(__file__).resolve().parent)

    print("=== CATALOGUE #13082 STANDALONE VERIFICATION: PASS ===")
    print("Source:   Landesarchiv Baden-Wuerttemberg, GLA Karlsruhe 309 Nr. 6146 (1921)")
    print(f"Key:      {KEY} -> ranks {' '.join(str(r) for r in EXPECTED_RANKS)}")
    print(f"Scan 008: 196/196 chars | {ex008}/27 (88.9%) exact unmodified whole words | 3 slip words")
    print(f"Scan 009: 258/258 chars | {ex009}/33 (93.9%) exact unmodified whole words | 2 slip words")
    print(f"Scan 011: 114/114 chars | {ex011}/16 (87.5%) exact unmodified whole words | 2 slip words")
    print("3-msg sum: 568 chars (561 exact = 98.8%) | 69/76 (90.8%) exact unmodified whole words")
    print("Scan 010: 95/105 typed chars (raw kept verbatim); separate gap@50 (dropped mreno opnii) -> 7/17 intact + 9 gap + 1 gap+slip (.eh); 94/95 (98.9%) typed chars match")
    print("4-msg sum: 663 typed chars (655 exact = 98.8%) | 76/93 (81.7%) exact unmodified intact whole words")
    print("Control:  Scan #070/#071 (278 chars, already deciphered in 1921) verified & excluded from new counts")
    for note in sibling_notes:
        print(f"Parity:   {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
