#!/usr/bin/env python3
"""Deterministic replay and generator for Cat #7268 (Stenay postcard, Dec 1905).

Read-only by default: prints verification summary and exits 0 if on-disk artifacts
match computed outputs. Pass --write to regenerate JSON, TSVs, and REPORT markdown.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

LINES = [
    {
        "line_id": "L1",
        "line": 1,
        "tokens": ["J", "V", "E", "T", "L", "T", "A", "A", "T", "L", "F"],
        "raw_transcription": "J V E T L T A A T L F",
        "status": "transcribed_undeciphered",
        "notes": (
            "Top cipher line right of 'loin.'. Cursive 'q' descender from 'qu'il est' above "
            "passes just right of V (not part of V). L1#11 reads F (vertical stem, top and "
            "middle bars, no bottom bar); L1#10 L foot abuts base of F."
        ),
    },
    {
        "line_id": "L2",
        "line": 2,
        "tokens": ["B", "A", "B", "E", "A", "C"],
        "raw_transcription": "B A B E A C",
        "status": "transcribed_undeciphered",
        "notes": (
            "Second cipher line above 'A.D.'. L2#2 is unambiguously A (pointed apex, splayed "
            "legs, crossbar, open bottom), matching L1#7, L1#8, and L2#5, contradicting published "
            "reading 'BEBEAC'."
        ),
    },
]

KEY_NOTES = {
    "A": ("vowel_or_letter", "Pointed apex, splayed legs, middle crossbar, open base (L1#7, L1#8, L2#2, L2#5)."),
    "B": ("letter", "Closed two-loop uppercase B (L2#1, L2#3)."),
    "C": ("letter", "Open right-facing curved C (L2#6)."),
    "E": ("vowel_or_letter", "Flat top, middle, and bottom horizontal bars (L1#3, L2#4)."),
    "F": ("letter", "Vertical left stem, top and middle bars, open lower-right (L1#11; alt low-res reading: E)."),
    "J": ("letter", "Downward stem with bottom-left hook (L1#1)."),
    "L": ("letter", "Vertical stem with bottom horizontal bar (L1#5 short foot, L1#10 wider foot abutting F)."),
    "T": ("letter", "Flat top bar with central vertical stem (L1#4, L1#6, L1#9)."),
    "V": ("letter", "Two converging diagonal strokes meeting at bottom point (L1#2; 'q' descender above-right is separate)."),
}

ARCHIVE_IMAGES = [
    {
        "file": "photo_1703520688.jpg",
        "url": "https://cdn-s-www.estrepublicain.fr/images/8CE4824B-796D-4692-A440-345C249C56ED/FB1200/photo-1703520688.jpg",
        "bytes": 112728,
        "sha256": "4c353ea694ea580c1c36195b75bea0ed23c7279a524259334c65cb380efa5fa1",
        "side": "picture (L'Est Republicain FB1200 crop)",
        "size": "1200x630",
    },
    {
        "file": "PV160.pdf",
        "url": "https://partage.apmeplorraine.fr/petitVert/PV160.pdf",
        "bytes": 15828871,
        "sha256": "344b7bdd0a6d27e39123b939bd9409b78d8e4eacb81ca0dfcddf141efad0cc06",
        "side": "Le Petit Vert No. 160 (Dec 2024), pp. 40-41",
        "size": "52 pages",
    },
    {
        "file": "pv160_p40_img1_1000x500.png",
        "url": "https://partage.apmeplorraine.fr/petitVert/PV160.pdf#page=40",
        "bytes": 843436,
        "sha256": "9a1a797d80a294200392d193a00c3c5d334003973a5775947eb9f8ec60fdba76",
        "side": "embedded uncropped postcard extracted from PV160.pdf p. 40",
        "size": "1000x500",
    },
]

FR_CRIBS_17 = [
    "BONNESFETESDENOEL",
    "JOYEUSESFETESNOEL",
    "BONNEFETEABIENTOT",
    "BONNEANNEEATOUTES",
    "JOYEUXNOELATOUTES",
    "BONSBAISERSDENOEL",
    "GROSBAISERSDENOEL",
    "JEVOUSEMBRASSEFOR",
    "MILLEBAISERSATOUS",
    "MILLEAMITIESATOUS",
    "TOUSMESVOEUXDENOE",
    "MESMEILLEURSVOEUX",
]

FR_WORDS_CHECK = (
    "BONNE", "BONNES", "NOEL", "FETES", "JOYEUX", "ANNEE", "VOEUX", "BAISERS",
    "AMITIES", "BONJOUR", "EMBRASSE", "BIENTOT", "FAMILLE", "MAMAN", "COEUR",
    "STENAY", "LEMAIRE", "LILLE", "MEILLEUR", "SINCERES",
)


def calc_ioc(seq: str) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def run_negative_tests(ct_strict: str, ct_published: str) -> dict:
    # 1. All 26 Caesar shifts
    caesar_hits = []
    for label, ct in (("strict_BABEAC", ct_strict), ("published_BEBEAC", ct_published)):
        for sh in range(26):
            pt = "".join(chr(((ord(ch) - 65 - sh) % 26) + 65) for ch in ct)
            hits = [w for w in FR_WORDS_CHECK if w in pt]
            if len(hits) >= 1 and any(len(w) >= 5 for w in hits):
                caesar_hits.append({"reading": label, "shift": sh, "pt": pt, "words": hits})

    # 2. All coprime affine decrypts (312 pairs)
    affine_count = 0
    affine_hits = []
    for a in range(1, 26):
        if math.gcd(a, 26) != 1:
            continue
        ainv = pow(a, -1, 26)
        for b in range(26):
            affine_count += 1
            pt = "".join(chr(((ainv * (ord(ch) - 65 - b)) % 26) + 65) for ch in ct_strict)
            hits = [w for w in FR_WORDS_CHECK if len(w) >= 5 and w in pt]
            if len(hits) >= 2:
                affine_hits.append({"a": a, "b": b, "pt": pt, "words": hits})

    # 3. Atbash
    atbash_strict = "".join(chr(90 - (ord(ch) - 65)) for ch in ct_strict)
    atbash_pub = "".join(chr(90 - (ord(ch) - 65)) for ch in ct_published)

    # 4. Periodic key check for classic 17-letter French holiday cribs (Vig/Beau/VarB, period 1..8)
    crib_period_hits = []
    cn = [ord(c) - 65 for c in ct_strict]
    for cr in FR_CRIBS_17:
        pn = [ord(c) - 65 for c in cr]
        for mode, fn in (
            ("Vig", lambda c, p: (c - p) % 26),
            ("Beau", lambda c, p: (c + p) % 26),
            ("VarB", lambda c, p: (p - c) % 26),
        ):
            ks = "".join(chr(fn(c, p) + 65) for c, p in zip(cn, pn))
            for per in range(1, 9):
                if all(ks[i] == ks[i % per] for i in range(len(ks))):
                    crib_period_hits.append({"crib": cr, "mode": mode, "period": per, "key": ks[:per]})

    # 5. Monoalphabetic exact pattern match against 17-letter French holiday cribs
    def pat(s: str) -> str:
        m: dict[str, str] = {}
        return "".join(m.setdefault(ch, chr(65 + len(m))) for ch in s)

    p_strict = pat(ct_strict)
    p_pub = pat(ct_published)
    mono_exact_hits = [cr for cr in FR_CRIBS_17 if pat(cr) in (p_strict, p_pub)]

    # 6. Period-by-period column IoC
    period_iocs = {}
    for p in range(1, 7):
        cols = [ct_strict[i::p] for i in range(p)]
        avg = round(sum(calc_ioc(col) for col in cols) / p, 4)
        period_iocs[str(p)] = {"avg_ioc": avg, "columns": cols}

    # Note: pure transposition excluded by missing high-frequency French letters {I, N, O, R, S, U}
    missing_fr_common = sorted(set("INORSU") - set(ct_strict))

    return {
        "caesar_26_hits": caesar_hits,
        "affine_pairs_tested": affine_count,
        "affine_multiword_hits": affine_hits,
        "atbash_strict": atbash_strict,
        "atbash_published": atbash_pub,
        "cribs_tested": len(FR_CRIBS_17),
        "crib_periodic_key_hits_p1_to_p8": crib_period_hits,
        "monoalphabetic_exact_crib_hits": mono_exact_hits,
        "pure_transposition_excluded_missing_letters": missing_fr_common,
        "period_iocs_strict": period_iocs,
        "additional_sweeps_negative": [
            "Reduced alphabets (22-25 letters, I=J / U=V / drop K,W,J) + AZERTY/QWERTY shifts",
            "Progressive linear shifts (c - a*i - b mod 26, all 676 pairs) and math sequences (Fibonacci, squares, triangular, primes)",
            "Autokey-1 (all 26 seeds, plain and cipher)",
            "Exhaustive period-2 Vigenere/Beaufort (676 keys each) and filtered exhaustive period-3 Vigenere/Beaufort/Variant Beaufort",
            "Exhaustive period-4 Gronsfeld (10,000 keys) plus all 366 DDMM/MMDD dates and years 1850-1910",
            "Beam-searched period-5 Vigenere/Beaufort and French dictionary key sweeps (Vigenere/Beaufort/Variant Beaufort/Autokey/Porta)",
            "Bifid (standard and keyed 5x5 squares, periods 0/3-10, I=J and J=I conventions, forward and reversed)",
            "Rail fence (2-6 rails) + Caesar, keyed alphabets (K1/K2), and running-key from the postcard's French plaintext",
        ],
    }


def build_payload() -> dict:
    all_tokens = [tok for ln in LINES for tok in ln["tokens"]]
    ct_strict = "".join(all_tokens)
    ct_published = "JVETLTAATLFBEBEAC"
    counts = Counter(all_tokens)
    n = len(all_tokens)

    key_table = []
    for glyph in sorted(counts.keys()):
        cat, note = KEY_NOTES[glyph]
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
            "card_id": "stenay_1905_lemaire",
            "line": ln["line"],
            "token_count": len(ln["tokens"]),
            "tokens_separated": " ".join(ln["tokens"]),
            "raw_transcription": ln["raw_transcription"],
            "status": ln["status"],
            "notes": ln["notes"],
        })

    return {
        "catalogue_id": 7268,
        "title": "Encoded closing on the Stenay postcard to the Lemaire family, December 1905",
        "shelfmark": "Stenay Rue des Orfevres postcard to M. et Mme Lemaire (Lille); L'Est Republicain photograph 8CE4824B-796D-4692-A440-345C249C56ED",
        "date_context": "December 1905 (dates differ in published accounts: 23/24 Dec vs 26/27 Dec 1905)",
        "language_context": "French (plaintext body clear; 17-letter closing ciphertext unbroken)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "extent": (
            "Full pixel-level paleographic audit and transcription correction complete; "
            "published 'BEBEAC' (and '16 caracteres' miscount) corrected to 'BABEAC' (17 letters). "
            "Cryptogram remains unbroken and too short for an unconstrained statistical break."
        ),
        "method": (
            "Pixel-level inspection of L'Est Republicain FB1200 scan (1200x630) cross-checked "
            "against uncropped postcard image extracted from Le Petit Vert No. 160 p. 40 (1000x500), "
            "plus deterministic negative-result sweeps across classical cipher families."
        ),
        "signature_initials": "A.D. (clear periods after A and D; left-aligned below L2)",
        "paleographic_corrections": [
            "L2#2 reads A (pointed apex, splayed legs, middle crossbar, open bottom), identical to L1#7, L1#8, and L2#5, and distinct from flat-barred E at L1#3 and L2#4. Published sources misread 'BABEAC' as 'BEBEAC'.",
            "Total ciphertext length is 17 letters (11 on L1 + 6 on L2), excluding trailing initials 'A.D.'. Le Petit Vert No. 160 p. 41 erroneously states '16 caracteres' (preventing 4x4 scytale / square reasoning).",
            "L1#2 is V; the vertical stroke above-right is the cursive descender of 'q' in 'qu'il est' on the line above.",
            "L1#11 reads F (vertical stem, top bar, middle bar, open base); L1#10 L's bottom horizontal foot touches the base of F (low-resolution alt reading for L1#11: E).",
            "Line breaks on the card are 'JVETLTAATLF' / 'BABEAC' / 'A.D.', not the newspaper's word-split 'JVETLT AATLF BEBEAC AD'.",
        ],
        "prior_art_status": (
            "L'Est Republicain (26 Dec 2023) cited local historian Alain Cesarini's unverified Caesar "
            "guess ('Bonnes fetes de fin d'annee', wrong length). Le Petit Vert No. 160 (Dec 2024, "
            "pp. 40-41) refuted Caesar shifts and tested short Vigenere keys (LILLE, NOEL, STENAY, "
            "LEMAIRE, FETE, BONNE) and scytale without success, leaving the card unsolved."
        ),
        "plaintext_body_excerpt": (
            "... a la fatigue sur le moment meme mais attrapant quelques jours apres une ... "
            "De Bonville est actuellement a l'infirmerie. Pour moi, je ne crois pas du tout sur "
            "le bon chemin pour aller rejoindre. - Nous avons un nouvel adherent a notre groupe, "
            "Paul Hespel, de Bois-Grenier pres d'Armentieres; nous en esperons d'autres d'ici peu. "
            "- Nous irons probablement a la messe de minuit; on nous y conduira peut-etre en groupe. "
            "Quant a la coquille traditionnelle...? Pour le pot de confiture, il y a de beaux jours "
            "qu'il est loin. [CIPHERTEXT] A.D."
        ),
        "metrics": {
            "cards_inspected": 1,
            "transcribed_lines": len(LINES),
            "transcribed_tokens": n,
            "distinct_glyphs_strict": len(counts),
            "mapped_plaintext_tokens": 0,
            "index_of_coincidence_strict": calc_ioc(ct_strict),
            "index_of_coincidence_published_bebeac": calc_ioc(ct_published),
            "low_letters_A_to_F_count": sum(1 for c in ct_strict if c in "ABCDEF"),
            "low_letters_L2_count": sum(1 for c in "BABEAC" if c in "ABCDEF"),
            "pattern_strict": "ABCDEDFFDEGHFHCFI",
            "pattern_published_bebeac": "ABCDEDFFDEGHCHCFI",
        },
        "negative_rule_tests": run_negative_tests(ct_strict, ct_published),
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
    w.writerow(["line_id", "card_id", "line", "token_count", "tokens_separated", "raw_transcription", "status", "notes"])
    for r in payload["lines"]:
        w.writerow([
            r["line_id"], r["card_id"], r["line"], r["token_count"],
            r["tokens_separated"], r["raw_transcription"], r["status"], r["notes"],
        ])
    return buf.getvalue()


def render_report(payload: dict) -> str:
    m = payload["metrics"]
    neg = payload["negative_rule_tests"]
    lines_md = [
        "# Cat #7268 — Stenay Postcard Encoded Closing (December 1905)",
        "",
        f"**Verdict:** `{payload['verdict']}` (unbroken short ciphertext; **paleographic correction documented**)",
        "**License:** MIT License",
        "",
        "## Summary",
        "",
        payload["extent"],
        "",
        "## Paleographic Corrections (vs. Published Accounts)",
        "",
    ]
    for item in payload["paleographic_corrections"]:
        lines_md.append(f"- {item}")

    lines_md.extend([
        "",
        "## Transcribed Lines",
        "",
        "| Line | Count | Tokens | Notes |",
        "|---|---:|---|---|",
    ])
    for ln in payload["lines"]:
        lines_md.append(f"| {ln['line_id']} | {ln['token_count']} | `{ln['tokens_separated']}` | {ln['notes']} |")

    lines_md.extend([
        "",
        f"Trailing initials below L2: `{payload['signature_initials']}`",
        "",
        "## Glyph Inventory & Statistics",
        "",
        f"- **Total cipher letters:** `{m['transcribed_tokens']}` (11 + 6)",
        f"- **Distinct letters (strict):** `{m['distinct_glyphs_strict']}` (`A, B, C, E, F, J, L, T, V`)",
        f"- **Index of Coincidence (strict `BABEAC`):** `{m['index_of_coincidence_strict']:.4f}` (published `BEBEAC`: `{m['index_of_coincidence_published_bebeac']:.4f}`)",
        f"- **Repeat pattern (strict):** `{m['pattern_strict']}` (published `BEBEAC`: `{m['pattern_published_bebeac']}`)",
        f"- **Low-alphabet concentration (`A–F`):** `{m['low_letters_A_to_F_count']}/17` overall; `{m['low_letters_L2_count']}/6` on L2 (`BABEAC`)",
        f"- **Missing high-frequency French letters:** `{', '.join(neg['pure_transposition_excluded_missing_letters'])}` (rules out pure transposition)",
        "",
        "| Glyph | Value | Count | Pct | Category | Note |",
        "|---|---|---:|---:|---|---|",
    ])
    for r in payload["key_table"]:
        lines_md.append(f"| `{r['glyph']}` | {r['strict_value']} | {r['count']} | {r['pct']:.2f}% | {r['category']} | {r['note']} |")

    lines_md.extend([
        "",
        "## Negative-Result Cryptanalysis",
        "",
        f"- **Caesar (all 26 shifts, both readings):** `{len(neg['caesar_26_hits'])}` hits",
        f"- **Affine (`{neg['affine_pairs_tested']}` coprime pairs):** `{len(neg['affine_multiword_hits'])}` multi-word hits",
        f"- **Atbash:** `{neg['atbash_strict']}` (strict) / `{neg['atbash_published']}` (published)",
        f"- **Periodic keystreams (p=1..8) for {neg['cribs_tested']} French holiday cribs:** `{len(neg['crib_periodic_key_hits_p1_to_p8'])}` hits",
        f"- **Exact monoalphabetic crib pattern matches:** `{len(neg['monoalphabetic_exact_crib_hits'])}` hits",
        "",
        "Additional negative sweeps executed during analysis:",
        "",
    ])
    for s in neg["additional_sweeps_negative"]:
        lines_md.append(f"- {s}")

    lines_md.extend([
        "",
        "Note on period-5 IoC: average per-column IoC on L1+L2 is `0.2000` (columns `JTFA`, `VABC`, `EAA`, `TTB`, `LLE`), "
        "yielding 3 matching pairs out of 21 total intra-column pairs versus `1.85` expected from the overall IoC `0.0882` "
        "(statistically consistent with chance on `N=17`). Exhaustive beam-search on period-5 Vigenere/Beaufort produced no "
        "readable French plaintext.",
        "",
        "## Archive Provenance (No Raw Scans Embedded)",
        "",
        "| File | Side / Context | Size | Bytes | SHA-256 |",
        "|---|---|---|---:|---|",
    ])
    for img in payload["archive_images"]:
        lines_md.append(f"| `{img['file']}` | {img['side']} | {img['size']} | {img['bytes']} | `{img['sha256']}` |")

    lines_md.extend([
        "",
        "## Open Lead",
        "",
        "L'Est Republicain (26 Dec 2023) mentions a **second** postcard to M. et Mme Lemaire carrying the same closing. "
        "High-resolution imaging of that second card (and any other Lemaire family correspondence) should verify whether "
        "L1#11 is unambiguously `F` or `E` and whether L2#2 is consistently `A` across both cards.",
        "",
    ])
    return "\n".join(lines_md)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Regenerate JSON, TSVs, and REPORT markdown.")
    args = ap.parse_args()

    payload = build_payload()
    expected = {
        "cat7268_verified.json": json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        "cat7268_key.tsv": render_key_tsv(payload),
        "cat7268_lines.tsv": render_lines_tsv(payload),
        "REPORT_cat7268.md": render_report(payload),
    }

    if args.write:
        for name, content in expected.items():
            (HERE / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"WROTE {len(expected)} artifacts for Cat #7268.")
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
        f"REPLAY OK: Cat #7268 ({payload['metrics']['transcribed_tokens']} tokens, "
        f"{payload['metrics']['distinct_glyphs_strict']} glyphs, "
        f"IC={payload['metrics']['index_of_coincidence_strict']}, verdict={payload['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
