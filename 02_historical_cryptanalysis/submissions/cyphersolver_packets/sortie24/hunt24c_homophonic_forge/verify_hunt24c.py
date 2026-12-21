"""Deterministic verifier for Hunt 24C (homophonic_forge)."""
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
    # 1. No target/ bloat inside sortie folder
    check(not (BASE / "target").exists(), "no local target/ directory bloat")

    # 2. Required deliverables present
    req = [
        "Cargo.toml",
        "src/main.rs",
        "src/cpu_24c.rs",
        "src/homophonic.wgsl",
        "src/polygraphic.wgsl",
        "src/polyalpha.wgsl",
        "stage_hunt24c_input.py",
        "build_hunt24c_deliverables.py",
        "hunt24c_targets.json",
        "hunt24c_raw.json",
        "hunt24c_results.json",
        "HUNT24C_REPORT.md",
    ]
    for rel in req:
        check((BASE / rel).exists(), f"present: {rel}")

    res = json.loads((BASE / "hunt24c_results.json").read_text(encoding="utf-8"))
    raw = json.loads((BASE / "hunt24c_raw.json").read_text(encoding="utf-8"))
    md = (BASE / "HUNT24C_REPORT.md").read_text(encoding="utf-8")

    # 3. Exact LDS byte counts verified straight from WGSL source
    expected_lds = {
        "homophonic.wgsl": 4096,
        "polygraphic.wgsl": 1792,
        "polyalpha.wgsl": 1792,
    }
    for nm, exp_b in expected_lds.items():
        txt = (BASE / "src" / nm).read_text(encoding="utf-8")
        arrs = re.findall(r"var<workgroup>\s+(\w+):\s*array<u32,\s*(\d+)>", txt)
        tot = sum(int(n) * 4 for _, n in arrs)
        check(tot == exp_b, f"LDS {nm}: {tot} B == {exp_b} B")
        check(res["wgsl_lds_bytes"][nm]["total_bytes"] == exp_b, f"manifest LDS {nm} matches {exp_b} B")

    # 4. Exact GPU/CPU parity < 1e-4 across all 3 kernels
    par = res["hardware"]["parity"]
    for k in ("homophonic_max_abs_diff", "playfair_max_abs_diff", "vigenere_max_abs_diff"):
        check(par[k] < 1e-4, f"parity {k}={par[k]:.2e} < 1e-4")

    # 5. All 9 Hunt 24A language models loaded & 38 staged live entries match raw
    check(len(res["inputs"]["hunt24a_profiles_loaded"]) == 9, "all 9 Hunt 24A language profiles loaded")
    check(res["inputs"]["hunt24a_manifest_profile_count"] == 9, "Hunt 24A manifest profile count == 9")
    check(res["inputs"]["hunt24c_staged_entries"] == len(raw["live_results"]) == 38, "38 staged live entries evaluated")

    # 6. Synthetic calibrations & D_KL improvement
    cal = {c["label"]: c for c in res["synthetic_calibrations"]}
    check(cal["CAL_HOM_NULL_RARE"]["char_acc"] >= 0.90, f"CAL_HOM_NULL_RARE acc={cal['CAL_HOM_NULL_RARE']['char_acc']*100:.1f}% >= 90%")
    check(cal["CAL_ORDERED_wmono_0.60"]["char_acc"] > cal["CAL_ORDERED_wmono_0.00"]["char_acc"], "CAL_ORDERED w_mono=0.60 beats w_mono=0.00")
    check(cal["CAL_PLAYFAIR_200"]["char_acc"] == 1.0, "CAL_PLAYFAIR_200 acc == 100.0%")
    check(cal["CAL_BIFID_P7_200"]["char_acc"] == 1.0, "CAL_BIFID_P7_200 acc == 100.0%")
    check(cal["CAL_VIGENERE_L11"]["char_acc"] == 1.0, "CAL_VIGENERE_L11 acc == 100.0%")
    check(cal["CAL_AUTOKEY_L11"]["char_acc"] == 1.0, "CAL_AUTOKEY_L11 acc == 100.0%")

    # 7. Real Davison 1584 blind historical control
    dav = res["davison1584_calibration"]
    check(dav["verdict"] == "BLIND_HISTORICAL_BREAK_CONTROL", "Davison 1584 labeled BLIND_HISTORICAL_BREAK_CONTROL")
    check(dav["mc_beats"] == 0 and dav["mc_z"] >= 10.0, f"Davison 1584 MC z={dav['mc_z']:+.2f}, beats={dav['mc_beats']}/10000")
    check(dav["kl_log10"] < 0.08, f"Davison 1584 KL={dav['kl_log10']:.4f} < 0.08")
    check(len(dav["lines"]) == 19, "Davison 1584 has 19 recovered lines")

    # 8. All 6 Desk 3 live targets present & honestly classified
    exp_targets = {"mercoeur_1586", "palm_1727", "joyeuse_1594", "birago_1571", "mellon29_1525", "r7707_1728"}
    check(set(res["live_target_verdicts"].keys()) == exp_targets, "all 6 Desk 3 live targets accounted for")
    check(res["live_overall_summary"]["breaks"] == 0 and res["live_overall_summary"]["traffic_card_only"] == 6, "live verdict summary: 0 BREAK / 6 TRAFFIC_CARD_ONLY")
    check(res["hardware"]["total_gpu_evals"] == raw["hardware"]["total_gpu_evals"] > 10_000_000_000, f"total_gpu_evals={res['hardware']['total_gpu_evals']:,} > 10B")

    # 9. SHA-256 manifest matches disk exactly
    for rel, expected_sha in res["sha256_manifest"].items():
        p = BASE / rel
        check(p.exists() and sha256_file(p) == expected_sha, f"sha256 ok: {rel}")
    check(sha256_file(BASE / "hunt24c_raw.json") == res["inputs"]["hunt24c_raw_sha256"], "sha256 ok: hunt24c_raw.json")

    # 10. Split forbidden path/token hygiene scan across ALL deliverable text files
    forbidden = [
        "Users" + "\\" + "kabel",
        "Users" + "/" + "kabel",
        "papers" + "_" + "2027",
        "projects" + "\\" + "test",
        "projects" + "/" + "test",
    ]
    scan_exts = {".py", ".json", ".md", ".rs", ".wgsl", ".toml"}
    hits = []
    for p in sorted(BASE.rglob("*")):
        if p.is_file() and p.suffix in scan_exts:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in forbidden:
                if tok in txt:
                    hits.append((p.relative_to(BASE).as_posix(), tok))
    check(len(hits) == 0, f"zero forbidden local paths/tokens across all source/deliverable files (hits={hits})")

    # 11. Report consistency spot check
    check("William Davison 1584" in md and "TRAFFIC_CARD_ONLY" in md and "D_KL(q || p)" in md, "HUNT24C_REPORT.md contains key sections")

    print(f"\nVERIFY_HUNT24C: {PASS} PASS, {FAIL} FAIL")
    sys.exit(0 if FAIL == 0 else 1)


if __name__ == "__main__":
    main()
