#!/usr/bin/env python3
"""Deterministic replay and generator for Cat #5312 (HCPortal 1099, May 1905).

Read-only by default: prints verification summary and exits 0 if on-disk artifacts
match computed outputs. Pass --write to regenerate JSON, TSVs, and REPORT markdown.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

LINES = [
    {
        "line_id": "L1",
        "line": 1,
        "tokens": ["J_hook", "X", "V_plain", "e_dot_below", "v_hook", "H", "+", "eta", "Z_bar", "+", "pi", "S_open"],
        "raw_transcription": "J X V e. v H + eta Z + pi S",
        "punctuation_marks": 0,
        "status": "transcribed_undeciphered",
        "notes": (
            "Follows plaintext header 'Hamburg ab. 10. 30.'. L1#4 has a sharp detached dot "
            "directly below lowercase e (kept separate from L2#13 e_dot_above). L1#5 v_hook "
            "has a curved top-right flourish (kept separate from L1#3 V_plain)."
        ),
    },
    {
        "line_id": "L2",
        "line": 2,
        "tokens": ["C", "v_hook", "corner_TR", "y_tail", "X", "+", "mu_2", "perp", "X", "arc_R", "u_sharp", "w_3", "e_dot_above", "corner_TL", "+"],
        "raw_transcription": "C v ┐ y X + mu perp X ) u w e' Gamma +",
        "punctuation_marks": 0,
        "status": "transcribed_undeciphered",
        "notes": (
            "L2#3 corner_TR (top bar left, stem right) and L2#14 corner_TL (top bar right, "
            "stem left) are opposite orientations and kept separate from L2#8 perp. L2#7 mu_2 "
            "(2 downstrokes) vs L2#12 w_3 (3 strokes) kept distinct. L2#13 has a clear detached "
            "dot directly above lowercase e."
        ),
    },
    {
        "line_id": "L3",
        "line": 3,
        "tokens": ["V_plain", "pi", "arc_R", "perp", "S_open"],
        "raw_transcription": "V . pi ) perp S .",
        "punctuation_marks": 2,
        "status": "transcribed_undeciphered",
        "notes": (
            "Mid-height dot sits left of L3#2 pi (absent on L1#11 pi); baseline period follows "
            "L3#5 S_open. Large visual spacing separates V_plain, dot+pi, and arc_R+perp+S_open."
        ),
    },
]

KEY_META = {
    "J_hook": ("stylized_letter", "Top bar sloping down-right, descending stem ending in bottom-left loop (L1#1)."),
    "X": ("geometric_or_letter", "Two crossing diagonal strokes (L1#2, L2#5, L2#9)."),
    "V_plain": ("letter_variant", "Sharp bottom V without right-top tail (L1#3, L3#1; kept separate from v_hook)."),
    "v_hook": ("letter_variant", "Sharp bottom V with curved right-top flourish (L1#5, L2#2; kept separate from V_plain)."),
    "e_dot_below": ("dotted_letter", "Cursive lowercase e with detached dark dot directly below (L1#4)."),
    "e_dot_above": ("dotted_letter", "Cursive lowercase e with detached dark dot directly above (L2#13)."),
    "H": ("letter", "Uppercase H with horizontal crossbar (L1#6)."),
    "+": ("geometric", "Orthogonal plus/cross stroke (L1#7, L1#10, L2#6, L2#15)."),
    "eta": ("greek_or_hook", "Arched top with long right stem hooking upward (L1#8)."),
    "Z_bar": ("letter", "German crossbarred uppercase Z (L1#9)."),
    "pi": ("greek", "Top horizontal bar with two slanted downstrokes (L1#11 bare, L3#2 preceded by mid-height dot)."),
    "S_open": ("letter_or_greek", "Curved S / final-sigma-like glyph (L1#12, L3#5 followed by baseline period)."),
    "C": ("arc", "Right-open curved arc (L2#1; opposite orientation to arc_R)."),
    "arc_R": ("arc", "Left-open curved arc / superset-like curve (L2#10, L3#3; opposite orientation to C)."),
    "corner_TR": ("corner_rotated", "Top horizontal bar extending left with right vertical stem, ┐ (L2#3)."),
    "corner_TL": ("corner_rotated", "Top horizontal bar extending right with left vertical stem, Γ (L2#14)."),
    "perp": ("corner_rotated", "Inverted T with horizontal base and upward stem, ⊥ (L2#8, L3#4)."),
    "y_tail": ("letter_variant", "Curved cup with left-slanting descender tail (L2#4; kept separate from u_sharp)."),
    "u_sharp": ("letter_variant", "Sharp-angled U/4-like glyph with straight right leg (L2#11; kept separate from y_tail)."),
    "mu_2": ("greek_or_multi", "Two-downstroke arch glyph resembling mu/n (L2#7; kept separate from w_3)."),
    "w_3": ("letter_or_multi", "Three-stroke cursive wave resembling w/m (L2#12; kept separate from mu_2)."),
}

ARCHIVE_IMAGES = [
    {
        "file": "pic_orig.jpg",
        "url": "https://api.hcportal.eu/media/3357/cpc_1905-05-21_DE_Hamburg_DE_Dulken__pic.jpg",
        "bytes": 1914174,
        "sha256": "6fa2c0d0da558b093f3bf2a152e240c3f27344f6961f284b59102043171c2644",
        "side": "picture (unconverted original)",
        "size": "3468x2298",
    },
    {
        "file": "adr_orig.jpg",
        "url": "https://api.hcportal.eu/media/3358/cpc_1905-05-21_DE_Hamburg_DE_Dulken__adr.jpg",
        "bytes": 743039,
        "sha256": "9fc5f2e6e08d896e1f991859a2516f6e87fb8df4900513d22108c9a23b0a0cf7",
        "side": "address (unconverted original)",
        "size": "3468x2298",
    },
    {
        "file": "pic_large.jpg",
        "url": "https://api.hcportal.eu/media/3357/conversions/cpc_1905-05-21_DE_Hamburg_DE_Dulken__pic-large.jpg",
        "bytes": 172322,
        "sha256": "7006b820a92e80d2817b0e234c7650857840938cbe21d705d3e5ad10e87c50ab",
        "side": "picture (large conversion)",
        "size": "1024x679",
    },
    {
        "file": "adr_large.jpg",
        "url": "https://api.hcportal.eu/media/3358/conversions/cpc_1905-05-21_DE_Hamburg_DE_Dulken__adr-large.jpg",
        "bytes": 104374,
        "sha256": "83269323fab10b88de54317617ff63ae47cd0513a1d447f98d376d512b29981e",
        "side": "address (large conversion)",
        "size": "1024x679",
    },
]

DE_P = {
    "E": 0.1740, "N": 0.0978, "I": 0.0755, "S": 0.0727, "R": 0.0700, "A": 0.0651,
    "T": 0.0615, "D": 0.0508, "H": 0.0476, "U": 0.0435, "L": 0.0344, "C": 0.0306,
    "G": 0.0301, "M": 0.0253, "O": 0.0251, "B": 0.0189, "W": 0.0189, "F": 0.0166,
    "K": 0.0121, "Z": 0.0113, "P": 0.0079, "V": 0.0067, "J": 0.0027, "Y": 0.0004,
    "X": 0.0003, "Q": 0.0002,
}


def calc_ioc(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def run_mc_comparison(n_tokens: int, ioc_strict: float, dist_strict: int, ioc_merged: float, dist_merged: int) -> dict:
    rng = random.Random(19050519)
    letters = list(DE_P.keys())
    weights = list(DE_P.values())
    trials = 10000
    de_iocs: list[float] = []
    de_dists: list[int] = []
    for _ in range(trials):
        s = rng.choices(letters, weights=weights, k=n_tokens)
        c = Counter(s)
        de_iocs.append(sum(v * (v - 1) for v in c.values()) / (n_tokens * (n_tokens - 1)))
        de_dists.append(len(c))
    mean_ioc = round(sum(de_iocs) / trials, 4)
    mean_dist = round(sum(de_dists) / trials, 2)
    p_ioc_strict = round(sum(x <= ioc_strict for x in de_iocs) / trials, 4)
    p_dist_strict = round(sum(x >= dist_strict for x in de_dists) / trials, 4)
    p_ioc_merged = round(sum(x <= ioc_merged for x in de_iocs) / trials, 4)
    p_dist_merged = round(sum(x >= dist_merged for x in de_dists) / trials, 4)
    unif_ioc = round(1.0 / 26.0, 4)
    return {
        "trials": trials,
        "seed": 19050519,
        "german_mono_mean_ioc": mean_ioc,
        "german_mono_mean_distinct": mean_dist,
        "p_ioc_le_strict": p_ioc_strict,
        "p_distinct_ge_strict": p_dist_strict,
        "p_ioc_le_merged_Ve": p_ioc_merged,
        "p_distinct_ge_merged_Ve": p_dist_merged,
        "uniform26_expected_ioc": unif_ioc,
        "interpretation": (
            f"Observed IC ({ioc_strict:.4f} strict, {ioc_merged:.4f} with V/v and e_dot variants merged) "
            f"sits near uniform-26 random ({unif_ioc:.4f}) and far below German monoalphabetic "
            f"({mean_ioc:.4f}, p={p_ioc_strict:.4f} strict / p={p_ioc_merged:.4f} merged), consistent "
            "with polyalphabetic, homophonic, or abbreviated encoding rather than simple German "
            "monoalphabetic substitution."
        ),
    }


def build_payload() -> dict:
    all_tokens = [tok for ln in LINES for tok in ln["tokens"]]
    n = len(all_tokens)
    counts = Counter(all_tokens)
    punct_total = sum(ln["punctuation_marks"] for ln in LINES)

    merged_ve = [
        t.replace("v_hook", "V_plain").replace("e_dot_below", "e_dot").replace("e_dot_above", "e_dot")
        for t in all_tokens
    ]
    merged_all_near = [
        t.replace("corner_TR", "corner").replace("corner_TL", "corner").replace("mu_2", "mw")
        .replace("w_3", "mw").replace("u_sharp", "uy").replace("y_tail", "uy")
        for t in merged_ve
    ]

    ioc_strict = calc_ioc(all_tokens)
    ioc_ve = calc_ioc(merged_ve)
    ioc_near = calc_ioc(merged_all_near)

    bgs = [(all_tokens[i], all_tokens[i + 1]) for i in range(n - 1)]
    rep_bgs_strict = sum(1 for v in Counter(bgs).values() if v > 1)
    bgs_ve = [(merged_ve[i], merged_ve[i + 1]) for i in range(n - 1)]
    rep_bgs_ve = sum(1 for v in Counter(bgs_ve).values() if v > 1)

    key_table = []
    for glyph in sorted(counts.keys()):
        cat, note = KEY_META[glyph]
        key_table.append({
            "glyph": glyph,
            "strict_value": "[undeciphered]",
            "count": counts[glyph],
            "pct": round(100.0 * counts[glyph] / n, 2),
            "category": cat,
            "note": note,
        })

    lines_out = []
    for ln in LINES:
        lines_out.append({
            "line_id": ln["line_id"],
            "card_id": "hcp1099_pic",
            "line": ln["line"],
            "token_count": len(ln["tokens"]),
            "tokens_separated": " ".join(ln["tokens"]),
            "raw_transcription": ln["raw_transcription"],
            "punctuation_marks": ln["punctuation_marks"],
            "status": ln["status"],
            "notes": ln["notes"],
        })

    return {
        "catalogue_id": 5312,
        "hcportal_id": 1099,
        "title": "Cipher postcard to Hilda Brand, 21 May 1905 (HCPortal 1099)",
        "shelfmark": "Tobias Schrodel historical cryptographic postcard collection, HCPortal cryptogram 1099, cpc_1905-05-21_DE_Hamburg_DE_Dulken_",
        "date_postmark_departure": "1905-05-19 (HAMBURG 19.5.05. 11-12V., green 5 Pf. Deutsches Reich stamp)",
        "date_postmark_arrival": "1905-05-21 (DULKEN 21.5.05. 8-9V. * * C)",
        "plaintext_header": "Hamburg ab. 10. 30.",
        "recipient_address": "Fraulein Hilda Brand, Dulken [Rhld / alt: Krefeld], Langestr.",
        "language_context": "German postal context; ciphertext language/system unconfirmed",
        "verdict": "TRAFFIC_CARD_ONLY",
        "extent": (
            "Full unconverted 3468x2298 high-res paleographic transcription and statistical audit "
            "complete (32 symbol tokens, 21 strict distinct glyphs, 13 singletons, 0 repeated bigrams). "
            "Cryptogram remains unbroken; low IC strongly rejects simple German monoalphabetic substitution."
        ),
        "method": (
            "Direct paleographic audit on unconverted 3468x2298 front/back originals with per-line "
            "and glyph-level zoom crops, Monte Carlo IC testing against German monoalphabetic text, "
            "and simulated-annealing / anchor-word checks."
        ),
        "paleographic_notes": [
            "Catalogue date 21 May 1905 matches the Dulken arrival postmark (21.5.05. 8-9V.); departure postmark on the green 5 Pf. stamp reads Hamburg 19.5.05. 11-12V.",
            "Two visually distinct V forms kept unmerged: V_plain (L1#3, L3#1) vs v_hook with curved right-top flourish (L1#5, L2#2).",
            "Two distinct dotted-e forms kept unmerged: e_dot_below (L1#4, sharp dark dot directly underneath) vs e_dot_above (L2#13, sharp dark dot directly above).",
            "Three distinct corner/T orientations kept unmerged: corner_TR (L2#3, ┐), corner_TL (L2#14, Γ), and perp (L2#8, L3#4, ⊥).",
            "Two opposite arcs kept unmerged: C (L2#1, open right) vs arc_R (L2#10, L3#3, open left).",
            "L2#7 mu_2 (2 downstrokes) vs L2#12 w_3 (3 strokes) and L2#4 y_tail vs L2#11 u_sharp kept distinct pending key recovery.",
            "L3 exhibits a mid-height dot immediately left of L3#2 pi (absent on L1#11 pi) and a baseline period following L3#5 S_open.",
            "api.hcportal.eu/api/v1/cryptograms/1099 returned HTTP 404; unconverted 3468x2298 media originals and 1024x679 large conversions downloaded cleanly.",
        ],
        "prior_art_status": "No public solution or transcription located for HCPortal 1099 / Hilda Brand (Dulken).",
        "metrics": {
            "cards_total": 1,
            "transcribed_lines": len(LINES),
            "transcribed_tokens": n,
            "punctuation_marks_L3": punct_total,
            "distinct_glyphs_strict": len(counts),
            "singleton_glyphs_strict": sum(1 for v in counts.values() if v == 1),
            "distinct_glyphs_merged_Ve": len(set(merged_ve)),
            "distinct_glyphs_merged_near_shapes": len(set(merged_all_near)),
            "repeated_bigrams_strict": rep_bgs_strict,
            "repeated_bigrams_merged_Ve": rep_bgs_ve,
            "mapped_plaintext_tokens": 0,
            "index_of_coincidence_strict": ioc_strict,
            "index_of_coincidence_merged_Ve": ioc_ve,
            "index_of_coincidence_merged_near_shapes": ioc_near,
        },
        "monte_carlo_german": run_mc_comparison(n, ioc_strict, len(counts), ioc_ve, len(set(merged_ve))),
        "negative_rule_tests": {
            "german_mono_sa_restarts_per_variant": 100,
            "german_mono_sa_variants": ["m1 (V/v + e_dot merged, 19 syms)", "m2 (+corner+mu/w merged, 17 syms)", "m3 (+u/y merged, 16 syms)"],
            "readable_plaintext_hits": [],
            "anchor_words_tested": ["LIEBE", "VIELE", "DEINE", "MEINE", "HEUTE", "REISE", "BEIDE", "KEINE", "SEINE", "WEISE", "LEISE"],
            "conclusion": "No coherent German plaintext recovered under monoalphabetic SA or opening anchor checks; statistical IC profile rejects plain German monoalphabetic substitution.",
        },
        "key_table": key_table,
        "lines": lines_out,
        "archive_images": ARCHIVE_IMAGES,
    }


def render_key_tsv(payload: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["glyph", "strict_value", "count", "pct", "category", "note"])
    for r in payload["key_table"]:
        w.writerow([r["glyph"], r["strict_value"], r["count"], r["pct"], r["category"], r["note"]])
    return buf.getvalue()


def render_lines_tsv(payload: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["line_id", "card_id", "line", "token_count", "tokens_separated", "raw_transcription", "punctuation_marks", "status", "notes"])
    for r in payload["lines"]:
        w.writerow([
            r["line_id"], r["card_id"], r["line"], r["token_count"],
            r["tokens_separated"], r["raw_transcription"], r["punctuation_marks"],
            r["status"], r["notes"],
        ])
    return buf.getvalue()


def render_report(payload: dict) -> str:
    m = payload["metrics"]
    mc = payload["monte_carlo_german"]
    lines_md = [
        "# Cat #5312 — Hamburg to Dulken Cipher Postcard (HCPortal 1099, May 1905)",
        "",
        f"**Verdict:** `{payload['verdict']}` (unbroken short symbol cryptogram; full high-res paleographic record)",
        "**License:** MIT License",
        "",
        "## Summary",
        "",
        payload["extent"],
        "",
        "## Postal Metadata (Verified on Unconverted `3468x2298` Scans)",
        "",
        f"- **Plaintext header:** `{payload['plaintext_header']}`",
        f"- **Departure postmark:** `{payload['date_postmark_departure']}`",
        f"- **Arrival postmark:** `{payload['date_postmark_arrival']}` (catalogue date)",
        f"- **Recipient:** `{payload['recipient_address']}`",
        "",
        "## Transcribed Cipher Lines",
        "",
        "| Line | Count | Tokens | Punct | Notes |",
        "|---|---:|---|---:|---|",
    ]
    for ln in payload["lines"]:
        lines_md.append(
            f"| {ln['line_id']} | {ln['token_count']} | `{ln['tokens_separated']}` | {ln['punctuation_marks']} | {ln['notes']} |"
        )

    lines_md.extend([
        "",
        "## Paleographic Observations (Zero Silent Merges)",
        "",
    ])
    for note in payload["paleographic_notes"]:
        lines_md.append(f"- {note}")

    lines_md.extend([
        "",
        "## Glyph Inventory & Statistical Profile",
        "",
        f"- **Total cipher tokens:** `{m['transcribed_tokens']}` (`12 + 15 + 5`, plus `{m['punctuation_marks_L3']}` dots on L3)",
        f"- **Distinct glyphs (strict):** `{m['distinct_glyphs_strict']}` (`{m['singleton_glyphs_strict']}` singletons, `{m['repeated_bigrams_strict']}` repeated bigrams)",
        f"- **Index of Coincidence (strict):** `{m['index_of_coincidence_strict']:.4f}`",
        f"- **IoC if `V/v` and `e_dot` variants merged (`{m['distinct_glyphs_merged_Ve']}` glyphs):** `{m['index_of_coincidence_merged_Ve']:.4f}`",
        f"- **IoC if corner/mu/w/u/y variants also merged (`{m['distinct_glyphs_merged_near_shapes']}` glyphs):** `{m['index_of_coincidence_merged_near_shapes']:.4f}`",
        "",
        f"**Monte Carlo comparison vs. German monoalphabetic (`N=32`, `{mc['trials']}` trials, seed `{mc['seed']}`):**",
        f"- Mean German monoalphabetic IoC: `{mc['german_mono_mean_ioc']:.4f}` (mean distinct glyphs: `{mc['german_mono_mean_distinct']:.2f}`)",
        f"- Strict: `P(IoC <= {m['index_of_coincidence_strict']:.4f}) = {mc['p_ioc_le_strict']:.4f}`, `P(distinct >= {m['distinct_glyphs_strict']}) = {mc['p_distinct_ge_strict']:.4f}`",
        f"- Merged `V/v + e_dot`: `P(IoC <= {m['index_of_coincidence_merged_Ve']:.4f}) = {mc['p_ioc_le_merged_Ve']:.4f}`, `P(distinct >= {m['distinct_glyphs_merged_Ve']}) = {mc['p_distinct_ge_merged_Ve']:.4f}`",
        f"- Uniform-26 expected IoC: `{mc['uniform26_expected_ioc']:.4f}`",
        "",
        mc["interpretation"],
        "",
        "| Glyph | Value | Count | Pct | Category | Note |",
        "|---|---|---:|---:|---|---|",
    ])
    for r in payload["key_table"]:
        lines_md.append(f"| `{r['glyph']}` | {r['strict_value']} | {r['count']} | {r['pct']:.2f}% | {r['category']} | {r['note']} |")

    lines_md.extend([
        "",
        "## Archive Provenance (No Raw Scans Embedded)",
        "",
        "| File | Side | Size | Bytes | SHA-256 |",
        "|---|---|---|---:|---|",
    ])
    for img in payload["archive_images"]:
        lines_md.append(f"| `{img['file']}` | {img['side']} | {img['size']} | {img['bytes']} | `{img['sha256']}` |")

    lines_md.extend([
        "",
        "## Open Lead",
        "",
        "Because the low IoC and high distinct-glyph count strongly reject simple German monoalphabetic substitution on a "
        "32-token sample, locating additional correspondence addressed to Fraulein Hilda Brand (Dulken) or matching the "
        "mixed geometric/Greek/dotted-Latin symbol alphabet is likely required to break this card.",
        "",
    ])
    return "\n".join(lines_md)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Regenerate JSON, TSVs, and REPORT markdown.")
    args = ap.parse_args()

    payload = build_payload()
    expected = {
        "cat5312_verified.json": json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        "cat5312_key.tsv": render_key_tsv(payload),
        "cat5312_lines.tsv": render_lines_tsv(payload),
        "REPORT_cat5312.md": render_report(payload),
    }

    if args.write:
        for name, content in expected.items():
            (HERE / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"WROTE {len(expected)} artifacts for Cat #5312.")
        return 0

    mismatches = []
    for name, content in expected.items():
        p = HERE / name
        if not p.is_file():
            mismatches.append(f"missing: {name}")
        elif p.read_text(encoding="utf-8") != content:
            mismatches.append(f"mismatch: {name}")
    if mismatches:
        for mm in mismatches:
            print("FAIL:", mm)
        return 1
    print(
        f"REPLAY OK: Cat #5312 ({payload['metrics']['transcribed_tokens']} tokens, "
        f"{payload['metrics']['distinct_glyphs_strict']} strict glyphs, "
        f"IC={payload['metrics']['index_of_coincidence_strict']}, verdict={payload['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
