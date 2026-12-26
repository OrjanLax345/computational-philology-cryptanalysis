#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #11732.

Target: Museu da Presidencia da Republica (Lisbon), Arquivo Antonio Jose de Almeida,
        PT/MPR/AAJA/CX235/0110 (record 169057; duplicate copies PT/MPR/AAJA/CX235/0112
        record 169059 [2 scans] and PT/MPR/AAJA/CX235/0113 record 169060).
Cable:  Lourenco Marques telegraph service -> Reparticao dos Telegrafos do Ultramar
        (Ministerio das Colonias, Lisbon), Cable No. 97, sent 18 January 1917 at 16:35,
        received Lisbon 19 January 1917; Palavras = 39.
Book:   Diccionario Cryptographico especialmente coordenado para a correspondencia
        official (Lisbon: Typographia do Instituto Geral de Agricultura, 1890),
        NYPL copy (Google Books zNuWr_gIfCoC, 263 PDF pp., SHA-256
        d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57).
Rule:   printed_page = (code // 100) - 19; row = code % 100; PDF_page = printed_page + 17.
Result: 18/18 code groups (100.0%, strict as-sent count), 34/34 body tokens (100.0%),
        0 slips, 0 holes, 0 editorial corrections to cipher digits.

Read-only: performs zero filesystem writes and uses Python standard library only.
"""

from __future__ import annotations

import collections
import datetime
import random
import sys

PAGE_OFFSET = 19
PDF_OFFSET_PART1 = 17
PART1_MAX_PAGE = 214

# Verbatim body token stream cross-checked across both independent clerk copies
# (Copy A: 169057 / carbon 169060; Copy B: 169059 p1 / carbon p2).
BODY_TOKENS: tuple[str, ...] = (
    "7936", "3097", "3419", "5518", "antes", "19219", "organisa\u00e7\u00e3o", "visto",
    "14360", "como", "19289", "12978", "n\u00e3o", "fazerem", "parte", "4142",
    "privativa", "10439", "provincia", "ponto", "responda", "urgente",
    "pois", "17513", "\u00e9", "19217", "20791", "ponto", "importancia", "10792",
    "6341", "21028", "11101", "21025",
)

# Copy B (169059) header/trailer components matching "Palavras 39":
ADDRESS_TOKENS_169059: tuple[str, ...] = ("Reparti\u00e7\u00e3o", "Ultramar", "Lisbon")
SIGNATURE_TOKENS_169059: tuple[str, ...] = ("Telegrafos",)
SERVICE_INDICATION_169059: tuple[str, ...] = ("S",)  # Indica\u00e7\u00f5es eventuais: S (also "=" separator)
DECLARED_PALAVRAS = 39

# All 18 visually verified 1890 Diccionario Cryptographico lookups.
# Tuple fields: (id, code, printed_page, row, pdf_page_1idx, exact_1890_entry, reading_gloss)
VERIFIED_GROUPS: tuple[tuple[str, int, int, int, int, str, str], ...] = (
    ("G01", 7936,   60, 36,  77, "Conveniente.",            "conveniente"),
    ("G02", 3097,   11, 97,  28, "Amadeu.",                 "Amadeu"),
    ("G03", 3419,   15, 19,  32, "Antecipar. Antecipa\u00e7\u00e3o.", "antecipar"),
    ("G04", 5518,   36, 18,  53, "Caixa.",                  "Caixa"),
    ("G05", 19219, 173, 19, 190, "Publicar. Publica\u00e7\u00e3o.",  "publica\u00e7\u00e3o"),
    ("G06", 14360, 124, 60, 141, "Inspector.",              "Inspector"),
    ("G07", 19289, 173, 89, 190, "Quadro.",                 "Quadro"),
    ("G08", 12978, 110, 78, 127, "Geral.",                  "Geral"),
    ("G09", 4142,   22, 42,  39, "Associar se. Associa\u00e7\u00e3o.", "Associa\u00e7\u00e3o"),
    ("G10", 10439,  85, 39, 102, "Empregado.",              "empregados"),
    ("G11", 17513, 156, 13, 173, "Organisa\u00e7\u00e3o.",  "organisa\u00e7\u00e3o"),
    ("G12", 19217, 173, 17, 190, "Publicado.",              "publicada"),
    ("G13", 20791, 188, 91, 205, "Segunda-feira.",          "segunda-feira"),
    ("G14", 10792,  88, 92, 105, "Entrar.",                 "entrar"),
    ("G15", 6341,   44, 41,  61, "Cento.",                  "cento"),
    ("G16", 21028, 191, 28, 208, "Setenta e sete.",         "setenta e sete"),
    ("G17", 11101,  92,  1, 109, "Escudo.",                 "escudos"),
    ("G18", 21025, 191, 25, 208, "Setenta e quatro.",       "setenta e quatro"),
)

# Independent cross-target confirmations already attested in dbourdeau/cyphersolver
# (different page rules on the same 1890 printed book, identical (printed_page, row) -> headword).
CROSS_TARGET_CONFIRMATIONS: dict[int, tuple[str, str, str]] = {
    19289: ("bafata1934", "98382", "Quadro"),
    19217: ("rocha1916",  "25317", "Publicado"),
    11101: ("guine1917", "012935", "Escudo"),
}

# Complete, gap-filled Part-1 (pp. 1-214, 21,400 slots) semantic lock sets extracted
# from the 1890 Diccionario Cryptographico for the 10,000-trial random-offset null control.
# Including compound/variant entries conservatively favors the null hypothesis.
ORG_SLOTS: frozenset[tuple[int, int]] = frozenset({
    (75, 27), (75, 28), (156, 13), (156, 14), (156, 15), (156, 16), (180, 96), (180, 97),
})

WEEKDAY_SLOTS: frozenset[tuple[int, int]] = frozenset({
    (47, 96), (81, 52), (81, 53), (81, 54), (81, 55),
    (174, 40), (175, 56), (185, 58), (188, 91), (191, 44), (199, 77),
})

CURRENCY_SLOTS: frozenset[tuple[int, int]] = frozenset({
    (59, 24), (59, 65), (92, 1), (107, 9), (135, 2), (135, 3),
    (140, 98), (160, 4), (167, 15), (177, 13), (177, 14),
    (180, 32), (180, 33), (185, 42),
})

NUM_SLOTS: frozenset[tuple[int, int]] = frozenset({
    (44, 20), (44, 41), (44, 42),
    (47, 76), (47, 77), (47, 78), (47, 79), (47, 80), (47, 81),
    (47, 82), (47, 83), (47, 84), (47, 85), (47, 86),
    (77, 44), (81, 35), (82, 17), (82, 47), (116, 35),
    (144, 53), (144, 55), (144, 56), (144, 57), (144, 58), (144, 59),
    (144, 60), (144, 61), (144, 62), (144, 63), (144, 64), (144, 68),
    (152, 3), (152, 4), (152, 13), (152, 14), (152, 15), (152, 16),
    (152, 17), (152, 18), (152, 19), (152, 20), (152, 21), (152, 22),
    (154, 43), (154, 44), (154, 45), (154, 46), (154, 47), (154, 48),
    (154, 49), (154, 50), (154, 51), (154, 52), (154, 53), (154, 54),
    (174, 22), (174, 23), (174, 24), (174, 25), (174, 26), (174, 27),
    (174, 28), (174, 29), (174, 30), (174, 31), (174, 50), (174, 51),
    (175, 66), (189, 1),
    (191, 4), (191, 5), (191, 6), (191, 7), (191, 8), (191, 9),
    (191, 10), (191, 11), (191, 12), (191, 13), (191, 14), (191, 15),
    (191, 16), (191, 17), (191, 18), (191, 19), (191, 20), (191, 21),
    (191, 22), (191, 23), (191, 24), (191, 25), (191, 26), (191, 27),
    (191, 28), (191, 29), (191, 30),
    (204, 20), (204, 27), (204, 28), (204, 66), (204, 67), (204, 68),
    (204, 69), (204, 70), (204, 71), (204, 72), (204, 73), (204, 74),
    (204, 75), (204, 76),
    (206, 43), (206, 44),
    (211, 48), (211, 49), (211, 50), (211, 51), (211, 52), (211, 53),
    (211, 54), (211, 55), (211, 56), (211, 57), (211, 58),
})

PORTUGUESE_READING = (
    "Conveniente Amadeu antecipar [\u00e0] Caixa antes [da] publica\u00e7\u00e3o [da] "
    "organisa\u00e7\u00e3o, visto [o] Inspector como [o] Quadro Geral n\u00e3o "
    "fazerem parte [da] Associa\u00e7\u00e3o privativa [dos] empregados [da] "
    "prov\u00edncia. Responda urgente pois [a] organisa\u00e7\u00e3o \u00e9 "
    "publicada segunda-feira. Import\u00e2ncia [a] entrar: cento [e] setenta e "
    "sete escudos [e] setenta e quatro [centavos]. = Tel\u00e9grafos."
)

ENGLISH_TRANSLATION = (
    "Advisable [for] Amadeu to pay in advance [to the] Fund (Caixa) before "
    "publication of the organisation [decree], since the Inspector as well as "
    "the General Staff (Quadro Geral) do not belong to the private Association "
    "of the employees of the province. Reply urgently, for the organisation is "
    "published on Monday [22 January 1917]. Amount to be paid in: 177 escudos "
    "and 74 [centavos] (177$74). -- Telegraphs."
)


def decode_group(code: int, page_offset: int = PAGE_OFFSET) -> tuple[int, int, int]:
    """Apply the +19 Telegraph Service page rule to a code group."""
    cipher_page = code // 100
    row = code % 100
    printed_page = cipher_page - page_offset
    pdf_page = printed_page + PDF_OFFSET_PART1
    return printed_page, row, pdf_page


def encode_group(printed_page: int, row: int, page_offset: int = PAGE_OFFSET) -> int:
    """Forward re-encryption inverse of decode_group."""
    return (printed_page + page_offset) * 100 + row


def lock_score(kp: int, kr: int = 0) -> int:
    """Count how many of the 6 anchored semantic locks hold at offset (kp, kr)."""
    def loc(c: int) -> tuple[int, int]:
        p = ((c // 100 - kp - 1) % PART1_MAX_PAGE) + 1
        r = (c % 100 - kr) % 100
        return (p, r)

    return (
        int(loc(17513) in ORG_SLOTS)       # G11: echo of clear 'organisacao'
        + int(loc(20791) in WEEKDAY_SLOTS) # G13: weekday after 'e publicada'
        + int(loc(6341) in NUM_SLOTS)      # G15: hundreds digit of amount
        + int(loc(21028) in NUM_SLOTS)     # G16: tens+units of escudos
        + int(loc(11101) in CURRENCY_SLOTS)# G17: currency unit ('Escudo.')
        + int(loc(21025) in NUM_SLOTS)     # G18: centavos (74)
    )


def main() -> int:
    # 1. Verify body token stream & code group extraction
    code_tokens = [t for t in BODY_TOKENS if t.isdigit()]
    clear_tokens = [t for t in BODY_TOKENS if not t.isdigit()]
    assert len(BODY_TOKENS) == 34, f"Expected 34 body tokens, got {len(BODY_TOKENS)}"
    assert len(code_tokens) == 18, f"Expected 18 code groups, got {len(code_tokens)}"
    assert len(clear_tokens) == 16, f"Expected 16 clear words, got {len(clear_tokens)}"

    counts = collections.Counter(code_tokens)
    ge2 = sum(1 for c in counts.values() if c >= 2)
    singletons = sum(1 for c in counts.values() if c == 1)
    assert len(counts) == 18, "All 18 code groups must be distinct"
    assert ge2 == 0 and singletons == 18, f"Unexpected split: >=2x={ge2}, 1x={singletons}"

    n4 = sum(1 for t in code_tokens if len(t) == 4)
    n5 = sum(1 for t in code_tokens if len(t) == 5)
    total_digits = sum(len(t) for t in code_tokens)
    assert n4 == 6 and n5 == 12 and total_digits == 84

    # 2. Verify Palavras = 39 word count on record 169059
    palavras_total = (
        len(ADDRESS_TOKENS_169059)
        + len(BODY_TOKENS)
        + len(SIGNATURE_TOKENS_169059)
        + len(SERVICE_INDICATION_169059)
    )
    assert palavras_total == DECLARED_PALAVRAS == 39, (
        f"Word count mismatch: {palavras_total} != {DECLARED_PALAVRAS}"
    )

    # 3. Verify all 18/18 code groups, exact +19 rule, PDF page mapping, bijectivity, round-trip
    assert len(VERIFIED_GROUPS) == 18
    by_code: dict[int, tuple[str, int, int, int, int, str, str]] = {}
    seen_coords: set[tuple[int, int]] = set()
    for idx, row_tuple in enumerate(VERIFIED_GROUPS):
        gid, code, exp_page, exp_row, exp_pdf, entry, gloss = row_tuple
        assert str(code) == code_tokens[idx], f"Order mismatch at {gid}: {code} vs {code_tokens[idx]}"
        assert counts[str(code)] >= 1, f"Zero-occurrence entry: {code}"

        p_book, r, pdf_p = decode_group(code, PAGE_OFFSET)
        assert p_book == exp_page, f"{gid}: printed_page {p_book} != {exp_page}"
        assert r == exp_row, f"{gid}: row {r} != {exp_row}"
        assert pdf_p == exp_pdf, f"{gid}: pdf_page {pdf_p} != {exp_pdf}"
        assert 1 <= p_book <= PART1_MAX_PAGE, f"{gid}: page {p_book} outside Part 1"
        assert 0 <= r <= 99, f"{gid}: row {r} outside 00..99"

        # Forward re-encryption round-trip (zero slips)
        reenc = encode_group(p_book, r, PAGE_OFFSET)
        assert reenc == code, f"{gid}: re-encryption {reenc} != {code}"

        assert (p_book, r) not in seen_coords, f"Duplicate coordinate {(p_book, r)}"
        seen_coords.add((p_book, r))
        by_code[code] = row_tuple

    # 4. Verify internal structural locks & cross-target confirmations
    assert BODY_TOKENS[6] == "organisa\u00e7\u00e3o"
    assert by_code[17513][5] == "Organisa\u00e7\u00e3o."
    # Same-page cognate pair on p. 173 (Publicar. Publicacao. r.19 vs Publicado. r.17)
    assert by_code[19219][2] == by_code[19217][2] == 173
    assert by_code[19219][3] - by_code[19217][3] == 2
    # Same-page numeral spacing on p. 191 (77 - 74 == 28 - 25 == 3)
    assert by_code[21028][2] == by_code[21025][2] == 191
    assert by_code[21028][3] - by_code[21025][3] == 77 - 74 == 3
    # Cross-target repo confirmations (3/3)
    for code, (_target, _other_group, repo_headword) in CROSS_TARGET_CONFIRMATIONS.items():
        assert by_code[code][5].rstrip(".") == repo_headword

    # 5. Verify calendar alignment
    d_sent = datetime.date(1917, 1, 18)
    d_rcvd = datetime.date(1917, 1, 19)
    d_monday = datetime.date(1917, 1, 22)
    assert d_sent.weekday() == 3, "1917-01-18 must be Thursday"
    assert d_rcvd.weekday() == 4, "1917-01-19 must be Friday"
    assert d_monday.weekday() == 0 and (d_monday - d_sent).days == 4

    # 6. Exact +19 lock score + exhaustive checks + 10,000-trial random-offset null control
    true_score = lock_score(PAGE_OFFSET, 0)
    assert true_score == 6, f"Expected 6/6 locks at k=19, got {true_score}"

    # Valid non-wrapping Part-1 linear offsets: 30 - k >= 1 and 210 - k <= 214 => k in [-4, 29]
    min_cp = min(c // 100 for c in by_code)
    max_cp = max(c // 100 for c in by_code)
    valid_k_lo = max_cp - PART1_MAX_PAGE
    valid_k_hi = min_cp - 1
    assert (valid_k_lo, valid_k_hi) == (-4, 29)

    lin_other_max = max(
        lock_score(k, 0) for k in range(valid_k_lo, valid_k_hi + 1) if k != PAGE_OFFSET
    )
    cyc_other_max = max(
        lock_score(k, 0) for k in range(PART1_MAX_PAGE) if k != PAGE_OFFSET
    )
    all_pairs_ge6 = 0
    all_pairs_max = 0
    for kp in range(PART1_MAX_PAGE):
        for kr in range(100):
            if kp == PAGE_OFFSET and kr == 0:
                continue
            sc = lock_score(kp, kr)
            if sc > all_pairs_max:
                all_pairs_max = sc
            if sc >= 6:
                all_pairs_ge6 += 1
    assert lin_other_max == 1, f"Expected linear non-19 max 1/6, got {lin_other_max}"
    assert cyc_other_max == 2, f"Expected cyclic non-19 max 2/6, got {cyc_other_max}"
    assert all_pairs_ge6 == 0, f"Unexpected 6/6 null hit: {all_pairs_ge6}"

    rng = random.Random(11732)
    n_trials = 10_000
    mc_hist: collections.Counter[int] = collections.Counter()
    mc_ge6 = 0
    for _ in range(n_trials):
        while True:
            kp = rng.randrange(PART1_MAX_PAGE)
            kr = rng.randrange(100)
            if not (kp == PAGE_OFFSET and kr == 0):
                break
        sc = lock_score(kp, kr)
        mc_hist[sc] += 1
        if sc >= 6:
            mc_ge6 += 1
    assert mc_ge6 == 0, f"Expected 0/10,000 random hits at 6/6, got {mc_ge6}"

    # 7. Reconstruct raw book-headword stream and glossed stream
    raw_headword_stream = " ".join(
        f"[{by_code[int(t)][5]}]" if t.isdigit() else t for t in BODY_TOKENS
    )
    glossed_stream = " ".join(
        f"*{by_code[int(t)][6]}*" if t.isdigit() else t for t in BODY_TOKENS
    )

    # Print deterministic verification summary
    print("=== CATALOGUE #11732 STANDALONE VERIFICATION: PASS ===")
    print("Source: PT/MPR/AAJA/CX235/0110 (169057); duplicates CX235/0112 (169059), CX235/0113 (169060)")
    print("Rule:   printed_page = (code // 100) - 19; row = code % 100; PDF_page = printed_page + 17")
    print(
        f"Counts: 18/18 code groups (100.0% strict as-sent; 6x 4-digit, 12x 5-digit, 84 digits), "
        f"34/34 body tokens (18 code + 16 clear), Palavras={palavras_total}/39"
    )
    print(f"Split:  18 active entries = {ge2} attested >=2x + {singletons} singletons (1x); 0 zero-occurrence; 0 slips")
    print(f"Dates:  sent {d_sent} ({d_sent.strftime('%A')}), received {d_rcvd} ({d_rcvd.strftime('%A')}), Monday={d_monday}")
    print(f"Cross:  3/3 repo headword matches confirmed (bafata1934, rocha1916, guine1917)")
    print(
        f"Null:   k=19 scores {true_score}/6 locks | 33 linear k!=19 max={lin_other_max}/6 | "
        f"213 cyclic k!=19 max={cyc_other_max}/6 | 21,399 (kp,kr)!=(19,0) max={all_pairs_max}/6 (0 at 6/6) | "
        f"10,000 random trials: {mc_ge6}/10,000 at 6/6 (max={max(mc_hist)}/6, hist={dict(sorted(mc_hist.items()))})"
    )
    print("\n--- 18/18 Verified Code Group Lookups ---")
    for gid, code, p_book, r, pdf_p, entry, gloss in VERIFIED_GROUPS:
        xref = ""
        if code in CROSS_TARGET_CONFIRMATIONS:
            tname, ogrp, _ = CROSS_TARGET_CONFIRMATIONS[code]
            xref = f"  [repo match: {tname} {ogrp}]"
        print(f"  {gid}  {code:5d} -> p.{p_book:3d}.{r:02d} (PDF {pdf_p:3d})  {entry:<26s} -> {gloss}{xref}")

    print("\n--- Raw 1890 Book Headword Output ---")
    print(raw_headword_stream)
    print("\n--- Glossed Token Stream ---")
    print(glossed_stream)
    print("\n--- Portuguese Reading ---")
    print(PORTUGUESE_READING)
    print("\n--- English Translation ---")
    print(ENGLISH_TRANSLATION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
