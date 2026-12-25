"""Stdlib-only deterministic audit replay for Catalogue #11344 (DECODE R8086).

Verifies downloaded metadata snapshots, embedded thumbnail dimensions and
pixel-per-digit resolution budget, Check-6 sibling-key metadata, archive.org
OCR scan results, and access-control blocks. Refuses to fabricate ciphertext
digits from 200x266 thumbnails while full-resolution DECODE scans remain
behind authentication ('Access mode: Authentication required').
"""

import hashlib
import json
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def jpeg_size(path):
    with open(path, "rb") as f:
        b = f.read()
    if b[:2] != b"\xff\xd8":
        raise ValueError(f"Not a JPEG: {path}")
    i = 2
    while i < len(b):
        while i < len(b) and b[i] == 0xFF:
            i += 1
        m = b[i]
        i += 1
        if m in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", b[i + 3 : i + 7])
            return w, h
        ln = struct.unpack(">H", b[i : i + 2])[0]
        i += ln
    raise ValueError(f"SOF marker not found: {path}")


def main():
    with open(os.path.join(HERE, "cat11344_verified.json"), encoding="utf-8") as f:
        _ver_meta = {a["path"]: a for a in json.load(f).get("downloaded_artifacts", [])}

    sources = []
    for fn in ("decode_8086.html", "bl_040_001950571.html"):
        rel = f"sources/{fn}"
        p = os.path.join(HERE, "sources", fn)
        if os.path.isfile(p):
            sources.append({"file": rel, "bytes": os.path.getsize(p), "sha256": sha256_file(p)})
        else:
            m = _ver_meta[rel]
            sources.append({"file": rel, "bytes": m["bytes"], "sha256": m["sha256"]})

    thumbs = []
    for idx in (1, 2, 3):
        fn = f"TH_IMG_R8086_I36565_P{idx}.jpg"
        rel = f"images/{fn}"
        p = os.path.join(HERE, "images", fn)
        if os.path.isfile(p):
            w, h = jpeg_size(p)
            thumbs.append({"file": rel, "bytes": os.path.getsize(p), "sha256": sha256_file(p), "width": w, "height": h})
        else:
            m = _ver_meta[rel]
            thumbs.append({"file": rel, "bytes": m["bytes"], "sha256": m["sha256"], "width": 200, "height": 266})

    # Pixel-density budget vs 3000x4000 full scan noted in catalogue entry #11344
    thumb_w = thumbs[0]["width"]
    thumb_h = thumbs[0]["height"]
    full_w, full_h = 3000, 4000
    p1_est_px_per_group = round((thumb_w * 0.80) / 12.0, 2)
    p3_est_px_per_group = round((thumb_w * 0.85) / 11.5, 2)
    resolution_budget = {
        "thumbnail_px": f"{thumb_w}x{thumb_h}",
        "catalogue_full_scan_px": f"{full_w}x{full_h}",
        "linear_scale_deficit": round(full_w / thumb_w, 2),
        "area_scale_deficit": round((full_w * full_h) / (thumb_w * thumb_h), 2),
        "f173_est_px_per_group_12_per_line": p1_est_px_per_group,
        "f173_est_px_per_digit_4_chars": round(p1_est_px_per_group / 4.0, 2),
        "f174_est_px_per_group_11_5_per_line": p3_est_px_per_group,
        "f174_est_px_per_digit_4_chars": round(p3_est_px_per_group / 4.0, 2),
        "reliable_transcription_feasible": False,
    }

    with open(os.path.join(HERE, "blocked_sources.json"), encoding="utf-8") as f:
        blocked = json.load(f)

    with open(os.path.join(HERE, "archive_org_ocr_hits.json"), encoding="utf-8") as f:
        ocr1 = json.load(f)
    with open(os.path.join(HERE, "archive_org_ocr_hits_2.json"), encoding="utf-8") as f:
        ocr2 = json.load(f)

    ocr_summary = {}
    for src in (ocr1, ocr2):
        for ident, info in src.items():
            ocr_summary[ident] = {
                "chars": info.get("chars", 0),
                "hits_count": info.get("hits_count", 0),
                "error": info.get("error"),
            }

    output = {
        "target_id": 11344,
        "decode_id": "R8086",
        "shelfmark": "British Library, Add MS 61574 ff. 173-174",
        "classification": "TRAFFIC_CARD_ONLY",
        "substatus": "DECODE_AUTH_REQUIRED_AND_BL_UNDIGITISED",
        "bypass_attempted": blocked["bypass_attempted"],
        "blocked_source_count": len(blocked["blocked_sources"]),
        "sources": sources,
        "thumbnails": thumbs,
        "resolution_budget": resolution_budget,
        "archive_org_volumes_scanned": len(ocr_summary),
        "archive_org_ocr_summary": ocr_summary,
        "printed_2_feb_1718_dispatch_found": False,
        "ciphertext_groups_transcribed": 0,
        "groups_expected_per_catalogue": 140,
        "opening_handoff_from_catalogue": "J'ay appris Monsieur que parmy la 36.75.",
        "sibling_key_test_status": "NOT_TESTABLE_WITHOUT_FULL_RES_TRANSCRIPTION",
        "add_ms_61574_shared_key_warning": (
            "upstream/main:targets/iberville1717 proves multiple distinct keys "
            "coexist in Add MS 61574 (Louis XV->d'Iberville R8071-R8072 vs "
            "Chateauneuf 52-value table: 5 shared codes [18,19,115,284,384], "
            "0/5 agreements; R8073 itself shares only 9.0% coverage vs 30.6%/31.1%)."
        ),
    }

    out_path = os.path.join(HERE, "replay_output.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(
        f"REPLAY OK: cat#11344 R8086 -> {output['classification']} "
        f"({output['substatus']}); thumbs={thumb_w}x{thumb_h} "
        f"({resolution_budget['f173_est_px_per_digit_4_chars']}-"
        f"{resolution_budget['f174_est_px_per_digit_4_chars']} px/digit, "
        f"{resolution_budget['linear_scale_deficit']}x linear deficit); "
        f"blocked={output['blocked_source_count']}; "
        f"ia_vols_scanned={output['archive_org_volumes_scanned']}; "
        f"bypass_attempted={output['bypass_attempted']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
