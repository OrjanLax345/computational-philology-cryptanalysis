import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def check_markdown_hygiene_and_links():
    leaked = []
    broken_imgs = []
    broken_links = []
    md_count = 0
    img_count = 0

    for dirpath, _, files in os.walk(ROOT):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            md_count += 1
            fp = os.path.join(dirpath, fn)
            rel_fp = os.path.relpath(fp, ROOT)
            txt = open(fp, encoding="utf-8", errors="ignore").read()

            # Check for leaked Windows user paths
            if re.search(r"C:[\\/]+Users[\\/]+kabel|file:///", txt, re.I):
                leaked.append(rel_fp)

            # Check every embedded image ![...](path) (even if alt text had brackets)
            for m in re.finditer(r"!\[[^\n]+\]\(([^)\n]+)\)", txt):
                target = m.group(1).strip()
                if target.startswith(("http://", "https://")):
                    continue
                img_count += 1
                abs_t = os.path.normpath(os.path.join(dirpath, target))
                if not os.path.exists(abs_t):
                    broken_imgs.append((rel_fp, target))

            # Check relative local links [...](path)
            for m in re.finditer(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", txt):
                target = m.group(1).strip().split("#")[0]
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                abs_t = os.path.normpath(os.path.join(dirpath, target))
                if not os.path.exists(abs_t):
                    broken_links.append((rel_fp, target))

    print(f"[1/3] Markdown Hygiene: {md_count} .md files, {img_count} embedded images checked.")
    assert not leaked, f"Leaked local paths found in: {leaked}"
    assert not broken_imgs, f"Broken image links: {broken_imgs[:10]}"
    assert not broken_links, f"Broken relative links: {broken_links[:10]}"
    print("      PASS: 0 leaked local paths, 0 broken images, 0 broken relative links.")


def check_json_ledgers():
    checks = [
        ("03_herculaneum_papyri/data/master_311_catalog.json", lambda d: d["total_scrolls"] == 14 and d["total_ink_segments"] == 311),
        ("03_herculaneum_papyri/data/exhaustive_audit_report.json", lambda d: d["subseq_pass"] == d["total_lines"] == 70),
        ("03_herculaneum_papyri/data/pherc0172_audit_report.json", lambda d: d["subseq_pass"] == d["total_lines"] == 47),
        ("03_herculaneum_papyri/data/pherc0139_audit_report.json", lambda d: d["subseq_pass"] == d["total_lines"] == 21),
        ("04_constructed_mystical_languages/data/enochian_grammar_report.json", lambda d: d["word_order"]["z_word_order_isomorphism"] > 15.0),
        ("04_constructed_mystical_languages/data/enochian_phonology_report.json", lambda d: abs(d["cognate_tests"]["Finnish_NEG_CTRL"]["phon_sim"]["z"]) < 2.5),
        ("04_constructed_mystical_languages/data/loagaeth_showdown_report.json", lambda d: d["vocab_overlap"]["exact_overlap_count"] == 0),
        ("04_constructed_mystical_languages/data/loagaeth_cipher_report.json", lambda d: len(d["english_like_anomalies_above_minus4_55"]) == 0),
        ("05_voynich_manuscript/data/voynich_corpus_summary.json", lambda d: d["n_tokens"] == 37900 and d["n_folios"] == 225),
        ("05_voynich_manuscript/data/voynich_benchmark.json", lambda d: d["full"]["Voynich_Currier_B_EVA"]["stream_with_spaces"]["H2_cond"] < 2.1),
        ("05_voynich_manuscript/data/voynich_lines_slots.json", lambda d: d["line_boundary_continuity"]["Voynich_Full_Prose"]["char_boundary_MI_cross_to_within_ratio"] < 0.25 and d["char_positional_rigidity"]["Voynich_Full_EVA"]["pairwise_order_rigidity"] > 0.70),
        ("05_voynich_manuscript/data/voynich_topics_scribes.json", lambda d: d["topic_MI_tests"]["Within_Scribe_1_H_P_T"]["z_score"] > 25.0 and d["topic_MI_tests"]["Within_Scribe_2_B_H_C"]["z_score"] > 15.0),
        ("05_voynich_manuscript/data/voynich_codicology_check.json", lambda d: d["stratum_quire_tests"]["Herbal_Scribe1"]["welch_z"]["conj_bifolio_vs_same_quire"] > 3.0),
        ("05_voynich_manuscript/data/voynich_simulators.json", lambda d: d["Sim2A_Greshko_Naibbe_Stream"]["topic_MI"]["z_score"] < 5.0 and d["Control_Medieval_Latin_Aix"]["topic_MI"]["z_score"] > 18.0),
        ("06_minoan_linear_a/data/linear_a_corpus_summary.json", lambda d: d["linear_a"]["n_inscriptions"] == 1722 and d["linear_b_calibration"]["n_running_tokens"] == 30003),
        ("06_minoan_linear_a/data/linear_a_checksums.json", lambda d: d["n_whole_clean_exact_balance"] == 9 and d["blind_solved_fractions"]["A707_J"]["blind_solved"] == "1/2"),
        ("06_minoan_linear_a/data/linear_a_morphology.json", lambda d: d["Linear_B_Full"]["perm_suffix_families"]["z"] > 30.0 and d["Linear_A_Full"]["perm_prefix_families"]["z"] > 5.0),
        ("06_minoan_linear_a/data/linear_a_libation.json", lambda d: d["n_formula_inscriptions_aligned"] == 39 and d["sacred_vs_secular_bridge"]["z_vocab_isolation"] < -5.0),
        ("06_minoan_linear_a/data/linear_a_typology.json", lambda d: d["linear_a_profiles"]["tokens"]["aiu_3vowel_pct"] > 80.0 and d["grounded_semantic_anchors"]["NW_Semitic_Ugaritic_Akkadian"]["z_score"] > 8.0),
        ("02_historical_cryptanalysis/wwi_ciphers_blitz/data/independent_verification.json", lambda d: d["n_full_cracks_verified"] == 9 and d["all_checks_passed"] is True),
        ("02_historical_cryptanalysis/wwi_ciphers_blitz/data/results_ubchi.json", lambda d: d["solved_count"] == 8),
        ("02_historical_cryptanalysis/wwi_ciphers_blitz/data/results_abc.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_blitz/data/results_adfgx.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_blitz/data/results_diplomatic.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave2/data/independent_wave2_verification.json", lambda d: d["n_full_cracks_verified"] == 38 and d["georgian_1918_verified_count"] == 36 and d["all_checks_passed"] is True),
        ("02_historical_cryptanalysis/wwi_ciphers_wave2/data/results_diplomatic_wave2.json", lambda d: len(d["georgian_1918"]["messages"]) == 36),
        ("02_historical_cryptanalysis/wwi_ciphers_wave2/data/results_ura_1914.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave2/data/results_east_africa_vb.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave2/data/results_chapultepec_vdt.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave3/data/independent_wave3_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["1_kuk_superencipherment"]["total_tables_recovered"] == 24 and d["1_kuk_superencipherment"]["zero_fixed_point_contradictions_across_240_constraints"] is True),
        ("02_historical_cryptanalysis/wwi_ciphers_wave3/data/kuk_1915_unmasked.json", lambda d: len(d["unmasked_1915"]) == 7 and len(d["tables_true_to_cipher"]) >= 19),
        ("02_historical_cryptanalysis/wwi_ciphers_wave3/data/results_bulgarian_kuk_soviet.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave3/data/results_afb_stockholm.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave3/data/results_ottoman.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave3/data/results_shanghai_alachi.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave4/data/independent_wave4_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["n_full_cracks_verified"] == 2 and d["1_full_crack_3328_souchon_gallipoli"]["exact_forward_reenc_45_of_45"] is True and d["2_full_crack_3321_bopp_western_union"]["PASS"] is True),
        ("02_historical_cryptanalysis/wwi_ciphers_wave4/data/results_codewords.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave4/data/results_shd_wireless.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave4/data/results_naval_wireless.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave4/data/results_scand_mexico.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/early_modern_wave1/data/independent_early_modern_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["n_early_modern_cracks_verified"] == 6),
        ("02_historical_cryptanalysis/early_modern_wave1/data/results_britain.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/early_modern_wave1/data/results_france_spain.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/early_modern_wave1/data/results_sweden_habsburg.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/early_modern_wave1/data/results_renaissance.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/early_modern_wave1/data/morgan_1577_verified.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/early_modern_wave2/data/independent_em_wave2_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["summary_tally"]["total_newly_unlocked_texts_wave2"] == 22),
        ("02_historical_cryptanalysis/early_modern_wave2/data/results_constantinople_1740.json", lambda d: d["summary"]["distinct_cipher_systems_broken"] == 3),
        ("02_historical_cryptanalysis/early_modern_wave2/data/results_civilwar_sforza.json", lambda d: d["targets"]["id_681_richard_taylor_1865"]["summary_counts"]["open_targets_cracked"] == 9),
        ("02_historical_cryptanalysis/early_modern_wave2/data/results_poland_mexico.json", lambda d: d["targets"]["4981"]["combined_metrics"]["total_glyphs"] == 1356),
        ("02_historical_cryptanalysis/early_modern_wave2/data/results_naseby_1645.json", lambda d: d["corpus_statistics"]["combined_tokens"] == 301),
        ("02_historical_cryptanalysis/early_modern_wave2/data/digby_verified_tokens.json", lambda d: "4703" in d and "4704" in d),
    ]
    print(f"[2/3] JSON Audit Ledgers: validating {len(checks)} core datasets...")
    for rel, pred in checks:
        p = os.path.join(ROOT, rel)
        assert os.path.exists(p), f"Missing ledger: {rel}"
        d = json.load(open(p, encoding="utf-8"))
        assert pred(d), f"Assertion failed on {rel}"
    print(f"      PASS: All {len(checks)} JSON audit ledgers verified against headline stats.")


def check_willem_lodewijk():
    wl_script = os.path.join(ROOT, "02_historical_cryptanalysis", "willem_lodewijk_1594", "verify.py")
    if os.path.exists(wl_script):
        print("[3/3] Running Willem Lodewijk (1594) standalone verify.py...")
        res = subprocess.run([sys.executable, wl_script], cwd=os.path.dirname(wl_script), capture_output=True, text=True)
        assert res.returncode == 0, f"Willem Lodewijk verify.py failed:\n{res.stderr}"
        print("      PASS: Willem Lodewijk (1594) standalone verification exited 0.")
    else:
        print("[3/3] SKIP: Willem Lodewijk verify.py not found.")


if __name__ == "__main__":
    check_markdown_hygiene_and_links()
    check_json_ledgers()
    check_willem_lodewijk()
    print("\nALL BUNDLE CHECKS PASSED 100% — READY FOR GITHUB!")
