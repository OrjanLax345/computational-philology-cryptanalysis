#!/usr/bin/env python3
"""Standalone read-only verifier for BnF fr. 3255, f. 85r-v (Matignon's Cipher-1).

Runs with Python 3 stdlib only under `python -W error -B verify_matignon_f85.py`:
  - In-place (packet directory): verifies key.tsv, tokens.tsv,
    matignon_f85_verified.json, REPORT_matignon_f85.md, ISSUE_DRAFT_matignon_f85.md
    inline <details> byte-parity (<= 65,536 chars), LICENSE, pure LF endings,
    0 BOM/control chars, 0 zero-occurrence key entries, exact raw & repaired counts,
    exact attestation split, deterministic raw and editorial decode, and SHA-256
    checksums for all 6 packet files.
  - Standalone (copied alone into an empty temp directory): runs full deterministic
    self-check of the embedded 457-token bare-ink stream, 54-entry active key table,
    exact raw/editorial decode parity, and new homophone checks (o_h=h, pi_g=g, 4o=ff).
"""
from collections import Counter
import csv
import hashlib
import json
import os
import re
import sys

EMBEDDED_KEY = [["4h", "a", "letter"], ["dc", "a", "letter"], ["car", "a", "letter"], ["9", "b", "letter"], ["c", "c", "letter"], ["dia", "d", "letter"], ["T", "d", "letter"], ["E", "e", "letter"], ["5", "e", "letter"], ["A", "e", "letter"], ["Y", "f", "letter"], ["4o", "ff", "digraph"], ["4", "g", "letter"], ["pi_g", "g", "letter"], ["o_h", "h", "letter"], ["7", "i", "letter"], ["y", "i", "letter"], ["iT", "i", "letter"], ["Z", "i", "letter"], ["hh", "l", "letter"], ["w", "l", "letter"], ["lp", "ll", "digraph"], ["8", "m", "letter"], ["I", "m", "letter"], ["lam", "m", "letter"], ["3d", "n", "letter"], ["sl", "n", "letter"], ["sat", "o", "letter"], ["sp", "o", "letter"], ["6b", "p", "letter"], ["ls", "p", "letter"], ["gam", "q", "letter"], ["f", "r", "letter"], ["inf", "r", "letter"], ["oo", "s", "letter"], ["Om", "s", "letter"], ["mu", "t", "letter"], ["N", "t", "letter"], ["3", "u", "letter"], ["X", "u", "letter"], ["xk", "x", "letter"], ["a", "y", "letter"], ["QUE", "que", "nomenclator"], ["VOUS", "uous", "nomenclator"], ["NAV", "de nauarre", "nomenclator"], ["co_null", "", "null"], ["ss_null", "", "null"], ["qls_null", "", "null"], ["hh_null", "", "null"], ["67_null", "", "null"], ["f8_null", "", "null"], ["U_null", "", "null"], ["t_null", "", "null"], ["ox_null", "", "null"]]
EMBEDDED_LINES = {"1": ["co_null", "ss_null", "qls_null", "7", "E", "3", "sp", "X", "oo", "dc", "y", "E", "Om", "c", "f", "7", "c", "mu", "T", "E", "hh", "E", "3d", "mu", "f", "E", "sl", "6b", "f", "7", "sl", "oo", "E"], "2": ["dia", "E", "ls", "E", "inf", "7", "4", "3", "E", "X", "xk", "hh_null", "67_null", "7", "dc", "a", "T", "E", "6b", "3", "7", "oo", "5", "Om", "mu", "E", "ls", "f", "y", "E"], "3": ["T", "E", "sl", "E", "3d", "sp", "lam", "E", "f", "hh", "E", "Om", "6b", "E", "f", "oo", "sp", "sl", "4h", "pi_g", "5", "Om", "dc", "4o", "7", "sl"], "4": ["dia", "5", "sl", "5", "f", "7", "E", "3d", "4", "dc", "Om", "mu", "E", "f", "|", "7", "E", "X", "sp", "3", "oo", "4h", "3", "sp", "7", "oo", "dia", "E", "Om", "7", "dc"], "5": ["E", "Om", "c", "f", "7", "c", "mu", "E", "mu", "sl", "dc", "y", "T", "E", "3", "f8_null", "dc", "3", "hh", "mu", "f", "E", "8", "E", "3d", "mu", "7", "E", "c", "f", "7", "3", "sp", "7", "oo"], "6": ["gam", "3", "7", "hh", "E", "oo", "mu", "sp", "7", "N", "f", "E", "gam", "3", "7", "oo", "dia", "5", "c", "sp", "sl", "T", "3", "y", "f", "E", "hh", "E"], "7": ["Y", "dc", "7", "c", "N", "Om", "E", "c", "f", "E", "mu", "E", "8", "5", "sl", "N", "iT", "E", "oo", "N", "7", "8", "E", "QUE", "c", "E", "sl", "5", "oo", "N"], "8": ["6b", "dc", "oo", "c", "o_h", "sp", "Om", "E", "ls", "f", "5", "oo", "N", "A", "sp", "sl", "8", "4h", "T", "7", "c", "mu", "QUE", "U_null", "t_null"], "9": ["I", "sp", "sl", "8", "7", "E", "3", "inf", "T", "4h", "3", "9", "E", "mu", "5", "f", "inf", "E", "dc", "hh", "4h", "oo", "c", "o_h", "E", "gam", "3", "E", "hh", "gam", "X", "5"], "10": ["6b", "dc", "inf", "sp", "lp", "E", "dia", "E", "Om", "E", "f", "3", "7", "inf", "hh", "E", "f", "sp", "y", "NAV", "E", "mu", "gam", "3", "E", "sp", "sl"], "11": ["w", "E", "3", "E", "X", "hh", "mu", "Om", "sp", "8", "8", "E", "f", "dia", "5", "oo", "dc", "6b", "4h", "f", "sp", "lp", "E", "67_null", "co_null", "c", "E", "oo", "N"], "12": ["c", "o_h", "sat", "oo", "E", "9", "7", "E", "sl", "T", "E", "hh", "7", "c", "dc", "N", "E", "car", "N", "sp", "3", "c", "o_h", "E", "8", "dc", "7", "oo", "7", "E", "VOUS"], "13": ["T", "sp", "sl", "3d", "E", "4h", "dia", "3", "iT", "oo", "dia", "E", "mu", "sp", "3", "N", "ox_null", "qls_null", "c", "dc", "f", "T", "y", "c", "Z", "dc", "6b", "E", "3"], "14": ["T", "E", "7", "sp", "3", "f", "Om", "hh", "E", "T", "Z", "c", "mu", "dia", "4h", "3", "9", "E", "mu", "5", "f", "inf", "E", "Om", "E", "f", "4h", "f", "E", "c", "o_h", "E", "f", "c", "o_h", "E"], "15": ["ls", "sp", "3", "f", "oo", "c", "dc", "3", "sp", "7", "f", "Om", "7", "hh", "c", "sp", "sl", "N", "7", "sl", "3", "E", "5", "sl", "c", "E", "oo", "N", "E"], "16": ["3", "sp", "hh", "X", "sl", "N", "E"]}
EMBEDDED_SLIPS = {"1:27": ["", "[DEL]"], "9:4": ["oo", "s"], "12:24": ["E+f", "er"]}
EXPECTED_RAW_SEG = "ie uous ai escrict de lentrenprinse de perigueux iay depuis este prie de ne nomer les personages affin de ne rien gaster ie uous auois desia escrict et nai deu aultrement iecriuois quil estoit requis de conduire le faict secretement iestime que ce nest pas chose preste on ma dict que monmieur daubeterre a lasche quelque parolle de seruir le roi de nauarre et que on le ueult sommer de sa parolle cest chose bien delicate a touche mais ie uous donne aduis de tout car dici a peu de iours ledict daubeterre sera recherche pour scauoir sil continue en ceste uolunte"
EXPECTED_ED_NOSPACE = "ieuousaiescrictdelentreprinsedeperigueuxiaydepuisestepriedenenomerlespersonagesaffindeneriengasterieuousauoisdesiaescrictetnaideuaultrementiecriuoisquilestoitrequisdeconduirelefaictsecretementiestimequecenestpaschosepresteonmadictquemonsieurdaubeterrealaschequelqueparolledeseruirleroidenauarreetqueonleueultsommerdesaparollecestchosebiendelicateatouchermaisieuousdonneaduisdetoutcardiciapeudeioursledictdaubeterreserarecherchepourscauoirsilcontinueencesteuolunte"
EXPECTED_STATS = {"total_tokens": 457, "null_tokens": 12, "non_null_tokens": 445, "active_key_entries": 54, "attested_ge_2x": 35, "attested_1x_singletons": 19, "zero_occurrence_entries": 0, "exact_words": 99, "total_words": 102, "slip_words": 3, "raw_chars_nospace": 463, "exact_raw_chars": 461, "ed_chars_nospace": 463}
EXPECTED_HASHES = {"key.tsv": "49ebe1fe3df2d97bdcf7cd0345895dc1747fa1f819fac5ceaf3f83a66108730e", "tokens.tsv": "0fc749bef91ec8227bb251860bfc6b00ecf3881c8463dbefbaa5b788d1a845ca", "matignon_f85_verified.json": "e96c3b91ced74a2ccfe83803f7e79746e0b6ed90b4bb4f0b8534f10d6d3da639", "LICENSE": "930af794fd7bedb3b6946bfeae5082648fca896566b9738d11abd4ef803be255", "REPORT_matignon_f85.md": "c9d816840a1a1b94b5d49f29b98f6cb1fa8bd89004e4e085472fdb9d06cf355b", "ISSUE_DRAFT_matignon_f85.md": "520d41ca1f65515d9f724dd77d21615233325541924a8dab4f5948f8c20a3de8"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_embedded() -> dict:
    key_map = {sym: (val, cat) for sym, val, cat in EMBEDDED_KEY}
    assert len(key_map) == len(EMBEDDED_KEY), "Duplicate key symbol"
    counts = Counter()
    raw_chunks = []
    ed_chunks = []
    total_toks = 0
    null_toks = 0
    for ln_i in range(1, 17):
        pos = 0
        for item in EMBEDDED_LINES[str(ln_i)]:
            if item == "|":
                continue
            pos += 1
            total_toks += 1
            assert item in key_map, f"Missing key for {item}"
            val, cat = key_map[item]
            counts[item] += 1
            if cat == "null":
                null_toks += 1
            raw_chunks.append(val)
            skey = f"{ln_i}:{pos}"
            if skey in EMBEDDED_SLIPS:
                _, ed_dec = EMBEDDED_SLIPS[skey]
                ed_chunks.append("" if ed_dec in ("[NULL]", "[DEL]") else ed_dec)
            else:
                ed_chunks.append(val)

    zeros = [sym for sym, _, _ in EMBEDDED_KEY if counts[sym] == 0]
    assert not zeros, f"Zero-occurrence entries: {zeros}"
    ge2 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] >= 2)
    s1 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] == 1)
    assert total_toks == EXPECTED_STATS["total_tokens"]
    assert null_toks == EXPECTED_STATS["null_tokens"]
    assert total_toks - null_toks == EXPECTED_STATS["non_null_tokens"]
    assert len(EMBEDDED_KEY) == EXPECTED_STATS["active_key_entries"] == ge2 + s1
    assert ge2 == EXPECTED_STATS["attested_ge_2x"]
    assert s1 == EXPECTED_STATS["attested_1x_singletons"]

    raw_stream = "".join(raw_chunks)
    ed_stream = "".join(ed_chunks)
    assert raw_stream.replace(" ", "") == EXPECTED_RAW_SEG.replace(" ", "")
    assert len(raw_stream.replace(" ", "")) == EXPECTED_STATS["raw_chars_nospace"]
    assert ed_stream.replace(" ", "") == EXPECTED_ED_NOSPACE
    assert len(ed_stream.replace(" ", "")) == EXPECTED_STATS["ed_chars_nospace"]
    assert counts["o_h"] == 6 and key_map["o_h"][0] == "h"
    assert counts["pi_g"] == 1 and key_map["pi_g"][0] == "g"
    assert counts["4o"] == 1 and key_map["4o"][0] == "ff"
    assert counts["sp"] == 24 and key_map["sp"][0] == "o"
    assert counts["sat"] == 1 and key_map["sat"][0] == "o"
    assert EMBEDDED_LINES["12"][2] == "sat"
    assert counts["co_null"] == 2 and counts["ox_null"] == 1 and counts["qls_null"] == 2
    assert "lentrenprinse" in raw_stream and "lentreprinse" in ed_stream
    assert "monmieur" in raw_stream and "monsieur" in ed_stream
    assert "atouchemais" in raw_stream and "atouchermais" in ed_stream
    return {
        "total_tokens": total_toks,
        "null_tokens": null_toks,
        "non_null_tokens": total_toks - null_toks,
        "active_key_entries": len(EMBEDDED_KEY),
        "attested_ge_2x": ge2,
        "attested_1x_singletons": s1,
        "raw_stream": raw_stream,
        "ed_stream": ed_stream,
    }


def verify_in_place(here: str, emb: dict) -> None:
    required = [
        "key.tsv", "tokens.tsv", "matignon_f85_verified.json",
        "REPORT_matignon_f85.md", "ISSUE_DRAFT_matignon_f85.md", "LICENSE",
    ]
    for fn in required:
        p = os.path.join(here, fn)
        assert os.path.isfile(p), f"Missing required file: {fn}"
        with open(p, "rb") as fh:
            raw = fh.read()
        assert b"\r" not in raw, f"CR byte found in {fn} (must be pure LF)"
        assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {fn}"
        text = raw.decode("utf-8")
        bad_ctrl = [ord(ch) for ch in text if ord(ch) < 32 and ch not in ("\n", "\t")]
        assert not bad_ctrl, f"Disallowed control chars in {fn}: {bad_ctrl}"
        if fn in EXPECTED_HASHES:
            assert sha256_bytes(raw) == EXPECTED_HASHES[fn], f"SHA-256 mismatch on {fn}"

    with open(os.path.join(here, "key.tsv"), "r", encoding="utf-8", newline="") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    with open(os.path.join(here, "tokens.tsv"), "r", encoding="utf-8", newline="") as f:
        tok_rows = list(csv.DictReader(f, delimiter="\t"))

    disk_key = {
        r["symbol"]: ("" if r["value"] == "[NULL]" else r["value"], r["category"], int(r["raw_count"]), int(r["repaired_count"]))
        for r in key_rows
    }
    assert len(disk_key) == len(key_rows) == emb["active_key_entries"]
    disk_counts = Counter(r["raw_ink"] for r in tok_rows)
    disk_rep_counts = Counter()
    for r in tok_rows:
        rsym = r["repaired_symbol"]
        if not rsym or rsym == "[DEL]":
            continue
        for part in rsym.split("+"):
            disk_rep_counts[part] += 1
    for sym, (_, _, rc, repc) in disk_key.items():
        assert disk_counts[sym] == rc and rc >= 1, f"Raw count mismatch for {sym}"
        assert disk_rep_counts[sym] == repc, f"Repaired count mismatch for {sym}: disk={disk_rep_counts[sym]} key={repc}"

    disk_raw = "".join("" if r["raw_decode"] == "[NULL]" else r["raw_decode"] for r in tok_rows)
    disk_ed = "".join("" if r["editorial_decode"] in ("[NULL]", "[DEL]") else r["editorial_decode"] for r in tok_rows)
    assert disk_raw == emb["raw_stream"], "Disk tokens.tsv raw decode mismatch"
    assert disk_ed == emb["ed_stream"], "Disk tokens.tsv editorial decode mismatch"

    rebuilt_lines = {}
    for r in tok_rows:
        ln = r["line"]
        rebuilt_lines.setdefault(ln, []).append(r["raw_ink"])
        if r["bar_after"] == "1":
            rebuilt_lines[ln].append("|")
    assert rebuilt_lines == EMBEDDED_LINES, "Disk tokens.tsv line/bar parity mismatch"

    with open(os.path.join(here, "matignon_f85_verified.json"), "r", encoding="utf-8") as f:
        meta = json.loads(f.read())
    assert "archival_status_note" in meta
    cm = meta["cipher_metrics"]
    assert cm["total_tokens"] == emb["total_tokens"]
    assert cm["null_tokens"] == emb["null_tokens"]
    assert cm["non_null_tokens"] == emb["non_null_tokens"]
    assert cm["active_key_entries"] == emb["active_key_entries"]
    assert cm["attested_ge_2x"] == emb["attested_ge_2x"]
    assert cm["attested_1x_singletons"] == emb["attested_1x_singletons"]
    assert cm["zero_occurrence_entries"] == 0
    assert cm["strict_unmodified_whole_words"] == EXPECTED_STATS["exact_words"]
    assert cm["total_words"] == EXPECTED_STATS["total_words"]
    assert cm["bare_ink_clerk_slip_words"] == EXPECTED_STATS["slip_words"]
    assert cm["raw_decoded_chars_excl_spaces"] == EXPECTED_STATS["raw_chars_nospace"]
    assert cm["exact_raw_chars_excl_slips"] == EXPECTED_STATS["exact_raw_chars"]

    with open(os.path.join(here, "ISSUE_DRAFT_matignon_f85.md"), "r", encoding="utf-8") as f:
        issue_txt = f.read()
    assert len(issue_txt) <= 65536, f"ISSUE_DRAFT exceeds 65,536 chars: {len(issue_txt)}"
    tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_txt, re.S)
    assert len(tsv_blocks) == 2, f"Expected 2 inline tsv blocks, found {len(tsv_blocks)}"
    with open(os.path.join(here, "key.tsv"), "r", encoding="utf-8") as f:
        key_txt = f.read()
    with open(os.path.join(here, "tokens.tsv"), "r", encoding="utf-8") as f:
        tok_txt = f.read()
    assert (tsv_blocks[0] + "\n") == key_txt, "Inline key.tsv not byte-identical"
    assert (tsv_blocks[1] + "\n") == tok_txt, "Inline tokens.tsv not byte-identical"


def main() -> int:
    emb = verify_embedded()
    here = os.path.dirname(os.path.abspath(__file__))
    in_place = os.path.isfile(os.path.join(here, "key.tsv"))
    if in_place:
        verify_in_place(here, emb)
        mode = "IN-PLACE"
    else:
        mode = "STANDALONE"
    print(
        f"PASS [{mode}] BnF fr. 3255 f. 85r-v (Matignon Cipher-1): "
        f"{emb['total_tokens']} tokens ({emb['null_tokens']} nulls), "
        f"{emb['active_key_entries']} active keys "
        f"({emb['attested_ge_2x']} >=2x + {emb['attested_1x_singletons']} singletons, 0 zero-occ), "
        f"{EXPECTED_STATS['exact_words']}/{EXPECTED_STATS['total_words']} "
        f"({100.0*EXPECTED_STATS['exact_words']/EXPECTED_STATS['total_words']:.1f}%) "
        f"strict unmodified whole words; new homophones o_h=h (6x), pi_g=g (1x), 4o=ff (1x)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
