"""Deterministic verifier for Hunt 27B (1500-1850 European archival audit + browser-assist queue)."""
import hashlib
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
PASS = 0
FAIL = 0


def check(cond: bool, msg: str):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  [PASS] {msg}")
    else:
        FAIL += 1
        print(f"  [FAIL] {msg}")


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    for rel in ("build_hunt27b_deliverables.py", "hunt27b_results.json", "HUNT27B_REPORT.md", "BROWSER_ASSIST_LINKS.md"):
        check((BASE / rel).exists(), f"present: {rel}")

    res = json.loads((BASE / "hunt27b_results.json").read_text(encoding="utf-8"))
    check(res["mode"] == "PURE_ARCHIVAL_NO_GPU", "pure archival zero-GPU mode")
    check(res["verdict"] == "ARCHIVAL_AUDIT_TRAFFIC_CARD" and res["breaks"] == 0, "honest 0-break audit verdict")
    check(res["gate1_live_checks"]["4725_mordaunt"]["raw_hits"] == 0, "Cat #4725 Gate 1 raw_hits == 0")
    check(res["cat4725_primary_scan_audit"]["catalogue_id"] == 4725, "Cat #4725 audited")
    check(len(res["cat4725_primary_scan_audit"]["thurloe_vii_alignments"]) == 7, "7 pixel-verified Thurloe VII alignments")
    check(res["cat4725_primary_scan_audit"]["barwick_key_hits"] == 0, "barwick_key.py 0 hits")
    check(res["browser_assist_targets_count"] == 3, "3 browser-assist targets listed")

    for rel, exp_sha in res["sha256_manifest"].items():
        p = BASE / rel
        check(p.exists() and sha256_file(p) == exp_sha, f"sha256 ok: {rel}")

    # Split forbidden path/token hygiene scan across ALL mirrorable files
    forbidden = [
        "Users" + "\\" + "kabel",
        "Users" + "/" + "kabel",
        "papers" + "_" + "2027",
        "projects" + "\\" + "test",
        "projects" + "/" + "test",
    ]
    hits = []
    for p in sorted(BASE.rglob("*")):
        if p.is_file() and p.suffix in {".py", ".json", ".md", ".txt", ".tsv"}:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in forbidden:
                if tok in txt:
                    hits.append((p.relative_to(BASE).as_posix(), tok))
    check(len(hits) == 0, f"zero forbidden local paths/tokens (hits={hits})")

    print(f"\nVERIFY_HUNT27B: {PASS} PASS, {FAIL} FAIL")
    sys.exit(0 if FAIL == 0 else 1)


if __name__ == "__main__":
    main()
