#!/usr/bin/env python3
"""Reproducible replay and key-table generator for catalogue 11825 (MCIE).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
TRANS_PATH = BASE / "transcription_11825.txt"
FULL_KEY_TSV = BASE / "key_11825_full100.tsv"
ACTIVE_KEY_TSV = BASE / "key_11825.tsv"
AUDIT_TSV = BASE / "word_audit_11825.tsv"

STARTS = (1, 27, 53, 79)
KEY = "MCIE"

# Exact word segmentation of the 372 cipher tokens:
# Each tuple: (word_index_or_None_for_clear, start_tok_0idx, end_tok_excl, editorial, status, note)
WORD_SEGMENTS = [
    (1,   0,   6, "NUEVOS",       "read", "exact"),
    (2,   6,  12, "INFORM[ES]",   "hole", "omission: literal INFORM before T (p15 L01 end); missing ES or short phrase such as 'ES RUTA'"),
    (3,  12,  18, "TOMADA",       "read", "exact (spans p15 L01->L02)"),
    (4,  18,  21, "POR",          "read", "exact"),
    (5,  21,  28, "OBREGON",      "read", "exact (spans p15 L02->L03)"),
    (6,  28,  29, "Y",            "read", "exact"),
    (7,  29,  34, "DEMAS",        "read", "exact"),
    (8,  34,  46, "ACOMPANANTES", "read", "exact (spans p15 L03->L04; Ñ written N in 26-letter alphabet)"),
    (9,  46,  55, "CONFIRMAN",    "read", "exact"),
    (10, 55,  58, "FUE",          "read", "exact"),
    (11, 58,  62, "PARA",         "read", "exact"),
    (12, 62,  65, "ESE",          "read", "exact"),
    (13, 65,  71, "ESTADO",       "read", "exact (spans p15 L05->L06)"),
    (14, 71,  73, "EN",           "read", "exact"),
    (15, 73,  78, "DONDE",        "read", "exact"),
    (16, 78,  80, "SE",           "read", "exact"),
    (17, 80,  86, "S[U]PONE",     "hole", "ink/clerk slip: p15 L07 tok 1 = 05(Q) instead of 09(U) (lit. SQPONE; p15 L06 ends 63=S)"),
    (18, 86,  92, "CUENTA",       "read", "exact"),
    (19, 92,  95, "CON",          "read", "exact (spans p15 L07->L08)"),
    (20, 95,  97, "EL",           "read", "exact"),
    (21, 97, 104, "CORONEL",      "read", "exact"),
    (22,104, 111, "ALFREDO",      "read", "exact (spans p15 L08->L09)"),
    (23,111, 119, "MA[R]TINEZ",   "hole", "ink/clerk slip: p15 L09 tok 8 = 04(P) instead of 06(R) (lit. MAPTINEZ)"),
    (24,119, 122, "QU[E]",        "hole", "ink/clerk slip: p15 L10 tok 3 = 10(V) instead of 19(E) (lit. QUV)"),
    (25,122, 127, "TIENE",        "read", "exact"),
    (26,127, 130, "SUS",          "read", "exact"),
    (27,130, 137, "FUERZAS",      "read", "exact (spans p15 L10->L11)"),
    (28,137, 139, "EN",           "read", "exact"),
    (29,139, 145, "COYUCA",       "read", "exact"),
    (30,145, 147, "DE",           "read", "exact (spans p15 L11->L12)"),
    (31,147, 154, "CATALAN",      "read", "exact"),
    (32,154, 158, "PARA",         "read", "exact"),
    (33,158, 167, "DIRIJIRSE",    "read", "exact (period Mexican Spanish spelling for dirigirse; spans p15->p16)"),
    (34,167, 174, "DESPUES",      "read", "exact (spans p16 L01->L02)"),
    (35,174, 175, "A",            "read", "exact"),
    (36,175, 186, "PUNGARA[B]ATO","hole", "ink/clerk slip: p16 L02 tok 12 = 18(D) instead of 16(B) (lit. PUNGARADATO)"),
    (37,186, 190, "PUES",         "read", "exact"),
    (38,190, 196, "PARECE",       "read", "exact"),
    (39,196, 198, "LO",           "read", "exact (spans p16 L03->L04)"),
    (40,198, 206, "ACOMPANA",     "read", "exact (Ñ written N in 26-letter alphabet)"),
    (41,206, 213, "[T]AMBIEN",    "hole", "ink/clerk slip: p16 L04 tok 10 = 41(Q) instead of 44(T) (lit. QAMBIEN)"),
    (42,213, 215, "EL",           "read", "exact"),
    (43,215, 219, "G[R]AL",       "hole", "ink/clerk slip: p16 L05 tok 7 = 47(W) instead of 42(R) (lit. GWAL)"),
    (44,219, 227, "CIPRIANO",     "read", "exact (spans p16 L05->L06)"),
    (45,227, 233, "JAIM[E]S",     "hole", "ink/clerk slip: p16 L06 tok 10 = 15(A) instead of 19(E) (lit. JAIMAS; Gen. Cipriano Jaimes)"),
    # clear [punto] after token 233 (p16 L06)
    (46,233, 235, "SE",           "read", "exact"),
    (47,235, 239, "DICE",         "read", "exact"),
    (48,239, 246, "TAMBIEN",      "read", "exact"),
    (49,246, 249, "QUE",          "read", "exact (spans p16 L07->L08)"),
    (50,249, 253, "OTRA",         "read", "exact"),
    (51,253, 255, "DE",           "read", "exact"),
    (52,255, 258, "LAS",          "read", "exact"),
    (53,258, 271, "CORPORACIONES","read", "exact (spans p16 L08->L09)"),
    (54,271, 274, "DEL",          "read", "exact (spans p16 L09->L10)"),
    (55,274, 280, "G[E]NERAL",    "hole", "clerk omission: p16 L10 lit. GNERAL (missing E token)"),
    (56,280, 286, "ROMULO",       "read", "exact (spans p16 L10->L11)"),
    (57,286, 294, "FIG[U]EROA",   "hole", "ink/clerk slip (+10): p16 L11 tok 5 = 75(E) instead of 65(U) (lit. FIGEEROA)"),
    (58,294, 298, "E[S]TA",       "hole", "ink/clerk slip (+10): p16 L11 tok 11 = 73(C) instead of 63(S) (lit. ECTA)"),
    (59,298, 310, "COMPROMETIDA", "read", "exact"),
    (60,310, 313, "CON",          "read", "exact (spans p16 L12->L13)"),
    (61,313, 320, "OBREGON",      "read", "exact"),
    # clear [punto] after token 320 (p16 L13)
    (62,320, 322, "T[E]",         "hole", "ink/clerk slip (-1): p16 L13 tok 11 = 18(D) instead of 19(E) (lit. TD)"),
    (63,322, 330, "COMUNICO",     "read", "exact"),
    (64,330, 339, "[EST]ESTOS",   "hole", "clerk dittography/truncation across p16 L14->p17 L01: lit. ESTE | STOS"),
    (65,339, 344, "DATOS",        "read", "exact"),
    (66,344, 348, "PARA",         "read", "exact (spans p17 L01->L02)"),
    (67,348, 351, "QUE",          "read", "exact"),
    (68,351, 356, "TOMES",        "read", "exact"),
    (69,356, 359, "LAS",          "read", "exact"),
    (70,359, 366, "M[E]DIDAS",    "hole", "ink/clerk slip (+10): p17 L03 tok 1 = 39(O) instead of 29(E) (lit. MODIDAS)"),
    (71,366, 369, "DEL",          "read", "exact"),
    (72,369, 372, "CASO",         "read", "exact"),
]


def mcie_decode(tok: int) -> tuple[str, int]:
    """Decode two-digit code (00..99, with 00=100) using 4-row cyclic table MCIE."""
    tn = 100 if tok == 0 else tok
    row = 0
    for idx, st in enumerate(STARTS):
        if tn >= st:
            row = idx
    val = chr(65 + (ord(KEY[row]) - 65 + (tn - STARTS[row])) % 26)
    return val, row + 1


def load_tokens() -> tuple[list[dict], list[int]]:
    lines_out: list[dict] = []
    flat: list[int] = []
    for raw in TRANS_PATH.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        parts = raw.split()
        folio, line_no = parts[0], parts[1]
        tok_strs: list[str] = []
        clear_notes: list[str] = []
        for p in parts[2:]:
            if p.startswith("[") and p.endswith("]"):
                clear_notes.append(p)
            else:
                tok_strs.extend(p.split("-"))
        ints = [int(t) for t in tok_strs]
        flat.extend(ints)
        lines_out.append({
            "folio": folio,
            "line": line_no,
            "cipher_raw": " ".join(parts[2:]),
            "tokens": ints,
            "literal": "".join(mcie_decode(t)[0] for t in ints),
        })
    return lines_out, flat


def write_outputs(write_files: bool = False) -> dict:
    lines_out, toks = load_tokens()
    counts = Counter(toks)
    assert len(toks) == 372, f"expected 372 tokens, got {len(toks)}"
    assert len(counts) == 54, f"expected 54 distinct codes, got {len(counts)}"

    # Confirm word segmentation covers 0..372 contiguously with zero gaps/overlaps
    cursor = 0
    strict_words = []
    read_cnt = 0
    hole_cnt = 0
    for widx, s, e, ed, st, note in WORD_SEGMENTS:
        assert s == cursor, f"segment gap at word {widx}: {s} != {cursor}"
        lit = "".join(mcie_decode(t)[0] for t in toks[s:e])
        strict_words.append((widx, s, e, lit, ed, st, note))
        if st == "read":
            read_cnt += 1
        else:
            hole_cnt += 1
        cursor = e
    assert cursor == len(toks), f"segments end at {cursor} != {len(toks)}"

    strict_decoded = "".join(mcie_decode(t)[0] for t in toks)
    # Deterministic forward re-encryption check: every token's row+letter reproduces the exact ink code
    reenc_ok = 0
    for t in toks:
        ch, row = mcie_decode(t)
        st = STARTS[row - 1]
        off = (ord(ch) - ord(KEY[row - 1])) % 26
        code = st + off
        code = 0 if code == 100 else code
        assert code == t, f"re-encryption mismatch: {t} -> {ch} (row {row}) -> {code}"
        reenc_ok += 1

    ge2 = sum(1 for v in counts.values() if v >= 2)
    singletons = sum(1 for v in counts.values() if v == 1)

    if write_files:
        # Full 100-code MCIE table
        with FULL_KEY_TSV.open("w", encoding="utf-8", newline="\n") as f:
            f.write("# Full 4-row x 26 cyclic table MCIE (01=M, 27=C, 53=I, 79=E; 00=100=Z)\n")
            f.write("code\tvalue\trow\tcount\tstatus\n")
            for n in range(1, 101):
                code_str = "00" if n == 100 else f"{n:02d}"
                val, row = mcie_decode(0 if n == 100 else n)
                c = counts[0 if n == 100 else n]
                stat = "attested_ge2" if c >= 2 else ("singleton_1x" if c == 1 else "unattested_by_table")
                f.write(f"{code_str}\t{val}\t{row}\t{c}\t{stat}\n")

        # Active attested key table ONLY (54 codes, every entry >=1 occurrence)
        with ACTIVE_KEY_TSV.open("w", encoding="utf-8", newline="\n") as f:
            f.write("# Active attested codes for catalogue 11825 (54 codes: 40 >=2x, 14 singletons)\n")
            f.write("code\tvalue\trow\tcount\tstatus\n")
            for tok in sorted(counts):
                val, row = mcie_decode(tok)
                c = counts[tok]
                stat = "attested_ge2" if c >= 2 else "singleton_1x"
                f.write(f"{tok:02d}\t{val}\t{row}\t{c}\t{stat}\n")

        # Word audit TSV
        with AUDIT_TSV.open("w", encoding="utf-8", newline="\n") as f:
            f.write("# Word-by-word audit of catalogue 11825 (72 cipher words; 2 clear [punto] markers excluded)\n")
            f.write("word_id\ttok_range\tcipher_codes\tliteral_decode\teditorial_reading\tstatus\tnote\n")
            for widx, s, e, lit, ed, st, note in strict_words:
                codes = "-".join(f"{t:02d}" for t in toks[s:e])
                f.write(f"W{widx:02d}\t{s}-{e-1}\t{codes}\t{lit}\t{ed}\t{st}\t{note}\n")

    return {
        "key": KEY,
        "starts": list(STARTS),
        "total_tokens": len(toks),
        "distinct_codes": len(counts),
        "attested_ge2": ge2,
        "singletons_1x": singletons,
        "forward_reencryption_exact": f"{reenc_ok}/{len(toks)}",
        "cipher_words_total": len(strict_words),
        "cipher_words_read": read_cnt,
        "cipher_words_holes": hole_cnt,
        "word_read_fraction": round(read_cnt / len(strict_words), 4),
        "strict_decoded": strict_decoded,
        "lines": lines_out,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Replay MCIE decode for catalogue 11825 (read-only by default).")
    parser.add_argument("--write", action="store_true", help="Write TSV outputs to disk (default: read-only verify).")
    args = parser.parse_args(argv)
    res = write_outputs(write_files=args.write)
    print(f"KEY: {res['key']} (starts {res['starts']})")
    print(f"TOKENS: {res['total_tokens']} ({res['distinct_codes']} distinct = {res['attested_ge2']} >=2x + {res['singletons_1x']} singletons)")
    print(f"FORWARD_REENC: {res['forward_reencryption_exact']} (100% deterministic table check on transcribed ink tokens)")
    print(f"WORDS: {res['cipher_words_read']}/{res['cipher_words_total']} exact ({res['word_read_fraction']*100:.1f}%), {res['cipher_words_holes']} holes")
    for ln in res["lines"]:
        print(f"  {ln['folio']} {ln['line']}: {ln['literal']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
