#!/usr/bin/env python3
"""Deterministic replay and artifact generator for Cat #12076.

NARA RG 65, Old German Files, OG 257187 (M1085 roll 671, M1085-671A.pdf):
Eight-sheet coded message signed "Dr. Remy" (catalogue: "Dr Renny?"), sheets
4-11 (PDF pp. 908-915), plus full inventory of the 26040-family and 13040-family
MI-8 decipherments in the same file.

Read-only by default; pass --write to regenerate TSVs and JSON.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

PDF_RECORD: dict[str, Any] = {
    "file": "M1085-671A.pdf",
    "bytes": 418277444,
    "sha256": "405963c45df36b289e60531fd2e04aa6afe17fb0067dc00ade64a011c8960ab5",
    "total_pages": 1000,
    "naid": "370644705",
    "target_pages": list(range(908, 916)),
    "dewoody_letter_pages": [902, 916],
}

SHEET_INVENTORY: list[dict[str, Any]] = [
    {"sheet": 4, "pdf_page": 908, "rows": 20, "cols": 7, "printed_groups": 140, "struck_out": 0, "active_groups": 140, "native_px": "1080x1560", "notable": "Opens 9920 9002 20053 12938 26043; also 26042 (row 8 col 2); 16080 & 10170 recur"},
    {"sheet": 5, "pdf_page": 909, "rows": 20, "cols": 7, "printed_groups": 140, "struck_out": 0, "active_groups": 140, "native_px": "872x1400", "notable": "Contains high value 30938 (row 6 col 5)"},
    {"sheet": 6, "pdf_page": 910, "rows": 20, "cols": 7, "printed_groups": 140, "struck_out": 0, "active_groups": 140, "native_px": "984x1424", "notable": "Contains 30491, 9000, 10170, 16080, 3690"},
    {"sheet": 7, "pdf_page": 911, "rows": 20, "cols": 7, "printed_groups": 140, "struck_out": 0, "active_groups": 140, "native_px": "880x1456", "notable": "Contains 30491, 26430, 10170 (multiple), correction 55 over 3850/3950"},
    {"sheet": 8, "pdf_page": 912, "rows": 20, "cols": 7, "printed_groups": 140, "struck_out": 10, "active_groups": 130, "native_px": "864x1464", "notable": "Last 10 groups (row 19 cols 5-7 and row 20 cols 1-7) struck through; contains 30813, 13090 (2x)"},
    {"sheet": 9, "pdf_page": 913, "rows": 20, "cols": 7, "printed_groups": 140, "struck_out": 0, "active_groups": 140, "native_px": "920x1368", "notable": "Second attestation of 26043 (row 11 col 2); contains 9000, 9003, 30156, 30130"},
    {"sheet": 10, "pdf_page": 914, "rows": 19, "cols": 7, "printed_groups": 133, "struck_out": 0, "active_groups": 133, "native_px": "920x1368", "notable": "19 full rows (133 groups); contains 30677, 30395, 16080"},
    {"sheet": 11, "pdf_page": 915, "rows": 5, "cols": 7, "printed_groups": 30, "struck_out": 0, "active_groups": 30, "native_px": "800x1440", "notable": "4 full rows + 2 groups (30 groups); superscript 5 over row 3 col 3; cursive signature 'Dr. Remy' (catalogue: 'Dr Renny?')"},
]

# Verbatim high-resolution transcription of Sheet 4 (p. 908) and Sheet 11 (p. 915).
# Tokens marked with trailing '?' indicate filled-in/low-contrast photostat digits.
TRANSCRIBED_ROWS: list[dict[str, Any]] = [
    {"sheet": 4, "row": 1, "tokens": ["9920", "9002", "20053", "12938", "26043", "16632", "16620"], "quality": "clear"},
    {"sheet": 4, "row": 2, "tokens": ["22694", "7231", "11946", "25229?", "10444", "9001", "29250"], "quality": "minor_doubt"},
    {"sheet": 4, "row": 3, "tokens": ["13250", "24004", "24010", "7337", "1817", "6031", "5220?"], "quality": "minor_doubt"},
    {"sheet": 4, "row": 4, "tokens": ["4745", "6682?", "25332?", "14080", "14584?", "25630", "22492"], "quality": "minor_doubt"},
    {"sheet": 4, "row": 5, "tokens": ["7372", "25253", "3699", "27591", "29091", "20857", "15391"], "quality": "clear"},
    {"sheet": 4, "row": 6, "tokens": ["24136", "17261", "11496", "30332", "13791", "11119", "7269"], "quality": "clear"},
    {"sheet": 4, "row": 7, "tokens": ["4579?", "16080", "30471", "9814", "23114", "17537", "5305"], "quality": "minor_doubt"},
    {"sheet": 4, "row": 8, "tokens": ["29652", "26042", "26071", "22696", "23124", "16080", "5662"], "quality": "clear"},
    {"sheet": 4, "row": 9, "tokens": ["25650?", "13791", "19932", "9210", "10185", "5377", "11287"], "quality": "minor_doubt"},
    {"sheet": 4, "row": 10, "tokens": ["11210", "24143", "22472", "10509", "11393", "7267", "19604"], "quality": "clear"},
    {"sheet": 4, "row": 11, "tokens": ["25098?", "18898?", "21430", "23427", "24413", "10193", "1816"], "quality": "minor_doubt"},
    {"sheet": 4, "row": 12, "tokens": ["24351", "12257", "21126", "8931", "16080", "17368", "19886"], "quality": "clear"},
    {"sheet": 4, "row": 13, "tokens": ["9618", "28519", "21710", "23460", "29091", "28497", "10379"], "quality": "clear"},
    {"sheet": 4, "row": 14, "tokens": ["25699", "25909", "10769", "3062", "13979", "11210", "11516"], "quality": "clear"},
    {"sheet": 4, "row": 15, "tokens": ["9311", "22474", "17927", "8136", "22695", "1354", "13250"], "quality": "clear"},
    {"sheet": 4, "row": 16, "tokens": ["11394", "24226", "17309", "15890", "11496", "17261", "16080"], "quality": "clear"},
    {"sheet": 4, "row": 17, "tokens": ["10170", "20693", "23580", "8285", "13199", "7430", "30102"], "quality": "clear"},
    {"sheet": 4, "row": 18, "tokens": ["20531", "6426", "10170", "23140", "18815", "17368", "17342"], "quality": "clear"},
    {"sheet": 4, "row": 19, "tokens": ["25550?", "12290", "11422", "4055", "29630", "30277", "7121"], "quality": "minor_doubt"},
    {"sheet": 4, "row": 20, "tokens": ["9474", "2065", "7640", "9474", "2018", "26459", "7231"], "quality": "clear"},
    {"sheet": 11, "row": 1, "tokens": ["294", "689", "17762", "9837", "23427", "25694", "5377"], "quality": "clear"},
    {"sheet": 11, "row": 2, "tokens": ["7121", "9456", "21250", "12410", "30198", "22433", "19674"], "quality": "clear"},
    {"sheet": 11, "row": 3, "tokens": ["16573", "18606", "7484?", "11427", "5577", "16130", "4094"], "quality": "minor_doubt"},
    {"sheet": 11, "row": 4, "tokens": ["13250", "24530", "19772", "18962", "5217", "29281", "20816"], "quality": "clear"},
    {"sheet": 11, "row": 5, "tokens": ["4698?", "3512"], "quality": "minor_doubt"},
]

OG257187_MI8_CORPUS: list[dict[str, Any]] = [
    {"pdf_page": 818, "family": "26040", "date": "1917-01-17", "route": "Bernstorff (Washington) -> Germania (Manila)", "opening_groups": "26040 723 738 416 11827 10094 7249 16448", "summary": "Nr. 2 Antwort auf Telegramm Nr. 1 Keine Bedenken falls Garantie..."},
    {"pdf_page": 819, "family": "26040", "date": "1917-01-17", "route": "Bernstorff (Washington) -> Germania (Manila)", "opening_groups": "416 26046 23693 20600 17620 18048 5297 14299", "summary": "Nr. 1 Neues Verfahren 5950 mit Auswaertigem Amt vom ersten Februar ab anwenden."},
    {"pdf_page": 885, "family": "26040", "date": "1917-04-09", "route": "Eckardt (Mexico) -> Legacion Alemana (Guatemala)", "opening_groups": "26041 42920 12988 11527 15926 8481 16107 3938", "summary": "Gruenow hat kein freies Geleit..."},
    {"pdf_page": 886, "family": "26040", "date": "1917-04-07", "route": "Eckardt (Mexico) -> Legaleman (Buenos Aires)", "opening_groups": "26048 22722 19916 11355 3230 16613 14907 4614", "summary": "Nummer 2 vom sechsten April... 5 Depeschen aus Pekin..."},
    {"pdf_page": 887, "family": "26040", "date": "1917-04-07", "route": "Eckardt (Mexico) -> Legacion Alemana (Rio de Janeiro)", "opening_groups": "26040 22255 6050 23159 14381 4143 9825 17121", "summary": "Noch nicht. So bald als erreicht erfolgt Mittheilung - Eckardt"},
    {"pdf_page": 888, "family": "26040", "date": "1917-04-07", "route": "Eckardt (Mexico) -> Legacion Alemana (Lima)", "opening_groups": "26044 18542 18486 22672 16568", "summary": "Dortiger Drahtbericht Nummer 10 fuenften dieses Monats weitergegeben"},
    {"pdf_page": 890, "family": "26040", "date": "1917-04-05", "route": "Pauli (Brazil) -> Legacion Alemana (Mexico)", "opening_groups": "26041 16799 18534 1119", "summary": "Besteht dort ein direkter von Sayville unabhaengiger drahtloser Nachrichtendienst..."},
    {"pdf_page": 802, "family": "13040", "date": "1916-06-20", "route": "von Erckert (Chile) -> Bethmann Hollweg", "opening_groups": "13046 26066 41602 9540 13530 16281 13581", "summary": "Bericht nr. 136 (naval funds)"},
    {"pdf_page": 804, "family": "13040", "date": "1916-06-26", "route": "von Erckert (Chile) -> Bethmann Hollweg", "opening_groups": "13042 9003 16910 16972 11580 9559 18380 6780 18692", "summary": "Bericht nr. 140 (mine purchases)"},
    {"pdf_page": 806, "family": "13040", "date": "1916-08-28", "route": "Lehmann (Guatemala) -> Bethmann Hollweg", "opening_groups": "13048 22807 10355 9231 429 22807 10217 6928 10286 1317", "summary": "A nr. 25 (Ramon Garcia)"},
    {"pdf_page": 808, "family": "13040", "date": "1916-10-06", "route": "von Erckert (Chile) -> Bethmann Hollweg", "opening_groups": "13049 9003 18358 609 13581 13204 10482 16351", "summary": "Bericht nr. 142 (Coxmendhau pamphlets)"},
    {"pdf_page": 850, "family": "13040", "date": "1916-10-26", "route": "Lehmann (Guatemala) -> Bethmann Hollweg", "opening_groups": "13045 16218 573 9231 0155 0191 16251 14317", "summary": "K nr. 134 (metal mines; cipher p.850, translation p.852-853)"},
    {"pdf_page": 855, "family": "13040", "date": "1916-07-15", "route": "von Erckert (Chile) -> Bethmann Hollweg", "opening_groups": "13045 11300 9559 18380 6780 10482 9003 5773 734", "summary": "Bericht nr. 167"},
    {"pdf_page": 857, "family": "13040", "date": "1916-07-15", "route": "von Erckert (Chile) -> Bethmann Hollweg", "opening_groups": "13046 14301 26066 9540 13355 16320 13581 13204", "summary": "Bericht nr. 163 (post-war U-boats/planes)"},
    {"pdf_page": 859, "family": "13040", "date": "1916-10-01", "route": "von Erckert (Chile) -> Bethmann Hollweg", "opening_groups": "13046 26066 9540 11639 15273 13581 13204", "summary": "Bericht nr. 199 (Zimmerli; cipher p.859-860, MI-8 p.861-864)"},
    {"pdf_page": 873, "family": "13040", "date": "1916-09-23", "route": "Lehmann (Guatemala) -> Bethmann Hollweg", "opening_groups": "13045 16218 434 12051 697 894 993", "summary": "K nr. 121 (commercial treaty; cipher p.873-875, MI-8 p.876-879)"},
    {"pdf_page": 891, "family": "13040", "date": "1916-10-09", "route": "Lehmann (Guatemala) -> Bethmann Hollweg", "opening_groups": "13046 18210 925 10371 429 16218 371 050 9985", "summary": "K nr. 130 (press subventions; cipher p.893-894, MI-8 p.891-892)"},
    {"pdf_page": 897, "family": "13040", "date": "1916-10-22", "route": "Lehmann (Guatemala) -> Bethmann Hollweg", "opening_groups": "13046 22807 9355 12051 429 22805 285 889 9985", "summary": "A nr. 35 (propaganda; cipher p.897-898, MI-8 p.904-907)"},
]


def compute_all() -> dict[str, Any]:
    printed_total = sum(s["printed_groups"] for s in SHEET_INVENTORY)
    struck_total = sum(s["struck_out"] for s in SHEET_INVENTORY)
    active_total = sum(s["active_groups"] for s in SHEET_INVENTORY)

    tx_tokens_raw = [t for r in TRANSCRIBED_ROWS for t in r["tokens"]]
    tx_tokens_clean = [t.rstrip("?") for t in tx_tokens_raw]
    tx_doubtful = [t for t in tx_tokens_raw if t.endswith("?")]
    tx_clear_count = len(tx_tokens_raw) - len(tx_doubtful)

    clean_counts = Counter(tx_tokens_clean)
    repeats = {k: v for k, v in sorted(clean_counts.items()) if v > 1}

    fam_26040_msgs = [m for m in OG257187_MI8_CORPUS if m["family"] == "26040"]
    fam_13040_msgs = [m for m in OG257187_MI8_CORPUS if m["family"] == "13040"]
    toks_26040 = {t for m in fam_26040_msgs for t in m["opening_groups"].split()}
    toks_13040 = {t for m in fam_13040_msgs for t in m["opening_groups"].split()}
    tx_set = set(tx_tokens_clean)

    overlap_26040 = sorted(tx_set & toks_26040)
    overlap_13040 = sorted(tx_set & toks_13040)

    clean_ints = [int(t) for t in tx_tokens_clean]
    verified = {
        "catalogue_id": 12076,
        "verdict": "TRAFFIC_CARD_ONLY",
        "upstream_action": "archive_mirror_only",
        "shelfmark": "NARA RG 65, Old German Files, OG 257187 (M1085 roll 671, M1085-671A.pdf), PDF pp. 908-915 (sheets 4-11)",
        "system": "German Foreign Office 26040-family five-figure diplomatic code (indicators 26042/26043 observed in sheets 4 and 9; groups 294-30938; sheets 1-3 lost)",
        "metrics": {
            "surviving_sheets": len(SHEET_INVENTORY),
            "missing_sheets": 3,
            "total_printed_groups": printed_total,
            "struck_out_groups_sheet_8": struck_total,
            "total_active_groups": active_total,
            "transcribed_sample_sheets": 2,
            "transcribed_sample_groups": len(tx_tokens_raw),
            "transcribed_clear_groups": tx_clear_count,
            "transcribed_doubtful_groups": len(tx_doubtful),
            "sample_unique_groups": len(clean_counts),
            "sample_min_group": min(clean_ints),
            "sample_max_group": max(clean_ints),
            "og257187_mi8_26040_snippets": len(fam_26040_msgs),
            "og257187_mi8_13040_snippets": len(fam_13040_msgs),
            "sample_overlap_with_26040_snippets": overlap_26040,
            "sample_overlap_with_13040_snippets": overlap_13040,
            "sample_repeated_groups": repeats,
        },
        "negative_checks": {
            "sheets_1_to_3_found_in_pdf": False,
            "codebook_26040_held_in_pdf": False,
            "external_nsa_monograph_accessible": False,
            "external_nsa_note": "HTTP 403 returned on public request; not bypassed.",
        },
        "signature_note": "Cursive signature on sheet 11 (p. 915) reads 'Dr. Remy' (3 pointed downstrokes for cursive 'm'); prior catalogue recorded 'Dr Renny?'.",
        "scans": [PDF_RECORD],
    }
    return {"verified": verified}


def write_outputs(res: dict[str, Any]) -> None:
    with (HERE / "cat12076_sheets.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["sheet", "pdf_page", "rows", "cols", "printed_groups", "struck_out", "active_groups", "native_px", "notable"])
        for s in SHEET_INVENTORY:
            w.writerow([s["sheet"], s["pdf_page"], s["rows"], s["cols"], s["printed_groups"], s["struck_out"], s["active_groups"], s["native_px"], s["notable"]])

    with (HERE / "cat12076_transcript_s4_s11.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["row_id", "sheet", "row", "group_count", "tokens_separated", "quality"])
        for r in TRANSCRIBED_ROWS:
            rid = f"s{r['sheet']:02d}_r{r['row']:02d}"
            w.writerow([rid, r["sheet"], r["row"], len(r["tokens"]), " ".join(r["tokens"]), r["quality"]])

    with (HERE / "cat12076_mi8_corpus.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pdf_page", "family", "date", "route", "opening_groups", "summary"])
        for m in OG257187_MI8_CORPUS:
            w.writerow([m["pdf_page"], m["family"], m["date"], m["route"], m["opening_groups"], m["summary"]])

    (HERE / "cat12076_verified.json").write_text(
        json.dumps(res["verified"], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay/generate Cat #12076 evidence artifacts.")
    parser.add_argument("--write", action="store_true", help="Write TSV and JSON outputs.")
    args = parser.parse_args()
    res = compute_all()
    if args.write:
        write_outputs(res)
        print("WROTE: cat12076_sheets.tsv, cat12076_transcript_s4_s11.tsv, cat12076_mi8_corpus.tsv, cat12076_verified.json")
    m = res["verified"]["metrics"]
    print(
        f"REPLAY OK: cat12076 sheets={m['surviving_sheets']}, printed={m['total_printed_groups']}, "
        f"active={m['total_active_groups']}, sample={m['transcribed_sample_groups']} "
        f"(clear={m['transcribed_clear_groups']}, doubtful={m['transcribed_doubtful_groups']}), "
        f"26040_snips={m['og257187_mi8_26040_snippets']}, 13040_snips={m['og257187_mi8_13040_snippets']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
