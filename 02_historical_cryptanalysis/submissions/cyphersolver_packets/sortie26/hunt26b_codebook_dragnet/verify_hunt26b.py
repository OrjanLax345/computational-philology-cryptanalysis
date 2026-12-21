"""Deterministic verifier for Hunt 26B (commercial telegraphic codebook dragnet)."""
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
    for rel in ("build_hunt26b_deliverables.py", "hunt26b_results.json", "HUNT26B_REPORT.md"):
        check((BASE / rel).exists(), f"present: {rel}")

    res = json.loads((BASE / "hunt26b_results.json").read_text(encoding="utf-8"))
    check(res["mode"] == "ZERO_GPU_PURE_CPU_ARCHIVAL_DRAGNET", "zero-GPU mode declared")
    check(res["verdict"] == "TRAFFIC_CARD_ONLY" and res["breaks"] == 0, "honest TRAFFIC_CARD_ONLY / 0 breaks")
    check(res["sinclair1923_extended_screening"]["new_archive_org_codebooks_screened"] == 36, "36 new Archive.org codebooks screened")
    check(res["sinclair1923_extended_screening"]["total_cumulative_with_prior_23"] == 59, "59 cumulative codebooks screened")

    c = res["new_structural_discovery"]
    check(c["catalogue_id"] == 356 and c["group_count"] == 43 and len(c["groups"]) == 43, "Cat #356 has exactly 43 five-figure groups")
    check(all(len(g) == 5 and g.isdigit() for g in c["groups"]), "all 43 Cat #356 groups are 5-digit strings")
    check(c["gate1_gh_hits"] == 0, "Cat #356 Gate 1 gh_hits == 0")
    check(c["unique_prefix_3digit"] == 43, "43/43 unique 3-digit prefixes")
    check(c["unique_suffix_2digit"] == 31, "31/43 unique 2-digit suffixes")
    check(c["mc_suffix_ge5_and_ge4_p"] < 0.001, f"Cat #356 suffix MC p={c['mc_suffix_ge5_and_ge4_p']:.5f} < 0.001")
    check(len(c["suffix_clusters"]["55"]) == 5 and len(c["suffix_clusters"]["69"]) == 4 and len(c["suffix_clusters"]["51"]) == 3, "exact suffix clusters 55(5), 69(4), 51(3)")

    for rel, exp_sha in res["sha256_manifest"].items():
        p = BASE / rel
        check(p.exists() and sha256_file(p) == exp_sha, f"sha256 ok: {rel}")

    # Split forbidden path/token hygiene scan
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

    print(f"\nVERIFY_HUNT26B: {PASS} PASS, {FAIL} FAIL")
    sys.exit(0 if FAIL == 0 else 1)


if __name__ == "__main__":
    main()
