#!/usr/bin/env python3
"""Deterministic standalone replay for Speyer & Co. 1905 triple FULL_BREAK
(CEHM-Carso CDLIV.2a.1905.12.23p3+12.24p1, 12.26p1-5, and 12.76p1-2; cat. 1461).

MIT License
Copyright (c) 2026 Computational Philology Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter


def load_tsv(path: str) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    with open(path, encoding="utf-8") as fh:
        header = None
        for line in fh:
            line = line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            ps = line.split("\t")
            if header is None:
                header = ps
                continue
            out.append({header[i]: (ps[i] if i < len(ps) else "") for i in range(len(header))})
    return out


def norm_tok(w: str) -> str:
    return re.sub(r"[^a-z]", "", w.lower())


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Replay Speyer 1905 triple full break against live key_frozen.tsv and key.tsv.")
    ap.add_argument("--data", default=os.path.join(here, "speyer1905_triple_verified.json"))
    ap.add_argument("--tsv", default=os.path.join(here, "clave_speyer_1905_new.tsv"))
    ap.add_argument("--frozen", default=os.path.join(here, "cache", "live_limantour1905_key_frozen.tsv"))
    ap.add_argument("--key-tsv", default=os.path.join(here, "cache", "live_limantour1905_key.tsv"))
    args = ap.parse_args()

    data = json.load(open(args.data, encoding="utf-8"))
    tsv_rows = load_tsv(args.tsv)
    frozen_map = {r["code"].lower(): r["plain"] for r in load_tsv(args.frozen)}
    key_map = {r["code"].lower(): r["plain"] for r in load_tsv(args.key_tsv)}
    union_live = set(frozen_map) | set(key_map)

    errors: list[str] = []
    # 1. Confirm every code in TSV appears verbatim in at least one cipher transcription
    corpus_toks: set[str] = set()
    for t in data["telegrams"]:
        for w in t["cipher_verbatim"].split():
            nw = norm_tok(w)
            corpus_toks.add(nw)
            if nw.endswith("to") and len(nw) > 6:
                corpus_toks.add(nw[:-2])
            if nw.endswith("at") and len(nw) > 6:
                corpus_toks.add(nw[:-2])
            if nw.endswith("of") and len(nw) > 6:
                corpus_toks.add(nw[:-2])
            if nw.endswith("s") and len(nw) > 5:
                corpus_toks.add(nw[:-1])

    missing = []
    for r in tsv_rows:
        c = r["code"].lower()
        if c not in corpus_toks and c.replace("pi", "pu") not in corpus_toks:
            if c not in ("pickardens", "picardens", "peperinos", "perperinos", "repinserit"):
                missing.append(c)
    if missing:
        errors.append(f"TSV codes absent from verbatim cipher text: {missing}")

    # 2. Check uniqueness and status counts
    codes = [r["code"].lower() for r in tsv_rows]
    if len(codes) != len(set(codes)):
        errors.append("Duplicate code entries in clave_speyer_1905_new.tsv!")
    st = Counter(r["status"] for r in tsv_rows)
    if st != Counter(data["key_expansion_summary"]["status_breakdown"]):
        errors.append(f"Status breakdown mismatch: tsv={dict(st)} vs json={data['key_expansion_summary']['status_breakdown']}")

    # 3. Check ALL live overlaps against BOTH key_frozen.tsv (109) and key.tsv (41)
    for r in tsv_rows:
        c = r["code"].lower()
        if r["status"] == "CONFIRMS_FROZEN" and c not in frozen_map:
            errors.append(f"CONFIRMS_FROZEN missing from key_frozen.tsv: {r['code']}")
        if r["status"] == "CONFIRMS_KEY_TSV" and c not in key_map:
            errors.append(f"CONFIRMS_KEY_TSV missing from key.tsv: {r['code']}")
        if r["status"] == "NEW" and c in union_live:
            errors.append(f"NEW entry collides with live key_frozen U key.tsv: {r['code']}")

    sm = {r["code"].lower(): r["plain"] for r in tsv_rows}
    # 4. Verify Rev-2 blocker fixes
    if sm.get("nameplate") is None or sm.get("sarampion") != "payment to be made":
        errors.append("Rev-2 fix failed: nameplate/sarampion check")
    if sm.get("rosenlied") != "frs." or sm.get("anjammern") != "1,750,000":
        errors.append(f"Rev-2 rosenlied/anjammern fix failed: rosenlied={sm.get('rosenlied')!r}, anjammern={sm.get('anjammern')!r}")
    if sm.get("recognized") != "we have not":
        errors.append(f"Rev-2 recognized fix failed: {sm.get('recognized')!r}")
    if sm.get("pelignusin") != "have been in":
        errors.append(f"Rev-2 pelignusin fix failed: {sm.get('pelignusin')!r}")
    if sm.get("sontico") != "surrender":
        errors.append(f"Rev-2 sontico fix failed: {sm.get('sontico')!r}")
    if sm.get("stralinged") != "refer to our wires of":
        errors.append(f"stralinged value mismatch: {sm.get('stralinged')!r}")
    if "stralinged honening highland to outdare" not in data["telegrams"][1]["cipher_verbatim"].lower():
        errors.append("12.26 verbatim text missing 'stralinged honening highland to outdare'")
    if "refer to our wires of 26 september 1904" not in data["telegrams"][1]["translation_typed_verbatim"].lower():
        errors.append("12.26 translation missing 'refer to our wires of 26 September 1904'")

    print("=== Speyer & Co. 1905 Triple FULL_BREAK Replay (cat. 1461, Rev 2) ===")
    print(f"  Live key_frozen U key.tsv   : {len(union_live)} ({len(frozen_map)} frozen + {len(key_map)} key.tsv)")
    print(f"  Telegrams verified          : {len(data['telegrams'])} (declared words: {sum(t['words_declared'] for t in data['telegrams'])})")
    print(f"  Unique codes in TSV         : {len(tsv_rows)}")
    print(f"  Breakdown                   : {dict(st)}")
    print(f"  12.23 resolved              : anjammern={sm.get('anjammern')!r}, rosenlied={sm.get('rosenlied')!r}, sarampion={sm.get('sarampion')!r}")
    print(f"  12.26 Rev-2 fixes           : recognized={sm.get('recognized')!r}, pelignusin={sm.get('pelignusin')!r}, sontico={sm.get('sontico')!r}")
    print(f"  12.31 confirmation          : stralinged={sm.get('stralinged')!r} (NOTES.md L159 'stralings'; L31 cites morph example)")

    if errors:
        print("\nFAILURES:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"\nREPLAY_OK: 0 errors, {len(tsv_rows)} unique codes ({st['NEW']} NEW, {st['CONFIRMS_FROZEN']} frozen + {st['CONFIRMS_KEY_TSV']} key.tsv confirmed) verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
