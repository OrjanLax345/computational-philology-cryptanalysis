"""Deterministic verifier for Hunt 25B (repo-wide triage + high-unicity homophonic_forge assault)."""
import hashlib
import json
import re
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
    check(not (BASE / "target").exists(), "no local target/ directory bloat")

    req = [
        "Cargo.toml",
        "src/main.rs",
        "src/cpu_24c.rs",
        "src/homophonic.wgsl",
        "src/polygraphic.wgsl",
        "src/polyalpha.wgsl",
        "triage_1601.py",
        "stage_hunt25b.py",
        "build_hunt25b_deliverables.py",
        "repo_triage_1601.json",
        "hunt25b_targets.json",
        "hunt25b_raw.json",
        "hunt25b_results.json",
        "HUNT25B_REPORT.md",
    ]
    for rel in req:
        check((BASE / rel).exists(), f"present: {rel}")

    res = json.loads((BASE / "hunt25b_results.json").read_text(encoding="utf-8"))
    raw = json.loads((BASE / "hunt25b_raw.json").read_text(encoding="utf-8"))

    # Exact chunk-cap advisory compliance (<= 500 ms!)
    mc = res["hardware"]["max_single_dispatch_chunk_ms"]
    check(mc <= 500.0, f"max_single_dispatch_chunk_ms={mc:.1f} ms <= 500.0 ms")
    check(res["chunk_cap_advisory_status"]["compliant"] is True, "chunk_cap_advisory_status compliant == True")

    # Exact LDS sizes
    for nm, exp_b in [("homophonic.wgsl", 4096), ("polygraphic.wgsl", 1792), ("polyalpha.wgsl", 1792)]:
        txt = (BASE / "src" / nm).read_text(encoding="utf-8")
        arrs = re.findall(r"var<workgroup>\s+(\w+):\s*array<u32,\s*(\d+)>", txt)
        tot = sum(int(n) * 4 for _, n in arrs)
        check(tot == exp_b, f"LDS {nm}: {tot} B == {exp_b} B")

    # Parity & evals
    par = res["hardware"]["parity"]
    for k in ("homophonic_max_abs_diff", "playfair_max_abs_diff", "vigenere_max_abs_diff"):
        check(par[k] < 1e-4, f"parity {k}={par[k]:.2e} < 1e-4")
    check(res["hardware"]["total_gpu_evals"] == raw["hardware"]["total_gpu_evals"] > 30_000_000_000, f"total_gpu_evals={res['hardware']['total_gpu_evals']:,} > 30B")

    # Calibrations
    cal = {c["label"]: c for c in res["synthetic_calibrations"]}
    check(cal["CAL_HOM_NULL_RARE"]["char_acc"] >= 0.90, f"CAL_HOM_NULL_RARE acc={cal['CAL_HOM_NULL_RARE']['char_acc']*100:.1f}%")
    check(cal["CAL_ORDERED_wmono_0.60"]["char_acc"] >= 0.90, f"CAL_ORDERED_wmono_0.60 acc={cal['CAL_ORDERED_wmono_0.60']['char_acc']*100:.1f}%")
    check(cal["CAL_PLAYFAIR_200"]["char_acc"] == 1.0, "CAL_PLAYFAIR_200 == 100.0%")
    check(cal["CAL_BIFID_P7_200"]["char_acc"] == 1.0, "CAL_BIFID_P7_200 == 100.0%")
    check(cal["CAL_VIGENERE_L11"]["char_acc"] == 1.0, "CAL_VIGENERE_L11 == 100.0%")
    check(cal["CAL_AUTOKEY_L11"]["char_acc"] == 1.0, "CAL_AUTOKEY_L11 == 100.0%")

    # Targets & verdicts
    exp_t = {"dacolle1491", "ducroc", "garcilaso1498", "cointet1975", "blume"}
    check(set(res["live_target_verdicts"].keys()) == exp_t, "all 5 genuinely open targets present")
    check(res["live_overall_summary"]["staged_entries"] == len(raw["live_results"]) == 69, "69 staged live entries evaluated")
    check(res["live_overall_summary"]["breaks"] == 0 and res["live_overall_summary"]["traffic_card_only"] == 5, "0 BREAK / 5 TRAFFIC_CARD_ONLY")

    # SHA-256 checks
    for rel, exp_sha in res["sha256_manifest"].items():
        p = BASE / rel
        check(p.exists() and sha256_file(p) == exp_sha, f"sha256 ok: {rel}")
    check(sha256_file(BASE / "hunt25b_raw.json") == res["raw_results_sha256"], "sha256 ok: hunt25b_raw.json")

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
        if p.is_file() and p.suffix in {".py", ".json", ".md", ".rs", ".wgsl", ".toml"}:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in forbidden:
                if tok in txt:
                    hits.append((p.relative_to(BASE).as_posix(), tok))
    check(len(hits) == 0, f"zero forbidden local paths/tokens (hits={hits})")

    print(f"\nVERIFY_HUNT25B: {PASS} PASS, {FAIL} FAIL")
    sys.exit(0 if FAIL == 0 else 1)


if __name__ == "__main__":
    main()
