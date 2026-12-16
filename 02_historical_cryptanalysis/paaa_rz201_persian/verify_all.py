#!/usr/bin/env python3
"""Independent Verification Suite (M6) for the Overnight Historical Cryptanalysis Investigation.

Two-phase execution (SPEC.md §5):
  Phase A (default):
    python verify_all.py
      - Verifies all 5 targets exist and none match any R1 exclusion.
      - Independently parses raw ciphertexts (§2) and verifies token_count, unique_tokens,
        hapax_count, ioc, and entropy_h1_bits against analysis_result.json (tol 1e-4).
      - Validates analysis_result.json schema (§3.1) and acceptance thresholds
        (num_shuffles >= 200, z_score >= 3.0, p_value < 0.01, coverage >= 0.40 for
        CRACKED / PARTIALLY CRACKED; plus baner_1640 14-code status guard & "9?" check).
      - Executes all 3 bidirectional round-trip verification checks (§3.2) for every
        CRACKED or PARTIALLY CRACKED target.
      - Verifies <local_scratch_dir> cleanliness.
      - Writes verification_summary.json and exits 0 iff all checks pass.

  Phase B (--verify-briefing):
    python verify_all.py --verify-briefing
      - Verifies overnight_cryptanalysis_briefing.md exists and satisfies SPEC.md §4:
        all 5 targets, exact status badges matching analysis_result.json, archival
        provenance (including DECRYPT 1469/1470 [transc] / no-[dec] / no-[key]),
        quantitative metrics matching verification_summary.json, recovered key tables /
        wall analyses, translations where recovered, and exact verification proof citations.
      - Re-verifies <local_scratch_dir> cleanliness.
      - Writes briefing_verification.json WITHOUT modifying verification_summary.json.
"""

from __future__ import annotations

import argparse
import collections
import datetime
import hashlib
import html
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple


BASE_DIR = Path(__file__).resolve().parent
TARGETS_DIR = BASE_DIR / "targets"
BRIEFING_PATH = BASE_DIR.parent.parent / "overnight_cryptanalysis_briefing.md"
VERIFICATION_SUMMARY_PATH = BASE_DIR / "verification_summary.json"
BRIEFING_VERIFICATION_PATH = BASE_DIR / "briefing_verification.json"
TEST_REPO_DIR = Path(__file__).resolve().parent.parent / "data"

# Baseline git status --porcelain SHA-256 of <local_scratch_dir> captured before M1-M7
BASELINE_GIT_STATUS_SHA256 = "d475ec1b2585feb563c46747e82a21b17edcdd0b0af65178f58cfc7083dfc115"

EXPECTED_TARGETS = [
    "baner_1640",
    "birago_1571",
    "sp53_16_78_79",
    "manchester_1783",
    "van_gelder_1809",
]

VALID_STATUSES = {"CRACKED", "PARTIALLY CRACKED", "DIAGNOSED WALL"}
VALID_ENTRY_TYPES = {
    "letter",
    "syllable",
    "nomenclator",
    "null",
    "punctuation",
    "gap",
    "unresolved",
}
VALID_TOKEN_STATUSES = {"CONFIRMED", "CONTEXTUAL", "UNRESOLVED"}

BANER_THREE_DIGIT_CODES = {
    "508", "513", "568", "442", "361", "778", "773",
    "464", "772", "766", "775", "767", "770", "783",
}

R1_EXCLUDED_NAMES = [
    "r5005",
    "r9586",
    "r9588",
    "sforza 1597",
    "casimir 1618",
    "lope hurtado 1524",
    "lope hurtado",
    "wilkinson",
    "agent 13",
    "caulaincourt 1814 n131",
    "caulaincourt",
    "reede 1796",
    "fleury 1585",
    "willem lodewijk",
    "rålamb 1657",
    "ralamb 1657",
    "hildegard",
    "liber linteus",
    "wandersleben",
    "oxenstierna_1637",
    "asv_i1025_sds_france_3-1",
]
R1_EXCLUDED_DECRYPT_IDS = {"6", "4332", "4486", "4487", "4488", "4489", "R5005", "R9586", "R9588"}

FORBIDDEN_TEST_REPO_NAMES = [
    "overnight_ciphers",
    "overnight_cryptanalysis",
    "baner_1640",
    "birago_1571",
    "sp53_16_78_79",
    "manchester_1783",
    "van_gelder_1809",
    "verify_all.py",
    "verification_summary.json",
    "briefing_verification.json",
]

TOL = 1e-4


def is_finite_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(float(val))


def is_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def compute_token_stats(tokens: List[str]) -> Dict[str, Any]:
    n = len(tokens)
    counts = collections.Counter(tokens)
    v = len(counts)
    ioc = sum(c * (c - 1) for c in counts.values()) / (n * (n - 1)) if n > 1 else 0.0
    h1 = -sum((c / n) * math.log2(c / n) for c in counts.values()) if n > 0 else 0.0
    f1 = sum(1 for c in counts.values() if c == 1)
    f2 = sum(1 for c in counts.values() if c == 2)
    chao1 = v + (f1 * f1) / (2.0 * f2) if f2 > 0 else None
    return {
        "token_count": n,
        "unique_tokens": v,
        "hapax_count": f1,
        "f2_count": f2,
        "hapax_fraction_vocab": (f1 / v) if v > 0 else 0.0,
        "hapax_fraction_tokens": (f1 / n) if n > 0 else 0.0,
        "ioc": ioc,
        "entropy_h1_bits": h1,
        "chao1": chao1,
    }


# ---------------------------------------------------------------------------
# Independent Canonical Target Parsers (SPEC.md §2)
# ---------------------------------------------------------------------------

def parse_baner_1640(target_dir: Path) -> Dict[str, Any]:
    tok_path = target_dir / "ciphertext_tokens.txt"
    letter_path = target_dir / "raw_letter.txt"
    if not tok_path.is_file() or not letter_path.is_file():
        raise FileNotFoundError("Missing ciphertext_tokens.txt or raw_letter.txt for baner_1640")

    raw_tok_text = tok_path.read_text(encoding="utf-8")
    blocks = [line.strip().split() for line in raw_tok_text.splitlines() if line.strip()]
    expected_block_lengths = [5, 26, 29, 40, 116, 31, 41]
    actual_lengths = [len(b) for b in blocks]
    if actual_lengths != expected_block_lengths:
        raise ValueError(f"baner_1640 block lengths {actual_lengths} != expected {expected_block_lengths}")

    tokens = [tok for blk in blocks for tok in blk]
    if "9?" not in tokens:
        raise ValueError("baner_1640 canonical stream missing literal '9?' token")

    raw_letter_tokens = letter_path.read_text(encoding="utf-8").split()
    search_idx = 0
    matched_spans: List[Tuple[int, int]] = []
    for b_idx, blk in enumerate(blocks):
        found = False
        b_len = len(blk)
        while search_idx <= len(raw_letter_tokens) - b_len:
            if raw_letter_tokens[search_idx : search_idx + b_len] == blk:
                matched_spans.append((search_idx, search_idx + b_len))
                search_idx += b_len
                found = True
                break
            search_idx += 1
        if not found:
            raise ValueError(f"baner_1640 block {b_idx + 1} not found verbatim in raw_letter.txt")

    canonical_text = "\n".join(" ".join(blk) for blk in blocks)
    candidate_hashes = {
        "space_joined_tokens": sha256_bytes(" ".join(tokens).encode("utf-8")),
        "canonical_lines_lf": sha256_bytes(canonical_text.encode("utf-8")),
        "canonical_lines_lf_trailing_nl": sha256_bytes((canonical_text + "\n").encode("utf-8")),
        "raw_file_exact": sha256_bytes(tok_path.read_bytes()),
        "raw_file_lf": sha256_bytes(raw_tok_text.replace("\r\n", "\n").encode("utf-8")),
        "raw_file_lf_stripped": sha256_bytes(raw_tok_text.replace("\r\n", "\n").strip().encode("utf-8")),
    }
    return {
        "tokens": tokens,
        "blocks": blocks,
        "matched_spans": matched_spans,
        "canonical_stream_text": canonical_text,
        "candidate_sha256": candidate_hashes,
        "stats": compute_token_stats(tokens),
        "extra_checks": {"seven_block_span_match": True, "matched_spans": matched_spans},
    }


def parse_birago_1571(target_dir: Path) -> Dict[str, Any]:
    raw_path = target_dir / "raw_ciphertext.txt"
    if not raw_path.is_file():
        raise FileNotFoundError("Missing raw_ciphertext.txt for birago_1571")

    raw_text = raw_path.read_text(encoding="utf-8")
    raw_chars = list(re.sub(r"\s+", "", raw_text))
    norm_stream = re.sub(r"\s+", "", raw_text).replace("&didide;", "\u00f7")
    norm_tokens = list(norm_stream)

    raw_stats = compute_token_stats(raw_chars)
    norm_stats = compute_token_stats(norm_tokens)

    candidate_hashes = {
        "normalized_compact": sha256_bytes(norm_stream.encode("utf-8")),
        "space_joined_symbols": sha256_bytes(" ".join(norm_tokens).encode("utf-8")),
        "normalized_lines_lf": sha256_bytes(raw_text.replace("&didide;", "\u00f7").replace("\r\n", "\n").encode("utf-8")),
        "normalized_lines_lf_stripped": sha256_bytes(raw_text.replace("&didide;", "\u00f7").replace("\r\n", "\n").strip().encode("utf-8")),
    }
    return {
        "tokens": norm_tokens,
        "raw_stats": raw_stats,
        "canonical_stream_text": norm_stream,
        "candidate_sha256": candidate_hashes,
        "stats": norm_stats,
        "extra_checks": {
            "raw_char_count": raw_stats["token_count"],
            "raw_unique_chars": raw_stats["unique_tokens"],
            "normalized_symbol_count": norm_stats["token_count"],
            "normalized_unique_symbols": norm_stats["unique_tokens"],
        },
    }


def parse_sp53_single(path: Path) -> Tuple[List[str], List[str]]:
    non_empty: List[str] = []
    slots: List[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.endswith(";"):
            line = line[:-1]
        for part in line.split(";"):
            tok = part.strip()
            if tok == "":
                slots.append("[GAP]")
            else:
                slots.append(tok)
                non_empty.append(tok)
    return non_empty, slots


def parse_sp53_16_78_79(target_dir: Path) -> Dict[str, Any]:
    p78 = target_dir / "SP53_16_78.txt"
    p79 = target_dir / "SP53_16_79.txt"
    if not p78.is_file() or not p79.is_file():
        raise FileNotFoundError("Missing SP53_16_78.txt or SP53_16_79.txt")

    n78, s78 = parse_sp53_single(p78)
    n79, s79 = parse_sp53_single(p79)
    comb_non_empty = n78 + n79
    comb_slots = s78 + s79
    gap_count = sum(1 for x in comb_slots if x == "[GAP]")

    canon_non_empty_text = " ".join(comb_non_empty)
    canon_slots_text = " ".join(comb_slots)
    candidate_hashes = {
        "space_joined_non_empty": sha256_bytes(canon_non_empty_text.encode("utf-8")),
        "semicolon_joined_non_empty": sha256_bytes(";".join(comb_non_empty).encode("utf-8")),
        "space_joined_with_gaps": sha256_bytes(canon_slots_text.encode("utf-8")),
        "semicolon_joined_with_gaps": sha256_bytes(";".join(comb_slots).encode("utf-8")),
    }
    return {
        "tokens": comb_non_empty,
        "slot_tokens": comb_slots,
        "canonical_stream_text": canon_non_empty_text,
        "canonical_slots_text": canon_slots_text,
        "candidate_sha256": candidate_hashes,
        "stats": compute_token_stats(comb_non_empty),
        "slot_stats": compute_token_stats(comb_slots),
        "extra_checks": {
            "no78_non_empty": len(n78),
            "no78_slots": len(s78),
            "no79_non_empty": len(n79),
            "no79_slots": len(s79),
            "combined_non_empty": len(comb_non_empty),
            "combined_slots": len(comb_slots),
            "gap_count": gap_count,
        },
    }


def parse_manchester_1783(target_dir: Path) -> Dict[str, Any]:
    tok_path = target_dir / "ciphertext_tokens.txt"
    letter_path = target_dir / "raw_letter.txt"
    if not tok_path.is_file() or not letter_path.is_file():
        raise FileNotFoundError("Missing ciphertext_tokens.txt or raw_letter.txt for manchester_1783")

    raw_tok_text = tok_path.read_text(encoding="utf-8")
    tokens = raw_tok_text.split()

    letter_lines = letter_path.read_text(encoding="utf-8").splitlines()
    cipher_chunks: List[str] = []
    in_cipher = False
    for line in letter_lines:
        if "to communicate." in line:
            in_cipher = True
            cipher_chunks.append(line.split("to communicate.", 1)[1])
            continue
        if in_cipher:
            if line.strip().startswith("The Court is now"):
                break
            cleaned_line = line.replace("S John Stepney", " ")
            cipher_chunks.append(cleaned_line)
    letter_nums = re.findall(r"\d+", " ".join(cipher_chunks))
    if letter_nums != tokens:
        raise ValueError(
            f"manchester_1783 raw_letter.txt cipher tokens ({len(letter_nums)}) != ciphertext_tokens.txt ({len(tokens)})"
        )

    canonical_text = " ".join(tokens)
    candidate_hashes = {
        "space_joined_tokens": sha256_bytes(canonical_text.encode("utf-8")),
        "raw_file_exact": sha256_bytes(tok_path.read_bytes()),
        "raw_file_lf_stripped": sha256_bytes(raw_tok_text.replace("\r\n", "\n").strip().encode("utf-8")),
    }
    return {
        "tokens": tokens,
        "canonical_stream_text": canonical_text,
        "candidate_sha256": candidate_hashes,
        "stats": compute_token_stats(tokens),
        "extra_checks": {"raw_letter_cross_check": True},
    }


def parse_van_gelder_1809(target_dir: Path) -> Dict[str, Any]:
    raw_path = target_dir / "raw_ciphertext.txt"
    if not raw_path.is_file():
        raise FileNotFoundError("Missing raw_ciphertext.txt for van_gelder_1809")

    raw_text = raw_path.read_text(encoding="utf-8")
    unescaped = html.unescape(raw_text)
    cleaned_lines: List[str] = []
    for raw_line in unescaped.splitlines():
        s = raw_line.strip()
        if not s:
            continue
        if s.startswith("[") and s.endswith("]") and ("page" in s.lower() or "piece" in s.lower()):
            continue
        s = re.sub(r"\[or\s+[^\]]+\]", "", s)
        s = re.sub(r"\[\d+:\?\]", "", s)
        cleaned_lines.append(s)

    cleaned_stream = " ".join(cleaned_lines)
    tokens = re.findall(r"\d+", cleaned_stream)
    canonical_text = " ".join(tokens)
    candidate_hashes = {
        "space_joined_tokens": sha256_bytes(canonical_text.encode("utf-8")),
        "cleaned_lines_lf": sha256_bytes("\n".join(cleaned_lines).encode("utf-8")),
    }
    return {
        "tokens": tokens,
        "canonical_stream_text": canonical_text,
        "candidate_sha256": candidate_hashes,
        "stats": compute_token_stats(tokens),
        "extra_checks": {
            "min_num": min(int(t) for t in tokens),
            "max_num": max(int(t) for t in tokens),
        },
    }


PARSERS = {
    "baner_1640": parse_baner_1640,
    "birago_1571": parse_birago_1571,
    "sp53_16_78_79": parse_sp53_16_78_79,
    "manchester_1783": parse_manchester_1783,
    "van_gelder_1809": parse_van_gelder_1809,
}


# ---------------------------------------------------------------------------
# R1 Exclusion & Metadata Checks
# ---------------------------------------------------------------------------

def check_r1_exclusions(slug: str, metadata: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    if slug.lower() in R1_EXCLUDED_NAMES or slug in R1_EXCLUDED_DECRYPT_IDS:
        errors.append(f"Target slug '{slug}' matches R1 exclusion")

    title_str = str(metadata.get("title", "")).lower()
    sources_str = " ".join(str(s) for s in metadata.get("sources", [])).lower()
    combined_meta = f"{slug.lower()} {title_str} {sources_str}"

    for excluded in R1_EXCLUDED_NAMES:
        if excluded in combined_meta:
            errors.append(f"Metadata for '{slug}' references R1 excluded item '{excluded}'")

    dv = metadata.get("decrypt_verification")
    if isinstance(dv, dict):
        for rec_id, info in dv.items():
            if str(rec_id) in R1_EXCLUDED_DECRYPT_IDS:
                errors.append(f"DECRYPT ID '{rec_id}' in '{slug}' is on R1 exclusion list")
            if isinstance(info, dict):
                if info.get("has_transc") is not True:
                    errors.append(f"DECRYPT ID '{rec_id}' in '{slug}' missing has_transc=True")
                if info.get("has_dec") is not False:
                    errors.append(f"DECRYPT ID '{rec_id}' in '{slug}' has uploaded [dec] (has_dec != False)")
                if info.get("has_key") is not False:
                    errors.append(f"DECRYPT ID '{rec_id}' in '{slug}' has uploaded [key] (has_key != False)")
    elif slug == "van_gelder_1809":
        errors.append("van_gelder_1809 metadata.json missing decrypt_verification block")

    return errors


# ---------------------------------------------------------------------------
# Schema & Threshold Checks (SPEC.md §3.1)
# ---------------------------------------------------------------------------

def validate_analysis_schema(slug: str, data: Dict[str, Any], parsed: Dict[str, Any]) -> Tuple[List[str], Dict[str, Any]]:
    errors: List[str] = []
    metrics_snapshot: Dict[str, Any] = {}

    if not isinstance(data, dict):
        return [f"{slug}: analysis_result.json must be a JSON object"], metrics_snapshot

    required_top = [
        "target_id",
        "status",
        "canonical_preprocessing",
        "token_count",
        "unique_tokens",
        "hapax_count",
        "hapax_fraction",
        "ioc",
        "random_uniform_ioc",
        "language_reference_ioc",
        "entropy_h1_bits",
        "entropy_normalized",
        "entropy_h2_bits",
        "chi2",
        "chao1",
        "unicity_analysis",
        "permutation_control",
    ]
    for key in required_top:
        if key not in data:
            errors.append(f"{slug}: missing required field '{key}' in analysis_result.json")

    if data.get("target_id") != slug:
        errors.append(f"{slug}: target_id '{data.get('target_id')}' != '{slug}'")

    status = data.get("status")
    if status not in VALID_STATUSES:
        errors.append(f"{slug}: invalid status '{status}', must be one of {sorted(VALID_STATUSES)}")

    cp = data.get("canonical_preprocessing")
    if not isinstance(cp, dict) or not isinstance(cp.get("rule"), str) or not cp["rule"].strip():
        errors.append(f"{slug}: canonical_preprocessing.rule must be a non-empty string")
    if not isinstance(cp, dict) or not isinstance(cp.get("notes"), str) or not cp["notes"].strip():
        errors.append(f"{slug}: canonical_preprocessing.notes must be a non-empty string")

    exp = parsed["stats"]
    tc = data.get("token_count")
    ut = data.get("unique_tokens")
    hc = data.get("hapax_count")
    hf = data.get("hapax_fraction")
    ioc = data.get("ioc")
    h1 = data.get("entropy_h1_bits")

    if not is_int(tc) or tc != exp["token_count"]:
        errors.append(f"{slug}: token_count {tc} != canonical recomputed {exp['token_count']}")
    if not is_int(ut) or ut != exp["unique_tokens"]:
        errors.append(f"{slug}: unique_tokens {ut} != canonical recomputed {exp['unique_tokens']}")
    if not is_int(hc) or hc != exp["hapax_count"]:
        errors.append(f"{slug}: hapax_count {hc} != canonical recomputed {exp['hapax_count']}")

    if not is_finite_number(hf) or not (0.0 <= float(hf) <= 1.0):
        errors.append(f"{slug}: hapax_fraction '{hf}' must be finite in [0, 1]")
    else:
        hf_f = float(hf)
        if abs(hf_f - exp["hapax_fraction_vocab"]) > TOL and abs(hf_f - exp["hapax_fraction_tokens"]) > TOL:
            errors.append(
                f"{slug}: hapax_fraction {hf_f:.6f} matches neither f1/V ({exp['hapax_fraction_vocab']:.6f}) "
                f"nor f1/N ({exp['hapax_fraction_tokens']:.6f}) within {TOL}"
            )

    if not is_finite_number(ioc) or abs(float(ioc) - exp["ioc"]) > TOL:
        errors.append(f"{slug}: ioc {ioc} != canonical recomputed {exp['ioc']:.6f} (tol {TOL})")
    if not is_finite_number(h1) or abs(float(h1) - exp["entropy_h1_bits"]) > TOL:
        errors.append(f"{slug}: entropy_h1_bits {h1} != canonical recomputed {exp['entropy_h1_bits']:.6f} (tol {TOL})")

    for fld in ("random_uniform_ioc", "language_reference_ioc", "entropy_normalized"):
        val = data.get(fld)
        if not is_finite_number(val) or float(val) < 0.0:
            errors.append(f"{slug}: '{fld}' must be a finite non-negative number, got {val}")
    if is_finite_number(data.get("entropy_normalized")) and float(data["entropy_normalized"]) > 1.0 + 1e-6:
        errors.append(f"{slug}: entropy_normalized ({data['entropy_normalized']}) > 1.0")

    h2 = data.get("entropy_h2_bits")
    if h2 is not None and (not is_finite_number(h2) or float(h2) < 0.0):
        errors.append(f"{slug}: entropy_h2_bits must be null or finite >= 0, got {h2}")

    chi2 = data.get("chi2")
    if not isinstance(chi2, dict):
        errors.append(f"{slug}: chi2 must be an object")
    else:
        if not is_finite_number(chi2.get("statistic")) or float(chi2["statistic"]) < 0.0:
            errors.append(f"{slug}: chi2.statistic invalid: {chi2.get('statistic')}")
        if not is_int(chi2.get("df")) or chi2["df"] <= 0:
            errors.append(f"{slug}: chi2.df invalid: {chi2.get('df')}")
        pv = chi2.get("p_value")
        if not is_finite_number(pv) or not (0.0 <= float(pv) <= 1.0):
            errors.append(f"{slug}: chi2.p_value invalid: {pv}")

    chao1 = data.get("chao1")
    if chao1 is not None:
        if not is_finite_number(chao1) or (is_int(ut) and float(chao1) < float(ut) - TOL):
            errors.append(f"{slug}: chao1 invalid: {chao1}")
        elif exp["chao1"] is not None and abs(float(chao1) - exp["chao1"]) > max(TOL, 1e-2):
            errors.append(f"{slug}: chao1 {chao1} != canonical recomputed {exp['chao1']:.4f}")

    ua = data.get("unicity_analysis")
    if not isinstance(ua, dict):
        errors.append(f"{slug}: unicity_analysis must be an object")
    else:
        for k in ("key_space_entropy_bits", "language_redundancy_bits_per_token", "unicity_distance_tokens", "ratio_observed_to_unicity"):
            if not is_finite_number(ua.get(k)) or float(ua[k]) < 0.0:
                errors.append(f"{slug}: unicity_analysis.{k} invalid: {ua.get(k)}")
        if is_finite_number(ua.get("language_redundancy_bits_per_token")) and float(ua["language_redundancy_bits_per_token"]) <= 0.0:
            errors.append(f"{slug}: unicity_analysis.language_redundancy_bits_per_token must be > 0")
        if not is_int(ua.get("observed_tokens")) or ua["observed_tokens"] <= 0:
            errors.append(f"{slug}: unicity_analysis.observed_tokens must be positive int")
        if not isinstance(ua.get("conclusion"), str) or not ua["conclusion"].strip():
            errors.append(f"{slug}: unicity_analysis.conclusion must be non-empty string")

    pc = data.get("permutation_control")
    if status in ("CRACKED", "PARTIALLY CRACKED"):
        if not isinstance(pc, dict):
            errors.append(f"{slug}: status '{status}' requires non-null permutation_control")
        else:
            for k in ("observed_score", "null_mean", "null_std", "z_score", "p_value"):
                if not is_finite_number(pc.get(k)):
                    errors.append(f"{slug}: permutation_control.{k} must be finite, got {pc.get(k)}")
            if not is_int(pc.get("num_shuffles")) or pc["num_shuffles"] < 200:
                errors.append(f"{slug}: permutation_control.num_shuffles must be >= 200, got {pc.get('num_shuffles')}")
            if is_finite_number(pc.get("z_score")) and float(pc["z_score"]) < 3.0:
                errors.append(f"{slug}: permutation_control.z_score ({pc['z_score']}) < 3.0")
            if is_finite_number(pc.get("p_value")) and float(pc["p_value"]) >= 0.01:
                errors.append(f"{slug}: permutation_control.p_value ({pc['p_value']}) >= 0.01")
    elif pc is not None:
        if not isinstance(pc, dict):
            errors.append(f"{slug}: permutation_control must be null or object")
        else:
            if not is_int(pc.get("num_shuffles")) or pc["num_shuffles"] < 1:
                errors.append(f"{slug}: permutation_control.num_shuffles invalid: {pc.get('num_shuffles')}")
            for k in ("observed_score", "null_mean", "null_std", "z_score", "p_value"):
                if not is_finite_number(pc.get(k)):
                    errors.append(f"{slug}: permutation_control.{k} must be finite, got {pc.get(k)}")

    serialized_result = json.dumps(data, ensure_ascii=False)
    if slug == "birago_1571":
        if "529" not in serialized_result or "522" not in serialized_result:
            errors.append("birago_1571: analysis_result.json must document both raw (529) and normalized (522) counts")
    elif slug == "sp53_16_78_79":
        if "1181" not in serialized_result and "1,181" not in serialized_result:
            errors.append("sp53_16_78_79: analysis_result.json must report with-[GAP] positional slot count (1181)")
        if "674" not in serialized_result:
            errors.append("sp53_16_78_79: analysis_result.json must report no. 79 positional slot count (674)")

    metrics_snapshot = {
        "status": status,
        "token_count": tc,
        "unique_tokens": ut,
        "hapax_count": hc,
        "ioc": ioc,
        "entropy_h1_bits": h1,
        "entropy_h2_bits": h2,
        "chao1": chao1,
        "permutation_control": pc,
    }
    return errors, metrics_snapshot


# ---------------------------------------------------------------------------
# Bidirectional Round-Trip Verification (SPEC.md §3.2)
# ---------------------------------------------------------------------------

def segment_stream(rule: str, text: str, entries: Dict[str, Any]) -> List[str]:
    if rule == "whitespace_split":
        return text.split()
    if rule.startswith("regex:"):
        pattern = rule[len("regex:") :]
        return re.findall(pattern, text)
    if rule == "greedy_tokens":
        compact = re.sub(r"\s+", "", text)
        keys = sorted(entries.keys(), key=len, reverse=True)
        out: List[str] = []
        pos = 0
        while pos < len(compact):
            matched = None
            for k in keys:
                if compact.startswith(k, pos):
                    matched = k
                    break
            if matched is None:
                raise ValueError(f"greedy_tokens failed at offset {pos}: '{compact[pos:pos+10]}'")
            out.append(matched)
            pos += len(matched)
        return out
    raise ValueError(f"Unsupported segmentation_rule: '{rule}'")


def verify_round_trip(slug: str, target_dir: Path, status: str, parsed: Dict[str, Any]) -> Tuple[List[str], Dict[str, Any]]:
    errors: List[str] = []
    rt_info: Dict[str, Any] = {"executed": True}

    key_path = target_dir / "key_table.json"
    aligned_path = target_dir / "aligned_tokens.json"
    plaintext_path = target_dir / "recovered_plaintext.txt"

    for p in (key_path, aligned_path, plaintext_path):
        if not p.is_file():
            errors.append(f"{slug}: missing required artifact '{p.name}' for status '{status}'")
    if errors:
        return errors, rt_info

    key_table = json.loads(key_path.read_text(encoding="utf-8"))
    aligned_tokens = json.loads(aligned_path.read_text(encoding="utf-8"))
    recovered_text = plaintext_path.read_text(encoding="utf-8")

    seg_rule = key_table.get("segmentation_rule")
    if not isinstance(seg_rule, str) or not (
        seg_rule in ("whitespace_split", "greedy_tokens") or seg_rule.startswith("regex:")
    ):
        errors.append(f"{slug}: invalid key_table.segmentation_rule '{seg_rule}'")

    stream_sha = key_table.get("normalized_stream_sha256")
    if not isinstance(stream_sha, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", stream_sha):
        errors.append(f"{slug}: invalid key_table.normalized_stream_sha256 '{stream_sha}'")

    entries = key_table.get("entries")
    if not isinstance(entries, dict) or not entries:
        errors.append(f"{slug}: key_table.entries must be a non-empty object")
        return errors, rt_info

    for tok, info in entries.items():
        if not isinstance(info, dict):
            errors.append(f"{slug}: key_table.entries['{tok}'] must be an object")
            continue
        if not isinstance(info.get("plaintext"), str):
            errors.append(f"{slug}: key_table.entries['{tok}'].plaintext must be string")
        if info.get("entry_type") not in VALID_ENTRY_TYPES:
            errors.append(f"{slug}: key_table.entries['{tok}'].entry_type '{info.get('entry_type')}' invalid")
        if info.get("status") not in VALID_TOKEN_STATUSES:
            errors.append(f"{slug}: key_table.entries['{tok}'].status '{info.get('status')}' invalid")
        if not isinstance(info.get("evidence"), str) or not info["evidence"].strip():
            errors.append(f"{slug}: key_table.entries['{tok}'].evidence must be non-empty string")

    if not isinstance(aligned_tokens, list) or not aligned_tokens:
        errors.append(f"{slug}: aligned_tokens.json must be a non-empty list")
        return errors, rt_info

    for i, rec in enumerate(aligned_tokens):
        if not isinstance(rec, dict):
            errors.append(f"{slug}: aligned_tokens[{i}] must be object")
            break
        if rec.get("index") != i:
            errors.append(f"{slug}: aligned_tokens[{i}].index ({rec.get('index')}) != {i}")
            break
        if not isinstance(rec.get("raw_token"), str) or not isinstance(rec.get("plaintext"), str):
            errors.append(f"{slug}: aligned_tokens[{i}] raw_token/plaintext must be strings")
            break
        if rec.get("status") not in VALID_TOKEN_STATUSES:
            errors.append(f"{slug}: aligned_tokens[{i}].status '{rec.get('status')}' invalid")
            break

    if errors:
        return errors, rt_info

    covered_count = sum(1 for rec in aligned_tokens if rec["status"] in ("CONFIRMED", "CONTEXTUAL"))
    confirmed_count = sum(1 for rec in aligned_tokens if rec["status"] == "CONFIRMED")
    contextual_count = sum(1 for rec in aligned_tokens if rec["status"] == "CONTEXTUAL")
    unresolved_count = sum(1 for rec in aligned_tokens if rec["status"] == "UNRESOLVED")
    coverage = covered_count / len(aligned_tokens)
    if coverage < 0.40:
        errors.append(f"{slug}: coverage {coverage:.4f} < 0.40 required for '{status}'")

    if slug == "baner_1640":
        if "9?" not in entries:
            errors.append("baner_1640: '9?' missing from key_table.entries")
        else:
            q_status = entries["9?"].get("status")
            if q_status == "CONFIRMED":
                errors.append("baner_1640: uncertain token '9?' MUST NOT be 'CONFIRMED'")
            if q_status not in ("CONTEXTUAL", "UNRESOLVED"):
                errors.append(f"baner_1640: '9?' invalid status '{q_status}'")

        all_14_confirmed = all(
            code in entries and entries[code].get("status") == "CONFIRMED"
            for code in BANER_THREE_DIGIT_CODES
        )
        if status == "CRACKED" and not all_14_confirmed:
            errors.append(
                "baner_1640: status is 'CRACKED' but not all 14 3-digit nomenclator codes are 'CONFIRMED'; "
                "must be 'PARTIALLY CRACKED'"
            )

    # Check (a): Segmentation / Stream Integrity
    canonical_tokens = parsed["tokens"]
    if slug == "sp53_16_78_79" and len(aligned_tokens) == len(parsed.get("slot_tokens", [])):
        canonical_tokens = parsed["slot_tokens"]
        stream_text = parsed["canonical_slots_text"]
    else:
        stream_text = parsed["canonical_stream_text"]

    try:
        segmented = segment_stream(seg_rule, stream_text, entries)
    except Exception as exc:
        errors.append(f"{slug}: Check (a) segmentation failed: {exc}")
        segmented = []

    raw_seq = [rec["raw_token"] for rec in aligned_tokens]
    if segmented != canonical_tokens:
        errors.append(
            f"{slug}: Check (a) segmented tokens (len={len(segmented)}) != canonical tokens (len={len(canonical_tokens)})"
        )
    if raw_seq != canonical_tokens:
        errors.append(
            f"{slug}: Check (a) aligned_tokens raw_token sequence (len={len(raw_seq)}) != canonical tokens (len={len(canonical_tokens)})"
        )

    matched_sha_kind = None
    for kind, digest in parsed["candidate_sha256"].items():
        if isinstance(stream_sha, str) and stream_sha.lower() == digest.lower():
            matched_sha_kind = kind
            break
    if matched_sha_kind is None:
        errors.append(
            f"{slug}: Check (a) normalized_stream_sha256 '{stream_sha}' does not match canonical raw stream SHA-256"
        )

    # Check (b): Forward Verification
    for i, rec in enumerate(aligned_tokens):
        rtok = rec["raw_token"]
        if rtok not in entries:
            errors.append(f"{slug}: Check (b) aligned_tokens[{i}] raw_token '{rtok}' not in key_table.entries")
            continue
        entry = entries[rtok]
        if rec["status"] != entry["status"]:
            errors.append(
                f"{slug}: Check (b) aligned_tokens[{i}] status '{rec['status']}' != key_table status '{entry['status']}'"
            )
        if rec["status"] == "UNRESOLVED":
            expected_pt = f"[?{rtok}]"
            if rec["plaintext"] != expected_pt:
                errors.append(
                    f"{slug}: Check (b) UNRESOLVED token '{rtok}' at index {i} has plaintext '{rec['plaintext']}' != '{expected_pt}'"
                )
        else:
            if rec["plaintext"] != entry["plaintext"]:
                errors.append(
                    f"{slug}: Check (b) token '{rtok}' at index {i} plaintext '{rec['plaintext']}' != key_table '{entry['plaintext']}'"
                )

    if not recovered_text.strip():
        errors.append(f"{slug}: Check (b) recovered_plaintext.txt is empty")
    else:
        if confirmed_count > 0 and "CONFIRMED" not in recovered_text:
            errors.append(f"{slug}: Check (b) recovered_plaintext.txt missing visible 'CONFIRMED' tier distinction")
        if contextual_count > 0 and "CONTEXTUAL" not in recovered_text:
            errors.append(f"{slug}: Check (b) recovered_plaintext.txt missing visible 'CONTEXTUAL' tier distinction")
        if unresolved_count > 0:
            for rec in aligned_tokens:
                if rec["status"] == "UNRESOLVED" and rec["plaintext"] not in recovered_text:
                    errors.append(
                        f"{slug}: Check (b) unresolved marker '{rec['plaintext']}' missing in recovered_plaintext.txt"
                    )
                    break

        tiered_lines = [ln.split("TIERED :", 1)[1].strip() for ln in recovered_text.splitlines() if ln.startswith("TIERED :")]
        if tiered_lines:
            expected_tiered = "".join(
                rec["plaintext"].upper()
                if rec["status"] == "CONFIRMED"
                else (rec["plaintext"].lower() if rec["status"] == "CONTEXTUAL" else rec["plaintext"])
                for rec in aligned_tokens
            )
            if "".join(tiered_lines) != expected_tiered:
                errors.append(
                    f"{slug}: Check (b) TIERED aligned text in recovered_plaintext.txt != case-tiered aligned_tokens"
                )
        pos = 0
        recovered_lower = recovered_text.lower()
        missing_seq = None
        for i, rec in enumerate(aligned_tokens):
            pt = rec["plaintext"]
            if not pt:
                continue
            if rec["status"] == "UNRESOLVED":
                found_at = recovered_text.find(pt, pos)
            else:
                found_at = recovered_lower.find(pt.lower(), pos)
            if found_at == -1:
                missing_seq = (i, rec["raw_token"], pt)
                break
            pos = found_at + len(pt)
        if missing_seq is not None:
            errors.append(
                f"{slug}: Check (b) aligned plaintext token at index {missing_seq[0]} ('{missing_seq[1]}' -> '{missing_seq[2]}') "
                f"not found sequentially in recovered_plaintext.txt"
            )

    # Check (c): Reverse Verification (Re-encoding)
    plain_to_ciphers: Dict[str, set] = collections.defaultdict(set)
    for tok, info in entries.items():
        if info["status"] == "UNRESOLVED":
            plain_to_ciphers[f"[?{tok}]"].add(tok)
        else:
            plain_to_ciphers[info["plaintext"]].add(tok)

    for i, rec in enumerate(aligned_tokens):
        rtok = rec["raw_token"]
        pt = rec["plaintext"]
        if rtok not in plain_to_ciphers.get(pt, set()):
            errors.append(
                f"{slug}: Check (c) reverse lookup failed at index {i}: '{rtok}' not in plain_to_ciphers['{pt}']"
            )
            break

    re_emitted = [rec["raw_token"] for rec in aligned_tokens]
    exact_reencode_match = re_emitted == canonical_tokens
    if not exact_reencode_match:
        errors.append(f"{slug}: Check (c) re-emitted ciphertext sequence != canonical raw ciphertext tokens")

    rt_info = {
        "executed": True,
        "segmentation_rule": seg_rule,
        "matched_sha256_kind": matched_sha_kind,
        "normalized_stream_sha256": stream_sha,
        "total_tokens": len(aligned_tokens),
        "confirmed_tokens": confirmed_count,
        "contextual_tokens": contextual_count,
        "unresolved_tokens": unresolved_count,
        "coverage": round(coverage, 6),
        "check_a_segmentation_integrity": segmented == canonical_tokens and matched_sha_kind is not None,
        "check_b_forward_verification": len([e for e in errors if "Check (b)" in e]) == 0,
        "check_c_reverse_reencoding": exact_reencode_match and len([e for e in errors if "Check (c)" in e]) == 0,
    }
    return errors, rt_info


# ---------------------------------------------------------------------------
# Workspace Cleanliness Check (<local_scratch_dir>)
# ---------------------------------------------------------------------------

def check_test_repo_clean() -> Dict[str, Any]:
    errors: List[str] = []
    if not TEST_REPO_DIR.is_dir():
        return {"clean": False, "errors": [f"Missing test repo dir {TEST_REPO_DIR}"]}

    res = subprocess.run(
        ["git", "-C", str(TEST_REPO_DIR), "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=True,
    )
    current_sha = sha256_bytes(res.stdout.encode("utf-8"))
    git_matches_baseline = current_sha == BASELINE_GIT_STATUS_SHA256
    if not git_matches_baseline:
        errors.append(
            f"{TEST_REPO_DIR} git status --porcelain SHA-256 changed! "
            f"expected={BASELINE_GIT_STATUS_SHA256}, actual={current_sha}"
        )

    forbidden_hits: List[str] = []
    for root, dirs, files in os.walk(TEST_REPO_DIR):
        if ".git" in dirs:
            dirs.remove(".git")
        for name in dirs + files:
            low = name.lower()
            if any(pat in low for pat in FORBIDDEN_TEST_REPO_NAMES):
                forbidden_hits.append(os.path.join(root, name))
    if forbidden_hits:
        errors.append(f"Forbidden cryptanalysis artifacts found in {TEST_REPO_DIR}: {forbidden_hits[:5]}")

    return {
        "clean": len(errors) == 0,
        "repo_path": str(TEST_REPO_DIR),
        "git_status_sha256": current_sha,
        "baseline_git_status_sha256": BASELINE_GIT_STATUS_SHA256,
        "git_matches_baseline": git_matches_baseline,
        "forbidden_artifact_hits": forbidden_hits,
        "errors": errors,
    }


# ---------------------------------------------------------------------------
# Phase A: Pre-Briefing Verification
# ---------------------------------------------------------------------------

def run_phase_a() -> int:
    all_errors: List[str] = []
    target_reports: Dict[str, Any] = {}

    if not TARGETS_DIR.is_dir():
        print(f"ERROR: targets directory not found: {TARGETS_DIR}", file=sys.stderr)
        return 1

    present_dirs = sorted(p.name for p in TARGETS_DIR.iterdir() if p.is_dir())
    if sorted(EXPECTED_TARGETS) != present_dirs:
        all_errors.append(f"Target directories {present_dirs} != expected {sorted(EXPECTED_TARGETS)}")

    for slug in EXPECTED_TARGETS:
        t_dir = TARGETS_DIR / slug
        t_errors: List[str] = []
        t_report: Dict[str, Any] = {"target_id": slug}

        if not t_dir.is_dir():
            t_errors.append(f"Missing target directory: {t_dir}")
            target_reports[slug] = {"passed": False, "errors": t_errors}
            all_errors.extend(t_errors)
            continue

        meta_path = t_dir / "metadata.json"
        if not meta_path.is_file():
            t_errors.append(f"{slug}: missing metadata.json")
            metadata: Dict[str, Any] = {}
        else:
            metadata = json.loads(meta_path.read_text(encoding="utf-8"))
            t_errors.extend(check_r1_exclusions(slug, metadata))

        try:
            parsed = PARSERS[slug](t_dir)
            t_report["canonical_recomputation"] = parsed["stats"]
            t_report["extra_checks"] = parsed["extra_checks"]
        except Exception as exc:
            t_errors.append(f"{slug}: canonical raw parsing failed: {exc}")
            parsed = None

        ar_path = t_dir / "analysis_result.json"
        if not ar_path.is_file():
            t_errors.append(f"{slug}: missing analysis_result.json")
        elif parsed is not None:
            try:
                ar_data = json.loads(ar_path.read_text(encoding="utf-8"))
                schema_errs, metrics_snap = validate_analysis_schema(slug, ar_data, parsed)
                t_errors.extend(schema_errs)
                t_report["analysis_metrics"] = metrics_snap

                status = ar_data.get("status")
                if status in ("CRACKED", "PARTIALLY CRACKED"):
                    rt_errs, rt_info = verify_round_trip(slug, t_dir, status, parsed)
                    t_errors.extend(rt_errs)
                    t_report["round_trip_verification"] = rt_info
                else:
                    t_report["round_trip_verification"] = {"executed": False, "reason": f"status={status}"}
            except Exception as exc:
                t_errors.append(f"{slug}: failed to validate analysis_result.json: {exc}")

        t_report["passed"] = len(t_errors) == 0
        t_report["errors"] = t_errors
        target_reports[slug] = t_report
        all_errors.extend(t_errors)

    repo_check = check_test_repo_clean()
    all_errors.extend(repo_check["errors"])

    summary = {
        "phase": "Phase A - Pre-Briefing Verification",
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "overall_passed": len(all_errors) == 0,
        "targets_verified": EXPECTED_TARGETS,
        "r1_exclusions_checked": True,
        "test_repo_clean": repo_check,
        "targets": target_reports,
        "errors": all_errors,
    }
    VERIFICATION_SUMMARY_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    for slug in EXPECTED_TARGETS:
        tr = target_reports[slug]
        status_str = tr.get("analysis_metrics", {}).get("status", "UNKNOWN")
        mark = "PASS" if tr["passed"] else "FAIL"
        print(f"[{mark}] {slug} ({status_str})")
        for err in tr["errors"]:
            print(f"   - {err}")
    print(f"[{'PASS' if repo_check['clean'] else 'FAIL'}] test_repo_clean ({TEST_REPO_DIR})")
    print(f"Summary written to: {VERIFICATION_SUMMARY_PATH}")
    return 0 if summary["overall_passed"] else 1


# ---------------------------------------------------------------------------
# Phase B: Post-M7 Briefing Verification (--verify-briefing)
# ---------------------------------------------------------------------------

def extract_target_section(briefing_text: str, heading_patterns: List[str]) -> str:
    lines = briefing_text.splitlines(keepends=True)
    headings: List[Tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        m = re.match(r"^(#{1,4})\s+(.+)$", line.strip())
        if m:
            headings.append((idx, len(m.group(1)), m.group(2)))

    matched_chunks: List[str] = []
    for h_i, (line_idx, level, title) in enumerate(headings):
        if any(re.search(pat, title, re.IGNORECASE) for pat in heading_patterns):
            end_idx = len(lines)
            for next_line_idx, next_level, _ in headings[h_i + 1 :]:
                if next_level <= level:
                    end_idx = next_line_idx
                    break
            matched_chunks.append("".join(lines[line_idx:end_idx]))
    return "\n".join(matched_chunks)


def format_token_variants(n: int) -> List[str]:
    return [str(n), f"{n:,}"]


def format_ioc_variants(ioc: float) -> List[str]:
    return [f"{ioc:.3f}", f"{ioc:.4f}", f"{ioc:.5f}", f"{ioc:.6f}"]


def run_phase_b() -> int:
    errors: List[str] = []
    per_target_checks: Dict[str, Any] = {}

    if not VERIFICATION_SUMMARY_PATH.is_file():
        print(f"ERROR: Phase A verification_summary.json not found at {VERIFICATION_SUMMARY_PATH}", file=sys.stderr)
        return 1

    vs_sha_before = sha256_file(VERIFICATION_SUMMARY_PATH)
    vs = json.loads(VERIFICATION_SUMMARY_PATH.read_text(encoding="utf-8"))
    if not vs.get("overall_passed"):
        errors.append("Phase A verification_summary.json did not pass (overall_passed != True)")

    if not BRIEFING_PATH.is_file():
        errors.append(f"Missing final briefing: {BRIEFING_PATH}")
        briefing_text = ""
    else:
        briefing_text = BRIEFING_PATH.read_text(encoding="utf-8")
        if not briefing_text.strip():
            errors.append("overnight_cryptanalysis_briefing.md is empty")

    target_patterns = {
        "baner_1640": [r"ban[eé]r", r"baner_1640", r"1640"],
        "birago_1571": [r"birago", r"birago_1571", r"1571"],
        "sp53_16_78_79": [r"sp\s*53/16", r"sp53_16_78_79", r"nos?\.\s*78"],
        "manchester_1783": [r"manchester", r"manchester_1783", r"1783"],
        "van_gelder_1809": [r"van\s+gelder", r"van_gelder_1809", r"1809"],
    }

    provenance_requirements = {
        "baner_1640": [r"APUG\s*568"],
        "birago_1571": [r"BnF", r"3251"],
        "sp53_16_78_79": [r"SP\s*53/16"],
        "manchester_1783": [r"(M-1536|Clements)"],
        "van_gelder_1809": [
            r"1469",
            r"1470",
            r"\[transc\]",
            r"(no\s*\[?dec\]?|without\s*\[?dec\]?|has_dec.{0,6}false)",
            r"(no\s*\[?key\]?|without\s*\[?key\]?|has_key.{0,6}false)",
        ],
    }

    if briefing_text:
        for slug in EXPECTED_TARGETS:
            t_errs: List[str] = []
            t_vs = vs.get("targets", {}).get(slug, {})
            metrics = t_vs.get("analysis_metrics", {})
            expected_status = metrics.get("status")

            section_text = extract_target_section(briefing_text, target_patterns[slug])
            if not section_text:
                t_errs.append(f"{slug}: no dedicated chapter/section found in briefing")
                search_scope = briefing_text
            else:
                search_scope = section_text

            if expected_status:
                if expected_status not in search_scope:
                    t_errs.append(f"{slug}: expected status badge '{expected_status}' missing in section")
                if expected_status != "CRACKED":
                    badge_lines = [ln for ln in search_scope.splitlines() if "status" in ln.lower() or "badge" in ln.lower()]
                    for ln in badge_lines:
                        if re.search(r"(?<!PARTIALLY\s)\bCRACKED\b", ln):
                            t_errs.append(f"{slug}: status line falsely states 'CRACKED' instead of '{expected_status}': {ln.strip()}")

            for pat in provenance_requirements[slug]:
                if not re.search(pat, search_scope, re.IGNORECASE):
                    t_errs.append(f"{slug}: missing archival provenance pattern /{pat}/")

            tc = metrics.get("token_count")
            if is_int(tc):
                if not any(v in search_scope for v in format_token_variants(tc)):
                    t_errs.append(f"{slug}: token_count {tc} missing in briefing section")
            ioc = metrics.get("ioc")
            if is_finite_number(ioc):
                if not any(v in search_scope for v in format_ioc_variants(float(ioc))):
                    t_errs.append(f"{slug}: IoC {ioc:.6f} missing in briefing section")

            if expected_status in ("CRACKED", "PARTIALLY CRACKED"):
                if "CONFIRMED" not in search_scope:
                    t_errs.append(f"{slug}: missing 'CONFIRMED' key/plaintext distinction in briefing")
                if "translation" not in search_scope.lower():
                    t_errs.append(f"{slug}: missing English translation section in briefing")
                if expected_status == "PARTIALLY CRACKED":
                    if "[?" not in search_scope and "UNRESOLVED" not in search_scope:
                        t_errs.append(f"{slug}: PARTIALLY CRACKED section missing '[?TOKEN]' / 'UNRESOLVED' marker")
            elif expected_status == "DIAGNOSED WALL":
                if not re.search(r"(unicity|degrees\s+of\s+freedom|wall|chi|chao1|hapax)", search_scope, re.IGNORECASE):
                    t_errs.append(f"{slug}: DIAGNOSED WALL section missing quantitative wall analysis")

            per_target_checks[slug] = {"passed": len(t_errs) == 0, "errors": t_errs, "status": expected_status}
            errors.extend(t_errs)

        if "verification_summary.json" not in briefing_text or "verify_all.py" not in briefing_text:
            errors.append("Briefing missing explicit citations to verify_all.py and verification_summary.json")
        if os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data") not in briefing_text and "projects\\test" not in briefing_text:
            errors.append("Briefing missing confirmation of zero modifications inside <local_scratch_dir>")

    repo_check = check_test_repo_clean()
    errors.extend(repo_check["errors"])

    vs_sha_after = sha256_file(VERIFICATION_SUMMARY_PATH)
    if vs_sha_before != vs_sha_after:
        errors.append("verification_summary.json was modified during Phase B!")

    briefing_verif = {
        "phase": "Phase B - Post-M7 Briefing Verification",
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "overall_passed": len(errors) == 0,
        "briefing_path": str(BRIEFING_PATH),
        "briefing_sha256": sha256_file(BRIEFING_PATH) if BRIEFING_PATH.is_file() else None,
        "verification_summary_sha256_unchanged": vs_sha_before == vs_sha_after,
        "test_repo_clean": repo_check,
        "targets": per_target_checks,
        "errors": errors,
    }
    BRIEFING_VERIFICATION_PATH.write_text(json.dumps(briefing_verif, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    for slug, info in per_target_checks.items():
        mark = "PASS" if info["passed"] else "FAIL"
        print(f"[{mark}] briefing:{slug} ({info.get('status')})")
        for err in info["errors"]:
            print(f"   - {err}")
    print(f"[{'PASS' if repo_check['clean'] else 'FAIL'}] test_repo_clean ({TEST_REPO_DIR})")
    print(f"Briefing verification written to: {BRIEFING_VERIFICATION_PATH}")
    return 0 if briefing_verif["overall_passed"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Independent Verification Suite (M6) for the Overnight Historical Cryptanalysis Investigation."
    )
    parser.add_argument(
        "--verify-briefing",
        action="store_true",
        help="Run Phase B verification against overnight_cryptanalysis_briefing.md without modifying verification_summary.json.",
    )
    args = parser.parse_args()
    if args.verify_briefing:
        return run_phase_b()
    return run_phase_a()


if __name__ == "__main__":
    sys.exit(main())
