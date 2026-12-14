#!/usr/bin/env python3
r"""Independent Phase 2 Verification Suite for M5 & Gate 2.

Validates:
1. Phase A (`verify_all.py`) and Phase B (`verify_all.py --verify-briefing`) exit 0
   with `overall_passed == true` in `verification_summary.json` and `briefing_verification.json`.
2. All Phase 2 JSON schemas per SPEC.md §2.5:
   - `phase2_sibling_search.json` (queries, manchester_1783_triggered, live HTTP citations)
   - `targets/baner_1640/phase2_baner_audit.json` + `key_table.json` (`"9?"` & 14 3-digit codes UNRESOLVED, >=200 shuffles, z >= 3.0, p < 0.01)
   - `targets/sp53_16_78_79/phase2_sp53_deep.json`, `targets/van_gelder_1809/phase2_van_gelder_deep.json`,
     `targets/birago_1571/phase2_birago_deep.json` (diagnostics + non-empty null_controls with >=200 shuffles)
   - `phase2_gate1_audit.json` (`overall_verdict == "PASS"`, `blocking_issues == []`)
   - Conditional / `--require-gate2` check for `phase2_rubric_audit.json` (`overall_verdict == "PASS"`)
3. `phase2_deep_dive_report.md` completeness, key metric consistency with JSONs, and on-disk
   existence of every referenced file path under `scratch\overnight_ciphers\` or the brain root.
4. Workspace hygiene boundaries:
   - `C:\Users\kabel\projects\test` `git status --porcelain` SHA-256 unchanged and `forbidden_artifact_hits == []`
   - `targets\*` strictly equals the 5 expected target directories (and no `phase2_*` in `manchester_1783` if untriggered)
   - No stray Phase 2 files in brain root outside `scratch\overnight_ciphers\` (or `scratch\` root).

Writes `verification_phase2_summary.json` and exits 0 iff `overall_passed == true`.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple


BASE_DIR = Path(__file__).resolve().parent
TARGETS_DIR = BASE_DIR / "targets"
BRAIN_DIR = BASE_DIR.parent.parent
SCRATCH_DIR = BASE_DIR.parent

REPORT_PATH = BRAIN_DIR / "phase2_deep_dive_report.md"
BRIEFING_PATH = BRAIN_DIR / "overnight_cryptanalysis_briefing.md"
VERIFICATION_SUMMARY_PATH = BASE_DIR / "verification_summary.json"
BRIEFING_VERIFICATION_PATH = BASE_DIR / "briefing_verification.json"
SIBLING_SEARCH_PATH = BASE_DIR / "phase2_sibling_search.json"
GATE1_AUDIT_PATH = BASE_DIR / "phase2_gate1_audit.json"
GATE2_AUDIT_PATH = BASE_DIR / "phase2_rubric_audit.json"
OUTPUT_SUMMARY_PATH = BASE_DIR / "verification_phase2_summary.json"

TEST_REPO_DIR = Path(r"C:\Users\kabel\projects\test")
BASELINE_GIT_STATUS_SHA256 = "d475ec1b2585feb563c46747e82a21b17edcdd0b0af65178f58cfc7083dfc115"

EXPECTED_TARGETS = [
    "baner_1640",
    "birago_1571",
    "manchester_1783",
    "sp53_16_78_79",
    "van_gelder_1809",
]

BANER_THREE_DIGIT_CODES = {
    "361", "442", "464", "508", "513", "568", "766",
    "767", "770", "772", "773", "775", "778", "783",
}

FORBIDDEN_TEST_REPO_NAMES = [
    "overnight_ciphers",
    "overnight_cryptanalysis",
    "baner_1640",
    "birago_1571",
    "sp53_16_78_79",
    "manchester_1783",
    "van_gelder_1809",
    "verify_all.py",
    "verify_phase2.py",
    "verification_summary.json",
    "verification_phase2_summary.json",
    "briefing_verification.json",
    "phase2_deep_dive_report",
    "phase2_sibling_search",
    "phase2_gate1_audit",
    "phase2_rubric_audit",
]

BRAIN_ROOT_PHASE2_ALLOWLIST = {
    "overnight_cryptanalysis_briefing.md",
    "phase2_deep_dive_report.md",
    "overnight_cryptanalysis_briefing.md.metadata.json",
    "phase2_deep_dive_report.md.metadata.json",
}

STRAY_PHASE2_TOKENS = (
    "phase2",
    "verify_phase2",
    "verification_phase2",
    "sibling_search",
    "gate1_audit",
    "rubric_audit",
    "baner_1640",
    "sp53_16",
    "van_gelder",
    "birago_1571",
    "manchester_1783",
    "overnight_ciphers",
)


def is_finite_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(float(val))


def is_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def run_verify_all_suite() -> Dict[str, Any]:
    errors: List[str] = []

    res_a = subprocess.run(
        [sys.executable, str(BASE_DIR / "verify_all.py")],
        cwd=str(BASE_DIR),
        capture_output=True,
        text=True,
    )
    if res_a.returncode != 0:
        errors.append(f"verify_all.py (Phase A) exited {res_a.returncode}: {res_a.stderr.strip()}")

    vs_data: Dict[str, Any] = {}
    if not VERIFICATION_SUMMARY_PATH.is_file():
        errors.append(f"Missing {VERIFICATION_SUMMARY_PATH}")
    else:
        vs_data = json.loads(VERIFICATION_SUMMARY_PATH.read_text(encoding="utf-8"))
        if vs_data.get("overall_passed") is not True:
            errors.append(f"verification_summary.json overall_passed != true ({vs_data.get('overall_passed')})")

    res_b = subprocess.run(
        [sys.executable, str(BASE_DIR / "verify_all.py"), "--verify-briefing"],
        cwd=str(BASE_DIR),
        capture_output=True,
        text=True,
    )
    if res_b.returncode != 0:
        errors.append(f"verify_all.py --verify-briefing (Phase B) exited {res_b.returncode}: {res_b.stderr.strip()}")

    bv_data: Dict[str, Any] = {}
    if not BRIEFING_VERIFICATION_PATH.is_file():
        errors.append(f"Missing {BRIEFING_VERIFICATION_PATH}")
    else:
        bv_data = json.loads(BRIEFING_VERIFICATION_PATH.read_text(encoding="utf-8"))
        if bv_data.get("overall_passed") is not True:
            errors.append(f"briefing_verification.json overall_passed != true ({bv_data.get('overall_passed')})")
        if bv_data.get("verification_summary_sha256_unchanged") is not True:
            errors.append("briefing_verification.json reported verification_summary.json changed during Phase B")

    return {
        "passed": len(errors) == 0,
        "phase_a_exit_code": res_a.returncode,
        "phase_a_overall_passed": vs_data.get("overall_passed"),
        "phase_b_exit_code": res_b.returncode,
        "phase_b_overall_passed": bv_data.get("overall_passed"),
        "verification_summary_sha256": sha256_file(VERIFICATION_SUMMARY_PATH) if VERIFICATION_SUMMARY_PATH.is_file() else None,
        "briefing_verification_sha256": sha256_file(BRIEFING_VERIFICATION_PATH) if BRIEFING_VERIFICATION_PATH.is_file() else None,
        "errors": errors,
        "_vs_data": vs_data,
        "_bv_data": bv_data,
    }


def validate_sibling_search() -> Tuple[Dict[str, Any], bool]:
    errors: List[str] = []
    if not SIBLING_SEARCH_PATH.is_file():
        return {"passed": False, "errors": [f"Missing {SIBLING_SEARCH_PATH}"]}, False

    data = json.loads(SIBLING_SEARCH_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {"passed": False, "errors": ["phase2_sibling_search.json must be a JSON object"]}, False

    required = ["searched_at_utc", "queries", "manchester_1783_triggered", "manchester_1783_rationale", "citations"]
    for k in required:
        if k not in data:
            errors.append(f"phase2_sibling_search.json missing key '{k}'")

    if not isinstance(data.get("searched_at_utc"), str) or not data["searched_at_utc"].strip():
        errors.append("phase2_sibling_search.json searched_at_utc must be non-empty string")
    if not isinstance(data.get("queries"), list) or len(data["queries"]) == 0:
        errors.append("phase2_sibling_search.json queries must be non-empty list")

    triggered = data.get("manchester_1783_triggered")
    if not isinstance(triggered, bool):
        errors.append(f"phase2_sibling_search.json manchester_1783_triggered must be bool, got {type(triggered).__name__}")
        triggered = False

    if not isinstance(data.get("manchester_1783_rationale"), str) or not data["manchester_1783_rationale"].strip():
        errors.append("phase2_sibling_search.json manchester_1783_rationale must be non-empty string")

    citations = data.get("citations")
    cit_req = ("target", "shelfmark_or_id", "url", "http_status", "verified_at_utc", "method", "summary")
    if not isinstance(citations, list) or len(citations) == 0:
        errors.append("phase2_sibling_search.json citations must be a non-empty list")
    else:
        for idx, c in enumerate(citations):
            if not isinstance(c, dict):
                errors.append(f"citations[{idx}] must be an object")
                continue
            for fld in cit_req:
                if fld not in c:
                    errors.append(f"citations[{idx}] missing field '{fld}'")
            for sfld in ("target", "shelfmark_or_id", "url", "verified_at_utc", "method", "summary"):
                if sfld in c and (not isinstance(c[sfld], str) or not c[sfld].strip()):
                    errors.append(f"citations[{idx}].{sfld} must be a non-empty string")
            url = c.get("url", "")
            if isinstance(url, str) and not (url.startswith("http://") or url.startswith("https://")):
                errors.append(f"citations[{idx}].url invalid scheme: '{url}'")
            status = c.get("http_status")
            if not is_int(status) or not (100 <= status <= 599):
                errors.append(f"citations[{idx}].http_status must be valid integer HTTP status, got {status!r}")

    return {
        "passed": len(errors) == 0,
        "queries_count": len(data.get("queries", [])) if isinstance(data.get("queries"), list) else 0,
        "citations_count": len(citations) if isinstance(citations, list) else 0,
        "manchester_1783_triggered": triggered,
        "errors": errors,
    }, triggered


def validate_perm_control_dict(pc: Any, label: str, require_thresholds: bool = True) -> List[str]:
    errs: List[str] = []
    if not isinstance(pc, dict):
        return [f"{label}: permutation_control must be an object"]
    n_shuf = pc.get("num_shuffles")
    if not is_int(n_shuf) or n_shuf < 200:
        errs.append(f"{label}: num_shuffles ({n_shuf}) must be integer >= 200")
    for k in ("observed_score", "null_mean", "null_std", "z_score", "p_value"):
        if not is_finite_number(pc.get(k)):
            errs.append(f"{label}: '{k}' must be a finite number, got {pc.get(k)!r}")
    if require_thresholds:
        if is_finite_number(pc.get("z_score")) and float(pc["z_score"]) < 3.0:
            errs.append(f"{label}: z_score ({pc['z_score']}) < 3.0")
        pv = pc.get("p_value")
        if is_finite_number(pv) and (float(pv) < 0.0 or float(pv) >= 0.01):
            errs.append(f"{label}: p_value ({pv}) must be in [0, 0.01)")
    return errs


def validate_baner_phase2() -> Dict[str, Any]:
    errors: List[str] = []
    t_dir = TARGETS_DIR / "baner_1640"
    audit_path = t_dir / "phase2_baner_audit.json"
    kt_path = t_dir / "key_table.json"
    ar_path = t_dir / "analysis_result.json"
    at_path = t_dir / "aligned_tokens.json"

    for fp in (audit_path, kt_path, ar_path, at_path):
        if not fp.is_file():
            errors.append(f"baner_1640: missing {fp.name}")
    if errors:
        return {"passed": False, "errors": errors}

    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    kt = json.loads(kt_path.read_text(encoding="utf-8"))
    ar = json.loads(ar_path.read_text(encoding="utf-8"))
    at = json.loads(at_path.read_text(encoding="utf-8"))

    req_keys = [
        "target_id",
        "baseline_score",
        "candidate_score",
        "crib_audit",
        "three_digit_analysis",
        "verified_changes",
        "open_hypotheses",
        "permutation_control",
    ]
    for k in req_keys:
        if k not in audit:
            errors.append(f"phase2_baner_audit.json missing required key '{k}'")

    if audit.get("target_id") != "baner_1640":
        errors.append(f"phase2_baner_audit.json target_id '{audit.get('target_id')}' != 'baner_1640'")

    pc = audit.get("permutation_control")
    errors.extend(validate_perm_control_dict(pc, "baner_1640.permutation_control", require_thresholds=True))
    if isinstance(pc, dict) and isinstance(pc.get("full_74_2d_control"), dict):
        errors.extend(
            validate_perm_control_dict(pc["full_74_2d_control"], "baner_1640.full_74_2d_control", require_thresholds=True)
        )

    ar_pc = ar.get("permutation_control", {})
    if isinstance(pc, dict) and isinstance(ar_pc, dict):
        for k in ("num_shuffles", "observed_score", "null_mean", "null_std", "z_score"):
            if is_finite_number(pc.get(k)) and is_finite_number(ar_pc.get(k)):
                if abs(float(pc[k]) - float(ar_pc[k])) > 1e-4:
                    errors.append(
                        f"baner_1640: phase2_baner_audit permutation_control.{k} ({pc[k]}) != analysis_result ({ar_pc[k]})"
                    )

    entries = kt.get("entries", {})
    ar_status = ar.get("status")

    q_entry = entries.get("9?")
    if not isinstance(q_entry, dict):
        errors.append("baner_1640 key_table.json missing '9?'")
    else:
        if q_entry.get("status") != "UNRESOLVED":
            errors.append(f"baner_1640 key_table.json '9?' status must be 'UNRESOLVED', got '{q_entry.get('status')}'")
        if q_entry.get("plaintext") != "[?9?]":
            errors.append(f"baner_1640 key_table.json '9?' plaintext must be '[?9?]', got '{q_entry.get('plaintext')}'")

    all_14_confirmed = all(
        isinstance(entries.get(c), dict) and entries[c].get("status") == "CONFIRMED"
        for c in BANER_THREE_DIGIT_CODES
    )
    if ar_status != "CRACKED":
        for code in sorted(BANER_THREE_DIGIT_CODES):
            ce = entries.get(code)
            if not isinstance(ce, dict):
                errors.append(f"baner_1640 key_table.json missing 3-digit token '{code}'")
                continue
            if ce.get("status") != "UNRESOLVED":
                errors.append(f"baner_1640 key_table.json 3-digit '{code}' status '{ce.get('status')}' != 'UNRESOLVED'")
            if ce.get("plaintext") != f"[?{code}]":
                errors.append(f"baner_1640 key_table.json 3-digit '{code}' plaintext '{ce.get('plaintext')}' != '[?{code}]'")
    elif not all_14_confirmed:
        errors.append("baner_1640 status is CRACKED but not all 14 3-digit codes are CONFIRMED")

    confirmed = sum(1 for r in at if r.get("status") == "CONFIRMED")
    contextual = sum(1 for r in at if r.get("status") == "CONTEXTUAL")
    unresolved = sum(1 for r in at if r.get("status") == "UNRESOLVED")
    cov = (confirmed + contextual) / len(at) if at else 0.0

    return {
        "passed": len(errors) == 0,
        "status": ar_status,
        "total_tokens": len(at),
        "confirmed_tokens": confirmed,
        "contextual_tokens": contextual,
        "unresolved_tokens": unresolved,
        "coverage": round(cov, 6),
        "nine_q_status": q_entry.get("status") if isinstance(q_entry, dict) else None,
        "three_digit_all_unresolved": all(
            isinstance(entries.get(c), dict) and entries[c].get("status") == "UNRESOLVED"
            for c in BANER_THREE_DIGIT_CODES
        ),
        "permutation_control": pc,
        "errors": errors,
    }


def validate_wall_deep_json(slug: str, filename: str) -> Dict[str, Any]:
    errors: List[str] = []
    path = TARGETS_DIR / slug / filename
    if not path.is_file():
        return {"passed": False, "path": str(path), "errors": [f"Missing {path}"]}

    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {"passed": False, "path": str(path), "errors": [f"{filename} must be a JSON object"]}

    for k in ("target_id", "diagnostics", "null_controls"):
        if k not in data:
            errors.append(f"{slug}/{filename}: missing required key '{k}'")

    if data.get("target_id") != slug:
        errors.append(f"{slug}/{filename}: target_id '{data.get('target_id')}' != '{slug}'")

    diag = data.get("diagnostics")
    if not isinstance(diag, dict) or len(diag) == 0:
        errors.append(f"{slug}/{filename}: diagnostics must be a non-empty object")

    ncs = data.get("null_controls")
    min_shuf = None
    if not isinstance(ncs, list) or len(ncs) == 0:
        errors.append(f"{slug}/{filename}: null_controls must be a non-empty list")
    else:
        for idx, nc in enumerate(ncs):
            if not isinstance(nc, dict):
                errors.append(f"{slug}/{filename}: null_controls[{idx}] must be an object")
                continue
            for sf in ("test_name", "null_model"):
                if not isinstance(nc.get(sf), str) or not nc[sf].strip():
                    errors.append(f"{slug}/{filename}: null_controls[{idx}].{sf} must be a non-empty string")
            shuf = nc.get("num_shuffles")
            if not is_int(shuf) or shuf < 200:
                errors.append(f"{slug}/{filename}: null_controls[{idx}].num_shuffles ({shuf}) must be int >= 200")
            else:
                min_shuf = shuf if min_shuf is None else min(min_shuf, shuf)
            for nf in ("observed", "null_mean", "null_std", "z_score", "p_value"):
                if not is_finite_number(nc.get(nf)):
                    errors.append(f"{slug}/{filename}: null_controls[{idx}].{nf} must be finite, got {nc.get(nf)!r}")
            pv = nc.get("p_value")
            if is_finite_number(pv) and not (0.0 <= float(pv) <= 1.0):
                errors.append(f"{slug}/{filename}: null_controls[{idx}].p_value ({pv}) out of [0, 1]")

    return {
        "passed": len(errors) == 0,
        "path": str(path),
        "null_controls_count": len(ncs) if isinstance(ncs, list) else 0,
        "min_num_shuffles": min_shuf,
        "errors": errors,
    }


def validate_gate_audits(require_gate2: bool) -> Dict[str, Any]:
    errors: List[str] = []

    gate1_verdict = None
    gate1_blockers: Any = None
    if not GATE1_AUDIT_PATH.is_file():
        errors.append(f"Missing Gate 1 audit: {GATE1_AUDIT_PATH}")
    else:
        g1 = json.loads(GATE1_AUDIT_PATH.read_text(encoding="utf-8"))
        gate1_verdict = g1.get("overall_verdict")
        gate1_blockers = g1.get("blocking_issues")
        if gate1_verdict != "PASS":
            errors.append(f"phase2_gate1_audit.json overall_verdict '{gate1_verdict}' != 'PASS'")
        if gate1_blockers != []:
            errors.append(f"phase2_gate1_audit.json blocking_issues != []: {gate1_blockers}")
        if g1.get("test_repo_clean") is not True:
            errors.append("phase2_gate1_audit.json test_repo_clean != true")
        if g1.get("verify_all_exit_code") != 0:
            errors.append("phase2_gate1_audit.json verify_all_exit_code != 0")

    gate2_present = GATE2_AUDIT_PATH.is_file()
    gate2_verdict = None
    gate2_blockers: Any = None
    if gate2_present:
        g2 = json.loads(GATE2_AUDIT_PATH.read_text(encoding="utf-8"))
        gate2_verdict = g2.get("overall_verdict")
        gate2_blockers = g2.get("blocking_issues")
        if gate2_verdict != "PASS":
            errors.append(f"phase2_rubric_audit.json overall_verdict '{gate2_verdict}' != 'PASS'")
        if isinstance(gate2_blockers, list) and gate2_blockers:
            errors.append(f"phase2_rubric_audit.json blocking_issues non-empty: {gate2_blockers}")
    elif require_gate2:
        errors.append(f"--require-gate2 set, but missing {GATE2_AUDIT_PATH}")

    return {
        "passed": len(errors) == 0,
        "gate1_audit_present": GATE1_AUDIT_PATH.is_file(),
        "gate1_verdict": gate1_verdict,
        "gate2_audit_present": gate2_present,
        "gate2_verdict": gate2_verdict,
        "require_gate2": require_gate2,
        "errors": errors,
    }


def extract_referenced_paths_from_report(report_text: str) -> Tuple[List[Path], List[str]]:
    resolved_paths: List[Path] = []
    seen: Set[Path] = set()
    deferred: List[str] = []

    def add_path(fp: Path) -> None:
        norm = Path(os.path.normpath(str(fp)))
        if norm not in seen:
            seen.add(norm)
            resolved_paths.append(norm)

    for line in report_text.splitlines():
        m_dir = re.search(r"`(targets[\\/][^`\r\n]+[\\/])`\s*:\s*(.+)$", line)
        if m_dir:
            rel_dir = m_dir.group(1).replace("\\", "/")
            rest = m_dir.group(2)
            for fname in re.findall(r"`([^`\r\n]+)`", rest):
                if any(fname.endswith(ext) for ext in (".py", ".json", ".md", ".txt")):
                    add_path(BASE_DIR / rel_dir / fname)

    root_files = {
        "verify_all.py",
        "verification_summary.json",
        "briefing_verification.json",
        "phase2_gate1_audit.json",
        "phase2_sibling_search.py",
        "phase2_sibling_search.json",
        "verify_phase2.py",
        "verification_phase2_summary.json",
        "phase2_rubric_audit.json",
    }
    brain_files = {
        "phase2_deep_dive_report.md",
        "overnight_cryptanalysis_briefing.md",
    }
    downstream_optional = {"phase2_rubric_audit.json", "verification_phase2_summary.json"}

    brain_prefix = str(BRAIN_DIR).rstrip("\\/") + "\\"
    for line in report_text.splitlines():
        is_downstream_line = "downstream" in line.lower() or "scheduled post-m5" in line.lower()
        for tok in re.findall(r"`([^`\r\n]+)`", line):
            if tok.startswith("http://") or tok.startswith("https://"):
                continue
            if tok.startswith(brain_prefix) or tok.rstrip("\\/") == str(BRAIN_DIR):
                add_path(Path(tok))
                continue
            norm_tok = tok.replace("\\", "/")
            if norm_tok.startswith("targets/") or norm_tok.startswith("phase2_archive_cache/"):
                add_path(BASE_DIR / norm_tok)
                continue
            if norm_tok.rstrip("/") == "scratch/overnight_ciphers":
                add_path(BASE_DIR)
                continue
            if norm_tok.rstrip("/") == "scratch/overnight_ciphers/targets":
                add_path(TARGETS_DIR)
                continue
            if tok in brain_files:
                add_path(BRAIN_DIR / tok)
                continue
            if tok in root_files:
                if tok in downstream_optional and is_downstream_line and not (BASE_DIR / tok).exists():
                    deferred.append(tok)
                else:
                    add_path(BASE_DIR / tok)

    return resolved_paths, sorted(set(deferred))


def validate_report(
    vs_data: Dict[str, Any],
    manchester_triggered: bool,
    require_gate2: bool,
) -> Dict[str, Any]:
    errors: List[str] = []
    if not REPORT_PATH.is_file():
        return {"passed": False, "errors": [f"Missing report: {REPORT_PATH}"]}

    text = REPORT_PATH.read_text(encoding="utf-8")
    if not text.strip():
        return {"passed": False, "errors": ["phase2_deep_dive_report.md is empty"]}

    expected_chapters = {
        "baner_1640": "PARTIALLY CRACKED",
        "sp53_16_78_79": "DIAGNOSED WALL",
        "van_gelder_1809": "DIAGNOSED WALL",
        "birago_1571": "DIAGNOSED WALL",
        "manchester_1783": "DIAGNOSED WALL",
    }
    for slug, expected_status in expected_chapters.items():
        if slug not in text:
            errors.append(f"Report missing chapter/reference for '{slug}'")
        if expected_status not in text:
            errors.append(f"Report missing status '{expected_status}' for '{slug}'")

    baner_vs = vs_data.get("targets", {}).get("baner_1640", {})
    baner_rt = baner_vs.get("round_trip_verification", {})
    baner_pc = baner_vs.get("analysis_metrics", {}).get("permutation_control", {})
    cov_pct = f"{float(baner_rt.get('coverage', 0.0)) * 100:.1f}%"
    cov_frac = f"{baner_rt.get('confirmed_tokens', 0) + baner_rt.get('contextual_tokens', 0)}/{baner_rt.get('total_tokens', 0)}"
    z_str = f"{float(baner_pc.get('z_score', 0.0)):.4f}"

    required_metric_checks = [
        ("baner_1640 coverage pct", cov_pct, [cov_pct]),
        ("baner_1640 coverage frac", cov_frac, [cov_frac]),
        ("baner_1640 z_score", z_str, [z_str]),
        ("sp53_16_78_79 token_count", "1151", ["1,151", "1151"]),
        ("sp53_16_78_79 slot_count", "1181", ["1,181", "1181"]),
        ("van_gelder_1809 token_count", "1336", ["1,336", "1336"]),
        ("birago_1571 normalized token_count", "522", ["522"]),
        ("birago_1571 raw token_count", "529", ["529"]),
        ("manchester_1783 token_count", "174", ["174"]),
        (
            "manchester_1783_triggered flag",
            str(manchester_triggered).lower(),
            [f"manchester_1783_triggered = {str(manchester_triggered).lower()}", f"manchester_1783_triggered={str(manchester_triggered).lower()}"],
        ),
    ]
    for label, expected_val, needles in required_metric_checks:
        if not any(n in text for n in needles):
            errors.append(f"Report missing or mismatched metric '{label}' (expected one of {needles}, JSON={expected_val})")

    m_ch1 = re.search(r"##\s+Chapter\s+1:.*?(?=##\s+Chapter\s+2:|\Z)", text, re.DOTALL)
    if m_ch1 and baner_vs.get("analysis_metrics", {}).get("status") != "CRACKED":
        for ln in m_ch1.group(0).splitlines():
            if "status" in ln.lower() or "badge" in ln.lower():
                if re.search(r"(?<!PARTIALLY\s)\bCRACKED\b", ln):
                    errors.append(f"Report baner_1640 status line falsely says bare CRACKED: {ln.strip()}")

    referenced_paths, deferred_paths = extract_referenced_paths_from_report(text)
    missing_paths: List[str] = []
    for fp in referenced_paths:
        if not fp.exists():
            missing_paths.append(str(fp))
    if missing_paths:
        errors.append(f"Report references {len(missing_paths)} non-existent path(s): {missing_paths}")

    if require_gate2 and "phase2_rubric_audit.json" in deferred_paths and not GATE2_AUDIT_PATH.is_file():
        errors.append("Gate 2 required, so deferred phase2_rubric_audit.json must exist on disk")

    return {
        "passed": len(errors) == 0,
        "report_path": str(REPORT_PATH),
        "report_sha256": sha256_file(REPORT_PATH),
        "referenced_paths_checked": len(referenced_paths),
        "missing_paths": missing_paths,
        "deferred_downstream_paths": deferred_paths,
        "errors": errors,
    }


def check_workspace_hygiene(manchester_triggered: bool) -> Dict[str, Any]:
    errors: List[str] = []

    if not TEST_REPO_DIR.is_dir():
        errors.append(f"Missing test repo dir: {TEST_REPO_DIR}")
        git_sha = None
        git_matches = False
        forbidden_hits: List[str] = []
    else:
        res = subprocess.run(
            ["git", "-C", str(TEST_REPO_DIR), "status", "--porcelain"],
            capture_output=True,
            text=True,
            check=True,
        )
        git_sha = sha256_bytes(res.stdout.encode("utf-8"))
        git_matches = git_sha == BASELINE_GIT_STATUS_SHA256
        if not git_matches:
            errors.append(
                f"{TEST_REPO_DIR} git status --porcelain SHA-256 changed: "
                f"expected={BASELINE_GIT_STATUS_SHA256}, actual={git_sha}"
            )

        forbidden_hits = []
        for root, dirs, files in os.walk(TEST_REPO_DIR):
            if ".git" in dirs:
                dirs.remove(".git")
            for name in dirs + files:
                low = name.lower()
                if any(pat in low for pat in FORBIDDEN_TEST_REPO_NAMES):
                    forbidden_hits.append(os.path.join(root, name))
        if forbidden_hits:
            errors.append(f"Forbidden artifacts found in {TEST_REPO_DIR}: {forbidden_hits[:10]}")

    present_targets = sorted(fp.name for fp in TARGETS_DIR.iterdir() if fp.is_dir()) if TARGETS_DIR.is_dir() else []
    targets_exact = present_targets == sorted(EXPECTED_TARGETS)
    if not targets_exact:
        errors.append(f"targets/* mismatch: present={present_targets} != expected={sorted(EXPECTED_TARGETS)}")

    manch_phase2_files = []
    manch_dir = TARGETS_DIR / "manchester_1783"
    if manch_dir.is_dir():
        manch_phase2_files = sorted(fp.name for fp in manch_dir.iterdir() if fp.name.lower().startswith("phase2_"))
    if not manchester_triggered and manch_phase2_files:
        errors.append(f"manchester_1783_triggered is false, but found phase2_* files: {manch_phase2_files}")

    stray_brain_files: List[str] = []
    for entry in BRAIN_DIR.iterdir():
        name = entry.name
        low = name.lower()
        if entry.is_dir():
            if name not in {".system_generated", ".user_uploaded", "scratch"}:
                if any(tok in low for tok in STRAY_PHASE2_TOKENS):
                    stray_brain_files.append(str(entry))
            continue
        if name in BRAIN_ROOT_PHASE2_ALLOWLIST:
            continue
        if low.startswith("phase2_deep_dive_report.md.resolved") or low.startswith("overnight_cryptanalysis_briefing.md.resolved"):
            continue
        if any(tok in low for tok in STRAY_PHASE2_TOKENS) or low.endswith(".py"):
            stray_brain_files.append(str(entry))
        elif low.endswith(".json") and not low.endswith(".md.metadata.json"):
            stray_brain_files.append(str(entry))

    if SCRATCH_DIR.is_dir():
        for entry in SCRATCH_DIR.iterdir():
            if entry.name == "overnight_ciphers":
                continue
            low = entry.name.lower()
            if any(tok in low for tok in ("phase2", "verify_phase2", "verification_phase2", "gate1_audit", "rubric_audit")):
                stray_brain_files.append(str(entry))

    if stray_brain_files:
        errors.append(f"Stray Phase 2 files outside scratch\\overnight_ciphers\\: {stray_brain_files}")

    return {
        "passed": len(errors) == 0,
        "test_repo_clean": {
            "clean": git_matches and len(forbidden_hits) == 0,
            "repo_path": str(TEST_REPO_DIR),
            "git_status_sha256": git_sha,
            "baseline_git_status_sha256": BASELINE_GIT_STATUS_SHA256,
            "git_matches_baseline": git_matches,
            "forbidden_artifact_hits": forbidden_hits,
        },
        "targets_dirs": present_targets,
        "targets_exact_match": targets_exact,
        "manchester_phase2_files": manch_phase2_files,
        "stray_brain_root_files": stray_brain_files,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Independent Phase 2 Verification Suite (M5 & Gate 2).")
    parser.add_argument(
        "--require-gate2",
        action="store_true",
        help="Require phase2_rubric_audit.json (Gate 2) to exist on disk with overall_verdict == 'PASS'.",
    )
    args = parser.parse_args()

    all_errors: List[str] = []

    verify_all_res = run_verify_all_suite()
    vs_data = verify_all_res.pop("_vs_data")
    verify_all_res.pop("_bv_data")
    all_errors.extend(verify_all_res["errors"])

    sibling_res, manchester_triggered = validate_sibling_search()
    all_errors.extend(sibling_res["errors"])

    baner_res = validate_baner_phase2()
    all_errors.extend(baner_res["errors"])

    wall_targets: Dict[str, Any] = {
        "sp53_16_78_79": validate_wall_deep_json("sp53_16_78_79", "phase2_sp53_deep.json"),
        "van_gelder_1809": validate_wall_deep_json("van_gelder_1809", "phase2_van_gelder_deep.json"),
        "birago_1571": validate_wall_deep_json("birago_1571", "phase2_birago_deep.json"),
    }
    if manchester_triggered:
        wall_targets["manchester_1783"] = validate_wall_deep_json("manchester_1783", "phase2_manchester_deep.json")
    for wres in wall_targets.values():
        all_errors.extend(wres["errors"])

    gate_res = validate_gate_audits(require_gate2=args.require_gate2)
    all_errors.extend(gate_res["errors"])

    report_res = validate_report(vs_data, manchester_triggered=manchester_triggered, require_gate2=args.require_gate2)
    all_errors.extend(report_res["errors"])

    hygiene_res = check_workspace_hygiene(manchester_triggered=manchester_triggered)
    all_errors.extend(hygiene_res["errors"])

    summary = {
        "phase": "Phase 2 Verification (M5 / Gate 2)",
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "overall_passed": len(all_errors) == 0,
        "require_gate2": args.require_gate2,
        "verify_all_suite": verify_all_res,
        "phase2_sibling_search": sibling_res,
        "baner_1640_phase2": baner_res,
        "wall_targets_phase2": wall_targets,
        "gate_audits": gate_res,
        "report_verification": report_res,
        "workspace_hygiene": hygiene_res,
        "errors": all_errors,
    }
    OUTPUT_SUMMARY_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"[{'PASS' if verify_all_res['passed'] else 'FAIL'}] verify_all.py Phase A & Phase B")
    print(f"[{'PASS' if sibling_res['passed'] else 'FAIL'}] phase2_sibling_search.json (manchester_1783_triggered={manchester_triggered})")
    print(f"[{'PASS' if baner_res['passed'] else 'FAIL'}] baner_1640 Phase 2 audit & key_table invariants")
    for slug, wres in wall_targets.items():
        print(f"[{'PASS' if wres['passed'] else 'FAIL'}] {slug} Phase 2 deep diagnostics & null controls ({wres.get('null_controls_count', 0)} tests)")
    print(f"[{'PASS' if gate_res['passed'] else 'FAIL'}] Gate audits (gate1={gate_res['gate1_verdict']}, gate2_present={gate_res['gate2_audit_present']}, gate2={gate_res['gate2_verdict']})")
    print(f"[{'PASS' if report_res['passed'] else 'FAIL'}] phase2_deep_dive_report.md ({report_res.get('referenced_paths_checked', 0)} paths verified)")
    print(f"[{'PASS' if hygiene_res['passed'] else 'FAIL'}] Workspace hygiene & test_repo_clean ({TEST_REPO_DIR})")
    if all_errors:
        print("ERRORS:")
        for err in all_errors:
            print(f"  - {err}")
    print(f"Phase 2 summary written to: {OUTPUT_SUMMARY_PATH}")
    return 0 if summary["overall_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
