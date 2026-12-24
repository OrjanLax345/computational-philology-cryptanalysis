#!/usr/bin/env python3
"""Deterministic replay of codebook decoding and counts for Cat #11484."""
from __future__ import annotations

import csv
import json
from pathlib import Path


def load_key(tsv_path: Path) -> tuple[dict[int, str], dict[int, str]]:
    tb: dict[int, str] = {}
    p38: dict[int, str] = {}
    lines = [ln for ln in tsv_path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    reader = csv.DictReader(lines, delimiter="\t")
    for row in reader:
        code = int(row["code"])
        if row["source"] == "trevino1878b":
            tb[code] = row["value"]
        elif row["source"] == "p39_p38_alignment":
            p38[code] = row["value"]
    return tb, p38


def compute_metrics(data: dict, tb: dict[int, str], p38: dict[int, str]) -> dict:
    tgs = data["telegrams"]
    all_codes = (
        tgs["p36_mier_y_teran"]["numeric_codes"]
        + tgs["p39_flores"]["numeric_codes"]
        + tgs["p42_lopez"]["numeric_codes"]
    )
    all_markers = (
        tgs["p36_mier_y_teran"]["verb_ending_markers"]
        + tgs["p39_flores"]["verb_ending_markers"]
        + tgs["p42_lopez"]["verb_ending_markers"]
    )
    used_tb = {c for c in all_codes if c in tb}
    used_p38 = {c for c in all_codes if c in p38}
    unused = (set(tb.keys()) | set(p38.keys())) - (used_tb | used_p38)
    assert not unused, f"Unused key entries found: {sorted(unused)}"
    return {
        "numeric_code_tokens_total": len(all_codes),
        "verb_ending_markers_total": len(all_markers),
        "trevino1878b_exact_token_hits": sum(1 for c in all_codes if c in tb),
        "p38_aligned_word_tokens": sum(1 for c in all_codes if c in p38),
        "attested_key_rows": len(tb) + len(p38),
        "unused_key_rows": len(unused),
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    data = json.loads((here / "cat11484_verified.json").read_text(encoding="utf-8"))
    tb, p38 = load_key(here / "cat11484_key.tsv")
    metrics = compute_metrics(data, tb, p38)
    print(json.dumps(metrics, indent=2))
    assert metrics == data["metrics"], f"Metrics mismatch: {metrics} != {data['metrics']}"

    # Verify multi-syllable Spanish breaks verbatim
    assert "".join(tb[c] for c in [101, 155, 261, 110]) == "palacios"
    assert "".join(tb[c] for c in [203, 75, 251]) == "hasido"
    assert "".join(tb[c] for c in [154, 75, 155]) == "lesila"
    assert [tb[c] for c in [257, 251, 252]] == ["cu", "do", "di"]
    print("REPLAY OK: Cat #11484 codebook mappings and metrics reproduce exactly.")


if __name__ == "__main__":
    main()
