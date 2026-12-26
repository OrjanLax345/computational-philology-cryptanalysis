#!/usr/bin/env python3
"""Deterministic replay for Catalogue #4681 (27 March 1771, Preszów, Teki Wessla).

Attribution: Google Gemini (via Google Antigravity)

Strictly read-only by default (zero filesystem writes, zero network calls).
Pass --write <path> to optionally export the replayed plaintext summary.
"""

import argparse
import collections
import json
import pathlib
import sys


def load_packet(packet_path: pathlib.Path) -> dict:
    return json.loads(packet_path.read_text(encoding="utf-8"))


def build_involution(pairs: list) -> dict:
    inv = {}
    for pair in pairs:
        x = pair["row1"]
        y = pair["row2"]
        if x in inv or y in inv or x == y:
            raise ValueError(f"Non-bijective reciprocal pair: {x} <-> {y}")
        inv[x] = y
        inv[y] = x
    for k, v in inv.items():
        if inv[v] != k:
            raise ValueError(f"Involution check failed for {k} <-> {v}")
    return inv


def apply_involution(text: str, inv: dict) -> str:
    out = []
    for ch in text:
        low = ch.lower()
        if low in inv:
            mapped = inv[low]
            out.append(mapped.upper() if ch.isupper() else mapped)
        else:
            out.append(ch)
    return "".join(out)


def decode_grille_page(grid: list, matrix: list, pass_order: list) -> dict:
    decoded = {}
    for p in pass_order:
        cells = [
            grid[r][c]
            for r in range(20)
            for c in range(20)
            if matrix[r][c] == p
        ]
        decoded[f"Pass_{p}"] = "".join(cells)
    return decoded


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic read-only replay for Catalogue #4681 (wrapper + letter body)."
    )
    parser.add_argument(
        "--packet",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parent / "cat4681_verified.json",
        help="Path to cat4681_verified.json (defaults to sibling file).",
    )
    parser.add_argument(
        "--write",
        type=pathlib.Path,
        default=None,
        help="Optional output path to write the replayed text report (read-only if omitted).",
    )
    args = parser.parse_args()

    data = load_packet(args.packet)
    ws = data["wrapper_scan4_solution"]
    inv = build_involution(ws["reciprocal_pairs"])

    ct_lines = ws["ciphertext_lines"]
    pt_lines = [apply_involution(line, inv) for line in ct_lines]
    reenc_lines = [apply_involution(line, inv) for line in pt_lines]
    assert pt_lines == ws["decoded_raw_lines"], "Wrapper decode mismatch vs packet!"
    assert reenc_lines == ct_lines, "Wrapper reciprocal re-encryption mismatch!"

    ct_letters = [ch.lower() for line in ct_lines for ch in line if ch.isalpha()]
    counts = collections.Counter(ct_letters)

    lines_out = []
    lines_out.append("=== CATALOGUE #4681 — SCAN 4 WRAPPER ADDRESS REPLAY ===")
    lines_out.append(f"Cipher family: {ws['cipher_family']}")
    for idx, (c_line, p_line) in enumerate(zip(ct_lines, pt_lines), 1):
        lines_out.append(f"  Line {idx} CT: {c_line}")
        lines_out.append(f"  Line {idx} PT: {p_line}")
    lines_out.append(f"Editorial Polish : {ws['editorial_polish']}")
    lines_out.append(f"English          : {ws['english_translation']}")
    lines_out.append(
        f"Re-encryption    : {len(ct_letters)}/{len(ct_letters)} (100.0%, exact involution)"
    )
    lines_out.append("")
    lines_out.append("Active key table (TSV):")
    lines_out.append("cipher\tplain\tcount\treciprocal_both_dirs")
    for ch, cnt in sorted(counts.items()):
        pt = inv[ch]
        both = "yes" if pt in counts else "no"
        lines_out.append(f"{ch}\t{pt}\t{cnt}\t{both}")

    bg = data["body_grille_analysis"]
    matrix = bg["grille_matrix"]
    pass_order = bg["chronological_pass_order"]

    lines_out.append("")
    lines_out.append("=== CATALOGUE #4681 — SCANS 2-3 BODY REPLAY (20x20 C4_CCW GRILLE) ===")
    lines_out.append(f"Chronological pass order: {' -> '.join(f'Pass {p}' for p in pass_order)}")
    lines_out.append(
        f"Paleographic 4x bare-ink fixes applied: {bg['paleographic_audit_fixes_count']['total']} "
        f"(p1={bg['paleographic_audit_fixes_count']['4681_p1']}, "
        f"p2={bg['paleographic_audit_fixes_count']['4681_p2']})"
    )

    for page_name in ("4681_p1", "4681_p2"):
        replayed = decode_grille_page(bg["audited_grids"][page_name], matrix, pass_order)
        assert replayed == bg["raw_unedited_decode_audited"][page_name], f"Body replay mismatch on {page_name}"
        lines_out.append("")
        lines_out.append(f"--- {page_name} (raw unedited audited decode) ---")
        for p in pass_order:
            lines_out.append(f"[Pass {p}] {replayed[f'Pass_{p}']}")

    report_text = "\n".join(lines_out) + "\n"
    sys.stdout.write(report_text)

    if args.write is not None:
        args.write.write_text(report_text, encoding="utf-8")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
