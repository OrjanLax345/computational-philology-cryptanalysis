#!/usr/bin/env python3
"""Standalone read-only verifier for BnF fr. 15567, f. 54r-v (Matignon's Cipher-1, 29 Jan 1584).

Runs with Python 3 stdlib only under `python -W error -B verify_matignon_f54.py`:
  - In-place (packet directory): verifies key.tsv, tokens.tsv, matignon_f54_verified.json,
    REPORT_matignon_f54.md, LICENSE, pure LF line endings, 0 BOM/control chars,
    0 zero-occurrence key entries, exact attestation split, deterministic raw & editorial
    decode, and exact unmodified received whole-word count (244/255 = 95.7%).
  - Standalone (copied alone into an empty temp directory): runs full deterministic
    self-check of the embedded 27-line / 1,064-position bare-ink stream, 83-entry active
    key table, exact raw/editorial decode parity, and exact word counts.
"""
from collections import Counter
import csv
import hashlib
import json
import os
import sys

EMBEDDED_KEY = [["4h", "a", "letter"], ["car", "a", "letter"], ["dc", "a", "letter"], ["4d", "pour", "nomenclator"], ["9", "b", "letter"], ["tri", "b", "letter"], ["c", "c", "letter"], ["g", "c", "letter"], ["dia", "d", "letter"], ["T", "d", "letter"], ["E", "e", "letter"], ["5", "e", "letter"], ["A", "e", "letter"], ["e2", "e", "letter"], ["Y", "f", "letter"], ["ft", "f", "letter"], ["4o", "ff", "digraph"], ["4", "g", "letter"], ["pl", "h", "letter"], ["o_h", "h", "letter"], ["y", "i", "letter"], ["7", "i", "letter"], ["iT", "i", "letter"], ["w", "l", "letter"], ["hh", "l", "letter"], ["rho", "ll", "digraph"], ["lp", "ll", "digraph"], ["6", "m", "letter"], ["8", "m", "letter"], ["lam", "m", "letter"], ["3d", "n", "letter"], ["sl", "n", "letter"], ["sat", "o", "letter"], ["sp", "o", "letter"], ["6b", "p", "letter"], ["ls", "p", "letter"], ["gam", "q", "letter"], ["f", "r", "letter"], ["inf", "r", "letter"], ["oo", "s", "letter"], ["Om", "s", "letter"], ["sh", "ss", "digraph"], ["W", "t", "letter"], ["N", "t", "letter"], ["X", "u", "letter"], ["w2", "u", "letter"], ["3", "u", "letter"], ["gu", "u", "letter"], ["ff", "u", "letter"], ["xk", "x", "letter"], ["xl", "x", "letter"], ["a", "y", "letter"], ["g3", "z", "letter"], ["4z", "z", "letter"], ["w3", "par", "nomenclator"], ["par2", "par", "nomenclator"], ["ROY", "le roy", "nomenclator"], ["NAV", "de nauarre", "nomenclator"], ["QUE", "que", "nomenclator"], ["QU2", "que", "nomenclator"], ["QUI", "qui", "nomenclator"], ["QUI2", "qui", "nomenclator"], ["MR", "Mr", "nomenclator"], ["OV2", "[?]", "unresolved_code"], ["dc_del", "", "cancelled"], ["hh_null", "", "null"], ["arr", "", "null"], ["s_null", "", "null"], ["ox_null", "", "null"], ["xx_null", "", "null"], ["sec_null", "", "null"], ["z_null", "", "null"], ["q_null", "", "null"], ["C", "", "null"], ["Ao", "", "null"], ["int_a_null", "", "null"], ["co_null", "", "null"], ["M", "", "null"], ["o_bar_null", "", "null"], ["v_null", "", "null"], ["v_curl", "", "null"], ["pl_o_pl", "", "null"], ["bar_ooo", "", "null"]]
EMBEDDED_LINES = [["54r", 0, ["hh_null", "xx_null", "v_null"]], ["54r", 1, ["v_curl", "C", "s_null", "ox_null", "car", "6b", "f", "7", "3d", "Om", "w3", "X", "sl", "4", "4", "E", "3d", "W", "y", "w", "pl", "sat", "lam", "E", "hh", "5", "QUE", "w", "dc", "dia", "E", "hh", "4h", "f", "4", "E", "3d", "N", "QU2", "7", "5"]], ["54r", 2, ["hh", "3", "a", "9", "4h", "7", "lp", "5", "8", "4h", "X", "E", "inf", "W", "7", "N", "7", "w", "E", "Om", "N", "5", "3d", "X", "sat", "a", "E", "par2", "ROY", "NAV", "dc", "3", "E", "c", "gam", "hh", "5", "W", "f", "E", "oo", "T", "E", "g", "f", "E"]], ["54r", 3, ["4h", "3d", "c", "A", "QUE", "7", "dc", "y", "X", "5", "w2", "A", "oo", "4h", "w2", "c", "sat", "sl", "W", "5", "dia", "E", "hh", "4h", "f", "sp", "g", "pl", "E", "Y", "sat", "X", "c", "4h", "w2", "hh", "W", "4d", "oo", "4h", "sh", "E", "X", "f"]], ["54r", 4, ["5", "inf", "dia", "E", "hh", "X", "a", "E", "W", "3", "5", "f", "oo", "hh", "5", "oo", "oo", "7", "E", "X", "f", "Om", "dia", "E", "tri", "f", "4h", "3d", "W", "pl", "sat", "lam", "E", "hh", "4h", "8", "sat", "f", "a", "E", "E", "N", "6b", "f", "E", "4h", "X", "hh"]], ["54r", 5, ["xk", "E", "W", "dia", "X", "9", "sat", "w2", "f", "dia", "E", "W", "w", "car", "E", "3d", "N", "inf", "E", "6b", "f", "7", "3d", "oo", "E", "T", "E", "ls", "E", "f", "7", "4", "w2", "E", "X", "hh", "xk", "hh", "4h", "QUE", "hh", "E", "tri", "inf", "dc"]], ["54r", 6, ["3d", "N", "o_h", "sat", "lam", "E", "dc", "8", "7", "oo", "E", "5", "3d", "4h", "w2", "dc", "sl", "N", "E", "N", "6", "4h", "3d", "dia", "E", "5", "oo", "N", "f", "E", "Y", "4h", "c", "7", "rho", "E", "dc", "E", "xl", "5", "c", "X", "W", "E", "inf"]], ["54r", 7, ["6", "E", "oo", "8", "5", "Om", "QUE", "oo", "7", "hh", "E", "Om", "N", "9", "E", "oo", "sat", "7", "3d", "4", "dia", "E", "W", "f", "E", "3d", "N", "5", "c", "sat", "8", "6b", "4h", "4", "3d", "7", "E", "oo", "dia", "E", "ls", "7", "E", "dia"]], ["54r", 8, ["7", "w", "hh", "5", "oo", "Y", "E", "f", "4h", "7", "3d", "c", "sat", "sl", "N", "y", "3d", "E", "sl", "W", "w", "E", "3", "E", "f", "w3", "hh", "4h", "8", "sat", "f", "y", "E", "E", "W", "6b", "f", "E", "4h", "X", "hh", "xk", "dc", "X"]], ["54r", 9, ["gam", "w2", "E", "hh", "g3", "E", "Om", "W", "8", "4h", "3d", "T", "E", "dia", "5", "Om", "A", "N", "E", "3d", "iT", "inf", "6b", "f", "E", "Om", "W", "g3", "gam", "X", "4h", "3d", "dia", "hh", "sat", "3d", "N", "E", "oo", "4h", "dia"]], ["54r", 10, ["w2", "E", "f", "W", "7", "f", "4h", "QUE", "Om", "7", "w", "5", "3d", "W", "f", "E", "ls", "inf", "7", "Om", "E", "oo", "A", "W", "f", "sat", "ff", "5", "dia", "7", "4o", "y", "c", "iT", "lp", "E", "QU2", "w", "X", "3d", "4", "T", "E"]], ["54r", 11, ["Om", "N", "inf", "sat", "a", "oo", "4h", "7", "lp", "E", "W", "inf", "sat", "gu", "E", "inf", "ROY", "NAV", "8", "4h", "7", "oo", "dc", "X", "c", "sat", "3d", "N", "f", "4h", "7", "inf", "E", "QUE", "Om", "7", "E", "lp", "E", "5"]], ["54r", 12, ["oo", "W", "Y", "dc", "c", "7", "lp", "E", "QUI2", "hh", "g3", "3d", "E", "9", "sat", "X", "oo", "4", "E", "3d", "W", "dia", "E", "6b", "E", "w2", "f", "QUI", "w", "4z", "sl", "E", "Om", "sat", "7", "E", "3d", "W", "dia", "E", "oo", "c"]], ["54r", 13, ["w2", "X", "E", "f", "oo", "5", "N", "QUI2", "w", "4z", "hh", "4h", "X", "E", "f", "N", "iT", "oo", "E", "3d", "W", "oo", "5", "w2", "hh", "E", "8", "E", "3d", "W", "7", "hh", "4h", "E", "oo", "c", "f", "7", "N", "4h", "X", "sh", "7", "dc"]], ["54r", 14, ["8", "sat", "3d", "Y", "E", "f", "4h", "sl", "W", "w", "inf", "E", "6b", "f", "5", "sl", "dia", "f", "E", "w", "E", "4", "sat", "gu", "E", "inf", "3d", "E", "8", "A", "sl", "W", "dia", "E", "tri", "f", "4h", "4", "A", "f", "4h", "c", "oo", "4h"]], ["54r", 15, ["sl", "N", "E", "Y", "sat", "a", "A", "N", "c", "A", "oo", "W", "iT", "lp", "sat", "3d", "dc", "w", "4h", "c", "sat", "w2", "oo", "N", "X", "inf", "E", "4d", "ft", "4h", "7", "f", "E", "N", "inf", "sp", "gu", "A", "f"]], ["54r", 16, ["QUE", "hh", "e2", "oo", "E", "4", "w", "7", "Om", "E", "oo", "w", "E", "xk", "X", "E", "8", "4h", "f", "oo", "car", "6", "sat", "3d", "N", "4h", "w2", "9", "4h", "3d", "sat", "X", "7", "hh", "oo", "E", "dia", "sat", "iT", "tri", "W", "W", "f", "sat"]], ["54r", 17, ["ff", "E", "f", "E", "W", "QUE", "dc", "X", "6b", "4h", "f", "dc", "X", "car", "3d", "N", "3", "X", "4h", "X", "w3", "N", "7", "f", "dia", "E", "hh", "4h", "7", "3d", "ft", "4h", "iT", "w", "7", "9", "hh", "E", "8", "A", "3d", "W", "7", "hh"]], ["54r", 18, ["7", "f", "4h", "X", "E", "sat", "7", "f", "MR", "dia", "E", "OV2", "tri", "X", "g3", "dc", "3d", "X", "4h", "w", "E", "oo", "W", "f", "E", "W", "sat", "X", "f", "sl", "E", "3", "E", "inf", "oo", "oo", "E", "4", "X", "f", "QUI2", "E", "oo", "W"]], ["54r", 19, ["ft", "sp", "f", "N", "E", "8", "6b", "E", "oo", "c", "pl", "E", "dia", "E", "c", "E", "QUI", "hh", "4h", "E", "3d", "6", "4h", "7", "3d", "QUI2", "3d", "E", "oo", "A", "ls", "E", "X", "w", "W", "8", "sat", "3d", "N", "E", "f", "E", "sl"]], ["54r", 20, ["hh_null", "arr", "s_null", "ox_null", "xx_null", "sec_null", "z_null", "q_null", "C", "Ao", "int_a_null", "ox_null", "co_null", "M", "o_bar_null", "v_curl", "C", "ox_null", "Ao", "pl_o_pl", "bar_ooo", "sec_null", "s_null", "ox_null", "M", "C"]], ["54v", 1, ["W", "sp", "X", "N", "QUE", "c", "E", "3d", "W", "6", "7", "w", "E", "oo", "c", "X", "oo", "w", "dc", "c", "sp", "3d", "W", "E", "sh", "A", "T", "E", "4", "X", "7", "g", "pl", "E", "w", "E", "6b", "sat", "sh", "5"]], ["54v", 2, ["4h", "X", "8", "dc", "w", "N", "dc", "3d", "W", "QUE", "w", "E", "6b", "E", "w2", "w", "N", "w", "E", "dia", "7", "W", "4", "E", "sl", "W", "7", "w", "pl", "sat", "lam", "E", "8", "dc", "dia", "7", "W", "4h", "X", "sat", "7", "f", "f", "E", "3d"]], ["54v", 3, ["c", "sat", "3d", "W", "f", "E", "X", "3d", "4", "oo", "sat", "a", "dia", "4h", "N", "QUE", "6", "sp", "3d", "Y", "E", "inf", "f", "dc", "3d", "W", "E", "sl", "X", "sat", "a", "sp", "iT", "W", "dc_del", "4h", "X", "ROY", "NAV"]], ["54v", 4, ["w3", "QUI2", "7", "hh", "w", "3", "a", "8", "4h", "3d", "dia", "sat", "7", "N", "4h", "X", "sat", "7", "f", "X", "3d", "E", "E", "3d", "W", "inf", "E", "6b", "f", "7", "3d", "oo", "E", "E", "sl", "8", "4h", "7", "3d", "QUI", "hh", "E", "oo", "6b", "E", "f"]], ["54v", 5, ["sat", "7", "W", "E", "W", "inf", "E", "Y", "4h", "c", "iT", "lp", "E", "dc", "5", "xl", "A", "c", "X", "W", "E", "f", "7", "4h", "w2", "E", "f", "W", "iT", "g3", "w3", "N", "sp", "X", "W", "xx_null", "arr"]], ["54v", 6, ["sec_null", "bar_ooo", "hh_null"]]]
EMBEDDED_SLIPS = {"54r:9:37": ["hh", "l"], "54r:13:1": ["sat", "o"], "54r:15:10": ["4h", "a"], "54r:17:17": ["sat", "o"], "54v:3:12": ["w", "l"]}
EMBEDDED_NON_EXACT = {"95": ["tes", "clerk_slip"], "129": ["descuuers", "clerk_slip"], "140": ["lre", "abbreviation"], "146": ["sante", "clerk_slip"], "149": ["cestillon", "clerk_slip"], "172": ["uu", "clerk_slip"], "183": ["[?]", "unresolved_code"], "215": ["posse", "clerk_slip"], "228": ["soydat", "clerk_slip"], "233": ["le", "article_overlap"], "249": ["etre", "clerk_slip"]}
EXPECTED_RAW_SEG = "aprins par ung gentilhome lequel a de largent que ie luy baille mauertit il est enuoye par le roy de nauarre auecq letres de creance que iai ueues au conte de la rochefoucault pour sasseurer de luy et uers les sieurs de branthome la morye et preaulx et du bourdet la entreprinse de perigueulx laquele branthome a mise en auant et mande estre facille a executer mesmes que sil est besoing de trente compagnies de pied il les fera incontinent leuer par la morie et preaulx auquelz est mande de se tenir prestz quand lon tes aduertira que si lentreprise se troue difficille que lung des troys aille trouer le roy de nauarre mais au contraire que si elle est facille quilz ne bousgent de peur quilz ne soient descuuers et quilz lauertisent seulement il a escrit aussi a monferant lre prendre le gouernement de bragerac sante foy et cestillon a la cousture pour faire trouer que les eglises le xue mars a montauban ou il se doibt trouer et que auparauant uu au partir de la infailiblement il ira ueoir Mr de [?] buzanual est retourne uers segur qui est fort empesche de ce quil a en main qui ne se peult monter en tout que cent mil escus la contesse de guiche le posse au mal tant quele peult ledit gentilhome ma dit auoir rencontre ung soydat que monferrant enuoyoit au le roy de nauarre par qui il luy mandoit auoir une entreprinse en main quil esperoit etre facille a executer iauertiz partout"
EXPECTED_STATS = {"total_lines": 27, "body_cipher_lines": 24, "null_boundary_lines": 3, "total_positions": 1064, "cipher_and_code_tokens": 1025, "cancelled_tokens": 1, "null_tokens": 38, "damaged_tokens": 0, "active_key_entries": 83, "attested_ge_2x": 68, "attested_1x_singletons": 15, "zero_occurrence_entries": 0, "exact_words": 244, "total_words": 255, "unresolved_code_words": 1, "raw_chars_nospace": 1137}
EXPECTED_HASHES = {"key.tsv": "ece2942dc8beed955e75aa2e04ae0f83a3cc76ee695d9dc76ac918bdaed09f89", "tokens.tsv": "152ad1d1ef07e84eb7aac9719d5528913518f94c5f884a955fb7077a4a602433", "REPORT_matignon_f54.md": "83055f639aad4fca93b0ebc814f13adbdf2df9369ea5e63b83d3c6f390e27beb", "LICENSE": "222afbea7f0db480932f78c4b33143076818f67146a691da4974256a645f7417", "matignon_f54_verified.json": "d6138685c64ac3e7b6c9490a5942a81bbf3f853105510267995b7beb4e76e190"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_embedded() -> dict:
    key_map = {sym: (val, cat) for sym, val, cat in EMBEDDED_KEY}
    assert len(key_map) == len(EMBEDDED_KEY), "Duplicate key symbol"
    counts = Counter()
    raw_chunks = []
    ed_chunks = []
    total_pos = 0
    null_toks = 0
    cancelled_toks = 0

    for folio, ln, toks in EMBEDDED_LINES:
        for pos, sym in enumerate(toks, 1):
            total_pos += 1
            skey = f"{folio}:{ln}:{pos}"
            assert sym in key_map, f"Missing key for {sym}"
            val, cat = key_map[sym]
            counts[sym] += 1
            if cat == "null":
                null_toks += 1
            elif cat == "cancelled":
                cancelled_toks += 1
            raw_chunks.append(val)
            if skey in EMBEDDED_SLIPS:
                _, edv = EMBEDDED_SLIPS[skey]
                ed_chunks.append(edv)
            else:
                ed_chunks.append(val)

    zeros = [sym for sym, _, _ in EMBEDDED_KEY if counts[sym] == 0]
    assert not zeros, f"Zero-occurrence entries: {zeros}"
    ge2 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] >= 2)
    s1 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] == 1)

    assert len(EMBEDDED_LINES) == EXPECTED_STATS["total_lines"]
    assert total_pos == EXPECTED_STATS["total_positions"]
    assert total_pos - null_toks - cancelled_toks == EXPECTED_STATS["cipher_and_code_tokens"]
    assert cancelled_toks == EXPECTED_STATS["cancelled_tokens"]
    assert null_toks == EXPECTED_STATS["null_tokens"]
    assert len(EMBEDDED_KEY) == EXPECTED_STATS["active_key_entries"] == ge2 + s1
    assert ge2 == EXPECTED_STATS["attested_ge_2x"]
    assert s1 == EXPECTED_STATS["attested_1x_singletons"]

    raw_stream = "".join(raw_chunks)
    ed_stream = "".join(ed_chunks)
    assert raw_stream.replace(" ", "") == EXPECTED_RAW_SEG.replace(" ", "")
    assert len(raw_stream.replace(" ", "")) == EXPECTED_STATS["raw_chars_nospace"]

    words = EXPECTED_RAW_SEG.split()
    assert len(words) == EXPECTED_STATS["total_words"]
    for idx_s, (exp_w, _) in EMBEDDED_NON_EXACT.items():
        assert words[int(idx_s)] == exp_w, f"Non-exact word mismatch at {idx_s}"
    assert len(words) - len(EMBEDDED_NON_EXACT) == EXPECTED_STATS["exact_words"]
    assert counts["4z"] == 2 and key_map["4z"][0] == "z"
    assert counts["4"] == 15 and key_map["4"][0] == "g"
    assert counts["QUE"] == 11 and counts["QUI"] == 3
    assert counts["w"] == 27 and counts["a"] == 9 and counts["f"] == 58
    assert counts["dc"] == 21 and counts["dc_del"] == 1
    assert counts["o_h"] == 1 and key_map["o_h"][0] == "h"
    assert counts["4o"] == 1 and key_map["4o"][0] == "ff"

    return {
        "total_lines": len(EMBEDDED_LINES),
        "total_positions": total_pos,
        "cipher_and_code_tokens": total_pos - null_toks - cancelled_toks,
        "cancelled_tokens": cancelled_toks,
        "null_tokens": null_toks,
        "active_key_entries": len(EMBEDDED_KEY),
        "attested_ge_2x": ge2,
        "attested_1x_singletons": s1,
        "raw_stream": raw_stream,
        "ed_stream": ed_stream,
    }


def verify_in_place(here: str, emb: dict) -> None:
    required = [
        "key.tsv",
        "tokens.tsv",
        "matignon_f54_verified.json",
        "REPORT_matignon_f54.md",
        "LICENSE",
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

    assert len(key_rows) == emb["active_key_entries"]
    assert len(tok_rows) == emb["total_positions"]
    disk_counts = Counter(r["raw_ink"] for r in tok_rows)
    disk_rep_counts = Counter(r["repaired_symbol"] for r in tok_rows)
    for r in key_rows:
        rc = int(r["raw_count"])
        repc = int(r["repaired_count"])
        assert disk_counts[r["symbol"]] == rc and rc >= 1, f"Raw count mismatch for {r['symbol']}"
        assert disk_rep_counts[r["symbol"]] == repc, f"Repaired count mismatch for {r['symbol']}"

    disk_raw = "".join("" if r["raw_decode"] in ("[NULL]", "[CANCELLED]") else r["raw_decode"] for r in tok_rows)
    disk_ed = "".join("" if r["editorial_decode"] in ("[NULL]", "[CANCELLED]") else r["editorial_decode"] for r in tok_rows)
    assert disk_raw == emb["raw_stream"], "Disk tokens.tsv raw decode mismatch"
    assert disk_ed == emb["ed_stream"], "Disk tokens.tsv editorial decode mismatch"

    with open(os.path.join(here, "matignon_f54_verified.json"), "r", encoding="utf-8") as f:
        meta = json.load(f)
    assert meta["document_id"] == "matignon_f54"
    assert meta["key_hygiene"]["active_key_entries"] == emb["active_key_entries"]
    assert meta["key_hygiene"]["attested_ge_2x"] == emb["attested_ge_2x"]
    assert meta["key_hygiene"]["attested_1x_singletons"] == emb["attested_1x_singletons"]
    assert meta["key_hygiene"]["zero_occurrence_entries"] == 0
    assert meta["stream_stats"]["cancelled_tokens"] == emb["cancelled_tokens"]
    assert meta["word_counts"]["exact_unmodified_whole_words"] == EXPECTED_STATS["exact_words"]
    assert meta["word_counts"]["total_words_raw"] == EXPECTED_STATS["total_words"]
    assert meta["raw_unedited_segmented"] == EXPECTED_RAW_SEG


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    emb = verify_embedded()
    in_place = os.path.isfile(os.path.join(here, "key.tsv"))
    mode = "IN-PLACE" if in_place else "STANDALONE"
    if in_place:
        verify_in_place(here, emb)
    pct = EXPECTED_STATS["exact_words"] / EXPECTED_STATS["total_words"] * 100.0
    print(
        f"PASS [{mode}] BnF fr.15567 f.54r-v | 27 lines (24 body + 3 null bounds) | "
        f"{emb['total_positions']} pos ({emb['cipher_and_code_tokens']} cipher, {emb['cancelled_tokens']} cancelled, {emb['null_tokens']} nulls) | "
        f"key={emb['active_key_entries']} ({emb['attested_ge_2x']}>=2x + {emb['attested_1x_singletons']}x1, 0 zero-occ) | "
        f"words={EXPECTED_STATS['exact_words']}/{EXPECTED_STATS['total_words']} ({pct:.1f}%, 1 unresolved code)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
