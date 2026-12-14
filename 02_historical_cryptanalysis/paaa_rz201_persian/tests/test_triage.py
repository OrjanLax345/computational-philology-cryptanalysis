"""Triage, R2 exclusion, mathematical threshold, and corpora acceptance tests (SPEC §4, §5)."""

from __future__ import annotations

from pathlib import Path

from acceptance_helpers import (
    REQUIRED_CORPUS_LANGS,
    WORK_ROOT,
    is_r2_excluded,
    load_json,
    normalize_numeric_id,
)

REQUIRED_SUMMARY_KEYS = {
    "EXCLUDED_R2",
    "REJECT_NO_PUBLIC_TXT",
    "REJECT_CODEBOOK_NOMENCLATOR",
    "REJECT_BELOW_UNICITY",
    "REJECT_HIGH_HOMOPHONIC_OR_NOISE",
    "REJECT_ALREADY_SOLVED",
    "SHORTLISTED_SWEET_SPOT",
}

REQUIRED_METRIC_KEYS = {
    "mode",
    "N",
    "V",
    "N_over_V",
    "f1",
    "f1_over_V",
    "ioc",
    "h1_bits",
    "chao1",
    "unicity_U_tokens",
    "ratio_N_to_U",
    "best_period_p",
    "periodic_ioc",
    "kasiski_repeats",
}

REQUIRED_GENUINENESS_KEYS = {
    "r2_excluded",
    "decrypt_has_dec",
    "decrypt_has_key",
    "web_solution_found",
    "citations",
}


def test_triage_artifacts_exist() -> None:
    triage_dir = WORK_ROOT / "triage"
    log_path = triage_dir / "triage_log.json"
    summary_path = triage_dir / "triage_summary.md"
    assert log_path.is_file(), f"Missing triage log: {log_path}"
    assert summary_path.is_file(), f"Missing triage summary: {summary_path}"
    assert summary_path.read_text(encoding="utf-8").strip(), "triage_summary.md is empty"


def test_corpora_manifest_exists_with_all_required_languages() -> None:
    corpora_dir = WORK_ROOT / "cache" / "corpora"
    manifest_path = corpora_dir / "corpora_manifest.json"
    assert manifest_path.is_file(), f"Missing corpora manifest: {manifest_path}"
    manifest = load_json(manifest_path)
    assert isinstance(manifest, dict), "corpora_manifest.json must be a JSON object"

    if "languages" in manifest and isinstance(manifest["languages"], dict):
        lang_map = manifest["languages"]
    elif "corpora" in manifest and isinstance(manifest["corpora"], dict):
        lang_map = manifest["corpora"]
    else:
        lang_map = manifest

    present = {k.lower() for k in lang_map.keys()}
    missing = sorted(REQUIRED_CORPUS_LANGS - present)
    assert not missing, f"corpora_manifest.json missing required languages: {missing}"

    for lang in sorted(REQUIRED_CORPUS_LANGS):
        entry = lang_map.get(lang) or lang_map.get(lang.upper())
        assert entry, f"Empty manifest entry for language {lang!r}"
        # Verify at least one referenced file (or prefixed file in cache/corpora) exists
        referenced_files: list[Path] = []
        if isinstance(entry, str):
            referenced_files.append(Path(entry))
        elif isinstance(entry, dict):
            for k, v in entry.items():
                if isinstance(v, str) and any(
                    tok in k for tok in ("path", "file", "corpus", "wordlist", "ngram")
                ):
                    referenced_files.append(Path(v))
        if referenced_files:
            resolved = [
                (corpora_dir / p if not p.is_absolute() and (corpora_dir / p).exists() else WORK_ROOT / p if not p.is_absolute() else p)
                for p in referenced_files
            ]
            assert any(p.is_file() and p.stat().st_size > 0 for p in resolved), (
                f"No non-empty corpus file found for {lang!r} from {referenced_files}"
            )


def test_triage_log_schema_and_summary_counts() -> None:
    data = load_json(WORK_ROOT / "triage" / "triage_log.json")
    for key in (
        "generated_at_utc",
        "sources_scanned",
        "total_candidates_inspected",
        "summary_counts",
        "candidates",
    ):
        assert key in data, f"triage_log.json missing top-level key {key!r}"

    candidates = data["candidates"]
    assert isinstance(candidates, list)
    assert data["total_candidates_inspected"] == len(candidates)
    assert data["total_candidates_inspected"] >= 204, (
        "Triage must inspect at least all 204 records in decrypt_transc_clean.json"
    )

    counts = data["summary_counts"]
    assert isinstance(counts, dict)
    missing_counts = sorted(REQUIRED_SUMMARY_KEYS - set(counts.keys()))
    assert not missing_counts, f"summary_counts missing keys: {missing_counts}"

    for key, val in counts.items():
        actual = sum(1 for c in candidates if c.get("decision") == key)
        assert actual == val, (
            f"summary_counts[{key!r}]={val} disagrees with candidate decision count={actual}"
        )


def test_triage_candidate_metrics_and_genuineness_schema() -> None:
    data = load_json(WORK_ROOT / "triage" / "triage_log.json")
    for idx, cand in enumerate(data["candidates"]):
        cid = cand.get("candidate_id", f"index={idx}")
        for field in (
            "candidate_id",
            "source",
            "title",
            "url",
            "cipher_family_guess",
            "language_guess",
            "metrics",
            "genuineness_check",
            "decision",
            "decision_reason",
        ):
            assert field in cand, f"Candidate {cid} missing field {field!r}"

        metrics = cand["metrics"]
        assert isinstance(metrics, dict), f"Candidate {cid} metrics must be dict"
        missing_m = sorted(REQUIRED_METRIC_KEYS - set(metrics.keys()))
        assert not missing_m, f"Candidate {cid} metrics missing keys: {missing_m}"

        gen = cand["genuineness_check"]
        assert isinstance(gen, dict), f"Candidate {cid} genuineness_check must be dict"
        missing_g = sorted(REQUIRED_GENUINENESS_KEYS - set(gen.keys()))
        assert not missing_g, f"Candidate {cid} genuineness_check missing keys: {missing_g}"
        assert isinstance(gen["citations"], list), f"Candidate {cid} citations must be list"


def test_r2_exclusions_and_no_false_exclusion_on_digit_6() -> None:
    data = load_json(WORK_ROOT / "triage" / "triage_log.json")
    for cand in data["candidates"]:
        cid = cand.get("candidate_id")
        title = cand.get("title")
        url = cand.get("url")
        decision = cand.get("decision")
        r2_flag = cand["genuineness_check"]["r2_excluded"]

        excluded_by_spec = is_r2_excluded(
            candidate_id=cid,
            source_id=cid,
            title=title,
            url=url,
        )

        if decision == "SHORTLISTED_SWEET_SPOT":
            assert not excluded_by_spec, (
                f"SHORTLISTED_SWEET_SPOT candidate {cid!r} ({title!r}) violates R2 exclusions"
            )
            assert r2_flag is False

        if excluded_by_spec:
            assert decision == "EXCLUDED_R2" and r2_flag is True, (
                f"R2-excluded candidate {cid!r} ({title!r}) must have decision=EXCLUDED_R2 "
                f"and r2_excluded=true, got decision={decision!r}, r2_excluded={r2_flag!r}"
            )

        # Ensure non-excluded IDs containing digit '6' (e.g. R674, R8756) were NOT falsely excluded
        norm_id = normalize_numeric_id(cid)
        if norm_id.isdigit() and "6" in norm_id and norm_id != "6" and not excluded_by_spec:
            assert decision != "EXCLUDED_R2" and r2_flag is False, (
                f"Non-excluded candidate {cid!r} containing '6' was falsely flagged EXCLUDED_R2"
            )


def test_shortlisted_candidates_pass_mathematical_and_genuineness_gates() -> None:
    data = load_json(WORK_ROOT / "triage" / "triage_log.json")
    shortlisted = [
        c for c in data["candidates"] if c.get("decision") == "SHORTLISTED_SWEET_SPOT"
    ]
    for cand in shortlisted:
        cid = cand["candidate_id"]
        gen = cand["genuineness_check"]
        m = cand["metrics"]
        fam = str(cand["cipher_family_guess"]).lower()

        assert gen["r2_excluded"] is False, f"{cid}: r2_excluded must be false"
        assert gen["decrypt_has_dec"] is False, f"{cid}: decrypt_has_dec must be false"
        assert gen["decrypt_has_key"] is False, f"{cid}: decrypt_has_key must be false"
        assert gen["web_solution_found"] is False, f"{cid}: web_solution_found must be false"

        N = m["N"]
        V = m["V"]
        U = m["unicity_U_tokens"]
        ioc = m["ioc"]
        p_ioc = m["periodic_ioc"]
        best_p = m["best_period_p"]
        ratio = m["ratio_N_to_U"]

        assert N >= 150, f"{cid}: N={N} < 150"
        assert U is not None and N >= U, f"{cid}: N={N} < U={U}"
        assert V <= 80, f"{cid}: V={V} > 80 (2-part codebook territory)"
        if V >= 66:
            assert m["N_over_V"] >= 5.0 and m["f1_over_V"] < 0.35, (
                f"{cid}: codebook threshold triggered for V={V}"
            )

        if fam in ("monoalphabetic", "homophonic"):
            assert 20 <= V <= 65, f"{cid}: Profile A requires 20 <= V <= 65, got V={V}"
            assert ioc >= 0.018, f"{cid}: Profile A requires IoC >= 0.018, got {ioc}"
            assert ratio >= 1.2, f"{cid}: Profile A requires N/U >= 1.2, got {ratio}"
            pure_mono_ok = 20 <= V <= 35 and ioc >= 0.045 and N >= max(150, 6 * V) and ratio >= 2.0
            assert N >= max(350, 6 * V) or pure_mono_ok, (
                f"{cid}: Profile A N={N}, V={V}, IoC={ioc}, N/U={ratio} fails threshold"
            )
        elif fam in ("polyalphabetic", "vigenere", "beaufort", "porta"):
            assert 15 <= V <= 32, f"{cid}: Profile B requires 15 <= V <= 32, got V={V}"
            assert best_p is not None and best_p >= 2, f"{cid}: invalid best_period_p={best_p}"
            assert p_ioc is not None and p_ioc >= 0.050, f"{cid}: periodic_ioc={p_ioc} < 0.050"
            assert N >= max(150, 8 * best_p), f"{cid}: N={N} < max(150, 8*p)"
            assert ratio >= 1.5, f"{cid}: Profile B requires N/U >= 1.5, got {ratio}"
        elif fam == "transposition":
            assert 15 <= V <= 35, f"{cid}: Profile C requires 15 <= V <= 35, got V={V}"
            assert ioc >= 0.055, f"{cid}: Profile C requires IoC >= 0.055, got {ioc}"
            assert ratio >= 2.0, f"{cid}: Profile C requires N/U >= 2.0, got {ratio}"
        else:
            assert V <= 65, f"{cid}: V={V} > 65"
            assert (ioc >= 0.018) or (p_ioc is not None and p_ioc >= 0.050), (
                f"{cid}: ioc={ioc}, periodic_ioc={p_ioc} fail sweet-spot threshold"
            )