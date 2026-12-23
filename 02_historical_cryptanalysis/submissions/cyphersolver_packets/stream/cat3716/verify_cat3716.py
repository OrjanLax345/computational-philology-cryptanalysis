#!/usr/bin/env python3
"""Standalone verifier for cat3716 (Bryggen handle B392, face A: lsrlrsr:).

Works both inside the working sortie folder and standalone in a mirrored packet
directory (via STATIC_WHITELIST fallback when packet_manifest.json is absent).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

STATIC_WHITELIST = [
    "REPORT_cat3716.md",
    "cat3716_groups.tsv",
    "cat3716_verified.json",
    "replay_cat3716.py",
    "verify_cat3716.py",
    "LICENSE",
]

EXPECTED_SOURCE_SHAS = {
    "MOM_1805_Bergen_survey.pdf": "dff265da796a84db4e286c6478587275eae2e81695e1da9a21b072ab5d401eff",
    "Nordby_2018_Lonnruner.pdf": "bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    checks: list[tuple[str, bool, str]] = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))

    mp = here / "packet_manifest.json"
    if mp.is_file():
        wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST
    missing = [f for f in wl if not (here / f).is_file() or (here / f).stat().st_size == 0]
    rec("whitelist_files_present_nonempty", not missing, f"missing={missing}")

    tsv_p = here / "cat3716_groups.tsv"
    lines = [
        ln for ln in tsv_p.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    ids = [r["rune_id"] for r in rows]
    rec("tsv_eight_rows_r1_to_term", ids == ["r.1", "r.2", "r.3", "r.4", "r.5", "r.6", "r.7", "term"], f"ids={ids}")
    rec("tsv_no_duplicate_ids", len(ids) == len(set(ids)))

    vj = json.loads((here / "cat3716_verified.json").read_text(encoding="utf-8"))
    sys.path.insert(0, str(here))
    import replay_cat3716 as rep

    recomputed = rep.run_analysis(here)
    rec("verdict_is_traffic_card_only", vj["verdict"] == "TRAFFIC_CARD_ONLY" == recomputed["verdict"])
    rec(
        "jv_space_matches_replay",
        vj["jotunvillur_space"]["meiri_fwd_unique"] == recomputed["jotunvillur_space"]["meiri_fwd_unique"] == 7776
        and vj["jotunvillur_space"]["minni_fwd_unique"] == recomputed["jotunvillur_space"]["minni_fwd_unique"] == 648
        and vj["jotunvillur_space"]["total_jv_unique_evaluated"] == 16848,
    )
    rec("zero_7rune_lexicon_hits", recomputed["lexicon_7_hits_count"] == 0)
    rec("zero_caesar_hits", recomputed["caesar_yf16_hits_count"] == 0)
    rec("zero_phrase_hits", recomputed["two_word_phrase_hits"]["meiri_fwd_count"] == 0 and recomputed["two_word_phrase_hits"]["minni_fwd_count"] == 0)
    rec("nordby_p337_samples_verified", all(recomputed["nordby_sample_rows_verified"].values()))

    # R1: verify t != þ in both JV tables
    rec(
        "r1_no_t_thorn_confusion",
        rep.JV_MEIRI_ENC["t"] == "r" and rep.JV_MEIRI_ENC["þ"] == "s"
        and rep.JV_MINNI_ENC["t"] == "þ" and rep.JV_MINNI_ENC["þ"] == "l",
    )

    # Exact Sigurðr Hamming check parity
    sih = recomputed["sigurd_forward_encryption_check"][0]
    rec(
        "sigurþr_hamming_verified",
        sih["plaintext"] == "sihurþr"
        and sih["meiri_encrypted"] == "lslrþsþ"
        and sih["meiri_hamming_vs_lsrlrsr"] == 4
        and sih["minni_encrypted"] == "rlrþsls"
        and sih["minni_hamming_vs_lsrlrsr"] == 6,
    )

    rec_shas = {e["file"]: e["sha256"] for e in vj.get("source_artifacts", [])}
    rec("source_sha256_in_json", all(rec_shas.get(fn) == d for fn, d in EXPECTED_SOURCE_SHAS.items()))
    rep_low = (here / "REPORT_cat3716.md").read_text(encoding="utf-8").lower()
    rec("source_sha256_inline_in_report", all(d in rep_low for d in EXPECTED_SOURCE_SHAS.values()))

    mom_fp = here / "_ia" / "MOM_1805_Bergen_survey.pdf"
    disk_ok = (not mom_fp.is_file()) or (sha256_file(mom_fp) == EXPECTED_SOURCE_SHAS["MOM_1805_Bergen_survey.pdf"])
    rec("local_ia_sha256_match", disk_ok)

    rep_raw = (here / "REPORT_cat3716.md").read_text(encoding="utf-8")
    rec("report_mit_license_present", "MIT License" in rep_raw)
    rec("report_ai_credit_clean", "Google Gemini (via Google Antigravity)" in rep_raw)

    failed = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" ({detail})" if detail else ""))
    print(f"\nVERIFY_CAT3716: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)} PASS, {len(failed)} FAIL)")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
