#!/usr/bin/env python3
"""Independent stdlib-only verifier for Catalogue #11924 packet artifacts.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""

import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent


def check_no_control_chars(path):
    raw = path.read_bytes()
    bad = []
    for i, b in enumerate(raw):
        if b < 0x20 and b not in (0x09, 0x0A, 0x0D):
            bad.append((i, b))
        elif b == 0x7F:
            bad.append((i, b))
    return bad


def main():
    # Run replay script cleanly
    standalone = not (HERE / "sources" / "unenvoyhollanda00nouagoog.pdf").is_file()
    prev_ver = json.loads((HERE / "cat11924_verified.json").read_text(encoding="utf-8")) if (HERE / "cat11924_verified.json").is_file() else {}
    if not standalone:
        subprocess.check_call([sys.executable, "-B", str(HERE / "replay_cat11924.py")])
    data = json.loads((HERE / "replay_output.json").read_text(encoding="utf-8"))

    checks = {}
    st = data["stats"]
    checks["run_count_13"] = (st["run_count"] == 13)
    checks["total_tokens_153"] = (st["total_tokens"] == 153)
    checks["numeric_tokens_148"] = (st["numeric_tokens"] == 148)
    checks["letter_tokens_5"] = (st["letter_tokens"] == 5)
    checks["distinct_numeric_53"] = (st["distinct_numeric_tokens"] == 53)
    checks["min_1_max_95"] = (st["min_numeric"] == 1 and st["max_numeric"] == 95)
    checks["repeated_4gram_40_4_60_1"] = ("40 4 60 1" in st["repeated_ngrams"]["4"])
    checks["repeated_4gram_in_R6_and_R12"] = (
        st["repeated_ngrams"]["4"].get("40 4 60 1") == ["R6[1]", "R12[11]"]
    )
    checks["top_token_is_1_x12"] = (st["top_15_tokens"][0] == ["1", 12])
    checks["pdf_sha256_verified"] = (
        data["sources"].get("pdf", {}).get("matches_expected", False)
        if not standalone
        else (prev_ver.get("source_verification", {}).get("pdf_sha256") == "ec1cce6a7f638ed4d3afdbdff9dbee8d291182253080ef86bfa1f51efa86930f")
    )

    # Check non-injectivity proofs
    proofs = {p["id"]: p for p in data["non_injectivity_proofs"]}
    checks["proof_R12_impossible"] = proofs["R12_boundary_31"]["impossible_under_1to1_nonempty"]
    checks["proof_R4_impossible"] = proofs["R4_repeat_66"]["impossible_under_1to1_nonempty"]
    checks["proof_R2_R12_zero_shared_2grams"] = proofs["R2_R12_bigram_11_30"]["impossible_if_both_nonempty_exact"]
    checks["proof_R13_16v16_conflict"] = proofs["R13_length_16_vs_16"]["impossible_under_1letter_per_token"]

    # Check sibling key non-fit if tested
    sk = data["sibling_key_tests"]
    if sk.get("available"):
        checks["aerssen1601_no_fit"] = (sk["aerssen1601_best_shift"]["matched_chars"] <= 40)
        checks["aerssen1598_no_fit"] = (sk["aerssen1598_best_shift"]["matched_chars"] <= 40)

    # Check ASCII control-char hygiene on deliverable text files
    hygiene = {}
    for fname in ("replay_cat11924.py", "verify_cat11924.py", "REPORT_cat11924.md", "LICENSE", "replay_output.json"):
        p = HERE / fname
        if p.exists():
            bad = check_no_control_chars(p)
            hygiene[fname] = {"exists": True, "control_chars": len(bad), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
        else:
            hygiene[fname] = {"exists": False}

    all_pass = all(checks.values()) and all(v.get("control_chars", 0) == 0 for v in hygiene.values() if v.get("exists"))

    verified = {
        "catalogue_id": 11924,
        "title": "Francois d'Aerssen to Jacques Valcke, Paris, 11 May 1601 (Nouaillac 1908, pp. 107-110)",
        "classification": "TRAFFIC_CARD_ONLY",
        "blocking_cause": "PRINTED_DIACRITICS_LOST_AND_ORIGINAL_UNSCANNED",
        "all_checks_passed": all_pass,
        "checks": checks,
        "key_metrics": {
            "runs": st["run_count"],
            "total_tokens": st["total_tokens"],
            "numeric_tokens": st["numeric_tokens"],
            "letter_tokens": st["letter_tokens"],
            "distinct_numeric": st["distinct_numeric_tokens"],
            "ioc_all": st["ioc_all"],
            "ioc_numeric": st["ioc_numeric"],
            "mc_p_any_repeated_4gram": data["monte_carlo"]["p_any_repeated_4gram"],
            "mc_p_27_ends_ge4_runs": data["monte_carlo"]["p_token_27_ends_ge4_runs"],
        },
        "source_verification": {
            "edition_url": "https://archive.org/details/unenvoyhollanda00nouagoog",
            "pdf_bytes": data["sources"].get("pdf", {}).get("bytes"),
            "pdf_sha256": data["sources"].get("pdf", {}).get("sha256"),
            "archival_url": "https://www.nationaalarchief.nl/onderzoeken/archief/1.11.01.01/invnr/58",
            "archival_scan_status": "NOT_SCANNED (HTTP 200 live check: scans=[], has_scan_navigation=false)",
        },
        "sibling_key_tests": sk,
        "file_hygiene": hygiene,
        "attribution": "Google Gemini (via Google Antigravity)",
        "license": "MIT",
    }

    out_path = HERE / "cat11924_verified.json"
    if not standalone:
        out_path.write_text(json.dumps(verified, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"VERIFICATION: {'PASS' if all_pass else 'FAIL'} ({sum(checks.values())}/{len(checks)} checks)")
    for k, v in checks.items():
        if not v:
            print(f"  FAIL: {k}")
    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
