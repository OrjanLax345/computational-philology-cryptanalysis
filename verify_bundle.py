import hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def check_markdown_hygiene_and_links():
    leaked = []
    broken_imgs = []
    broken_links = []
    md_count = 0
    py_count = 0
    img_count = 0

    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in files:
            fp = os.path.join(dirpath, fn)
            rel_fp = os.path.relpath(fp, ROOT)
            if fn.endswith(".py"):
                py_count += 1
                if fn != "verify_bundle.py":
                    txt = open(fp, encoding="utf-8", errors="ignore").read()
                    if re.search(r"C:[\\/]+Users[\\/]+kabel", txt, re.I):
                        leaked.append(rel_fp)
                continue
            if not fn.endswith(".md"):
                continue
            md_count += 1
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

    print(f"[1/4] Markdown & Python Hygiene: {md_count} .md files, {py_count} .py files, {img_count} embedded images checked.")
    assert not leaked, f"Leaked local paths found in: {leaked}"
    assert not broken_imgs, f"Broken image links: {broken_imgs[:10]}"
    assert not broken_links, f"Broken relative links: {broken_links[:10]}"
    print("      PASS: 0 leaked local paths (.md/.py), 0 broken images, 0 broken relative links.")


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
        ("02_historical_cryptanalysis/wwi_ciphers_wave5/data/independent_wave5_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["1_paaa_unidentified_6_cracks"]["7452_enver_pasha_senussi_1914"]["PASS"] is True and d["3_ioof_3643_crack"]["PASS"] is True),
        ("02_historical_cryptanalysis/wwi_ciphers_wave5/data/results_w5_paaa_7430.json", lambda d: d["verified_full_cracks_count"] == 6 and 7452 in d["verified_full_cracks_ids"]),
        ("02_historical_cryptanalysis/wwi_ciphers_wave5/data/results_w5_ottoman_french.json", lambda d: d["headline_breakthroughs"]["cracked_wwi_ottoman_cables_count"] == 6),
        ("02_historical_cryptanalysis/wwi_ciphers_wave5/data/results_w5_wireless_royal.json", lambda d: len(d["verified_full_plaintext_cracks"]) == 1 and d["verified_full_plaintext_cracks"][0]["id"] == 3643),
        ("02_historical_cryptanalysis/wwi_ciphers_wave5/data/results_w5_hintze_admiralstab.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave6/data/independent_wave6_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["1_strict_deduplication_check"]["overlap_count"] == 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave6/data/results_w6_trackA_fbi_naval.json", lambda d: d["total_targets"] == 10),
        ("02_historical_cryptanalysis/wwi_ciphers_wave6/data/results_w6_trackB_paaa.json", lambda d: d["total_targets"] == 7),
        ("02_historical_cryptanalysis/wwi_ciphers_wave6/data/results_w6_trackC_soviet.json", lambda d: d["total_targets"] == 6),
        ("02_historical_cryptanalysis/wwi_ciphers_wave7/data/independent_wave7_verification.json", lambda d: d["OVERALL_PASS"] is True and d["checks"]["trackA_italian"]["PASS"] is True and d["checks"]["trackB_russian"]["PASS"] is True and d["checks"]["trackC_ottoman"]["PASS"] is True),
        ("02_historical_cryptanalysis/wwi_ciphers_wave7/data/wave7_ciphertexts.json", lambda d: len(d["catalogue_id_map"]) == 16 and len(d["ciphertexts"]) >= 16),
        ("02_historical_cryptanalysis/wwi_ciphers_wave7/data/results_w7_trackA_italian.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave7/data/results_w7_trackB_russian.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/wwi_ciphers_wave7/data/results_w7_trackC_ottoman.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("02_historical_cryptanalysis/early_modern_wave3/data/independent_em_wave3_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["summary_tally"]["total_verified_documents"] == 33),
        ("02_historical_cryptanalysis/early_modern_wave3/data/results_w3_nordic_courts.json", lambda d: d["summary"]["id_1616_lovisa_ulrika_87_89"]["unread_tokens_cracked"] == 303),
        ("02_historical_cryptanalysis/early_modern_wave3/data/results_w3_mexico_cehm.json", lambda d: len(d["verified_cracks"]) == 12),
        ("02_historical_cryptanalysis/early_modern_wave3/data/results_w3_habsburg_sirtori.json", lambda d: len(d["targets"]["ID_1561"]["unread_letters_cracked"]) == 2),
        ("02_historical_cryptanalysis/early_modern_wave3/data/results_w3_poland_philip3.json", lambda d: d["summary"]["documents_deciphered"] == 7),
        ("07_meroitic_kush/data/independent_meroitic_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["1_zero_synthetic_contamination"]["PASS"] is True),
        ("07_meroitic_kush/data/meroitic_morphology.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("07_meroitic_kush/data/meroitic_comparative_sieve.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("07_meroitic_kush/data/meroitic_royal_stelae.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("08_palaeohispanic_iberian/data/independent_palaeohispanic_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["checks_passed"] == d["checks_total"] == 7),
        ("08_palaeohispanic_iberian/data/corpus_hygiene_audit.json", lambda d: d["synthetic_rows_count"] == 0 and d["hesperia_audit"]["forgeries_purged_count"] == 14 and d["tartessian_audit"]["unique_tartessian_inscriptions"] == 55),
        ("08_palaeohispanic_iberian/data/specialist1_phonotactics_geography.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("08_palaeohispanic_iberian/data/specialist2_morphology_plomo.json", lambda d: d["analysis2_turma_salluitana_bipartite_classifier"]["blind_turma_eval_raw_folded"]["POOLED_ALL_NEGATIVES"]["roc_auc"] > 0.84),
        ("08_palaeohispanic_iberian/data/specialist3_comparative_sieve.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("09_indus_valley_script/data/independent_indus_verification.json", lambda d: d["OVERALL_VERIFICATION_PASS"] is True and d["checks_passed"] == d["checks_total"] == 7),
        ("09_indus_valley_script/data/indus_hygiene_audit.json", lambda d: d["total_icit_records"] == 5680 and d["strict_complete_len_ge2_unique_global"] == 2082 and d["west_asia_foreign_total"] == 42),
        ("09_indus_valley_script/data/specialist1_speech_vs_symbols.json", lambda d: abs(d["analysis3_iconography_and_artifact_mi"]["animal_mi"]["SEAL_S_ust2_major8_token"]["MI_z"]) < 2.0 and d["analysis3_iconography_and_artifact_mi"]["artifact_mi"]["Artifact6_Unique_SiteType_token"]["MI_z"] > 25.0),
        ("09_indus_valley_script/data/specialist2_grammar_geography_westasia.json", lambda d: isinstance(d, dict) and len(d) > 0),
        ("09_indus_valley_script/data/specialist3_decipherment_audit.json", lambda d: d["audit1_yajnadevam_sanskrit"]["shannon_unicity_distance"]["unicity_distance_decipher78_trigram_signs"] > 250.0),
    ]
    print(f"[2/4] JSON Audit Ledgers: validating {len(checks)} core datasets...")
    for rel, pred in checks:
        p = os.path.join(ROOT, rel)
        assert os.path.exists(p), f"Missing ledger: {rel}"
        d = json.load(open(p, encoding="utf-8"))
        assert pred(d), f"Assertion failed on {rel}"
    print(f"      PASS: All {len(checks)} JSON audit ledgers verified against headline stats.")


def check_sha256_manifest():
    manifest = os.path.join(ROOT, "CHECKSUMS.sha256")
    assert os.path.exists(manifest), "Missing CHECKSUMS.sha256"
    lines = [ln.strip() for ln in open(manifest, encoding="utf-8") if ln.strip()]
    checked = 0
    for ln in lines:
        expected_hex, rel_path = ln.split("  ", 1)
        fp = os.path.join(ROOT, rel_path.replace("/", os.sep))
        assert os.path.exists(fp), f"Checksum manifest references missing file: {rel_path}"
        h = hashlib.sha256(open(fp, "rb").read()).hexdigest()
        assert h == expected_hex, f"SHA-256 mismatch on {rel_path}: expected {expected_hex}, got {h}"
        checked += 1
    print(f"[3/4] SHA-256 Integrity Manifest (CHECKSUMS.sha256): {checked} files verified.")
    print("      PASS: 100.0% cryptographic SHA-256 match across all tracked files.")


def check_standalone_verifiers():
    verifiers = [
        ("Willem Lodewijk (1594)", os.path.join(ROOT, "02_historical_cryptanalysis", "willem_lodewijk_1594", "verify.py")),
        ("Early Modern Wave 1 (1498-1718)", os.path.join(ROOT, "02_historical_cryptanalysis", "early_modern_wave1", "verify_standalone.py")),
        ("Early Modern Wave 2 (1450-1911)", os.path.join(ROOT, "02_historical_cryptanalysis", "early_modern_wave2", "verify_standalone.py")),
        ("WWI Wave 4 (Gallipoli ID 3328 & Bopp ID 3321)", os.path.join(ROOT, "02_historical_cryptanalysis", "wwi_ciphers_wave4", "verify_standalone.py")),
        ("WWI Wave 5 (Enver Pasha ID 7452, Chkhenkeli ID 7434, Ottoman 6x, IOOF ID 3643)", os.path.join(ROOT, "02_historical_cryptanalysis", "wwi_ciphers_wave5", "verify_standalone.py")),
        ("WWI Wave 6 (Cameroon 21306, Ukrainian 14384, Little Leather Library RG 65, Bulgarian 509)", os.path.join(ROOT, "02_historical_cryptanalysis", "wwi_ciphers_wave6", "verify_standalone.py")),
        ("WWI Wave 7 (PAAA RZ 202/22358 IDs 10799-10814: Carlotti DDI, Russian 4-in-5, Ottoman 0089=4092)", os.path.join(ROOT, "02_historical_cryptanalysis", "wwi_ciphers_wave7", "verify_standalone.py")),
        ("Early Modern & Modern Wave 3 (Veracruz 1914, Lovisa Ulrika 1765, Biermann 1675, Philip II/III, Ogrodzki 1774)", os.path.join(ROOT, "02_historical_cryptanalysis", "early_modern_wave3", "verify_standalone.py")),
        ("Track 7: Meroitic (Ancient Kingdom of Kush — Morphology, 4-Channel Sieve & Royal Stelae)", os.path.join(ROOT, "07_meroitic_kush", "verify_standalone.py")),
        ("Track 8: Pre-Roman Spain (Iberian, Celtiberian, Tartessian & Lusitanian)", os.path.join(ROOT, "08_palaeohispanic_iberian", "verify_standalone.py")),
        ("Track 9: Indus Valley Script (Speech vs. Symbols, West Asian Seals & Decipherment Courtroom)", os.path.join(ROOT, "09_indus_valley_script", "verify_standalone.py")),
    ]
    print(f"[4/4] Running {len(verifiers)} zero-dependency standalone cryptographic verifiers...")
    for label, script in verifiers:
        assert os.path.exists(script), f"Missing standalone verifier: {script}"
        res = subprocess.run([sys.executable, script], cwd=os.path.dirname(script), capture_output=True, text=True)
        assert res.returncode == 0, f"{label} verifier failed:\n{res.stdout}\n{res.stderr}"
        print(f"      PASS: {label} exited 0.")


if __name__ == "__main__":
    check_markdown_hygiene_and_links()
    check_json_ledgers()
    check_sha256_manifest()
    check_standalone_verifiers()
    print("\nALL 4 BUNDLE AUDIT GATES PASSED 100% — READY FOR PEER REVIEW!")
