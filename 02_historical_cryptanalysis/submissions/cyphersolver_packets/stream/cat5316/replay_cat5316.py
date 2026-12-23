#!/usr/bin/env python3
"""Programmatic replay & table generator for catalogue #5316 (HCPortal 920).

Verdict: TRAFFIC_CARD_ONLY (unbroken, mathematically underdetermined front-side
symbol cipher pending address-side scan or matched correspondent cards).

Read-only by default; pass --write to regenerate verified_cat5316.json,
cat5316_glyphs.tsv, and cat5316_tokens.tsv.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

SOURCE_FILES = [
    {
        "file": "pic_orig.jpg",
        "portal_name": "cpc_1907-04-15_USA_Galesburg,-Illinois_USA_Calva,-Illinois__pic.jpg",
        "url": "https://api.hcportal.eu/media/2820/cpc_1907-04-15_USA_Galesburg,-Illinois_USA_Calva,-Illinois__pic.jpg",
        "role": "picture_side_unconverted_original",
        "dimensions": "3410x2265",
        "bytes": 1831796,
        "sha256": "c1ffb80d3eb90eac3a24bac95099b0546939a24e1db95d6dc3950dbc30127685",
    },
    {
        "file": "pic_large.jpg",
        "portal_name": "cpc_1907-04-15_USA_Galesburg,-Illinois_USA_Calva,-Illinois__pic-large.jpg",
        "url": "https://api.hcportal.eu/media/2820/conversions/cpc_1907-04-15_USA_Galesburg,-Illinois_USA_Calva,-Illinois__pic-large.jpg",
        "role": "picture_side_large_conversion",
        "dimensions": "1024x680",
        "bytes": 193319,
        "sha256": "1e511eed622b58a571daec945ad6c3bde102669667a16459f51623c95a2d8252",
    },
]

# 18 strictly distinct ink glyph forms (excluding quote marks, arrow, and closing underlined asterisk).
GLYPH_CATALOG = [
    ("PHI",        "oval with diagonal stem passing through it (distinct from O_STEM_R)"),
    ("Q_LOOP",     "small top-left loop with curved upper-right wing and descending stem"),
    ("Y_MARK",     "uppercase Y-like fork"),
    ("K_BAR",      "angle bracket > beside vertical/slanted stem (K-like)"),
    ("PLUS",       "plus cross + (most frequent symbol)"),
    ("BAR",        "short slanted vertical stroke |"),
    ("TRIPLE_BAR", "single vertical crossed by THREE horizontal bars (distinct from HASH)"),
    ("D_BAR",      "capital D/B-like loop crossed vertically by a stem"),
    ("OMEGA",      "triple-pronged cup opening upward (W3#2 wide, W6#4 narrower)"),
    ("O_STEM_R",   "loop with vertical stem descending on the RIGHT edge (9-like; distinct from PHI)"),
    ("D2",         "digit 2 / curved Z"),
    ("E_REV",      "curved reversed E opening left (distinct from E_HOOK)"),
    ("HASH",       "TWO slanted verticals crossed by TWO horizontal bars (distinct from TRIPLE_BAR)"),
    ("TRI_UP",     "triangle with flat base and upward apex"),
    ("T_WAVE",     "curved lowercase t with extended wavy right crossbar"),
    ("DOT",        "raised solid ink dot between PLUS and F_MARK in W5 (punctuation or symbol)"),
    ("F_MARK",     "uppercase F-like form"),
    ("E_HOOK",     "curved J/hook with horizontal crossbar opening up-left (distinct from E_REV)"),
]
GLYPH_DESC = dict(GLYPH_CATALOG)

# Word-grouped raw transcription of the single bottom-margin cipher line.
# Format: (word_id, punct_before, glyph_list, punct_after, note)
WORD_GROUPS = [
    ("W1", "",   ["PHI", "Q_LOOP", "Y_MARK"], "", ""),
    ("W2", "",   ["K_BAR", "PLUS", "BAR", "TRIPLE_BAR"], "", ""),
    ("W3", "",   ["D_BAR", "OMEGA", "O_STEM_R", "D2", "E_REV", "HASH"], "", ""),
    ("W4", "",   ["TRI_UP", "PLUS", "T_WAVE"], "", ""),
    ("W5", "",   ["PLUS", "DOT", "F_MARK"], "", "raised ink dot sits between PLUS and F_MARK"),
    ("W6", "\"", ["TRIPLE_BAR", "PLUS", "PHI", "OMEGA", "K_BAR", "PLUS", "D2", "E_HOOK", "TRI_UP"], "\"", "enclosed in ink double quotes; right-pointing arrow beneath K_BAR PLUS D2"),
    ("W7", "",   [], "*_", "closing underlined asterisk (non-letter marker or signature)"),
]

NEGATIVE_SWEEPS = [
    {"method": "en10k_csp_strict_28", "corpus": "en10k (10,000 words)", "result": "0 solutions"},
    {"method": "en10k_csp_merged_phi_ehook", "corpus": "en10k (10,000 words)", "result": "0 solutions"},
    {"method": "en10k_csp_dot_dropped", "corpus": "en10k (10,000 words)", "result": "0 solutions"},
    {"method": "en10k_csp_w6_1splits", "corpus": "en10k (10,000 words, all 1-splits of W6)", "result": "0 coherent English sentences"},
    {"method": "en_book_csp_joint_w2_w3_w4_w6", "corpus": "11,526-word clean multi-book EN vocab (7 variant merges)", "result": "0 joint hits"},
    {"method": "en10k_csp_reversed_all", "corpus": "en10k (W2,W3,W4,W6 reversed)", "result": "0 joint hits"},
    {"method": "de_words_joint_w2_w3_w6", "corpus": "de_words.txt (39,351 words)", "result": "1 non-idiomatic hit (LIPS / NUMERO / SIMULIERT)"},
    {"method": "quadgram_sa_en_de_fr", "corpus": "en26/de26/fr26_quad.bin (strict, merged, split, reversed)", "result": "noise (-3.76 to -4.14 per quadgram)"},
]


def calc_ic(tokens: list[str]) -> float:
    c = Counter(tokens)
    n = len(tokens)
    if n < 2:
        return 0.0
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def build_payload() -> tuple[dict, list[dict], list[dict]]:
    for sf in SOURCE_FILES:
        lp = HERE / "_ia" / sf["file"]
        if lp.is_file():
            actual = hashlib.sha256(lp.read_bytes()).hexdigest()
            if actual != sf["sha256"]:
                raise RuntimeError(f"SHA-256 mismatch for {sf['file']}: {actual} != {sf['sha256']}")

    token_rows: list[dict] = []
    strict_stream: list[str] = []
    counts = Counter()
    locs: dict[str, list[str]] = {}
    t_idx = 0
    for wid, pb, gs, pa, note in WORD_GROUPS:
        for pos, g in enumerate(gs, 1):
            t_idx += 1
            if g not in GLYPH_DESC:
                raise KeyError(f"Unknown glyph {g}")
            tid = f"{wid}P{pos}"
            counts[g] += 1
            locs.setdefault(g, []).append(tid)
            strict_stream.append(g)
            token_rows.append({
                "token_id": tid,
                "word": wid,
                "pos": str(pos),
                "glyph_id": g,
                "punct_context": f"{pb}|{pa}" if (pb or pa) else "",
                "note": note if pos == 1 else "",
            })

    glyph_rows: list[dict] = []
    for gid, desc in GLYPH_CATALOG:
        occ = counts[gid]
        if occ <= 0:
            raise RuntimeError(f"Zero-occurrence glyph {gid}")
        glyph_rows.append({
            "glyph_id": gid,
            "occurrences": str(occ),
            "attestation_tier": "multi" if occ >= 2 else "singleton",
            "locations": ",".join(locs[gid]),
            "visual_description": desc,
        })

    merged_phi_e = ["PHI" if g == "O_STEM_R" else ("E_REV" if g == "E_HOOK" else g) for g in strict_stream]
    nodot_merged = [g for g in merged_phi_e if g != "DOT"]
    nodot_strict = [g for g in strict_stream if g != "DOT"]

    ic_strict = calc_ic(strict_stream)
    ic_merged = calc_ic(merged_phi_e)
    ic_nodot_merged = calc_ic(nodot_merged)
    ic_nodot_strict = calc_ic(nodot_strict)

    multi_cnt = sum(1 for gid, _ in GLYPH_CATALOG if counts[gid] >= 2)
    single_cnt = sum(1 for gid, _ in GLYPH_CATALOG if counts[gid] == 1)

    vj = {
        "catalogue_id": 5316,
        "hcportal_id": 920,
        "title": "Cipher postcard to Maud Wick, Galesburg to Galva, 15 April 1907",
        "shelfmark": "Private historical postcard, HCPortal cryptogram 920, cpc_1907-04-15_USA_Galesburg, Illinois_USA_Calva, Illinois_",
        "date": "1907-04-15",
        "caption": "EAST MAIN ST. FROM CENTRAL PARK, GALESBURG, ILLS. / HAND COLORED WORK. PECKS CHINA STORE PUB.",
        "verdict": "TRAFFIC_CARD_ONLY",
        "status_reason": "Underdetermined single-line symbol cipher (28 glyphs including raised dot, 18 strictly distinct forms, IC=0.0423); address/back side (adr) not linked on HCPortal (API HTTP 466).",
        "source_files": SOURCE_FILES,
        "stats": {
            "line_count": 1,
            "cipher_word_groups": 6,
            "non_cipher_markers": 1,
            "strict_glyph_tokens": len(strict_stream),
            "strict_unique_glyphs": len(GLYPH_CATALOG),
            "glyphs_ge2": multi_cnt,
            "glyphs_singleton_1x": single_cnt,
            "tokens_excluding_dot": len(nodot_strict),
            "unique_excluding_dot": len(set(nodot_strict)),
            "unique_merged_phi_e": len(set(merged_phi_e)),
            "unique_nodot_merged": len(set(nodot_merged)),
            "ic_strict_28": ic_strict,
            "ic_nodot_strict_27": ic_nodot_strict,
            "ic_merged_phi_e_28": ic_merged,
            "ic_nodot_merged_27": ic_nodot_merged,
        },
        "transcription_groups": {
            wid: f"{pb}{' '.join(gs)}{pa}" if gs else f"{pb}{pa}"
            for wid, pb, gs, pa, _ in WORD_GROUPS
        },
        "negative_sweeps": NEGATIVE_SWEEPS,
    }
    return vj, glyph_rows, token_rows


def write_tsv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    vj, glyph_rows, token_rows = build_payload()
    st = vj["stats"]
    vj_path = HERE / "verified_cat5316.json"
    g_path = HERE / "cat5316_glyphs.tsv"
    t_path = HERE / "cat5316_tokens.tsv"

    if args.write:
        vj_path.write_text(json.dumps(vj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_tsv(g_path, glyph_rows, ["glyph_id", "occurrences", "attestation_tier", "locations", "visual_description"])
        write_tsv(t_path, token_rows, ["token_id", "word", "pos", "glyph_id", "punct_context", "note"])
        print(f"WROTE outputs: {st['strict_glyph_tokens']} tokens, {st['strict_unique_glyphs']} unique glyphs ({st['glyphs_ge2']} >=2x + {st['glyphs_singleton_1x']} 1x), IC_strict={st['ic_strict_28']}, IC_merged={st['ic_merged_phi_e_28']}, IC_nodot_merged={st['ic_nodot_merged_27']}")
    else:
        if vj_path.is_file():
            existing = json.loads(vj_path.read_text(encoding="utf-8"))
            if existing != vj:
                print("REPLAY_MISMATCH: verified_cat5316.json differs", file=sys.stderr)
                return 1
        print(f"REPLAY_OK: cat5316 {st['strict_glyph_tokens']} tokens, {st['strict_unique_glyphs']} unique glyphs, IC_strict={st['ic_strict_28']}, IC_merged={st['ic_merged_phi_e_28']}, IC_nodot_merged={st['ic_nodot_merged_27']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
