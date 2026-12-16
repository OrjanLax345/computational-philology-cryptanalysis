"""Publication-grade report acceptance tests (SPEC §6.4)."""

from __future__ import annotations

import re

from acceptance_helpers import (
    REPORT_PATH,
    extract_markdown_section,
    get_solution_dirs,
    load_json,
    norm_prose,
)


def test_report_exists_with_required_top_level_sections() -> None:
    assert REPORT_PATH.is_file(), f"Missing final report: {REPORT_PATH}"
    text = REPORT_PATH.read_text(encoding="utf-8")
    assert len(text.strip()) > 500, "unlocked_plaintexts_report.md is unexpectedly short"

    assert re.search(r"^#+\s+.*Executive Summary", text, flags=re.MULTILINE | re.IGNORECASE), (
        "Report missing Executive Summary section"
    )
    assert re.search(
        r"^#+\s+.*Mathematical Triage Summary", text, flags=re.MULTILINE | re.IGNORECASE
    ), "Report missing Mathematical Triage Summary section"
    assert os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data") in text, (
        "Executive Summary must confirm <local_scratch_dir> remained untouched"
    )


def test_report_contains_all_required_elements_per_cracked_target() -> None:
    report_text = REPORT_PATH.read_text(encoding="utf-8")
    report_norm = norm_prose(report_text)
    sol_dirs = get_solution_dirs()

    for sol_dir in sol_dirs:
        meta = load_json(sol_dir / "metadata.json")
        canon = load_json(sol_dir / "canonical_tokens.json")
        recovered_md = (sol_dir / "recovered_plaintext.txt").read_text(encoding="utf-8")

        target_id = str(meta["target_id"])
        source_id = str(meta["source_id"])
        title = str(meta["title"])
        sha256 = canon["normalized_stream_sha256"]

        assert (
            target_id in report_text
            or source_id in report_text
            or title in report_text
        ), f"Report does not mention cracked target {target_id!r} / {source_id!r} / {title!r}"

        assert sha256 in report_text, (
            f"Report missing canonical stream SHA-256 {sha256} for {target_id}"
        )

        # Provenance & genuineness citation
        assert meta["url"] in report_text or (meta.get("shelfmark") and meta["shelfmark"] in report_text), (
            f"Report missing provenance URL/shelfmark for {target_id}"
        )

        # Verification proof markers (Check A/B/C, z-score, p-value)
        assert re.search(r"Check\s*A", report_text, re.IGNORECASE) and re.search(
            r"Check\s*B", report_text, re.IGNORECASE
        ) and re.search(r"Check\s*C", report_text, re.IGNORECASE), (
            f"Report missing Check A/B/C verification proof details for {target_id}"
        )
        assert re.search(r"\bz[\s_-]*(?:score)?\b", report_text, re.IGNORECASE), (
            "Report missing permutation control z-score"
        )
        assert re.search(r"\bp[\s_-]*(?:value)?\b", report_text, re.IGNORECASE), (
            "Report missing permutation control p-value"
        )

        # Original-language prose present in report
        prose_sec = extract_markdown_section(recovered_md, "Original-Language Prose")
        prose_norm = norm_prose(prose_sec)
        assert prose_norm and prose_norm in report_norm, (
            f"Report missing complete decoded Original-Language Prose for {target_id}"
        )

        # Idiomatic English Translation present in report
        trans_sec = extract_markdown_section(recovered_md, "Idiomatic English Translation")
        trans_norm = norm_prose(trans_sec)
        assert trans_norm and trans_norm[:80] in report_norm, (
            f"Report missing Idiomatic English Translation for {target_id}"
        )

        # Structural chapter sections: Raw Ciphertext, Key Table, Historical Context
        for marker in ("Raw Ciphertext", "Key Table", "Historical Context"):
            assert re.search(marker, report_text, re.IGNORECASE), (
                f"Report missing {marker!r} section"
            )


def test_report_fallback_clause_when_fewer_than_two_cracked() -> None:
    sol_dirs = get_solution_dirs()
    if len(sol_dirs) < 2:
        report_text = REPORT_PATH.read_text(encoding="utf-8")
        assert re.search(
            r"Mathematical Triage\s*&\s*Solvability Findings",
            report_text,
            flags=re.IGNORECASE,
        ), "Report must contain Mathematical Triage & Solvability Findings fallback section when < 2 targets cracked"