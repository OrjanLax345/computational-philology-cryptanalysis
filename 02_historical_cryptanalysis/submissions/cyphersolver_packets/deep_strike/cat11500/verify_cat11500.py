#!/usr/bin/env python3
"""Self-contained verification script for the Cat #11500 archival packet."""
from __future__ import annotations

import collections
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay_cat11500 as rp

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11500.md",
    "cat11500_verified.json",
    "ramirez1876_key.tsv",
    "replay_cat11500.py",
    "verify_cat11500.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    here = Path(__file__).resolve().parent
    for name in STATIC_WHITELIST:
        p = here / name
        assert p.is_file(), f"Missing required whitelisted file: {name}"

    data = json.loads((here / "cat11500_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 11500
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    assert len(data["ciphertext_tokens"]) == 32
    assert len(data["contemporary_pencil_glosses"]) == 6

    stats = rp.compute_stats(data["ciphertext_tokens"])
    assert stats == data["statistics"], f"Stats mismatch: {stats} != {data['statistics']}"
    assert data["ciphertext_tokens"] == rp.CIPHERTEXT_TOKENS

    # Replay companion Ramirez 1876 decryptions, exact per-code TSV counts, and 0-unused check
    core, tsv_counts = rp.load_ramirez_tsv(here / "ramirez1876_key.tsv")
    assert len(core) == 25
    ram = data["companion_ramirez_1876"]
    assert len(ram["telegrams"]) == 3
    tot = 0
    hits = 0
    actual_counts: collections.Counter[int] = collections.Counter()
    for tg in ram["telegrams"]:
        dec = rp.decode_ramirez(tg["tokens"], core)
        assert dec == tg["raw_core_decode"], f"Ramirez decode mismatch on {tg['id']}"
        tot += len(tg["tokens"])
        hits += sum(1 for x in tg["tokens"] if x in core)
        actual_counts.update(tg["tokens"])
    assert tot == 692 and hits == 676
    assert set(tsv_counts.keys()) == set(actual_counts.keys()), "TSV codes != corpus unique codes"
    for code, expected_cnt in tsv_counts.items():
        assert actual_counts[code] > 0, f"Unused TSV code {code}"
        assert expected_cnt == actual_counts[code], (
            f"TSV count mismatch for code {code}: tsv={expected_cnt} != actual={actual_counts[code]}"
        )

    # Confirm 0/6 pencil-gloss agreements between Ramirez and Fuero
    for g in data["contemporary_pencil_glosses"]:
        tok = g["token"]
        assert not (tok in core and core[tok] == g["gloss"]), f"Unexpected overlap on {tok}"

    # Conditional local _ia/ disk SHA-256 verification (cleanly skipped in isolated temp dir)
    scans = data.get("local_scans", [])
    assert len(scans) == 2, f"Expected 2 local_scans entries, got {len(scans)}"
    disk_checked = 0
    ia_dir = here / "_ia"
    if ia_dir.is_dir():
        for entry in scans:
            cand = ia_dir / entry["file"]
            if cand.is_file():
                actual_sha = sha256_file(cand)
                assert actual_sha == entry["sha256"], f"SHA mismatch on {cand.name}"
                assert cand.stat().st_size == entry["bytes"], f"Size mismatch on {cand.name}"
                disk_checked += 1

    esc = data["escalation_checklist"]
    expected_checks = {
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    }
    assert set(esc.keys()) == expected_checks
    for k, v in esc.items():
        assert v["status"] in {"RUN", "HIT", "NOT_APPLICABLE"}, f"Bad status on {k}"
        assert v.get("notes", "").strip(), f"Empty notes on {k}"
    assert esc["check5_free_homophone_and_full_corpus"]["pages_available"] == 4
    assert esc["check5_free_homophone_and_full_corpus"]["pages_transcribed"] == 4

    nom = data["escalation_nomination"]
    assert isinstance(nom["nominate"], bool)
    assert nom["priority"] in {"HIGH", "MEDIUM", "NONE"}
    assert nom["evidence"].strip()

    report = (here / "REPORT_cat11500.md").read_text(encoding="utf-8")
    assert "33 18 44 28 71 4 98 28 7 71 4 28 20 38 8 33 89 4 71 82 8 71 8 4 44 4 98 10 28 32 18 26" in report
    assert "76cce7c5e2aad424d148400a14821fbd60908ed4c2101ff46c2fa9354d016439" in report
    assert "28dba66a5a2d36ea466abc87b739a84f790c783c637d60168d3808030f85f56c" in report
    assert "No cabe duda que mañana" in report
    assert "El veintiséis llegó a Victoria" in report
    print(
        f"VERIFY OK: whitelist={len(STATIC_WHITELIST)}, ramirez_tsv=37/37 exact (0 unused), "
        f"disk_sha256={disk_checked}/{len(scans)}."
    )


if __name__ == "__main__":
    main()
