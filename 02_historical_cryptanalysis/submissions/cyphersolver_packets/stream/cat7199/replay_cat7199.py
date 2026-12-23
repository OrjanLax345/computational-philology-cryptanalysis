#!/usr/bin/env python3
"""Deterministic transcription & initialism analysis for Cat #7199 (HCPortal 1334 / pc_hcp_15).

Read-only by default. Pass --write to regenerate TSV and JSON outputs.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

LINES: list[dict[str, Any]] = [
    {
        "line_id": "L1",
        "line": 1,
        "letters": "MODAAHQ",
        "raw_punctuated": "M O: D A. A. H. Q",
        "notes": "Opening cursive M, colon-like double dot after O, heavy-ink A at #4 (triangular apex + crossbar), cursive A at #5, cursive H at #6, clear Q at #7 (oval with right-descending tail).",
    },
    {
        "line_id": "L2",
        "line": 2,
        "letters": "SDAOLWTDD",
        "raw_punctuated": "S. D. A O. L. W. T. D. D",
        "notes": "No stop visible after A (#3); L2#9 D is retraced/blotted over an earlier loop or flourish.",
    },
    {
        "line_id": "L3",
        "line": 3,
        "letters": "DEMWYDHYW",
        "raw_punctuated": "D. E. M. W. Y. D. H. Y. W.",
        "notes": "L3#2 is looped cursive E; L3#3 is block M; L3#4 and L3#9 both end in the hooked up-right tail of this writer's W (narrower at L3#4, N noted as minor caveat).",
    },
    {
        "line_id": "L4",
        "line": 4,
        "letters": "GOADWELTA",
        "raw_punctuated": "G. O. A. D. W. E L. T. A.",
        "notes": "L4#1 is looped descending cursive G; no stop visible between block E (#6) and L (#7).",
    },
    {
        "line_id": "L5",
        "line": 5,
        "letters": "FKFYEDC",
        "raw_punctuated": "F. K - F Y. E D. C.",
        "notes": "Short dash after K (#2); L5#3 F is paler than surrounding strokes but legible; no stop after F (#3) or E (#5).",
    },
    {
        "line_id": "FOOT",
        "line": 6,
        "letters": "BLTN",
        "raw_punctuated": "B. L. T. N.",
        "notes": "Set apart at bottom left; clean three-stroke straight N at #4 (contrasts with hooked-tail W).",
    },
]

# Track distinct paleographic realizations observed directly on pixels (no silent merges).
PALEOGRAPHIC_VARIANTS: list[dict[str, str]] = [
    {"letter": "M", "forms": "cursive (L1#1), block (L3#3)"},
    {"letter": "A", "forms": "heavy-ink block (L1#4), cursive (L1#5), plain block (L2#3, L4#3, L4#9)"},
    {"letter": "H", "forms": "cursive (L1#6), block (L3#7)"},
    {"letter": "E", "forms": "cursive looped (L3#2), block (L4#6, L5#5)"},
    {"letter": "D", "forms": "plain (8x), retraced/blotted (L2#9)"},
    {"letter": "W", "forms": "wide hooked-tail (L2#6, L3#9, L4#5), narrow hooked-tail (L3#4; minor N caveat)"},
    {"letter": "G", "forms": "looped descending cursive (L4#1)"},
    {"letter": "N", "forms": "straight three-stroke block (FOOT#4)"},
]

LETTER_NOTES: dict[str, tuple[str, str]] = {
    "A": ("vowel_initial", "L1#4 heavy block, L1#5 cursive, L2#3/L4#3/L4#9 plain block."),
    "B": ("consonant_initial", "FOOT#1 (B. L. T. N.)."),
    "C": ("consonant_initial", "L5#7 closing initial (likely sender's initial; unexpanded)."),
    "D": ("consonant_initial", "8x plain + L2#9 retraced/blotted; elevated frequency matches 'Dear/Darling/Devoted'."),
    "E": ("vowel_initial", "L3#2 cursive, L4#6 & L5#5 block; low count (6.7%) matches word-initial English rather than running text."),
    "F": ("consonant_initial", "L5#1, L5#3 (paler but clear); matches 'Fond/From'."),
    "G": ("consonant_initial", "L4#1 looped descending cursive G (not Y)."),
    "H": ("consonant_initial", "L1#6 cursive, L3#7 block."),
    "K": ("consonant_initial", "L5#2 (short dash after K); matches 'Kisses'."),
    "L": ("consonant_initial", "L2#5, L4#7, FOOT#2; matches 'Love'."),
    "M": ("consonant_initial", "L1#1 cursive, L3#3 block; L1#1 matches 'My'."),
    "N": ("consonant_initial", "FOOT#4 clean three-stroke block N."),
    "O": ("vowel_initial", "L1#2 (colon-like double dot), L2#4, L4#2; matches 'Own/On'."),
    "Q": ("consonant_initial", "L1#7 oval with right-descending tail (matches sister cards 1335-1339)."),
    "S": ("consonant_initial", "L2#1."),
    "T": ("consonant_initial", "L2#7, L4#8, FOOT#3."),
    "W": ("consonant_initial", "L2#6, L3#4 (narrow, minor N caveat), L3#9, L4#5; all show hooked right-up tail."),
    "Y": ("consonant_initial", "L3#5, L3#8, L5#4; block Y throughout; matches 'You/Your'."),
}

# Standard English running-text vs word-initial frequencies (%) for statistical class check.
ENG_RUNNING = {
    "A": 8.2, "B": 1.5, "C": 2.8, "D": 4.3, "E": 12.7, "F": 2.2, "G": 2.0, "H": 6.1,
    "I": 7.0, "J": 0.2, "K": 0.8, "L": 4.0, "M": 2.4, "N": 6.7, "O": 7.5, "P": 1.9,
    "Q": 0.1, "R": 6.0, "S": 6.3, "T": 9.1, "U": 2.8, "V": 1.0, "W": 2.4, "X": 0.2,
    "Y": 2.0, "Z": 0.1,
}
ENG_INITIAL = {
    "A": 11.7, "B": 4.4, "C": 5.2, "D": 3.2, "E": 2.8, "F": 4.0, "G": 1.6, "H": 4.2,
    "I": 7.3, "J": 0.5, "K": 0.9, "L": 2.4, "M": 3.8, "N": 2.3, "O": 7.6, "P": 4.3,
    "Q": 0.2, "R": 2.8, "S": 6.7, "T": 16.0, "U": 1.2, "V": 0.8, "W": 5.5, "X": 0.1,
    "Y": 0.8, "Z": 0.1,
}

ARCHIVE_IMAGES: list[dict[str, Any]] = [
    {
        "file": "hcp1334_adr_large.jpg",
        "url": "https://api.hcportal.eu/media/4063/conversions/pc_hcp_15_adr-large.jpg",
        "bytes": 131078,
        "sha256": "0b50a8637cb495a55276e55d0f4b1c6f439042918b69c88eaad1851ef0058160",
        "side": "address + message (large conversion)",
        "size": "1024x674",
    },
    {
        "file": "hcp1334_pic_large.jpg",
        "url": "https://api.hcportal.eu/media/4062/conversions/pc_hcp_15_pic-large.jpg",
        "bytes": 142153,
        "sha256": "aacd7d15685083b8634fdc6949863c8d253a8a947b640a47a102069afd57d2db",
        "side": "picture: A Sylvan Scene (large conversion)",
        "size": "1024x674",
    },
]

# Sister Wooster cards cited strictly from public JOPPA5/hcsolve NOTES.md (not directly pixel-audited here).
SISTER_SERIES_CITED: list[dict[str, str]] = [
    {"hcportal_id": "1322", "note": "Opens M G D A A H A S D; includes clear text '15 to 11' inside initial sequence (public note)."},
    {"hcportal_id": "1335", "note": "Opens M O D A A H Q / S D; closes W F L A K / F Y D C (public note)."},
    {"hcportal_id": "1336", "note": "Dotted capitals; same word-initial series (public note)."},
    {"hcportal_id": "1337", "note": "Opens M G D A A H / Q S D; contains H Y A G O (public note; 13 Feb 1910)."},
    {"hcportal_id": "1338", "note": "Opens M O D A A H Q / S D; contains H Y A G O A D / W E L T A F K / F Y E A A D C (public note)."},
    {"hcportal_id": "1339", "note": "Opens M O D A A H Q S D; contains H Y W G O D D (public note)."},
]


def calc_ic(seq: str) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    cnt = Counter(seq)
    return round(sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1)), 4)


def shift_ll(seq: str, model: dict[str, float]) -> dict[str, Any]:
    scores = []
    for sh in range(26):
        ll = sum(math.log(model[chr(65 + (ord(ch) - 65 - sh) % 26)] / 100.0) for ch in seq)
        scores.append((ll, sh))
    scores.sort(reverse=True)
    ll0 = next(s for s, sh in scores if sh == 0)
    return {
        "shift0_log_likelihood": round(ll0, 2),
        "best_shift": scores[0][1],
        "best_shift_log_likelihood": round(scores[0][0], 2),
    }


def build_payload() -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    seq = "".join(ln["letters"] for ln in LINES)
    n = len(seq)
    cnt = Counter(seq)
    vowels = sum(cnt[v] for v in "AEIOU")
    ic = calc_ic(seq)

    key_rows: list[dict[str, Any]] = []
    for ch in sorted(cnt.keys()):
        cat, note = LETTER_NOTES[ch]
        key_rows.append({
            "letter": ch,
            "initialism_class": "word_initial_unexpanded",
            "count": cnt[ch],
            "pct": round(100.0 * cnt[ch] / n, 2),
            "category": cat,
            "note": note,
        })

    line_rows: list[dict[str, Any]] = []
    for ln in LINES:
        line_rows.append({
            "line_id": ln["line_id"],
            "line": ln["line"],
            "letter_count": len(ln["letters"]),
            "letters": ln["letters"],
            "raw_punctuated": ln["raw_punctuated"],
            "status": "transcribed_initialism_unexpanded",
            "notes": ln["notes"],
        })

    metrics = {
        "cards_total": 1,
        "transcribed_lines": len(LINES),
        "transcribed_letters": n,
        "distinct_letters": len(cnt),
        "index_of_coincidence": ic,
        "vowel_count": vowels,
        "vowel_pct": round(100.0 * vowels / n, 1),
        "e_count": cnt["E"],
        "e_pct": round(100.0 * cnt["E"] / n, 1),
        "mapped_unique_plaintext_words": 0,
    }

    verified = {
        "catalogue_id": 7199,
        "hcportal_id": 1334,
        "collection_code": "pc_hcp_15",
        "title": "Miss Wooster coded postcard, A Sylvan Scene, 1910-01-31",
        "shelfmark": "Historical Cryptology Portal 1334, pc_hcp_15",
        "postmark": "BARN[ET] / 9AM / JA 31 / 10 (green King Edward VII HALF PENNY stamp)",
        "recipient_address": "Miss Wooster. / The Grange / Shenley / Herts",
        "card_printer": "Julius Bendix, London E. C. The Charterhouse Series No. 902. Printed in Saxony.",
        "picture_side": "A SYLVAN SCENE. (no handwriting)",
        "cipher_class": "English word-initialism (non-substitution, lossy)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "extent": "Full 45-letter bare-ink transcription and cipher-class identification complete. Because word-initial abbreviation discards all non-initial letters, the body clauses cannot be uniquely decrypted; only conjectural salutation/valediction formulae are noted.",
        "method": "4x zoomed inspection of 1024x674 HCPortal scans (address and picture sides), paleographic variant logging, English running-text vs word-initial log-likelihood check, and comparison against cited sister Wooster cards.",
        "prior_art_status": "Public note at JOPPA5/hcsolve (hcp-1334, 2026-10-30) likewise identifies the 7-card Wooster series as unexpanded word-initial shorthand (partial, no solution claimed). Bare-ink audit adds exact punctuation notes (O:, missing stops after L2#3 A, L4#6 E, L5#3 F, L5#5 E, and K- dash).",
        "conjectural_frame_non_unique": [
            "M O D A ... -> My Own Dear/Darling A[...]",
            "H Y W G O A D -> Hope You Will Get On Alright, Dear/Darling (cf. sister cards H Y A G O A D)",
            "W E L T A F K F Y E D C -> With Every/Everlasting Love To All, Fond Kisses From Your Ever Devoted C. (unconfirmed; compare W F L A K F Y D C)",
            "B L T N -> set apart at foot; e.g. Best Love Till Next (unconfirmed)",
        ],
        "statistical_checks": {
            "english_running_text": shift_ll(seq, ENG_RUNNING),
            "english_word_initial": shift_ll(seq, ENG_INITIAL),
            "caveat": "On a single 45-letter sample, single-card shift-0 likelihood is modest; the 7-card repeated frame and clear '15 to 11' insertion on sister card 1322 (cited from public notes) carry the initialism identification.",
        },
        "paleographic_variants": PALEOGRAPHIC_VARIANTS,
        "sister_series_cited": SISTER_SERIES_CITED,
        "metrics": metrics,
        "key_table": key_rows,
        "lines": line_rows,
        "archive_images": ARCHIVE_IMAGES,
    }
    return key_rows, line_rows, verified


def write_outputs(key_rows: list[dict[str, Any]], line_rows: list[dict[str, Any]], verified: dict[str, Any]) -> None:
    with (HERE / "cat7199_key.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["letter", "initialism_class", "count", "pct", "category", "note"],
            delimiter="\t",
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(key_rows)

    with (HERE / "cat7199_lines.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["line_id", "line", "letter_count", "letters", "raw_punctuated", "status", "notes"],
            delimiter="\t",
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(line_rows)

    with (HERE / "cat7199_verified.json").open("w", encoding="utf-8", newline="\n") as f:
        json.dump(verified, f, indent=2, ensure_ascii=False)
        f.write("\n")


def check_existing(key_rows: list[dict[str, Any]], line_rows: list[dict[str, Any]], verified: dict[str, Any]) -> int:
    ok = True
    jpath = HERE / "cat7199_verified.json"
    if not jpath.is_file():
        print("FAIL: missing cat7199_verified.json (run with --write first)")
        return 1
    if json.loads(jpath.read_text(encoding="utf-8")) != verified:
        print("FAIL: cat7199_verified.json mismatch")
        ok = False
    with (HERE / "cat7199_key.tsv").open("r", encoding="utf-8") as f:
        if list(csv.DictReader(f, delimiter="\t")) != [{k: str(v) for k, v in r.items()} for r in key_rows]:
            print("FAIL: cat7199_key.tsv mismatch")
            ok = False
    with (HERE / "cat7199_lines.tsv").open("r", encoding="utf-8") as f:
        if list(csv.DictReader(f, delimiter="\t")) != [{k: str(v) for k, v in r.items()} for r in line_rows]:
            print("FAIL: cat7199_lines.tsv mismatch")
            ok = False
    if ok:
        m = verified["metrics"]
        print(
            f"PASS (read-only): cat7199 lines={m['transcribed_lines']}, "
            f"letters={m['transcribed_letters']}, distinct={m['distinct_letters']}, "
            f"IC={m['index_of_coincidence']}, E={m['e_count']} ({m['e_pct']}%), "
            f"vowels={m['vowel_count']} ({m['vowel_pct']}%), verdict={verified['verdict']}"
        )
        return 0
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Replay Cat #7199 (HCPortal 1334) transcription and stats.")
    ap.add_argument("--write", action="store_true", help="Regenerate TSV and JSON files on disk.")
    args = ap.parse_args()
    key_rows, line_rows, verified = build_payload()
    if args.write:
        write_outputs(key_rows, line_rows, verified)
        m = verified["metrics"]
        print(
            f"WROTE: cat7199_key.tsv, cat7199_lines.tsv, cat7199_verified.json "
            f"(letters={m['transcribed_letters']}, distinct={m['distinct_letters']}, "
            f"IC={m['index_of_coincidence']}, E={m['e_count']} [{m['e_pct']}%], "
            f"vowels={m['vowel_count']} [{m['vowel_pct']}%])"
        )
        return 0
    return check_existing(key_rows, line_rows, verified)


if __name__ == "__main__":
    sys.exit(main())
