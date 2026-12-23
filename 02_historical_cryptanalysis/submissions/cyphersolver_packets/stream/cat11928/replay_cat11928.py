#!/usr/bin/env python3
"""Deterministic replay and quantitative verification for cat11928 (Bauman 1937, pp. 55-56).

Read-only by default; pass --write to regenerate verified_cat11928.json,
cat11928_key.tsv, and cat11928_words.tsv.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
IA_DIR = BASE_DIR / "_ia"

GROUPS = [
    (
        "G1",
        "p56",
        "9.5.5.5.2.53.1.15.5.",
        [9, 5, 5, 5, 2, 53, 1, 15, 5],
        "от",
        "genitive",
        "OCR printed colon after the 3rd '5' (4th token) ('9.5.5.5:2.53.1.15.5.'); high-res scan clearly shows period '.'. Triple '5.5.5' and value '53' rule out simple 1-to-1 Russian alphabet substitution. Alt missing-dot split: [9,5,5,5,2,5,3,1,15,5] (10 tokens, still triple '5').",
    ),
    (
        "G2",
        "p56",
        "4.17.45.41.48.1",
        [4, 17, 45, 41, 48, 1],
        "с",
        "instrumental",
        "No trailing period before '(шифр не разобран)'. Values 45, 41, 48 exceed all Russian alphabets (31-35). Alt missing-dot split: [4,17,4,5,4,1,4,8,1] (9 tokens, '4' at positions 0,2,4,6).",
    ),
    (
        "G3",
        "p56",
        "15.4.6.3.16.6.4.18.15.1.4.13.14.6",
        [15, 4, 6, 3, 16, 6, 4, 18, 15, 1, 4, 13, 14, 6],
        "с",
        "instrumental",
        "No trailing period before '(шифр не разобран)'. All 14 integers lie strictly in 1..18; pattern ABCDECBFAGBHIC (pos 0==8, 1==6==10, 2==5==13).",
    ),
]

ARCHIVE_FILES = [
    ("p55_leaf0062.jpg", "Internet Archive Bauman (1937) printed p. 55 (leaf 0062, 1600x2521)"),
    ("p56_leaf0063.jpg", "Internet Archive Bauman (1937) printed p. 56 (leaf 0063, 1600x2521) — contains all 3 cipher groups"),
    ("p57_leaf0064.jpg", "Internet Archive Bauman (1937) printed p. 57 (leaf 0064, 1600x2521)"),
]

ALPHAS = {
    "ru31": "абвгдежзийклмнопрстуфхцчшщыьэюя",
    "ru32": "абвгдежзийклмнопрстуфхцчшщъыьэюя",
    "ru33": "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
    "ru35": "абвгдежзиiклмнопрстуфхцчшщъыьѣэюяѳѵ",
}
for _name, _al in ALPHAS.items():
    assert len(_al) == int(_name[2:]), f"{_name} length {len(_al)} != {int(_name[2:])}"
VOWELS = set("аеёиоуыэюяѣi")
RARE = set("фщъьэюёѳѵ")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pattern_of(seq: list[int]) -> str:
    m: dict[int, str] = {}
    return "".join(m.setdefault(x, chr(65 + len(m))) for x in seq)


def ic_of(seq: list[int]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def score_ru(s: str) -> float:
    sc = 0.0
    vr = sum(1 for c in s if c in VOWELS) / len(s)
    sc += 3.0 if 0.30 <= vr <= 0.55 else -10.0 * abs(vr - 0.42)
    cvs = "".join("V" if c in VOWELS else "C" for c in s)
    if "VVV" in cvs:
        sc -= 5.0
    if "CCCC" in cvs:
        sc -= 4.0
    if s[0] in "ъьы":
        sc -= 6.0
    sc -= 1.5 * sum(1 for c in s if c in RARE)
    if s.endswith(("ом", "ем", "ым", "им", "ой", "ей", "ами", "ями", "ми")):
        sc += 5.0
    elif s.endswith(("о", "е", "а", "у", "и", "ы", "ь", "м", "й")):
        sc += 1.0
    return sc


def run_sweeps() -> list[dict]:
    g3 = GROUPS[2][3]
    al32 = ALPHAS["ru32"]

    # 1. Caesar forward & reversed on G3 (ru32)
    caesar_fwd_hits = sum(
        1 for sh in range(32)
        if score_ru("".join(al32[(x - 1 + sh) % 32] for x in g3)) >= 6.0
    )
    caesar_rev_hits = sum(
        1 for sh in range(32)
        if score_ru("".join(al32[(sh - (x - 1)) % 32] for x in g3)) >= 6.0
    )

    # 2. Affine (a*x+b) mod N across ru31, ru32, ru33, ru35
    affine_tested = 0
    affine_hits = 0
    for al in ALPHAS.values():
        N = len(al)
        for a in range(1, N):
            if math.gcd(a, N) != 1:
                continue
            for b in range(N):
                affine_tested += 1
                s = "".join(al[(a * (x - 1) + b) % N] for x in g3)
                if score_ru(s) >= 6.0:
                    affine_hits += 1

    # 3. Progressive linear shifts (x - 1 + k*i + b) mod 32 for k in {-3,-2,-1,1,2,3}
    prog_tested = 0
    prog_hits = 0
    for k in (-3, -2, -1, 1, 2, 3):
        for b in range(32):
            prog_tested += 1
            s = "".join(al32[(x - 1 + k * i + b) % 32] for i, x in enumerate(g3))
            vr = sum(1 for c in s if c in VOWELS) / len(s)
            if 0.32 <= vr <= 0.55 and s.endswith(("ом", "ем", "ым", "им", "ой", "ей", "ми", "ам", "ям")):
                prog_hits += 1

    # 4. Cumulative sum & first differences mod 32 on G3
    acc = 0
    cs_str = ""
    for x in g3:
        acc = (acc + x) % 32
        cs_str += al32[acc]
    df_str = "".join(al32[(b - a) % 32] for a, b in zip(g3, g3[1:]))

    return [
        {
            "test": "Caesar forward shifts (ru32, 32 shifts) on G3",
            "tested": 32,
            "hits_ge_6": caesar_fwd_hits,
            "note": "0 plausible Russian instrumental strings",
        },
        {
            "test": "Caesar reversed/Atbash shifts (ru32, 32 shifts) on G3",
            "tested": 32,
            "hits_ge_6": caesar_rev_hits,
            "note": "0 plausible Russian instrumental strings",
        },
        {
            "test": "Affine (a*x+b) mod N on G3 across ru31, ru32, ru33, ru35",
            "tested": affine_tested,
            "hits_ge_6": affine_hits,
            "note": "0 hits >= 6.0 across all 4 Cyrillic alphabet sizes",
        },
        {
            "test": "Progressive linear shift (x + k*i + b) mod 32 on G3 (k in {-3,-2,-1,1,2,3})",
            "tested": prog_tested,
            "hits_vowel_and_instr": prog_hits,
            "note": "0 strings with Russian vowel ratio 0.32-0.55 and instrumental ending",
        },
        {
            "test": "Cumulative sum & first difference mod 32 on G3 (ru32)",
            "tested": 2,
            "outputs": {"cumsum": cs_str, "diff": df_str},
            "note": "Non-Russian gibberish",
        },
        {
            "test": "Structural 1-to-1 alphabet impossibility check (G1, G2)",
            "tested": 2,
            "note": "G1 contains triple '5.5.5' and value '53'; G2 contains '45, 41, 48' (> max Russian alphabet size 35). Points to external book/key-position/homophonic encoding or ink-copy distortion without the shared key.",
        },
    ]


def build_payload(existing_archive: list[dict] | None = None) -> tuple[dict, list[dict], list[dict]]:
    all_toks = [v for _, _, _, nums, _, _, _ in GROUPS for v in nums]
    counts = Counter(all_toks)

    key_rows = []
    for num in sorted(counts.keys()):
        in_g = ",".join(gid for gid, _, _, nums, _, _, _ in GROUPS if num in nums)
        key_rows.append({
            "token": f"n{num}",
            "value": num,
            "count": counts[num],
            "pct": round(100.0 * counts[num] / len(all_toks), 1),
            "groups": in_g,
            "gt_35_russian": "yes" if num > 35 else "no",
        })

    word_rows = []
    for gid, page, printed, nums, prep, case, note in GROUPS:
        word_rows.append({
            "group_id": gid,
            "page": page,
            "length": len(nums),
            "min_val": min(nums),
            "max_val": max(nums),
            "printed_literal": printed,
            "tokens": " ".join(str(x) for x in nums),
            "pattern": pattern_of(nums),
            "preposition": prep,
            "expected_case": case,
            "notes": note,
        })

    archive_rows = []
    if IA_DIR.is_dir() and all((IA_DIR / fn).is_file() for fn, _ in ARCHIVE_FILES):
        for fn, desc in ARCHIVE_FILES:
            p = IA_DIR / fn
            archive_rows.append({
                "file": fn,
                "bytes": p.stat().st_size,
                "sha256": sha256_file(p),
                "description": desc,
            })
    elif existing_archive is not None:
        archive_rows = existing_archive
    else:
        raise FileNotFoundError("Neither _ia/ scans nor existing archive_files metadata are available.")

    stats = {
        "total_groups": len(GROUPS),
        "total_tokens": len(all_toks),
        "unique_tokens": len(counts),
        "min_value": min(all_toks),
        "max_value": max(all_toks),
        "tokens_gt_35": sum(1 for v in all_toks if v > 35),
        "ic_all_29": ic_of(all_toks),
        "ic_g3_14": ic_of(GROUPS[2][3]),
        "overlap_g1_g2": sorted(set(GROUPS[0][3]) & set(GROUPS[1][3])),
        "overlap_g1_g3": sorted(set(GROUPS[0][3]) & set(GROUPS[2][3])),
        "overlap_g2_g3": sorted(set(GROUPS[1][3]) & set(GROUPS[2][3])),
        "group_lengths": [len(g[3]) for g in GROUPS],
        "group_ranges": {g[0]: [min(g[3]), max(g[3])] for g in GROUPS},
    }

    payload = {
        "schema_version": 2,
        "target_id": 11928,
        "source_title": "Nikolai Ernestovich Bauman (collection, 1937), pp. 55-56",
        "source_url": "https://archive.org/details/nikolajernestovichbauman86/page/56/mode/1up",
        "verdict": "TRAFFIC_CARD_ONLY",
        "license": "MIT",
        "historical_context": {
            "date_received": "5 February 1902 (new style)",
            "origin": "Munich (chemical-ink letter)",
            "sender_alias": "Katya (attributed by police handwriting comparison to N. E. Bauman)",
            "recipient": "Mikhail Markov Meerson, bank clerk, Moscow",
            "police_annotation": "(шифр не разобран) — cipher undeciphered on all 3 groups",
            "ocr_corrections_from_scan": [
                "G1: djvu OCR read colon '9.5.5.5:2.53.1.15.5.'; high-res scan clearly prints period '9.5.5.5.2.53.1.15.5.'",
                "p.56 closing: djvu OCR dropped letters before 'о ли книги'; scan prints 'Получены ли книги. Привет от друзей».'",
                "p.56 foreign phrase: printed in Latin type as 'ein Brief' ('пишу ему ein Brief').",
            ],
        },
        "archive_files": archive_rows,
        "stats": stats,
        "groups": word_rows,
        "token_inventory": key_rows,
        "negative_sweeps": run_sweeps(),
    }
    return payload, key_rows, word_rows


def write_tsv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Regenerate JSON and TSV deliverables.")
    args = ap.parse_args(argv)

    vj = BASE_DIR / "verified_cat11928.json"
    existing_arch = None
    if vj.is_file():
        existing_arch = json.loads(vj.read_text(encoding="utf-8")).get("archive_files")

    payload, key_rows, word_rows = build_payload(existing_arch)
    key_fields = ["token", "value", "count", "pct", "groups", "gt_35_russian"]
    word_fields = ["group_id", "page", "length", "min_val", "max_val", "printed_literal", "tokens", "pattern", "preposition", "expected_case", "notes"]

    if args.write:
        vj.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_tsv(BASE_DIR / "cat11928_key.tsv", key_fields, key_rows)
        write_tsv(BASE_DIR / "cat11928_words.tsv", word_fields, word_rows)
        print("WROTE verified_cat11928.json, cat11928_key.tsv, cat11928_words.tsv")

    st = payload["stats"]
    print(
        f"CAT11928 REPLAY: verdict={payload['verdict']} groups={st['total_groups']} "
        f"tokens={st['total_tokens']} unique={st['unique_tokens']} "
        f"range={st['min_value']}..{st['max_value']} gt35={st['tokens_gt_35']} "
        f"IC_all={st['ic_all_29']:.4f} IC_g3={st['ic_g3_14']:.4f}"
    )

    if not args.write:
        if not vj.is_file():
            print("FAIL: verified_cat11928.json missing", file=sys.stderr)
            return 1
        on_disk = json.loads(vj.read_text(encoding="utf-8"))
        if on_disk != payload:
            print("FAIL: verified_cat11928.json drifted from replay output", file=sys.stderr)
            return 1
        print("REPLAY CHECK: PASS (read-only parity exact)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
