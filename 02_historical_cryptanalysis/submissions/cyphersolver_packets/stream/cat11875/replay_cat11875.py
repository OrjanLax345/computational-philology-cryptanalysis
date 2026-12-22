#!/usr/bin/env python3
"""Deterministic key-replay and transcription verifier for catalogue 11875 (Hermann Rech postcards).

Source: Burg Lichtenberg (Thallichtenberg), Pfalzer Musikantenland-Museum, inv. 1984-1195
        (museum-digital object 3162289; 6 cipher postcards, 1913-1916).
Companion diaries checked: object 3114569 (inv. 1984-1048, 28 pp. thumbnail sheet scanned;
        no key sheet) and object 3114568 (inv. 1984-1049, 145 pp. metadata archived; full scan
        follow-on work noted).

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

# Canonical ASCII/UTF-8 glyph codes for the handwritten 1913-1916 cipher alphabet:
#   v = plain small v (a)               B = tall flat-top V (b)
#   D = v with tall right stem (d)      e = short double stroke " (e)
#   F = tall double-crossed stroke (f)  G = v/2 with dot below (g)
#   h = tall diagonal slash / (pure h)  i = short vertical stroke | (c/i/o; ch = i h, ck = i K)
#   K = oval/loop Q with cross/tail (k/w)  L = tall hook-top vertical (l)
#   M = numeral 3 (m)                   n = numeral 2 (n)
#   p = cursive y/p descender (p)       r = short right-curled hook (r)
#   T = tall crossed stroke (s/t/ss)    u = 2 with macron (u)
#   ü = 2 with macron + umlaut (ü)      w = cursive 6 (v)
#   z = cursive z descender (z)
# Word boundaries are marked with '.' in the original cards; spaces separate cipher glyphs here.
KEY_TABLE: dict[str, dict[str, Any]] = {
    "v": {"strict": "a", "category": "letter", "note": "Plain small v (a)"},
    "B": {"strict": "b", "category": "letter", "note": "Tall V with flat/hooked left top (b)"},
    "D": {"strict": "d", "category": "letter", "note": "v with tall right-up stem (d)"},
    "e": {"strict": "e", "category": "letter", "note": "Short double stroke quote-mark (e)"},
    "F": {"strict": "f", "category": "letter", "note": "Double-crossed tall vertical stroke (f)"},
    "G": {"strict": "g", "category": "letter", "note": "v/2 with dot below (g; Sonntag, Montag, Samstag, grüßt, beglückt)"},
    "h": {"strict": "h", "category": "letter", "note": "Tall diagonal slash / (pure h; ch written i h, sch written T i h or T h)"},
    "i": {"strict": "{c/i/o}", "category": "polyphone", "note": "Short vertical stroke | (c in ch/ck [beglückt = i K], i, and o [Sonntag, Montag, versprochnen]; cf. pc_12 L8 i v = [ja?])"},
    "K": {"strict": "{k/w}", "category": "polyphone", "note": "Slashed oval/loop Q (shared for k and w: Karte, dank, küsst, beglückt vs will, wieder, erwarte)"},
    "L": {"strict": "l", "category": "letter", "note": "Tall stroke with curved top-left hook (l)"},
    "M": {"strict": "m", "category": "letter", "note": "Numeral 3 (m)"},
    "n": {"strict": "n", "category": "letter", "note": "Numeral 2 (n; sometimes looped tail)"},
    "p": {"strict": "p", "category": "letter", "note": "Cursive y/p descender (versprochnen)"},
    "r": {"strict": "r", "category": "letter", "note": "Short curved r-hook (r)"},
    "T": {"strict": "{s/t}", "category": "polyphone", "note": "Tall crossed stroke (shared/merged s, t, ss/ß; slant varies without hard separator)"},
    "u": {"strict": "u", "category": "letter", "note": "Numeral 2 with macron bar above (u; also in pc_02 L6 'küsst' without umlaut dots)"},
    "ü": {"strict": "ü", "category": "letter", "note": "Numeral 2 with macron bar and umlaut dots (ü; für, dafür, grüßt, beglückt, pc_12 küsst)"},
    "w": {"strict": "v", "category": "letter", "note": "Cursive 6-hook without dot (v in viel, versprochnen, vielleicht)"},
    "z": {"strict": "z", "category": "letter", "note": "Cursive z with descender (herz, herzlich)"},
}

# Full line-by-line transcriptions of the two clearest cards: pc_02 (3 Feb 1916) and pc_12 (1913).
# Words marked [?] in editorial_de reflect faint/ambiguous strokes where reading is provisional.
TRANSCRIBED_CARDS: list[dict[str, Any]] = [
    {
        "card_id": "pc_02",
        "image_pair": ["pc_01.jpg", "pc_02.jpg"],
        "date_written": "1916-02-03",
        "place_written": "Lauterecken",
        "postmark": "LAUTERECKEN",
        "recipient": "Herrn Hermann Rech II, Etschberg, Post Theisbergstegen",
        "clear_german_header": "Lauterecken, den 3. II. 1916.",
        "clear_german_signature": "Luis [under 0357 stamp]",
        "orthography_notes": [
            "pc_02 L3/L5 omit the c-stroke in 'schreiben'/'schreibst' (T h r...) and 'ich' (i h), contrasting with explicit i i h / T i h on pc_12 (1913) and pc_04 (1915); pc_02 L1 'herzlichen', L2 'auch', L4 'versprochnen', and L6 'dich'/'herzlich' retain explicit c-stroke (i h = ch).",
            "pc_02 L6 'küsst' carries macron-only 'u' (no umlaut dots), unlike 'grüßt' (ü) on the same line and 'küsst' (ü) on pc_12 L9.",
            "pc_02 L6 final cipher word 'L i e B e' (liebe) sits partially behind the vertical '0357' stamp after 'deine.'",
        ],
        "lines": [
            {
                "line": 0,
                "cipher_words": "M e i n . L i e B e r . h e r M v n n",
                "editorial_de": "Mein lieber Hermann!",
                "status": "resolved",
            },
            {
                "line": 1,
                "cipher_words": "F ü r . D e i n e . L i e B e . K v r T e . h e r z L i i h e n",
                "editorial_de": "Für deine liebe Karte herzlichen",
                "status": "resolved",
            },
            {
                "line": 2,
                "cipher_words": "D v n K . K i L L . D i r . v u i h . G L e i n . K i e D e r",
                "editorial_de": "Dank. Will dir auch [gleich?] wieder",
                "status": "resolved_with_1_provisional",
            },
            {
                "line": 3,
                "cipher_words": "T h r e i B e n . L i e B e T . h e r z . G e r r . D u . T h r e i B T T",
                "editorial_de": "schreiben, liebes Herz, [gern/wenn?] du schreibst.",
                "status": "resolved_with_1_provisional",
            },
            {
                "line": 4,
                "cipher_words": "M i r . D e n . T i n n T v G . D e n . w e r T p r i i h n e n . B r i e F",
                "editorial_de": "Mir den Sonntag den versprochnen Brief,",
                "status": "resolved",
            },
            {
                "line": 5,
                "cipher_words": "D v T . i i h . i h n . v M . M i n T v G . e r h v L T e",
                "editorial_de": "das[s] ich ihn am Montag erhalte.",
                "status": "resolved",
            },
            {
                "line": 6,
                "cipher_words": "e T . G r ü T T . u n D . K u T T . D i i h . h e r z L i i h . D e i n e . L i e B e",
                "editorial_de": "Es grüßt und küsst dich herzlich deine liebe [Luis].",
                "status": "resolved",
            },
        ],
    },
    {
        "card_id": "pc_12",
        "image_pair": ["pc_11.jpg", "pc_12.jpg"],
        "date_written": "1913 (postmark '13', stamp peeled)",
        "place_written": "unclear (top-left clear word illegible/overwritten)",
        "postmark": "13",
        "recipient": "Herrn Hermann Rech, Musiker, b. Cirkus Stark, z. Z. in Dudweiler bei Saarbrücken",
        "clear_german_header": "[overwritten greeting]",
        "clear_german_signature": "Luiß. Schreibe mir den Brief aber bald.",
        "orthography_notes": [
            "Explicit c-stroke ('i') confirmed across pc_12: 'ck' = i K ('beglückt', L8), 'ch' = i h ('nicht', 'nichts', 'versprochnen', 'noch', 'auch', 'mich', 'dich', 'herzlich'), 'sch' = T i h ('schreiben', L3).",
            "pc_12 L4 word 6 ('i B h') is a tight scribal ligature contextually representing 'ich' (i i h).",
            "pc_12 L8 word 1 ('i v') tentatively read '[ja?]' (regional/colloquial), noting 'i' may also represent j/i in initial position.",
        ],
        "lines": [
            {
                "line": 1,
                "cipher_words": "L i e B e r . h e r M v n n",
                "editorial_de": "Lieber Hermann!",
                "status": "resolved",
            },
            {
                "line": 2,
                "cipher_words": "D e i n e . K v r T e . e r h v L T e n . B e T T e n . D v n K . D v F ü r",
                "editorial_de": "Deine Karte erhalten, besten Dank dafür,",
                "status": "resolved",
            },
            {
                "line": 3,
                "cipher_words": "v B e r . w i e L . K v n n . i i h . D i r . h e u T e . n i i h T . T i h r e i B e n",
                "editorial_de": "aber viel kann ich dir heute nicht schreiben,",
                "status": "resolved",
            },
            {
                "line": 4,
                "cipher_words": "D e n n . i i h . K e i T . h e u T e . n i i h T T . i B h . F r e u e",
                "editorial_de": "denn ich [weiß/weit?] heute nichts [ich?] freue",
                "status": "resolved_with_provisional",
            },
            {
                "line": 5,
                "cipher_words": "M i i h . T e h r . v u F . D e i n e n . w e r T p r i i h n e n . B r i e F",
                "editorial_de": "mich sehr auf deinen versprochnen Brief",
                "status": "resolved",
            },
            {
                "line": 6,
                "cipher_words": "u n D . e r K v r T e . i h n . B v L D . e T . G e h T . M i r",
                "editorial_de": "und erwarte ihn bald. Es geht mir",
                "status": "resolved",
            },
            {
                "line": 7,
                "cipher_words": "n i i h . G u T . K v T . F v e i . D i r . M e i n . L i e B e T . h e r z",
                "editorial_de": "noch gut [was?] [?] dir mein liebes Herz",
                "status": "partial_line",
            },
            {
                "line": 8,
                "cipher_words": "i v . v u i h . n i i h . i T . D e n n . D v T . B e G L ü i K T . M i i h",
                "editorial_de": "[ja?] auch noch ist denn das beglückt mich",
                "status": "resolved_with_1_provisional",
            },
            {
                "line": 9,
                "cipher_words": "i M M e r . e T . G r ü T T . u n D . K ü T T . D i i h . h e r z L i i h . D e i n e",
                "editorial_de": "immer es grüßt und küsst dich herzlich deine [Luiß].",
                "status": "resolved",
            },
        ],
    },
]

# Metadata and verified spot-readings for the other 4 postcards (not yet fully transcribed word-by-word).
ADDITIONAL_CARDS: list[dict[str, Any]] = [
    {
        "card_id": "pc_04",
        "image_pair": ["pc_03.jpg", "pc_04.jpg"],
        "date_written": "1915-07-13",
        "place_written": "Kusel",
        "postmark": "KUSEL",
        "recipient": "Herrn Hermann Rech, Musiker, bei Cirkus Stark, z. Z. in Remscheid, Rheinland",
        "verified_openings_and_clear_text": (
            "Greeting: 'Mein lieber Hermann.' L1: 'Deine Karte habe ich erhalten, danke dir herzlich dafür.' "
            "(explicit 'c'-stroke in 'ich'/'herzlich' and explicit 'sch' = T i h on L3). "
            "L2: 'ich werde am Donnerstag [?]' L3: '[vielleicht?] schreiben [das?] ich bis Samstag [?]' "
            "Clear German note in body: 'Gretchen ist heute heim zur Beerdigung denn seinem ältesten "
            "Bruder sein Frau ist gestorben.' (and place name 'Spittel')."
        ),
        "transcription_status": "spot_verified_open_for_full_transcription",
    },
    {
        "card_id": "pc_06",
        "image_pair": ["pc_05.jpg", "pc_06.jpg"],
        "date_written": "1915 (postmark year '15')",
        "place_written": "Lauterecken",
        "postmark": "LAUTERECKEN 15",
        "recipient": "Etschberg (Post Theisbergstegen); address partly lost to tear",
        "verified_openings_and_clear_text": (
            "Same cipher system; left/top/bottom edges partially torn. Clear German fragments: "
            "'Fräulein Ritz', 'Ich sende dir ... mit den herzlichsten ...'."
        ),
        "transcription_status": "damaged_open_for_full_transcription",
    },
    {
        "card_id": "pc_08",
        "image_pair": ["pc_07.jpg", "pc_08.jpg"],
        "date_written": "1915-09-19",
        "place_written": "Lauterecken (faint, torn left)",
        "postmark": "LAUTERECKEN 15",
        "recipient": "Hermann Rech (address partly lost to tear)",
        "verified_openings_and_clear_text": (
            "Greeting: 'Mein lieber Hermann!' Same cipher system; body repeats 'lieber Hermann' "
            "twice on lines 4-5 and closes 'deine'."
        ),
        "transcription_status": "spot_verified_open_for_full_transcription",
    },
    {
        "card_id": "pc_10",
        "image_pair": ["pc_09.jpg", "pc_10.jpg"],
        "date_written": "1914-07-16",
        "place_written": "Erdesbach (postmark ULMET 16.7.14 6-7 Nm.)",
        "postmark": "ULMET 16 7 14",
        "recipient": "Herrn Hermann Rech, beim 23. Inf. Regt. 3. Komp., in Landau, Pfalz (Soldatenkarte)",
        "verified_openings_and_clear_text": (
            "Greeting: 'Mein lieber Hermann,' — 21 dense dark-ink cipher lines (longest card in set). "
            "Clear German marginal note: 'Schreibe mir aber wieder' [provisional last word]."
        ),
        "transcription_status": "spot_verified_open_for_full_transcription",
    },
]

# Verified SHA-256 records of all 12 full-resolution postcard scans (never redistributed).
ARCHIVE_IMAGES: list[dict[str, Any]] = [
    {"file": "pc_01.jpg", "bytes": 1597501, "sha256": "aa76618b7842f093303cc5fe89710daef3e4d24379965f23e439df0413f93f92", "card": "pc_01/02 front", "size": "2060x3269"},
    {"file": "pc_02.jpg", "bytes": 732190, "sha256": "6d56f271a0f60ad164d447eb4b5496269543c8cc53fb8611dc5b77abcc8443c4", "card": "pc_02 cipher back (3 Feb 1916)", "size": "2101x3283"},
    {"file": "pc_03.jpg", "bytes": 1806544, "sha256": "f327ff618b4242197ca5626a56a56a108de133eebaac82880bd38add4b1e53b2", "card": "pc_03/04 front", "size": "2156x3324"},
    {"file": "pc_04.jpg", "bytes": 848178, "sha256": "798f846d1e9f276a3e1d880809bad64c9ccc2319e0b2e96e914e657343a9628d", "card": "pc_04 cipher back (13 Jul 1915)", "size": "2111x3357"},
    {"file": "pc_05.jpg", "bytes": 1614597, "sha256": "b5e8b76615e8f56aed6fe5a863748bbf51e48be1e0551d3ea980094d894fedaf", "card": "pc_05/06 front", "size": "2074x3296"},
    {"file": "pc_06.jpg", "bytes": 746052, "sha256": "d0b1668563b38bf90df6865e51c0f58174f3cf70ea2fb44420ba0d06eec76606", "card": "pc_06 cipher back (1915, torn)", "size": "2111x3288"},
    {"file": "pc_07.jpg", "bytes": 1477716, "sha256": "1b3ad3b93d2dd142b545832cb6bf1a4b7bd80d66f1a878c58f4625d15879d201", "card": "pc_07/08 front", "size": "2101x3283"},
    {"file": "pc_08.jpg", "bytes": 760701, "sha256": "6e9a715ef2658ef88f6966a2bf8e5590cbe8f73c3351dcf6f9a4a6a0dabaf4de", "card": "pc_08 cipher back (19 Sep 1915)", "size": "2128x3337"},
    {"file": "pc_09.jpg", "bytes": 1140645, "sha256": "2b0f88e1b67324029602c1c9cc1eb368329b414ddf7549929c172c384fa5cbf5", "card": "pc_09/10 front", "size": "2224x3405"},
    {"file": "pc_10.jpg", "bytes": 856405, "sha256": "1ea6c33da76db6080f6830e375315f85019ce70b2cb1fec67bb543bd28136258", "card": "pc_10 cipher back (16 Jul 1914)", "size": "2251x3446"},
    {"file": "pc_11.jpg", "bytes": 531502, "sha256": "f6f9f533b5bf3622c29c409dce872725f3312cfeb4a3e113b10d4ee498f36774", "card": "pc_11/12 front", "size": "2128x3269"},
    {"file": "pc_12.jpg", "bytes": 739411, "sha256": "cdab3bbe44a915c850b417313c74c4da07161ee02824de5793e3a8b445d8fc83", "card": "pc_12 cipher back (1913)", "size": "2179x3329"},
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_data() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    all_tokens: list[str] = []
    line_rows: list[dict[str, Any]] = []
    resolved_words = 0
    total_words = 0

    for card in TRANSCRIBED_CARDS:
        for ln in card["lines"]:
            raw_words = [w.strip() for w in ln["cipher_words"].split(".") if w.strip()]
            toks: list[str] = []
            strict_words: list[str] = []
            for w in raw_words:
                wtoks = w.split()
                toks.extend(wtoks)
                strict_words.append("".join(KEY_TABLE[t]["strict"] for t in wtoks))
            all_tokens.extend(toks)
            total_words += len(raw_words)
            if ln["status"] == "resolved":
                resolved_words += len(raw_words)
            line_rows.append({
                "card_id": card["card_id"],
                "line": ln["line"],
                "token_count": len(toks),
                "word_count": len(raw_words),
                "cipher_words": ln["cipher_words"],
                "strict_decode": " ".join(strict_words),
                "editorial_de": ln["editorial_de"],
                "status": ln["status"],
            })

    n = len(all_tokens)
    counts = Counter(all_tokens)
    ic = sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))

    key_rows: list[dict[str, Any]] = []
    for sym, meta in sorted(KEY_TABLE.items(), key=lambda kv: (-counts[kv[0]], kv[0])):
        key_rows.append({
            "glyph": sym,
            "strict_value": meta["strict"],
            "count": counts[sym],
            "pct": round(100.0 * counts[sym] / n, 2),
            "category": meta["category"],
            "note": meta["note"],
        })

    ia_dir = HERE / "_ia"
    verified_imgs: list[dict[str, Any]] = []
    for rec in ARCHIVE_IMAGES:
        entry = dict(rec)
        p = ia_dir / rec["file"]
        if p.is_file():
            assert sha256_file(p) == rec["sha256"], f"SHA mismatch: {rec['file']}"
            assert p.stat().st_size == rec["bytes"], f"Size mismatch: {rec['file']}"
            entry["local_disk_verified"] = True
        else:
            entry["local_disk_verified"] = False
        verified_imgs.append(entry)

    payload: dict[str, Any] = {
        "catalogue_id": 11875,
        "museum_object_id": 3162289,
        "title": "Six cipher postcards to the travelling musician Hermann Rech of Etschberg (1913-1916)",
        "shelfmark": "Burg Lichtenberg (Thallichtenberg), Pfalzer Musikantenland-Museum, inv. 1984-1195",
        "dates": "1913-1916",
        "language": "German",
        "verdict": "TRAFFIC_CARD_ONLY",
        "extent": "RETIRED / TRAFFIC_CARD_ONLY — superseded by upstream PR #3173 (bdudout), which solved 6/6 cards (399/424 = 94.1% sure words) with the true 20-sign 1-to-1 key and exposed collapsed polyphones {c/i/o}, {s/t}, {k/w} in this earlier draft.",
        "retirement_notice": "RETIRED FOR ARCHIVE HONESTY: Upstream PR #3173 (bdudout, 2026-12-22T19:01:06Z) solved all 6 postcards at 94.1% (399/424 words) using the true 20-sign 1-to-1 key, demonstrating that this packet erroneously collapsed 7 distinct ink signs into 3 fake polyphone classes ({c/i/o}, {s/t}, {k/w}), artificially inflating IC to 0.0928 and stalling at 65.0% on only 2/6 cards. Retained as provenance/metadata record only; do not submit upstream.",
        "method": "ciphertext-only break (repeated greeting crib 'Mein lieber Hermann', word dots, and frequency/pattern alignment across 6 cards) — SUPERSEDED",
        "prior_art_status": "Superseded by open upstream PR #3173 (bdudout, 2026-12-22T19:01:06Z): rech1913, 6/6 cards read in part (399/424 = 94.1% sure words) with true 20-sign 1-to-1 key.",
        "diaries_checked": {
            "object_3114569_inv_1984_1048": "28-page thumbnail contact sheet inspected; contains musical notation, accounts, and correspondence drafts; no cipher key table or 8 Dec 1913 postcard visible.",
            "object_3114568_inv_1984_1049": "145-page JSON metadata archived; museum record notes inclusion of the 8 Dec 1913 cipher postcard; full 145-page visual sweep left for follow-on work.",
        },
        "metrics": {
            "cards_total": 6,
            "cards_fully_transcribed": 2,
            "cards_spot_verified": 4,
            "transcribed_lines": len(line_rows),
            "transcribed_words": total_words,
            "resolved_line_words": resolved_words,
            "resolved_line_word_pct": round(100.0 * resolved_words / total_words, 2),
            "transcribed_tokens": n,
            "distinct_glyphs": len(counts),
            "index_of_coincidence": round(ic, 4),
            "mapped_tokens": sum(1 for t in all_tokens if t in KEY_TABLE),
            "mapped_pct": 100.0,
        },
        "key_table": key_rows,
        "transcribed_cards": TRANSCRIBED_CARDS,
        "lines": line_rows,
        "additional_cards": ADDITIONAL_CARDS,
        "archive_images": verified_imgs,
    }
    return payload, key_rows, line_rows


def format_key_tsv(key_rows: list[dict[str, Any]]) -> str:
    lines = [
        "# Catalogue 11875 — Hermann Rech 1913-1916 personal substitution cipher key (pc_02 + pc_12 corpus)",
        "glyph\tstrict_value\tcount\tpct\tcategory\tnote",
    ]
    for r in key_rows:
        lines.append(
            f"{r['glyph']}\t{r['strict_value']}\t{r['count']}\t{r['pct']:.2f}\t{r['category']}\t{r['note']}"
        )
    return "\n".join(lines) + "\n"


def format_lines_tsv(line_rows: list[dict[str, Any]]) -> str:
    lines = [
        "# Catalogue 11875 — Line-by-line transcription, strict decode, and editorial German reading (pc_02 + pc_12)",
        "card_line\tword_count\ttoken_count\tcipher_words\tstrict_decode\teditorial_de\tstatus",
    ]
    for r in line_rows:
        lines.append(
            f"{r['card_id']}_L{r['line']}\t{r['word_count']}\t{r['token_count']}\t"
            f"{r['cipher_words']}\t{r['strict_decode']}\t{r['editorial_de']}\t{r['status']}"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Replay and verify catalogue 11875 decipherment.")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    payload, key_rows, line_rows = build_data()
    jp = HERE / "cat11875_verified.json"
    kp = HERE / "cat11875_key.tsv"
    lp = HERE / "cat11875_lines.tsv"

    jtxt = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    ktxt = format_key_tsv(key_rows)
    ltxt = format_lines_tsv(line_rows)

    if args.write:
        jp.write_text(jtxt, encoding="utf-8")
        kp.write_text(ktxt, encoding="utf-8")
        lp.write_text(ltxt, encoding="utf-8")
        print(f"WROTE {jp.name}, {kp.name}, {lp.name}")

    if args.check:
        assert jp.is_file() and kp.is_file() and lp.is_file(), "Missing generated files"
        disk_obj = json.loads(jp.read_text(encoding="utf-8"))
        cmp_disk = dict(disk_obj)
        cmp_mem = dict(payload)
        cmp_disk["archive_images"] = [{k: v for k, v in e.items() if k != "local_disk_verified"} for e in disk_obj["archive_images"]]
        cmp_mem["archive_images"] = [{k: v for k, v in e.items() if k != "local_disk_verified"} for e in payload["archive_images"]]
        assert cmp_disk == cmp_mem, "cat11875_verified.json mismatch!"
        assert kp.read_text(encoding="utf-8") == ktxt, "cat11875_key.tsv mismatch!"
        assert lp.read_text(encoding="utf-8") == ltxt, "cat11875_lines.tsv mismatch!"

    m = payload["metrics"]
    print(
        f"CAT11875 REPLAY OK | cards=2/6 transcribed + 4/6 spot-verified | "
        f"lines={m['transcribed_lines']} words={m['transcribed_words']} tokens={m['transcribed_tokens']} "
        f"distinct={m['distinct_glyphs']} IC={m['index_of_coincidence']:.4f} "
        f"resolved_line_words={m['resolved_line_words']}/{m['transcribed_words']} ({m['resolved_line_word_pct']:.1f}%)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
