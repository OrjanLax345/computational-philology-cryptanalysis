#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for Catalogue #10730 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

from datetime import date
import json

TARGET_DATE = date(1718, 11, 11)

TARGET_ALIASES = [
    {
        "record_id": "RG_P558",
        "raw_token": "Sir Rowland Gwyn",
        "hmc_vol_page": "VII, p. 558",
        "index_entry": "Gwyn, Sir Rowland ?—sent proposals against sitting of Parliament, 558.",
    },
    {
        "record_id": "AM_P558",
        "raw_token": "Mr. Anthony Murray",
        "hmc_vol_page": "VII, p. 558",
        "index_entry": "Murray, Anthony ?—sent proposals against sitting of Parliament, 558.",
    },
    {
        "record_id": "JG_P558",
        "raw_token": "Sir John Guy",
        "hmc_vol_page": "VII, p. 558",
        "index_entry": "Guy, Sir John ?—sent proposals against sitting of Parliament, 558.",
    },
]

NEW_WITNESSES = [
    {
        "record_id": "AM_P541",
        "raw_token": "Anthony Murry",
        "linked_target": "AM_P558",
        "hmc_vol_page": "VII, p. 541",
        "letter_date": "1718-11-03",
        "offset_days": (date(1718, 11, 3) - TARGET_DATE).days,
        "unindexed_in_p734": True,
    },
    {
        "record_id": "CG_P437",
        "raw_token": "M. le Chevalier Guy",
        "linked_target": "JG_P558",
        "hmc_vol_page": "VII, pp. 437-438",
        "letter_date": "1718-10-13",
        "offset_days": (date(1718, 10, 13) - TARGET_DATE).days,
        "in_hand_of_hugh_thomas": True,
        "unlinked_in_p734": True,
    },
]

VOL6_COLLISION_ENTRIES = [
    {"record_id": "V6_GWYNE", "cipher_name": "Gwyne", "plaintext": "Graham, senior", "initial_match": True, "accepted": False},
    {"record_id": "V6_GUY", "cipher_name": "Guy", "plaintext": "Gray (of Scotland)", "initial_match": True, "accepted": False},
    {"record_id": "V6_MURRAY", "cipher_name": "Anthony Murray", "plaintext": None, "initial_match": False, "accepted": False},
]

CORPUS_SWEEP_COUNTS = {
    "calendarofstuart01grea": {"chars": 2239973, "RG": 0, "AM": 0, "JG": 0, "CG": 0, "HT": 0, "Gwyne_pat": 2, "Guy_exact": 2},
    "calendarofstuart02grea": {"chars": 2286238, "RG": 0, "AM": 0, "JG": 0, "CG": 0, "HT": 6, "Gwyne_pat": 0, "Guy_exact": 0},
    "calendarofstuart03grea": {"chars": 2443979, "RG": 0, "AM": 0, "JG": 0, "CG": 0, "HT": 0, "Gwyne_pat": 0, "Guy_exact": 0},
    "calendarofstuart04grea": {"chars": 2299724, "RG": 0, "AM": 0, "JG": 0, "CG": 0, "HT": 2, "Gwyne_pat": 10, "Guy_exact": 0},
    "calendarofstuart05grea": {"chars": 2663091, "RG": 0, "AM": 0, "JG": 0, "CG": 0, "HT": 1, "Gwyne_pat": 0, "Guy_exact": 2},
    "calendarofstuart06grea": {"chars": 3018677, "RG": 0, "AM": 0, "JG": 0, "CG": 0, "HT": 5, "Gwyne_pat": 1, "Guy_exact": 8},
    "calendarofstuart07grea": {"chars": 2981997, "RG": 1, "AM": 2, "JG": 1, "CG": 1, "HT": 24, "Gwyne_pat": 2, "Guy_exact": 4},
    "completecollecti0016tbho": {"chars": 4125546, "RG": 0, "AM": 0, "JG": 0, "CG": 0, "HT": 7, "Gwyne_pat": 0, "Guy_exact": 0},
}


def run_stats() -> dict:
    # Check Vol VI initial-letter property deterministically
    vol6_initial_checks = []
    for e in VOL6_COLLISION_ENTRIES:
        if e["plaintext"] is not None:
            same = e["cipher_name"][0].upper() == e["plaintext"][0].upper()
            assert same == e["initial_match"], f"initial mismatch for {e['record_id']}"
        vol6_initial_checks.append(e["record_id"])

    return {
        "target_date_os": TARGET_DATE.isoformat(),
        "target_alias_count": len(TARGET_ALIASES),
        "resolved_count": 0,
        "new_unindexed_witness_count": len(NEW_WITNESSES),
        "witness_offsets_days": {w["record_id"]: w["offset_days"] for w in NEW_WITNESSES},
        "vol6_collision_count": len(VOL6_COLLISION_ENTRIES),
        "vol6_initial_letter_matches": sum(1 for e in VOL6_COLLISION_ENTRIES if e["initial_match"]),
        "vol6_accepted_count": sum(1 for e in VOL6_COLLISION_ENTRIES if e["accepted"]),
        "corpus_volumes_checked": len(CORPUS_SWEEP_COUNTS),
        "corpus_total_chars": sum(v["chars"] for v in CORPUS_SWEEP_COUNTS.values()),
        "corpus_hugh_thomas_hits": sum(v["HT"] for v in CORPUS_SWEEP_COUNTS.values()),
        "corpus_rg_hits": sum(v["RG"] for v in CORPUS_SWEEP_COUNTS.values()),
        "corpus_am_hits": sum(v["AM"] for v in CORPUS_SWEEP_COUNTS.values()),
        "corpus_jg_hits": sum(v["JG"] for v in CORPUS_SWEEP_COUNTS.values()),
        "corpus_cg_hits": sum(v["CG"] for v in CORPUS_SWEEP_COUNTS.values()),
        "state_trials_vol16_alias_hits": (
            CORPUS_SWEEP_COUNTS["completecollecti0016tbho"]["RG"]
            + CORPUS_SWEEP_COUNTS["completecollecti0016tbho"]["AM"]
            + CORPUS_SWEEP_COUNTS["completecollecti0016tbho"]["JG"]
            + CORPUS_SWEEP_COUNTS["completecollecti0016tbho"]["CG"]
            + CORPUS_SWEEP_COUNTS["completecollecti0016tbho"]["Gwyne_pat"]
            + CORPUS_SWEEP_COUNTS["completecollecti0016tbho"]["Guy_exact"]
        ),
        "ocr_quirks_noted": ["p.558: 11[-22] -> ll[-22]", "p.734: sent -> rsent"],
    }


if __name__ == "__main__":
    print(json.dumps(run_stats(), indent=2))
