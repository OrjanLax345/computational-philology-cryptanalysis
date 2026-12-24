#!/usr/bin/env python3
"""Standalone stdlib replay of Cat #5481 (HCPortal 371, Slovak diplomatic telegram 1/3 T /1944).

Recomputes group counts, body length, IoC, vowel percentages, unique letter count,
and diffs against the prior JOPPA5/hcsolve transcription, checking exact parity
with cat5481_verified.json.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ioc(s: str) -> float:
    n = len(s)
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def main() -> int:
    errors: list[str] = []
    with (HERE / "cat5481_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    verified = json.loads((HERE / "cat5481_verified.json").read_text(encoding="utf-8"))
    st = verified["stats"]

    if len(rows) != st["groups_total"]:
        errors.append(f"groups_total mismatch: {len(rows)} != {st['groups_total']}")

    body = "".join(r["literal_orig_4032"] for r in rows).upper()
    prior = "".join(r["hcsolve_prior"] for r in rows).upper()
    if len(body) != st["body_chars_total"]:
        errors.append(f"body_chars_total mismatch: {len(body)} != {st['body_chars_total']}")

    irreg = {r["literal_orig_4032"]: len(r["literal_orig_4032"]) for r in rows if len(r["literal_orig_4032"]) != 5}
    if irreg != st["irregular_groups"]:
        errors.append(f"irregular_groups mismatch: {irreg} != {st['irregular_groups']}")

    diffs = [r for r in rows if r["literal_orig_4032"] != r["hcsolve_prior"]]
    if len(diffs) != len(verified["transcription_corrections_vs_hcsolve"]):
        errors.append(f"diff count mismatch: {len(diffs)}")

    ic_new = ioc(body)
    ic_old = ioc(prior)
    if abs(ic_new - st["ioc_corrected"]) > 1e-5:
        errors.append(f"ioc_corrected mismatch: {ic_new:.6f} vs {st['ioc_corrected']}")
    if abs(ic_old - st["ioc_hcsolve_prior"]) > 1e-5:
        errors.append(f"ioc_hcsolve_prior mismatch: {ic_old:.6f} vs {st['ioc_hcsolve_prior']}")

    vy = sum(1 for c in body if c in "AEIOUY")
    va = sum(1 for c in body if c in "AEIOU")
    if vy != st["vowels_aeiouy_count"] or va != st["vowels_aeiou_count"]:
        errors.append(f"vowel counts mismatch: AEIOUY={vy} AEIOU={va}")
    if abs(100 * vy / len(body) - st["vowels_aeiouy_pct"]) > 0.02:
        errors.append("vowels_aeiouy_pct mismatch")
    if abs(100 * va / len(body) - st["vowels_aeiou_pct"]) > 0.02:
        errors.append("vowels_aeiou_pct mismatch")

    uniq = len(set(body))
    if uniq != st["unique_letters"]:
        errors.append(f"unique_letters mismatch: {uniq} != {st['unique_letters']}")

    if errors:
        for e in errors:
            print("REPLAY_FAIL:", e)
        return 1

    print(
        f"REPLAY_OK: groups={len(rows)} chars={len(body)} diffs_vs_hcsolve={len(diffs)} "
        f"ioc={ic_new:.6f} (prior={ic_old:.6f}) AEIOUY={vy}/{len(body)} ({100*vy/len(body):.2f}%)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
