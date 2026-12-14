"""Hygiene & containment acceptance tests (SPEC §2, §7)."""

from __future__ import annotations

import ast
import hashlib
import subprocess

from acceptance_helpers import (
    BASELINE_GIT_STATUS_SHA256,
    BASELINE_OVERNIGHT_ENTRIES,
    OVERNIGHT_DIR,
    REPO_ROOT,
    TESTS_DIR,
    WORK_ROOT,
)


def test_repo_untouched_git_status_sha256() -> None:
    res = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "status", "--porcelain"],
        capture_output=True,
        check=True,
    )
    actual_sha = hashlib.sha256(res.stdout).hexdigest()
    assert actual_sha == BASELINE_GIT_STATUS_SHA256, (
        f"Repository {REPO_ROOT} was modified! Expected git status SHA-256 "
        f"{BASELINE_GIT_STATUS_SHA256}, got {actual_sha}"
    )


def test_no_sweet_spot_cache_outside_sweet_spot_cracks() -> None:
    forbidden_cache = OVERNIGHT_DIR / "sweet_spot_cache"
    assert not forbidden_cache.exists(), (
        f"Forbidden legacy cache created outside sweet_spot_cracks: {forbidden_cache}"
    )


def test_no_unauthorized_files_in_overnight_ciphers() -> None:
    assert WORK_ROOT.is_dir(), f"Missing working directory: {WORK_ROOT}"
    current_entries = {p.name for p in OVERNIGHT_DIR.iterdir()}
    unexpected = sorted(current_entries - BASELINE_OVERNIGHT_ENTRIES)
    assert not unexpected, (
        f"Unauthorized new entries found in {OVERNIGHT_DIR} outside sweet_spot_cracks: {unexpected}"
    )


def test_acceptance_tests_are_black_box_without_solver_imports() -> None:
    for py_file in TESTS_DIR.glob("*.py"):
        tree = ast.parse(py_file.read_text(encoding="utf-8-sig"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert not alias.name.startswith(("solvers", "triage", "verify", "report_gen")), (
                        f"Black-box test {py_file.name} must not import {alias.name}"
                    )
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                assert not mod.startswith(("solvers", "triage", "verify", "report_gen")), (
                    f"Black-box test {py_file.name} must not import from {mod}"
                )
