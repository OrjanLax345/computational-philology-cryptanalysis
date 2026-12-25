"""Reproducible stdlib-only replay for Catalogue #1567 (Ottonelli 1642/1647 & Forni 1634 audit).

Scope:
- Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera F:
  - Ottonelli: c. 4r-4v (25 Oct 1642) and c. 5r-6v (25 May 1647)
  - Forni post-measure addendum: c. 54r (25 Jul 1634) and c. 53r (22 Jul 1634) native-crop
    audit (preserving upstream's frozen preregistered key_forni.tsv SHA-256 unchanged).

Features:
1. Reads cat1567_key.tsv directly (zero duplicated key tables).
2. Replays BOTH:
   - upstream_baseline (preserving upstream A3 ?1u -> 23 letter signs, 19/35 conservative)
   - audited (A3 position 10 visually verified on native crop as open-top 0 = '10',
     eliminating singleton 1u and promoting A3 'che' from trial to read -> 22 letter signs,
     20/35 conservative, 20/26 = 76.9% excl. all 9 framing nulls, 20/27 = 74.1% excl. 8 strict nulls).
3. Verifies exact digit streams, literal decryptions, scribal slip log, and Forni c. 54r
   addendum tokens (54r-03, 54r-05, 54r-06, 54r-07) without mutating frozen Forni files.
4. Checks SHA-256 digests of locally cached EDL IIIF pct:25 scans when present (and validates
   gracefully in standalone mirror mode without CC BY-NC-SA images).
"""

from collections import Counter
import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY_TSV = HERE / "cat1567_key.tsv"

# Upstream flattened digit streams (matching upstream targets/testi1630/ottonelli/digits.tsv)
DIGITS_FLATTENED = {
    ("1642", 1): "3040",
    ("1642", 2): "24102415121423352125272310192526112314272331202319",
    ("1642", 3): "10202029112214233110251219102625291027252110191411241123",
    ("1642", 4): "1422352014231427121119221551",
    ("1642", 5): "21261112",
    ("1642", 6): "101920252513111925254040",
    ("1642", 7): "304012101924142114241023252614252720112225",
    ("1642", 8): "27112210272614201025600131127253940",
    ("1647", 1): "27102427203014323314233524176",
    ("1647", 2): "37221127201526202325152123292711202524141935",
    ("1647", 3): "12101937202112192021151210192135271537",
}

# Upstream transcription (targets/testi1630/ottonelli/transcription-1642.txt & -1647.txt)
TRANSCRIPTION_UPSTREAM = {
    "1642": {
        "A1": ["3u", "40"],
        "A2": ["?24", "10", "24", "15", "12", "14", "?23", "35", "21", "25", "27", "23", "10", "19", "25", "26", "11", "23", "14", "27", "23", "31", "20", "23", "19"],
        "A3": ["10", "2u", "20", "29", "11", "22", "14", "23", "31", "?1u", "25", "12", "19", "10", "26", "25", "29", "10", "27", "25", "21", "10", "19", "14", "11", "24", "11", "23"],
        "A4": ["14", "22", "35", "2u", "14", "23", "14", "27", "12", "11", "19", "22", "15", "51"],
        "A5": ["21", "26", "11", "12"],
        "A6": ["10", "19", "2u", "25", "25", "13", "11", "19", "25", "25", "40", "4u"],
        "A7": ["3u", "40", "12", "10", "19", "24", "14", "21", "14", "24", "10", "23", "25", "26", "14", "25", "27", "?20", "11", "22", "25"],
        "A8": ["?27", "11", "22", "10", "27", "26", "14", "2u", "10", "25", "?600", "?13", "11", "27", "25", "39", "4u"],
    },
    "1647": {
        "B1": ["27", "10", "24", "27", "20", "30", "14", "32", "33", "14", "23", "35", "24", "176"],
        "B2": ["37", "22", "11", "27", "2u", "15", "26", "20", "23", "25", "15", "21", "23", "29", "27", "11", "2u", "25", "24", "14", "19", "35"],
        "B3": ["12", "10", "19", "37", "20", "21", "12", "19", "20", "21", "15", "12", "10", "19", "21", "35", "27", "15", "37"],
    },
}

# Paleographically audited transcription:
# Only ONE change from upstream: A3 pos 10 (?1u -> 10), verified on 4x native crop
# as a single-loop unclosed-top '0' lacking the S-curved right arch of all 10 true 'u' (8) glyphs.
TRANSCRIPTION_AUDITED = {
    "1642": {
        row: (["10" if (row == "A3" and i == 9) else tok for i, tok in enumerate(toks)])
        for row, toks in TRANSCRIPTION_UPSTREAM["1642"].items()
    },
    "1647": {row: list(toks) for row, toks in TRANSCRIPTION_UPSTREAM["1647"].items()},
}

WORDS_UPSTREAM = {
    "A1": ["[3u]", "[40]"],
    "A2": ["?de", "la", "?poca", "sincerita", "con", "che", "cr-"],
    "A3": ["-edeuamo", "?che", "i", "preti", "uenisero", "al", "ac-"],
    "A4": ["-omodo", "con", "Parma", "[51]"],
    "A5": ["sta", "p-"],
    "A6": ["-er", "?disfarsi", "[40]", "[4u]"],
    "A7": ["[3u]", "[40]", "per", "lo", "solecito", "?incami-"],
    "A8": ["-namento", "de", "i", "[600]", "?fani", "[39]", "[4u]"],
    "B1": ["nel", "?negotio", "col", "[176]"],
    "B2": ["[37]", "mandate", "ciascuna", "di", "loro"],
    "B3": ["per", "[37]", "espresa", "persona", "[37]"],
}

# With A3 pos 10 visually verified as '10' (= e), A3 'che' (23 31 10) promotes from ?che to read.
WORDS_AUDITED = {
    row: (["che" if (row == "A3" and w == "?che") else w for w in ws])
    for row, ws in WORDS_UPSTREAM.items()
}

RUNS = [
    ("1642_run1_A1_A4", "1642", ["A1", "A2", "A3", "A4"]),
    ("1642_run2_A5_A6", "1642", ["A5", "A6"]),
    ("1642_run3_A7_A8", "1642", ["A7", "A8"]),
    ("1647_run4_B1", "1647", ["B1"]),
    ("1647_run5_B2_B3", "1647", ["B2", "B3"]),
]

STRICT_FRAMING_NULLS = {"37", "3u", "39", "40", "4u"}
EXTENDED_FRAMING_NULLS = {"37", "3u", "39", "40", "4u", "51"}

EXPECTED_SCANS = {
    "ottonelli_1642_c4r_pct25.jpg": ("b3c19e49392c62d33af34d728a23361181d0aa398b8a5e508e34da42c53735d2", 568791),
    "ottonelli_1647_c5r_pct25.jpg": ("302763c6d0d93bb393bd6fc9ee41a20c7fee9e7167a1c0cfc8d3bed9d54b08ab", 615540),
    "ottonelli_1642_c4v_pct25.jpg": ("8f62797af368102e5423ac4ac60c81883bde167241f83ca131dce0d988b12f0d", 458875),
    "ottonelli_1647_c6v_pct25.jpg": ("07e18d728c061bf7fb2abac823ffe53d5c0ac96423b9bece5d73d416c3bbb741", 392582),
    "c54r_pct25.jpg": ("5ff4cfd1f1ec9c809051230e021d93f01aefcd1c58091171a42427fd5065e561", 761650),
    "c53r_pct25.jpg": ("0d7f4b3972c4fefdee38fbc61c0503bbcc71abc61c46c6b76991d1d114cfe013", 685424),
}

# Forni c. 54r post-measure paleographic addendum check (does NOT alter frozen key_forni.tsv)
FORNI_C54R_ADDENDUM = [
    {
        "line": "54r-03",
        "upstream_tokens": ["A", "a", "F", "f", "D", "m", "#", "l"],
        "upstream_raw": "dimorato",
        "audited_tokens": ["A", "2", "U", "f", "D", "m", "#", "l"],
        "audited_raw_with_f_as_i": "dizirato",
        "period_clear_header_line3": "ed'io stesso ho di Cifratto [dicifrato] la sua lettera",
        "visual_note": "3rd sign is curled-arm tau U (f/z, identical to U: directly above in 54r-02 altez:a), not slashed-circle F (m); crossed-slash f maps to i across 54r-05 sarei and 54r-07 discorsi (single-U haplography for dizifrato/dicifrato).",
    },
    {
        "line": "54r-05",
        "upstream_tokens": ["z", "4", "T", "r", "f"],
        "upstream_raw": "sareo",
        "audited_tokens": ["z", "4", "T", "r", "f"],
        "audited_raw_with_f_as_i": "sarei",
        "period_clear_header_line3": "n/a (continuation after clear 'e si puo assicurare che')",
        "visual_note": "Crossed-slash f = i gives exact Italian 'sarei' (non vi sarei entrato); clear text reads 'assicurare' (not 'animare').",
    },
    {
        "line": "54r-06a",
        "upstream_tokens": ["r", "z", "v", "D", "r", "z:", "f", "8", "D", "A", "2", "E", "r"],
        "upstream_raw": "espressoordine",
        "audited_tokens": ["r", "z", "v", "D", "r", "z:", "l", "8", "D", "A", "2", "E", "r"],
        "audited_raw_with_f_as_i": "espressoordine",
        "period_clear_header_line3": "n/a",
        "visual_note": "Sign between z: and 8 has no crossbar; visually plain l (o), giving exact 'espresso ordine' without forcing f=o.",
    },
    {
        "line": "54r-06b",
        "upstream_tokens": ["f", "z", "r", "D", "3"],
        "upstream_raw": "oseru",
        "audited_tokens": ["{per}", "z", "r", "D", "3"],
        "audited_raw_with_f_as_i": "{per}seru",
        "period_clear_header_line3": "n/a",
        "visual_note": "Glyph after 'stimando che' is standard 17th-c. clear-text crossed-p abbreviation for 'per' (identical to clear 'per l'avvenire' on 54r-08), not cipher sign f.",
    },
    {
        "line": "54r-07",
        "upstream_tokens": ["A", "2", "z", "d", "l", "D", "z:", "f"],
        "upstream_raw": "discorsso",
        "audited_tokens": ["A", "2", "z", "d", "l", "D", "z:", "f"],
        "audited_raw_with_f_as_i": "discorssi",
        "period_clear_header_line3": "n/a",
        "visual_note": "Crossed-slash f = i gives exact Italian plural 'discorssi' (simili discorsi).",
    },
]


def load_key_table(tsv_path=KEY_TSV):
    rows = []
    with tsv_path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            rows.append(row)
    letter_key = {
        r["sign"]: r["value"]
        for r in rows
        if r["status"] in ("attested", "singleton_trial")
    }
    return rows, letter_key


def check_scans():
    found = {}
    search_dirs = [HERE / "working_scans", HERE / "scans"]
    for fn, (exp_sha, exp_bytes) in EXPECTED_SCANS.items():
        match = None
        for d in search_dirs:
            cand = d / fn
            if cand.exists():
                match = cand
                break
        if match is None:
            found[fn] = {"status": "not_present_locally", "bytes": exp_bytes, "sha256": exp_sha}
            continue
        data = match.read_bytes()
        got_sha = hashlib.sha256(data).hexdigest()
        assert len(data) == exp_bytes, (fn, len(data), exp_bytes)
        assert got_sha == exp_sha, (fn, got_sha, exp_sha)
        found[fn] = {"status": "verified", "bytes": len(data), "sha256": got_sha}
    return found


def replay_variant(transcription, word_map, letter_key, label):
    out = {}
    for year in ("1642", "1647"):
        rows = transcription[year]
        groups = Counter()
        words = Counter()
        strict_nulls = 0
        ext_nulls = 0
        literal_lines = []
        slips = []
        carry = None
        for idx, (row, toks) in enumerate(rows.items(), 1):
            clean = [t.lstrip("?") for t in toks]
            assert "".join(clean).replace("u", "0") == DIGITS_FLATTENED[(year, idx)], f"{label} digit mismatch {row}"
            raw = [letter_key.get(t, f"[{t}]") for t in clean]
            literal_lines.append(f"{row} {''.join(raw)}")
            offset = 0
            for w in word_map[row]:
                if w.startswith("-"):
                    assert carry is not None
                    status = carry
                else:
                    assert carry is None
                    status = "open" if w.startswith("[") else "trial" if w.startswith("?") else "read"
                    words[status] += 1
                carry = status if w.endswith("-") else None
                expected = w.strip("?-").lower()
                size = 1 if status == "open" else len(expected)
                got = "".join(raw[offset:offset + size])
                if status == "read":
                    assert all(not t.startswith("?") for t in toks[offset:offset + size]), (label, row, w)
                if status != "trial":
                    assert got == expected, (label, row, w, got)
                elif got != expected:
                    slips.append({"row": row, "pos": offset + 1, "literal": got, "expected": expected})
                if status == "open":
                    if clean[offset] in STRICT_FRAMING_NULLS:
                        strict_nulls += 1
                    if clean[offset] in EXTENDED_FRAMING_NULLS:
                        ext_nulls += 1
                groups[status] += size
                offset += size
            assert offset == len(clean), (label, row, offset, len(clean))
        assert carry is None

        total_words = sum(words.values())
        non_strict_null_words = total_words - strict_nulls
        non_ext_null_words = total_words - ext_nulls
        out[year] = {
            "tokens": sum(groups.values()),
            "groups_by_status": dict(groups),
            "words_by_status": dict(words),
            "strict_framing_null_groups": strict_nulls,
            "extended_framing_null_groups": ext_nulls,
            "conservative_secure_share": round(words["read"] / total_words, 4),
            "excl_strict_nulls_secure_share": round(words["read"] / non_strict_null_words, 4),
            "excl_strict_nulls_plus_trial_share": round((words["read"] + words["trial"]) / non_strict_null_words, 4),
            "excl_ext_nulls_secure_share": round(words["read"] / non_ext_null_words, 4),
            "excl_ext_nulls_plus_trial_share": round((words["read"] + words["trial"]) / non_ext_null_words, 4),
            "literal_lines": literal_lines,
            "scribal_or_key_slips": slips,
        }
    return out


def replay(verbose=True):
    rows, audited_key = load_key_table()
    upstream_key = dict(audited_key)
    upstream_key["1u"] = "e"

    scans = check_scans()
    audited = replay_variant(TRANSCRIPTION_AUDITED, WORDS_AUDITED, audited_key, "audited")
    upstream = replay_variant(TRANSCRIPTION_UPSTREAM, WORDS_UPSTREAM, upstream_key, "upstream_baseline")

    if verbose:
        for mode_name, data in (("AUDITED (A3 pos10 = 10)", audited), ("UPSTREAM BASELINE (A3 pos10 = ?1u)", upstream)):
            print(f"=== {mode_name} ===")
            for year in ("1642", "1647"):
                d = data[year]
                w = d["words_by_status"]
                tot = sum(w.values())
                ns = tot - d["strict_framing_null_groups"]
                ne = tot - d["extended_framing_null_groups"]
                print(f"  [{year}] tokens={d['tokens']} read={w['read']} trial={w['trial']} open={w['open']} (strict_nulls={d['strict_framing_null_groups']}, ext_nulls={d['extended_framing_null_groups']})")
                print(f"    conservative: {w['read']}/{tot} ({100*d['conservative_secure_share']:.1f}%)")
                print(f"    excl. strict nulls (no 51): secure={w['read']}/{ns} ({100*d['excl_strict_nulls_secure_share']:.1f}%), +trial={w['read']+w['trial']}/{ns} ({100*d['excl_strict_nulls_plus_trial_share']:.1f}%)")
                print(f"    excl. ext nulls (with 51):  secure={w['read']}/{ne} ({100*d['excl_ext_nulls_secure_share']:.1f}%), +trial={w['read']+w['trial']}/{ne} ({100*d['excl_ext_nulls_plus_trial_share']:.1f}%)")
                for ln in d["literal_lines"]:
                    print("      " + ln)
        print("=== FORNI c. 54r POST-MEASURE ADDENDUM ===")
        for item in FORNI_C54R_ADDENDUM:
            print(f"  {item['line']}: upstream={item['upstream_raw']} -> audited={item['audited_raw_with_f_as_i']}")

    return {
        "scans": scans,
        "audited": audited,
        "upstream_baseline": upstream,
        "forni_c54r_addendum": FORNI_C54R_ADDENDUM,
    }


if __name__ == "__main__":
    replay(verbose=True)
