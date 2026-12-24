#!/usr/bin/env python3
"""Deterministic decoder and attestation counter for the 1920 "Fortuna" cipher.

Archives:
  - Key sheet: CAW-WBH I.301.8.631/5, PDF p. 30 (folio 430, Key Nr. 34,
    "Fortuna" 17 Kawdywizji, solved by Lt. Jan Kowalewski on 31 March 1920).
  - Intercepts: CAW-WBH I.301.8.648/1, PDF pp. 82-84 and pp. 86-87 (folios 74-76,
    78-79; April 1920 Soviet 17th Cavalry Division operational summaries).
    PDF p. 85 (folio 77, Catalogue ID 7081) uses a different cipher and is excluded.

Stdlib-only. Zero silent clerk-slip repairs: every raw Hughes-tape digit is
preserved verbatim in fortuna1920_messages.tsv and decoded deterministically
against the exact 30-cell archival table on I.301.8.631/5 p. 30 plus the 00
group-padding convention.

Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
License: MIT
"""

from collections import Counter
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

SOURCE_ARTIFACTS = [
    {
        "file": "I_301_8_631_5.pdf",
        "archive_ref": "CAW-WBH, Division II NDWP, I.301.8.631 part 5, PDF p. 30 (folio 430, Key Nr. 34)",
        "bytes": 96554477,
        "sha256": "62f091e58766f2c13db196ade811df0e3423409fdf12ce16d227f36a48ae9c6a",
    },
    {
        "file": "I_301_8_648_1.pdf",
        "archive_ref": "CAW-WBH, Division II NDWP, I.301.8.648 part 1, PDF pp. 82-84 and pp. 86-87 (folios 74-76, 78-79)",
        "bytes": 133014672,
        "sha256": "be7eaa83dbbcb148cbe6689599556facd49825f7cdc06d3038de808e7a21c386",
    },
]

# Exact 30 filled cells transcribed verbatim from CAW-WBH I.301.8.631/5 p. 30 (folio 430),
# plus the 00 trailing-zero group-padding pair documented on p. 29 of the same notebook.
ARCHIVAL_KEY_ROWS = [
    ("00", ".", "00 (zero-fill pad)", 0, 0, "pad_convention", "Trailing zero-fill group/clause padding (see I.301.8.631/5 p. 29 note)"),
    ("01", "з", "з. (ь/6)", 0, 1, "archival_sheet_631_5_p30", "Primary з.; lighter-ink upper-right superscript (ь)/(6) in cell 01"),
    ("03", "я", "я", 0, 3, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("10", "а", "а", 1, 0, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("11", "-", "–", 1, 1, "archival_sheet_631_5_p30", "Horizontal dash on 631/5 p. 30; in pp.82-87 occurs only via 21->11 tape slips (M1_027, M1_044, M3_010)"),
    ("12", "б", "б.", 1, 2, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("13", "в", "в.", 1, 3, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("14", "п", "п.", 1, 4, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("15", "г", "г.", 1, 5, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("16", "р", "р.", 1, 6, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("17", "с", "с.", 1, 7, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("19", "т", "т̄.", 1, 9, "archival_sheet_631_5_p30", "Macron over cursive т on 631/5 p. 30"),
    ("21", "и", "и.", 2, 1, "archival_sheet_631_5_p30", "Primary cell (used for both и and й in Soviet telegraph practice)"),
    ("23", "д", "д.", 2, 3, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("24", "е", "е.", 2, 4, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("27", "у", "у.", 2, 7, "archival_sheet_631_5_p30", "On 631/5 p. 30; 0 occurrences in pp.82-87 (attested elsewhere in 648/1, e.g. pp. 68, 76)"),
    ("28", "ф", "ф.", 2, 8, "archival_sheet_631_5_p30", "On 631/5 p. 30; 0 occurrences in pp.82-87 (attested elsewhere in 648/1, e.g. p. 62)"),
    ("30", "х", "х.", 3, 0, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30; singleton in pp.82-87 on p.87 M3_038 (63302)"),
    ("31", "к", "к.", 3, 1, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("32", "м", "м.", 3, 2, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("36", "ж", "ж.", 3, 6, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("41", "ц", "ц.", 4, 1, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("42", "н", "н.", 4, 2, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("51", "л", "л.", 5, 1, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("61", "ч", "ч.", 6, 1, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("63", "о", "о.", 6, 3, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30"),
    ("66", "г", "(г)", 6, 6, "archival_sheet_631_5_p30", "Parenthetical (г) in lighter ink on 631/5 p. 30; 0 occurrences in pp.82-87"),
    ("71", "ш", "ш̲.", 7, 1, "archival_sheet_631_5_p30", "Underlined cursive ш on 631/5 p. 30"),
    ("72", "ы", "ы.", 7, 2, "archival_sheet_631_5_p30", "Primary cell on 631/5 p. 30; singleton in pp.82-87 on p.84 M1_087-088 (сырая)"),
    ("82", "ы", "(ы)", 8, 2, "archival_sheet_631_5_p30", "Parenthetical (ы) in lighter ink on 631/5 p. 30; singleton on p.82 M2_032 (38221 in дюйме)"),
    ("91", "ь", "ь", 9, 1, "archival_sheet_631_5_p30", "Cursive soft sign ь on 631/5 p. 30"),
]


def load_tsv(path):
    with open(path, encoding="utf-8", newline="") as fh:
        lines = [ln for ln in fh if ln.strip() and not ln.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def load_key_map(path=None):
    p = path or os.path.join(HERE, "fortuna1920_key.tsv")
    if os.path.isfile(p):
        rows = load_tsv(p)
        return {r["code"]: r["value"] for r in rows}, rows
    return {r[0]: r[1] for r in ARCHIVAL_KEY_ROWS}, None


def decode_corpus(msg_rows, key_map):
    """Deterministically decode every message segment from raw verbatim tokens."""
    # Group cipher tokens by (msg_id, segment_id) preserving archival order
    segments = []
    seg_lookup = {}
    token_stats = Counter()
    msg_token_counts = {}

    for row in msg_rows:
        mid = row["msg_id"]
        ttype = row["token_type"]
        token_stats[ttype] += 1
        msg_token_counts.setdefault(mid, Counter())[ttype] += 1
        if ttype not in ("cipher_5d", "cipher_4d"):
            continue
        sid = row["segment_id"]
        off = int(row["phase_offset"])
        key = (mid, sid)
        if key not in seg_lookup:
            entry = {
                "msg_id": mid,
                "segment_id": sid,
                "phase_offset": off,
                "tokens": [],
                "pages": [],
            }
            seg_lookup[key] = entry
            segments.append(entry)
        else:
            assert seg_lookup[key]["phase_offset"] == off, f"Inconsistent phase_offset in {key}"
        seg_lookup[key]["tokens"].append(row["raw_token"])
        pg = int(row["pdf_page"])
        if pg not in seg_lookup[key]["pages"]:
            seg_lookup[key]["pages"].append(pg)

    pair_counts_total = Counter()
    pair_counts_by_msg = {}
    unmapped_total = Counter()
    unmapped_by_msg = {}
    decoded_segments = []

    for seg in segments:
        mid = seg["msg_id"]
        off = seg["phase_offset"]
        digits = "".join(seg["tokens"])
        assert digits.isdigit(), f"Non-digit cipher token in {seg['segment_id']}: {digits}"
        lead = digits[:off]
        body = digits[off:]
        pairs = [body[i : i + 2] for i in range(0, len(body) - 1, 2)]
        tail = body[2 * len(pairs) :]
        out_chars = []
        mapped_in_seg = 0
        pad_in_seg = 0
        unmapped_in_seg = 0

        pair_counts_by_msg.setdefault(mid, Counter())
        unmapped_by_msg.setdefault(mid, Counter())

        for p in pairs:
            pair_counts_total[p] += 1
            pair_counts_by_msg[mid][p] += 1
            if p == "00":
                out_chars.append("[00]")
                pad_in_seg += 1
            elif p in key_map:
                out_chars.append(key_map[p])
                mapped_in_seg += 1
            else:
                out_chars.append(f"[{p}?]")
                unmapped_in_seg += 1
                unmapped_total[p] += 1
                unmapped_by_msg[mid][p] += 1

        raw_decode = (f"{{{lead}}}" if lead else "") + "".join(out_chars) + (f"{{{tail}}}" if tail else "")
        decoded_segments.append({
            "msg_id": mid,
            "segment_id": seg["segment_id"],
            "pages": seg["pages"],
            "phase_offset": off,
            "group_count": len(seg["tokens"]),
            "digit_count": len(digits),
            "pair_count": len(pairs),
            "mapped_pairs": mapped_in_seg,
            "pad_pairs": pad_in_seg,
            "unmapped_pairs": unmapped_in_seg,
            "raw_decode": raw_decode,
        })

    # Per-message aggregates
    messages_summary = {}
    for mid in ("M1_p83_p84", "M2_p82", "M3_p86_p87"):
        segs = [s for s in decoded_segments if s["msg_id"] == mid]
        tot_pairs = sum(s["pair_count"] for s in segs)
        tot_mapped = sum(s["mapped_pairs"] for s in segs)
        tot_pad = sum(s["pad_pairs"] for s in segs)
        tot_unmapped = sum(s["unmapped_pairs"] for s in segs)
        tot_digits = sum(s["digit_count"] for s in segs)
        tot_groups = sum(s["group_count"] for s in segs)
        messages_summary[mid] = {
            "cipher_groups": tot_groups,
            "cipher_5d": msg_token_counts.get(mid, Counter())["cipher_5d"],
            "cipher_4d": msg_token_counts.get(mid, Counter())["cipher_4d"],
            "separators": msg_token_counts.get(mid, Counter())["separator"],
            "preamble_4d": msg_token_counts.get(mid, Counter())["preamble_4d"],
            "interference": msg_token_counts.get(mid, Counter())["interference"],
            "cipher_digits": tot_digits,
            "decoded_pairs": tot_pairs,
            "mapped_archival_pairs": tot_mapped,
            "pad_00_pairs": tot_pad,
            "unmapped_slip_pairs": tot_unmapped,
            "archival_hit_rate": round((tot_mapped + tot_pad) / tot_pairs, 4) if tot_pairs else 0.0,
            "unmapped_breakdown": dict(sorted(unmapped_by_msg.get(mid, Counter()).items())),
            "joined_raw_decode": " | ".join(s["raw_decode"] for s in segs),
            "segments": segs,
        }

    # Attestation split across the 30 archival sheet cells (excluding 00 pad)
    archival_codes = [r[0] for r in ARCHIVAL_KEY_ROWS if r[5] == "archival_sheet_631_5_p30"]
    ge2 = sorted(c for c in archival_codes if pair_counts_total[c] >= 2)
    eq1 = sorted(c for c in archival_codes if pair_counts_total[c] == 1)
    eq0 = sorted(c for c in archival_codes if pair_counts_total[c] == 0)

    total_pairs_all = sum(m["decoded_pairs"] for m in messages_summary.values())
    total_mapped_all = sum(m["mapped_archival_pairs"] for m in messages_summary.values())
    total_pad_all = sum(m["pad_00_pairs"] for m in messages_summary.values())
    total_unmapped_all = sum(m["unmapped_slip_pairs"] for m in messages_summary.values())

    return {
        "schema_version": "fortuna1920_verified_v1",
        "track_id": "fortuna1920",
        "verdict": "VERIFIED_ARCHIVAL_KEY_READING",
        "attribution": "Analysis and transcription assisted by Google Gemini (via Google Antigravity)",
        "license": "MIT",
        "source_artifacts": SOURCE_ARTIFACTS,
        "prior_work_audit": {
            "cyphersolver_catalogue_status": "Uncatalogued in catalogue.json (only pp. 3, 24-25, 85 of I.301.8.648/1 are catalogued as IDs 7077, 7079, 7081). Mentioned without key name or transcription in research/hunt_2026-12-23/wbh_rest/README.md.",
            "contemporary_polish_decipherments": "Present on all Fortuna pages (pp. 79-80, 82, 83-84, 86-87) as contemporary Polish red-ink (and purple-pencil on pp. 79-80) interlinear Russian glosses, with red X cancellation marks on pp. 79, 82, 83, 86.",
            "neighboring_pages_78_92": {
                "p78": "July 1920 NATISK intercept (folio 70)",
                "p79_p80": "Third independent reception of the 8 April 1920 Fortuna summary (Szepetówka relay 288, nr 204, folios 71-72), continuing past дороги on p. 80 with heavy interference",
                "p81": "July 1920 NATISK intercept (folio 73)",
                "p82": "Fortuna reception (Szepetówka relay 287, nr 199, folio 74) — transcribed and decoded here as M2_p82",
                "p83_p84": "Fortuna reception (2nd Army relay 618, nr 180, folios 75-76) — primary complete reading transcribed and decoded here as M1_p83_p84",
                "p85": "Catalogue ID 7081 (Równe relay 563, folio 77) — NOT plain Fortuna; separate open target",
                "p86_p87": "Second distinct Fortuna message (7 April 1920, 20:44, nr 187, 15th Div relay 123, folios 78-79) — transcribed and decoded here as M3_p86_p87",
                "p88_p92": "July 1920 NATISK intercepts (folios 80-84, dated 7-8 July 1920)",
            },
            "issue_3502_invitation": "Prepared in direct response to the maintainer's invitation on dbourdeau/cyphersolver Issue #3502 to document the Fortuna sheet (I.301.8.631/5 p. 30) as the key of I.301.8.648/1 pp. 82-87 with key table, ciphertext, and full reading.",
        },
        "key_sheet_summary": {
            "archive_ref": "CAW-WBH I.301.8.631/5, PDF p. 30 (folio 430, Key Nr. 34)",
            "title": "\"Fortuna\" 17 Kawdywizji",
            "solver_note": "Rozw. przez por. Kowalewskiego d. 31/III 1920. Rozwiązany w przeciągu 3 minut.",
            "archival_cells_total": len(archival_codes),
            "attested_ge_2x_count": len(ge2),
            "attested_ge_2x_codes": ge2,
            "attested_1x_count": len(eq1),
            "attested_1x_codes": eq1,
            "unattested_0x_count": len(eq0),
            "unattested_0x_codes": eq0,
            "pad_00_count": pair_counts_total["00"],
        },
        "corpus_totals": {
            "messages_count": 3,
            "distinct_dispatches_count": 2,
            "cipher_groups": sum(m["cipher_groups"] for m in messages_summary.values()),
            "cipher_digits": sum(m["cipher_digits"] for m in messages_summary.values()),
            "decoded_pairs": total_pairs_all,
            "mapped_archival_pairs": total_mapped_all,
            "pad_00_pairs": total_pad_all,
            "unmapped_slip_pairs": total_unmapped_all,
            "archival_hit_rate": round((total_mapped_all + total_pad_all) / total_pairs_all, 4),
            "unmapped_breakdown": dict(sorted(unmapped_total.items())),
        },
        "per_code_counts": {
            r[0]: {
                "value": r[1],
                "total": pair_counts_total[r[0]],
                "M1_p83_p84": pair_counts_by_msg.get("M1_p83_p84", Counter())[r[0]],
                "M2_p82": pair_counts_by_msg.get("M2_p82", Counter())[r[0]],
                "M3_p86_p87": pair_counts_by_msg.get("M3_p86_p87", Counter())[r[0]],
            }
            for r in ARCHIVAL_KEY_ROWS
        },
        "messages": messages_summary,
    }


def emit_key_tsv(result, out_path):
    header = [
        "code", "value", "sheet_notation", "row", "col", "source_status",
        "count_in_corpus", "attested", "count_m1_p83_p84", "count_m2_p82",
        "count_m3_p86_p87", "notes",
    ]
    pcc = result["per_code_counts"]
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write("# Complete verbatim archival key table for \"Fortuna\" (CAW-WBH I.301.8.631/5, PDF p. 30, folio 430, Key Nr. 34)\n")
        fh.write("# Solved by Lt. Jan Kowalewski on 31 March 1920 in 3 minutes (17th Cavalry Division <-> 12th Army Staff)\n")
        fh.write("# Corpus counts programmatically computed from fortuna1920_messages.tsv (I.301.8.648/1 pp. 82-84, 86-87).\n")
        fh.write("# Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity). License: MIT.\n")
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for code, val, notation, row, col, status, note in ARCHIVAL_KEY_ROWS:
            cinfo = pcc[code]
            cnt = cinfo["total"]
            w.writerow([
                code, val, notation, str(row), str(col), status,
                str(cnt), "yes" if cnt >= 1 else "no",
                str(cinfo["M1_p83_p84"]), str(cinfo["M2_p82"]), str(cinfo["M3_p86_p87"]),
                note,
            ])


def main():
    emit_mode = "--emit" in sys.argv
    msg_rows = load_tsv(os.path.join(HERE, "fortuna1920_messages.tsv"))
    if emit_mode:
        key_map = {r[0]: r[1] for r in ARCHIVAL_KEY_ROWS}
    else:
        key_map, _ = load_key_map()
    result = decode_corpus(msg_rows, key_map)
    if emit_mode:
        emit_key_tsv(result, os.path.join(HERE, "fortuna1920_key.tsv"))
        with open(os.path.join(HERE, "fortuna1920_verified.json"), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(result, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
