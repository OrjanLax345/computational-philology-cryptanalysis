#!/usr/bin/env python3
"""Reproducible read-only-by-default traffic-card analyzer for catalogue #11664.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Pass --write to regenerate verified_cat11664.json, cat11664_groups.tsv, and
cat11664_neighbors.tsv. Without --write, this script performs zero disk writes.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

DOC077_GROUPS = [
    {"entry_id": "G01", "doc": "0077", "leaf": 1, "line": 2, "group": "8534",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "Urgente 99 [8534] 784."},
    {"entry_id": "G02", "doc": "0077", "leaf": 1, "line": 3, "group": "10699",  "digits": 5, "suffix": "",  "legibility": "clear",           "context": "Vexca [10699] 18890 2040"},
    {"entry_id": "G03", "doc": "0077", "leaf": 1, "line": 3, "group": "18890",  "digits": 5, "suffix": "",  "legibility": "clear",           "context": "10699 [18890] 2040"},
    {"entry_id": "G04", "doc": "0077", "leaf": 1, "line": 3, "group": "2040",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "18890 [2040] [wm-occluded]"},
    {"entry_id": "G05", "doc": "0077", "leaf": 1, "line": 4, "group": "15635",  "digits": 5, "suffix": "",  "legibility": "clear",           "context": "[15635] comigo ponto"},
    {"entry_id": "G06", "doc": "0077", "leaf": 1, "line": 5, "group": "40362S", "digits": 5, "suffix": "S", "legibility": "clear",           "context": "autoridades [40362S] 34755S"},
    {"entry_id": "G07", "doc": "0077", "leaf": 1, "line": 5, "group": "34755S", "digits": 5, "suffix": "S", "legibility": "clear",           "context": "40362S [34755S] sempre"},
    {"entry_id": "G08", "doc": "0077", "leaf": 1, "line": 6, "group": "6421",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "sempre [6421] 15856 1050 5889"},
    {"entry_id": "G09", "doc": "0077", "leaf": 1, "line": 6, "group": "15856",  "digits": 5, "suffix": "",  "legibility": "clear",           "context": "6421 [15856] 1050 5889"},
    {"entry_id": "G10", "doc": "0077", "leaf": 1, "line": 6, "group": "1050",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "15856 [1050] 5889 tocando aqui"},
    {"entry_id": "G11", "doc": "0077", "leaf": 1, "line": 6, "group": "5889",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "1050 [5889] tocando aqui sem"},
    {"entry_id": "G12", "doc": "0077", "leaf": 2, "line": 1, "group": "8164",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "aproveitai [8164] e quando tivesse"},
    {"entry_id": "G13", "doc": "0077", "leaf": 2, "line": 1, "group": "1906",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "quando tivesse [1906] poder"},
    {"entry_id": "G14", "doc": "0077", "leaf": 2, "line": 2, "group": "41761",  "digits": 5, "suffix": "",  "legibility": "clear",           "context": "poder [41761] 1050 avisaria Vexca"},
    {"entry_id": "G15", "doc": "0077", "leaf": 2, "line": 2, "group": "1050",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "41761 [1050] avisaria Vexca Sanvicente"},
    {"entry_id": "G16", "doc": "0077", "leaf": 2, "line": 3, "group": "[8870?]", "digits": 4, "suffix": "", "legibility": "partial_wm_bars", "context": "ficariamos [8870?] 1050"},
    {"entry_id": "G17", "doc": "0077", "leaf": 2, "line": 3, "group": "1050",   "digits": 4, "suffix": "",  "legibility": "clear",           "context": "[8870?] [1050] e [wm-occluded]"},
    {"entry_id": "G18", "doc": "0077", "leaf": 2, "line": 3, "group": "[wm-1]", "digits": 0, "suffix": "",  "legibility": "occluded_wm",     "context": "1050 e [wm-1] [wm-2] deixaria ser"},
    {"entry_id": "G19", "doc": "0077", "leaf": 2, "line": 3, "group": "[wm-2]", "digits": 0, "suffix": "",  "legibility": "occluded_wm",     "context": "[wm-1] [wm-2] deixaria ser"},
    {"entry_id": "G20", "doc": "0077", "leaf": 2, "line": 4, "group": "41761",  "digits": 5, "suffix": "",  "legibility": "clear",           "context": "aqui preciso [41761] 14737 tambem"},
    {"entry_id": "G21", "doc": "0077", "leaf": 2, "line": 4, "group": "14737",  "digits": 5, "suffix": "",  "legibility": "clear",           "context": "41761 [14737] tambem aguardo"},
]

# Same-day sibling coded telegram in CX232 (Bolama, Portuguese Guinea, 7 Jul 1916)
DOC076_GROUPS = [
    {"entry_id": "S01", "doc": "0076", "leaf": 1, "line": 2, "group": "36158",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "informo VExa que [36158] 13838 10963"},
    {"entry_id": "S02", "doc": "0076", "leaf": 1, "line": 2, "group": "13838",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "36158 [13838] 10963 Antas"},
    {"entry_id": "S03", "doc": "0076", "leaf": 1, "line": 2, "group": "10963",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "13838 [10963] Antas chefado"},
    {"entry_id": "S04", "doc": "0076", "leaf": 1, "line": 4, "group": "28018",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "de [28018] Precisa [35478?]"},
    {"entry_id": "S05", "doc": "0076", "leaf": 1, "line": 4, "group": "[35478?]", "digits": 5, "suffix": "", "legibility": "partial_wm_text", "context": "Precisa [35478?] Companhia"},
    {"entry_id": "S06", "doc": "0076", "leaf": 1, "line": 7, "group": "36953",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "no qual foi [36953] 46222 40394"},
    {"entry_id": "S07", "doc": "0076", "leaf": 1, "line": 7, "group": "46222",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "36953 [46222] 40394"},
    {"entry_id": "S08", "doc": "0076", "leaf": 1, "line": 8, "group": "40394",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "46222 [40394] que 1531"},
    {"entry_id": "S09", "doc": "0076", "leaf": 1, "line": 8, "group": "1531",   "digits": 4, "suffix": "", "legibility": "clear",   "context": "que [1531] podera ser Colocado"},
    {"entry_id": "S10", "doc": "0076", "leaf": 2, "line": 1, "group": "5419",   "digits": 4, "suffix": "", "legibility": "clear",   "context": "Caso possua [5419] faltou 10963"},
    {"entry_id": "S11", "doc": "0076", "leaf": 2, "line": 2, "group": "10963",  "digits": 5, "suffix": "", "legibility": "clear",   "context": "faltou [10963] Ambas"},
]

NEIGHBORS = [
    {"ref_id": "PT/MPR/AAJA/CX232/0072", "archive_id": 168661, "date": "1916-07-04", "rep_id": 182702, "origin": "Angola",               "inspected": "metadata_only", "coded_status": "not_downloaded"},
    {"ref_id": "PT/MPR/AAJA/CX232/0073", "archive_id": 168662, "date": "1916-07-10", "rep_id": 182638, "origin": "Portuguese India",     "inspected": "metadata_only", "coded_status": "not_downloaded"},
    {"ref_id": "PT/MPR/AAJA/CX232/0074", "archive_id": 168663, "date": "1916-07-10", "rep_id": 182648, "origin": "Palma Niassa HQ",      "inspected": "metadata_only", "coded_status": "not_downloaded"},
    {"ref_id": "PT/MPR/AAJA/CX232/0075", "archive_id": 168664, "date": "1916-07-10", "rep_id": 182696, "origin": "Portuguese India",     "inspected": "metadata_only", "coded_status": "not_downloaded"},
    {"ref_id": "PT/MPR/AAJA/CX232/0076", "archive_id": 168665, "date": "1916-07-07", "rep_id": 182722, "origin": "Portuguese Guinea",    "inspected": "full_2_leaves", "coded_status": "same_codebook_11_groups"},
    {"ref_id": "PT/MPR/AAJA/CX232/0077", "archive_id": 168666, "date": "1916-07-07", "rep_id": 182677, "origin": "Cape Verde (target)",  "inspected": "full_2_leaves", "coded_status": "target_21_slots_18_clear"},
    {"ref_id": "PT/MPR/AAJA/CX232/0078", "archive_id": 168667, "date": "1916-07-07", "rep_id": 182698, "origin": "Portuguese Guinea",    "inspected": "full_1_leaf",   "coded_status": "cleartext_ref_784"},
    {"ref_id": "PT/MPR/AAJA/CX232/0079", "archive_id": 168668, "date": "1916-07-07", "rep_id": 182640, "origin": "Mozambique",           "inspected": "full_1_leaf",   "coded_status": "cleartext_ref_908_782"},
    {"ref_id": "PT/MPR/AAJA/CX232/0080", "archive_id": 168669, "date": "1916-07-07", "rep_id": 182683, "origin": "Portuguese India",     "inspected": "metadata_only", "coded_status": "not_downloaded"},
    {"ref_id": "PT/MPR/AAJA/CX232/0081", "archive_id": 168670, "date": "1916-07-07", "rep_id": 182714, "origin": "Portuguese India",     "inspected": "metadata_only", "coded_status": "not_downloaded"},
    {"ref_id": "PT/MPR/AAJA/CX232/0082", "archive_id": 168671, "date": "1916-07-10", "rep_id": 182690, "origin": "Mozambique",           "inspected": "metadata_only", "coded_status": "not_downloaded"},
]

SOURCE_FILES = [
    {"file": "doc077_574236.jpg",    "bytes": 601534, "sha256": "0d58b538aea9f1556f3f7fb6e72a041d458be972c4d4103bfd7596e55b108760", "role": "Target doc077 leaf 1 (mpr_apaja_cx_232_doc077_001.tif dissemination JPEG)"},
    {"file": "doc077_574235.jpg",    "bytes": 608554, "sha256": "ada8c5b99bea12edd58c06da58d9763f65b8f66f22c6b86217ac773a5a757fee", "role": "Target doc077 leaf 2 (mpr_apaja_cx_232_doc077_002.tif dissemination JPEG)"},
    {"file": "sib_0076_574294.jpg",  "bytes": 575994, "sha256": "81357dfc081565eb7df8e366bec818b6fb26bc2a8e3696f5a15b31c6660ad5c8", "role": "Sibling doc076 leaf 1 (Portuguese Guinea, 7 Jul 1916, same codebook)"},
    {"file": "sib_0076_574295.jpg",  "bytes": 556113, "sha256": "bda0c7bf231c8577bb07661a022bb2fa2a7aec84fa19e07104c0506d4446a72d", "role": "Sibling doc076 leaf 2 (Portuguese Guinea, 7 Jul 1916, same codebook)"},
    {"file": "sib_0078_574260.jpg",  "bytes": 600753, "sha256": "5df0f6713ab19533fed832258523bd03f488c7d1638fc0fb1b6a64a9c063eeba", "role": "Sibling doc078 leaf 1 (cleartext ref 784, Portuguese Guinea, 7 Jul 1916)"},
    {"file": "sib_0079_574188.jpg",  "bytes": 673882, "sha256": "b698b03dfbd55d855e7613698bbcd718d7bf7961f1db47f93cba5a93e324a3e6", "role": "Sibling doc079 leaf 1 (cleartext ref 908/782, Mozambique, 7 Jul 1916)"},
    {"file": "desc_168666.json",     "bytes": 5608,   "sha256": "55e6215ee78d828e795401daf934188d63008a6a22b911d8ffb15df8044b9d22", "role": "Archeevo PublicRestServices Description/168666 JSON"},
    {"file": "cx232_neighbors.json", "bytes": 3669,   "sha256": "8ca9de80b5709f0c448f8dd272905cde3afe2b4012f4395bf2280fa435b10bb6", "role": "Archeevo neighbor inventory for CX232/0072-0082 (11 records)"},
]


def build_data() -> dict[str, Any]:
    all_groups = DOC077_GROUPS + DOC076_GROUPS
    d77_clear = [g for g in DOC077_GROUPS if g["legibility"] == "clear"]
    d76_clear = [g for g in DOC076_GROUPS if g["legibility"] == "clear"]
    d77_counts = Counter(g["group"] for g in d77_clear)
    d76_counts = Counter(g["group"] for g in d76_clear)
    d77_vals = [int(g["group"].rstrip("S")) for g in d77_clear]
    d76_vals = [int(g["group"].rstrip("S")) for g in d76_clear]
    overlap = sorted(set(d77_counts) & set(d76_counts))

    stats = {
        "doc077_total_coded_slots": len(DOC077_GROUPS),
        "doc077_clear_occurrences": len(d77_clear),
        "doc077_unique_clear_groups": len(d77_counts),
        "doc077_partial_wm_bars": sum(1 for g in DOC077_GROUPS if g["legibility"] == "partial_wm_bars"),
        "doc077_occluded_wm": sum(1 for g in DOC077_GROUPS if g["legibility"] == "occluded_wm"),
        "doc077_plural_s_groups": sum(1 for g in d77_clear if g["suffix"] == "S"),
        "doc077_min_code": min(d77_vals),
        "doc077_max_code": max(d77_vals),
        "doc077_repeated_groups": {k: v for k, v in sorted(d77_counts.items()) if v >= 2},
        "doc076_total_coded_slots": len(DOC076_GROUPS),
        "doc076_clear_occurrences": len(d76_clear),
        "doc076_unique_clear_groups": len(d76_counts),
        "doc076_min_code": min(d76_vals),
        "doc076_max_code": max(d76_vals),
        "doc076_repeated_groups": {k: v for k, v in sorted(d76_counts.items()) if v >= 2},
        "exact_shared_groups_0077_0076": overlap,
        "cx232_neighbors_cataloged": len(NEIGHBORS),
        "cx232_neighbors_images_inspected": sum(1 for n in NEIGHBORS if n["inspected"].startswith("full_")),
    }

    return {
        "catalogue_id": 11664,
        "verdict": "TRAFFIC_CARD_ONLY",
        "plaintext_status": "CODEBOOK_UNBROKEN",
        "title": "Cape Verde to the Minister of the Colonies, coded telegram no. 99 of 7 July 1916",
        "shelfmark": "Museu da Presidência da República, PT/MPR/AAJA/CX232/0077",
        "archive_url": "https://www.arquivo.museu.presidencia.pt/details?id=168666",
        "viewer_url": "https://www.arquivo.museu.presidencia.pt/viewer?id=168666&recordType=Description",
        "sender": "Abel Fontoura da Costa, Governor of Cape Verde (Praia)",
        "recipient": "Ministro das Colónias, Lisboa (António José de Almeida)",
        "telegram_header": "Modêlo n.º 72 | Est. C. dos Tel. de Lisboa -7. JUL 16 | N.º 299 | Palavras 70/68 em 7 às 19 h | de Praia | Via govt sw",
        "source_files": SOURCE_FILES,
        "stats": stats,
        "cleartext_transcription": {
            "leaf_1": [
                "Ministro Colonias Lisboa",
                "Urgente 99  8534  784. em 10 abril telegrafei",
                "Vexca 10699  18890  2040  [wm-occluded]  Vexca",
                "15635 comigo ponto condições alimentação provin-",
                "cia dificílimas autoridades  40362S  34755S",
                "sempre  6421  15856  1050  5889  tocando aqui sem",
            ],
            "leaf_2": [
                "passagens aproveitai 8164 e quando tivesse 1906 po-",
                "der  41761  1050  avisaria  Vexca  Sanvicente  assim",
                "ficariamos  [8870?]  1050  e  [wm-1]  [wm-2]  deixaria ser",
                "aqui preciso  41761  14737  tambem aguardo",
                "ordens urgentes Vexca",
                "Governador",
            ],
        },
        "groups": all_groups,
        "neighbors": NEIGHBORS,
    }


def write_outputs(data: dict[str, Any]) -> None:
    (HERE / "verified_cat11664.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    g_lines = ["entry_id\tdoc\tleaf\tline\tgroup\tdigits\tsuffix\tlegibility\tcontext"]
    for g in data["groups"]:
        g_lines.append(
            f"{g['entry_id']}\t{g['doc']}\t{g['leaf']}\t{g['line']}\t{g['group']}\t"
            f"{g['digits']}\t{g['suffix']}\t{g['legibility']}\t{g['context']}"
        )
    (HERE / "cat11664_groups.tsv").write_text("\n".join(g_lines) + "\n", encoding="utf-8")

    n_lines = ["ref_id\tarchive_id\tdate\trep_id\torigin\tinspected\tcoded_status"]
    for n in data["neighbors"]:
        n_lines.append(
            f"{n['ref_id']}\t{n['archive_id']}\t{n['date']}\t{n['rep_id']}\t"
            f"{n['origin']}\t{n['inspected']}\t{n['coded_status']}"
        )
    (HERE / "cat11664_neighbors.tsv").write_text("\n".join(n_lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay cat #11664 traffic-card analysis.")
    parser.add_argument("--write", action="store_true", help="Write verified JSON and TSV files.")
    args = parser.parse_args()

    data = build_data()
    if args.write:
        write_outputs(data)
    st = data["stats"]
    print(
        f"cat11664_verdict={data['verdict']} status={data['plaintext_status']} "
        f"doc077_slots={st['doc077_total_coded_slots']} clear={st['doc077_clear_occurrences']} "
        f"uniq={st['doc077_unique_clear_groups']} range={st['doc077_min_code']}-{st['doc077_max_code']} "
        f"plural_s={st['doc077_plural_s_groups']} repeats={st['doc077_repeated_groups']} "
        f"doc076_clear={st['doc076_clear_occurrences']} doc076_range={st['doc076_min_code']}-{st['doc076_max_code']} "
        f"shared={st['exact_shared_groups_0077_0076']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
