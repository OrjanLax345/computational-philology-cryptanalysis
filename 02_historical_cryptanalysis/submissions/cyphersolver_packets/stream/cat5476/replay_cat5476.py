#!/usr/bin/env python3
"""Deterministic draft transcription & paleographic replay for Cat #5476 (HCPortal 1112).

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
        "line_id": "L1",
        "card_id": "hcp1112_pic",
        "line": 1,
        "tokens": ["M_arch", "eq", "g_loop", "c_plain", "s_wave", "eq", "d1", "d2", "d1", "d9", "tilde", "d0", "d8", "d8", "d0", "slash", "P_hook", "eq", "N_double"],
        "notes": "Upper right beneath printed verse; faint dot visible above final d0 before slash.",
    },
    {
        "line_id": "L2",
        "card_id": "hcp1112_pic",
        "line": 2,
        "tokens": ["d1", "d1", "OCCL", "times", "d1", "d9", "D_rev_c", "d9", "d1", "slash", "D_rev_c", "n_arch", "d1", "d9"],
        "notes": "Middle-left strokes heavily crossed by watermark CIPHERS / sichere.it.",
    },
    {
        "line_id": "L3",
        "card_id": "hcp1112_pic",
        "line": 3,
        "tokens": ["d1", "dash", "d8", "OCCL", "d1", "d1", "d8", "tilde", "d0", "P_hook"],
        "notes": "Ends cleanly with a pencil period after P_hook; watermark CIPH obscures token 4.",
    },
    {
        "line_id": "L4",
        "card_id": "hcp1112_pic",
        "line": 4,
        "tokens": ["D_rev_c", "d9", "d1", "OCCL", "d9", "c_plain", "t_cross", "d1", "d9", "dash", "times", "d2", "d7", "d0", "slash", "d1", "d9"],
        "notes": "Right side shows d2 d7 . d0 / d1 d9 partly behind watermark Tobias.",
    },
    {
        "line_id": "L5",
        "card_id": "hcp1112_pic",
        "line": 5,
        "tokens": ["dash", "d1", "d2", "OCCL", "P_hook", "caret", "u_dot", "n_dot", "OCCL", "slash", "d9", "d1", "d9"],
        "notes": "Transitions from digits into dotted curves (u_dot, n_dot), then ends / d9 d1 d9.",
    },
    {
        "line_id": "L6",
        "card_id": "hcp1112_pic",
        "line": 6,
        "tokens": ["c_dot", "H_stroke", "i_dot", "n_dot", "n_arch", "i_dot", "c_dot", "n_dot", "OCCL", "slash", "P_hook"],
        "notes": "Composed primarily of dotted/plain curved strokes; right end obscured by watermark ORTAL.",
    },
    {
        "line_id": "L7",
        "card_id": "hcp1112_pic",
        "line": 7,
        "tokens": ["d1", "tilde", "dash", "d8", "eq", "slash", "c_plain", "h_loop", "tilde", "eq", "d1", "slash", "d1", "d8", "d2", "P_hook", "eq", "N_double", "times", "n_arch", "OCCL", "eq", "N_double"],
        "notes": "Bottom edge; echoes L1 ending P_hook eq N_double. Extreme right strokes faintly worn.",
    },
]

GLYPH_META: dict[str, tuple[str, str]] = {
    "d1": ("arabic_digit", "Diagonal-ticked numeral 1 shape (highest-frequency sign)."),
    "d9": ("arabic_digit", "Numeral 9 shape; frequently follows d1 (d1 d9) and precedes d1 (d9 d1)."),
    "d8": ("arabic_digit", "Figure-8 shape; appears doubled in L1 (d0 d8 d8 d0) and after d1 in L3/L7."),
    "d0": ("arabic_digit", "Oval 0 shape; dot visible above L1#15 in high-res crop."),
    "d2": ("arabic_digit", "Numeral 2 shape (L1, L4, L5, L7)."),
    "d7": ("arabic_digit", "Numeral 7-like hooked vertical stroke (L4)."),
    "eq": ("math_symbol", "Double horizontal bar (=); occurs in L1 and L7 (3x before N_double)."),
    "slash": ("math_symbol", "Tall forward slash (/); candidate letter or word separator."),
    "dash": ("math_symbol", "Single horizontal bar (-)."),
    "times": ("math_symbol", "Crossed diagonal x-mark (L2, L4, L7)."),
    "tilde": ("wave_symbol", "Low horizontal wave/double-curve (L1, L3, L7)."),
    "caret": ("angular_symbol", "Inverted V peak (L5)."),
    "P_hook": ("hook_symbol", "Tall rounded-top vertical hook (L1, L3, L5, L6, L7)."),
    "N_double": ("double_stroke", "Narrow paired slanted strokes curling right at base (L1 end, L7 x2)."),
    "M_arch": ("double_stroke", "Wide two-arch cursive M/n-like initial stroke on L1 (kept separate from N_double)."),
    "H_stroke": ("double_stroke", "Paired strokes joined diagonally like N/H/u on L6 (kept separate from N_double)."),
    "D_rev_c": ("curve_plain", "Right-facing open semicircle (reverse c)."),
    "c_plain": ("curve_plain", "Left-facing open semicircle without interior dot."),
    "c_dot": ("curve_dotted", "Left-facing open semicircle with interior dot (L6)."),
    "n_arch": ("curve_plain", "Downward-facing arch without interior dot (L2, L6, L7)."),
    "n_dot": ("curve_dotted", "Downward-facing arch with interior dot (L5, L6)."),
    "u_dot": ("curve_dotted", "Upward-facing cup with interior dot (L5)."),
    "i_dot": ("dotted_stroke", "Slanted stroke with crisp dot directly above (L6)."),
    "g_loop": ("letter_like", "Single gamma/loop stroke (L1#3)."),
    "s_wave": ("letter_like", "Short curved s-like hook (L1#5)."),
    "t_cross": ("letter_like", "Tall crossed vertical stroke (L4#7)."),
    "h_loop": ("letter_like", "Tall loop stroke immediately following c_plain on L7#8 (possible ch/digraph or distinct sign)."),
    "OCCL": ("occluded", "Position obscured by portal watermark text or worn pencil; excluded from IC/distinct counts."),
}

ARCHIVE_IMAGES: list[dict[str, Any]] = [
    {
        "file": "hcp1112_3396_large.jpg",
        "url": "https://api.hcportal.eu/media/3396/conversions/cpc_1898--31_DE__DE_Renntlingen__pic-large.jpg",
        "bytes": 210931,
        "sha256": "c181daa84d28fdaa3b374c3ec8e3a04e6409972e0fb2b2eec1b9d9fd84673d71",
        "side": "picture (large conversion)",
        "size": "1024x679",
    },
    {
        "file": "hcp1112_pic_orig.jpg",
        "url": "https://api.hcportal.eu/media/3396/cpc_1898--31_DE__DE_Renntlingen__pic.jpg",
        "bytes": 1479039,
        "sha256": "3513d69f98d419aa4880618da30813f190d8f97abab9f98d0a06d525375e5091",
        "side": "picture (unconverted original)",
        "size": "3468x2298",
    },
    {
        "file": "hcp1112_adr_orig.jpg",
        "url": "https://api.hcportal.eu/media/3397/cpc_1898--31_DE__DE_Renntlingen__adr.jpg",
        "bytes": 732493,
        "sha256": "c1fc5cc404cf1c9fce9c4cf972a10eee5c8acb0e10bfa4bc671417c992e59cad",
        "side": "address (unconverted original)",
        "size": "3468x2298",
    },
]


def calc_ic(tokens: list[str]) -> float:
    n = len(tokens)
    if n < 2:
        return 0.0
    cnt = Counter(tokens)
    return round(sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1)), 4)


def build_payload() -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    all_raw = [t for ln in LINES for t in ln["tokens"]]
    clear_toks = [t for t in all_raw if t != "OCCL"]
    counts = Counter(all_raw)
    n_clear = len(clear_toks)
    ic_clear = calc_ic(clear_toks)

    key_rows: list[dict[str, Any]] = []
    for glyph, (cat, note) in GLYPH_META.items():
        c = counts[glyph]
        pct = 0.0 if glyph == "OCCL" else round(100.0 * c / n_clear, 2)
        key_rows.append({
            "glyph": glyph,
            "strict_value": "[occluded]" if glyph == "OCCL" else "[undeciphered]",
            "count": c,
            "pct_of_clear": pct,
            "category": cat,
            "note": note,
        })

    line_rows: list[dict[str, Any]] = []
    for ln in LINES:
        occl_n = sum(1 for t in ln["tokens"] if t == "OCCL")
        line_rows.append({
            "line_id": ln["line_id"],
            "card_id": ln["card_id"],
            "line": ln["line"],
            "token_count": len(ln["tokens"]),
            "occluded_count": occl_n,
            "tokens_separated": " ".join(ln["tokens"]),
            "status": "draft_transcribed_undeciphered",
            "notes": ln["notes"],
        })

    bgs: Counter[str] = Counter()
    for ln in LINES:
        toks = ln["tokens"]
        for a, b in zip(toks, toks[1:]):
            if a != "OCCL" and b != "OCCL":
                bgs[f"{a} {b}"] += 1
    repeated_bigrams = [{"bigram": k, "count": v} for k, v in bgs.most_common() if v >= 2]

    metrics = {
        "cards_total": 1,
        "transcribed_lines": len(LINES),
        "total_slots_incl_occluded": len(all_raw),
        "clear_tokens": n_clear,
        "occluded_slots": counts["OCCL"],
        "distinct_clear_glyphs": len(set(clear_toks)),
        "mapped_plaintext_tokens": 0,
        "index_of_coincidence_clear": ic_clear,
    }

    verified = {
        "catalogue_id": 5476,
        "hcportal_id": 1112,
        "title": "Nebelhohle cipher postcard to Emil Beck",
        "shelfmark": "Historic Ciphers Portal 1112, Tobias Schrodel cryptographic postcard collection",
        "postmark": "HO[N]AU / 31. ? 98 / WURTT. (5 Pfennig green K. WURTT. POST stamp)",
        "recipient_address": "Herrn Emil Beck, Kaufmann, in Reutlingen, [street partly worn beneath watermark, ends '8'?]",
        "picture_signature_clear": "Herzlichen Gruss L. Tressler [alt: L. Trepler / L. Trefler]",
        "language_context": "German (clear address, printed verses, and pencil signature)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "extent": "Unbroken draft transcription and archival metadata record; heavy portal watermark overlaps 7 line slots across a mixed 27-sign pencil system (digits, math marks, and dotted/plain arcs). No forced plaintext break claimed.",
        "method": "Unconverted 3468x2298 front/back inspection plus inverted blue-minus-red (B-R) channel watermark suppression to recover faint graphite strokes, followed by frequency/bigram analysis.",
        "prior_art_status": "No prior solution located in public repositories checked.",
        "metrics": metrics,
        "repeated_bigrams": repeated_bigrams,
        "structural_anchors": [
            "d1 d9 appears 6x (L1, L2 x2, L4 x2, L5); d9 d1 appears 3x (L2, L4, L5).",
            "P_hook eq N_double appears at L1 end (after slash) and inside L7 (after d1 d8 d2).",
            "eq N_double appears 3x (L1 end, L7 x2).",
            "L1 contains symmetric d0 d8 d8 d0; L3 contains d1 d1 d8; L5 ends slash d9 d1 d9.",
            "L6 shifts noticeably to dotted/plain curved signs (c_dot, n_dot, n_arch, i_dot).",
        ],
        "key_table": key_rows,
        "lines": line_rows,
        "archive_images": ARCHIVE_IMAGES,
    }
    return key_rows, line_rows, verified


def write_outputs(key_rows: list[dict[str, Any]], line_rows: list[dict[str, Any]], verified: dict[str, Any]) -> None:
    with (HERE / "cat5476_key.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["glyph", "strict_value", "count", "pct_of_clear", "category", "note"],
            delimiter="\t",
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(key_rows)

    with (HERE / "cat5476_lines.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["line_id", "card_id", "line", "token_count", "occluded_count", "tokens_separated", "status", "notes"],
            delimiter="\t",
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(line_rows)

    with (HERE / "cat5476_verified.json").open("w", encoding="utf-8", newline="\n") as f:
        json.dump(verified, f, indent=2, ensure_ascii=False)
        f.write("\n")


def check_existing(key_rows: list[dict[str, Any]], line_rows: list[dict[str, Any]], verified: dict[str, Any]) -> int:
    ok = True
    jpath = HERE / "cat5476_verified.json"
    if not jpath.is_file():
        print("FAIL: missing cat5476_verified.json (run with --write first)")
        return 1
    if json.loads(jpath.read_text(encoding="utf-8")) != verified:
        print("FAIL: cat5476_verified.json mismatch")
        ok = False
    with (HERE / "cat5476_key.tsv").open("r", encoding="utf-8") as f:
        if list(csv.DictReader(f, delimiter="\t")) != [{k: str(v) for k, v in r.items()} for r in key_rows]:
            print("FAIL: cat5476_key.tsv mismatch")
            ok = False
    with (HERE / "cat5476_lines.tsv").open("r", encoding="utf-8") as f:
        if list(csv.DictReader(f, delimiter="\t")) != [{k: str(v) for k, v in r.items()} for r in line_rows]:
            print("FAIL: cat5476_lines.tsv mismatch")
            ok = False
    if ok:
        m = verified["metrics"]
        print(
            f"PASS (read-only): cat5476 lines={m['transcribed_lines']}, "
            f"clear={m['clear_tokens']}, occl={m['occluded_slots']}, "
            f"distinct={m['distinct_clear_glyphs']}, IC={m['index_of_coincidence_clear']}, "
            f"verdict={verified['verdict']}"
        )
        return 0
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Replay Cat #5476 (HCPortal 1112) draft transcription.")
    ap.add_argument("--write", action="store_true", help="Regenerate TSV and JSON files on disk.")
    args = ap.parse_args()
    key_rows, line_rows, verified = build_payload()
    if args.write:
        write_outputs(key_rows, line_rows, verified)
        m = verified["metrics"]
        print(
            f"WROTE: cat5476_key.tsv, cat5476_lines.tsv, cat5476_verified.json "
            f"(clear={m['clear_tokens']}, occl={m['occluded_slots']}, "
            f"distinct={m['distinct_clear_glyphs']}, IC={m['index_of_coincidence_clear']})"
        )
        return 0
    return check_existing(key_rows, line_rows, verified)


if __name__ == "__main__":
    sys.exit(main())
