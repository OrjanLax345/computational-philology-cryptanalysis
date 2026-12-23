#!/usr/bin/env python3
"""Deterministic replay and paleographic verification generator for cat5309 (HCPortal 911).

Read-only by default; pass --write to regenerate verified_cat5309.json,
cat5309_key.tsv, and cat5309_words.tsv.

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

BASE_DIR = Path(__file__).resolve().parent
IA_DIR = BASE_DIR / "_ia"

# Case-insensitive-safe canonical glyph IDs (zero silent merges!).
# Visually distinct variants are preserved separately:
#   - 1 vs 1_uml (umlaut double-tick over diagonal 1 in M4W2)
#   - l vs b (plain tall loop vs tall loop with exit hook/curl)
#   - u vs u_uml (plain vs double-tick in T1W2)
#   - 9 vs g vs y (straight sweeping descender vs looped descender vs open-cup descender)
#   - cap_U, cap_L, cap_C kept distinct from lowercase letters
WORDS_DATA = [
    ("T1", "T1W1", ["1", "n", "4"], "Top border line 1 after printed 'GRUSS aus'; 'n' could be Kurrent n/e"),
    ("T1", "T1W2", ["2", "i", "u_uml", "8", "n"], "Double-tick over 3rd glyph ('u_uml'); '8' is closed figure-8 (alt: Kurrent s/f/d)"),
    ("T1", "T1W3", ["u", "b", "n", "4"], "'u' could be Kurrent u/a/v; 'b' has exit curl"),
    ("T1", "T1W4", ["3", "n", "i", "1"], "Clear i-dot over 3rd glyph"),
    ("T2", "T2W1", ["n", "2", "1", "7", "n", "4", "2", "1"], "'7' has top-left curl + stem (distinct from crossbar '4' at pos 6; alt: z/f/y)"),
    ("M1", "M1W1", ["cap_U", "2", "1"], "Capital Kurrent U (alt: M/N/V/W) + 2 1"),
    ("M1", "M1W2", ["cap_L", "i", "r", "b", "n", "2"], "Capital Kurrent L (alt: S/f) + faint speck upper-left; 'r'/'n' Kurrent minims"),
    ("M2", "M2W1", ["5", "i", "n"], "Clear i-dot over 2nd glyph; digit 5 matches M4W3 and M5W3"),
    ("M2", "M2W2", ["a", "r", "h", "f"], "Kurrent minim cluster: 1st a/u/e, 2nd r/n/c, 3rd-4th tall loops h/f"),
    ("M2", "M2W3", ["3", "l", "r"], "Digit 3 + tall loop 'l' + minim 'r' (alt: e/v)"),
    ("M2", "M2W4", ["9", "cap_C", "l", "b"], "2nd glyph is ornate curved Kurrent C/E/G/k/d before l b"),
    ("M2", "M2W5", ["2"], "Standalone digit 2 spaced between M2W4 and underlined M2W6"),
    ("M2", "M2W6", ["1", "l", "2"], "UNDERLINED in original pencil; repeats identically as M3W2"),
    ("M3", "M3W1", ["2", "1", "4", "3", "f", "4", "4"], "6 digits + 1 letter; 3rd glyph open-angle '4' (no crossbar), 6th-7th crossbar '4'"),
    ("M3", "M3W2", ["1", "l", "2"], "Exact repeat of underlined M2W6"),
    ("M3", "M3W3", ["2", "b", "4"], "'b' shows small right exit hook"),
    ("M3", "M3W4", ["1", "m", "g", "f", "1"], "3-minim 'm' + looped descender 'g' + tall loop 'f/h'"),
    ("M4", "M4W1", ["1", "1", "y"], "Two identical '1' strokes (2nd slightly thicker) + open-cup looped descender 'y'"),
    ("M4", "M4W2", ["9", "1_uml", "2", "l", "2"], "Razor-sharp parallel double-tick '//' directly over '1' ('1_uml')"),
    ("M4", "M4W3", ["5", "f", "l"], "Crossbarred 'f' + tall loop 'l'"),
    ("M4", "M4W4", ["2", "f", "y", "1"], "Crossbarred 'f' + open-cup looped descender 'y' (matches M4W1)"),
    ("M5", "M5W1", ["1", "m"], "1st glyph stops at baseline with tiny hook (alt: long-s/f) + 3-minim 'm'"),
    ("M5", "M5W2", ["9", "l", "9", "b", "2"], "3rd glyph partly under watermark vertical stroke; 4th shows slight right curl ('b', alt: 'l')"),
    ("M5", "M5W3", ["5", "1", "4", "l", "b", "l", "2"], "Digit 5 top overlapped by descender of M4W4 'y'; clear l-b-l distinction"),
]

GLYPH_META = {
    "1": ("digit", "Diagonal straight stroke with small top-left hook"),
    "1_uml": ("digit_umlaut", "Diagonal '1' stroke with two parallel ticks '//' above (M4W2)"),
    "2": ("digit", "Looped handwritten digit 2"),
    "3": ("digit", "Two-arc handwritten digit 3"),
    "4": ("digit", "Open-angle handwritten digit 4 (with crossbar in M3W1 pos 6-7, T2W1 pos 6)"),
    "5": ("digit", "Handwritten digit 5 with upper-right curl"),
    "7": ("digit", "Curled-top glyph with down-left stem in T2W1 (distinct from '4'; alt: z/f/y)"),
    "8": ("digit", "Closed figure-8 glyph in T1W2 (alt: Kurrent s/f/d)"),
    "9": ("digit", "Top oval with straight sweeping down-left descender (alt: g/q)"),
    "a": ("letter", "Kurrent rounded vowel minim in M2W2 (alt: u/e)"),
    "b": ("letter", "Tall loop with small right exit curl/hook (kept distinct from plain 'l')"),
    "cap_C": ("capital", "Curved ornate Kurrent letter in M2W4 (alt: E/G/K/d)"),
    "cap_L": ("capital", "Tall looped capital Kurrent L in M1W2 (alt: S/f)"),
    "cap_U": ("capital", "Two-stroke capital Kurrent U in M1W1 (alt: M/N/V/W)"),
    "f": ("letter", "Tall loop with long descender and/or crossbar (Kurrent f/h)"),
    "g": ("letter", "Closed-oval descender looping right-up in M3W4 (kept distinct from '9' and 'y')"),
    "h": ("letter", "Tall double-loop Kurrent h in M2W2"),
    "i": ("letter", "Single short minim with dot (speck near cap_L in M1W2)"),
    "l": ("letter", "Plain tall upward loop without exit hook (kept distinct from 'b')"),
    "m": ("letter", "Three-minim Kurrent m"),
    "n": ("letter", "Two-minim Kurrent n (alt: e/r in tight joins)"),
    "r": ("letter", "Hooked Kurrent r minim (alt: e/v)"),
    "u": ("letter", "Plain two-stroke Kurrent u minim in T1W3 (alt: a/v)"),
    "u_uml": ("letter_umlaut", "Kurrent u/r strokes with two parallel ticks '//' above in T1W2"),
    "y": ("letter", "Open-cup top with down-left descender looping back right-up (kept distinct from '9' and 'g')"),
}

ARCHIVE_FILES = [
    ("pic_orig.jpg", "Unconverted HCPortal 911 picture-side scan (3410x2265 RGB)"),
    ("adr_orig.jpg", "Unconverted HCPortal 911 address-side scan (3410x2265 RGB)"),
    ("pic_large.jpg", "HCPortal 911 large conversion picture side (1024x680 RGB)"),
    ("adr_large.jpg", "HCPortal 911 large conversion address side (1024x680 RGB)"),
]

NEGATIVE_SWEEPS = [
    {
        "test": "German 1-to-1 monoalphabetic SA (all 24 words, 1_uml->1, b!=l, 40x6000)",
        "dict": "de_50k.txt (50,000 German frequency words)",
        "result": "0 readable German breaks (best dict_hits=10/24, score=-669.9)",
    },
    {
        "test": "German 1-to-1 monoalphabetic SA (all 24 words, 1_uml->1, b->l, 40x6000)",
        "dict": "de_50k.txt",
        "result": "0 readable German breaks (best dict_hits=12/24, score=-688.0)",
    },
    {
        "test": "Exact German CSP across 8 anchor words (strict & relaxed b->l, b!=l, m3w1 wildcard)",
        "dict": "de_50k.txt",
        "result": "0 solutions in all 4 CSP formulations",
    },
    {
        "test": "Pairwise German CSP: M5W2 (9 l 9 [l/b] 2) + M4W2 (9 1_uml 2 l 2)",
        "dict": "de_50k.txt (full 50k, both umlaut-collapsed and raw ä/ö/ü)",
        "result": "0 consistent German word pairs (ABABC + A[äöü]CBC = 0; ABACD + A[äöü]CBC = 0)",
    },
    {
        "test": "Leave-one-out CSP across 8 core middle-block words (24 subsets across 3 M5W2 readings)",
        "dict": "de_50k.txt (freq >= 30)",
        "result": "0 valid subsets for M5W2=9l9l2 and 9l9b2; 10 spurious hits only when dropping M5W3 and decoupling M5W2[2] using OCR artifact 'lhnen'",
    },
    {
        "test": "Homophonic many-to-1 SA (all & mid, forward & reversed, 25-30x5000-6000)",
        "dict": "de_50k.txt",
        "result": "Overfit vowel/consonant gibberish ('ein nneri sein...') with no coherent German text",
    },
    {
        "test": "Reversed 1-to-1 SA (word-separated & space-free stream, 25-35x5000-6000)",
        "dict": "de_50k.txt",
        "result": "0 breaks (stream best -12.485/quadgram vs ~-8.5 to -10.0 for genuine German)",
    },
    {
        "test": "Single-symbol digraph scan (1,2,l,4,f x ch,ei,ie,en,er,sch on M1-M5)",
        "dict": "de_50k.txt",
        "result": "0 candidates above threshold (dict_hits >= 12 or score > -460)",
    },
    {
        "test": "Space-free continuous 1-to-1 SA (ALL sep, ALL b->l, MID sep, 35x6000)",
        "dict": "de_50k.txt",
        "result": "0 breaks (best -13.315 to -14.048/quadgram)",
    },
    {
        "test": "Periodic IC (p=1..8, ALL merged & MID merged)",
        "dict": "intrinsic statistic",
        "result": "Flat high IC (0.0830-0.1054 ALL; 0.0848-0.1108 MID), inconsistent with long-key polyalphabetic flattening",
    },
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def word_pattern(tokens: list[str]) -> str:
    mapping: dict[str, str] = {}
    return "".join(mapping.setdefault(t, chr(65 + len(mapping))) for t in tokens)


def ic_of(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def merge_for_alt_ic(t: str) -> str:
    if t == "1_uml":
        return "1"
    if t == "b":
        return "l"
    return t


def build_payload(existing_archive: list[dict] | None = None) -> tuple[dict, list[dict], list[dict]]:
    flat_strict = [t for _, _, toks, _ in WORDS_DATA for t in toks]
    flat_merged = [merge_for_alt_ic(t) for t in flat_strict]
    digit_set = {"1", "1_uml", "2", "3", "4", "5", "7", "8", "9"}

    counts = Counter(flat_strict)
    init_c = Counter(toks[0] for _, _, toks, _ in WORDS_DATA)
    fini_c = Counter(toks[-1] for _, _, toks, _ in WORDS_DATA)
    med_c: Counter[str] = Counter()
    for _, _, toks, _ in WORDS_DATA:
        for t in toks[1:-1]:
            med_c[t] += 1

    key_rows = []
    for g in sorted(counts.keys()):
        gclass, desc = GLYPH_META[g]
        key_rows.append({
            "glyph": g,
            "class": gclass,
            "count": counts[g],
            "pct": round(100.0 * counts[g] / len(flat_strict), 1),
            "initial": init_c[g],
            "medial": med_c[g],
            "final": fini_c[g],
            "visual_description": desc,
        })

    word_rows = []
    for line_id, wid, toks, note in WORDS_DATA:
        word_rows.append({
            "word_id": wid,
            "line": line_id,
            "length": len(toks),
            "tokens": " ".join(toks),
            "pattern": word_pattern(toks),
            "notes": note,
        })

    dd = dl = ld = ll = 0
    for _, _, toks, _ in WORDS_DATA:
        for a, b in zip(toks, toks[1:]):
            ad, bd = (a in digit_set), (b in digit_set)
            if ad and bd:
                dd += 1
            elif ad and not bd:
                dl += 1
            elif not ad and bd:
                ld += 1
            else:
                ll += 1
    tot_pairs = dd + dl + ld + ll

    # Archive file digests: recompute from _ia/ if present, else reuse existing JSON metadata.
    archive_rows = []
    if IA_DIR.is_dir() and all((IA_DIR / fn).is_file() for fn, _ in ARCHIVE_FILES):
        for fn, desc in ARCHIVE_FILES:
            p = IA_DIR / fn
            archive_rows.append({
                "file": fn,
                "bytes": p.stat().st_size,
                "sha256": sha256_file(p),
                "description": desc,
            })
    elif existing_archive is not None:
        archive_rows = existing_archive
    else:
        raise FileNotFoundError("Neither _ia/ scans nor existing archive_files metadata are available.")

    stats = {
        "total_lines": 7,
        "total_words": len(WORDS_DATA),
        "total_tokens": len(flat_strict),
        "unique_strict_glyphs": len(counts),
        "digit_tokens": sum(1 for t in flat_strict if t in digit_set),
        "letter_tokens": sum(1 for t in flat_strict if t not in digit_set),
        "ic_strict": ic_of(flat_strict),
        "ic_if_1uml_b_merged": ic_of(flat_merged),
        "ic_mid_if_1uml_b_merged": ic_of([merge_for_alt_ic(t) for _, _, toks, _ in WORDS_DATA[5:] for t in toks]),
        "within_word_pairs": tot_pairs,
        "transitions": {
            "digit_to_digit": dd,
            "digit_to_letter": dl,
            "letter_to_digit": ld,
            "letter_to_letter": ll,
            "same_class_pct": round(100.0 * (dd + ll) / tot_pairs, 1),
            "cross_class_pct": round(100.0 * (dl + ld) / tot_pairs, 1),
        },
        "word_lengths": [len(toks) for _, _, toks, _ in WORDS_DATA],
        "period_ic_all_merged": {
            str(p): round(sum(ic_of(flat_merged[i::p]) for i in range(p)) / p, 4)
            for p in range(1, 9)
        },
    }

    payload = {
        "schema_version": 2,
        "target_id": 5309,
        "hcportal_id": 911,
        "source_slug": "cpc_1900-03-28_DE_Mitterfels_DE_Mitterfels_",
        "source_url": "https://crypto.hcportal.eu/dashboard/cryptograms/911",
        "verdict": "TRAFFIC_CARD_ONLY",
        "license": "MIT",
        "postal_metadata": {
            "date_postmark": "1900-03-28 (MITTERFELS / 28 / MAR / Vor. 10-11 / 00)",
            "stamp": "3 Pfennig Bavaria (BAYERN)",
            "addressee": "An Wohlgeboren Herrn Josef Bauer, Hilfs-Lehrer, in Mitterfels.",
            "printed_front_header": "GRUSS aus / GUTEN ABEND",
            "printed_poem": "Ein Freundesgruss, / Wie erquickend und labend, / Und wär' es auch nichts, als: / \"Guten Abend!\"",
            "printer_code": "E.B.&C.i.B. 9079.",
            "closing_initials": "O. L.",
            "trailing_note": "Faint penciled Kurrent note below five dashes '— — — — —' (illegible tail, preserved as unconfirmed).",
        },
        "archive_files": archive_rows,
        "stats": stats,
        "words": word_rows,
        "glyph_inventory": key_rows,
        "negative_sweeps": NEGATIVE_SWEEPS,
    }
    return payload, key_rows, word_rows


def write_tsv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Regenerate JSON and TSV deliverables.")
    args = ap.parse_args(argv)

    vj = BASE_DIR / "verified_cat5309.json"
    existing_arch = None
    if vj.is_file():
        existing_arch = json.loads(vj.read_text(encoding="utf-8")).get("archive_files")

    payload, key_rows, word_rows = build_payload(existing_arch)
    key_fields = ["glyph", "class", "count", "pct", "initial", "medial", "final", "visual_description"]
    word_fields = ["word_id", "line", "length", "tokens", "pattern", "notes"]

    if args.write:
        vj.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_tsv(BASE_DIR / "cat5309_key.tsv", key_fields, key_rows)
        write_tsv(BASE_DIR / "cat5309_words.tsv", word_fields, word_rows)
        print(f"WROTE verified_cat5309.json, cat5309_key.tsv, cat5309_words.tsv")

    st = payload["stats"]
    print(
        f"CAT5309 REPLAY: verdict={payload['verdict']} words={st['total_words']} "
        f"tokens={st['total_tokens']} unique_strict={st['unique_strict_glyphs']} "
        f"digits={st['digit_tokens']} letters={st['letter_tokens']} "
        f"IC_strict={st['ic_strict']:.4f} IC_merged={st['ic_if_1uml_b_merged']:.4f}"
    )

    if not args.write:
        if not vj.is_file():
            print("FAIL: verified_cat5309.json missing", file=sys.stderr)
            return 1
        on_disk = json.loads(vj.read_text(encoding="utf-8"))
        if on_disk != payload:
            print("FAIL: verified_cat5309.json drifted from replay output", file=sys.stderr)
            return 1
        print("REPLAY CHECK: PASS (read-only parity exact)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
