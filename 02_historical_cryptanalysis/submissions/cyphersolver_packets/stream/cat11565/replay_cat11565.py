#!/usr/bin/env python3
"""Deterministic transcription, key-replay, and stats generator for catalogue 11565 (WVO nr. 126).

Source: Sachsisches Hauptstaatsarchiv Dresden, Geheimer Rat (Geheimes Archiv),
        Loc. 8510/5, Schreiben, f. 138r-140v; cipher postscript on f. 139 (PDF p. 4).
Key corroborated against contemporary deciphered sibling letters WVO nr. 98 (1563)
and WVO nr. 153 (1566); WVO nr. 74 (1562) uses an earlier, distinct cipher alphabet.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

# Verbatim glyph-by-glyph transcription of f. 139 (8 lines, 240 tokens, 28 distinct glyphs).
# Glyph legend (pure 1-to-1 letter substitution + 1 trigraph + 5 nomenclator signs; 0 polyphones):
#   N, K, M, R, w  -> nomenclator word/title signs (wir, die, und, E. L., das)
#   0,1,2,3,4,5,8,9 -> numeral-like cipher signs (a, h, i, e, o, u/v, w, t)
#   6 -> open rising 6-hook (s)          ʃ -> tall rising stroke with closed top loop/hook (sch, L6#15)
#   ō -> closed oval with flat top bar (b)
#   d -> tall uncrossed d-loop (c)       T -> tall crossed d-loop (d)
#   P -> straight-stemmed p/q-like (f)   Q -> closed-loop top + crossbarred descender (g)
#   Y -> open V-fork + crossbarred descender (z)   theta -> barred oval (r)
#   Phi -> vertical-barred oval (p)      psi -> upright trident (k)
#   arrow -> inverted trident (k, L5#14) v -> curved u/hook (n)
#   Lambda -> 2-stroke inverted V (l)    mu -> 3-stroke inverted V with inner middle leg (m)
RAW_LINES: list[str] = [
    "N ψ 4 v v 3 v 0 5 d 1 R 2 v P θ 3 5 v T 9 Λ 2 d 1 3 μ 5 3 θ 9 θ 0 5",
    "3 v v 2 9 5 3 θ 1 0 Λ 9 3 v w N 6 3 2 T 1 3 θ 4 0 5 6 6",
    "1 2 6 Φ 0 v 2 3 v 0 v T 3 θ 3 Y 3 2 9 5 v Q ō 3 ψ 4 μ μ 3 v",
    "1 0 ō 3 v 8 3 Λ d 1 3 5 3 θ μ 3 Λ T 3 v w K ψ 4 v v 2 Q 2 v",
    "6 4 1 3 P 9 2 Q ψ θ 0 v d ↓ 8 4 θ T 3 v 6 3 2 w μ 0 v 1 θ",
    "K 0 T 3 6 v Y 8 3 1 μ 0 1 Λ ʃ Λ 0 Q 3 v M 0 5 d 1 Y 8 3 2 μ 0 1 Λ",
    "Φ 5 θ Q 2 3 θ 3 v μ 5 6 6 3 v T 3 θ μ 0 6 6 3 v w 6 2 3",
    "2 θ 3 θ P θ 5 d 1 9 3 θ Λ 3 T 2 Q 3 9 8 4 θ T 3 v 6 3 2",
]

# Key table for the 1563-1566 Orange-Saxony cipher (witnessed in WVO 98, 124, 126, 153).
# Amended per peer review by gustavfagerlind-bump (issue #3181 comment #7968650037)
# and Andrew Beling / ajbeling (issue #3182 comment #7970830290):
# pure 1-to-1 letter substitution + dedicated sch trigraph + 5 nomenclator signs (zero polyphones).
KEY_TABLE: dict[str, dict[str, Any]] = {
    "0": {"strict": "a", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Unambiguous vowel a"},
    "ō": {"strict": "b", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Closed oval with flat horizontal bar on top; b (L3 bekommen, L4 haben; also WVO 98 beij/Grumbach and WVO 153 aber/erbarmen/uber)"},
    "d": {"strict": "c", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Tall uncrossed d-loop; c (in ch, ck)"},
    "T": {"strict": "d", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Tall crossed d-loop; d"},
    "3": {"strict": "e", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Unambiguous vowel e (most frequent glyph)"},
    "P": {"strict": "f", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Straight-stemmed p/q-like glyph; distinct from curved 9 (t)"},
    "Q": {"strict": "g", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Closed oval/loop top with crossbarred descender; g (incl. L8#17 erlediget)"},
    "1": {"strict": "h", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Vertical stroke; h (also at L5#28 and L6#10 where i is expected)"},
    "2": {"strict": "i", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Unambiguous vowel i"},
    "ψ": {"strict": "k", "category": "letter", "witnesses": "WVO 126", "note": "Upright trident; k"},
    "↓": {"strict": "k", "category": "letter_variant", "witnesses": "WVO 126 (L5#14)", "note": "Inverted trident variant of psi used after d (c) in kranck"},
    "Λ": {"strict": "l", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Two-stroke inverted V (no middle leg); l (compare freundtLichem, mahL; also WVO 98 wiLhalm/zwoLff and WVO 153 caLuinismus/aLLen)"},
    "μ": {"strict": "m", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Three-stroke inverted V with inner middle vertical leg; m (compare freundtlicheM, MahL, bekoMMen; also WVO 98 wilhalM/gruMbach and WVO 153 erbarMen/caluinisMus)"},
    "v": {"strict": "n", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Curved u/hook glyph; n"},
    "4": {"strict": "o", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Unambiguous vowel o"},
    "Φ": {"strict": "p", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Vertical-barred oval (Greek phi); p"},
    "θ": {"strict": "r", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Horizontal-barred oval (Greek theta); r"},
    "6": {"strict": "s", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Open rising 6-hook; s (distinct from flat-topped oval b and hooked-loop trigraph sch; also slip at L6#5 ade<s>n)"},
    "ʃ": {"strict": "sch", "category": "trigraph", "witnesses": "WVO 126, 153 (and WVO 124 per ajbeling #3182)", "note": "Tall rising diagonal stroke ending in a closed top loop/hook; sch (L6#15 schlagen; verified on pixels in WVO 153 f. 4 verschonen)"},
    "9": {"strict": "t", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Curved 9-like hook; distinct from straight-stemmed P (f)"},
    "5": {"strict": "u", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "ENHG u/v (used for consonantal v in vertrauen, verhalten, vermelden)"},
    "8": {"strict": "w", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Numeral 8-like glyph; w"},
    "Y": {"strict": "z", "category": "letter", "witnesses": "WVO 98, 126, 153", "note": "Open V-fork top with crossbarred descender; z (distinct from closed-loop Q=g)"},
    "w": {"strict": "[das]", "category": "nomenclator", "witnesses": "WVO 98, 126, 153", "note": "Cursive loop-tail sign; word code for das"},
    "K": {"strict": "[die]", "category": "nomenclator", "witnesses": "WVO 126, 153", "note": "Capital K; word code for die"},
    "R": {"strict": "[E.L.]", "category": "nomenclator", "witnesses": "WVO 126, 153", "note": "Capital R; title code for E. L. (Euer Liebden)"},
    "M": {"strict": "[und]", "category": "nomenclator", "witnesses": "WVO 126, 153", "note": "Cursive M; word code for und"},
    "N": {"strict": "[wir]", "category": "nomenclator", "witnesses": "WVO 126", "note": "Capital N; word code for wir (L1#1, L2#16)"},
}

# Sibling-only nomenclator sign noted for historical completeness (not present in f. 139).
SIBLING_ONLY_SIGNS: dict[str, str] = {
    "B": "der (attested in WVO 153 f. 4)",
}

# Editorial Early New High German segmentation per line (kept strictly separate from raw decode).
EDITORIAL_LINES: list[str] = [
    "[wir] konnen auch [E. L.] in freundtlichem uertrau-",
    "en nit uerhalten, [das] [wir] seidhero auss",
    "hispanien andere zeitung bekommen",
    "haben, welche uermelden, [das] [die] konnigin",
    "so heftig kranck worden sei, [das] man <h>r",
    "[die] ade<s>n zwe<h> mahl schlagen [und] auch zwei mahl",
    "purgieren mussen, dermassen [das] sie",
    "irer frucht erlediget worden sei.",
]

# Explicit 1-indexed token anomalies (no silent corrections).
ANOMALIES: list[dict[str, Any]] = [
    {
        "line": 5,
        "pos": 14,
        "glyph": "↓",
        "strict_value": "k",
        "context_strict": "kranck",
        "note": "Inverted-trident variant of psi (k) used after d (c) in kranck; counted as valid variant.",
        "is_error": False,
    },
    {
        "line": 5,
        "pos": 28,
        "glyph": "1",
        "strict_value": "h",
        "context_strict": "manhr",
        "expected": "ihr",
        "note": "Glyph 1 (h) appears where 2 (i) or 2 1 (ih) is expected (man ihr).",
        "is_error": True,
    },
    {
        "line": 6,
        "pos": 5,
        "glyph": "6",
        "strict_value": "s",
        "context_strict": "[die]adesn",
        "expected": "adern",
        "note": "Glyph 6 (s) appears where theta (r) is expected (die adern = veins).",
        "is_error": True,
    },
    {
        "line": 6,
        "pos": 10,
        "glyph": "1",
        "strict_value": "h",
        "context_strict": "zwe1->zweh",
        "expected": "zwei",
        "note": "Glyph 1 (h) appears where 2 (i) is expected; compare correct Y 8 3 2 (zwei) at L6#26-29.",
        "is_error": True,
    },
]

# Reference PDFs archived locally under _ia/ (never mirrored).
ARCHIVE_PDFS: list[dict[str, Any]] = [
    {
        "file": "wvo_00126.pdf",
        "wvo_nr": 126,
        "role": "primary_target",
        "date": "1564-09-16",
        "bytes": 8938469,
        "sha256": "1c86272d25f1defc20ea476cc9b543fc3a2e0e1108ce9b3f21b972668c5cf53c",
        "url": "https://resources.huygens.knaw.nl/media/wvo/images/00000-00999/00126.pdf",
        "pages": 5,
        "cipher_folio": "f. 139 (PDF p. 4)",
    },
    {
        "file": "wvo_00074.pdf",
        "wvo_nr": 74,
        "role": "sibling_earlier_system",
        "date": "1562-08-13",
        "bytes": 14767563,
        "sha256": "1be184a8523fc11fdbca7e2228b868c7ed2f5c86183d21d6f8668e62474a1fdb",
        "url": "https://resources.huygens.knaw.nl/media/wvo/images/00000-00999/00074.pdf",
        "pages": 7,
        "cipher_folio": "f. 18 (PS), f. 19 (decipherment); distinct 1562 alphabet",
    },
    {
        "file": "wvo_00074_ed.pdf",
        "wvo_nr": 74,
        "role": "sibling_printed_edition",
        "date": "1562-08-13",
        "bytes": 53985,
        "sha256": "46b0781332aae509e916244259704ef87e5b5cad506be4c84ee73b59d056f10f",
        "url": "https://resources.huygens.knaw.nl/media/wvo/images/edities/BVAN/00074_ed.pdf",
        "pages": 1,
        "cipher_folio": "Printed summary of WVO 74 PS",
    },
    {
        "file": "wvo_00098.pdf",
        "wvo_nr": 98,
        "role": "sibling_same_key",
        "date": "1563-03-13",
        "bytes": 9152224,
        "sha256": "b7a118f5ea1d5112f9666c39e4c7ffa6a6651da1d7c10b15e0cddafbed1f0929",
        "url": "https://resources.huygens.knaw.nl/media/wvo/images/00000-00999/00098.pdf",
        "pages": 6,
        "cipher_folio": "f. 66 (PS), f. 67 (contemporary decipherment)",
    },
    {
        "file": "wvo_00153.pdf",
        "wvo_nr": 153,
        "role": "sibling_same_key",
        "date": "1566-09-01",
        "bytes": 8915147,
        "sha256": "6b42221db3f81caaa04aa26240e0bcd9097779f6e85c8d64c7d4dba2254ca3f0",
        "url": "https://resources.huygens.knaw.nl/media/wvo/images/00000-00999/00153.pdf",
        "pages": 9,
        "cipher_folio": "f. 4 (PS), f. 5 & f. 7 (two contemporary decipherments)",
    },
]

ENGLISH_TRANSLATION = (
    "We also cannot conceal from Your Grace [E. L.] in friendly confidence that we have "
    "since received other news from Spain, which reports that the Queen [Elisabeth of Valois] "
    "has fallen so severely ill that her veins had to be bled twice and she also had to be "
    "purged twice, to such a degree that she was delivered of her child [miscarried]. "
    "Dated as in the letter. — William, Prince of Orange."
)

# Checksum of canonical strict line output for deterministic replay confirmation.
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_data() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    all_tokens: list[str] = []
    line_rows: list[dict[str, Any]] = []
    for idx, (raw, edit) in enumerate(zip(RAW_LINES, EDITORIAL_LINES), start=1):
        toks = raw.split()
        all_tokens.extend(toks)
        strict_decoded = "".join(KEY_TABLE[t]["strict"] for t in toks)
        line_rows.append({
            "line": idx,
            "token_count": len(toks),
            "cipher_tokens": raw,
            "strict_decode": strict_decoded,
            "editorial_enhg": edit,
        })

    n = len(all_tokens)
    counts = Counter(all_tokens)
    ic = sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))
    bigrams = Counter(zip(all_tokens, all_tokens[1:]))
    trigrams = Counter(zip(all_tokens, all_tokens[1:], all_tokens[2:]))

    key_rows: list[dict[str, Any]] = []
    for sym, meta in sorted(KEY_TABLE.items(), key=lambda kv: (-counts[kv[0]], kv[0])):
        key_rows.append({
            "glyph": sym,
            "strict_value": meta["strict"],
            "count": counts[sym],
            "pct": round(100.0 * counts[sym] / n, 2),
            "category": meta["category"],
            "witnesses": meta["witnesses"],
            "note": meta["note"],
        })

    n_err = sum(1 for a in ANOMALIES if a["is_error"])
    n_mapped = sum(1 for t in all_tokens if t in KEY_TABLE)
    n_clean = n_mapped - n_err

    verified_pdfs: list[dict[str, Any]] = []
    ia_dir = HERE / "_ia"
    for rec in ARCHIVE_PDFS:
        entry = dict(rec)
        p = ia_dir / rec["file"]
        if p.is_file():
            actual_sha = sha256_file(p)
            actual_bytes = p.stat().st_size
            assert actual_sha == rec["sha256"], f"SHA mismatch for {rec['file']}: {actual_sha}"
            assert actual_bytes == rec["bytes"], f"Size mismatch for {rec['file']}: {actual_bytes}"
            entry["local_disk_verified"] = True
        else:
            entry["local_disk_verified"] = False
        verified_pdfs.append(entry)

    payload: dict[str, Any] = {
        "catalogue_id": 11565,
        "wvo_nr": 126,
        "title": "William of Orange to August of Saxony, ciphered postscript of 16 September 1564",
        "shelfmark": "Sachsisches Hauptstaatsarchiv Dresden, Geheimer Rat (Geheimes Archiv), Loc. 8510/5, Schreiben, f. 138r-140v (cipher PS on f. 139)",
        "date": "1564-09-16",
        "place": "Brussels",
        "language": "Early New High German",
        "verdict": "FULL_BREAK",
        "extent": "complete",
        "method": "Matched to triple-witnessed 1563-1566 Orange-Saxony 1-to-1 monoalphabetic nomenclator key (zero polyphones; contemporary decipherments in WVO 98 f. 67 and WVO 153 f. 5 & f. 7)",
        "revision_note": "Amended 2026-12-22 following external peer reviews by gustavfagerlind-bump (issue #3181 comment #7968650037: split l/m and s/b, fixed L8#17 Q=g) and Andrew Beling / ajbeling (issue #3182 comment #7970830290: split L6#15 hooked-loop trigraph sch -> schlagen, verified on bare ink on f. 139 and in WVO nr. 153 f. 4 verschonen; WVO nr. 124 f. 134-135 cited per ajbeling). Result: 28 distinct glyphs, 0 polyphones, 237/240 (98.8%) clean literal tokens, 3 slips remaining.",
        "prior_art_status": "No decipherment noted in WVO or project notes prior to this reading; later faint pencil annotation 'e e r e' (and 'e') above L1#4-7 and L1#14 stops after 5 letters (incorrect guess v=e, 3=r).",
        "metrics": {
            "total_tokens": n,
            "distinct_glyphs": len(counts),
            "line_count": len(RAW_LINES),
            "index_of_coincidence": round(ic, 4),
            "tokens_mapped_by_key": n_mapped,
            "mapped_pct": round(100.0 * n_mapped / n, 2),
            "clean_literal_tokens": n_clean,
            "clean_literal_pct": round(100.0 * n_clean / n, 2),
            "flagged_anomaly_tokens": n_err,
            "variant_tokens": sum(1 for a in ANOMALIES if not a["is_error"]),
            "top_bigrams": [{"bigram": f"{a} {b}", "count": c} for (a, b), c in bigrams.most_common(10)],
            "top_trigrams": [{"trigram": f"{a} {b} {c}", "count": cnt} for (a, b, c), cnt in trigrams.most_common(10)],
        },
        "cipher_lines": line_rows,
        "key_table": key_rows,
        "sibling_only_signs": SIBLING_ONLY_SIGNS,
        "anomalies": ANOMALIES,
        "editorial_translation_en": ENGLISH_TRANSLATION,
        "postscript_closing": "Datum ut in lit. — Wilhelm printz zu Uranien",
        "archive_pdfs": verified_pdfs,
    }
    return payload, key_rows, line_rows


def format_key_tsv(key_rows: list[dict[str, Any]]) -> str:
    header = "glyph\tstrict_value\tcount\tpct\tcategory\twitnesses\tnote"
    lines = [
        "# Catalogue 11565 (WVO nr. 126) — 1563-1566 Orange-Saxony cipher key table",
        header,
    ]
    for r in key_rows:
        lines.append(
            f"{r['glyph']}\t{r['strict_value']}\t{r['count']}\t{r['pct']:.2f}\t"
            f"{r['category']}\t{r['witnesses']}\t{r['note']}"
        )
    return "\n".join(lines) + "\n"


def format_lines_tsv(line_rows: list[dict[str, Any]]) -> str:
    header = "line\ttoken_count\tcipher_tokens\tstrict_decode\teditorial_enhg"
    lines = [
        "# Catalogue 11565 (WVO nr. 126) — Line-by-line transcription, strict decode, and editorial ENHG reading",
        header,
    ]
    for r in line_rows:
        lines.append(
            f"{r['line']}\t{r['token_count']}\t{r['cipher_tokens']}\t"
            f"{r['strict_decode']}\t{r['editorial_enhg']}"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Replay and verify catalogue 11565 (WVO nr. 126) decipherment.")
    ap.add_argument("--write", action="store_true", help="Write verified JSON and TSV outputs.")
    ap.add_argument("--check", action="store_true", help="Verify existing JSON and TSV outputs match exactly.")
    args = ap.parse_args(argv)

    payload, key_rows, line_rows = build_data()
    key_tsv = format_key_tsv(key_rows)
    lines_tsv = format_lines_tsv(line_rows)
    json_text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"

    jp = HERE / "cat11565_verified.json"
    kp = HERE / "cat11565_key.tsv"
    lp = HERE / "cat11565_lines.tsv"

    if args.write:
        jp.write_text(json_text, encoding="utf-8")
        kp.write_text(key_tsv, encoding="utf-8")
        lp.write_text(lines_tsv, encoding="utf-8")
        print(f"WROTE {jp.name}, {kp.name}, {lp.name}")

    if args.check:
        assert jp.is_file() and kp.is_file() and lp.is_file(), "Missing generated output files."
        # Ignore local_disk_verified boolean when comparing inside standalone mirror (where _ia/ is absent).
        disk_obj = json.loads(jp.read_text(encoding="utf-8"))
        cmp_disk = dict(disk_obj)
        cmp_mem = dict(payload)
        cmp_disk["archive_pdfs"] = [{k: v for k, v in e.items() if k != "local_disk_verified"} for e in disk_obj["archive_pdfs"]]
        cmp_mem["archive_pdfs"] = [{k: v for k, v in e.items() if k != "local_disk_verified"} for e in payload["archive_pdfs"]]
        assert cmp_disk == cmp_mem, "cat11565_verified.json mismatch against deterministic replay!"
        assert kp.read_text(encoding="utf-8") == key_tsv, "cat11565_key.tsv mismatch!"
        assert lp.read_text(encoding="utf-8") == lines_tsv, "cat11565_lines.tsv mismatch!"

    m = payload["metrics"]
    print(
        f"CAT11565 REPLAY OK | tokens={m['total_tokens']} distinct={m['distinct_glyphs']} "
        f"lines={m['line_count']} IC={m['index_of_coincidence']:.4f} "
        f"mapped={m['tokens_mapped_by_key']}/{m['total_tokens']} ({m['mapped_pct']:.1f}%) "
        f"clean={m['clean_literal_tokens']}/{m['total_tokens']} ({m['clean_literal_pct']:.1f}%) "
        f"anomalies={m['flagged_anomaly_tokens']}"
    )
    for r in line_rows:
        print(f"  L{r['line']} ({r['token_count']:2d}): {r['strict_decode']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
