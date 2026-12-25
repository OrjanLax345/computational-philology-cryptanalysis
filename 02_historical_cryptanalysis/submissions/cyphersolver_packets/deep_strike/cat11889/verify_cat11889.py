#!/usr/bin/env python3
"""Independent stdlib-only verifier for Catalogue #11889 structural analysis artifacts.

Read-only by default (zero file mutations, standalone mirror-safe).
Pass --write to regenerate cat11889_verified.json programmatically.

Verifies:
  1. Transcription length (336 letters across 9 printed lines) & exact alphabet.
  2. All structural and statistical laws emitted by replay_cat11889.py.
  3. Exact parity between replay_cat11889.run_analysis() and cat11889_verified.json.
  4. Recorded SHA-256 digests of all 12 CHL archival scans (and verifies raw scan bytes
     on disk if a local scans/ directory is present).
  5. Zero ASCII control characters (except LF 0x0A) across all text deliverables.
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import replay_cat11889 as R  # noqa: E402

CHL_SCANS = [
    {
        "letter": "letter_12feb", "index": 1, "file": "letter_12feb_01_CR_1_180_b0007_f0035_00021.jpg",
        "title": "CR 1 180_b0007_f0035_00021.jpg", "flid": "bfdd62b3-8de4-4b45-ab2a-e47e7c884a5e",
        "bytes": 1306302, "sha256": "c9f1210e093c90d6db51b76ab7577560a0ca8ec654fcb20927fb42bb9377ef43",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/bfdd62b3-8de4-4b45-ab2a-e47e7c884a5e?op=ORIGINAL",
    },
    {
        "letter": "letter_12feb", "index": 2, "file": "letter_12feb_02_CR_1_180_b0007_f0035_00022.jpg",
        "title": "CR 1 180_b0007_f0035_00022.jpg", "flid": "d8b75a36-8393-4d3f-a672-5a2f41e5c663",
        "bytes": 1502253, "sha256": "2e3af4aa4a0d91367f6d3955a1df02fec872a6ce53ca0ef8f37923d8245cacaa",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/d8b75a36-8393-4d3f-a672-5a2f41e5c663?op=ORIGINAL",
    },
    {
        "letter": "letter_12feb", "index": 3, "file": "letter_12feb_03_CR_1_180_b0007_f0035_00023.jpg",
        "title": "CR 1 180_b0007_f0035_00023.jpg", "flid": "7ff3523a-eab4-4771-9a16-7106bf52b5c9",
        "bytes": 330455, "sha256": "e046892739aed3ec44d1d6496c1a0a7fb666958d0d18687f571f9b0ac065ee0f",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/7ff3523a-eab4-4771-9a16-7106bf52b5c9?op=ORIGINAL",
    },
    {
        "letter": "letter_12feb", "index": 4, "file": "letter_12feb_04_CR_1_180_b0007_f0035_00024.jpg",
        "title": "CR 1 180_b0007_f0035_00024.jpg", "flid": "a8ece9d9-42d9-46de-a4c9-e1bfb7515a7d",
        "bytes": 286321, "sha256": "1bea11d574872afefdd3c2b710356885248d256b4776ed9e5a1212d91fafbd4b",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/a8ece9d9-42d9-46de-a4c9-e1bfb7515a7d?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 1, "file": "letter_22feb_01_CR_1_180_b0007_f0035_00025.jpg",
        "title": "CR 1 180_b0007_f0035_00025.jpg", "flid": "fc7f12cc-89a7-4403-b9c0-1d99d6678695",
        "bytes": 771477, "sha256": "f4362af762d44528e1fba4a7490e720cf2faeb82a52caaafbeb19cf5121fb39c",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/fc7f12cc-89a7-4403-b9c0-1d99d6678695?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 2, "file": "letter_22feb_02_CR_1_180_b0007_f0035_00026.jpg",
        "title": "CR 1 180_b0007_f0035_00026.jpg", "flid": "2b2cee13-868b-4dd7-a186-c16ca7611d1e",
        "bytes": 790971, "sha256": "d1462e92b53625b1456a696737ce4ba2ff991844d3ff6d1d05e07b3d768e0df5",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/2b2cee13-868b-4dd7-a186-c16ca7611d1e?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 3, "file": "letter_22feb_03_CR_1_180_b0007_f0035_00027.jpg",
        "title": "CR 1 180_b0007_f0035_00027.jpg", "flid": "88f8046f-f70e-463b-b2f4-f8805cec8f5d",
        "bytes": 681373, "sha256": "0d4fd667f02feed7ad701ec0410865611d74e19f2115d2f94d761a730ff072e1",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/88f8046f-f70e-463b-b2f4-f8805cec8f5d?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 4, "file": "letter_22feb_04_CR_1_180_b0007_f0035_00028.jpg",
        "title": "CR 1 180_b0007_f0035_00028.jpg", "flid": "cb4c1f60-36c1-4ed8-bfba-7c3ba93f3955",
        "bytes": 665385, "sha256": "60569113ab96c4f7d63c054d23aa4ad7ec44f3d1c5fbb2fa607a840428151518",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/cb4c1f60-36c1-4ed8-bfba-7c3ba93f3955?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 5, "file": "letter_22feb_05_CR_1_180_b0007_f0035_00029.jpg",
        "title": "CR 1 180_b0007_f0035_00029.jpg", "flid": "f568e384-2721-4240-9777-7b10a454dd41",
        "bytes": 331532, "sha256": "bdd5e81658206944aa2b80cc0900d0e643f540162ef018ba6ef1b4a932adf50c",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/f568e384-2721-4240-9777-7b10a454dd41?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 6, "file": "letter_22feb_06_CR_1_180_b0007_f0035_00030.jpg",
        "title": "CR 1 180_b0007_f0035_00030.jpg", "flid": "267a6624-e8b7-4a25-83cf-d5744f9cdd6c",
        "bytes": 269639, "sha256": "18a2b854d811af59b82630e6bc1a90b05b9c5096fdae7c2ec09730c920d56339",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/267a6624-e8b7-4a25-83cf-d5744f9cdd6c?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 7, "file": "letter_22feb_07_CR_1_180_b0007_f0035_00031.jpg",
        "title": "CR 1 180_b0007_f0035_00031.jpg", "flid": "64ebb1ef-4a6b-412c-bd38-da329951fa3e",
        "bytes": 345324, "sha256": "1be2c93bdc4cc013fc6a99693923f59309985b5e71102add9e9acf53c672a1c0",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/64ebb1ef-4a6b-412c-bd38-da329951fa3e?op=ORIGINAL",
    },
    {
        "letter": "letter_22feb", "index": 8, "file": "letter_22feb_08_CR_1_180_b0007_f0035_00032.jpg",
        "title": "CR 1 180_b0007_f0035_00032.jpg", "flid": "b7ed372f-2084-4018-8b04-0197ae2e1057",
        "bytes": 322579, "sha256": "ad908572a1f2b470eb314533b5366441adb729da103e3fd483f98dbed5b94ea5",
        "url": "https://catalog.churchofjesuschrist.org/api/delivery/b7ed372f-2084-4018-8b04-0197ae2e1057?op=ORIGINAL",
    },
]


def check_no_control_chars(path):
    data = open(path, "rb").read()
    return [
        (i, b)
        for i, b in enumerate(data)
        if (b < 0x20 and b != 0x0A) or b == 0x7F
    ]


def build_checks(res):
    checks = []

    def assert_check(name, cond, detail=""):
        checks.append({"check": name, "passed": bool(cond), "detail": detail})
        if not cond:
            raise AssertionError(f"CHECK FAILED: {name} -- {detail}")

    # 1. Core transcription invariants
    ct = "".join(R.LINES)
    assert_check("len_336", len(ct) == 336, f"len={len(ct)}")
    assert_check("line_count_9", len(R.LINES) == 9, f"lines={len(R.LINES)}")
    assert_check("lower_alpha_only", ct.isalpha() and ct.islower(), "a-z lowercase")
    assert_check("missing_j_z", res["missing_letters_full"] == ["j", "z"], str(res["missing_letters_full"]))
    assert_check("status_honest", res["status"] == "UNSOLVED_STRUCTURAL_ANALYSIS", res["status"])
    assert_check("no_false_plaintext", res["plaintext_recovered"] is False, "false")

    # 2. Block split & b2+b4 grammar invariants
    g = res["b24_grammar"]
    assert_check("b13_chi2_lt_30", res["blocks"]["b1_plus_b3_chi2"] < 30.0, str(res["blocks"]["b1_plus_b3_chi2"]))
    assert_check("b24_present_16", len(g["present_16"]) == 16, "".join(g["present_16"]))
    assert_check("b24_p_zero_forbid_lt_1e12", g["p_zero_forbidden_in_112"] < 1e-12, f"{g['p_zero_forbidden_in_112']:.3e}")
    assert_check("b24_diff_plus1_23", g["diff_plus1_b24"] == 23 and g["diff_plus1_b24_z"] > 8.0, f"23 (z={g['diff_plus1_b24_z']})")
    assert_check("mu_inc_33_of_39", g["mu_strictly_increasing"] == 33 and g["mu_adj_pairs"] == 39 and g["mu_equal"] == 0, "33/39, 0 eq")
    assert_check("mu_max_asc_step_3", g["mu_max_ascending_step"] == 3 and g["mu_all_steps_le3_p"] < 1e-7, f"max=+3 p={g['mu_all_steps_le3_p']:.2e}")
    assert_check("mu_exit_only_lgc", set(g["deterministic_rules"]["mu_exit_targets"].keys()) == {"l", "g", "c"}, str(g["deterministic_rules"]["mu_exit_targets"]))
    assert_check("nonmu_dag_30_of_40", g["nonmu_dag_forward_edges"] == 30 and g["nonmu_dag_total_edges"] == 40, "30/40")

    # 3. Width-14 frequency gradient, letter column zones & lag-14 col 0..2 concentration
    fg = res["w14_frequency_gradient"]
    assert_check("w14_freq_grad_t_lt_neg3_5", fg["per_char_t_stat"] < -3.5, f"r={fg['per_char_r_col_vs_log_eng']} t={fg['per_char_t_stat']}")
    assert_check("w14_unique_top_width", fg["width_scan_top5"][0]["width"] == 14, str(fg["width_scan_top5"][0]))
    assert_check("w14_all_4_quarters_negative", all(v < -0.15 for v in fg["quarter_r_log_eng"].values()), str(fg["quarter_r_log_eng"]))

    lz = res["letter_column_zones"]
    assert_check("letter_zone_b1_b3_r_gt_06", lz["r_mean_col_b1_vs_b3"] > 0.6 and lz["t_mean_col_b1_vs_b3"] > 3.0, f"r={lz['r_mean_col_b1_vs_b3']} t={lz['t_mean_col_b1_vs_b3']}")
    assert_check("extreme6_all_in_forb", lz["extreme6_in_b24_forbidden"] == 6 and lz["extreme6_hypergeom_p"] < 0.001, f"6/6 p={lz['extreme6_hypergeom_p']:.6f}")

    lc = res["lag14_col012_concentration"]
    assert_check("lag14_40_of_322", lc["overall_matches"] == 40 and lc["overall_z"] > 4.0, f"40/322 z={lc['overall_z']}")
    assert_check("col012_within_18_of_60", lc["col012_within_matches"] == 18 and lc["col012_within_pairs"] == 60, "18/60")
    assert_check("all_3_trigrams_at_col0", len(lc["lag14_trigrams"]) == 3 and all(x["col"] == 0 for x in lc["lag14_trigrams"]), str(lc["lag14_trigrams"]))

    cm = res["cross_block_mu_correlation"]
    assert_check("cross_block_mu_r_gt_08", cm["pearson_r"] > 0.8 and cm["exact_9fact_perm_p"] < 0.005, f"r={cm['pearson_r']} p={cm['exact_9fact_perm_p']}")

    assert_check("vig14_b13_all_a", res["negative_controls"]["vig14_b13_optimal_key"] == "a" * 14, res["negative_controls"]["vig14_b13_optimal_key"])
    assert_check("playfair_excluded", res["negative_controls"]["playfair_even_doubles_count"] == 6, "6 even doubles")

    # 4. Scan manifest metadata (and on-disk SHA-256 verification when scans/ is present)
    assert_check("chl_scan_metadata_12", len(CHL_SCANS) == 12, "12 CHL archival images recorded")
    local_scans_dir = os.path.join(HERE, "scans")
    if os.path.isdir(local_scans_dir):
        for item in CHL_SCANS:
            fp = os.path.join(local_scans_dir, item["file"])
            if os.path.exists(fp):
                raw = open(fp, "rb").read()
                sha = hashlib.sha256(raw).hexdigest()
                ok = (len(raw) == item["bytes"]) and (sha == item["sha256"])
                assert_check(f"scan_sha_{item['file']}", ok, f"{len(raw)} bytes sha256={sha[:16]}")

    # 5. Control-character check on text deliverables (read-only)
    for fn in ["LICENSE", "replay_cat11889.py", "verify_cat11889.py", "REPORT_cat11889.md"]:
        fp = os.path.join(HERE, fn)
        assert_check(f"exists_{fn}", os.path.exists(fp), fn)
        bad = check_no_control_chars(fp)
        assert_check(f"no_ctrl_{fn}", len(bad) == 0, f"bad={bad[:5]}")

    return checks


def main():
    write_mode = "--write" in sys.argv[1:]
    res = R.run_analysis()
    checks = build_checks(res)

    scans_clean = [
        {k: item[k] for k in ("letter", "index", "title", "flid", "bytes", "sha256", "url")}
        for item in CHL_SCANS
    ]
    out = {
        "schema": "cryptanalysis_structural_packet_v2",
        "catalogue_id": 11889,
        "title": "W. S. DeWitt's \"Cipher Dispatch No. 1296\", printed challenge cipher sent to the Mormon Church, February 1882",
        "shelfmark": "Church History Library, Salt Lake City, CR 1 180, Box 7, Folder 35 (items 00021-00032)",
        "classification": "UNSOLVED_STRUCTURAL_ANALYSIS",
        "prior_work_status": "Open; no prior solution or published key found in catalogue, patents, or contemporary 1882 newspapers. Written telegraphic specimen mentioned in Feb 12 letter is absent from CR 1 180.",
        "blocked_sources": [],
        "analysis": res,
        "scans": scans_clean,
        "verification": {
            "checks_total": len(checks),
            "checks_passed": sum(1 for c in checks if c["passed"]),
            "all_passed": all(c["passed"] for c in checks),
            "checks": checks,
        },
    }

    out_path = os.path.join(HERE, "cat11889_verified.json")
    raw_json = json.dumps(out, indent=2, ensure_ascii=True) + "\n"

    if write_mode:
        with open(out_path, "wb") as f:
            f.write(raw_json.encode("ascii"))
        bad_json = check_no_control_chars(out_path)
        if bad_json:
            raise AssertionError(f"Control chars in cat11889_verified.json: {bad_json[:5]}")
        print(f"ALL {len(checks)}/{len(checks)} CHECKS PASSED; WROTE {out_path} ({len(raw_json)} bytes, 0 control chars).")
    else:
        if not os.path.exists(out_path):
            raise AssertionError(f"Missing {out_path}; run with --write to generate.")
        bad_json = check_no_control_chars(out_path)
        if bad_json:
            raise AssertionError(f"Control chars in cat11889_verified.json: {bad_json[:5]}")
        on_disk = json.load(open(out_path, encoding="utf-8"))
        if on_disk.get("analysis") != res:
            raise AssertionError("cat11889_verified.json analysis block differs from replay_cat11889.run_analysis()")
        if on_disk.get("scans") != scans_clean:
            raise AssertionError("cat11889_verified.json scans block differs from CHL_SCANS")
        print(f"ALL {len(checks)}/{len(checks)} CHECKS PASSED (read-only parity verified; 0 file mutations; 0 control chars).")


if __name__ == "__main__":
    main()
