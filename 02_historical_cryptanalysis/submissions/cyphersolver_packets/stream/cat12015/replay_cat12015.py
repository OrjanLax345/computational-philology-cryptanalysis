#!/usr/bin/env python3
"""Deterministic replay and generator for Cat #12015 (bismarck_5, NARA RG 242 T1022 roll 240, ff. 552-554).

Read-only by default; pass --write to regenerate verified_cat12015.json, TSVs, and REPORT_cat12015.md.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import random
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
IA_DIR = HERE / "_ia"

NARA_SCANS = [
    {
        "file": "T1022-0240-00551.tif",
        "roll": 240,
        "naid": "336057562",
        "frame": 551,
        "date": "1915-12-20",
        "role": "F.T. Journal Bismarck (4-letter chif traffic context, nara242-058/059)",
    },
    {
        "file": "T1022-0240-00552.tif",
        "roll": 240,
        "naid": "336057562",
        "frame": 552,
        "date": "1915-12-20",
        "role": "F.T. Journal Bismarck right page (nara242-060, 1820 / 6.42 pm, dbnt->dapn)",
    },
    {
        "file": "T1022-0240-00553.tif",
        "roll": 240,
        "naid": "336057562",
        "frame": 553,
        "date": "1915-12-21",
        "role": "F.T. Journal Bismarck left+right pages (nara242-061, 1120 / 12.41 pm, dbnt->dapn)",
    },
    {
        "file": "T1022-0240-00554.tif",
        "roll": 240,
        "naid": "336057562",
        "frame": 554,
        "date": "1915-12-21..22",
        "role": "F.T. Journal Bismarck left page (12.50 pm partial repeat of nara242-061) & right page (chif)",
    },
]

# Full-resolution ink-verified transcriptions (strictly preserving gaps, prosigns, and variants)
MSG_060_BODY = [
    ("060_01", "f552R", "ylpü", "4char_prefix", "ink_clear", "4-letter opening group before gap"),
    ("060_02", "f552R", "jpkε", "4char_prefix", "ink_clear", "4-letter group before gap"),
    ("060_03", "f552R", "[ve_i_?]", "reception_gap", "ink_garbled", "operator garble annotation"),
    ("060_04", "f552R", "[?]", "reception_gap", "ink_garbled", "blank line marked ?"),
    ("060_05", "f552R", "lbtmd", "5char_code", "ink_clear", ""),
    ("060_06", "f552R", "mdybk", "5char_code", "ink_clear", ""),
    ("060_07", "f552R", "vztgq", "5char_code", "ink_clear", ""),
    ("060_08", "f552R", "pxhfp", "5char_code", "ink_clear", ""),
    ("060_09", "f552R", "γp", "prosign", "ink_clear", "Punkt / period separator"),
    ("060_10", "f552R", "εdgmα", "5char_code", "ink_clear", ""),
    ("060_11", "f552R", "shnüb", "5char_code", "ink_clear", ""),
    ("060_12", "f552R", "fbtmz", "5char_code", "ink_clear", ""),
    ("060_13", "f552R", "γB", "prosign", "ink_clear", "end-of-message prosign (omitted in upstream nara242-060)"),
]

MSG_061_BODY = [
    ("061_01", "f553L", "aεprl", "5char_code", "ink_clear", "matches closing 061_51"),
    ("061_02", "f553L", "bzfqt", "5char_code", "ink_clear", ""),
    ("061_03", "f553L", "adyεf", "5char_code", "ink_clear", ""),
    ("061_04", "f553L", "pdbmw", "5char_code", "ink_clear", ""),
    ("061_05", "f553L", "fnlqp", "5char_code", "ink_clear", ""),
    ("061_06", "f553L", "vqbnt", "5char_code", "ink_clear", ""),
    ("061_07", "f553L", "vεdnü", "5char_code", "ink_clear", "Clause 1 parallel; repeats at 061_33"),
    ("061_08", "f553L", "mptif", "5char_code", "ink_clear", "Clause 1 parallel; repeats at 061_35"),
    ("061_09", "f553L", "uzfvm", "5char_code", "ink_clear", "H1 with 061_36 azfvm"),
    ("061_10", "f553L", "vdüwy", "5char_code", "ink_clear", "H1 with 061_37 vdüpy"),
    ("061_11", "f553L", "γp", "prosign", "ink_clear", "period separator"),
    ("061_12", "f553L", "dεuzq", "5char_code", "ink_clear", ""),
    ("061_13", "f553L", "mnyif", "5char_code", "ink_clear", "repeats at 061_34"),
    ("061_14", "f553L", "kvεyi", "5char_code", "ink_clear", "repeats at 061_17"),
    ("061_15", "f553L", "yqεzw", "5char_code", "ink_clear", ""),
    ("061_16", "f553L", "lnpme", "5char_code", "ink_clear", "final e underlined on scan"),
    ("061_17", "f553L", "kvεyi", "5char_code", "ink_clear", "repeat of 061_14"),
    ("061_18", "f553L", "zdmtg", "5char_code", "ink_clear", ""),
    ("061_19", "f553L", "vεgqm", "5char_code", "ink_clear", "repeats at 061_39"),
    ("061_20", "f553L", "fqvim", "5char_code", "ink_clear", ""),
    ("061_21", "f553L", "tzviq", "5char_code", "ink_clear", "12:50 repeat on f.554L writes tzεiq"),
    ("061_22", "f553R", "γp", "prosign", "ink_clear", "period separator (after f.553R header γB nüm dbnt)"),
    ("061_23", "f553R", "nzvfε", "5char_code", "ink_clear", "confirmed on f.554L 12:50 repeat"),
    ("061_24", "f553R", "pfrlz", "5char_code", "ink_clear", "confirmed on f.554L 12:50 repeat"),
    ("061_25", "f553R", "kitdl", "5char_code", "ink_clear", "confirmed on f.554L 12:50 repeat"),
    ("061_26", "f553R", "γp", "prosign", "ink_clear", "period separator"),
    ("061_27", "f553R", "jdinα", "5char_code", "ink_clear", "final α/a underlined; f.554L repeats jdina"),
    ("061_28", "f553R", "γk", "prosign", "ink_clear", "comma separator"),
    ("061_29", "f553R", "jpyiü", "5char_code", "ink_clear", ""),
    ("061_30", "f553R", "dαnyt", "5char_code", "ink_clear", ""),
    ("061_31", "f553R", "γp", "prosign", "ink_clear", "period separator"),
    ("061_32", "f553R", "sεpvg", "5char_code", "ink_clear", ""),
    ("061_33", "f553R", "vεdnü", "5char_code", "ink_clear", "Clause 5 parallel; repeat of 061_07"),
    ("061_34", "f553R", "mnyif", "5char_code", "ink_clear", "repeat of 061_13"),
    ("061_35", "f553R", "mptif", "5char_code", "ink_clear", "repeat of 061_08"),
    ("061_36", "f553R", "azfvm", "5char_code", "ink_clear", "H1 with 061_09 uzfvm"),
    ("061_37", "f553R", "vdüpy", "5char_code", "ink_clear", "H1 with 061_10 vdüwy"),
    ("061_38", "f553R", "γp", "prosign", "ink_clear", "period separator"),
    ("061_39", "f553R", "vεgqm", "5char_code", "ink_clear", "repeat of 061_19"),
    ("061_40", "f553R", "jdfna", "5char_code", "ink_clear", "H2 with 061_27 jdinα"),
    ("061_41", "f553R", "γp", "prosign", "ink_clear", "period separator"),
    ("061_42", "f553R", "lbrja", "5char_code", "ink_clear", ""),
    ("061_43", "f553R", "dikyf", "5char_code", "ink_clear", "repeats at 061_46"),
    ("061_44", "f553R", "kitvg", "5char_code", "ink_clear", "H2 with 061_25 kitdl"),
    ("061_45", "f553R", "γk", "prosign", "ink_clear", "comma separator"),
    ("061_46", "f553R", "dikyf", "5char_code", "ink_clear", "repeat of 061_43"),
    ("061_47", "f553R", "mizvd", "5char_code", "ink_clear", ""),
    ("061_48", "f553R", "nibvm", "5char_code", "ink_clear", ""),
    ("061_49", "f553R", "obzdg", "5char_code", "ink_clear", ""),
    ("061_50", "f553R", "fεpbq", "5char_code", "ink_clear", ""),
    ("061_51", "f553R", "γp", "prosign", "ink_clear", "period separator"),
    ("061_52", "f553R", "aεprl", "5char_code", "ink_clear", "corrected from upstream aεpvl; matches 061_01"),
]

# Undocumented 12:50 pm partial repeat of nara242-061 on f.554 left page
MSG_061_REPEAT_1250 = [
    ("rep_01", "f554L", "tzεiq", "5char_code", "ink_clear", "variant of 061_21 tzviq (3rd char ε vs v)"),
    ("rep_02", "f554L", "γp", "prosign", "ink_clear", "period separator"),
    ("rep_03", "f554L", "nzvfε", "5char_code", "ink_clear", "matches 061_23"),
    ("rep_04", "f554L", "pfrlz", "5char_code", "ink_clear", "matches 061_24"),
    ("rep_05", "f554L", "kitdl", "5char_code", "ink_clear", "matches 061_25"),
    ("rep_06", "f554L", "γp", "prosign", "ink_clear", "period separator"),
    ("rep_07", "f554L", "jdina", "5char_code", "ink_clear", "unaccented a vs 061_27 jdinα"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def calc_ic(seq: list[str] | str) -> float:
    c = collections.Counter(seq)
    n = len(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def compute_all() -> dict[str, Any]:
    scans_out = []
    for rec in NARA_SCANS:
        fp = IA_DIR / rec["file"]
        entry = dict(rec)
        if fp.is_file():
            entry["bytes"] = fp.stat().st_size
            entry["sha256"] = sha256_file(fp)
        else:
            entry["bytes"] = 0
            entry["sha256"] = ""
        scans_out.append(entry)

    # Restore SHAs from existing verified JSON in standalone mode
    vj_path = HERE / "verified_cat12015.json"
    if vj_path.is_file() and any(not s["sha256"] for s in scans_out):
        old = json.loads(vj_path.read_text(encoding="utf-8"))
        omap = {s["file"]: (s["bytes"], s["sha256"]) for s in old.get("nara_scans", []) if s.get("sha256")}
        for s in scans_out:
            if not s["sha256"] and s["file"] in omap:
                s["bytes"], s["sha256"] = omap[s["file"]]

    m60_5 = [r[2] for r in MSG_060_BODY if r[3] == "5char_code"]
    m61_5 = [r[2] for r in MSG_061_BODY if r[3] == "5char_code"]
    all_5 = m60_5 + m61_5

    # Position stats for m61 (43 five-letter groups)
    pos_stats = []
    for p in range(5):
        col = [g[p] for g in m61_5]
        c = collections.Counter(col)
        pos_stats.append({
            "pos": p,
            "ic": round(calc_ic(col), 4),
            "unique_chars": len(c),
            "top": [[k, v] for k, v in c.most_common(6)],
        })

    # Seeded Monte Carlo column-permutation test (20,000 trials, fixed seed 20261223)
    rng = random.Random(20261223)
    chars61 = list("".join(m61_5))
    obs_ics = [calc_ic([g[p] for g in m61_5]) for p in range(5)]
    obs_pos1 = obs_ics[1]
    ge_pos1 = 0
    ge_max = 0
    trials = 20000
    for _ in range(trials):
        rng.shuffle(chars61)
        ics = [calc_ic(chars61[p * 43:(p + 1) * 43]) for p in range(5)]
        if ics[1] >= obs_pos1 - 1e-12:
            ge_pos1 += 1
        if max(ics) >= obs_pos1 - 1e-12:
            ge_max += 1

    # Column-shuffled MC for exact repeats and Hamming-1 pairs
    uniq61 = sorted(set(m61_5))
    h1_pairs = []
    h2_pairs = []
    for i in range(len(uniq61)):
        for j in range(i + 1, len(uniq61)):
            a, b = uniq61[i], uniq61[j]
            d = sum(1 for x, y in zip(a, b) if x != y)
            if d == 1:
                h1_pairs.append([a, b])
            elif d == 2:
                h2_pairs.append([a, b])
    obs_eq = len(m61_5) - len(uniq61)

    cols = [[g[p] for g in m61_5] for p in range(5)]
    mc_eq = 0
    mc_h1 = 0
    for _ in range(trials):
        scols = [list(c) for c in cols]
        for c in scols:
            rng.shuffle(c)
        gs = ["".join(scols[p][i] for p in range(5)) for i in range(43)]
        if len(gs) - len(set(gs)) >= obs_eq:
            mc_eq += 1
        ug = list(set(gs))
        ch1 = 0
        for i in range(len(ug)):
            ai = ug[i]
            for j in range(i + 1, len(ug)):
                bj = ug[j]
                if ((ai[0] != bj[0]) + (ai[1] != bj[1]) + (ai[2] != bj[2]) + (ai[3] != bj[3]) + (ai[4] != bj[4])) == 1:
                    ch1 += 1
        if ch1 >= len(h1_pairs):
            mc_h1 += 1

    rep_counts = {k: v for k, v in sorted(collections.Counter(m61_5).items()) if v > 1}

    return {
        "catalogue_id": 12015,
        "title": "German wireless in five-letter groups with Greek letters, log of the Bismarck, 20 and 21 December 1915 (2 messages)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "prior_art": {
            "source_repo": "dbourdeau/cyphersolver",
            "path": "research/hunt_2026-12-22/nara_242/",
            "notes": "Initial catalogue card and transcriptions (nara242-060, nara242-061). This packet adds full-resolution ink verification, 4 primary-ink corrections/discoveries (aεprl closing match, γB prosign + reception-gap layout on f.552R, undocumented 12:50 pm partial repeat on f.554L, and f.549 war-diary note on missing orders for a new wireless cipher system), plus seeded Monte Carlo structural statistics.",
        },
        "nara_scans": scans_out,
        "counts": {
            "m60_4char_prefix": 2,
            "m60_5char_code": len(m60_5),
            "m60_reception_gaps": 2,
            "m60_prosigns": 2,
            "m61_5char_code": len(m61_5),
            "m61_unique_5char": len(uniq61),
            "m61_exact_repeat_instances": obs_eq,
            "m61_exact_repeat_types": len(rep_counts),
            "m61_prosigns": sum(1 for r in MSG_061_BODY if r[3] == "prosign"),
            "f554L_repeat_tokens": len(MSG_061_REPEAT_1250),
            "all_5char_code": len(all_5),
            "all_5char_alphabet_size": len(set("".join(all_5))),
            "m61_alphabet_size": len(set("".join(m61_5))),
            "m60_5char_alphabet_size": len(set("".join(m60_5))),
            "cross_msg_exact_overlap": len(set(m60_5) & set(m61_5)),
        },
        "stats_m61": {
            "global_ic": round(calc_ic("".join(m61_5)), 4),
            "pos_stats": pos_stats,
            "mc_seed": 20261223,
            "mc_trials": trials,
            "p_pos1_ic": round((ge_pos1 + 1) / (trials + 1), 5),
            "p_max_ic": round((ge_max + 1) / (trials + 1), 5),
            "p_exact_repeats": round((mc_eq + 1) / (trials + 1), 5),
            "p_hamming1": round((mc_h1 + 1) / (trials + 1), 5),
            "repeated_types": rep_counts,
            "hamming1_pairs": h1_pairs,
            "hamming2_pairs": h2_pairs,
        },
        "corrections_vs_upstream": [
            "nara242-061 closing group (f.553R bottom): reads aεprl (matching opening aεprl), not aεpvl.",
            "nara242-060 (f.552R): includes end-of-message prosign γB after fbtmz (omitted upstream); opening '...' is specifically reception-gap annotation 've i ?' + blank '?'.",
            "Undocumented 12:50 pm partial repeat on f.554L (dbnt->dapn): tzεiq γp nzvfε pfrlz kitdl γp jdina, confirming nzvfε pfrlz kitdl and recording variant tzεiq vs f.553L tzviq.",
            "War diary f.549 (22 Dec 1915): notes no orders on the new wireless cipher system arrived by post ('Da mit Post keine Befehle über neues Chiffriersystem eingegangen sind').",
        ],
    }


def emit_tsvs(data: dict[str, Any]) -> None:
    lines = [
        "# Cat 12015 verbatim ink-verified transcription (NARA RG 242 T1022 r240 ff. 552-554)",
        "token_id\tframe\tmessage\tkind\ttoken\tstatus\tnote",
    ]
    for r in MSG_060_BODY:
        lines.append(f"{r[0]}\t{r[1]}\tnara242-060\t{r[3]}\t{r[2]}\t{r[4]}\t{r[5]}")
    for r in MSG_061_BODY:
        lines.append(f"{r[0]}\t{r[1]}\tnara242-061\t{r[3]}\t{r[2]}\t{r[4]}\t{r[5]}")
    for r in MSG_061_REPEAT_1250:
        lines.append(f"{r[0]}\t{r[1]}\tf554L_1250_repeat\t{r[3]}\t{r[2]}\t{r[4]}\t{r[5]}")
    (HERE / "cat12015_tokens.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


def emit_report(data: dict[str, Any]) -> None:
    c = data["counts"]
    sm = data["stats_m61"]
    scan_rows = "\n".join(
        f"| `{s['file']}` | Roll {s['roll']} f. {s['frame']} ({s['date']}) | `{s['bytes']}` | `{s['sha256']}` |"
        for s in data["nara_scans"]
    )
    pos_rows = "\n".join(
        f"| pos {p['pos']} | `{p['ic']:.4f}` | `{p['unique_chars']}` | `{', '.join(f'{k}:{v}' for k, v in p['top'])}` |"
        for p in sm["pos_stats"]
    )
    corr_rows = "\n".join(f"- {x}" for x in data["corrections_vs_upstream"])
    m60_str = " ".join(r[2] for r in MSG_060_BODY)
    m61_str = " ".join(r[2] for r in MSG_061_BODY)
    rep_str = " ".join(r[2] for r in MSG_061_REPEAT_1250)

    rep = f"""# Catalogue 12015: Traffic Card — *Bismarck* Five-Letter Wireless with Greek Letters (20–21 Dec 1915)

## Summary

**Verdict: `TRAFFIC_CARD_ONLY`** — No codebook, key, or clear-text copy was found on `NARA RG 242, T1022, roll 240, ff. 545–556` or in online references. We completed full-resolution blind ink verification of both target messages (`nara242-060`, `nara242-061`), documented four concrete ink/context findings missed by the initial record, and quantified a strong positional-slot signature (`p = {sm['p_pos1_ic']:.5f}`).

## Prior Art

- Initial record and transcriptions originate in `dbourdeau/cyphersolver` (`research/hunt_2026-12-22/nara_242/`, record `bismarck_5`). No codebook or decipherment was located.

## Primary NARA Scans Inspected (SHA-256)

| File | Frame | Bytes | SHA-256 |
| --- | --- | ---: | --- |
{scan_rows}

## Corrections & Additions vs. Initial Record

{corr_rows}

## Verbatim Transcriptions (Ink-Verified)

- **`nara242-060` (`f.552R`, 20 Dec 1915, 6.42 pm, `1820`, `dbnt -> dapn`):**
  `{m60_str}`
- **`nara242-061` (`f.553L–R`, 21 Dec 1915, 12.41 pm, `1120`, `dbnt -> dapn`):**
  `{m61_str}`
- **12:50 pm partial repeat (`f.554L`, 21 Dec 1915, `dbnt -> dapn`):**
  `{rep_str}`

## Structural Diagnostics (`nara242-061`, {c['m61_5char_code']} five-letter groups, {c['m61_unique_5char']} unique)

- Global IC: **`{sm['global_ic']:.4f}`** (alphabet size `{c['m61_alphabet_size']}` in `m61`, `{c['all_5char_alphabet_size']}` combined with `m60`).
- Exact repeats: **`{c['m61_exact_repeat_instances']}`** instances across `{c['m61_exact_repeat_types']}` types (`{sm['repeated_types']}`), column-shuffled Monte Carlo (`{sm['mc_trials']}` trials, seed `{sm['mc_seed']}`): **`p = {sm['p_exact_repeats']:.5f}`**.
- Hamming-1 pairs: **`{len(sm['hamming1_pairs'])}`** (`{sm['hamming1_pairs']}`), **`p = {sm['p_hamming1']:.5f}`** (parallel clauses `vεdnü mptif uzfvm vdüwy` vs `vεdnü mnyif mptif azfvm vdüpy`).
- Positional inequality (`pos 1` IC = `{sm['pos_stats'][1]['ic']:.4f}`, only `{sm['pos_stats'][1]['unique_chars']}` unique chars; `ε` = `9/43`): **`p(IC[1]) = {sm['p_pos1_ic']:.5f}`**, **`p(max IC) = {sm['p_max_ic']:.5f}`**.
- Cross-message exact 5-letter overlap (`m60` vs `m61`): `{c['cross_msg_exact_overlap']}`.

| Position | IC | Unique chars | Top chars |
| --- | ---: | ---: | --- |
{pos_rows}

## Interpretation & Next Archival Lead

The sharp `pos 1` concentration (`ε, d, i, z, n` = 31/43), `7` exact repeats, and two parallel Hamming-1 phrase pairs point to a **position-structured five-letter naval codebook** (or statically substituted five-letter book) rather than a running-key or columnar transposition across groups. Check **BA-MA RM 5 / RM 65** (*Nordseevorpostenflottille* cipher orders referenced on `f.549`) and British **Room 40 / ADM 137** intercepts for 20–21 Dec 1915 (`dbnt -> dapn`, `1820` / `1120`).

## License

MIT License — Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
    (HERE / "REPORT_cat12015.md").write_text(rep, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Replay and optionally regenerate Cat #12015 deliverables.")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)
    data = compute_all()
    c = data["counts"]
    sm = data["stats_m61"]
    if args.write:
        (HERE / "verified_cat12015.json").write_text(
            json.dumps(data, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
        )
        emit_tsvs(data)
        emit_report(data)
        print("WROTE verified_cat12015.json, cat12015_tokens.tsv, REPORT_cat12015.md")
    else:
        print(
            f"REPLAY_OK (read-only) cat12015: m60={c['m60_4char_prefix']}x4+{c['m60_5char_code']}x5+{c['m60_reception_gaps']}gap, "
            f"m61={c['m61_5char_code']} ({c['m61_unique_5char']} uniq, {c['m61_exact_repeat_instances']} rep, p={sm['p_exact_repeats']:.5f}), "
            f"pos1_IC={sm['pos_stats'][1]['ic']:.4f} (p={sm['p_pos1_ic']:.5f}), "
            f"H1={len(sm['hamming1_pairs'])} (p={sm['p_hamming1']:.5f}), rep_1250={c['f554L_repeat_tokens']}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
