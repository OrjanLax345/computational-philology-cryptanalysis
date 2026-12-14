"""Black-box acceptance tests for solutions/<slug>/, Check A/B/C, and 200-shuffle controls (SPEC §6.1-6.3)."""

from __future__ import annotations

from typing import Any

from acceptance_helpers import (
    REPORT_PATH,
    WORK_ROOT,
    compute_stream_sha256,
    decode_tokens_independent,
    extract_markdown_section,
    get_solution_dirs,
    is_r2_excluded,
    load_json,
    norm_prose,
    reencode_tokens_independent,
    run_independent_permutation_control,
)

REQUIRED_SOLUTION_FILES = (
    "metadata.json",
    "raw_ciphertext.txt",
    "canonical_tokens.json",
    "key_table.json",
    "aligned_tokens.json",
    "recovered_plaintext.txt",
)


def _find_summary_entry(summary: Any, slug: str) -> dict[str, Any] | None:
    if isinstance(summary, list):
        for item in summary:
            if isinstance(item, dict) and (
                item.get("target_id") == slug or item.get("slug") == slug
            ):
                return item
        return None
    if isinstance(summary, dict):
        if slug in summary and isinstance(summary[slug], dict):
            return summary[slug]
        for container_key in ("targets", "results", "solutions"):
            container = summary.get(container_key)
            if isinstance(container, dict) and slug in container:
                return container[slug]
            if isinstance(container, list):
                for item in container:
                    if isinstance(item, dict) and (
                        item.get("target_id") == slug or item.get("slug") == slug
                    ):
                        return item
    return None


def _extract_bool_check(entry: dict[str, Any], name: str) -> bool | None:
    for container in (entry, entry.get("checks", {}), entry.get("round_trip", {})):
        if not isinstance(container, dict):
            continue
        for key in (name, f"{name}_passed", f"{name}_ok"):
            if key in container:
                val = container[key]
                if isinstance(val, bool):
                    return val
                if isinstance(val, dict) and "passed" in val:
                    return bool(val["passed"])
    return None


def _extract_perm_stats(entry: dict[str, Any]) -> dict[str, Any]:
    for key in ("permutation_control", "null_control", "shuffle_control"):
        if isinstance(entry.get(key), dict):
            return entry[key]
    return entry


def test_solution_count_and_required_six_files() -> None:
    sol_dirs = get_solution_dirs()
    assert len(sol_dirs) <= 4, f"Expected at most 4 cracked targets, got {len(sol_dirs)}"
    if len(sol_dirs) < 2:
        assert REPORT_PATH.is_file(), (
            f"Fewer than 2 targets cracked ({len(sol_dirs)}) and fallback report {REPORT_PATH} is missing"
        )
        report_txt = REPORT_PATH.read_text(encoding="utf-8")
        assert (
            "Mathematical Triage & Solvability Findings" in report_txt
            or "Solvability Findings" in report_txt
        ), "Fallback report must include Mathematical Triage & Solvability Findings when < 2 targets crack"

    for sol_dir in sol_dirs:
        for fname in REQUIRED_SOLUTION_FILES:
            fpath = sol_dir / fname
            assert fpath.is_file(), f"{sol_dir.name}: missing required file {fname}"
            assert fpath.stat().st_size > 0, f"{sol_dir.name}: {fname} is empty"


def test_solutions_r2_exclusions_and_genuineness() -> None:
    for sol_dir in get_solution_dirs():
        meta = load_json(sol_dir / "metadata.json")
        for req in (
            "target_id",
            "source_id",
            "title",
            "language",
            "cipher_family",
            "url",
            "exclusion_checked",
            "genuineness_verified",
            "genuineness_citations",
        ):
            assert req in meta, f"{sol_dir.name}/metadata.json missing {req!r}"

        assert meta["exclusion_checked"] is True, f"{sol_dir.name}: exclusion_checked must be true"
        assert meta["genuineness_verified"] is True, f"{sol_dir.name}: genuineness_verified must be true"
        assert isinstance(meta["genuineness_citations"], list) and meta["genuineness_citations"], (
            f"{sol_dir.name}: genuineness_citations must be non-empty list"
        )
        assert not is_r2_excluded(
            candidate_id=meta.get("target_id"),
            source_id=meta.get("source_id"),
            title=meta.get("title"),
            url=meta.get("url"),
        ), f"{sol_dir.name}: solution violates R2 exclusion list"


def test_check_a_canonical_stream_and_sha256_integrity() -> None:
    for sol_dir in get_solution_dirs():
        raw_text = (sol_dir / "raw_ciphertext.txt").read_text(encoding="utf-8")
        canon = load_json(sol_dir / "canonical_tokens.json")
        key_table = load_json(sol_dir / "key_table.json")

        for field in (
            "canonical_rule",
            "mode",
            "tokens",
            "damaged_indices",
            "normalized_stream_sha256",
        ):
            assert field in canon, f"{sol_dir.name}/canonical_tokens.json missing {field!r}"

        mode = canon["mode"]
        tokens = canon["tokens"]
        damaged_indices = canon["damaged_indices"]
        assert mode in ("token", "char"), f"{sol_dir.name}: invalid mode {mode!r}"
        assert isinstance(tokens, list) and len(tokens) > 0
        assert all(isinstance(t, str) for t in tokens)
        assert isinstance(damaged_indices, list)
        assert damaged_indices == sorted(set(damaged_indices))
        assert all(0 <= idx < len(tokens) for idx in damaged_indices)

        expected_sha = compute_stream_sha256(tokens, mode)
        assert canon["normalized_stream_sha256"] == expected_sha, (
            f"{sol_dir.name}: canonical_tokens SHA-256 mismatch"
        )
        assert key_table.get("normalized_stream_sha256") == expected_sha, (
            f"{sol_dir.name}: key_table SHA-256 mismatch"
        )

        # In-order subsequence check against raw_ciphertext.txt
        raw_lower = raw_text.lower()
        damaged_set = set(damaged_indices)
        pos = 0
        for i, tok in enumerate(tokens):
            if i in damaged_set:
                continue
            found = raw_lower.find(tok.lower(), pos)
            assert found != -1, (
                f"{sol_dir.name}: non-damaged token[{i}]={tok!r} not found in-order in raw_ciphertext.txt"
            )
            pos = found + len(tok)


def test_check_b_forward_decode_and_deterministic_prose_normalization() -> None:
    for sol_dir in get_solution_dirs():
        canon = load_json(sol_dir / "canonical_tokens.json")
        key_table = load_json(sol_dir / "key_table.json")
        aligned = load_json(sol_dir / "aligned_tokens.json")
        recovered_md = (sol_dir / "recovered_plaintext.txt").read_text(encoding="utf-8")

        tokens = canon["tokens"]
        damaged_indices = canon["damaged_indices"]
        damaged_set = set(damaged_indices)

        assert isinstance(aligned, list) and len(aligned) == len(tokens), (
            f"{sol_dir.name}: aligned_tokens length {len(aligned)} != tokens length {len(tokens)}"
        )

        indep_records, decoded_stream = decode_tokens_independent(
            tokens, damaged_indices, key_table
        )

        for i, rec in enumerate(aligned):
            assert rec["index"] == i
            assert rec["raw_token"] == tokens[i]
            expected_dmg = i in damaged_set
            assert rec["is_damaged"] is expected_dmg, (
                f"{sol_dir.name}: token[{i}] is_damaged={rec['is_damaged']} != {expected_dmg}"
            )
            if expected_dmg:
                assert rec["plaintext"] == "[DAMAGED]"
                assert rec["entry_type"] == "damaged"
            else:
                assert "[?unresolved]" not in rec["plaintext"]
                if rec["entry_type"] in ("letter", "digram", "syllable"):
                    assert rec["plaintext"] != "", (
                        f"{sol_dir.name}: empty plaintext at non-damaged index {i}"
                    )

            indep = indep_records[i]
            assert rec["plaintext"].lower() == indep["plaintext"].lower() if key_table["cipher_family"] in ("vigenere", "beaufort", "porta") else rec["plaintext"] == indep["plaintext"]
            assert rec["entry_type"] == indep["entry_type"]
            assert rec["homophone_index"] == indep["homophone_index"]

        prose_sec = extract_markdown_section(recovered_md, "Original-Language Prose")
        trans_sec = extract_markdown_section(recovered_md, "Idiomatic English Translation")
        assert prose_sec, f"{sol_dir.name}: missing ## Original-Language Prose section"
        assert trans_sec, f"{sol_dir.name}: missing ## Idiomatic English Translation section"

        assert norm_prose(decoded_stream) == norm_prose(prose_sec), (
            f"{sol_dir.name}: norm(decoded_stream) != norm(Original-Language Prose)"
        )


def test_check_c_reverse_reencode_non_circular() -> None:
    for sol_dir in get_solution_dirs():
        canon = load_json(sol_dir / "canonical_tokens.json")
        key_table = load_json(sol_dir / "key_table.json")
        aligned = load_json(sol_dir / "aligned_tokens.json")

        tokens = canon["tokens"]
        damaged_source_tokens = {
            idx: tokens[idx] for idx in canon["damaged_indices"]
        }

        # Strip raw_token before passing aligned_tokens so re-encoding cannot touch it
        sanitized_aligned = [
            {k: v for k, v in rec.items() if k != "raw_token"} for rec in aligned
        ]
        reencoded = reencode_tokens_independent(
            sanitized_aligned, damaged_source_tokens, key_table
        )
        assert reencoded == tokens, (
            f"{sol_dir.name}: Check C reverse re-encode failed to reproduce canonical tokens 100% identically"
        )


def test_verification_summary_and_independent_200_shuffle_control() -> None:
    summary_path = WORK_ROOT / "verify" / "verification_summary.json"
    assert summary_path.is_file(), f"Missing verification summary: {summary_path}"
    summary = load_json(summary_path)

    for sol_dir in get_solution_dirs():
        slug = sol_dir.name
        entry = _find_summary_entry(summary, slug)
        assert entry is not None, f"verification_summary.json missing entry for {slug!r}"

        for check_name in ("check_a", "check_b", "check_c"):
            val = _extract_bool_check(entry, check_name)
            assert val is True, f"{slug}: {check_name} not marked passed in verification_summary.json"

        stats = _extract_perm_stats(entry)
        assert stats.get("num_shuffles", 0) >= 200, f"{slug}: reported num_shuffles < 200"
        assert stats.get("sigma_0", 0) > 0, f"{slug}: reported sigma_0 <= 0"
        assert stats.get("z_score", 0) >= 5.0, f"{slug}: reported z_score < 5.0"
        assert stats.get("p_value", 1.0) < 0.01, f"{slug}: reported p_value >= 0.01"

        # Independent black-box 200-shuffle permutation control using external corpora
        canon = load_json(sol_dir / "canonical_tokens.json")
        key_table = load_json(sol_dir / "key_table.json")
        meta = load_json(sol_dir / "metadata.json")
        language = key_table.get("language") or meta["language"]

        indep_stats = run_independent_permutation_control(
            tokens=canon["tokens"],
            damaged_indices=canon["damaged_indices"],
            key_table=key_table,
            language=language,
            num_shuffles=200,
            seed=20261214,
        )
        assert indep_stats["sigma_0"] > 0.0, f"{slug}: independent sigma_0 <= 0"
        assert indep_stats["z_score"] >= 5.0, (
            f"{slug}: independent 200-shuffle z_score={indep_stats['z_score']:.2f} < 5.0"
        )
        assert indep_stats["p_value"] < 0.01, (
            f"{slug}: independent 200-shuffle p_value={indep_stats['p_value']:.4f} >= 0.01"
        )