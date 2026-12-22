#!/usr/bin/env python3
"""Reproducible read-only-by-default structural analysis for catalogue #11843.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Pass --write to regenerate verified_cat11843.json, cat11843_tokens.tsv, and
cat11843_passages.tsv. Without --write, this script performs zero disk writes.
"""
from __future__ import annotations

import argparse
import json
import random
import re
from collections import Counter
from math import comb
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

NR4B_LINES = [
    "6T0T8286308426:09283848713176283011.39.76.87.28",
    "T2.83.026.723487150.82830612644190T4.67.36.",
    "T8.363963\u00b706283013.83.1162.48177263066.83.61.T8",
    "T6.630346628252022878776098T8.07683.48",
    "1910726768630.",
]
NR4B_RAW = "".join(NR4B_LINES)
NR4B_STREAM = re.sub(r"[:\u00b7\.]", "", NR4B_RAW)

# Parse A: '0' as a 1-digit token except in T0/10/20, plus initial '6' in chunk 0.
PARSE_A_CHUNKS = [
    ["6", "T0", "T8", "28", "63", "0", "84", "26"],
    ["0", "92", "83", "84", "87", "13", "17", "62", "83", "0", "11"],
    ["39"],
    ["76"],
    ["87"],
    ["28", "T2"],
    ["83"],
    ["0", "26"],
    ["72", "34", "87", "15", "0"],
    ["82", "83", "0", "61", "26", "44", "19", "0", "T4"],
    ["67"],
    ["36"],
    ["T8"],
    ["36", "39", "63"],
    ["0", "62", "83", "0", "13"],
    ["83"],
    ["11", "62"],
    ["48", "17", "72", "63", "0", "66"],
    ["83"],
    ["61"],
    ["T8", "T6"],
    ["63", "0", "34", "66", "28", "25", "20", "22", "87", "87", "76", "0", "98", "T8"],
    ["0", "76", "83"],
    ["48", "19", "10", "72", "67", "68", "63", "0"],
]

NR40_DIGITS = "62670445258730347858369356021"
NR40_OVERDOTS_1INDEXED = [8, 19, 21]  # 5dot, 5dot, 3dot
ANH1_DIGITS = "32369613531116351365"

SOURCE_FILES = [
    {
        "file": "djvu.txt",
        "bytes": 1615546,
        "sha256": "1f64ff63b62f48fd5778f08d987d89037473a80e2f00ea9b74520e8d909ceaf2",
        "role": "Internet Archive nuntiaturberich00kommgoog OCR text (Steinherz 1897, NbD II,1)",
    },
    {
        "file": "meister1906_djvu.txt",
        "bytes": 1110039,
        "sha256": "d743c05e2a2b6b50665a8da02ac18f241dbad30e6b3863edfcb8d72a3d06387e",
        "role": "Internet Archive diegeheimschrift00meis OCR text (Meister 1906, papal cipher keys)",
    },
    {
        "file": "metadata.json",
        "bytes": 134933,
        "sha256": "9aff2132c47271f04e8d40d81d1104e0230bb3840235771a0bdebcccd5c0ee76",
        "role": "Internet Archive item metadata for nuntiaturberich00kommgoog",
    },
    {
        "file": "page_numbers.json",
        "bytes": 125537,
        "sha256": "b18c3826549ca3595dd31f305c2b763d1f62c8b7f8b6b94d90219e39788c33aa",
        "role": "Internet Archive leaf-to-printed-page map for nuntiaturberich00kommgoog",
    },
]

PASSAGES = [
    {
        "passage_id": "NbD_II_1_Nr4b",
        "leaf": "n136",
        "printed_page": 22,
        "date": "1560-05-02",
        "correspondents": "Stanislaus Hosius to Pius IV (Vienna)",
        "language": "Latin",
        "shelfmark": "Arch. Vat. Nunziatura di Germania 64, fol. 117 (orig. autograph)",
        "raw_transcription": NR4B_RAW,
        "symbol_length": len(NR4B_STREAM),
        "punctuation_note": "colon (:), period (.), and raised dot (\\u00b7) separators; 8 occurrences of literal capital T",
        "ocr_discrepancy": "djvu.txt reads 713117 in line 1; high-res scan (n136_w2400.jpg) clearly reads 71317",
        "status": "UNSOLVED_NO_KEY",
    },
    {
        "passage_id": "NbD_II_1_Nr40",
        "leaf": "n301",
        "printed_page": 187,
        "date": "1561-01-13",
        "correspondents": "Rome (Borromeo) to Hosius",
        "language": "Latin",
        "shelfmark": "Printed in NbD II,1, no. 40, p. 187, footnote a",
        "raw_transcription": "62670445\u030725873034785\u030783\u030769356021",
        "symbol_length": len(NR40_DIGITS),
        "punctuation_note": "3 overdots at 1-indexed positions 8 (5), 19 (5), and 21 (3)",
        "ocr_discrepancy": "djvu.txt drops all 3 overdots; verified visually on n301_w2400.jpg",
        "status": "UNSOLVED_NO_KEY",
    },
    {
        "passage_id": "NbD_II_1_AnhI",
        "leaf": "n457",
        "printed_page": 343,
        "date": "1561-03-06",
        "correspondents": "Rome to Zaccaria Delfino",
        "language": "Italian",
        "shelfmark": "Printed in NbD II,1, I. Anhang Nr. I, p. 343, footnote a",
        "raw_transcription": ANH1_DIGITS,
        "symbol_length": len(ANH1_DIGITS),
        "punctuation_note": "no dots or T; uses only 6 digits {1,2,3,5,6,9}",
        "ocr_discrepancy": "matches djvu.txt on n457_w2400.jpg",
        "status": "UNSOLVED_NO_KEY",
    },
]


def ioc(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    counts = Counter(seq)
    return sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))


def fisher_exact_ge(a: int, b: int, c: int, d: int) -> float:
    """One-sided Fisher exact p-value P(X >= a)."""
    n = a + b + c + d
    return sum(
        comb(a + b, x) * comb(c + d, a + c - x) / comb(n, a + c)
        for x in range(a, min(a + b, a + c) + 1)
    )


def row_parity_chi2(pairs: list[str]) -> float:
    rows = Counter(t[0] for t in pairs)
    tot_ev = sum(1 for t in pairs if t[1] in "02468")
    p_ev = tot_ev / len(pairs)
    chi2 = 0.0
    for r, n in rows.items():
        ev = sum(1 for t in pairs if t[0] == r and t[1] in "02468")
        od = n - ev
        e_ev = n * p_ev
        e_od = n * (1.0 - p_ev)
        chi2 += (ev - e_ev) ** 2 / e_ev + (od - e_od) ** 2 / e_od
    return chi2


def compute_analysis() -> dict[str, Any]:
    chunks = re.split(r"[:\u00b7\.]", NR4B_RAW.rstrip("."))
    if len(chunks) != len(PARSE_A_CHUNKS):
        raise ValueError(f"Chunk count mismatch: {len(chunks)} != {len(PARSE_A_CHUNKS)}")
    for idx, (raw_ch, toks) in enumerate(zip(chunks, PARSE_A_CHUNKS)):
        if "".join(toks) != raw_ch:
            raise ValueError(f"Parse A reconstruction mismatch on chunk {idx}: {''.join(toks)} != {raw_ch}")

    flat_a = [t for ch in PARSE_A_CHUNKS for t in ch]
    tok2 = [t for t in flat_a if len(t) == 2]
    flat_no0 = [t for t in flat_a if t != "0"]
    tok_counts = Counter(flat_a)

    # Chunk parity vs 0 count
    odd_ch_odd0 = sum(1 for c in chunks if len(c) % 2 == 1 and c.count("0") % 2 == 1)
    even_ch_odd0 = sum(1 for c in chunks if len(c) % 2 == 0 and c.count("0") % 2 == 1)
    odd_ch_even0 = sum(1 for c in chunks if len(c) % 2 == 1 and c.count("0") % 2 == 0)
    even_ch_even0 = sum(1 for c in chunks if len(c) % 2 == 0 and c.count("0") % 2 == 0)

    # T -> even digit in raw stream
    char_counts = Counter(NR4B_STREAM)
    non_t_digits = [c for c in NR4B_STREAM if c != "T"]
    even_digits = sum(1 for c in non_t_digits if c in "02468")
    odd_digits = len(non_t_digits) - even_digits
    t_after = [NR4B_STREAM[m.start() + 1] for m in re.finditer("T", NR4B_STREAM)]
    t_after_even = sum(1 for d in t_after if d in "02468")
    t_after_odd = len(t_after) - t_after_even
    nont_after = [NR4B_STREAM[i + 1] for i in range(len(NR4B_STREAM) - 1) if NR4B_STREAM[i] != "T"]
    nont_after_even = sum(1 for d in nont_after if d in "02468")
    nont_after_odd = len(nont_after) - nont_after_even

    # [63, 83] -> 0 in Parse A (crosses printed dots in c6.c7 and c13·c14)
    c63_to_0 = sum(1 for i in range(len(flat_a) - 1) if flat_a[i] == "63" and flat_a[i + 1] == "0")
    c63_not_0 = sum(1 for i in range(len(flat_a) - 1) if flat_a[i] == "63" and flat_a[i + 1] != "0")
    c83_to_0 = sum(1 for i in range(len(flat_a) - 1) if flat_a[i] == "83" and flat_a[i + 1] == "0")
    c83_not_0 = sum(1 for i in range(len(flat_a) - 1) if flat_a[i] == "83" and flat_a[i + 1] != "0")
    other_to_0 = sum(1 for i in range(len(flat_a) - 1) if len(flat_a[i]) == 2 and flat_a[i] not in ("63", "83") and flat_a[i + 1] == "0")
    other_not_0 = sum(1 for i in range(len(flat_a) - 1) if len(flat_a[i]) == 2 and flat_a[i] not in ("63", "83") and flat_a[i + 1] != "0")
    other_all_to_0 = c83_to_0 + other_to_0
    other_all_not_0 = c83_not_0 + other_not_0

    # Strict raw even-chunk pairs
    raw_ev_pairs = [c[i:i + 2] for c in chunks if len(c) % 2 == 0 for i in range(0, len(c), 2)]
    raw_p0 = [NR4B_STREAM[i:i + 2] for i in range(0, len(NR4B_STREAM) - 1, 2)]
    raw_p1 = [NR4B_STREAM[i:i + 2] for i in range(1, len(NR4B_STREAM) - 1, 2)]

    # Monte Carlo permutation test (fixed seed=42, N=20000)
    n_mc = 20000
    rng = random.Random(42)

    obs_chi2_a = row_parity_chi2(tok2)
    r_a = [t[0] for t in tok2]
    c_a = [t[1] for t in tok2]
    ge_a = 0
    for _ in range(n_mc):
        rng.shuffle(c_a)
        if row_parity_chi2([r + c for r, c in zip(r_a, c_a)]) >= obs_chi2_a:
            ge_a += 1

    uniq_tok2 = sorted(set(tok2))
    obs_chi2_uniq = row_parity_chi2(uniq_tok2)
    r_u = [t[0] for t in uniq_tok2]
    c_u = [t[1] for t in uniq_tok2]
    ge_u = 0
    for _ in range(n_mc):
        rng.shuffle(c_u)
        if row_parity_chi2([r + c for r, c in zip(r_u, c_u)]) >= obs_chi2_uniq:
            ge_u += 1

    obs_chi2_raw = row_parity_chi2(raw_ev_pairs)
    r_r = [t[0] for t in raw_ev_pairs]
    c_r = [t[1] for t in raw_ev_pairs]
    ge_r = 0
    for _ in range(n_mc):
        rng.shuffle(c_r)
        if row_parity_chi2([r + c for r, c in zip(r_r, c_r)]) >= obs_chi2_raw:
            ge_r += 1

    # Row breakdown table for Parse A 2-digit tokens
    row_stats = []
    for r in "12346789T":
        ts = [t for t in tok2 if t[0] == r]
        ev = sum(1 for t in ts if t[1] in "02468")
        od = len(ts) - ev
        row_stats.append({
            "row": r,
            "count": len(ts),
            "even_col_count": ev,
            "odd_col_count": od,
            "unique_tokens": sorted(set(ts)),
        })

    # Anhang I digit-subset bound
    anh1_unique_digits = sorted(set(ANH1_DIGITS))
    anh1_subset_bound = comb(10, len(anh1_unique_digits)) * ((len(anh1_unique_digits) / 10.0) ** len(ANH1_DIGITS))

    # Build token rows (strictly > 0 occurrences)
    token_rows = []
    for tok, cnt in sorted(tok_counts.items(), key=lambda kv: (-kv[1], kv[0])):
        is_2d = len(tok) == 2
        row_grp = tok[0] if is_2d else "1-digit"
        col_par = ("even" if tok[1] in "02468" else "odd") if is_2d else ("even" if tok == "0" or tok == "6" else "odd")
        followed_by_0 = sum(1 for i in range(len(flat_a) - 1) if flat_a[i] == tok and flat_a[i + 1] == "0")
        isolated_hits = sum(1 for ch in chunks if ch == tok)
        token_rows.append({
            "token": tok,
            "count": cnt,
            "token_length": len(tok),
            "row_group": row_grp,
            "col_parity": col_par,
            "followed_by_0": followed_by_0,
            "isolated_between_dots": isolated_hits,
        })

    stats = {
        "nr4b_total_chars_with_punct": len(NR4B_RAW),
        "nr4b_symbol_count": len(NR4B_STREAM),
        "nr4b_chunk_count": len(chunks),
        "nr4b_even_chunk_count": sum(1 for c in chunks if len(c) % 2 == 0),
        "nr4b_odd_chunk_count": sum(1 for c in chunks if len(c) % 2 == 1),
        "nr4b_digit_even_count": even_digits,
        "nr4b_digit_odd_count": odd_digits,
        "nr4b_digit_even_pct": round(100.0 * even_digits / len(non_t_digits), 1),
        "nr4b_char_counts": dict(sorted(char_counts.items())),
        "nr4b_1char_ioc": round(ioc(list(NR4B_STREAM)), 4),
        "nr4b_pairs_off0_ioc": round(ioc(raw_p0), 4),
        "nr4b_pairs_off1_ioc": round(ioc(raw_p1), 4),
        "nr4b_pairs_off0_unique": len(set(raw_p0)),
        "parse_a_token_count": len(flat_a),
        "parse_a_2digit_count": len(tok2),
        "parse_a_unique_tokens": len(tok_counts),
        "parse_a_unique_2digit": len(uniq_tok2),
        "parse_a_ioc": round(ioc(flat_a), 4),
        "parse_a_no0_count": len(flat_no0),
        "parse_a_no0_ioc": round(ioc(flat_no0), 4),
        "chunk_parity_vs_0": {
            "odd_len_odd_0": odd_ch_odd0,
            "even_len_odd_0": even_ch_odd0,
            "odd_len_even_0": odd_ch_even0,
            "even_len_even_0": even_ch_even0,
            "fisher_p_one_sided": round(fisher_exact_ge(odd_ch_odd0, even_ch_odd0, odd_ch_even0, even_ch_even0), 6),
        },
        "t_followed_by_even": {
            "t_even": t_after_even,
            "t_odd": t_after_odd,
            "non_t_even": nont_after_even,
            "non_t_odd": nont_after_odd,
            "fisher_p_one_sided": round(fisher_exact_ge(t_after_even, t_after_odd, nont_after_even, nont_after_odd), 5),
        },
        "tokens_63_83_before_0": {
            "c63_to_0": c63_to_0,
            "c63_not_0": c63_not_0,
            "c83_to_0": c83_to_0,
            "c83_not_0": c83_not_0,
            "other_2d_to_0": other_to_0,
            "other_2d_not_0": other_not_0,
            "fisher_p_63_83_vs_other": round(fisher_exact_ge(c63_to_0 + c83_to_0, c63_not_0 + c83_not_0, other_to_0, other_not_0), 6),
            "fisher_p_63_vs_rest": round(fisher_exact_ge(c63_to_0, c63_not_0, other_all_to_0, other_all_not_0), 6),
        },
        "row_parity_mc": {
            "seed": 42,
            "trials": n_mc,
            "parse_a_all_chi2": round(obs_chi2_a, 2),
            "parse_a_all_mc_exceed": ge_a,
            "parse_a_all_mc_p": round(ge_a / n_mc, 5),
            "parse_a_unique_chi2": round(obs_chi2_uniq, 2),
            "parse_a_unique_mc_exceed": ge_u,
            "parse_a_unique_mc_p": round(ge_u / n_mc, 5),
            "raw_even_chunks_chi2": round(obs_chi2_raw, 2),
            "raw_even_chunks_mc_exceed": ge_r,
            "raw_even_chunks_mc_p": round(ge_r / n_mc, 5),
        },
        "row_stats": row_stats,
        "anh1_unique_digits": anh1_unique_digits,
        "anh1_subset_union_bound_p": round(anh1_subset_bound, 5),
        "nr40_overdots_1indexed": NR40_OVERDOTS_1INDEXED,
    }

    return {
        "catalogue_id": 11843,
        "verdict": "TRAFFIC_CARD_ONLY",
        "plaintext_status": "UNSOLVED",
        "title": "Stanislaus Hosius to Pius IV, cipher passage that two cipher offices could not read, Vienna, 2 May 1560",
        "shelfmark": "Vatican Archives, Nunziatura di Germania 64, fol. 117; printed in Nuntiaturberichte aus Deutschland II,1 (ed. Samuel Steinherz, Vienna 1897), no. 4b, p. 22",
        "archive_url": "https://archive.org/details/nuntiaturberich00kommgoog/page/n136",
        "meister_1906_url": "https://archive.org/details/diegeheimschrift00meis",
        "meister_1906_notes": {
            "hosius_hits": 0,
            "steinherz_hits": 1,
            "delfino_hits": 4,
            "cardinale_varmiense_hits": 1,
            "section_iv_shelfmark": "Vat. Arch. Arm. 44, tom. 7 (1560-1570)",
            "comparable_keys": [
                "Nr. 16 (p. 244-245): Con mons. vescovo Delfino [vor 1564] (1-digit vowels + 2-digit consonants, Nulla 6/8)",
                "Nr. 19 (p. 247): Visconti (Nulla 6, 'Avvertire di mettere i punti dove vanno')",
                "Nr. 20 (p. 247-248): Vescovo di Viterbo, May 1560 - Autumn 1561 (mixed 1-digit + 2-digit pairs)",
                "Section V Nr. 8 (p. 259): Crivelli 1561; Section IV Nr. 4 (p. 231): Simonetta 1561; Section IV Nr. 5 (p. 232): Ceneda (mixed digit papal ciphers)",
            ],
        },
        "source_files": SOURCE_FILES,
        "passages": PASSAGES,
        "parse_a_chunks": PARSE_A_CHUNKS,
        "parse_a_tokens": token_rows,
        "stats": stats,
    }


def write_outputs(data: dict[str, Any]) -> None:
    (HERE / "verified_cat11843.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # cat11843_tokens.tsv (no meta/zero-occurrence rows)
    tok_lines = ["token\tcount\ttoken_length\trow_group\tcol_parity\tfollowed_by_0\tisolated_between_dots"]
    for row in data["parse_a_tokens"]:
        assert row["count"] > 0
        tok_lines.append(
            f"{row['token']}\t{row['count']}\t{row['token_length']}\t{row['row_group']}\t"
            f"{row['col_parity']}\t{row['followed_by_0']}\t{row['isolated_between_dots']}"
        )
    (HERE / "cat11843_tokens.tsv").write_text("\n".join(tok_lines) + "\n", encoding="utf-8")

    # cat11843_passages.tsv
    pas_lines = ["passage_id\tleaf\tprinted_page\tdate\tlanguage\tsymbol_length\tocr_discrepancy\tstatus\traw_transcription"]
    for p in data["passages"]:
        pas_lines.append(
            f"{p['passage_id']}\t{p['leaf']}\t{p['printed_page']}\t{p['date']}\t{p['language']}\t"
            f"{p['symbol_length']}\t{p['ocr_discrepancy']}\t{p['status']}\t{p['raw_transcription']}"
        )
    (HERE / "cat11843_passages.tsv").write_text("\n".join(pas_lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay structural analysis for cat #11843.")
    parser.add_argument("--write", action="store_true", help="Write verified JSON and TSV files.")
    args = parser.parse_args()

    data = compute_analysis()
    if args.write:
        write_outputs(data)
    st = data["stats"]
    print(f"cat11843_verdict={data['verdict']} plaintext={data['plaintext_status']}")
    print(f"nr4b_symbols={st['nr4b_symbol_count']} chunks={st['nr4b_chunk_count']} (even={st['nr4b_even_chunk_count']}, odd={st['nr4b_odd_chunk_count']})")
    print(f"parse_a_tokens={st['parse_a_token_count']} unique={st['parse_a_unique_tokens']} ioc={st['parse_a_ioc']} no0_ioc={st['parse_a_no0_ioc']}")
    print(f"chunk_0_parity_p={st['chunk_parity_vs_0']['fisher_p_one_sided']} t_even_p={st['t_followed_by_even']['fisher_p_one_sided']}")
    print(f"c63_83_to_0_p={st['tokens_63_83_before_0']['fisher_p_63_83_vs_other']} c63_to_0_p={st['tokens_63_83_before_0']['fisher_p_63_vs_rest']}")
    rm = st["row_parity_mc"]
    print(f"mc_row_parity: parse_a_chi2={rm['parse_a_all_chi2']} (p={rm['parse_a_all_mc_p']}), uniq_chi2={rm['parse_a_unique_chi2']} (p={rm['parse_a_unique_mc_p']}), raw_ev_chi2={rm['raw_even_chunks_chi2']} (p={rm['raw_even_chunks_mc_p']})")
    print(f"anh1_subset_p={st['anh1_subset_union_bound_p']} nr40_overdots={st['nr40_overdots_1indexed']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
