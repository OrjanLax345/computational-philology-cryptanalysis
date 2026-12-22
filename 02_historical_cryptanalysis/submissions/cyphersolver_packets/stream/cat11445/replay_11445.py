#!/usr/bin/env python3
"""Reproducible replay script for catalogue #11445 (CDLIV.2a.1910.28.13).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    data = json.loads((HERE / "verified_11445.json").read_text(encoding="utf-8"))
    addr = data["address_tokens"]
    body = data["body_tokens_raw"]
    assert len(addr) + len(body) == data["word_count_header"] == 57, "Word count mismatch"

    lex = data["strict_lexicon_11445"]
    tokens = data["forwarded_tokens_split"]
    code_occs = [t for t in tokens if t["kind"] == "code"]
    dec_occs = [t for t in code_occs if t["token"] in lex]
    undec_occs = [t for t in code_occs if t["token"] not in lex]

    st = data["stats"]
    assert len(code_occs) == st["code_occurrences_total"]
    assert len(dec_occs) == st["code_occurrences_decoded_strict"]
    assert len(undec_occs) == st["code_occurrences_undecoded"]

    uniq_codes = sorted({t["token"] for t in code_occs})
    uniq_dec = sorted({t["token"] for t in dec_occs})
    uniq_undec = sorted({t["token"] for t in undec_occs})
    assert uniq_codes == sorted(uniq_dec + uniq_undec)
    assert len(uniq_codes) == st["unique_codewords_total"]
    assert len(uniq_dec) == st["unique_codewords_decoded_strict"]
    assert len(uniq_undec) == st["unique_codewords_undecoded"]

    parts = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        tok = t["token"]
        if t["kind"] == "code":
            if tok == "MESMERIC" and i + 1 < len(tokens) and tokens[i + 1]["token"] == "MYSIARUM":
                parts.append("[MESMERIC MYSIARUM: will have to go into liquidation]")
                i += 2
                continue
            if tok in lex:
                parts.append(f"[{tok}: {lex[tok]['gloss']}]")
            else:
                parts.append(f"[{tok}: UNDECODED]")
        elif t["kind"] == "punct":
            parts.append(".")
        elif t["kind"] == "plain_en_suffix":
            parts[-1] = parts[-1] + "'s"
        else:
            parts.append(tok.lower() if tok != "JUSTICIA" else "Justicia")
        i += 1
    rebuilt = " ".join(parts).replace(" .", ".")
    assert rebuilt == data["strict_decode_text"], "Strict decode mismatch"

    tsv_lines = [
        ln for ln in (HERE / "codebook_delta_11445.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    assert len(rows) == st["tsv_total_rows"]
    tsv_map = {r["code"].lower(): r for r in rows}
    for c in uniq_dec:
        assert c.lower() in tsv_map and tsv_map[c.lower()]["plain"] != "UNDECODED", f"Missing decoded {c}"
    for c in uniq_undec:
        assert c.lower() in tsv_map and tsv_map[c.lower()]["plain"] == "UNDECODED", f"Missing undecoded {c}"

    print(f"REPLAY OK: cat #11445 | 57/57 header words | "
          f"occ {len(dec_occs)}/{len(code_occs)} ({st['code_occurrence_coverage_pct']}%) | "
          f"uniq {len(uniq_dec)}/{len(uniq_codes)} ({st['unique_codeword_coverage_pct']}%)")
    print("STRICT_DECODE:", rebuilt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
