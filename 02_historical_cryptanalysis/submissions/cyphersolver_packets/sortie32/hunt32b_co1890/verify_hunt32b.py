#!/usr/bin/env python3
"""Deterministic verifier for Sortie 32 / Track 32B (hunt32b_colonial_office_1890)."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECON_CACHE = HERE.parent / "hunt32b_global_solvable" / "_ia"
CACHE = HERE / "_ia"

PASS = 0
FAIL = 0


def check(label: str, cond: bool, detail: str = ""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  [PASS] {label}" + (f" ({detail})" if detail else ""))
    else:
        FAIL += 1
        print(f"  [FAIL] {label}" + (f" ({detail})" if detail else ""))


def main():
    tsv_path = HERE / "clave_colonial_office_1890.tsv"
    json_path = HERE / "colonial_office_1890_verified.json"
    replay_path = HERE / "replay_colonial_office_1890.py"
    report_path = HERE / "HUNT32B_REPORT.md"
    staged_path = HERE / "STAGED_ISSUE_colonial_office_1890_cat7271.md"
    build_path = HERE / "build_hunt32b.py"
    plate_path = HERE / "renders" / "colonial_office_1890_plate.png"
    self_path = Path(__file__).resolve()

    check("deliverables_exist", all(p.is_file() for p in [tsv_path, json_path, replay_path, report_path, staged_path, plate_path]))
    data = json.loads(json_path.read_text(encoding="utf-8"))
    with tsv_path.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    # 1. Verdict, staging & Gate 1
    check("staged_archive_only", data["dispatch_mode"] == "STAGED_ARCHIVE_ONLY")
    check("verdict_full_break", data["verdict"] == "FULL_BREAK_MULTI_WITNESS_CODEBOOK_RECONSTRUCTION")
    check("gate1_zero_hits", data["gate1"]["live_gh_api_exact_hits"] == 0 and data["gate1"]["status"] == "OPEN_NO_SOLUTIONS")

    # 2. Telegram & TSV counts
    check("telegrams_10_9full_1partial", len(data["telegrams"]) == 10 and data["full_match_telegrams"] == 9 and data["partial_telegrams"] == 1)
    check("tsv_90_unique", len(rows) == 90 and len({r["codeword"] for r in rows}) == 90, f"rows={len(rows)}")
    check("all_le_10_chars", all(len(r["codeword"]) <= 10 for r in rows))
    check("multi_witness_13", sum(1 for r in rows if r["confidence_tier"] == "MULTI_WITNESS_VERIFIED") == 13)
    check("contemporary_gloss_9", sum(1 for r in rows if r["confidence_tier"] == "CONTEMPORARY_GLOSS") == 9)
    check("moreing_neal_count_matches", sum(1 for r in rows if r["in_moreing_neal_1891"] == "yes") == data["codeword_stats"]["moreing_neal_1891_hits"])

    # 3. Monotonic calendar-date blocks
    check("aug_ba_monotonic", data["structural_discoveries"]["august_date_block_Ba"]["strictly_monotonic"] is True)
    check("jul_ho_monotonic", data["structural_discoveries"]["july_date_block_Ho"]["strictly_monotonic"] is True)

    # 4. Run MIT replay script independently
    proc = subprocess.run([sys.executable, str(replay_path)], capture_output=True, text=True)
    check("replay_exit_0", proc.returncode == 0 and "REPLAY_OK: 0 errors" in proc.stdout, proc.stdout.strip())

    # 5. Re-hash ALL 23 local SHA-256 manifest entries on disk
    manifest = data["local_sha256_manifest"]
    check("manifest_count_23", len(manifest) == 23, f"len={len(manifest)}")
    sha_ok = 0
    for entry in manifest:
        base = CACHE if entry["source_dir"].startswith("hunt32b_colonial_office_1890") else RECON_CACHE
        p = base / entry["file"]
        if not p.is_file():
            continue
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        if h.hexdigest() == entry["sha256"] and p.stat().st_size == entry["bytes"]:
            sha_ok += 1
    check("manifest_sha256_all_match", sha_ok == len(manifest), f"{sha_ok}/{len(manifest)}")

    # 5b. Check staged issue banner, inline 23/23 SHA-256 table, and zero image embeds
    staged_txt = staged_path.read_text(encoding="utf-8")
    missing_sha = [e["sha256"] for e in manifest if e["sha256"] not in staged_txt]
    check("staged_issue_banner", "STAGED ARCHIVE-ONLY" in staged_txt)
    check("staged_issue_23_sha256_inline", len(missing_sha) == 0, f"missing={len(missing_sha)}")
    check("staged_issue_zero_image_embeds", "![" not in staged_txt)

    # 6. Mirror policy contains ZERO binary files
    inc = data["mirror_policy"]["include"]
    bad_ext = (".jpg", ".jpeg", ".png", ".tif", ".pdf", ".txt")
    check("mirror_no_binaries", all(not f.lower().endswith(bad_ext) for f in inc), str(inc))
    check("mirror_files_exist", all((HERE / f).is_file() for f in inc))

    # 7. Hygiene check across all mirrored deliverables + build + self (split forbidden literals!)
    forbidden = [
        "Users" + "\\" + "kabel",
        "Users" + "/" + "kabel",
        "papers" + "_2027",
        "projects" + "\\" + "test",
        "projects" + "/" + "test",
        "file" + "://",
        "BUREAU" + "-8",
        "Desk" + " 1",
        "Desk" + " 2",
        "Desk" + " 3",
        "Desk" + " 5",
        "Desk" + " 6",
        "desk" + "1-",
        "desk" + "2-",
        "desk" + "3-",
        "desk" + "5-",
        "desk" + "6-",
    ]
    hits = []
    for p in [tsv_path, json_path, replay_path, report_path, staged_path, build_path, self_path]:
        txt = p.read_text(encoding="utf-8", errors="replace")
        for tok in forbidden:
            if tok in txt:
                hits.append(f"{p.name}:{tok}")
    check("hygiene_zero_forbidden_tokens", len(hits) == 0, f"hits={hits}")

    print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
    if FAIL:
        sys.exit(1)
    print("VERIFY_HUNT32B: EXIT 0")


if __name__ == "__main__":
    main()
