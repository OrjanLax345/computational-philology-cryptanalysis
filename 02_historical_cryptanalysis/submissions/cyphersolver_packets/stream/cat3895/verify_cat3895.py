#!/usr/bin/env python3
"""Standalone verification script for the N B25 (Bryggen, Bergen) packet.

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
    "REPORT_cat3895.md",
    "cat3895_groups.tsv",
    "cat3895_verified.json",
    "replay_cat3895.py",
    "verify_cat3895.py",
]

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

    # TSV checks
    tsv_path = BASE / "cat3895_groups.tsv"
    lines = [
        ln for ln in tsv_path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    ids = [r["sign_id"].strip() for r in rows]
    dups = [x for x in set(ids) if ids.count(x) > 1]
    phs = [f"{r['sign_id']}:{m.group(1)}" for r in rows for m in [PLACEHOLDER_RE.search("\t".join(r.values()))] if m]
    check("tsv_no_duplicates", not dups, f"rows={len(rows)}, dups={dups}")
    check("tsv_no_placeholders", not phs, f"placeholders={phs}")

    # Replay parity
    sys.path.insert(0, str(BASE))
    import replay_cat3895  # noqa: E402

    fresh = replay_cat3895.run_analysis(mc_trials=20000, seed=3895)
    vj = json.loads((BASE / "cat3895_verified.json").read_text(encoding="utf-8"))
    check("verdict_traffic_card_only", vj.get("verdict") == "TRAFFIC_CARD_ONLY", f"verdict={vj.get('verdict')}")
    check("replay_exact_parity_with_verified_json", fresh == vj.get("analysis"), "exact deep equality")
    check("r2_controls_b89a_b364_pass", all(fresh["ground_truth_controls"].values()))
    check("r2_a05_selects_meiri_excludes_minni", fresh["self_correction_proof_a05"]["selects_meiri_and_excludes_minni"] is True)
    yf_ok = (
        all(len(w) == 8 and all(c in replay_cat3895.YF_16 for c in w) for w in replay_cat3895.CLEAN_ON_NAMES_8)
        and all(len(w) == 5 and all(c in replay_cat3895.YF_16 for c in w) for w in replay_cat3895.ATTESTED_5RUNE_ELEMENTS)
        and all(len(w) == 3 and all(c in replay_cat3895.YF_16 for c in w) for w in replay_cat3895.ATTESTED_3RUNE_PREFIXES)
    )
    check(
        "r5_all_three_lexicons_strictly_yf16",
        yf_ok,
        f"names8={len(replay_cat3895.CLEAN_ON_NAMES_8)}, elem5={len(replay_cat3895.ATTESTED_5RUNE_ELEMENTS)}, pfx3={len(replay_cat3895.ATTESTED_3RUNE_PREFIXES)}",
    )
    check("tail_non_jotunvillur", fresh["context_tail_a09_a21_analysis"]["can_be_jotunvillur"] is False)
    check("tail_exact_motif_offsets", fresh["context_tail_a09_a21_analysis"]["motif_start_offsets_1based"] == [1, 8])

    rep = (BASE / "REPORT_cat3895.md").read_text(encoding="utf-8")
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
    print(f"\nVERIFY_CAT3895: {'PASS' if n_fail == 0 else 'FAIL'} ({len(checks) - n_fail} PASS, {n_fail} FAIL)")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
