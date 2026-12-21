#!/usr/bin/env python3
"""Deterministic verifier for Sortie 23 / Track 23A (p70b copy-jam repair + GPU-flipped 20k Polybius)."""
from __future__ import annotations

import hashlib
import json
import pathlib

WORKDIR = pathlib.Path(__file__).resolve().parent
PASS = 0
FAIL = 0


def check(name: str, ok: bool, detail: str = "") -> None:
    global PASS, FAIL
    if ok:
        PASS += 1
        print(f"PASS  {name}" + (f" ({detail})" if detail else ""))
    else:
        FAIL += 1
        print(f"FAIL  {name}" + (f" ({detail})" if detail else ""))


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    req = [
        "Cargo.toml",
        "src/adfgx_s1.wgsl",
        "src/adfgx_gpu_polybius.wgsl",
        "src/cpu_23a.rs",
        "src/main.rs",
        "strike1_copyjam_repair.py",
        "strike1_copyjam_results.json",
        "strike2_gpu_polybius.json",
        "hunt23a_results.json",
        "HUNT23A_REPORT.md",
    ]
    check("files_exist", all((WORKDIR / fn).exists() for fn in req))
    if not (WORKDIR / "hunt23a_results.json").exists():
        print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
        return 1

    res = json.loads((WORKDIR / "hunt23a_results.json").read_text(encoding="utf-8"))
    hw = res["hardware"]
    check("no_outbound_writes", res.get("github_or_email_writes") is False)
    check("verdict_traffic_card_after_manual_check", res["overall_verdict"] == "TRAFFIC_CARD_ONLY" and res["manual_plaintext_inspection_passed_break_gate"] is False)
    check("gpu_rx5700xt_vulkan", "RX 5700 XT" in hw["gpu_name"] and hw["backend"] == "Vulkan")
    check("tdr_safe_chunks", hw["max_single_dispatch_chunk_ms"] < 2000.0, f"max_chunk={hw['max_single_dispatch_chunk_ms']:.1f}ms")

    # Strike 1 completeness
    s1 = res["strike1_copyjam_repair"]
    check("strike1_all_6_open_adfgvx", len(s1["all_open_exact_and_shift"]) == 6 and len(s1["all_open_single_indel"]) == 6)
    check("strike1_p70b_jitter_and_mut", len(s1["p70b_deep"]["hyphen_jitter_top5"]) == 5 and "op" in s1["p70b_deep"]["key_oct04_mutations_best"])

    # Strike 2 calibration breakthroughs & completeness
    ca = res["strike2_calib_planted_20k"]
    cb = res["strike2_calib_blind_mar29_20k"]
    check("strike2_planted_20k_rank1_exact", ca["true_rank"] == 1 and ca["exact_key"] is True, f"rank={ca['true_rank']}/20000, QG={ca['stage3_qg']:.4f}")
    check("strike2_blind_mar29_logged", cb["s1_uniq"] == 20000 and cb["min_hamming_to_true"] == 11)
    check("strike2_live_18_runs", len(res["strike2_live_20k"]) == 18)
    check("eval_totals_exact", hw["total_s1_sa_evals"] == 7_667_712_000 and hw["total_s2_polybius_evals"] == 2_000_000_000)

    # Hygiene checks across ALL source, script, JSON, and markdown deliverables
    bad_tokens = [
        "papers_" + "2027",
        "projects\\" + "test",
        "projects/" + "test",
        "Users\\" + "kabel",
        "Users/" + "kabel",
    ]
    all_scan = [
        "Cargo.toml",
        "src/main.rs",
        "src/cpu_23a.rs",
        "src/adfgx_s1.wgsl",
        "src/adfgx_gpu_polybius.wgsl",
        "strike1_copyjam_repair.py",
        "strike1_copyjam_results.json",
        "strike2_gpu_polybius.json",
        "build_hunt23a_deliverables.py",
        "verify_hunt23a.py",
        "hunt23a_results.json",
        "HUNT23A_REPORT.md",
    ]
    leak_hits = []
    for fn in all_scan:
        txt = (WORKDIR / fn).read_text(encoding="utf-8")
        for tok in bad_tokens:
            if tok in txt:
                leak_hits.append(f"{fn}:{tok}")
    check("all_deliverables_hygiene_clean", not leak_hits, f"hits={leak_hits}")
    check("p70b_alt_read_orders_logged", len(s1["p70b_deep"].get("alt_read_orders", [])) == 10)
    check("p70b_ic36_computed_in_strike1", "lead_pad1_len_207_key_oct04_ph0_ic36" in s1.get("p70b_ic36_alignment_summary", {}))
    rep_txt = (WORKDIR / "HUNT23A_REPORT.md").read_text(encoding="utf-8")
    check("report_has_verdict", res["overall_verdict"] in rep_txt)
    check("no_target_dir_bloat", not (WORKDIR / "target").exists())

    man = res["sha256_manifest"]
    bad_sha = [fn for fn, exp in man.items() if not (WORKDIR / fn).exists() or sha256_file(WORKDIR / fn) != exp]
    check("sha256_manifest_exact", len(man) >= 10 and not bad_sha, f"{len(man)} files checked, bad={bad_sha}")

    print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
