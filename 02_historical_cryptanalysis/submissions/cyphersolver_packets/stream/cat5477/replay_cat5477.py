#!/usr/bin/env python3
"""Deterministic transcription & paleographic replay for Cat #5477 (HCPortal 1114).

Read-only by default. Pass --write to regenerate TSV and JSON outputs.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

LINES: list[dict[str, Any]] = [
    {
        "card_id": "hcp1114_pic",
        "line": 1,
        "line_id": "L1",
        "tokens": ["3", "o", "2", "o", "ROM_I", "o", "ROM_III", "a"],
        "punctuation_after": {7: ",", 8: ""},
        "raw_transcription": "3 o 2 o I o III , a",
        "notes": "Lower right on cherub/doves picture side; I and III carry dark-ink top and bottom serif bars (same ink as stems).",
    },
    {
        "card_id": "hcp1114_pic",
        "line": 2,
        "line_id": "L2",
        "tokens": ["9", "i", "c", "i", "x", "a", "5_joined", "a", "5_detached_cap"],
        "punctuation_after": {9: "."},
        "raw_transcription": "9 i c i x a 5 a 5 .",
        "notes": "Final 5 shows a ~5 px pen-lift gap between stem and horizontal cap (not a separate overbar); kept distinct pending confirmation.",
    },
]

GLYPH_META: dict[str, dict[str, str]] = {
    "3": {
        "strict_value": "[undeciphered]",
        "category": "arabic_digit",
        "note": "Arabic digit 3 with curved left-extending upper curl; unconfirmed Csokolom hypothesis would read cs.",
    },
    "o": {
        "strict_value": "o?",
        "category": "vowel_candidate",
        "note": "Lowercase o with small top-right exit loop; likely plaintext vowel o (unverified without full break).",
    },
    "2": {
        "strict_value": "[undeciphered]",
        "category": "arabic_digit",
        "note": "Arabic digit 2 with small looped base; unconfirmed Csokolom hypothesis would read k.",
    },
    "ROM_I": {
        "strict_value": "[undeciphered]",
        "category": "roman_numeral",
        "note": "Serifed Roman numeral I with full top and bottom bars in the same dark ink as the stem (watermark lies behind).",
    },
    "ROM_III": {
        "strict_value": "[undeciphered]",
        "category": "roman_numeral",
        "note": "Serifed Roman numeral III with continuous top and bottom bars in the same dark ink as the stems.",
    },
    "a": {
        "strict_value": "a?",
        "category": "vowel_candidate",
        "note": "Alpha-shaped lowercase a (consistent across L1#8, L2#6, L2#8); likely plaintext vowel a (L1#8 may be Hungarian article 'a').",
    },
    "9": {
        "strict_value": "[undeciphered]",
        "category": "arabic_digit",
        "note": "Print-style 9 with unlooped left-curving descender (contrasts with cursive looped g in address 'Onagysaga').",
    },
    "i": {
        "strict_value": "i?",
        "category": "vowel_candidate",
        "note": "Dotted lowercase i; likely plaintext vowel i (unverified without full break).",
    },
    "c": {
        "strict_value": "[undeciphered]",
        "category": "letter_or_roman",
        "note": "Lowercase c (also Roman numeral 100).",
    },
    "x": {
        "strict_value": "[undeciphered]",
        "category": "letter_or_roman",
        "note": "Two crossing diagonal strokes: lowercase x (also Roman numeral 10).",
    },
    "5_joined": {
        "strict_value": "[undeciphered]",
        "category": "arabic_digit",
        "note": "Handwritten digit 5 at L2#7 with curved top bar joined smoothly to the vertical stem and downward right serif tick.",
    },
    "5_detached_cap": {
        "strict_value": "[undeciphered]",
        "category": "arabic_digit_variant",
        "note": "Handwritten digit 5 at L2#9 with same downward-hooked horizontal cap separated by a ~5 px pen-lift gap (no separate overbar).",
    },
}

ARCHIVE_IMAGES: list[dict[str, Any]] = [
    {
        "file": "hcp1114_3402_large.jpg",
        "url": "https://api.hcportal.eu/media/3402/conversions/cpc_1912-01-04_HU_Budapest_HU_Budapest__pic-large.jpg",
        "bytes": 155677,
        "sha256": "0e7e07955d472080fea3695e2d0735f048179d1c4c7ccbeb4f5caafe22d78297",
        "side": "picture (large conversion)",
        "size": "1024x679",
    },
    {
        "file": "hcp1114_pic_orig.jpg",
        "url": "https://api.hcportal.eu/media/3402/cpc_1912-01-04_HU_Budapest_HU_Budapest__pic.jpg",
        "bytes": 1174296,
        "sha256": "0321835f236ba96c1c1890e912c7676193fbc761c94aecb343778675bdb736b6",
        "side": "picture (unconverted original)",
        "size": "3468x2298",
    },
    {
        "file": "hcp1114_adr_orig.jpg",
        "url": "https://api.hcportal.eu/media/3403/cpc_1912-01-04_HU_Budapest_HU_Budapest__adr.jpg",
        "bytes": 808450,
        "sha256": "a40780c9485a0a6b1b35c8c7ca1a6a1208286a69993d3f794df75d497c584308",
        "side": "address (unconverted original)",
        "size": "3468x2298",
    },
]

# Reference alphabets for negative-result testing of the unconfirmed "Csokolom" hypothesis.
HU_FULL = [
    "a", "á", "b", "c", "cs", "d", "dz", "dzs", "e", "é", "f", "g", "gy", "h",
    "i", "í", "j", "k", "l", "ly", "m", "n", "ny", "o", "ó", "ö", "ő", "p", "q",
    "r", "s", "sz", "t", "ty", "u", "ú", "ü", "ű", "v", "w", "x", "y", "z", "zs",
]
HU_SHORT = [
    "a", "b", "c", "cs", "d", "e", "f", "g", "gy", "h", "i", "j", "k", "l", "ly",
    "m", "n", "ny", "o", "ö", "p", "r", "s", "sz", "t", "ty", "u", "ü", "v", "z", "zs",
]
LATIN = list("abcdefghijklmnopqrstuvwxyz")
QWERTZ = list("qwertzuiopasdfghjklyxcvbnm")
VOWELS = set("aáeéiíoóöőuúüű")


def index_of_coincidence(tokens: list[str]) -> float:
    n = len(tokens)
    if n < 2:
        return 0.0
    counts = Counter(tokens)
    return round(sum(c * (c - 1) for c in counts.values()) / (n * (n - 1)), 4)


def digital_root(n: int) -> int:
    return (n - 1) % 9 + 1 if n > 0 else 0


def run_csokolom_rule_tests() -> dict[str, Any]:
    """Check whether simple shift/digital-root/full-modulus rules yield (3,2,1,3) for cs/c,k,l,m."""
    alphabets = {
        "hu_full": HU_FULL,
        "hu_full_cons": [x for x in HU_FULL if x not in VOWELS],
        "hu_short": HU_SHORT,
        "hu_short_cons": [x for x in HU_SHORT if x not in VOWELS],
        "latin": LATIN,
        "latin_cons": [x for x in LATIN if x not in VOWELS],
        "qwertz": QWERTZ,
        "qwertz_cons": [x for x in QWERTZ if x not in VOWELS],
    }
    direct_shift_hits: list[str] = []
    digital_root_hits: list[str] = []
    for aname, alpha in alphabets.items():
        n = len(alpha)
        for rev in (False, True):
            arr = list(reversed(alpha)) if rev else alpha
            for target in (["cs", "k", "l", "m"], ["c", "k", "l", "m"]):
                if not all(t in arr for t in target):
                    continue
                idxs = [arr.index(t) for t in target]
                # Full-alphabet Caesar shift (no lossy small modulus)
                for sh in range(n):
                    vals = [(x + sh) % n + 1 for x in idxs]
                    if vals == [3, 2, 1, 3]:
                        direct_shift_hits.append(f"{aname}(rev={rev},{target},sh={sh})")
                # Digital root of 1-based position
                if [digital_root(x + 1) for x in idxs] == [3, 2, 1, 3]:
                    digital_root_hits.append(f"{aname}(rev={rev},{target})")
    return {
        "hypothesis": "Csokolom (cs/c=3, k=2, l=1[I], m=3[III])",
        "alphabets_tested": len(alphabets),
        "direct_full_modulus_shift_hits": direct_shift_hits,
        "digital_root_hits": digital_root_hits,
        "conclusion": "No full-alphabet shift or digital-root rule yields (3,2,1,3) for (cs/c, k, l, m).",
    }


def build_payload() -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    all_tokens = [t for ln in LINES for t in ln["tokens"]]
    merged_5_tokens = ["5" if t.startswith("5_") else t for t in all_tokens]
    consonant_tokens = [t for t in all_tokens if GLYPH_META[t]["category"] != "vowel_candidate"]
    consonant_merged = ["5" if t.startswith("5_") else t for t in consonant_tokens]

    counts = Counter(all_tokens)
    total = len(all_tokens)
    key_rows: list[dict[str, Any]] = []
    for glyph in list(GLYPH_META.keys()):
        c = counts[glyph]
        meta = GLYPH_META[glyph]
        key_rows.append({
            "glyph": glyph,
            "strict_value": meta["strict_value"],
            "count": c,
            "pct": round(100.0 * c / total, 2),
            "category": meta["category"],
            "note": meta["note"],
        })

    line_rows: list[dict[str, Any]] = []
    for ln in LINES:
        line_rows.append({
            "line_id": ln["line_id"],
            "card_id": ln["card_id"],
            "line": ln["line"],
            "token_count": len(ln["tokens"]),
            "tokens_separated": " ".join(ln["tokens"]),
            "raw_transcription": ln["raw_transcription"],
            "status": "transcribed_undeciphered",
            "notes": ln["notes"],
        })

    metrics = {
        "cards_total": 1,
        "transcribed_lines": len(LINES),
        "transcribed_tokens": total,
        "punctuation_marks": 2,
        "distinct_glyphs_strict": len(counts),
        "distinct_glyphs_if_5_merged": len(set(merged_5_tokens)),
        "vowel_candidate_tokens": total - len(consonant_tokens),
        "consonant_tokens": len(consonant_tokens),
        "distinct_consonant_glyphs_strict": len(set(consonant_tokens)),
        "distinct_consonant_glyphs_if_5_merged": len(set(consonant_merged)),
        "mapped_plaintext_tokens": 0,
        "index_of_coincidence_strict": index_of_coincidence(all_tokens),
        "index_of_coincidence_if_5_merged": index_of_coincidence(merged_5_tokens),
        "index_of_coincidence_consonants_strict": index_of_coincidence(consonant_tokens),
        "index_of_coincidence_consonants_if_5_merged": index_of_coincidence(consonant_merged),
    }

    verified = {
        "catalogue_id": 5477,
        "hcportal_id": 1114,
        "title": "Budapest cipher postcard to Etelka Lutz",
        "shelfmark": "Historic Ciphers Portal 1114, Tobias Schrodel cryptographic postcard collection",
        "date_postmark": "1912-01-04 (BUDAPEST / 912 JAN 4 - N 12)",
        "recipient_address": "Onagysaga Lutz Etelka urholgynek, Budapest, Ulloi ut 16-11 [alt: 16-II]",
        "language_context": "Hungarian (clear address cursive; ciphertext language unconfirmed)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "extent": "Full high-res transcription and paleographic correction complete; cryptogram remains unbroken and mathematically underdetermined (9 consonant tokens across 8-9 distinct symbols, 0-1 repeats).",
        "method": "Direct paleographic audit on unconverted 3468x2298 front/back scans plus watermark-separated luminance thresholding and negative-result rule testing.",
        "prior_art_status": "Earlier public note at JOPPA5/hcsolve (hcp-1114, 2026-11-03) likewise left the card undeciphered (partial transcription only). High-res 3468x2298 inspection corrects three ink/bar observations attributed to watermark overlap and pen-lift.",
        "paleographic_corrections": [
            "L1#5 (I): full top and bottom serif bars are in the same dark ink as the stem; no separate lighter-ink overbar.",
            "L1#7 (III): continuous top and bottom serif bars are in the same dark ink as the three stems; no separate lighter-ink overbar.",
            "L2#9 (5_detached_cap): no extra overbar above the digit; same downward-hooked horizontal cap as L2#7 (5_joined) with a ~5 px pen-lift gap from the stem. Kept distinct in key TSV to avoid silent merge.",
            "Address line 4: street detail reads 16-11 (two slanted entrance-hooked 1s matching the 1 in 16); 16-II (2nd floor) retained as alternate reading.",
            "Stamp check: intact green 5 filler Hungarian stamp with Budapest postmark; no writing visible around or beneath the stamp.",
        ],
        "negative_rule_tests": run_csokolom_rule_tests(),
        "metrics": metrics,
        "key_table": key_rows,
        "lines": line_rows,
        "archive_images": ARCHIVE_IMAGES,
    }
    return key_rows, line_rows, verified


def write_outputs(key_rows: list[dict[str, Any]], line_rows: list[dict[str, Any]], verified: dict[str, Any]) -> None:
    with (HERE / "cat5477_key.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["glyph", "strict_value", "count", "pct", "category", "note"],
            delimiter="\t",
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(key_rows)

    with (HERE / "cat5477_lines.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["line_id", "card_id", "line", "token_count", "tokens_separated", "raw_transcription", "status", "notes"],
            delimiter="\t",
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(line_rows)

    with (HERE / "cat5477_verified.json").open("w", encoding="utf-8", newline="\n") as f:
        json.dump(verified, f, indent=2, ensure_ascii=False)
        f.write("\n")


def check_existing(key_rows: list[dict[str, Any]], line_rows: list[dict[str, Any]], verified: dict[str, Any]) -> int:
    ok = True
    json_path = HERE / "cat5477_verified.json"
    if not json_path.is_file():
        print("FAIL: missing cat5477_verified.json (run with --write first)")
        return 1
    actual_json = json.loads(json_path.read_text(encoding="utf-8"))
    if actual_json != verified:
        print("FAIL: cat5477_verified.json differs from computed output")
        ok = False

    key_path = HERE / "cat5477_key.tsv"
    if not key_path.is_file():
        print("FAIL: missing cat5477_key.tsv")
        return 1
    with key_path.open("r", encoding="utf-8") as f:
        actual_key = list(csv.DictReader(f, delimiter="\t"))
    expected_key = [{k: str(v) for k, v in r.items()} for r in key_rows]
    if actual_key != expected_key:
        print("FAIL: cat5477_key.tsv differs from computed output")
        ok = False

    lines_path = HERE / "cat5477_lines.tsv"
    if not lines_path.is_file():
        print("FAIL: missing cat5477_lines.tsv")
        return 1
    with lines_path.open("r", encoding="utf-8") as f:
        actual_lines = list(csv.DictReader(f, delimiter="\t"))
    expected_lines = [{k: str(v) for k, v in r.items()} for r in line_rows]
    if actual_lines != expected_lines:
        print("FAIL: cat5477_lines.tsv differs from computed output")
        ok = False

    if ok:
        m = verified["metrics"]
        print(
            f"PASS (read-only): cat5477 tokens={m['transcribed_tokens']}, "
            f"glyphs_strict={m['distinct_glyphs_strict']}, "
            f"glyphs_if_5_merged={m['distinct_glyphs_if_5_merged']}, "
            f"IC_strict={m['index_of_coincidence_strict']}, "
            f"IC_if_5_merged={m['index_of_coincidence_if_5_merged']}, "
            f"verdict={verified['verdict']}"
        )
        return 0
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Replay Cat #5477 (HCPortal 1114) transcription and metrics.")
    ap.add_argument("--write", action="store_true", help="Regenerate TSV and JSON files on disk.")
    args = ap.parse_args()
    key_rows, line_rows, verified = build_payload()
    if args.write:
        write_outputs(key_rows, line_rows, verified)
        print("WROTE: cat5477_key.tsv, cat5477_lines.tsv, cat5477_verified.json")
        return 0
    return check_existing(key_rows, line_rows, verified)


if __name__ == "__main__":
    sys.exit(main())
