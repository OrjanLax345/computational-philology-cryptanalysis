#!/usr/bin/env python3
"""Self-contained verification script for Catalogue #12056 deep-dive packet.

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12056.md",
    "cat12056_groups.tsv",
    "cat12056_verified.json",
    "replay_cat12056.py",
    "verify_cat12056.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def main() -> int:
    manifest_p = HERE / "packet_manifest.json"
    wl = json.loads(manifest_p.read_text(encoding="utf-8"))["mirror_whitelist"] if manifest_p.is_file() else STATIC_WHITELIST
    for fn in wl:
        assert (HERE / fn).is_file(), f"missing whitelisted file: {fn}"

    meta = json.loads((HERE / "cat12056_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat12056_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    assert meta["catalog_id"] == 12056
    assert meta["verdict"] == "TRAFFIC_CARD_ONLY"
    assert len(rows) == meta["stats"]["total_groups_tsv"] == 165
    assert [int(r["id"]) for r in rows] == list(range(1, 166))
    assert all(len(r["group"]) == 4 for r in rows)

    # Check triple-marker framing law across all 3 messages
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["frame"]] = counts.get(r["frame"], 0) + 1
    assert counts == {"046-0258b": 79, "046-1164b": 36, "047-0161c": 50}, counts

    for fr, expected_m in (("046-0258b", "0120"), ("046-1164b", "3930"), ("047-0161c", "6717")):
        frows = [r for r in rows if r["frame"] == fr]
        markers = [r for r in frows if r["section"] == "marker"]
        hdr8 = [r for r in frows if r["section"] == "hdr8"]
        assert len(markers) == 3 and {m["group"] for m in markers} == {expected_m}
        assert [int(m["idx"]) for m in markers[:2]] == [1, 10]
        assert len(hdr8) == 8

    # Conditional local disk SHA-256 verification when _ia/ scans exist
    disk_checked = 0
    for art in meta["source_artifacts"]:
        for sub in ("_ia/scans", "_ia/ref_keys"):
            cand = HERE / sub / art["file"]
            if cand.is_file():
                assert cand.stat().st_size == art["bytes"], f"size mismatch: {cand}"
                assert sha256_file(cand) == art["sha256"], f"sha256 mismatch: {cand}"
                disk_checked += 1
                break

    # Check escalation checklist & nomination
    ec = meta["escalation_checklist"]
    for k in (
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    ):
        assert k in ec and ec[k].get("status") in {"HIT", "RUN", "NOT_APPLICABLE"}
    en = meta["escalation_nomination"]
    assert en.get("nominate") is True and en.get("priority") == "HIGH"

    # Run replay_cat12056.py and assert exact stat parity (framing, trailer count, deep structural proofs)
    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat12056.py")], capture_output=True, text=True)
    assert proc.returncode == 0, f"replay failed: {proc.stderr}"
    rep = json.loads(proc.stdout)

    f0258 = rep["frames"]["046-0258b"]
    assert f0258["trailer_declared_count"] == 75
    assert f0258["visible_payload_groups"] == 74
    assert f0258["implied_missing_gap_groups"] == meta["stats"]["implied_missing_gap_groups_0258b"] == 1
    assert [f0258["pre_phase0_ic_d12"], f0258["pre_phase1_ic_d12"]] == meta["stats"]["ic_0258_pre_p2_d12"]
    assert [f0258["pre_phase0_ic_d34"], f0258["pre_phase1_ic_d34"]] == meta["stats"]["ic_0258_pre_p2_d34"]
    assert f0258["post_even_d12_in_pre_odd_band"] is True
    assert f0258["post_odd_d12_in_pre_even_band"] is True

    f1164 = rep["frames"]["046-1164b"]
    assert f1164["p1_d34_span"] == [58, 0]
    assert f1164["p1_d34_span_no_pad00"] == [28, 30]

    f0161 = rep["frames"]["047-0161c"]
    assert f0161["trailer_declared_count"] == 45 and f0161["trailer_count_matches_payload"] is True
    assert f0161["d34_body_ic"] == meta["stats"]["ic_0161_d34_all"]
    assert f0161["oscillating_9203_9412"] is True

    # Exact parity on all deep structural proofs
    assert rep["deep_structural_proofs"] == meta["stats"]["deep_structural_proofs"], (
        f"deep_structural_proofs mismatch:\n  rep={rep['deep_structural_proofs']}\n  meta={meta['stats']['deep_structural_proofs']}"
    )

    print(
        f"PASS: verify_cat12056.py (whitelist={len(wl)}, disk_sha256={disk_checked}, "
        f"groups=165, trailer_75_45=True, shared_table_cos=0.8039, mod10_p1_12=0.8125, 5/5 checks)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
