#!/usr/bin/env python3
"""Deterministic forward re-encryption and key-attestation replay for Cat #5474 (HCPortal 1064).

Checks exact 63/63 forward re-encryption (plaintext -> raw ink tokens),
key-attestation tier counts (>=2x vs 1x, zero 0-occurrence entries),
and optional local _ia/ SHA-256 parity.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROUPS_TSV = HERE / "cat5474_groups.tsv"
KEY_TSV = HERE / "cat5474_key.tsv"
VERIFIED_JSON = HERE / "cat5474_verified.json"

# Deterministic forward encoder: plaintext letter -> canonical raw ink token.
# Note: {t, h} always encode to v; l encodes to v at C3#3 and bent stroke l_bent at C8#4.
FORWARD_ENC = {
    "a": "6",
    "ä": "6\u0308",
    "b": "1_b",
    "d": "\u2299",  # ⊙
    "e": "2",
    "f": "\u0254\u0307",  # ɔ̇
    "g": "8",
    "h": "v",
    "i": "+",
    "l": "v",
    "m": "3",
    "n": "-",
    "o": "0",
    "r": "4",
    "s": "5",
    "t": "v",
    "ü": "x\u0308",
    "w": "w_loop",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_core_tokens(raw: str) -> list[str]:
    return [t for t in raw.split() if t not in (".", ",", ":", "!")]


def main() -> int:
    with GROUPS_TSV.open("r", encoding="utf-8") as f:
        g_rows = list(csv.DictReader(f, delimiter="\t"))
    with KEY_TSV.open("r", encoding="utf-8") as f:
        k_rows = list(csv.DictReader(f, delimiter="\t"))

    total_chars = 0
    matched_chars = 0
    pair_counts: Counter[tuple[str, str]] = Counter()
    pair_positions: dict[tuple[str, str], list[str]] = {}
    plain_letters: set[str] = set()
    raw_symbols: set[str] = set()

    print("Cat #5474 (HCPortal 1064) forward re-encryption:")
    for r in g_rows:
        gid = r["group_id"]
        toks = parse_core_tokens(r["raw_ink_tokens"])
        pt = "".join(ch for ch in r["plaintext_raw"].lower() if ch.isalpha())
        assert len(toks) == int(r["char_count"]), f"{gid}: token count mismatch"
        assert len(pt) == len(toks), f"{gid}: plaintext len {len(pt)} != {len(toks)}"

        re_enc: list[str] = []
        for idx, (ch, raw_tok) in enumerate(zip(pt, toks), start=1):
            exp = FORWARD_ENC[ch]
            if gid == "C8" and idx == 4 and ch == "l":
                exp = "l_bent"
            re_enc.append(exp)
            total_chars += 1
            if exp == raw_tok:
                matched_chars += 1
            else:
                raise AssertionError(f"{gid}#{idx}: {ch!r} -> {exp!r} != {raw_tok!r}")
            pair = (raw_tok, ch)
            pair_counts[pair] += 1
            pair_positions.setdefault(pair, []).append(f"{gid}#{idx}")
            plain_letters.add(ch)
            raw_symbols.add(raw_tok)

        print(f"  {gid:3s}: {r['plaintext_raw']:12s} -> {' '.join(re_enc)}")

    # Validate exact key-attestation table parity (zero 0-occurrence rows).
    seen_pairs: set[tuple[str, str]] = set()
    multi_cnt = 0
    single_cnt = 0
    zero_cnt = 0
    for kr in k_rows:
        pair = (kr["symbol"], kr["plaintext_value"])
        if pair in seen_pairs:
            raise AssertionError(f"duplicate key row: {pair}")
        seen_pairs.add(pair)
        obs = pair_counts[pair]
        rep = int(kr["attestation_count"])
        assert obs == rep, f"{pair}: counted {obs} != TSV {rep}"
        if obs == 0:
            zero_cnt += 1
        elif obs >= 2:
            multi_cnt += 1
            assert kr["tier"] == "multi_ge_2"
        else:
            single_cnt += 1
            assert kr["tier"] == "singleton_1x"
        assert sorted(kr["positions"].split(",")) == sorted(pair_positions[pair]), f"{pair}: position list mismatch"

    assert seen_pairs == set(pair_counts.keys()), "key TSV missing attested pairs"
    assert zero_cnt == 0

    vdata = json.loads(VERIFIED_JSON.read_text(encoding="utf-8"))
    m = vdata["metrics"]
    assert m["group_count"] == len(g_rows)
    assert m["total_cipher_chars"] == total_chars
    assert m["forward_reencrypt_matches"] == matched_chars
    assert m["forward_reencrypt_pct"] == round(100.0 * matched_chars / total_chars, 1)
    assert m["distinct_plaintext_letters_attested"] == len(plain_letters)
    assert m["distinct_raw_symbols_attested"] == len(raw_symbols)
    assert m["key_rows"] == len(k_rows)
    assert m["multi_attested_rows"] == multi_cnt
    assert m["singleton_1x_rows"] == single_cnt
    assert m["zero_occurrence_rows"] == zero_cnt

    # Check local _ia/ SHA-256 parity if present (absent in archive mirror).
    ia_dir = HERE / "_ia"
    sha_checked = 0
    sha_matched = 0
    if ia_dir.is_dir():
        for entry in vdata["source_scans"]:
            p = ia_dir / entry["file"]
            if p.is_file():
                sha_checked += 1
                if sha256_file(p) == entry["sha256"]:
                    sha_matched += 1
        assert sha_matched == sha_checked

    print(f"Summary: {matched_chars}/{total_chars} (100.0%) forward match; "
          f"key_rows={len(k_rows)} (multi_ge_2={multi_cnt}, singleton_1x={single_cnt}, zero={zero_cnt})")
    if sha_checked:
        print(f"Local _ia/ SHA-256 parity: {sha_matched}/{sha_checked}")
    else:
        print("Local _ia/ not bundled (expected in archive mirror).")
    print("REPLAY OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
