#!/usr/bin/env python3
"""Deterministic replay and quantitative verification for cat7195 (HCPortal 1322, pc_hcp_3).

Read-only by default; pass --write to regenerate verified_cat7195.json,
cat7195_key.tsv, and cat7195_words.tsv.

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

# Strictly unmerged visual glyph inventory (case-insensitive-safe ASCII IDs).
# Every line slot is recorded: single-glyph initialisms, plaintext time phrase, and parenthetical.
# Format: (line, slot_id, glyph_id, canonical_char, kind, punct_after, notes)
SLOTS = [
    ("L1", "L1#01", "M_curs", "M", "initial", "-", "Ornate looped cursive M matching addressee 'Miss'"),
    ("L1", "L1#02", "b_loop", "b", "initial", "-", "Straight tall left stem curving into small closed right loop (alt: digit 6 / G)"),
    ("L1", "L1#03", "D_curs", "D", "initial", "", "Cursive looped D"),
    ("L1", "L1#04", "A_curs", "A", "initial", ".", "Cursive script A"),
    ("L1", "L1#05", "A_curs", "A", "initial", ".", "Cursive script A"),
    ("L1", "L1#06", "H_curs", "H", "initial", "-", "Cursive looped H matching addressee 'Herts'"),
    ("L1", "L1#07", "A_curs", "A", "initial", "", "Smaller cursive script a/A"),
    ("L1", "L1#08", "S_block", "S", "initial", ".", "Plain capital/small S"),
    ("L1", "L1#09", "D_block", "D", "initial", ",", "Block D with small top-left serif; trailing comma"),

    ("L2", "L2#01", "A_curs", "A", "initial", "", "Cursive script a/A"),
    ("L2", "L2#02", "d6_loop", "6", "digit", ".", "Curved top arc down-left into small closed upper-right loop (distinct from empty oval O_block; alt: b/O/G)"),
    ("L2", "L2#03", "H_block", "H", "initial", ".", "Block H"),
    ("L2", "L2#04", "T_block", "T", "initial", ".", "Block T"),
    ("L2", "L2#05", "T_block", "T", "initial", ".", "Block T"),
    ("L2", "L2#06", "D_block", "D", "initial", ".", "Block D with slight stem extension below"),
    ("L2", "L2#07", "M_curs", "M", "initial", "", "Smaller ornate cursive M"),
    ("L2", "L2#08", "L_curs", "L", "initial", ".", "Script looped L"),
    ("L2", "L2#09", "A_curs", "A", "initial", "", "Cursive script a/A"),
    ("L2", "L2#10", "PAREN_NOTE", "(in[?]s)", "paren", "", "Ambiguous parenthetical: dot over first minim ('i'), n/H/u strokes, gap, vertical/V/vertical, final 's'"),

    ("L3", "L3#01", "A_curs", "A", "initial", "", "Cursive script a/A"),
    ("L3", "L3#02", "H_curs", "H", "initial", "", "Cursive looped H"),
    ("L3", "L3#03", "A_curs", "A", "initial", ".", "Cursive script a/A"),
    ("L3", "L3#04", "PLAIN_15", "15", "plaintext", ".", "Plaintext number '15.' (time phrase '15. to 11.' = 10:45)"),
    ("L3", "L3#05", "PLAIN_to", "to", "plaintext", "", "Plaintext word 'to'"),
    ("L3", "L3#06", "PLAIN_11", "11", "plaintext", ".", "Plaintext number '11.'"),
    ("L3", "L3#07", "f_curs", "f", "initial", ".", "Upper-right loop + vertical stem + closed lower-left loop (alt: cursive J/S/I/L)"),
    ("L3", "L3#08", "d9_loop", "9", "digit", ".", "Closed upper-left oval + straight descending stem with no lower loop (alt: cursive I/g/q/P/S)"),
    ("L3", "L3#09", "W_block", "W", "initial", ".", "Block W"),
    ("L3", "L3#10", "N_block", "N", "initial", "", "Block N"),
    ("L3", "L3#11", "M_block", "M", "initial", "", "Block M"),

    ("L4", "L4#01", "L_curs", "L", "initial", ".", "Script looped L"),
    ("L4", "L4#02", "D_block", "D", "initial", ".", "Block D"),
    ("L4", "L4#03", "A_curs", "A", "initial", ".", "Cursive script a/A"),
    ("L4", "L4#04", "W_block", "W", "initial", "", "Block W"),
    ("L4", "L4#05", "Y_block", "Y", "initial", ".", "Block Y"),
    ("L4", "L4#06", "M_block", "M", "initial", "", "Block M"),
    ("L4", "L4#07", "M_block", "M", "initial", "", "Block M"),
    ("L4", "L4#08", "H_block", "H", "initial", "", "Block H"),
    ("L4", "L4#09", "B_block", "B", "initial", "", "Block B with closed upper bowl and open lower curve (alt: R)"),
    ("L4", "L4#10", "O_block", "O", "initial", "", "Clean empty oval O (no inner loop, clearly distinct from d6_loop)"),
    ("L4", "L4#11", "T_block", "T", "initial", "", "Block T"),
    ("L4", "L4#12", "D_block", "D", "initial", "", "Block D"),

    ("L5", "L5#01", "F_block", "F", "initial", ".", "Block F"),
    ("L5", "L5#02", "Y_block", "Y", "initial", ".", "Block Y"),
    ("L5", "L5#03", "E_block", "E", "initial", "-", "Block E"),
    ("L5", "L5#04", "D_block", "D", "initial", ".", "Block D"),
    ("L5", "L5#05", "A_block", "A", "initial", "", "Block A"),
    ("L5", "L5#06", "A_block", "A", "initial", ".", "Retraced block A"),
    ("L5", "L5#07", "C_block", "C", "initial", "", "Open curve C with top serif"),
    ("L5", "L5#08", "E_eps", "E", "initial", "", "Rounded epsilon-form cursive E (kept distinct from E_block)"),
    ("L5", "L5#09", "M_curs", "M", "initial", "", "Ornate looped cursive M matching L1#01, L2#07, 'Miss'"),
    ("L5", "L5#10", "C_block", "C", "initial", ".", "Open curve C; trailing stop"),
]

GLYPH_DESC = {
    "A_block": ("letter_block", "Block capital A (retraced at L5#06)"),
    "A_curs": ("letter_curs", "Cursive script a/A (used across L1-L4)"),
    "B_block": ("letter_block", "Block capital B with closed upper bowl and open lower curve (alt: R)"),
    "C_block": ("letter_block", "Open curved C with top serif"),
    "D_block": ("letter_block", "Block capital D"),
    "D_curs": ("letter_curs", "Cursive looped D (L1#03)"),
    "E_block": ("letter_block", "Block capital E (L5#03)"),
    "E_eps": ("letter_curs", "Epsilon-form cursive E (L5#08)"),
    "F_block": ("letter_block", "Block capital F (L5#01)"),
    "H_block": ("letter_block", "Block capital H"),
    "H_curs": ("letter_curs", "Cursive looped H matching addressee 'Herts'"),
    "L_curs": ("letter_curs", "Cursive looped L"),
    "M_block": ("letter_block", "Block capital M"),
    "M_curs": ("letter_curs", "Ornate looped cursive M matching addressee 'Miss'"),
    "N_block": ("letter_block", "Block capital N (L3#10)"),
    "O_block": ("letter_block", "Clean empty oval O (L4#10, distinct from d6_loop)"),
    "S_block": ("letter_block", "Plain capital/small S (L1#08)"),
    "T_block": ("letter_block", "Block capital T"),
    "W_block": ("letter_block", "Block capital W"),
    "Y_block": ("letter_block", "Block capital Y"),
    "b_loop": ("ambig_glyph", "Straight tall left stem + small closed right loop (L1#02; alt: 6/G)"),
    "d6_loop": ("digit_ambig", "Curved top arc + closed upper-right loop (L2#02; alt: b/O/G)"),
    "d9_loop": ("digit_ambig", "Closed upper-left oval + straight descender (L3#08; alt: cursive I/g/q/P/S)"),
    "f_curs": ("letter_curs", "Upper-right loop + vertical stem + lower-left loop (L3#07; alt: J/S/I/L)"),
}

ARCHIVE_FILES = [
    ("pc_hcp_3_adr-large.jpg", "HCPortal 1322 large conversion address/message side (1024x674 RGB)"),
    ("pc_hcp_3_pic-large.jpg", "HCPortal 1322 large conversion picture side, Barnet Church (1024x674 RGB)"),
]

# Standard English letter frequencies: running text vs word-initial
ENG_RUN = {
    "A": 0.0817, "B": 0.0149, "C": 0.0278, "D": 0.0425, "E": 0.1270, "F": 0.0223,
    "G": 0.0202, "H": 0.0609, "I": 0.0697, "J": 0.0015, "K": 0.0077, "L": 0.0403,
    "M": 0.0241, "N": 0.0675, "O": 0.0751, "P": 0.0193, "Q": 0.0010, "R": 0.0599,
    "S": 0.0633, "T": 0.0906, "U": 0.0276, "V": 0.0098, "W": 0.0236, "X": 0.0015,
    "Y": 0.0197, "Z": 0.0007,
}
ENG_INIT = {
    "A": 0.1160, "B": 0.0470, "C": 0.0351, "D": 0.0267, "E": 0.0200, "F": 0.0378,
    "G": 0.0195, "H": 0.0723, "I": 0.0629, "J": 0.0060, "K": 0.0059, "L": 0.0271,
    "M": 0.0438, "N": 0.0237, "O": 0.0626, "P": 0.0255, "Q": 0.0017, "R": 0.0165,
    "S": 0.0775, "T": 0.1667, "U": 0.0149, "V": 0.0065, "W": 0.0675, "X": 0.0002,
    "Y": 0.0162, "Z": 0.0003,
}
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ic_of(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def log_lik(seq: list[str], model: dict[str, float], shift: int = 0) -> float:
    return round(sum(math.log(model[ALPHA[(ALPHA.index(ch) - shift) % 26]]) for ch in seq), 2)


def build_payload(existing_archive: list[dict] | None = None) -> tuple[dict, list[dict], list[dict]]:
    single_slots = [s for s in SLOTS if s[4] in ("initial", "digit")]
    alpha_canonical = [s[3].upper() for s in single_slots if s[3].isalpha()]
    strict_glyphs = [s[2] for s in single_slots]

    g_counts = Counter(strict_glyphs)
    key_rows = []
    for g in sorted(g_counts.keys()):
        gclass, desc = GLYPH_DESC[g]
        canon = next(s[3] for s in single_slots if s[2] == g)
        key_rows.append({
            "glyph": g,
            "canonical": canon,
            "class": gclass,
            "count": g_counts[g],
            "pct": round(100.0 * g_counts[g] / len(single_slots), 1),
            "visual_description": desc,
        })

    word_rows = []
    for line, sid, gid, canon, kind, punct, note in SLOTS:
        word_rows.append({
            "slot_id": sid,
            "line": line,
            "glyph": gid,
            "canonical": canon,
            "kind": kind,
            "punct_after": punct,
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

    # Compute exact shift-0 vs best Caesar / Atbash log-likelihoods
    ll_run_0 = log_lik(alpha_canonical, ENG_RUN, 0)
    ll_init_0 = log_lik(alpha_canonical, ENG_INIT, 0)
    best_run = max((log_lik(alpha_canonical, ENG_RUN, sh), sh) for sh in range(26))
    best_init = max((log_lik(alpha_canonical, ENG_INIT, sh), sh) for sh in range(26))
    atbash_seq = [ALPHA[25 - ALPHA.index(ch)] for ch in alpha_canonical]
    ll_atbash = log_lik(atbash_seq, ENG_RUN, 0)

    # Line strings
    lines_summary = {}
    for ln in ("L1", "L2", "L3", "L4", "L5"):
        ls = [s for s in SLOTS if s[0] == ln]
        lines_summary[ln] = " ".join(f"{s[3]}{s[5]}" for s in ls)

    a_cnt = Counter(alpha_canonical)
    stats = {
        "total_lines": 5,
        "total_slots": len(SLOTS),
        "single_glyph_tokens": len(single_slots),
        "alpha_canonical_tokens": len(alpha_canonical),
        "digit_ambig_tokens": len(single_slots) - len(alpha_canonical),
        "plaintext_tokens": sum(1 for s in SLOTS if s[4] == "plaintext"),
        "paren_tokens": sum(1 for s in SLOTS if s[4] == "paren"),
        "unique_strict_glyphs": len(g_counts),
        "unique_alpha_canonical": len(a_cnt),
        "ic_strict_48": ic_of(strict_glyphs),
        "ic_alpha_canonical_46": ic_of(alpha_canonical),
        "e_count": a_cnt["E"],
        "e_pct": round(100.0 * a_cnt["E"] / len(alpha_canonical), 1),
        "a_count": a_cnt["A"],
        "a_pct": round(100.0 * a_cnt["A"] / len(alpha_canonical), 1),
        "vowel_count": sum(a_cnt[v] for v in "AEIOU"),
        "vowel_pct": round(100.0 * sum(a_cnt[v] for v in "AEIOU") / len(alpha_canonical), 1),
        "model_ll": {
            "running_text_shift0": ll_run_0,
            "word_initial_shift0": ll_init_0,
            "ll_advantage_word_initial_nats": round(ll_init_0 - ll_run_0, 2),
            "best_caesar_running_text": {"shift": best_run[1], "ll": best_run[0]},
            "best_caesar_word_initial": {"shift": best_init[1], "ll": best_init[0]},
            "atbash_running_text": ll_atbash,
        },
        "canonical_freq": dict(a_cnt.most_common()),
    }

    payload = {
        "schema_version": 2,
        "target_id": 7195,
        "hcportal_id": 1322,
        "source_slug": "pc_hcp_3",
        "source_url": "https://crypto.hcportal.eu/dashboard/cryptograms/1322",
        "verdict": "TRAFFIC_CARD_ONLY",
        "cipher_class": "English word-initialism (non-substitution, lossy)",
        "license": "MIT",
        "postal_metadata": {
            "postmark": "BARNET / 6:45 PM / DE. 27 / 09",
            "stamp": "King Edward VII green Half Penny",
            "addressee": "Miss Wooster / The Grange / Shenley / Herts",
            "picture_caption": "BARNET CHURCH (picture side blank)",
        },
        "archive_files": archive_rows,
        "lines_canonical": lines_summary,
        "stats": stats,
        "slots": word_rows,
        "glyph_inventory": key_rows,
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

    vj = BASE_DIR / "verified_cat7195.json"
    existing_arch = None
    if vj.is_file():
        existing_arch = json.loads(vj.read_text(encoding="utf-8")).get("archive_files")

    payload, key_rows, word_rows = build_payload(existing_arch)
    key_fields = ["glyph", "canonical", "class", "count", "pct", "visual_description"]
    word_fields = ["slot_id", "line", "glyph", "canonical", "kind", "punct_after", "notes"]

    if args.write:
        vj.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_tsv(BASE_DIR / "cat7195_key.tsv", key_fields, key_rows)
        write_tsv(BASE_DIR / "cat7195_words.tsv", word_fields, word_rows)
        print("WROTE verified_cat7195.json, cat7195_key.tsv, cat7195_words.tsv")

    st = payload["stats"]
    ml = st["model_ll"]
    print(
        f"CAT7195 REPLAY: verdict={payload['verdict']} slots={st['total_slots']} "
        f"single={st['single_glyph_tokens']} alpha={st['alpha_canonical_tokens']} "
        f"unique_strict={st['unique_strict_glyphs']} IC_alpha={st['ic_alpha_canonical_46']:.4f} "
        f"LL_init={ml['word_initial_shift0']:.2f} vs LL_run={ml['running_text_shift0']:.2f} "
        f"(+{ml['ll_advantage_word_initial_nats']:.2f} nats)"
    )

    if not args.write:
        if not vj.is_file():
            print("FAIL: verified_cat7195.json missing", file=sys.stderr)
            return 1
        on_disk = json.loads(vj.read_text(encoding="utf-8"))
        if on_disk != payload:
            print("FAIL: verified_cat7195.json drifted from replay output", file=sys.stderr)
            return 1
        print("REPLAY CHECK: PASS (read-only parity exact)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
