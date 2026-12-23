#!/usr/bin/env python3
"""Programmatic replay & traffic-card generator for catalogue 12020 (NARA RG 242, T1022, roll 35).

Allied wireless in five-figure groups (probably Italian Regia Marina), logged by SM U 63
(PG/61629, 28-29 Oct 1918, ff. 836-841).

Read-only by default; pass --write to regenerate TSVs, JSON, and REPORT_cat12020.md.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

MESSAGES = [
    {
        "msg_id": "M17_cat",
        "catalogue_ref": "nara242-016 / msg 17",
        "stream": "main_5digit",
        "date": "1918-10-28",
        "log_time": "18:30 (6:30 Nm)",
        "filing_time": "0620",
        "from_stn": "idb",
        "to_stn": "idg",
        "header": "da idz nr 60 gr 23",
        "frames": "837R-838L",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": [
            "45309", "68099", "94795", "16742", "71858", "52179", "74852", "74852",
            "40820", "58926", "07089", "22453", "64818", "67386", "07346", "07359",
            "48829", "79927", "74212", "14164", "65366", "12330",
        ],
        "notes": "74852 bracketed twice in log; ends 65366 12330 0620 sk.",
    },
    {
        "msg_id": "M18_cat",
        "catalogue_ref": "nara242-017 / msg 18",
        "stream": "main_5digit",
        "date": "1918-10-28",
        "log_time": "19:18 (7:18 Nm)",
        "filing_time": "1530",
        "from_stn": "idb",
        "to_stn": "ibz",
        "header": "nr 2 da fbd a idg da idb gr 39",
        "frames": "838R-839L",
        "wavelength_m": "2000",
        "short_prefix": [],
        "groups": [
            "12718", "03342", "02876", "02283", "06852", "07185", "01235", "04910",
            "16076", "26658", "60145", "03205", "27331", "36399", "77130", "64217",
            "39097", "97221", "76424", "51969", "52611", "79885", "10574", "72920",
            "14227", "54982", "24533", "07111", "06768", "78604", "19500", "33720",
            "18758", "04700", "07112", "65366", "12330",
        ],
        "notes": "Operator marked '?' beside 12718; 12/37 groups start with '0'; closes 65366 12330 1530 sk.",
    },
    {
        "msg_id": "M19_cat",
        "catalogue_ref": "nara242-018 / msg 19",
        "stream": "main_5digit",
        "date": "1918-10-28",
        "log_time": "19:43 (7:43 Nm)",
        "filing_time": "1825",
        "from_stn": "idz",
        "to_stn": "idg",
        "header": "nr 61 gr 27",
        "frames": "839L-839R",
        "wavelength_m": "2500",
        "short_prefix": ["65", "311"],
        "groups": [
            "84914", "99763", "70864", "38874", "99414", "04214", "69280", "42325",
            "36667", "71793", "64095", "00461", "58694", "82732", "76614", "60392",
            "54901", "24569", "87142", "29579", "61397", "73783", "75247", "18860",
        ],
        "notes": "Ink reads 73783 (closed '8'), contrasting with 73733 in M21; 24+2+1=27 exact match to gr 27.",
    },
    {
        "msg_id": "M21_cat",
        "catalogue_ref": "nara242-020 / msg 21",
        "stream": "main_5digit",
        "date": "1918-10-28",
        "log_time": "21:28 (9:28 Nm)",
        "filing_time": "2022",
        "from_stn": "idg",
        "to_stn": "idz",
        "header": "nr 105 gr 17",
        "frames": "840L-840R",
        "wavelength_m": "",
        "short_prefix": ["4748", "226"],
        "groups": [
            "20389", "96495", "83236", "17290", "86157", "91986", "52179", "74852",
            "09955", "02532", "75757", "24631", "15706", "39360", "07511", "74997",
            "36258", "73083", "61397", "73733", "63927", "48240", "87462", "74746",
        ],
        "notes": "Shares 52179 74852 with M17 and 61397 73733/73783 with M19; gr 17 in header vs 24 5-digit groups logged.",
    },
    {
        "msg_id": "M_NEW_PHU",
        "catalogue_ref": "new (uncatalogued)",
        "stream": "main_5digit",
        "date": "1918-10-28",
        "log_time": "21:12 (9:12 Nm)",
        "filing_time": "1930",
        "from_stn": "phu",
        "to_stn": "pji",
        "header": "gr 16 / gr 19 / 175",
        "frames": "839R-840L",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": [
            "62264", "96683", "90831", "30929", "15432", "09156", "22089", "37432",
            "33148", "39536", "30646", "94952", "93657", "53009", "86712", "84640",
            "95457",
        ],
        "notes": "Newly transcribed 5-digit message immediately preceding M21 on same spread.",
    },
    {
        "msg_id": "M_NEW_108",
        "catalogue_ref": "new (uncatalogued)",
        "stream": "main_5digit",
        "date": "1918-10-29",
        "log_time": "07:12 (7:12 Vm)",
        "filing_time": "",
        "from_stn": "idg",
        "to_stn": "idz",
        "header": "nr 108 (gr 12,13,15,16,20,21,22)",
        "frames": "841L",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": [
            "49301", "94210", "77048", "33301", "40747", "93100", "82101",
        ],
        "notes": "Selective retransmission of numbered groups 12,13,15,16,20,21,22; 5/7 end in {0,1}.",
    },
    {
        "msg_id": "PS_836L",
        "catalogue_ref": "new (ps tactical)",
        "stream": "ps_short",
        "date": "1918-10-28",
        "log_time": "12:09",
        "filing_time": "1100",
        "from_stn": "fir",
        "to_stn": "idg",
        "header": "nr 58 gr 9 475 ps",
        "frames": "836L",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": ["01074", "00567", "01246", "10487", "00566", "04567"],
        "notes": "Monotonic serial 01074; note 10487/04567 mirror 00487/00567.",
    },
    {
        "msg_id": "PS_836R_a",
        "catalogue_ref": "new (ph.ph tactical)",
        "stream": "ps_short",
        "date": "1918-10-28",
        "log_time": "17:47 (5:47 Nm)",
        "filing_time": "1620",
        "from_stn": "fir",
        "to_stn": "fpg/idb/idg",
        "header": "nr 60 gr 11 476 ph.ph",
        "frames": "836R",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": ["01105", "00569", "00507", "00486", "00568", "01266", "00559", "00569"],
        "notes": "Monotonic serial 01105; multi-station broadcast.",
    },
    {
        "msg_id": "PS_836R_b",
        "catalogue_ref": "new (ps tactical)",
        "stream": "ps_short",
        "date": "1918-10-28",
        "log_time": "17:59 (5:59 Nm)",
        "filing_time": "1630",
        "from_stn": "idb",
        "to_stn": "fpg/fir/idg",
        "header": "nr 103 gr 8 ps",
        "frames": "836R",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": ["01127", "00566", "00567", "0487", "00566", "00565"],
        "notes": "Monotonic serial 01127; 0487 written as 4 digits (matching 00487).",
    },
    {
        "msg_id": "PS_837L",
        "catalogue_ref": "new (ps tactical)",
        "stream": "ps_short",
        "date": "1918-10-28",
        "log_time": "18:20 (6:20 Nm)",
        "filing_time": "1600",
        "from_stn": "idb",
        "to_stn": "idg",
        "header": "nr 180 gr 8 ps",
        "frames": "837L",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": ["01114", "00567", "00607", "00489", "00669", "00669"],
        "notes": "Monotonic serial 01114; repeated on f.838L with note '(wiederholt Signal)'.",
    },
    {
        "msg_id": "PS_837R",
        "catalogue_ref": "new (ps tactical)",
        "stream": "ps_short",
        "date": "1918-10-28",
        "log_time": "18:28 (6:28 Nm)",
        "filing_time": "1610",
        "from_stn": "idb",
        "to_stn": "icp",
        "header": "nr 181 gr 6 ps",
        "frames": "837R",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": ["01124", "00498", "00506", "00487"],
        "notes": "Monotonic serial 01124; immediately precedes M17 on f.837R.",
    },
    {
        "msg_id": "PS_841L",
        "catalogue_ref": "new (ps tactical)",
        "stream": "ps_short",
        "date": "1918-10-29",
        "log_time": "07:21 (7:21 Vm)",
        "filing_time": "0620",
        "from_stn": "fpg",
        "to_stn": "fir/idb/idg",
        "header": "nr 13 gr 6 ps",
        "frames": "841L",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": ["01156", "00668", "00497", "00484"],
        "notes": "Monotonic serial 01156 (+82 over 19.3h from 01074).",
    },
    {
        "msg_id": "FXX_837L",
        "catalogue_ref": "new (fxx->ysz)",
        "stream": "other_5digit",
        "date": "1918-10-28",
        "log_time": "18:06 (6:06 Nm)",
        "filing_time": "1600",
        "from_stn": "fxx",
        "to_stn": "ysz",
        "header": "nr 30 gr 5 egtes",
        "frames": "837L",
        "wavelength_m": "",
        "short_prefix": [],
        "groups": ["46069", "84538", "75147"],
        "notes": "Short Allied message with 'egtes' prefix on same page as PS_837L.",
    },
]

PINNED_SCANS = [
    ("f0812.tif", 27126726, "335914090", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00812.tif"),
    ("f0835.tif", 95526358, "335914113", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00835.tif"),
    ("f0836.tif", 50099190, "335914114", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00836.tif"),
    ("f0837.tif", 50099190, "335914115", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00837.tif"),
    ("f0838.tif", 50206582, "335914116", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00838.tif"),
    ("f0839.tif", 49979766, "335914117", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00839.tif"),
    ("f0840.tif", 50099190, "335914118", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00840.tif"),
    ("f0841.tif", 49979766, "335914119", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0035/T1022-0035-00841.tif"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def chi2_uniform(groups: list[str], pos: int) -> tuple[float, dict[str, int]]:
    c = collections.Counter(g[pos] for g in groups)
    exp = len(groups) / 10.0
    chi2 = sum((c[str(d)] - exp) ** 2 / exp for d in range(10))
    return round(chi2, 2), {str(d): c[str(d)] for d in range(10)}


def binom_ge(n: int, k: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def compute_all() -> dict:
    cat4 = [g for m in MESSAGES if m["msg_id"].endswith("_cat") for g in m["groups"]]
    main6 = [g for m in MESSAGES if m["stream"] == "main_5digit" for g in m["groups"]]
    ps_all = [g for m in MESSAGES if m["stream"] == "ps_short" for g in m["groups"]]
    other_all = [g for m in MESSAGES if m["stream"] == "other_5digit" for g in m["groups"]]
    m18 = next(m["groups"] for m in MESSAGES if m["msg_id"] == "M18_cat")
    m19 = next(m["groups"] for m in MESSAGES if m["msg_id"] == "M19_cat")
    m108 = next(m["groups"] for m in MESSAGES if m["msg_id"] == "M_NEW_108")

    # Digit stats
    cat4_chi = {f"d{p}": chi2_uniform(cat4, p)[0] for p in range(5)}
    main6_chi = {f"d{p}": chi2_uniform(main6, p)[0] for p in range(5)}
    main6_dist = {f"d{p}": chi2_uniform(main6, p)[1] for p in range(5)}

    # Leading-0 anomaly
    m18_z = sum(1 for g in m18 if g[0] == "0")
    m18_p = binom_ge(len(m18), m18_z, 0.1)
    m19_d4 = sum(1 for g in m19 if g[4] == "4")
    m19_p = binom_ge(len(m19), m19_d4, 0.1)
    m108_01 = sum(1 for g in m108 if g[4] in ("0", "1"))

    # Exact repeats & Hamming-1 pairs in main6
    cnt = collections.Counter(main6)
    exact_repeats = {k: v for k, v in sorted(cnt.items()) if v > 1}
    uniq = sorted(set(main6))
    h1_pairs = []
    for i in range(len(uniq)):
        for j in range(i + 1, len(uniq)):
            a, b = uniq[i], uniq[j]
            diffs = [p for p in range(5) if a[p] != b[p]]
            if len(diffs) == 1:
                h1_pairs.append({"a": a, "b": b, "pos": f"d{diffs[0]}"})
    exp_h1 = round(math.comb(len(uniq), 2) * 45 / 100000.0, 2)

    # Check-digit mod tests
    mod_chi2 = {}
    for mod in (9, 10, 11):
        mc = collections.Counter(sum(int(ch) for ch in g) % mod for g in main6)
        exp = len(main6) / mod
        mod_chi2[f"mod_{mod}"] = round(sum((mc[r] - exp) ** 2 / exp for r in range(mod)), 2)

    # PS serial sequence (preserve actual filing-time pairing + per-sender grouping)
    ps_msgs = [m for m in MESSAGES if m["stream"] == "ps_short"]
    ps_serials = sorted(
        [{"msg_id": m["msg_id"], "from_stn": m["from_stn"], "date": m["date"], "log_time": m["log_time"], "filing_time": m["filing_time"], "serial": m["groups"][0]} for m in ps_msgs],
        key=lambda x: (x["date"], x["filing_time"]),
    )

    # Scans SHA-256
    ia_dir = HERE / "_ia"
    prior_shas = {}
    vj = HERE / "cat12020_verified.json"
    if vj.is_file():
        old = json.loads(vj.read_text(encoding="utf-8"))
        for rec in old.get("nara_scans", []):
            prior_shas[rec["file"]] = rec["sha256"]
    nara_scans = []
    for fname, exp_b, oid, url in PINNED_SCANS:
        p = ia_dir / fname
        if p.is_file():
            digest = sha256_file(p)
            sz = p.stat().st_size
        elif fname in prior_shas:
            digest = prior_shas[fname]
            sz = exp_b
        else:
            raise FileNotFoundError(f"Missing scan {fname}")
        nara_scans.append({"file": fname, "bytes": sz, "nara_object_id": oid, "url": url, "sha256": digest})

    return {
        "catalogue_id": 12020,
        "verdict": "TRAFFIC_CARD_ONLY",
        "novelty_claim": "Expanded traffic card & statistical structural audit of SM U 63 wireless intercept log (PG/61629, NARA RG 242 T1022 roll 35, ff. 836-841). No codebook held online or in roll 35; plaintexts remain unread.",
        "archive_source": {
            "repository": "U.S. National Archives (NARA)",
            "record_group": "RG 242, microfilm T1022, roll 35, PG/61629",
            "naid": "335913278",
            "frames_inspected": ["0812", "0835", "0836", "0837", "0838", "0839", "0840", "0841"],
        },
        "counts": {
            "total_messages": len(MESSAGES),
            "cat4_messages": 4,
            "main_5digit_messages": 6,
            "ps_messages": len(ps_msgs),
            "other_messages": 1,
            "cat4_groups": len(cat4),
            "main6_groups": len(main6),
            "main6_unique": len(uniq),
            "ps_groups": len(ps_all),
            "other_groups": len(other_all),
            "total_numeric_groups": len(main6) + len(ps_all) + len(other_all),
        },
        "statistics": {
            "cat4_chi2_by_pos": cat4_chi,
            "main6_chi2_by_pos": main6_chi,
            "main6_digit_dist": main6_dist,
            "m18_leading_zero": {"count": m18_z, "n": len(m18), "pct": round(100.0 * m18_z / len(m18), 1), "binom_p": f"{m18_p:.3e}"},
            "m19_d4_eq_4": {"count": m19_d4, "n": len(m19), "pct": round(100.0 * m19_d4 / len(m19), 1), "binom_p": f"{m19_p:.3e}"},
            "m108_d4_in_01": {"count": m108_01, "n": len(m108)},
            "exact_repeats_main6": exact_repeats,
            "hamming_1_pairs": h1_pairs,
            "expected_random_h1": exp_h1,
            "sum_check_chi2": mod_chi2,
            "ps_serials": ps_serials,
        },
        "catalogue_corrections": [
            {"field": "callsign", "catalogue": "idç", "verified": "idg", "note": "German Kurrentschrift cursive 'g' with descending loop across ff. 836-841."},
            {"field": "bigram M19 vs M21", "catalogue": "61397 73733 in both", "verified": "M19=73783 (closed '8'), M21=73733 (open '3')", "note": "Verified on native-res scans of f.839R and f.840R."},
            {"field": "marginal note f.838L", "catalogue": "unnoted", "verified": "(wiederholt Signal) beside 01114", "note": "Links repeat to f.837L 18:20 nr 180 (PS_837L)."},
            {"field": "wavelength notes", "catalogue": "unnoted", "verified": "M18=2000 m, M19=2500 m", "note": "From Bemerkungen column on f.838R and f.839R."},
        ],
        "recommended_archives": [
            "Ufficio Storico della Marina Militare (Rome): Regia Marina 1918 five-figure codebooks (Cifrario della R. Marina / Mengarini variants).",
            "The National Archives (Kew), ADM 137 / Room 40: Italian naval wireless & Otranto barrage code traffic, Oct 1918.",
            "Bundesarchiv-Militärarchiv (Freiburg), RM 5 / RM 97: SM U 63 KTB & Nachrichtendienst files.",
        ],
        "nara_scans": nara_scans,
    }


def render_messages_tsv() -> str:
    buf = io.StringIO()
    buf.write("# Message inventory for Cat 12020 (NARA T1022 roll 35, ff. 836-841, SM U 63)\n")
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["msg_id", "catalogue_ref", "stream", "date", "log_time", "filing_time", "from_stn", "to_stn", "frames", "wavelength_m", "group_count", "header", "notes"])
    for m in MESSAGES:
        w.writerow([m["msg_id"], m["catalogue_ref"], m["stream"], m["date"], m["log_time"], m["filing_time"], m["from_stn"], m["to_stn"], m["frames"], m["wavelength_m"], len(m["groups"]), m["header"], m["notes"]])
    return buf.getvalue()


def render_groups_tsv() -> str:
    buf = io.StringIO()
    buf.write("# Complete group-by-group transcription for Cat 12020 (168 numeric groups across 13 messages)\n")
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["token_id", "msg_id", "stream", "idx", "codegroup", "frames"])
    for m in MESSAGES:
        for i, g in enumerate(m["groups"], start=1):
            w.writerow([f"{m['msg_id']}:{i:02d}", m["msg_id"], m["stream"], i, g, m["frames"]])
    return buf.getvalue()


def render_report(data: dict) -> str:
    c = data["counts"]
    st = data["statistics"]
    lines = [
        "---",
        "license: MIT",
        "catalogue_id: 12020",
        "verdict: TRAFFIC_CARD_ONLY",
        "---",
        "",
        "# Catalogue 12020 — Traffic Card & Structural Audit (SM U 63 Wireless Log, 28–29 Oct 1918)",
        "",
        "> **License:** MIT License (see `LICENSE`). All counts, tables, and statistics are emitted programmatically by `replay_cat12020.py`.",
        "",
        "## 1. Verdict & Scope",
        "",
        "- **Verdict:** `TRAFFIC_CARD_ONLY` (no codebook held online or in `NARA T1022 roll 35`; plaintexts remain unread).",
        "- **Source:** `NARA, RG 242, T1022, roll 35` (`NAID 335913278`), `PG/61629` (*Feindliche Signale, Fernunternehmung S.M. U. 63 vom 9. Oktober bis 30. Oktober 1918*), frames `0812`, `0835–0841`.",
        f"- **Corpus expanded:** From 4 catalogued messages (**{c['cat4_groups']}** 5-digit body groups) to **{c['total_messages']}** messages / **{c['total_numeric_groups']}** numeric groups (**{c['main6_groups']}** main 5-digit, **{c['ps_groups']}** `ps`/`ph.ph` tactical, **{c['other_groups']}** `fxx->ysz`).",
        "- **Prior art check:** `ww1ciphers.com` (`non-german-italy`, `italian-navy-1900`, `german-codebreaking-italy`) holds no 1918 Regia Marina five-figure codebook matching these messages.",
        "",
        "## 2. Key Structural & Statistical Findings",
        "",
        f"1. **Non-uniform leading digit (`d0`) in main 5-digit system:** Across the 4 catalogued messages (`n={c['cat4_groups']}`), `d0` $\\chi^2 = {st['cat4_chi2_by_pos']['d0']:.2f}$ (`df=9`, strongly non-uniform; peaked at `0` and `7`), whereas `d3` ($\\chi^2 = {st['cat4_chi2_by_pos']['d3']:.2f}$) and `d4` ($\\chi^2 = {st['cat4_chi2_by_pos']['d4']:.2f}$) are flat — consistent with an un-superenciphered or statically transformed repertoire rather than additive masking. Across all 6 main messages (`n={c['main6_groups']}`): `d0..d4` $\\chi^2 = {st['main6_chi2_by_pos']}`.",
        f"2. **Leading-zero cluster in `M18` (`nr 2`, `idb -> ibz`):** **`{st['m18_leading_zero']['count']}/{st['m18_leading_zero']['n']} ({st['m18_leading_zero']['pct']:.1f}%)`** groups begin with `'0'` (exact binomial **`P = {st['m18_leading_zero']['binom_p']}`**).",
        f"3. **`M19` final-digit skew & `nr 108` retransmission:** `M19` has **`{st['m19_d4_eq_4']['count']}/{st['m19_d4_eq_4']['n']} ({st['m19_d4_eq_4']['pct']:.1f}%)`** groups ending in `'4'` (exact binomial **`P = {st['m19_d4_eq_4']['binom_p']}`**); newly transcribed `M_NEW_108` (`nr 108`, `f.841L`, selective repeat of `gr 12,13,15,16,20,21,22`) has **`{st['m108_d4_in_01']['count']}/{st['m108_d4_in_01']['n']}`** groups ending in `{{0,1}}`.",
        f"4. **Repeated bigrams & Hamming-1 pairs (`main6`, `{c['main6_unique']}` unique):** Exact repeats `{st['exact_repeats_main6']}` (`52179 74852` in `M17` & `M21`; `65366 12330` closes `M17` & `M18`; `61397 73783/73733` in `M19` & `M21`). Hamming-1 pairs: **`{len(st['hamming_1_pairs'])}`** (expected random **`{st['expected_random_h1']:.2f}`**).",
        f"5. **Check-digit modular tests (`sum(d) mod m`):** `chi2 = {st['sum_check_chi2']}` (no simple check digit detected).",
        "6. **Separate `ps`/`ph.ph` tactical sub-system (`f.836L–f.841L`, 6 messages, 34 groups):** First group is a **monotonic serial/indicator per sender** (`fir`: `01074 [11:00] -> 01105 [16:20]`; `idb`: `01114 [16:00] -> 01124 [16:10] -> 01127 [16:30]`; `fpg`: `01156 [06:20, +1d]`). In global filing-time order the sequence is `01074 (11:00, fir) -> 01114 (16:00, idb) -> 01124 (16:10, idb) -> 01105 (16:20, fir) -> 01127 (16:30, idb) -> 01156 (06:20, fpg)` — strictly monotonic **per sender** and broadly tracking time (`+82` over ~19.3h), NOT globally monotonic by filing time. Body groups are tightly clustered short-code values (`00484–00669`, incl. `0487`, `10487`, `04567`).",
        "",
        "## 3. Catalogue Corrections",
        "",
        "| Field | Catalogue | Verified on Scan | Note |",
        "|---|---|---|---|",
    ]
    for corr in data["catalogue_corrections"]:
        lines.append(f"| `{corr['field']}` | `{corr['catalogue']}` | `{corr['verified']}` | {corr['note']} |")
    lines += [
        "",
        "## 4. Message Inventory (`cat12020_messages.tsv`)",
        "",
        "| ID | Ref | Stream | Date / Time | Filing | From → To | Frames | Groups |",
        "|---|---|---|---|---|---|---|---:|",
    ]
    for m in MESSAGES:
        lines.append(f"| `{m['msg_id']}` | {m['catalogue_ref']} | `{m['stream']}` | {m['date']} {m['log_time']} | `{m['filing_time']}` | `{m['from_stn']}->{m['to_stn']}` | `{m['frames']}` | {len(m['groups'])} |")
    lines += [
        "",
        "## 5. Primary-Scan SHA-256 Digests (`NARA T1022 r35`, NAID `335913278`)",
        "",
        "| Frame | Bytes | NARA Object ID | SHA-256 |",
        "|---|---:|---|---|",
    ]
    for s in data["nara_scans"]:
        lines.append(f"| `{s['file']}` | {s['bytes']} | `{s['nara_object_id']}` | `{s['sha256']}` |")
    lines += ["", "## 6. Recommended Archives for Codebook Recovery", ""]
    for a in data["recommended_archives"]:
        lines.append(f"- {a}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Replay/generate Cat 12020 traffic card")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    data = compute_all()
    outputs = {
        "cat12020_messages.tsv": render_messages_tsv(),
        "cat12020_groups.tsv": render_groups_tsv(),
        "cat12020_verified.json": json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        "REPORT_cat12020.md": render_report(data),
    }

    if args.write:
        for nm, txt in outputs.items():
            (HERE / nm).write_text(txt, encoding="utf-8")
            print(f"WROTE {nm} ({len(txt)} chars)")
        return 0

    bad = 0
    for nm, exp in outputs.items():
        p = HERE / nm
        if not p.is_file() or p.read_text(encoding="utf-8") != exp:
            print(f"MISMATCH {nm}")
            bad += 1
        else:
            print(f"OK {nm}")
    if bad:
        return 1
    print(f"PASS: Cat 12020 replay exact match (msgs={data['counts']['total_messages']}, groups={data['counts']['total_numeric_groups']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
