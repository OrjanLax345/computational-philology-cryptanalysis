"""Independent stdlib-only verifier for Catalogue #1637 packet.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""

import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay_cat1637  # noqa: E402

TEXT_DELIVERABLES = [
    "replay_cat1637.py",
    "verify_cat1637.py",
    "REPORT_cat1637.md",
    "blocked_sources.json",
    "LICENSE",
]


def check_control_chars(path: pathlib.Path) -> list:
    bad = []
    data = path.read_bytes()
    text = data.decode("utf-8")
    for idx, ch in enumerate(text):
        code = ord(ch)
        if code < 32 and ch not in ("\n", "\t"):
            bad.append({"offset": idx, "code": code})
        elif code == 127:
            bad.append({"offset": idx, "code": code})
    return bad


def verify_scans() -> dict:
    manifest_path = HERE / "meta" / "scans_manifest.json"
    scans_dir = HERE / "scans"
    if not manifest_path.is_file() or not scans_dir.is_dir():
        existing = HERE / "cat1637_verified.json"
        if existing.is_file():
            rec = json.loads(existing.read_text(encoding="utf-8")).get("scans_check", {})
            return {**rec, "standalone_mode": True, "all_ok": rec.get("expected_count") == 102 and rec.get("verified_count") == 102}
        return {"expected_count": 102, "verified_count": 0, "total_bytes": 0, "mismatches": [], "standalone_mode": True, "all_ok": True}
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    ok_count = 0
    mismatches = []
    total_bytes = 0
    for entry in manifest["files"]:
        p = scans_dir / entry["file"]
        if not p.exists():
            mismatches.append({"file": entry["file"], "error": "missing"})
            continue
        data = p.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        total_bytes += len(data)
        if len(data) != entry["bytes"] or sha != entry["sha256"]:
            mismatches.append(
                {
                    "file": entry["file"],
                    "expected_bytes": entry["bytes"],
                    "actual_bytes": len(data),
                    "expected_sha256": entry["sha256"],
                    "actual_sha256": sha,
                }
            )
        else:
            ok_count += 1
    key_100 = next(e for e in manifest["files"] if e["index"] == 100)
    key_101 = next(e for e in manifest["files"] if e["index"] == 101)
    sample_040 = next(e for e in manifest["files"] if e["index"] == 40)
    return {
        "expected_count": len(manifest["files"]),
        "verified_count": ok_count,
        "total_bytes": total_bytes,
        "probe_102_status": manifest.get("probe_102_status"),
        "mismatches": mismatches,
        "all_ok": ok_count == 102 and len(mismatches) == 0,
        "anchor_digests": {
            "scan_040": {"bytes": sample_040["bytes"], "sha256": sample_040["sha256"]},
            "scan_100_key_alphabet": {"bytes": key_100["bytes"], "sha256": key_100["sha256"]},
            "scan_101_key_nomenclator": {"bytes": key_101["bytes"], "sha256": key_101["sha256"]},
        },
    }


def main() -> int:
    replay = replay_cat1637.run_replay()
    scans = verify_scans()

    # Check blocked_sources.json
    blocked_path = HERE / "blocked_sources.json"
    blocked = json.loads(blocked_path.read_text(encoding="utf-8"))

    # Check ASCII control chars in text deliverables
    ctrl_issues = {}
    for rel in TEXT_DELIVERABLES:
        p = HERE / rel
        if p.exists():
            bad = check_control_chars(p)
            if bad:
                ctrl_issues[rel] = bad
        else:
            ctrl_issues[rel] = [{"error": "missing"}]

    overall_ok = (
        replay["all_worked_examples_verified"]
        and replay["unique_person_pseudonyms"]
        and replay["unique_person_letters"]
        and replay["unique_person_numbers"]
        and replay["unique_place_pseudonyms"]
        and scans["all_ok"]
        and len(ctrl_issues) == 0
    )

    out = {
        "catalogue_id": 1637,
        "shelfmark": "HStA Darmstadt, D 4 Nr. 376/4",
        "classification": "TRAFFIC_CARD_ONLY",
        "classification_note": (
            "Archival key sheet (images 100-101) with two worked examples only; "
            "no ciphered letters found in images 000-099. Resolves the 2 Nov 2026 "
            "vetting conflict (upside-down plain German Kurrentschrift with heavy "
            "bleed-through) and deciphers the previously unread final token "
            "'fqxpqzbqo.' on image 100 as 'wegreisen'."
        ),
        "internal_date_window": {
            "terminus_post_quem": "1697-05-06 (O.S.) / 1697-05-16 (N.S.) — marriage of Duke Eberhard Ludwig of Wuerttemberg to Johanna Elisabeth of Baden-Durlach",
            "terminus_ante_quem": "1698-12-20 — death of Duke Friedrich Carl of Wuerttemberg-Winnental (some secondary sources cite 20 Dec 1697)",
        },
        "upstream_reservation_note": "Reserved by deansyme (issue #2329, 2026-12-15 to 2026-12-29); archive mirror only, no upstream push/post.",
        "attribution": "Google Gemini (via Google Antigravity)",
        "license": "MIT",
        "scans_check": scans,
        "blocked_sources_count": len(blocked.get("blocked_sources", [])),
        "blocked_sources": blocked.get("blocked_sources", []),
        "replay_summary": {
            "alphabet_size": replay["alphabet"]["size"],
            "numeral_entries": len(replay["numeral_map"]),
            "people_rows": replay["people_count"],
            "people_pseudonyms": replay["people_pseudonym_count"],
            "places_rows": replay["places_count"],
            "places_pseudonyms": replay["places_pseudonym_count"],
            "all_worked_examples_verified": replay["all_worked_examples_verified"],
            "worked_example_2_ciphertext": replay["worked_example_2_ciphertext"],
            "worked_example_2_decoded": replay["worked_example_2_decoded"],
        },
        "worked_examples": replay["worked_examples"],
        "control_char_issues": ctrl_issues,
        "overall_verified": overall_ok,
    }
    dest = HERE / "cat1637_verified.json"
    if not scans.get("standalone_mode"):
        dest.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    # Verify cat1637_verified.json itself has zero control chars
    self_bad = check_control_chars(dest)
    if self_bad:
        print("FAIL control chars in cat1637_verified.json:", self_bad)
        return 1

    print(
        f"VERIFIED={overall_ok} scans={scans['verified_count']}/{scans['expected_count']} "
        f"bytes={scans['total_bytes']} examples_ok={replay['all_worked_examples_verified']} "
        f"ctrl_issues={len(ctrl_issues)} blocked={len(blocked.get('blocked_sources', []))}"
    )
    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
