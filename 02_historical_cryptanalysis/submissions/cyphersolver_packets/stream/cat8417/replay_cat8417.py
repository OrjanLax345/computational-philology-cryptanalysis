#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for Le Figaro cat8417 (1890-07-24, Z.).

Reproduces:
1. Exact token-by-token decoding and forward re-encryption under Z139
   (25-letter French alphabet omitting W, Caesar shift +11: 1=l..14=z, 15=a..25=k)
   with mixed unenciphered lowercase literals preserved verbatim.
2. Exact key attestation split inside cat8417 (>=2x vs 1x vs 0 unattested)
   and separation from the 14 sibling-only Z139 codes.
3. Exhaustive 25-letter and 26-letter cyclic shift + Atbash sweep showing that
   only the Z139 shift (+11 mod 25) yields coherent French plaintext.
4. Direct parity check against sibling Z139 notice 1890-10-11 (ref_18901011-Z.jpg).

MIT License: Copyright (c) 2026 Historical Cryptanalysis Contributors.
"""
from __future__ import annotations

import collections
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

ALPHABET_25 = "abcdefghijklmnopqrstuvxyz"  # omits w
ALPHABET_26 = "abcdefghijklmnopqrstuvwxyz"

# Exact ink tokens of 18900724-Z.jpg: "Z. 5e 1012 5a8 1123v719. 8a 38 9 4 23. m."
# Each entry: (raw_token, role, segments, trailing_punct)
SEGMENTS = [
    ("Z.", "header", ["Z"], "."),
    ("5e", "body", ["5", "e"], ""),
    ("1012", "body", ["10", "12"], ""),
    ("5a8", "body", ["5", "a", "8"], ""),
    ("1123v719.", "body", ["11", "23", "v", "7", "19"], "."),
    ("8a", "body", ["8", "a"], ""),
    ("38", "body", ["3", "8"], ""),
    ("9", "body", ["9"], ""),
    ("4", "body", ["4"], ""),
    ("23.", "body", ["23"], "."),
    ("m.", "signature", ["m"], "."),
]

# Published Z139 table: codes.php row 2302
Z139_DEC = {str(i): ALPHABET_25[(i + 10) % 25] for i in range(1, 26)}
Z139_ENC = {v: k for k, v in Z139_DEC.items()}

# Which positions in cat8417 body are intentionally left as literal plaintext letters
RAW_LITERAL_MASK = [
    [True],                          # Z.
    [False, True],                   # 5e
    [False, False],                  # 1012
    [False, True, False],            # 5a8
    [False, False, True, False, False],  # 1123v719.
    [False, True],                   # 8a
    [False, False],                  # 38
    [False],                         # 9
    [False],                         # 4
    [False],                         # 23.
    [True],                          # m.
]

# Visually verified sibling notice 1890-10-11 (ref_18901011-Z.jpg)
SIBLING_18901011_SEGMENTS = [
    "9", "15", "d", "4", "7", "e", "19", "9", "9", "4", "23", "c", "22", "7", "23", "e"
]


def decode_seg(seg: str, mapping: dict[str, str]) -> str:
    if seg.isdigit():
        return mapping[seg]
    return seg.lower()


def encode_char(ch: str, is_literal: bool, enc_map: dict[str, str]) -> str:
    if is_literal:
        return ch
    return enc_map[ch]


def main() -> int:
    # 1. Verify exact Z139 table endpoints
    assert Z139_DEC["1"] == "l" and Z139_DEC["14"] == "z"
    assert Z139_DEC["15"] == "a" and Z139_DEC["25"] == "k"
    assert len(Z139_DEC) == 25 and "w" not in ALPHABET_25

    # 2. Decode and forward re-encode all 11 groups
    decoded_body_groups = []
    reencoded_tokens = []
    code_counts: collections.Counter[int] = collections.Counter()
    literal_counts: collections.Counter[str] = collections.Counter()

    for (raw, role, segs, punct), lit_mask in zip(SEGMENTS, RAW_LITERAL_MASK):
        assert "".join(segs) + punct == raw, f"Segmentation mismatch: {segs}+{punct} != {raw}"
        assert len(segs) == len(lit_mask)
        dec_chars = []
        enc_parts = []
        for s, is_lit in zip(segs, lit_mask):
            if role == "body":
                if s.isdigit():
                    assert not is_lit
                    ch = decode_seg(s, Z139_DEC)
                    code_counts[int(s)] += 1
                else:
                    assert is_lit
                    ch = s
                    literal_counts[s] += 1
                dec_chars.append(ch)
                enc_parts.append(encode_char(ch, is_lit, Z139_ENC))
            else:
                dec_chars.append(s)
                enc_parts.append(s)
        reenc = "".join(enc_parts) + punct
        assert reenc == raw, f"Forward re-encryption mismatch: {reenc} != {raw}"
        reencoded_tokens.append(reenc)
        if role == "body":
            decoded_body_groups.append("".join(dec_chars) + punct)

    raw_line = " ".join(x[0] for x in SEGMENTS)
    reenc_line = " ".join(reencoded_tokens)
    assert reenc_line == raw_line == "Z. 5e 1012 5a8 1123v719. 8a 38 9 4 23. m."

    body_joined = " ".join(decoded_body_groups)
    assert body_joined == "pe ux pas vivre. sa ns t o i."
    body_plaintext = "peux pas vivre. sans toi."
    compact_decoded = "".join(g.replace(".", "") for g in decoded_body_groups)
    compact_expected = body_plaintext.replace(" ", "").replace(".", "")
    assert compact_decoded == compact_expected, f"{compact_decoded} != {compact_expected}"

    # 3. Verify attestation split strictly inside cat8417
    ge2 = sorted(k for k, v in code_counts.items() if v >= 2)
    eq1 = sorted(k for k, v in code_counts.items() if v == 1)
    assert ge2 == [5, 8, 23], f"Unexpected >=2x codes: {ge2}"
    assert eq1 == [3, 4, 7, 9, 10, 11, 12, 19], f"Unexpected 1x codes: {eq1}"
    assert sum(code_counts.values()) == 15
    assert sum(literal_counts.values()) == 4
    assert dict(sorted(literal_counts.items())) == {"a": 2, "e": 1, "v": 1}

    # 4. Cross-check cat8417_groups.tsv and cat8417_key.tsv parity
    with (HERE / "cat8417_groups.tsv").open("r", encoding="utf-8") as f:
        g_rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(g_rows) == len(SEGMENTS)
    for row, (raw, role, segs, punct), reenc in zip(g_rows, SEGMENTS, reencoded_tokens):
        assert row["raw_ink_token"] == raw
        assert row["token_role"] == role
        assert row["cipher_segmentation"] == "|".join(segs)
        assert row["reencoded_token"] == reenc

    with (HERE / "cat8417_key.tsv").open("r", encoding="utf-8") as f:
        k_rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(k_rows) == 25
    seen_codes = set()
    for row in k_rows:
        c = int(row["cipher_symbol"])
        seen_codes.add(c)
        assert row["plaintext"] == Z139_DEC[str(c)]
        expected_cnt = code_counts.get(c, 0)
        assert int(row["cat8417_count"]) == expected_cnt
        expected_tier = ">=2x" if expected_cnt >= 2 else ("1x" if expected_cnt == 1 else "0x_sibling_only")
        assert row["cat8417_tier"] == expected_tier
    assert seen_codes == set(range(1, 26))

    # 5. Cross-check sibling notice 1890-10-11 (ref_18901011-Z.jpg)
    sib_raw = "".join(SIBLING_18901011_SEGMENTS)
    assert sib_raw == "915d47e1999423c22723e"
    sib_dec = "".join(decode_seg(s, Z139_DEC) for s in SIBLING_18901011_SEGMENTS)
    assert sib_dec == "tadoreettoichrie", f"Unexpected sibling decode: {sib_dec}"
    # Editorial note: 1 dropped cipher token '19' (e) between 22 (h) and 7 (r) -> ch[e]rie

    # 6. Exhaustive shift sweep (25-letter without W, 26-letter with W, direct & reversed)
    body_num_tokens = [s for (_, role, segs, _) in SEGMENTS if role == "body" for s in segs]
    french_hits = []
    for alpha_name, alpha in [("25_no_w", ALPHABET_25), ("26_std", ALPHABET_26)]:
        n = len(alpha)
        for rev_name, a in [("fwd", alpha), ("rev", alpha[::-1])]:
            for shift in range(n):
                s = []
                for tok in body_num_tokens:
                    if tok.isdigit():
                        idx = (int(tok) - 1 + shift) % n
                        s.append(a[idx])
                    else:
                        s.append(tok)
                cand = "".join(s)
                if "vivre" in cand or ("pas" in cand and "sans" in cand and "toi" in cand):
                    french_hits.append((alpha_name, rev_name, shift, cand))
    assert french_hits == [("25_no_w", "fwd", 11, "peuxpasvivresanstoi")], f"Hits: {french_hits}"

    # 7. Verify JSON parity
    vj = json.loads((HERE / "cat8417_verified.json").read_text(encoding="utf-8"))
    assert vj["raw_ink_transcription"] == raw_line
    assert vj["body_cipher_plaintext"] == body_plaintext
    assert vj["attestation_split"]["ge_2x"] == ge2
    assert vj["attestation_split"]["eq_1x"] == eq1
    assert vj["attestation_split"]["unattested_in_target"] == []
    assert vj["forward_reencryption_exact_match"] is True

    print(f"REPLAY OK: {raw_line}")
    print(f"  DECODED BODY : {body_plaintext}")
    print(f"  GROUPS       : {len(SEGMENTS)} total ({len(decoded_body_groups)} body), 11/11 exact forward re-encryption")
    print(f"  ATTESTATION  : 11 codes in target (>=2x: {ge2}, 1x: {eq1}, unattested: 0) + 14 Z139 sibling-only")
    print(f"  LITERALS     : a(2), e(1), v(1) + signature m.")
    print(f"  SHIFT SWEEP  : unique hit -> {french_hits[0]}")
    print(f"  SIBLING 10/11: Z 139. Vais bien. {sib_raw}. -> {sib_dec} (1 dropped 19=e in ch[e]rie)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
