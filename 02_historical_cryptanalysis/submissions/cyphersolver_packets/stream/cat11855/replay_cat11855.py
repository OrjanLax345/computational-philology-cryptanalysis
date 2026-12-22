#!/usr/bin/env python3
"""Read-only reproducible metrics replay for catalogue 11855.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compute_metrics(data: dict) -> dict:
    lines = data["ft2015_lines"]
    notes = data["ft2015_scribal_notes"]
    verses = data["ft2015_verse_lines"]

    diplomatic_with_sup = sum(
        len(re.findall(r"[^\W\d_]", re.sub(r"\^\{([^}]+)\}", r"\1", r["ft2015_diplomatic"]), flags=re.UNICODE))
        for r in lines
    )
    diplomatic_base_only = sum(
        len(re.findall(r"[^\W\d_]", re.sub(r"\^\{[^}]+\}", "", r["ft2015_diplomatic"]), flags=re.UNICODE))
        for r in lines
    )
    sup_insertions = sum(
        len(re.findall(r"\^\{([^}]+)\}", r["ft2015_diplomatic"]))
        for r in lines
    )
    cat_counts: dict[str, int] = {}
    for n in notes:
        c = n["category"]
        cat_counts[c] = cat_counts.get(c, 0) + 1

    return {
        "physical_lines": len(lines),
        "full_width_lines": sum(1 for r in lines if r["width"] == "full"),
        "half_width_lines": sum(1 for r in lines if r["width"] == "half"),
        "stamp_occluded_lines": sum(1 for r in lines if r["stamp_occluded"]),
        "verse_lines": len(verses),
        "diplomatic_letters_with_superscripts": diplomatic_with_sup,
        "diplomatic_letters_base_only": diplomatic_base_only,
        "ft2015_superscript_insertions": sup_insertions,
        "scribal_footnote_count": len(notes),
        "scribal_n_for_e_count": cat_counts.get("n_for_e", 0),
        "scribal_n_for_o_notes_count": sum(v for k, v in cat_counts.items() if "n_for_o" in k),
        "scribal_category_counts": cat_counts,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Recompute catalogue 11855 traffic-card metrics (read-only by default).")
    p.add_argument("--write", action="store_true", help="Write recomputed summary to replay_summary_cat11855.json.")
    args = p.parse_args(argv)

    data = json.loads((HERE / "cat11855_verified.json").read_text(encoding="utf-8"))
    recomputed = compute_metrics(data)
    recorded = data["metrics"]

    assert recomputed == recorded, f"Metrics drift!\nrecomputed={recomputed}\nrecorded={recorded}"

    # Verify footnote cross-references resolve cleanly
    note_ids = {n["note_id"] for n in data["ft2015_scribal_notes"]}
    line_ids = {r["line_id"] for r in data["ft2015_lines"]}
    for r in data["ft2015_lines"]:
        if r["footnotes"]:
            for fn in r["footnotes"].split(","):
                fn = fn.strip()
                assert fn in note_ids, f"Unknown footnote {fn!r} on {r['line_id']}"
    for n in data["ft2015_scribal_notes"]:
        assert n["line_id"] in line_ids, f"Unknown line_id {n['line_id']!r} on {n['note_id']}"

    if args.write:
        out_path = HERE / "replay_summary_cat11855.json"
        out_path.write_text(json.dumps(recomputed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(
        f"OK: replay_cat11855.py (lines={recomputed['physical_lines']}, "
        f"base_letters={recomputed['diplomatic_letters_base_only']}, "
        f"superscripts={recomputed['ft2015_superscript_insertions']}, "
        f"footnotes={recomputed['scribal_footnote_count']}, "
        f"n_for_e={recomputed['scribal_n_for_e_count']}, "
        f"write={args.write})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
