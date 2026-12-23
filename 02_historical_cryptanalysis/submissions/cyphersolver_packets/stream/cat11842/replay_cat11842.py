#!/usr/bin/env python3
"""Deterministic replay and generator for Cat #11842 (Beverningk & Nieupoort to De Witt, 18 July 1653).

Read-only by default: prints verification summary and exits 0 if on-disk artifacts
match computed outputs. Pass --write to regenerate JSON, TSVs, REPORT, and STAGED_ISSUE.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Published homophonic key table: R. Fruin & G.W. Kernkamp (eds.),
# Brieven van Johan de Witt, vol. 1 (Amsterdam, 1906), p. 72 (verified on VAN_DEWITT_01_072.jpg).
DE_WITT_1653_KEY: dict[int, str] = {
    **{i: "a" for i in range(1, 9)},
    9: "b", 10: "b",
    11: "c", 12: "c",
    13: "d", 14: "d",
    **{i: "e" for i in range(15, 20)},
    20: "f", 21: "f",
    22: "g", 23: "g",
    24: "h", 25: "h",
    **{i: "i" for i in range(26, 31)},
    31: "k", 32: "k",
    33: "l", 34: "l",
    35: "m", 36: "m",
    37: "n", 38: "n",
    **{i: "o" for i in range(39, 44)},
    44: "p", 45: "p",
    46: "q", 47: "q",
    48: "r", 49: "r",
    50: "s", 51: "s",
    52: "t", 53: "t",
    **{i: "u" for i in range(54, 59)},  # table lists u, v
    59: "w", 60: "w",
    61: "x", 62: "x",
    63: "y", 64: "y",
    65: "z", 66: "z",
}

SEGMENTS = [
    {
        "segment_id": "S1",
        "context_before": "dat dese aan de Heeren van",
        "context_after": "worde voorgedragen,",
        "groups": [50, 15, 12, 49, 16, 52, 17, 11, 40, 48, 48, 18, 50, 44, 41, 37, 13, 19, 38, 57, 27, 18, 38],
        "expected_editorial": "secretecorrespondentien",
        "editorial_words": "secrete correspondentien",
        "editorial_1919_reading": "de secrete correspondentiën",
        "notes": (
            "Group #20 prints 57 (u/v) where Dutch 'correspondentien' requires t (52 or 53) — "
            "likely a handwritten 2/7 misreading or clerk slip (57 for 52). Note also that BVGO 1856 "
            "prints 23 cipher groups without the article 'de' supplied in Fruin & Japikse (1919), p. 83."
        ),
    },
    {
        "segment_id": "S2",
        "context_before": "immers aen",
        "context_after": ".",
        "groups": [15, 19, 37, 26, 22, 18],
        "expected_editorial": "eenige",
        "editorial_words": "eenige",
        "editorial_1919_reading": "eenige",
        "notes": "Exact 6/6 strict decode with zero anomalies.",
    },
]

ARCHIVE_IMAGES = [
    {
        "file": "bvgo_01_10_293.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_bvgo/bvgo_01_10/images/bvgo_01_10_293.jpg",
        "bytes": 134767,
        "sha256": "507fd04b79b40d55eec15be61c3b0d39d700c5e9f04af7747574fb113ab795f9",
        "role": "Primary source: BVGO 1st series vol. 10 (1856), p. 293 (letter close & postscript start)",
    },
    {
        "file": "bvgo_01_10_294.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_bvgo/bvgo_01_10/images/bvgo_01_10_294.jpg",
        "bytes": 139655,
        "sha256": "bd213f66e9d60da1518b3ba0429e96a63572233a461676bf682158711a4de23b",
        "role": "Primary source: BVGO 1st series vol. 10 (1856), p. 294 (cipher postscript & footnote *)",
    },
    {
        "file": "vandewitt_01_p72.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_dewitt/vandewitt_01/images/VAN_DEWITT_01_072.jpg",
        "bytes": 111467,
        "sha256": "e92e35985d1dd679bf295516cd39940fe9b365fc75b33722217ef459f43ba2a6",
        "role": "Published key verification: Brieven van Johan de Witt I (1906), p. 72",
    },
    {
        "file": "aandewitt_01_p80.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_dewitt/aandewitt_01/images/AAN_DEWITT_01_080.jpg",
        "bytes": 95882,
        "sha256": "deace8babc4bb3bfa90568937b12bc9c3134b3a4dccfcd402bc06cb32f965b64",
        "role": "Archive shelfmark citation: Brieven aan Johan de Witt I (1919), p. 80 (R.A. Holland voor 1795, nr. 2667)",
    },
    {
        "file": "aandewitt_01_p83.jpg",
        "url": "https://resources.huygens.knaw.nl/retroapp/service_dewitt/aandewitt_01/images/AAN_DEWITT_01_083.jpg",
        "bytes": 116248,
        "sha256": "f702116c75298c0ed8585d61c06e2223aeab78b29511e002864121a4e1563a03",
        "role": "Prior-art reading verification: Brieven aan Johan de Witt I (1919), p. 83 & footnote 1",
    },
]


def calc_ioc(seq: list) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def build_payload() -> dict:
    all_groups: list[int] = []
    all_strict_pt: list[str] = []
    all_expected_pt: list[str] = []
    lines_out = []
    anomalies = []

    for seg in SEGMENTS:
        gs = seg["groups"]
        strict_chars = [DE_WITT_1653_KEY[g] for g in gs]
        exp_chars = list(seg["expected_editorial"])
        strict_str = "".join(strict_chars)
        matches = sum(1 for a, b in zip(strict_chars, exp_chars) if a == b)
        for idx, (g, sc, ec) in enumerate(zip(gs, strict_chars, exp_chars), start=1):
            if sc != ec:
                anomalies.append({
                    "segment_id": seg["segment_id"],
                    "position": idx,
                    "printed_code": g,
                    "strict_decode": sc,
                    "expected_letter": ec,
                    "expected_codes": [k for k, v in DE_WITT_1653_KEY.items() if v == ec],
                    "explanation": "Single-digit slip (57 for 52) between handwritten 2/7 or 19th-century typesetting error.",
                })
        all_groups.extend(gs)
        all_strict_pt.extend(strict_chars)
        all_expected_pt.extend(exp_chars)
        lines_out.append({
            "segment_id": seg["segment_id"],
            "token_count": len(gs),
            "tokens_separated": " ".join(str(g) for g in gs),
            "strict_decode": strict_str,
            "editorial_decode": seg["expected_editorial"],
            "editorial_words": seg["editorial_words"],
            "editorial_1919_reading": seg["editorial_1919_reading"],
            "strict_match_count": matches,
            "strict_match_pct": round(100.0 * matches / len(gs), 2),
            "context_before": seg["context_before"],
            "context_after": seg["context_after"],
            "notes": seg["notes"],
        })

    n = len(all_groups)
    counts = Counter(all_groups)
    strict_exact = sum(1 for a, b in zip(all_strict_pt, all_expected_pt) if a == b)
    ic_cipher = calc_ioc(all_groups)
    ic_pt_strict = calc_ioc(all_strict_pt)
    ic_pt_editorial = calc_ioc(all_expected_pt)

    key_table = []
    for code in sorted(counts.keys()):
        pt_letter = DE_WITT_1653_KEY[code]
        hom_range = sorted(k for k, v in DE_WITT_1653_KEY.items() if v == pt_letter)
        disp_letter = "u/v" if pt_letter == "u" else pt_letter
        anom_note = ""
        if code == 57:
            anom_note = " S1#20 prints 57 (u/v) where Dutch 'correspondentien' requires t (52/53)."
        key_table.append({
            "cipher_code": code,
            "strict_value": disp_letter,
            "count": counts[code],
            "pct": round(100.0 * counts[code] / n, 2),
            "homophone_range": f"{hom_range[0]}-{hom_range[-1]}",
            "note": f"Published De Witt 1653 key range {hom_range[0]}-{hom_range[-1]}.{anom_note}",
        })

    # Homophone stepping sequence for 'e' (15-19)
    e_seq = [g for g in all_groups if DE_WITT_1653_KEY[g] == "e"]

    return {
        "catalogue_id": 11842,
        "title": "Beverningk and Nieupoort to Johan de Witt, cipher postscript left unread, Westminster, 18 July 1653",
        "shelfmark": "BVGO 1st series vol. 10 (1856), pp. 293-294; MS original R.A. Holland voor 1795, nr. 2667",
        "date": "1653-07-18",
        "language": "Dutch",
        "cipher_family": "Homophonic substitution (numbers 1-66, alphabetical order, 2-8 homophones per letter)",
        "verdict": "FULL_BREAK",
        "extent": (
            f"All {n}/{n} cipher groups in the BVGO 1856 unread postscript decoded via the published "
            f"De Witt 1653 homophonic key ({strict_exact}/{n} = {100.0 * strict_exact / n:.1f}% strict "
            f"exact match; {n}/{n} = 100.0% with single slip 57 [u/v] -> 52 [t])."
        ),
        "plaintext_dutch_full": (
            "Mijnheer gelieve naer sijne wijsheijt te overleggen, oft geraden vinden sal, gelijck wij meenen, "
            "dat dese aan de Heeren van [secrete correspondentien] worde voorgedragen, immers aen [eenige]."
        ),
        "plaintext_english": (
            "Sir, please consider in your wisdom whether you shall find it advisable, as we think, "
            "that this be laid before the Gentlemen of [the secret correspondence], at least before [some of them]."
        ),
        "prior_art_status": (
            "Key published by R. Fruin in Brieven van Johan de Witt, vol. 1 (Amsterdam, 1906), p. 72 "
            "(also noted by Kernkamp, p. 92 n. 2; Japikse 1919 p. 80 n. 5 mistakenly cites 'blz. 67'). "
            "Reading 'de secrete correspondentiën ... eenige' published by Fruin & Japikse in Brieven aan "
            "Johan de Witt, vol. 1 (1919), p. 83 n. 1 ('Deze laatste woorden heb ik uit het cijfer opgelost'). "
            "BVGO 1856 (p. 294 footnote *) left the postscript unread and erroneously guessed the numbers "
            "represented names of members of the States General / States of Holland and West Friesland. "
            "dbourdeau/cyphersolver Cat #11842 had 0 hits."
        ),
        "key_notes": [
            "Published key verified directly on Huygens scan VAN_DEWITT_01_072.jpg (Brieven van Johan de Witt I, 1906, p. 72).",
            f"Sequential homophone rotation visible in 'e' (range 15-19): {' -> '.join(str(x) for x in e_seq)}.",
            "BVGO 1856 p. 294 prints 23 groups for S1 ('secrete correspondentien', omitting article 'de' present in 1919 p. 83) and 6 groups for S2 ('eenige').",
            "Refutes BVGO 1856 footnote (*): the cipher encodes the standing committee ('secrete correspondentien') and 'eenige', not individual delegate names.",
            "Minor citation correction: Brieven aan Johan de Witt I (1919), p. 80 n. 5 references key at 'blz. 67'; actual printed key table is on p. 72.",
        ],
        "metrics": {
            "segments_total": len(SEGMENTS),
            "total_groups": n,
            "distinct_cipher_codes": len(counts),
            "strict_exact_matches": strict_exact,
            "strict_exact_pct": round(100.0 * strict_exact / n, 2),
            "editorial_matches": n,
            "editorial_pct": 100.0,
            "anomalies_count": len(anomalies),
            "index_of_coincidence_cipher": ic_cipher,
            "index_of_coincidence_plaintext_strict": ic_pt_strict,
            "index_of_coincidence_plaintext_editorial": ic_pt_editorial,
            "e_homophone_sequence": e_seq,
        },
        "anomalies": anomalies,
        "key_table": key_table,
        "lines": lines_out,
        "archive_images": ARCHIVE_IMAGES,
    }


def render_key_tsv(payload: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["cipher_code", "strict_value", "count", "pct", "homophone_range", "note"])
    for r in payload["key_table"]:
        w.writerow([r["cipher_code"], r["strict_value"], r["count"], r["pct"], r["homophone_range"], r["note"]])
    return buf.getvalue()


def render_lines_tsv(payload: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow([
        "segment_id", "token_count", "tokens_separated", "strict_decode",
        "editorial_decode", "editorial_words", "strict_match_count", "strict_match_pct", "notes",
    ])
    for r in payload["lines"]:
        w.writerow([
            r["segment_id"], r["token_count"], r["tokens_separated"], r["strict_decode"],
            r["editorial_decode"], r["editorial_words"], r["strict_match_count"],
            r["strict_match_pct"], r["notes"],
        ])
    return buf.getvalue()


def render_report(payload: dict) -> str:
    m = payload["metrics"]
    lines_md = [
        "# Cat #11842 — Beverningk & Nieupoort to Johan de Witt (18 July 1653)",
        "",
        f"**Verdict:** `{payload['verdict']}` (archive-mirror-only; prior scholarly key & reading cited)",
        "**License:** MIT License",
        "",
        "## Summary",
        "",
        payload["extent"],
        "",
        f"- **Dutch postscript:** {payload['plaintext_dutch_full']}",
        f"- **English translation:** {payload['plaintext_english']}",
        f"- **Cipher family:** {payload['cipher_family']}",
        f"- **Prior art:** {payload['prior_art_status']}",
        "",
        "## Decoded Segments (Verified Against BVGO 1856, pp. 293–294)",
        "",
        "| Segment | Tokens | Cipher Groups | Strict Decode | Editorial | Match |",
        "|---|---:|---|---|---|---:|",
    ]
    for r in payload["lines"]:
        lines_md.append(
            f"| {r['segment_id']} | {r['token_count']} | `{r['tokens_separated']}` | "
            f"`{r['strict_decode']}` | `{r['editorial_words']}` | "
            f"{r['strict_match_count']}/{r['token_count']} ({100.0 * r['strict_match_count'] / r['token_count']:.1f}%) |"
        )

    lines_md.extend([
        "",
        "## Statistics & Homophonic Flattening",
        "",
        f"- **Total groups:** `{m['total_groups']}` (`23 + 6`)",
        f"- **Distinct cipher codes used:** `{m['distinct_cipher_codes']}`",
        f"- **Strict exact match:** `{m['strict_exact_matches']}/{m['total_groups']}` (`{100.0 * m['strict_exact_matches'] / m['total_groups']:.1f}%`)",
        f"- **Editorial match (1 slip fixed):** `{m['editorial_matches']}/{m['total_groups']}` (`{m['editorial_pct']:.1f}%`)",
        f"- **Index of Coincidence (ciphertext):** `{m['index_of_coincidence_cipher']:.4f}`",
        f"- **Index of Coincidence (plaintext, editorial):** `{m['index_of_coincidence_plaintext_editorial']:.4f}` (strict: `{m['index_of_coincidence_plaintext_strict']:.4f}`)",
        f"- **Homophone rotation on `e` (`15–19`):** `{' -> '.join(str(x) for x in m['e_homophone_sequence'])}`",
        "",
        "## Key Mapping Used (21 Attested Codes, De Witt 1653 Table)",
        "",
        "| Code | Value | Count | Pct | Range | Note |",
        "|---:|---|---:|---:|---|---|",
    ])
    for r in payload["key_table"]:
        lines_md.append(
            f"| `{r['cipher_code']}` | `{r['strict_value']}` | {r['count']} | {r['pct']:.2f}% | `{r['homophone_range']}` | {r['note']} |"
        )

    lines_md.extend([
        "",
        "## Notes & Scholarly Corrections",
        "",
    ])
    for kn in payload["key_notes"]:
        lines_md.append(f"- {kn}")

    lines_md.extend([
        "",
        "## Archive Provenance (No Raw Scans Embedded)",
        "",
        "| File | Role | Bytes | SHA-256 |",
        "|---|---|---:|---|",
    ])
    for img in payload["archive_images"]:
        lines_md.append(f"| `{img['file']}` | {img['role']} | {img['bytes']} | `{img['sha256']}` |")
    lines_md.append("")
    return "\n".join(lines_md)


def render_staged_issue(payload: dict) -> str:
    m = payload["metrics"]
    lines_md = [
        "> **STAGED ARCHIVE-ONLY** — Prepared solely for the archive mirror; NOT posted or authorized for upstream submission.",
        "",
        "# Cat #11842 — Decoded Postscript of Beverningk & Nieupoort to Johan de Witt (18 July 1653)",
        "",
        "**License:** MIT License",
        "",
        "## Reading",
        "",
        payload["extent"],
        "",
        f"- **Dutch postscript:** {payload['plaintext_dutch_full']}",
        f"- **English:** {payload['plaintext_english']}",
        "",
        "| Segment | Tokens | Cipher Groups | Strict | Editorial |",
        "|---|---:|---|---|---|",
    ]
    for r in payload["lines"]:
        lines_md.append(
            f"| {r['segment_id']} | {r['token_count']} | `{r['tokens_separated']}` | "
            f"`{r['strict_decode']}` | `{r['editorial_words']}` |"
        )
    lines_md.extend([
        "",
        "## Key & Prior Art",
        "",
        payload["prior_art_status"],
        "",
        f"- **Index of Coincidence:** cipher `{m['index_of_coincidence_cipher']:.4f}` vs plaintext `{m['index_of_coincidence_plaintext_editorial']:.4f}` (strict `{m['index_of_coincidence_plaintext_strict']:.4f}`)",
        f"- **Single anomaly:** S1#20 prints `57` (`u/v`) where `correspondentien` requires `t` (`52`/`53`).",
        f"- **Homophone stepping (`e`):** `{' -> '.join(str(x) for x in m['e_homophone_sequence'])}`.",
        "",
        "## Source Checksums (SHA-256)",
        "",
    ])
    for img in payload["archive_images"]:
        lines_md.append(f"- `{img['file']}`: `{img['sha256']}` ({img['role']})")
    lines_md.append("")
    return "\n".join(lines_md)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Regenerate JSON, TSVs, REPORT, and STAGED_ISSUE.")
    args = ap.parse_args()

    payload = build_payload()
    expected = {
        "cat11842_verified.json": json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        "cat11842_key.tsv": render_key_tsv(payload),
        "cat11842_lines.tsv": render_lines_tsv(payload),
        "REPORT_cat11842.md": render_report(payload),
        "STAGED_ISSUE_CAT11842.md": render_staged_issue(payload),
    }

    if args.write:
        for name, content in expected.items():
            (HERE / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"WROTE {len(expected)} artifacts for Cat #11842.")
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
    m = payload["metrics"]
    print(
        f"REPLAY OK: Cat #11842 ({m['strict_exact_matches']}/{m['total_groups']} strict = "
        f"{m['strict_exact_pct']}%, {m['editorial_matches']}/{m['total_groups']} editorial, "
        f"IC_ct={m['index_of_coincidence_cipher']}, IC_pt={m['index_of_coincidence_plaintext_editorial']}, "
        f"verdict={payload['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
