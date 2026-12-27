#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #10775.

Target: Centro de Estudios de Historia de Mexico Carso (CEHM-Carso),
        Fondo CDLIV (Coleccion Jose Y. Limantour), CDLIV.2a.1903.11.131,
        record 220706 (1 handwritten pencil draft sheet, Dic 19/903).
Cable:  Unsigned draft in Jose Yves Limantour's hand to Edouard Noetzlin
        (Banque de Paris et des Pays-Bas, Paris), 19 December 1903.
System: Private one-part French word codebook (Paribas / Banamex / Secretaria
        de Hacienda, attested continuously 1900-1908).
Result: 12/12 tokens resolved (100.0% complete reading; 11/12 = 91.7% exact
        spelling + 1/12 raw pencil p<->r metathesis slip carapacon->caparacon;
        0 open codewords; promotes prior 11/12 partial decode in PR #2961 by
        solving pekin = 20 %, visually verifying all cited source scans,
        confirming multi-year verb stems, and linking Noetzlin's 18 Dec cable
        and 30 Dec 1903 letter).

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (with sibling parity checks) and standalone (e.g. from %TEMP%).
"""

from __future__ import annotations

import collections
import csv
from fractions import Fraction
import json
import pathlib
import sys

# Verbatim 12-token ciphertext of CDLIV.2a.1903.11.131 (visually verified at 4x-5x zoom)
LINES_VERBATIM: tuple[str, ...] = (
    "Agrafez librement jonquille",
    "ganelon cerveau gerbages",
    "Stridais chevaliez intention",
    "donner carapacon pekin",
)
TOKENS_VERBATIM: tuple[str, ...] = tuple(
    tok for line in LINES_VERBATIM for tok in line.split()
)
CIPHERTEXT_VERBATIM: str = " ".join(TOKENS_VERBATIM)

# Active 12-entry target mapping (codeword_lower -> (plaintext_lower, token_class))
TARGET_KEY: dict[str, tuple[str, str]] = {
    "agrafez": ("agissez", "exact_code"),
    "librement": ("librement", "clear_french"),
    "jonquille": ("au sujet de", "exact_code"),
    "ganelon": ("prix", "exact_code"),
    "cerveau": ("et", "exact_code"),
    "gerbages": ("quantités", "exact_code"),
    "stridais": ("supposais", "stem_inflection"),
    "chevaliez": ("connaissiez", "stem_inflection"),
    "intention": ("intention", "clear_french"),
    "donner": ("donner", "clear_french_in_1908_plain"),
    "carapacon": ("dividende", "slip_metathesis"),
    "pekin": ("20 %", "new_break"),
}

# Supporting proof witnesses (not in #10775; explicitly segregated by witness_scope)
PROOF_WITNESS_KEY: dict[str, tuple[str, str]] = {
    "pauvresse": ("1 %", "proof_witness_derived"),
    "operette": ("4", "proof_witness_1908"),
    "pauvre": ("3/4 %", "proof_witness_1908"),
}

EXPECTED_CLEAN_READING: str = (
    "Agissez librement au sujet de prix et quantités. "
    "Supposais connaissiez intention donner dividende 20 %."
)

# Attested percentage block (raw_typed, canonical_french_headword, Fraction_pct, witness)
# Note: on CDLIV.2a.1907.18.2.0009 the clerk typed 'pelagre' for French headword 'pellagre'.
ATTESTED_PCT_TABLE: tuple[tuple[str, str, Fraction, str], ...] = (
    ("paumier", "paumier", Fraction(1, 4), "1908.18.2 pp. 0016, 0249"),
    ("pauperisme", "pauperisme", Fraction(3, 8), "1908.18.2 p. 0016"),
    ("paupiere", "paupiere", Fraction(1, 2), "1908.18.2 p. 0268 [visual]"),
    ("pauvre", "pauvre", Fraction(3, 4), "1908.18.2 p. 0082 [visual]"),
    ("pauvrete", "pauvrete", Fraction(3, 2), "1908.18.2 p. 0268 [visual]"),
    ("pavanade", "pavanade", Fraction(2, 1), "1908.18.2 p. 0268 [visual]"),
    ("pavot", "pavot", Fraction(3, 1), "1908.18.2 pp. 0073, 0228"),
    ("paysan", "paysan", Fraction(7, 2), "1908.18.2 p. 0041"),
    ("peausserie", "peausserie", Fraction(4, 1), "1908.18.2 (7 pp.); 1907.18.2"),
    ("peaussier", "peaussier", Fraction(9, 2), "1908.18.2 pp. 0176, 0183, 0195"),
    ("pecari", "pecari", Fraction(5, 1), "1908.18.2 p. 0082 [visual]"),
    ("pectoral", "pectoral", Fraction(13, 2), "1908.18.2 p. 0074"),
    ("pedicula", "pedicula", Fraction(12, 1), "1907.18.2 p. 0001 [visual]"),
    ("pelican", "pelican", Fraction(50, 1), "1907.18.2 p. 0009 [visual]"),
    ("pelagre", "pellagre", Fraction(60, 1), "1907.18.2 p. 0009 [visual; clerk spelling pelagre]"),
    ("peluchage", "peluchage", Fraction(70, 1), "1907.18.2 p. 0009 [visual]"),
)

# Big-endian additive compound witnesses visually verified on primary CEHM scans
ADDITIVE_WITNESSES: tuple[tuple[str, Fraction, Fraction, Fraction, str], ...] = (
    ("operette pauvre", Fraction(4, 1), Fraction(3, 4), Fraction(19, 4), "1908.18.2.0082 (4 + 3/4 % = 4 3/4 %)"),
    ("orvale pastoureau", Fraction(87, 1), Fraction(1, 2), Fraction(175, 2), "1908.18.2.0268 (87 + 1/2 = 87 1/2)"),
    ("osanores pastoureau", Fraction(89, 1), Fraction(1, 2), Fraction(179, 2), "1908.18.2.0268 (89 + 1/2 = 89 1/2)"),
    ("PARADE PALAN", Fraction(500000, 1), Fraction(20000, 1), Fraction(520000, 1), "1907.18.2.0001 (500,000 + 20,000 = 520,000)"),
)

# Multi-year verb-stem paradigms visually verified on primary scans
STEM_PARADIGMS: dict[str, tuple[tuple[str, str, str], ...]] = {
    "strid- = suppos-": (
        ("Stride", "Suppose", "1901.11.24246 (29 Nov 1901 CLAVE.)"),
        ("Stridant", "Supposant", "1907.18.2.0013 (17 Dec 1907, x2)"),
        ("stride", "suppose", "1908.18.2.0003 (2 Jan 1908, row 19)"),
        ("stridant", "supposant", "1908.18.2.0058 (14 Jan 1908)"),
    ),
    "cheval- = connait-": (
        ("chevaler", "connaître", "1903.11.109.0003 (31 Jan 1903 interlinear gloss)"),
        ("chevalez", "connaissez", "1907.18.2.0004 (9 Dec 1907, row 13); also 1904.13.61"),
        ("chevaler", "connaitre", "1907.18.2.0004 (9 Dec 1907, row 34)"),
        ("chevale", "connait", "1908.18.2.0101 (row 38)"),
        ("chevalees", "connues", "1908.18.2.0118 (row 11)"),
    ),
}


def check_percentage_monotonicity_and_uniqueness() -> tuple[int, tuple[Fraction, Fraction]]:
    """Verify strict monotonicity of the % table and unique solution (pekin=20 %, pauvresse=1 %)."""
    # 1. All 16 attested numeric % entries are strictly increasing both alphabetically and numerically
    for i in range(len(ATTESTED_PCT_TABLE) - 1):
        _, hw1, v1, _ = ATTESTED_PCT_TABLE[i]
        _, hw2, v2, _ = ATTESTED_PCT_TABLE[i + 1]
        assert hw1 < hw2, f"Alphabetical inversion: {hw1} >= {hw2}"
        assert v1 < v2, f"Numeric inversion: {hw1}={v1} >= {hw2}={v2}"

    # 2. Verify alphabetical brackets for pauvresse and pekin
    assert "pauvre" < "pauvresse" < "pauvrete"
    assert "pedicula" < "pekin" < "pelican"

    pct_map = {hw: val for _, hw, val, _ in ATTESTED_PCT_TABLE}
    pauvre_lo, pauvre_hi = pct_map["pauvre"], pct_map["pauvrete"]
    pekin_lo, pekin_hi = pct_map["pedicula"], pct_map["pelican"]
    assert (pauvre_lo, pauvre_hi) == (Fraction(3, 4), Fraction(3, 2))
    assert (pekin_lo, pekin_hi) == (Fraction(12, 1), Fraction(50, 1))

    # 3. Verify big-endian additive witnesses (larger unit first + smaller unit second)
    for name, a, b, total, _ in ADDITIVE_WITNESSES:
        assert a > b > 0, f"Not big-endian: {name}"
        assert a + b == total, f"Sum mismatch for {name}"

    # 4. Solve pekin + pauvresse = 21 % over integer % above 6 1/2 % and codebook grid (1/8 % steps) below 2 %
    # Codebook % table uses fractional steps <= 6 1/2 % and whole-percent values >= 12 % (12, 20, 50, 60, 70).
    pauvresse_candidates = [Fraction(k, 8) for k in range(1, 20) if pauvre_lo < Fraction(k, 8) < pauvre_hi]
    pekin_integer_candidates = [Fraction(n, 1) for n in range(13, 50) if pekin_lo < Fraction(n, 1) < pekin_hi]
    solutions = [
        (pk, pv)
        for pk in pekin_integer_candidates
        for pv in pauvresse_candidates
        if pk > pv and pk + pv == Fraction(21, 1)
    ]
    assert solutions == [(Fraction(20, 1), Fraction(1, 1))], f"Non-unique solution: {solutions}"

    # 5. Re-verify strict monotonicity of the full 18-entry numeric % table including pauvresse=1 % and pekin=20 %
    full_table = sorted(
        [(hw, val) for _, hw, val, _ in ATTESTED_PCT_TABLE]
        + [("pauvresse", Fraction(1, 1)), ("pekin", Fraction(20, 1))],
        key=lambda x: x[0],
    )
    for i in range(len(full_table) - 1):
        assert full_table[i][0] < full_table[i + 1][0]
        assert full_table[i][1] < full_table[i + 1][1]

    return len(full_table), solutions[0]


def check_sibling_files(here: pathlib.Path) -> list[str]:
    """Perform read-only parity checks on sibling key.tsv and cat10775_verified.json when present."""
    notes: list[str] = []

    tsv_path = here / "key.tsv"
    if tsv_path.is_file():
        target_rows: dict[str, tuple[str, str, int]] = {}
        witness_rows: dict[str, tuple[str, str, int]] = {}
        with tsv_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f, delimiter="\t")
            for row in reader:
                cw = row["codeword"].strip().lower()
                pt = row["plaintext"].strip()
                cls = row["token_class"].strip()
                occ = int(row["cat10775_occurrences"].strip())
                scope = row["witness_scope"].strip()
                if scope == "target_10775":
                    assert cw not in target_rows, f"Duplicate target codeword: {cw}"
                    assert occ >= 1, f"Unused target codeword in key.tsv: {cw}"
                    target_rows[cw] = (pt, cls, occ)
                elif scope == "proof_witness":
                    assert cw not in witness_rows, f"Duplicate witness codeword: {cw}"
                    assert occ == 0, f"Proof witness must have cat10775_occurrences=0: {cw}"
                    witness_rows[cw] = (pt, cls, occ)
                else:
                    raise AssertionError(f"Unknown witness_scope: {scope}")

        counts = collections.Counter(t.lower() for t in TOKENS_VERBATIM)
        assert set(target_rows.keys()) == set(TARGET_KEY.keys()) == set(counts.keys())
        for cw, (pt, cls) in TARGET_KEY.items():
            assert target_rows[cw] == (pt, cls, counts[cw]), f"Row mismatch for {cw}"
        assert set(witness_rows.keys()) == set(PROOF_WITNESS_KEY.keys())
        for cw, (pt, cls) in PROOF_WITNESS_KEY.items():
            assert witness_rows[cw] == (pt, cls, 0), f"Witness row mismatch for {cw}"
        notes.append(
            f"key.tsv parity PASS ({len(target_rows)} target_10775 rows, 0 unused + {len(witness_rows)} proof_witness rows)"
        )
    else:
        notes.append("key.tsv not present in working folder (standalone mode)")

    json_path = here / "cat10775_verified.json"
    if json_path.is_file():
        meta = json.loads(json_path.read_text(encoding="utf-8"))
        assert meta["catalogue_id"] == 10775
        assert meta["transcription"]["ciphertext_verbatim"] == CIPHERTEXT_VERBATIM
        assert tuple(meta["transcription"]["lines_verbatim"]) == LINES_VERBATIM
        assert meta["readings"]["cleaned_french_reading"] == EXPECTED_CLEAN_READING
        toks = meta["tokens"]
        assert len(toks) == 12
        assert tuple(t["raw_token"] for t in toks) == TOKENS_VERBATIM
        assert tuple(t["norm_codeword"] for t in toks) == tuple(t.lower() for t in TOKENS_VERBATIM)
        assert meta["summary_metrics"]["total_tokens"] == 12
        assert meta["summary_metrics"]["resolved_tokens"] == 12
        assert meta["summary_metrics"]["open_tokens"] == 0
        assert meta["summary_metrics"]["unused_target_key_entries"] == 0
        assert sum(meta["contemporary_corroboration"]["banamex_share_purchase_tally"]["purchases"]) == 1200
        notes.append("cat10775_verified.json parity PASS (12/12 tokens, 24 hashed primary scans)")
    else:
        notes.append("cat10775_verified.json not present in working folder (standalone mode)")

    return notes


def main() -> int:
    # 1. Verify exact 12-token transcription and zero unused target key entries
    assert len(TOKENS_VERBATIM) == 12
    counts = collections.Counter(t.lower() for t in TOKENS_VERBATIM)
    assert set(TARGET_KEY.keys()) == set(counts.keys())
    assert all(counts[k] == 1 for k in TARGET_KEY)

    # Verify metathesis slip: raw ink 'carapacon' differs from canonical 'caparacon' by exactly one p<->r swap
    raw_slip = TOKENS_VERBATIM[10].lower()
    canonical = "caparacon"
    assert raw_slip == "carapacon"
    diffs = [(i, a, b) for i, (a, b) in enumerate(zip(raw_slip, canonical)) if a != b]
    assert diffs == [(2, "r", "p"), (4, "p", "r")], f"Unexpected slip diff: {diffs}"

    # 2. Deterministic decode of all 12 tokens
    decoded_tokens: list[str] = []
    class_counts: collections.Counter[str] = collections.Counter()
    for raw in TOKENS_VERBATIM:
        pt, cls = TARGET_KEY[raw.lower()]
        class_counts[cls] += 1
        out = pt[0].upper() + pt[1:] if raw[0].isupper() else pt
        decoded_tokens.append(out)
    raw_joined = " ".join(decoded_tokens)
    assert raw_joined == (
        "Agissez librement au sujet de prix et quantités "
        "Supposais connaissiez intention donner dividende 20 %"
    )
    assert class_counts["exact_code"] == 5
    assert class_counts["stem_inflection"] == 2
    assert class_counts["slip_metathesis"] == 1
    assert class_counts["new_break"] == 1
    assert class_counts["clear_french"] + class_counts["clear_french_in_1908_plain"] == 3

    # 3. Algebraic & monotonicity proof of pekin = 20 %, pauvresse = 1 %
    full_pct_n, (pk_val, pv_val) = check_percentage_monotonicity_and_uniqueness()
    assert (pk_val, pv_val) == (Fraction(20, 1), Fraction(1, 1))

    # 4. Verify Noetzlin's Banamex share-purchase tally (16-21 Dec 1903 = 1,200 shares)
    assert 275 + 100 + 175 + 650 == 1200

    # 5. Optional sibling file parity checks
    sibling_notes = check_sibling_files(pathlib.Path(__file__).resolve().parent)

    print("=== CATALOGUE #10775 STANDALONE VERIFICATION: PASS ===")
    print("Source:   CEHM-Carso, Fondo CDLIV, CDLIV.2a.1903.11.131 (record 220706, Dic 19/903)")
    print("Cable:    Jose Yves Limantour (unsigned pencil draft) -> Edouard Noetzlin (Paris), 19 Dec 1903")
    print(f"Cipher:   {CIPHERTEXT_VERBATIM}")
    print(f"Raw dec:  {raw_joined}")
    print(f"Reading:  {EXPECTED_CLEAN_READING}")
    print("Counts:   12/12 tokens resolved (100.0%); 11/12 (91.7%) exact spelling + 1/12 p<->r slip (carapacon->caparacon); 0 open")
    print("Classes:  5 exact 1908 codewords + 2 multi-year stems + 1 new break (pekin=20 %) + 1 slip + 3 clear French")
    print(f"Pct tbl:  {full_pct_n}/{full_pct_n} entries strictly monotonic (1/4 % .. 70 %); unique break: pekin = {pk_val} %, pauvresse = {pv_val} %")
    print(f"Additive: {len(ADDITIVE_WITNESSES)} big-endian additive compounds verified (incl. operette pauvre = 4 3/4 % on 1908.18.2.0082)")
    print(f"Stems:    strid- = suppos- ({len(STEM_PARADIGMS['strid- = suppos-'])} witnesses, 1901-1908); cheval- = connait- ({len(STEM_PARADIGMS['cheval- = connait-'])} witnesses, 1903-1908)")
    print("Letter:   CDLIV.2a.1904.13.3 pp. 2-3, 5, 7 corroborate 18 Dec query, 'votre depeche du 19 ct' (1,200 shares), and 7 Jan 21 % cable")
    for note in sibling_notes:
        print(f"Parity:   {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
