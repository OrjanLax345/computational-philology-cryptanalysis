#!/usr/bin/env python3
"""Programmatic replay & table generator for catalogue #11654 (HCPortal 1499 / pc_hcp_180).

Read-only by default (prints summary & verifies existing outputs match).
Pass --write to regenerate verified_cat11654.json, cat11654_key.tsv, and cat11654_words.tsv.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Source scans archived locally in _ia/ (never committed to mirror).
SOURCE_FILES = [
    {
        "file": "adr_large.jpg",
        "portal_name": "pc_hcp_180_adr-large.jpg",
        "url": "https://api.hcportal.eu/media/4558/conversions/pc_hcp_180_adr-large.jpg",
        "role": "address_and_cipher_side",
        "dimensions": "1024x674",
        "bytes": 115140,
        "sha256": "385317ea96169b6157f078541268713759bd0730c0ffebb9bc2ad2e06a4207c5",
    },
    {
        "file": "pic_large.jpg",
        "portal_name": "pc_hcp_180_pic-large.jpg",
        "url": "https://api.hcportal.eu/media/4557/conversions/pc_hcp_180_pic-large.jpg",
        "role": "picture_and_plaintext_note_side",
        "dimensions": "1024x674",
        "bytes": 110619,
        "sha256": "bd1987e1d1023099b5dbc63690a074b67828aec27885c24cae93e9cf2b46a44c",
    },
]

# 22-entry strictly bijective monoalphabetic cipher key (zero silent merges).
# Glyph IDs are ASCII-safe canonical descriptors of the exact ink forms.
KEY_SPEC = [
    ("D1",       "1",   "A", "digit 1 / straight slanted slash (distinct from curved L)"),
    ("D2",       "2",   "B", "digit 2"),
    ("D3",       "3",   "C", "digit 3"),
    ("D4",       "4",   "D", "digit 4"),
    ("O_BAR",    "o-",  "E", "small circle with upper-right horizontal bar (masks position 5; distinct from plain circle P)"),
    ("D6",       "6",   "F", "digit 6"),
    ("D7",       "7",   "G", "digit 7 (salutation GUIN and signature GED)"),
    ("D8",       "8",   "H", "digit 8"),
    ("D9",       "9",   "I", "digit 9"),
    ("PLUS",     "+",   "K", "two-stroke cross + (distinct from three-stroke asterisk M)"),
    ("L_CURVE",  "/",   "L", "curved upward-right stroke (distinct from straight slash A)"),
    ("STAR",     "*",   "M", "three-stroke asterisk * (distinct from two-stroke cross K)"),
    ("DASH",     "-",   "N", "plain horizontal dash without sub-dot (note: L06W1 omits/occludes dot for S)"),
    ("SEMI",     ";",   "O", "semicolon (dot over hook; writer uses it twice in L02W2 SOPPOSE)"),
    ("O_PLAIN",  "o",   "P", "plain small circle with no bar (distinct from O_BAR E)"),
    ("QMARK",    "?",   "R", "question mark (hook over dot)"),
    ("DASH_DOT", "-.",  "S", "horizontal dash with dot directly underneath (distinct from plain dash N)"),
    ("T_ONEBAR", "tt",  "T", "two slanted verticals crossed by ONE horizontal bar (distinct from two-bar hash U)"),
    ("HASH",     "#",   "U", "hash mark: two slanted verticals crossed by TWO horizontal bars (distinct from one-bar T)"),
    ("C_SMALL",  "c",   "V", "small curved c"),
    ("EQ",       "=",   "W", "equals sign ="),
    ("TRI_DOT",  ":.",  "Y", "three dots in triangle formation (therefore sign)"),
]

KEY_MAP = {gid: pt for gid, _ink, pt, _note in KEY_SPEC}
REV_MAP = {pt: gid for gid, _ink, pt, _note in KEY_SPEC}

# Raw line-by-line transcription from adr_large.jpg rotated 90 deg CCW.
# Punctuation (., :, ") is preserved separately in punct_after / punct_before.
WORDS_SPEC = [
    # (line, word_index, glyphs_list, punct_before, punct_after, editorial_word, note)
    (1, 1, ["D4", "O_BAR", "D1", "QMARK"], "", "", "DEAR", ""),
    (1, 2, ["D7", "HASH", "D9", "DASH"], "", "", "GUIN", "salutation short for addressee Guinevere"),

    (2, 1, ["D9"], "", "", "I", ""),
    (2, 2, ["DASH_DOT", "SEMI", "O_PLAIN", "O_PLAIN", "SEMI", "DASH_DOT", "O_BAR"], "", "", "SUPPOSE", "writer encoded O (;) instead of U (#) -> strict SOPPOSE"),
    (2, 3, ["T_ONEBAR", "D8", "D1", "T_ONEBAR"], "", "", "THAT", ""),

    (3, 1, ["TRI_DOT", "SEMI", "HASH"], "", "", "YOU", ""),
    (3, 2, ["EQ", "O_BAR", "QMARK", "O_BAR"], "", "", "WERE", ""),
    (3, 3, ["QMARK", "D1", "T_ONEBAR", "D8", "O_BAR", "QMARK"], "", "", "RATHER", ""),

    (4, 1, ["DASH_DOT", "HASH", "QMARK", "O_PLAIN", "QMARK", "D9", "DASH_DOT", "O_BAR", "D4"], "", "", "SURPRISED", ""),
    (4, 2, ["T_ONEBAR", "SEMI"], "", "", "TO", "wide single one-bar T glyph + semicolon"),
    (4, 3, ["D8", "D1", "C_SMALL", "O_BAR"], "", "", "HAVE", ""),

    (5, 1, ["STAR", "O_BAR"], "", "", "ME", "underlined in ink on postcard"),
    (5, 2, ["D3", "D1", "L_CURVE", "L_CURVE"], "", "", "CALL", ""),
    (5, 3, ["TRI_DOT", "SEMI", "HASH"], "", "", "YOU", ""),
    (5, 4, ["HASH", "O_PLAIN"], "", ".", "UP.", "ink period after O_PLAIN"),

    (6, 1, ["EQ", "D1", "DASH"], "", "", "WAS", "plain dash written over printed O/R of CORRESPONDENCE; sub-dot omitted or occluded -> strict WAN"),
    (6, 2, ["D1", "EQ"], "", "", "AW", "split from AWFULLY by clear space"),
    (6, 3, ["D6", "HASH", "L_CURVE", "L_CURVE", "TRI_DOT"], "", "", "FULLY", "continuation of AWFULLY"),
    (6, 4, ["DASH_DOT", "SEMI", "QMARK", "QMARK", "TRI_DOT"], "", "", "SORRY", ""),
    (6, 5, ["D9"], "", "", "I", ""),
    (6, 6, ["D4", "D9", "D4"], "", "", "DID", "joined across line break with L07W1 NT"),

    (7, 1, ["DASH", "T_ONEBAR"], "", "", "NT", "DIDNT split across line break without hyphen/apostrophe"),
    (7, 2, ["DASH_DOT", "O_BAR", "O_BAR"], "", "", "SEE", ""),
    (7, 3, ["TRI_DOT", "SEMI", "HASH"], "", "", "YOU", ""),
    (7, 4, ["D2", "HASH", "T_ONEBAR"], "", "", "BUT", "shows two-bar U (#) directly beside one-bar T (tt)"),
    (7, 5, ["DASH", "O_BAR", "C_SMALL", "O_BAR", "QMARK"], "", "", "NEVER", ""),

    (8, 1, ["STAR"], "", "", "M", "slight gap before IND (MIND split slightly by handwriting spacing)"),
    (8, 2, ["D9", "DASH", "D4"], "", "", "IND", "continuation of MIND"),
    (8, 3, ["D9"], "", "", "I", ""),
    (8, 4, ["EQ", "D9", "L_CURVE", "L_CURVE"], "", "", "WILL", ""),
    (8, 5, ["DASH_DOT", "SEMI", "STAR", "O_BAR"], "", "", "SOME", ""),
    (8, 6, ["T_ONEBAR", "D9", "STAR", "O_BAR"], "", ".", "TIME.", "baseline period . directly beneath the upper-right bar of O_BAR (E)"),

    (9, 1, ["D9"], "", "", "I", ""),
    (9, 2, ["D8", "SEMI", "O_PLAIN", "O_BAR"], "", "", "HOPE", ""),
    (9, 3, ["TRI_DOT", "SEMI", "HASH"], "", "", "YOU", ""),
    (9, 4, ["EQ", "D9", "L_CURVE", "L_CURVE"], "", "", "WILL", ""),
    (9, 5, ["D1", "DASH", "DASH_DOT"], "", "", "ANS", "1908 abbreviation for answer"),

    (10, 1, ["T_ONEBAR", "D8", "D9", "DASH_DOT"], "", "", "THIS", "H and I overlapped by MARION postmark arc"),
    (10, 2, ["PLUS", "D9", "D4", "D4", "SEMI"], "\"", "\"", "\"KIDDO\"", "enclosed in ink quotation marks"),
    (10, 3, ["D7", "O_BAR", "D4"], "", "", "GED", "sender initials or nickname; D7 matches L01W2 GUIN"),
]


def build_payload() -> tuple[dict, list[dict], list[dict]]:
    # Optional disk SHA-256 check if _ia/ exists
    disk_checks = []
    for sf in SOURCE_FILES:
        lp = HERE / "_ia" / sf["file"]
        if lp.is_file():
            actual = hashlib.sha256(lp.read_bytes()).hexdigest()
            if actual != sf["sha256"]:
                raise RuntimeError(f"SHA-256 mismatch for {sf['file']}: {actual} != {sf['sha256']}")
            disk_checks.append({"file": sf["file"], "matched_disk": True})
        else:
            disk_checks.append({"file": sf["file"], "matched_disk": False})

    # Count occurrences & verify bijectivity + forward re-encryption
    counts = Counter()
    word_rows: list[dict] = []
    lines_strict: dict[int, list[str]] = {}
    lines_editorial: dict[int, list[str]] = {}

    for line, widx, glyphs, pb, pa, ed_word, note in WORDS_SPEC:
        for g in glyphs:
            if g not in KEY_MAP:
                raise KeyError(f"Unknown glyph {g} at L{line}W{widx}")
            counts[g] += 1
        strict_raw = "".join(KEY_MAP[g] for g in glyphs)
        strict_tok = f"{pb}{strict_raw}{pa}"
        # Forward re-encryption check of strict raw token
        reenc = [REV_MAP[ch] for ch in strict_raw]
        if reenc != glyphs:
            raise RuntimeError(f"Forward re-encryption mismatch at L{line}W{widx}")
        word_rows.append({
            "token_id": f"L{line}W{widx}",
            "line": str(line),
            "word_index": str(widx),
            "glyphs": " ".join(glyphs),
            "punct_before": pb,
            "punct_after": pa,
            "strict_decode": strict_raw,
            "editorial_reading": ed_word,
            "matches_editorial": "yes" if strict_tok == ed_word else "no",
            "note": note,
        })
        lines_strict.setdefault(line, []).append(strict_tok)
        lines_editorial.setdefault(line, []).append(ed_word)

    # Verify zero 0-occurrence entries and strict bijectivity
    pt_seen = {}
    key_rows: list[dict] = []
    ge2 = 0
    singletons = 0
    for gid, ink, pt, note in KEY_SPEC:
        occ = counts[gid]
        if occ <= 0:
            raise RuntimeError(f"Zero-occurrence key entry: {gid}->{pt}")
        if pt in pt_seen:
            raise RuntimeError(f"Non-bijective plaintext {pt}: {pt_seen[pt]} and {gid}")
        pt_seen[pt] = gid
        if occ >= 2:
            ge2 += 1
        else:
            singletons += 1
        # Record where attested (line numbers)
        wlocs = sorted(
            {f"L{w['line']}W{w['word_index']}" for w in word_rows if gid in w["glyphs"].split()},
            key=lambda s: tuple(int(x) for x in s[1:].split("W")),
        )
        key_rows.append({
            "glyph_id": gid,
            "ink_symbol": ink,
            "plaintext": pt,
            "occurrences": str(occ),
            "attestation_tier": "multi" if occ >= 2 else "singleton",
            "first_attested": wlocs[0],
            "locations": ",".join(wlocs),
            "note": note,
        })

    tot_glyphs = sum(counts.values())
    ic = sum(v * (v - 1) for v in counts.values()) / (tot_glyphs * (tot_glyphs - 1))
    ic_rounded = round(ic, 4)
    strict_exact_words = sum(1 for r in word_rows if r["matches_editorial"] == "yes")
    unattested = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c not in pt_seen]

    # Check forward re-encryption of strict text equals raw cipher stream
    raw_stream = [g for _, _, gs, _, _, _, _ in WORDS_SPEC for g in gs]
    strict_stream = "".join(KEY_MAP[g] for g in raw_stream)
    reenc_stream = [REV_MAP[ch] for ch in strict_stream]
    assert reenc_stream == raw_stream

    vj = {
        "catalogue_id": 11654,
        "hcportal_id": 1499,
        "postcard_code": "pc_hcp_180",
        "title": "Number-and-sign cipher postcard from Marion to Appleton, Wisconsin, 1908",
        "shelfmark": "HCPortal collection, HCPortal 1499, pc_hcp_180",
        "date_postmark": "14 November 1908, 8 PM, Marion, Wis.",
        "addressee": "Guinevere Laubenstein, 702. Durky. St. [Durkee St.], Appleton, Wis.",
        "verdict": "FULL_BREAK",
        "cipher_type": "monoalphabetic_substitution_digits_and_signs",
        "key_structure_note": "A-I mapped sequentially to digits 1-9 except E=o- (masks 5); remaining letters use punctuation/signs, including one-bar T (tt) vs two-bar U (#).",
        "source_files": SOURCE_FILES,
        "stats": {
            "line_count": len(lines_strict),
            "word_count": len(word_rows),
            "glyph_count": tot_glyphs,
            "strict_decoded_glyphs": tot_glyphs,
            "strict_decoded_glyph_pct": round(100.0 * tot_glyphs / tot_glyphs, 1),
            "strict_complete_words": strict_exact_words,
            "strict_complete_word_pct": round(100.0 * strict_exact_words / len(word_rows), 1),
            "forward_reencryption_exact": True,
            "active_key_entries": len(key_rows),
            "entries_attested_ge2": ge2,
            "entries_singleton_1x": singletons,
            "unattested_letters": unattested,
            "bijective": True,
            "index_of_coincidence": ic_rounded,
        },
        "anomalies": [
            {
                "location": "L2W2",
                "raw_glyphs": "DASH_DOT SEMI O_PLAIN O_PLAIN SEMI DASH_DOT O_BAR",
                "strict_decode": "SOPPOSE",
                "editorial_reading": "SUPPOSE",
                "classification": "writer_spelling_or_encoding_slip",
                "detail": "Both semicolon tokens match identically at 6x zoom; writer encoded O (;) rather than U (#).",
            },
            {
                "location": "L6W1",
                "raw_glyphs": "EQ D1 DASH",
                "strict_decode": "WAN",
                "editorial_reading": "WAS",
                "classification": "omitted_or_occluded_diacritic",
                "detail": "Plain dash sits directly above the printed dark O/R of CORRESPONDENCE; darker ink overlap on printed R is consistent with an omitted or visually occluded S sub-dot.",
            },
            {
                "location": "L6W2-L6W3",
                "raw_glyphs": "D1 EQ / D6 HASH L_CURVE L_CURVE TRI_DOT",
                "strict_decode": "AW FULLY",
                "editorial_reading": "AWFULLY",
                "classification": "word_spacing_split",
                "detail": "Clear gap separates AW and FULLY on line 6.",
            },
            {
                "location": "L6W6-L7W1",
                "raw_glyphs": "D4 D9 D4 / DASH T_ONEBAR",
                "strict_decode": "DID / NT",
                "editorial_reading": "DIDN'T",
                "classification": "line_break_without_hyphen",
                "detail": "Contraction split across line break with no hyphen or apostrophe.",
            },
            {
                "location": "L8W1-L8W2",
                "raw_glyphs": "STAR / D9 DASH D4",
                "strict_decode": "M IND",
                "editorial_reading": "MIND",
                "classification": "spacing_variation",
                "detail": "Slightly wider gap after M (asterisk) before IND.",
            },
            {
                "location": "L9W5",
                "raw_glyphs": "D1 DASH DASH_DOT",
                "strict_decode": "ANS",
                "editorial_reading": "ANS.",
                "classification": "period_abbreviation",
                "detail": "Standard 1908 postcard abbreviation for 'answer'.",
            },
        ],
        "lines_strict": {f"L{k:02d}": " ".join(v) for k, v in sorted(lines_strict.items())},
        "lines_editorial": {f"L{k:02d}": " ".join(v) for k, v in sorted(lines_editorial.items())},
        "picture_side_plaintext": "Does this look familiar to you? Hope you'll be down for the dance (ahem) Yes I really do. I've been having a grand time this vacation I can tell you.",
        "picture_side_caption": "GARFIELD AVE. MARION, WIS. No. 1",
    }
    return vj, key_rows, word_rows


def write_tsv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Regenerate JSON and TSV outputs.")
    args = ap.parse_args()

    vj, key_rows, word_rows = build_payload()
    st = vj["stats"]
    vj_path = HERE / "verified_cat11654.json"
    key_path = HERE / "cat11654_key.tsv"
    words_path = HERE / "cat11654_words.tsv"

    if args.write:
        vj_path.write_text(json.dumps(vj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_tsv(
            key_path,
            key_rows,
            ["glyph_id", "ink_symbol", "plaintext", "occurrences", "attestation_tier", "first_attested", "locations", "note"],
        )
        write_tsv(
            words_path,
            word_rows,
            ["token_id", "line", "word_index", "glyphs", "punct_before", "punct_after", "strict_decode", "editorial_reading", "matches_editorial", "note"],
        )
        print(f"WROTE outputs: {st['active_key_entries']} key entries ({st['entries_attested_ge2']} >=2x + {st['entries_singleton_1x']} singletons), {st['strict_decoded_glyphs']}/{st['glyph_count']} glyphs ({st['strict_decoded_glyph_pct']}%), {st['strict_complete_words']}/{st['word_count']} exact words ({st['strict_complete_word_pct']}%)")
    else:
        # Read-only check against existing files
        if vj_path.is_file():
            existing = json.loads(vj_path.read_text(encoding="utf-8"))
            if existing != vj:
                print("REPLAY_MISMATCH: verified_cat11654.json differs from replay output", file=sys.stderr)
                return 1
        print(f"REPLAY_OK: cat11654 {st['strict_decoded_glyphs']}/{st['glyph_count']} glyphs ({st['strict_decoded_glyph_pct']}%), {st['strict_complete_words']}/{st['word_count']} exact words ({st['strict_complete_word_pct']}%), key={st['active_key_entries']} ({st['entries_attested_ge2']} >=2x + {st['entries_singleton_1x']} 1x), forward_reenc={st['forward_reencryption_exact']}")
        for k, v in vj["lines_strict"].items():
            print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
