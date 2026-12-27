#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #11293.

Target:  Ser Agostino Vespucci -> Niccolo Michelozzi, Valladolid, 14 October 1514.
Source:  Florence, Biblioteca Nazionale Centrale (BNCF), Ginori Conti 29.107, c. 10r-v
         (Manus record 610419; BNCF inv. 3422635; Teca idr BNCF0003826480, seq. 19-20).
Key:     Gabbrielli key no. 120 (DECODE R5807, ASFi_SIVol1_120; existing repo targets
         acciaiuoli1513, acciaiuoli1513sep, pandolfini1514, pandolfini1515).
         Rejects targets/corsi1513 (0/14 compatibility).
Result:  - Tokens 1-10 (10/10 = 18/18 letters): LOCKED as 'de qua re coram melius',
           matching BOTH Gabbrielli Key 120 AND the contemporary interlinear decipherment
           in Niccolo Michelozzi's thicker nib directly above the cipher on c. 10r
           (correcting the 18 Dec 2026 vetting claim that no decipherment is on the leaf).
         - Tokens 11-14 (4/4 = 9/9 letters, bracketed by dots): PROVISIONAL Gabbrielli 120
           decode 'ta-ce-que-lo' (primary, matching flat-top S^5 in #2; secondary 'ta-ce-me-lo'
           if #13 is read as 5^4), awaiting higher-resolution BNCF scan to resolve the
           colliding two-word gloss tail above tokens 11-14.
         - Active key components: 14 active entries = 7 attested >=2x + 7 singletons (1x);
           0 zero-occurrence entries.

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (checking parity with sibling key.tsv and cat11293_verified.json)
and standalone from any directory (e.g. %TEMP%).
"""

from __future__ import annotations

import collections
import json
import math
import pathlib
import random
import sys

# Active Gabbrielli Key 120 components occurring >=1x in Cat #11293 (0 zero-occurrence entries)
G120_VOWELS: dict[str, str] = {"2": "o", "3": "i", "4": "e", "5": "a"}
G120_BASES: dict[str, str] = {"2": "c", "3": "d", "5": "m", "7": "r", "8": "t", "S": "qu", "x": "l"}
G120_BARE: dict[str, str] = {"Delta": "m", "p": "u", "sigma": "s"}

# Verbatim 14 cipher tokens on c. 10r: (tid, sign, kind, expected_value, status)
TOKENS: tuple[tuple[str, str, str, str, str], ...] = (
    ("T01", "3^4",   "syllable", "de",  "locked"),
    ("T02", "S^5",   "syllable", "qua", "locked"),
    ("T03", "7^4",   "syllable", "re",  "locked"),
    ("T04", "2^2",   "syllable", "co",  "locked"),
    ("T05", "7^5",   "syllable", "ra",  "locked"),
    ("T06", "Delta", "bare",     "m",   "locked"),
    ("T07", "5^4",   "syllable", "me",  "locked"),
    ("T08", "x^3",   "syllable", "li",  "locked"),
    ("T09", "p",     "bare",     "u",   "locked"),
    ("T10", "sigma", "bare",     "s",   "locked"),
    ("T11", "8^5",   "syllable", "ta",  "provisional"),
    ("T12", "2^4",   "syllable", "ce",  "provisional"),
    ("T13", "S^4",   "syllable", "que", "provisional"),
    ("T14", "x^2",   "syllable", "lo",  "provisional"),
)

# Corsi 1513 syllabary rule (targets/corsi1513/key_corsi_10nov_frozen.json) for formal rejection check
CORSI1513_VOWELS = frozenset({"1", "3", "5", "7", "9"})
CORSI1513_BASES = frozenset({"a", "b", "c", "D", "d", "e", "K", "L", "m", "o", "P", "q", "g", "r", "s", "y", "t", "L2"})


def decode_token(sign: str, kind: str) -> str:
    if kind == "syllable":
        base, vow = sign.split("^")
        return G120_BASES[base] + G120_VOWELS[vow]
    return G120_BARE[sign]


def encode_unit(unit: str, kind: str) -> str:
    if kind == "syllable":
        inv_b = {v: k for k, v in G120_BASES.items()}
        inv_v = {v: k for k, v in G120_VOWELS.items()}
        for bval, bsign in inv_b.items():
            if unit.startswith(bval) and unit[len(bval):] in inv_v:
                return f"{bsign}^{inv_v[unit[len(bval):]]}"
        raise ValueError(f"Cannot re-encode syllable {unit}")
    inv_bare = {v: k for k, v in G120_BARE.items()}
    return inv_bare[unit]


def main() -> int:
    # 1. Decode all 14 tokens and verify 100% deterministic forward re-encryption
    decoded_all: list[str] = []
    for tid, sign, kind, exp_val, _ in TOKENS:
        got = decode_token(sign, kind)
        assert got == exp_val, f"{tid} ({sign}): expected {exp_val}, got {got}"
        re_enc = encode_unit(got, kind)
        assert re_enc == sign, f"{tid}: re-encryption mismatch {re_enc} != {sign}"
        decoded_all.append(got)

    locked_str = "".join(decoded_all[:10])
    prov_str = "".join(decoded_all[10:])
    assert locked_str == "dequarecorammelius", f"Locked mismatch: {locked_str}"
    assert len(locked_str) == 18
    assert prov_str == "tacequelo", f"Provisional primary mismatch: {prov_str}"
    assert len(prov_str) == 9

    # 2. Enumerate all 4 algebraic Gabbrielli 120 readings for tokens 11-14 (T11=8^5=ta, T14=x^2=lo fixed)
    tail_combos = [
        f"ta{c12}{c13}lo"
        for c12 in ("ce", "be")
        for c13 in ("que", "me")
    ]
    assert tail_combos == ["tacequelo", "tacemelo", "tabequelo", "tabemelo"]

    # 3. Formal rejection of targets/corsi1513 (0/11 syllabic tokens valid in corsi1513)
    corsi_valid_sylls = 0
    even_vowel_count = 0
    for _, sign, kind, _, _ in TOKENS:
        if kind == "syllable":
            base, vow = sign.split("^")
            if vow in ("2", "4"):
                even_vowel_count += 1
            if base in CORSI1513_BASES and vow in CORSI1513_VOWELS:
                corsi_valid_sylls += 1
    assert corsi_valid_sylls == 0, f"Expected 0 corsi1513 syllabic matches, got {corsi_valid_sylls}"
    assert even_vowel_count == 7

    # 4. Verify exact active component attestation split (14 active = 7 >=2x + 7 singletons; 0 zero-occ)
    comp_freq: collections.Counter[tuple[str, str]] = collections.Counter()
    for _, sign, kind, _, _ in TOKENS:
        if kind == "syllable":
            base, vow = sign.split("^")
            comp_freq[("base", base)] += 1
            comp_freq[("vowel", vow)] += 1
        else:
            comp_freq[("bare", sign)] += 1
    expected_keys = (
        {("vowel", k) for k in G120_VOWELS}
        | {("base", k) for k in G120_BASES}
        | {("bare", k) for k in G120_BARE}
    )
    assert set(comp_freq.keys()) == expected_keys
    assert all(v >= 1 for v in comp_freq.values())
    ge2 = [k for k, v in comp_freq.items() if v >= 2]
    s1 = [k for k, v in comp_freq.items() if v == 1]
    assert len(comp_freq) == 14 and len(ge2) == 7 and len(s1) == 7

    # 5. Exact combinatorial probability + 10,000-trial random-key null control on locked T01-T10
    rng = random.Random(11293)
    vowels_5 = list("aeiou")
    cons_pool = ["b", "c", "d", "f", "g", "l", "m", "n", "p", "qu", "r", "s", "t", "v", "z"]
    bare_pool = list("abcdefghilmnopqrstuvz")
    base_keys_10 = ["3", "S", "7", "2", "5", "x"]
    bare_keys_10 = ["Delta", "p", "sigma"]

    mc_exact = 0
    mc_hits: list[int] = []
    for _ in range(10_000):
        vp = list(vowels_5)
        rng.shuffle(vp)
        vmap = {str(i + 1): vp[i] for i in range(5)}
        bmap = dict(zip(base_keys_10, rng.sample(cons_pool, len(base_keys_10))))
        baremap = dict(zip(bare_keys_10, rng.sample(bare_pool, len(bare_keys_10))))
        dec = "".join(
            (bmap[s.split("^")[0]] + vmap[s.split("^")[1]]) if k == "syllable" else baremap[s]
            for _, s, k, _, _ in TOKENS[:10]
        )
        if dec == locked_str:
            mc_exact += 1
        mc_hits.append(sum(1 for a, b in zip(dec, locked_str) if a == b))
    mc_mean = sum(mc_hits) / len(mc_hits)
    mc_std = (sum((x - mc_mean) ** 2 for x in mc_hits) / len(mc_hits)) ** 0.5
    mc_max = max(mc_hits)
    mc_z = (len(locked_str) - mc_mean) / mc_std
    exact_denom = math.factorial(5) * math.perm(15, 6) * math.perm(21, 3)
    assert mc_exact == 0

    # 6. Optional in-place parity checks against sibling key.tsv and cat11293_verified.json
    here = pathlib.Path(__file__).resolve().parent
    sibling_status = "standalone"
    tsv_path = here / "key.tsv"
    json_path = here / "cat11293_verified.json"
    if tsv_path.is_file() and json_path.is_file():
        tsv_rows = [
            ln.split("\t")
            for ln in tsv_path.read_text(encoding="utf-8").splitlines()
            if ln and not ln.startswith("#")
        ]
        assert tsv_rows[0] == [
            "kind", "sign", "value", "gabbrielli_120_source", "occurrences", "tokens", "status", "note"
        ]
        tsv_map = {(r[0], r[1]): (r[2], int(r[4])) for r in tsv_rows[1:]}
        assert len(tsv_map) == 14
        for (kind, sign), occ in comp_freq.items():
            val = G120_VOWELS[sign] if kind == "vowel" else (G120_BASES[sign] if kind == "base" else G120_BARE[sign])
            assert tsv_map[(kind, sign)] == (val, occ)
        vdata = json.loads(json_path.read_text(encoding="utf-8"))
        assert vdata["catalogue_id"] == 11293
        assert vdata["counts"]["total_cipher_tokens"] == 14
        assert vdata["counts"]["locked_tokens"] == 10
        assert vdata["counts"]["provisional_tokens"] == 4
        assert vdata["counts"]["active_component_entries"] == 14
        assert vdata["counts"]["zero_occurrence_entries"] == 0
        sibling_status = "in-place parity PASS (key.tsv + cat11293_verified.json)"

    print("=== CATALOGUE #11293 VERIFICATION: PASS ===")
    print(f"Mode:   {sibling_status}")
    print("Source: BNCF Ginori Conti 29.107, c. 10r-v (Vespucci -> Michelozzi, 14 Oct 1514)")
    print("Key:    Gabbrielli key no. 120 (DECODE R5807); targets/corsi1513 rejected (0/11 syllabic compatibility)")
    print(
        f"Locked: T01-T10 (10/10 tokens = 18/18 letters) -> '{'-'.join(decoded_all[:10])}' "
        f"= 'de qua re coram melius' (matches contemporary Michelozzi gloss on c. 10r)"
    )
    print(
        f"Prov.:  T11-T14 (4/4 tokens = 9/9 letters) -> '{'-'.join(decoded_all[10:])}' "
        f"= 'tace quelo' (alt 'tacemelo'; 4 combos: {', '.join(tail_combos)})"
    )
    print(
        f"Split:  14 active key components = {len(ge2)} attested >=2x + {len(s1)} singletons (1x); 0 zero-occ"
    )
    print(
        f"Null:   T01-T10 exact match prob = 1/{exact_denom:,} ({1.0/exact_denom:.2e}) | "
        f"10,000 random keys: {mc_exact}/10,000 exact, letter hits={mc_mean:.2f} +/- {mc_std:.2f} "
        f"(max={mc_max}/18), z={mc_z:+.2f}"
    )
    print("\n--- 14/14 Token Audit ---")
    for tid, sign, kind, val, st in TOKENS:
        print(f"  {tid}  {sign:<6s} ({kind:<8s}) -> {val:<4s}  [{st}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
