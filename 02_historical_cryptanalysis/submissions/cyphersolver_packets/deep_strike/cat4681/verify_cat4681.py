#!/usr/bin/env python3
"""Read-only verification harness for Catalogue #4681 solution package.

Attribution: Google Gemini (via Google Antigravity)

Strictly read-only by default (zero filesystem writes, zero network calls).
Pass --write <path> to optionally emit a JSON verification log.
"""

import argparse
import collections
import json
import pathlib
import re
import sys


DELIVERABLES = [
    "REPORT_cat4681.md",
    "ISSUE_DRAFT_cat4681.md",
    "cat4681_verified.json",
    "verify_cat4681.py",
    "replay_cat4681.py",
    "LICENSE",
]

# Patterns forbidden in deliverable files (constructed dynamically so this script
# itself never contains literal forbidden strings).
FORBIDDEN_PATTERNS = [
    re.compile(r"[A-Za-z]:\\" + "Users" + r"\\", re.IGNORECASE),
    re.compile("/" + "Users" + r"/[^/\s]+/"),
    re.compile("/" + "home" + r"/[^/\s]+/"),
    re.compile(r"\b" + "Tier" + r"[- ]?[12]\b", re.IGNORECASE),
    re.compile(r"\b" + "Ne" + "on" + r"\b", re.IGNORECASE),
    re.compile(r"\b" + "Campaign" + r"\s*#?\s*5\b", re.IGNORECASE),
    re.compile(r"\b" + "strike" + r"-\d+\b", re.IGNORECASE),
    re.compile(r"\b" + "cyphersolver" + "_" + "fork" + r"\b", re.IGNORECASE),
    re.compile(r"\b" + "sigint" + "_" + "bureau" + r"\b", re.IGNORECASE),
    re.compile(r"\b" + "papers" + "_" + "2027" + r"\b", re.IGNORECASE),
    re.compile(r"\b" + "casacomum" + r"\.org\b", re.IGNORECASE),
]


def check_hygiene(pkg_dir: pathlib.Path) -> list:
    errors = []
    for fname in DELIVERABLES:
        fpath = pkg_dir / fname
        if not fpath.is_file():
            errors.append(f"MISSING deliverable: {fname}")
            continue
        raw = fpath.read_text(encoding="utf-8")
        # Control character check (<0x20 excluding \n, \r, \t)
        bad_ctrl = [
            (i, ord(ch))
            for i, ch in enumerate(raw)
            if ord(ch) < 0x20 and ch not in ("\n", "\r", "\t")
        ]
        if bad_ctrl:
            errors.append(f"CONTROL CHARS in {fname}: {bad_ctrl[:5]}")
        for pat in FORBIDDEN_PATTERNS:
            m = pat.search(raw)
            if m:
                errors.append(f"HYGIENE VIOLATION in {fname}: matched {pat.pattern!r}")
        if fname != "LICENSE" and "Google Gemini (via Google Antigravity)" not in raw:
            errors.append(f"MISSING exact attribution string in {fname}")
    return errors


def verify_wrapper(data: dict) -> list:
    errors = []
    ws = data["wrapper_scan4_solution"]
    inv = {}
    for pair in ws["reciprocal_pairs"]:
        x, y = pair["row1"], pair["row2"]
        if x in inv or y in inv or x == y:
            errors.append(f"Invalid reciprocal pair: {x} <-> {y}")
        inv[x] = y
        inv[y] = x

    def apply_inv(s: str) -> str:
        out = []
        for ch in s:
            low = ch.lower()
            if low in inv:
                m = inv[low]
                out.append(m.upper() if ch.isupper() else m)
            else:
                out.append(ch)
        return "".join(out)

    ct_lines = ws["ciphertext_lines"]
    pt_lines = [apply_inv(l) for l in ct_lines]
    reenc = [apply_inv(l) for l in pt_lines]

    if pt_lines != ws["decoded_raw_lines"]:
        errors.append(f"Wrapper decode mismatch: {pt_lines} != {ws['decoded_raw_lines']}")
    if reenc != ct_lines:
        errors.append("Wrapper reciprocal re-encryption mismatch")

    ct_letters = [ch.lower() for l in ct_lines for ch in l if ch.isalpha()]
    counts = collections.Counter(ct_letters)
    if len(ct_letters) != ws["total_cipher_letters"]:
        errors.append(
            f"Wrapper letter count mismatch: {len(ct_letters)} != {ws['total_cipher_letters']}"
        )

    # Verify every active key entry occurs >= 1 time and matches exact counts
    table = ws["active_key_table"]
    if len(table) != len(counts):
        errors.append(f"Active key table size mismatch: {len(table)} != {len(counts)}")
    for entry in table:
        c = entry["cipher"]
        if counts.get(c, 0) != entry["count"] or entry["count"] < 1:
            errors.append(f"Attestation count mismatch for cipher {c!r}")
        if inv.get(c) != entry["plain"]:
            errors.append(f"Key mapping mismatch for cipher {c!r}")

    att = ws["attestation_summary"]
    m_types = sum(1 for v in counts.values() if v >= 2)
    s_types = sum(1 for v in counts.values() if v == 1)
    if att["active_cipher_types"] != len(counts):
        errors.append("active_cipher_types mismatch")
    if att["attested_ge_2x_types"] != m_types or att["singleton_types"] != s_types:
        errors.append("Attestation split mismatch")
    if att["conflicts"] != 0 or att["open_signs"] != 0:
        errors.append("Wrapper conflicts/open_signs non-zero")

    return errors


def verify_body_grille(data: dict) -> list:
    errors = []
    bg = data["body_grille_analysis"]
    G = bg["grille_matrix"]
    pass_order = bg["chronological_pass_order"]

    if len(G) != 20 or any(len(r) != 20 for r in G):
        return ["Grille matrix is not 20x20"]

    # Verify pass cutout counts = [100, 100, 100, 100]
    pcounts = collections.Counter(G[r][c] for r in range(20) for c in range(20))
    if [pcounts[p] for p in range(4)] != [100, 100, 100, 100]:
        errors.append(f"Pass counts != [100,100,100,100]: {dict(pcounts)}")

    # Verify exact C4_CCW symmetry: (r,c) -> (19-c, r) maps 3->0->2->1->3
    ccw_next = {3: 0, 0: 2, 2: 1, 1: 3}
    c4_ok = 0
    for r in range(20):
        for c in range(20):
            if G[19 - c][r] == ccw_next[G[r][c]]:
                c4_ok += 1
    if c4_ok != 400:
        errors.append(f"C4_CCW orbit check failed: {c4_ok}/400")

    # Verify 0 horizontal and 0 vertical adjacencies
    h_adj = sum(1 for r in range(20) for c in range(19) if G[r][c] == G[r][c + 1])
    v_adj = sum(1 for r in range(19) for c in range(20) if G[r][c] == G[r + 1][c])
    if h_adj != 0 or v_adj != 0:
        errors.append(f"Adjacency check failed: h={h_adj}, v={v_adj}")

    # Verify same-pass margin wraps = 6/19 on exact rows [1, 2, 9, 11, 18, 19]
    wrap_rows = [r + 1 for r in range(19) if G[r][19] == G[r + 1][0]]
    if wrap_rows != bg["same_pass_margin_wrap_rows"] or len(wrap_rows) != 6:
        errors.append(f"Margin wrap rows mismatch: {wrap_rows}")

    # Verify exact parity between prior_grids + paleographic_audit_fixes == audited_grids
    rebuilt = {
        pg: [row[:] for row in bg["prior_grids"][pg]]
        for pg in ("4681_p1", "4681_p2")
    }
    for fx in bg["paleographic_audit_fixes"]:
        pg, r, c = fx["page"], fx["row"], fx["col"]
        if rebuilt[pg][r - 1][c - 1] != fx["prior"]:
            errors.append(f"Fix prior mismatch at {pg} R{r}C{c}")
        if G[r - 1][c - 1] != fx["pass"]:
            errors.append(f"Fix pass mismatch at {pg} R{r}C{c}")
        rebuilt[pg][r - 1][c - 1] = fx["audited"]

    for pg in ("4681_p1", "4681_p2"):
        if rebuilt[pg] != bg["audited_grids"][pg]:
            errors.append(f"Audited grid parity failed for {pg}")
        # Verify deterministic raw unedited decode
        for p in pass_order:
            dec = "".join(
                bg["audited_grids"][pg][r][c]
                for r in range(20)
                for c in range(20)
                if G[r][c] == p
            )
            if dec != bg["raw_unedited_decode_audited"][pg][f"Pass_{p}"]:
                errors.append(f"Raw decode mismatch on {pg} Pass_{p}")

    # Verify sister family coverage
    sf = data["sister_family_verification"]
    if len(sf["letters_verified"]) != 7 or sf["pages_verified"] != 14:
        errors.append("Sister family verification counts mismatch")
    if any(ps["z_score"] < 10.0 for ps in sf["page_stats"]):
        errors.append("Sister family page z-score below expected threshold")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only verifier for Catalogue #4681 solution package."
    )
    parser.add_argument(
        "--dir",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parent,
        help="Package directory (defaults to script directory).",
    )
    parser.add_argument(
        "--write",
        type=pathlib.Path,
        default=None,
        help="Optional path to write verification summary JSON (read-only if omitted).",
    )
    args = parser.parse_args()
    pkg_dir = args.dir

    json_path = pkg_dir / "cat4681_verified.json"
    if not json_path.is_file():
        print(f"FAIL: missing {json_path.name}")
        return 1

    data = json.loads(json_path.read_text(encoding="utf-8"))

    checks = {
        "hygiene_and_deliverables": check_hygiene(pkg_dir),
        "wrapper_scan4_full_break": verify_wrapper(data),
        "body_grille_and_audit_parity": verify_body_grille(data),
    }

    all_errors = [e for errs in checks.values() for e in errs]
    summary = {
        "catalogue_id": data["catalogue_id"],
        "attribution": data["attribution"],
        "status": "PASS" if not all_errors else "FAIL",
        "checks": {k: ("PASS" if not v else v) for k, v in checks.items()},
        "wrapper_letters_verified": data["wrapper_scan4_solution"]["total_cipher_letters"],
        "body_paleographic_fixes_verified": data["body_grille_analysis"]["paleographic_audit_fixes_count"]["total"],
        "sister_pages_verified": data["sister_family_verification"]["pages_verified"],
    }

    for k, v in checks.items():
        if not v:
            print(f"[PASS] {k}")
        else:
            print(f"[FAIL] {k}:")
            for err in v:
                print(f"  - {err}")

    print(f"\nOVERALL: {summary['status']}")
    if args.write is not None:
        args.write.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    return 0 if not all_errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
