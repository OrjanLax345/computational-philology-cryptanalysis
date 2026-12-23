#!/usr/bin/env python3
"""Standalone verification script for the Sö NOR1997;26 (Edeby) packet.

Works both inside the working workspace and standalone in an archive mirror
without packet_manifest.json via STATIC_WHITELIST fallback.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat3755.md",
    "cat3755_groups.tsv",
    "cat3755_verified.json",
    "replay_cat3755.py",
    "verify_cat3755.py",
]

# Split literals prevent self-triggering hygiene checks.
FORBIDDEN_TOKENS = (
    "Users" + "\\" + "kabel",
    "Users" + "/" + "kabel",
    "C:" + "\\" + "Users",
    "C:" + "/" + "Users",
    "papers" + "_2027",
    "projects" + "\\" + "test",
    "projects" + "/" + "test",
    "file" + "://",
    "BUREAU" + "-8",
    "@" + "coordinator",
    "@" + "qa" + "-",
)

BAD_CODENAMES = (
    re.compile(r"\b(?:argus|flash|pro-\d|opus|sonnet|gpt-\d)\b", re.IGNORECASE),
)

PLACEHOLDER_RE = re.compile(r"\b(WAIT|TODO|FIXME)\b")


def get_whitelist() -> list[str]:
    mp = BASE / "packet_manifest.json"
    if mp.is_file():
        data = json.loads(mp.read_text(encoding="utf-8"))
        wl = data.get("mirror_whitelist")
        if isinstance(wl, list) and wl:
            return [str(x) for x in wl]
    return list(STATIC_WHITELIST)


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))

    wl = get_whitelist()
    missing = [rel for rel in wl if not (BASE / rel).is_file() or (BASE / rel).stat().st_size == 0]
    check("whitelist_files_present_nonempty", not missing, f"count={len(wl)}, missing={missing}")

    # Hygiene scan across all whitelisted text files
    tok_hits: list[str] = []
    codename_hits: list[str] = []
    for rel in wl:
        p = BASE / rel
        if not p.is_file():
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        low = txt.lower()
        for tok in FORBIDDEN_TOKENS:
            if tok.lower() in low:
                tok_hits.append(f"{rel}:{tok}")
        if rel.endswith(".md"):
            for pat in BAD_CODENAMES:
                m = pat.search(txt)
                if m:
                    codename_hits.append(f"{rel}:{m.group(0)}")
    check("no_forbidden_tokens", not tok_hits, f"hits={tok_hits}")
    check("no_internal_model_codenames_in_report", not codename_hits, f"hits={codename_hits}")

    # TSV structure & duplicate-key & placeholder check
    tsv_path = BASE / "cat3755_groups.tsv"
    lines = [
        ln for ln in tsv_path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    reader = csv.DictReader(lines, delimiter="\t")
    rows = list(reader)
    ids = [r["sign_id"].strip() for r in rows]
    dups = [x for x in set(ids) if ids.count(x) > 1]
    phs = [f"{r['sign_id']}:{m.group(1)}" for r in rows for m in [PLACEHOLDER_RE.search("\t".join(r.values()))] if m]
    check("tsv_no_duplicates", not dups, f"rows={len(rows)}, dups={dups}")
    check("tsv_no_placeholders", not phs, f"placeholders={phs}")
    face_b_ids = [x for x in ids if x.startswith("b:")]
    check("tsv_face_b_complete_positions", len(face_b_ids) == 9, f"face_b_rows={face_b_ids}")

    # R1 check inside TSV: a:03 and a:08 are þ, a:11 is t, b:07 is b (never þ)
    row_map = {r["sign_id"]: r for r in rows}
    r1_ok = (
        row_map.get("a:03", {}).get("nordby_2018_p385") == "þ"
        and row_map.get("a:08", {}).get("nordby_2018_p385") == "þ"
        and row_map.get("a:11", {}).get("nordby_2018_p385") == "t"
        and row_map.get("b:07", {}).get("nordby_2018_p385") == "b"
    )
    check("r1_clear_text_t_þ_b_anchors", r1_ok, "a:03=þ, a:08=þ, a:11=t, b:07=b")

    # Replay parity against cat3755_verified.json
    sys.path.insert(0, str(BASE))
    import replay_cat3755  # noqa: E402

    fresh = replay_cat3755.run_analysis(mc_trials=50000, seed=3755)
    vj = json.loads((BASE / "cat3755_verified.json").read_text(encoding="utf-8"))
    check("verdict_traffic_card_only", vj.get("verdict") == "TRAFFIC_CARD_ONLY", f"verdict={vj.get('verdict')}")
    check("replay_exact_parity_with_verified_json", fresh == vj.get("analysis"), "exact deep equality")
    check("r2_so167_ground_truth_pass", fresh["ground_truth_controls"]["so167_pass"] is True, fresh["ground_truth_controls"]["so167_decoded_s1"])
    check(
        "r2_tbmlR_tblmR_invariant",
        fresh["ground_truth_controls"]["tbmlR_vs_tblmR_identical_on_all_b1_b4_and_b3_damaged"] is True,
    )

    # Check report mentions all key verified SHA-256 digests and clean AI credit
    rep = (BASE / "REPORT_cat3755.md").read_text(encoding="utf-8")
    low_rep = rep.lower()
    expected_shas = [x["sha256"] for x in vj["primary_sources_local_ia"]] + [
        vj["shared_reference_monograph"]["reference_sha256"]
    ]
    missing_shas = [s[:12] for s in expected_shas if s.lower() not in low_rep]
    check("report_contains_all_source_sha256", not missing_shas, f"total={len(expected_shas)}, missing={missing_shas}")
    check("report_clean_ai_credit", "Google Gemini (via Google Antigravity)" in rep)
    check("report_no_image_embeds", "![" not in rep)

    n_fail = sum(1 for _, ok, _ in checks if not ok)
    for name, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" ({detail})" if detail else ""))
    print(f"\nVERIFY_CAT3755: {'PASS' if n_fail == 0 else 'FAIL'} ({len(checks) - n_fail} PASS, {n_fail} FAIL)")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
