#!/usr/bin/env python3
"""Reproducible replay script for catalogue 11660 (Casa Comum 04504.004.030).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_key(path: Path) -> dict[str, dict[str, str]]:
    rows = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    key: dict[str, dict[str, str]] = {}
    for row in csv.DictReader(rows, delimiter="\t"):
        sym = row["cipher_symbol"].strip()
        if sym in key:
            raise ValueError(f"Duplicate cipher symbol in key TSV: {sym}")
        key[sym] = row
    return key


def load_transcription(path: Path) -> list[dict[str, str]]:
    rows = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(rows, delimiter="\t"))


def replay() -> dict:
    key = load_key(HERE / "key_cat11660.tsv")
    tx = load_transcription(HERE / "transcription_cat11660.tsv")

    lines: dict[str, dict[str, list[str]]] = {}
    strict_counts: Counter[str] = Counter()
    all_counts: Counter[str] = Counter()
    forward_mismatches: list[dict[str, str]] = []

    for row in tx:
        lid = row["line_id"]
        wid = row["word_id"]
        sym = row["raw_symbol"].strip()
        clarity = row["clarity"].strip()
        strict_ch = row["strict_char"].strip()
        expected_plain = row["contextual_char"].strip()

        lines.setdefault(lid, {}).setdefault(wid, [])

        if sym in key and clarity in ("clear", "faint_dot", "repaired_retraced"):
            decoded = key[sym]["plaintext_letter"]
            strict_counts[sym] += 1
            all_counts[sym] += 1
            if strict_ch != decoded:
                forward_mismatches.append({
                    "line_id": lid,
                    "word_id": wid,
                    "pos": row["pos"],
                    "sym": sym,
                    "tsv_strict": strict_ch,
                    "key_decoded": decoded,
                })
            lines[lid][wid].append(decoded)
        else:
            if sym in key:
                all_counts[sym] += 1
            lines[lid][wid].append(strict_ch)

    strict_lines = {
        lid: " ".join("".join(chars) for _, chars in sorted(words.items(), key=lambda kv: int(kv[0])))
        for lid, words in sorted(lines.items(), key=lambda kv: int(kv[0]))
    }

    ctx_words: dict[str, dict[str, list[str]]] = {}
    for row in tx:
        ctx_words.setdefault(row["line_id"], {}).setdefault(row["word_id"], []).append(row["contextual_char"].strip())
    contextual_lines = {
        lid: " ".join("".join(chars) for _, chars in sorted(words.items(), key=lambda kv: int(kv[0])))
        for lid, words in sorted(ctx_words.items(), key=lambda kv: int(kv[0]))
    }

    # Check attestation parity against key_cat11660.tsv
    att_mismatches = []
    zero_occ = []
    multi_att = 0
    singletons = 0
    for sym, meta in key.items():
        actual = all_counts[sym]
        declared = int(meta["attestation_count"])
        if actual != declared:
            att_mismatches.append((sym, declared, actual))
        if actual == 0:
            zero_occ.append(sym)
        elif actual >= 2:
            multi_att += 1
        else:
            singletons += 1

    return {
        "catalogue_id": 11660,
        "cota": "04504.004.030",
        "key_entries_active": len(key),
        "attestation_multi_ge2": multi_att,
        "attestation_singletons_1x": singletons,
        "zero_occurrence_entries": zero_occ,
        "attestation_mismatches": att_mismatches,
        "forward_mismatches": forward_mismatches,
        "total_tokens": len(tx),
        "strict_decoded_lines": strict_lines,
        "contextual_reading_lines": contextual_lines,
    }


def main() -> int:
    res = replay()
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if res["forward_mismatches"] or res["attestation_mismatches"] or res["zero_occurrence_entries"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
