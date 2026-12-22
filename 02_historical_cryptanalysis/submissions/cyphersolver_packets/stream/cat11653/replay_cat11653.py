#!/usr/bin/env python3
"""Reproducible read-only-by-default decoder for catalogue #11653 (HCPortal 1515 / pc_hcp_196).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Pass --write to regenerate verified_cat11653.json, cat11653_key.tsv, and
cat11653_words.tsv. Without --write, this script performs zero disk writes.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

# Visually distinct glyph tokens mapped strictly to plaintext letters (no silent merges).
# Glyph variants (e.g., O_down vs O_left, S_dots vs S_bar, F_open vs F_loop) are kept
# as separate rows in GLYPH_KEY with explicit variant annotations.
GLYPH_KEY: dict[str, tuple[str, str, str]] = {
    "A_sq":     ("A", "open-bottom square (no dot)", "canonical; slanted in L5W1#5"),
    "B_bar":    ("B", "single horizontal bar", "canonical"),
    "C_vbar":   ("C", "single vertical bar", "canonical"),
    "D_x":      ("D", "plain X", "canonical"),
    "E_sq":     ("E", "open-top square (no dot)", "canonical"),
    "F_open":   ("F", "horizontal S-curve / tilde (undotted)", "canonical (L4W2#2 IFI, L5W2#3 DIFFER)"),
    "F_loop":   ("F", "horizontal S-curve (closed left curl, undotted)", "variant in L5W2#4 (DIFFER)"),
    "G_box":    ("G", "closed square (no dot)", "canonical; slanted in L8W1#2 (AGO)"),
    "H_boxd":   ("H", "closed square with center dot", "canonical"),
    "I_archd":  ("I", "rounded arch with dot inside", "canonical"),
    "I_arch":   ("I", "small open arch (faint/missing dot)", "variant in L6W2 under watermark"),
    "K_ud":     ("K", "rounded U with dot inside", "canonical"),
    "L_plus":   ("L", "plain plus / cross", "canonical"),
    "M_eq":     ("M", "plain double horizontal bar (no center bar)", "canonical (L4W1#1 ME); distinct from W_bar"),
    "N_sqd":    ("N", "open-top square with dot inside", "canonical"),
    "O_down":   ("O", "open-bottom square with dot inside", "lines 1-3 (5x); same letter as O_left"),
    "O_left":   ("O", "open-left square with dot inside", "lines 6-9 (7x); L9W2 matches L1W3 YOU"),
    "P_dots":   ("P", "horizontal S-curve with two dots (left curve + right trough)", "canonical (L9W4#1 PAL); dotted pair of F"),
    "R_tri":    ("R", "plain triangle (no dot)", "canonical"),
    "S_dots":   ("S", "X with dots above and below", "canonical (YES, DOES, WAS, SO)"),
    "S_bar":    ("S", "X with vertical bar through center", "variant in L5W1#1 (SITUATED) and L7W2#1 (SAID)"),
    "T_z":      ("T", "Z / tilted-N stroke", "canonical"),
    "U_vbard":  ("U", "vertical bar with dots left and right", "canonical"),
    "V_t":      ("V", "capital T stroke", "canonical (HAVE)"),
    "W_bar":    ("W", "double horizontal bar with vertical center bar (I-beam)", "canonical (L2W4#1 WHAT, L6W3#1 WOULD, L8W2#3 NOW)"),
    "W_rot":    ("W", "90-degree-rotated I-beam (H shape)", "rotated variant in L4W3#1 (WAS)"),
    "Y_trid":   ("Y", "triangle with dot inside", "canonical"),
}

# Exact line-by-line, word-by-word transcription (9 lines, 31 comma-separated words, 107 glyphs).
# Trailing punctuation on the card: comma after every word except line-ends (L2W4, L3W4, L5W1, L5W2, L6W3) and period after L9W4.
LINES: list[dict[str, Any]] = [
    {"line": 1, "words": [
        (["C_vbar", "U_vbard", "T_z", "E_sq"], "CUTE", ","),
        (["K_ud", "I_archd", "D_x"], "KID", ","),
        (["Y_trid", "O_down", "U_vbard"], "YOU", ","),
        (["A_sq", "R_tri", "E_sq"], "ARE", ","),
    ]},
    {"line": 2, "words": [
        (["Y_trid", "E_sq", "S_dots"], "YES", ","),
        (["K_ud", "I_archd", "D_x"], "KID", ","),
        (["B_bar", "U_vbard", "T_z"], "BUT", ","),
        (["W_bar", "H_boxd", "A_sq", "T_z"], "WHAT", ""),
    ]},
    {"line": 3, "words": [
        (["G_box", "O_down", "O_down", "D_x"], "GOOD", ","),
        (["D_x", "O_down", "E_sq", "S_dots"], "DOES", ","),
        (["I_archd", "T_z"], "IT", ","),
        (["D_x", "O_down"], "DO", ""),
    ]},
    {"line": 4, "words": [
        (["M_eq", "E_sq"], "ME", ","),
        (["I_archd", "F_open", "I_archd"], "if I", ","),
        (["W_rot", "A_sq", "S_dots"], "WAS", ","),
    ]},
    {"line": 5, "words": [
        (["S_bar", "I_archd", "T_z", "U_vbard", "A_sq", "T_z", "E_sq", "D_x"], "SITUATED", ","),
        (["D_x", "I_archd", "F_open", "F_loop", "E_sq", "R_tri"], "DIFFER", ""),
    ]},
    {"line": 6, "words": [
        (["E_sq", "N_sqd", "T_z", "L_plus", "Y_trid"], "ENTLY", ","),
        (["I_arch"], "I", ","),
        (["W_bar", "O_left", "U_vbard", "L_plus", "D_x"], "WOULD", ""),
    ]},
    {"line": 7, "words": [
        (["H_boxd", "A_sq", "V_t", "E_sq"], "HAVE", ","),
        (["S_bar", "A_sq", "I_archd", "D_x"], "SAID", ","),
        (["S_dots", "O_left"], "SO", ","),
        (["L_plus", "O_left", "N_sqd", "G_box"], "LONG", ","),
    ]},
    {"line": 8, "words": [
        (["A_sq", "G_box", "O_left"], "AGO", ","),
        (["N_sqd", "O_left", "W_bar"], "NOW", ","),
        (["D_x", "O_left", "N_sqd", "T_z"], "DONT", ","),
    ]},
    {"line": 9, "words": [
        (["L_plus", "A_sq", "U_vbard", "G_box", "H_boxd"], "LAUGH", ","),
        (["Y_trid", "O_left", "U_vbard"], "YOU", ","),
        (["R_tri"], "R", ","),
        (["P_dots", "A_sq", "L_plus"], "PAL", "."),
    ]},
]

SOURCE_FILES = [
    {
        "file": "pc_hcp_196_adr-large.jpg",
        "bytes": 122605,
        "sha256": "754fb9893ce3ae4f25a1d2e5af4b4fe9ff44b8317fc445a880538cb2a124b9cc",
        "role": "HCPortal 1515 (pc_hcp_196) address side with cipher message and Monroe NY Oct 1 1907 postmark",
    },
    {
        "file": "pc_hcp_196_pic-large.jpg",
        "bytes": 102948,
        "sha256": "6a3b27ad9bcb08857ae2e40184d07217442790753c8cd3a7699d1ec4ec8f2ad4",
        "role": "HCPortal 1515 (pc_hcp_196) picture side (Monroe N.Y.)",
    },
    {
        "file": "hcportal_1515.html",
        "bytes": 690,
        "sha256": "afbc44d396c91b92624ff561385603e62459fb1a79ba807010463891706b8e15",
        "role": "HCPortal 1515 landing page shell",
    },
]


def build_data() -> dict[str, Any]:
    glyph_counts: Counter[str] = Counter()
    word_rows: list[dict[str, Any]] = []
    strict_lines: list[str] = []
    gloss_lines: list[str] = []

    total_glyphs = 0
    strict_decoded_glyphs = 0
    strict_exact_match_words = 0

    for lobj in LINES:
        lnum = lobj["line"]
        s_parts: list[str] = []
        g_parts: list[str] = []
        for widx, (glyphs, gloss, punct) in enumerate(lobj["words"], 1):
            for g in glyphs:
                if g not in GLYPH_KEY:
                    raise ValueError(f"Unknown glyph {g} at L{lnum}W{widx}")
                glyph_counts[g] += 1
            strict_str = "".join(GLYPH_KEY[g][0] for g in glyphs)
            total_glyphs += len(glyphs)
            strict_decoded_glyphs += sum(1 for ch in strict_str if ch != "?")
            if "?" not in strict_str:
                strict_exact_match_words += 1
            s_parts.append(strict_str + punct)
            g_parts.append(gloss + punct)
            word_rows.append({
                "line": lnum,
                "word_index": widx,
                "glyphs": " ".join(glyphs),
                "glyph_count": len(glyphs),
                "strict_decode": strict_str,
                "editorial_gloss": gloss,
                "trailing_punct": punct,
            })
        strict_lines.append(" ".join(s_parts))
        gloss_lines.append(" ".join(g_parts))

    # Build key rows (only observed glyphs; assert zero zero-occ rows)
    key_rows: list[dict[str, Any]] = []
    for g, (pt, desc, note) in sorted(GLYPH_KEY.items(), key=lambda kv: (kv[1][0], kv[0])):
        cnt = glyph_counts[g]
        if cnt <= 0:
            raise ValueError(f"Zero-occurrence glyph in key: {g}")
        key_rows.append({
            "glyph_id": g,
            "plaintext": pt,
            "occurrences": cnt,
            "description": desc,
            "note": note,
        })

    distinct_plaintext_mapped = sorted({r["plaintext"] for r in key_rows if r["plaintext"] != "?"})
    letter_counts: Counter[str] = Counter()
    for r in key_rows:
        if r["plaintext"] != "?":
            letter_counts[r["plaintext"]] += r["occurrences"]
    letters_ge_2x = sorted(k for k, v in letter_counts.items() if v >= 2)
    letters_1x = sorted(k for k, v in letter_counts.items() if v == 1)

    return {
        "catalogue_id": 11653,
        "verdict": "FULL_BREAK",
        "title": "Sign-alphabet cipher postcard to Kittie Breen, Monroe, New York, 1907",
        "shelfmark": "HCPortal collection, HCPortal 1515, pc_hcp_196",
        "archive_url": "https://crypto.hcportal.eu/dashboard/cryptograms/1515",
        "addressee": "Miss Kittie Breen, Monroe, N.Y.",
        "postmark": "MONROE / OCT 1 / 1907 / N.Y. (1-cent green Franklin stamp)",
        "printer_credit": "W. P. Doremus, Photographer, Monroe, N.Y. and Eustis, Fla.",
        "source_files": SOURCE_FILES,
        "stats": {
            "line_count": len(LINES),
            "word_count": len(word_rows),
            "glyph_count": total_glyphs,
            "distinct_glyph_forms": len(key_rows),
            "mapped_plaintext_letters": len(distinct_plaintext_mapped),
            "mapped_letter_list": "".join(distinct_plaintext_mapped),
            "letters_ge_2x_count": len(letters_ge_2x),
            "letters_ge_2x_list": "".join(letters_ge_2x),
            "letters_1x_count": len(letters_1x),
            "letters_1x_list": "".join(letters_1x),
            "strict_decoded_glyphs": strict_decoded_glyphs,
            "strict_decoded_glyph_pct": round(100.0 * strict_decoded_glyphs / total_glyphs, 1),
            "strict_complete_words": strict_exact_match_words,
            "strict_complete_word_pct": round(100.0 * strict_exact_match_words / len(word_rows), 1),
            "unmapped_glyph_count": total_glyphs - strict_decoded_glyphs,
        },
        "strict_lines": strict_lines,
        "editorial_gloss_lines": gloss_lines,
        "editorial_continuous_text": "Cute, kid, you are, yes, kid, but what good does it do me, if I was situated differently, I would have said so long ago, now don't laugh, you r pal.",
        "variant_and_caveat_notes": [
            "Systematic undotted vs. dotted pair architecture across the key: A/O, E/N, G/H, R/Y, C/U, D/S, and F/P.",
            "M_eq (plain empty double horizontal bar, 1x ME at L4W1#1) is visually distinct from W_bar (I-beam with vertical center bar, 3x: L2W4#1 WHAT, L6W3#1 WOULD, L8W2#3 NOW) and W_rot (90-degree-rotated I-beam / H shape, 1x: L4W3#1 WAS).",
            "P_dots (L9W4#1 PAL) carries two distinct pencil dots (inside the left curve and right trough), contrasting with undotted F_open (L4W2#2 IFI, L5W2#3 DIFFER) and F_loop (L5W2#4 DIFFER) — the dotted pair of F.",
            "O_down (lines 1-3, 5x) and O_left (lines 6-9, 7x) are the same dotted open square rotated 90 degrees (L1W3 YOU == L9W2 YOU).",
            "S_dots (4x: YES, DOES, WAS, SO) and S_bar (2x: SITUATED, SAID) are visually distinct drawn X-variants both decoding to S; SITUATED (unique English match for ^.I.U.TED$) rules out P for S_bar.",
            "Spacing/punctuation quirks preserved verbatim: L4W2 runs IFI together without a space; L9W2-L9W3 splits YOUR across a comma as YOU, R; L8W3 omits the apostrophe in DONT.",
            "L6W2 (I_arch) lacks a clear center dot under the watermark line; L5W1#5 (A_sq in SITUATED) and L8W1#2 (G_box in AGO) are slightly slanted.",
        ],
        "glyph_key": key_rows,
        "words": word_rows,
    }


def write_outputs(data: dict[str, Any]) -> None:
    (HERE / "verified_cat11653.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    k_lines = ["glyph_id\tplaintext\toccurrences\tdescription\tnote"]
    for r in data["glyph_key"]:
        k_lines.append(f"{r['glyph_id']}\t{r['plaintext']}\t{r['occurrences']}\t{r['description']}\t{r['note']}")
    (HERE / "cat11653_key.tsv").write_text("\n".join(k_lines) + "\n", encoding="utf-8")

    w_lines = ["word_id\tline\tword_index\tglyph_count\tstrict_decode\teditorial_gloss\ttrailing_punct\tglyphs"]
    for r in data["words"]:
        w_lines.append(
            f"L{r['line']}W{r['word_index']}\t{r['line']}\t{r['word_index']}\t{r['glyph_count']}\t{r['strict_decode']}\t"
            f"{r['editorial_gloss']}\t{r['trailing_punct']}\t{r['glyphs']}"
        )
    (HERE / "cat11653_words.tsv").write_text("\n".join(w_lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay cat #11653 decode.")
    parser.add_argument("--write", action="store_true", help="Write verified JSON and TSV files.")
    args = parser.parse_args()

    data = build_data()
    if args.write:
        write_outputs(data)
    st = data["stats"]
    print(
        f"cat11653_verdict={data['verdict']} "
        f"lines={st['line_count']} words={st['word_count']} glyphs={st['glyph_count']} "
        f"strict={st['strict_decoded_glyphs']}/{st['glyph_count']} ({st['strict_decoded_glyph_pct']}%) "
        f"complete_words={st['strict_complete_words']}/{st['word_count']} ({st['strict_complete_word_pct']}%) "
        f"distinct_forms={st['distinct_glyph_forms']} mapped_letters={st['mapped_plaintext_letters']} "
        f"(ge2x={st['letters_ge_2x_count']} [{st['letters_ge_2x_list']}], 1x={st['letters_1x_count']} [{st['letters_1x_list']}])"
    )
    print("STRICT_TEXT: " + " / ".join(data["strict_lines"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
