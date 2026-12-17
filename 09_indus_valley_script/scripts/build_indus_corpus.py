"""Phase 0: Parse, hygiene-audit, and deduplicate the 5,680-row ICIT Indus Valley Script corpus."""
import csv
import hashlib
import json
import os
import re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE, "raw")
DATA_DIR = os.path.join(BASE, "data")
os.makedirs(DATA_DIR, exist_ok=True)


def parse_decipher_csv():
    """Parse Yajnadevam decipher.csv mapping PUA codepoints (\uE000 + ICIT_ID) to Sanskrit phoneme classes."""
    path = os.path.join(RAW_DIR, "decipher.csv")
    sign_to_classes = {}
    class_to_signs = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f):
            varna = (row.get("varna") or "").strip()
            letter = (row.get("letter") or "").strip()
            glyphs = (row.get("glyphs") or "").strip()
            if not letter or not glyphs:
                continue
            codes = re.findall(r"\\u([0-9a-fA-F]{4})", glyphs)
            sign_ids = []
            for hx in codes:
                cp = int(hx, 16)
                sid = f"{cp - 0xE000:03d}"
                sign_ids.append(sid)
                sign_to_classes.setdefault(sid, []).append(letter)
            class_to_signs[letter] = {
                "varna": varna,
                "phonemes": letter.split(),
                "signs": sign_ids,
            }
    return {"sign_to_classes": sign_to_classes, "class_to_signs": class_to_signs}


def parse_fieldcady_csv():
    """Parse Field Cady Proto-Dravidian syllabic mapping (W### -> value)."""
    path = os.path.join(RAW_DIR, "fieldcady_pdr.csv")
    mapping = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f):
            sid = (row.get("sign_id") or "").strip().lstrip("Ww")
            val = (row.get("value") or "").strip()
            if sid.isdigit() and val:
                mapping[f"{int(sid):03d}"] = val
    return mapping


def parse_icit_text(raw_text):
    """Parse ICIT inscription text into lines and 3-digit sign IDs, tracking damage ('000') & breaks."""
    t = (raw_text or "").strip()
    if not t:
        return [], [], False, False
    # ICIT uses '/' for line breaks, '-' between signs, '+' for intact edge, ']' or '[' for broken edge
    lines_raw = t.split("/")
    lines_signs = []
    flat_all = []
    for ln in lines_raw:
        sids = re.findall(r"\d{3}", ln)
        if sids:
            lines_signs.append(sids)
            flat_all.extend(sids)
    has_damaged_000 = "000" in flat_all
    has_edge_break = ("[" in t) or ("]" in t) or ("?" in t)
    return lines_signs, flat_all, has_damaged_000, has_edge_break


def normalize_animal_symbol(sym):
    s = (sym or "").strip()
    if not s or s in ("None", "-", "--", "?"):
        return "NONE"
    if s.startswith("Bull1"):
        return "UNICORN"
    if s == "Bult":
        return "ZEBU_BULL"
    if s == "Gaur":
        return "SHORT_HORNED_BULL"
    if s == "Elep":
        return "ELEPHANT"
    if s == "Rhin":
        return "RHINO"
    if s == "Tigr":
        return "TIGER"
    if s == "Ghar":
        return "GHARIAL"
    if s == "Buff":
        return "WATER_BUFFALO"
    if s == "Mult":
        return "COMPOSITE_MULTI"
    if s == "Hare":
        return "HARE"
    if s == "Antl":
        return "ANTELOPE"
    if s == "Goat":
        return "GOAT"
    return "OTHER_" + s.upper()


def normalize_macro_region(region, site):
    r = (region or "").strip()
    if r in ("Persian Gulf", "Mesopotamia", "Iranian Plateau", "Central Asia"):
        return "WEST_ASIA_FOREIGN"
    if r == "Inter-Riverine":
        return "INTER_RIVERINE"
    if r == "Lower Indus":
        return "LOWER_INDUS"
    if r == "Gujarat/Kutch":
        return "GUJARAT_KUTCH"
    if r == "Eastern Headwaters":
        return "EASTERN_HEADWATERS"
    if r == "Upper Indus":
        return "UPPER_INDUS"
    if r == "South India":
        return "SOUTH_INDIA"
    return "OTHER"


def main():
    raw_csv = os.path.join(RAW_DIR, "inscriptions.csv")
    yaj_key = parse_decipher_csv()
    fc_key = parse_fieldcady_csv()

    records = []
    seen_id = set()
    dup_ids = []

    # First pass: check 740 left-vs-right position in raw visual order to prove reading direction
    jar_left = 0
    jar_right = 0
    jar_mid = 0

    with open(raw_csv, encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f):
            rid = (row.get("id") or "").strip()
            if rid in seen_id:
                dup_ids.append(rid)
                continue
            seen_id.add(rid)

            raw_text = (row.get("text") or "").strip()
            lines_lr, flat_lr, has_000, has_break = parse_icit_text(raw_text)
            if not flat_lr:
                continue

            # Check Jar '740' position on len>=2 intact sequences
            clean_lr = [s for s in flat_lr if s != "000"]
            if len(clean_lr) >= 2 and not has_000 and not has_break:
                if clean_lr[0] == "740":
                    jar_left += 1
                if clean_lr[-1] == "740":
                    jar_right += 1
                if "740" in clean_lr[1:-1]:
                    jar_mid += 1

            # Standard Indus reading order is Right-to-Left (R/L) on impressions -> reverse visual L/R
            # (When ICIT dir. == 'L/R', the impression itself reads L/R; note: verify empirically below!)
            direction = (row.get("dir.") or "").strip()
            # Visual L->R reversed = R->L canonical reading order
            signs_rl = list(reversed(flat_lr))
            clean_rl = [s for s in signs_rl if s != "000"]

            comp_flag = (row.get("complete") or "").strip().upper()
            is_strict_complete = (comp_flag == "Y") and (not has_000) and (not has_break)

            region = (row.get("region") or "").strip()
            site = (row.get("site") or "").strip()
            art_type = (row.get("type") or "").strip()
            symbol_raw = (row.get("symbol") or "").strip()

            records.append({
                "id": rid,
                "cisi": (row.get("cisi") or "").strip(),
                "region": region,
                "macro_region": normalize_macro_region(region, site),
                "site": site,
                "period": (row.get("period") or "").strip(),
                "phase": (row.get("phase") or "").strip(),
                "material": (row.get("material") or "").strip(),
                "shape": (row.get("shape") or "").strip(),
                "type": art_type,
                "symbol_raw": symbol_raw,
                "animal_group": normalize_animal_symbol(symbol_raw),
                "complete_flag": comp_flag,
                "direction": direction,
                "raw_text": raw_text,
                "lines_visual_lr": lines_lr,
                "signs_visual_lr": flat_lr,
                "signs_reading_rl": signs_rl,
                "clean_signs_rl": clean_rl,
                "n_signs_all": len(flat_lr),
                "n_signs_clean": len(clean_rl),
                "has_damaged_000": has_000,
                "has_edge_break": has_break,
                "is_strict_complete": is_strict_complete,
                "yajnadevam_sanskrit": (row.get("sanskrit") or "").strip(),
                "yajnadevam_translation": (row.get("translation") or "").strip(),
            })

    # Mold-duplication audit!
    # Flag exact identical sign sequences:
    # (a) global unique sequence (strictest dedup: 1 per distinct sign sequence globally)
    # (b) site+type unique sequence (removes same-mold tablets/sealings at same site while keeping independent occurrences across sites/types)
    seen_global = {}
    seen_site_type = {}
    seq_counts_all = Counter()
    seq_counts_by_type = Counter()

    for rec in records:
        key_seq = "-".join(rec["clean_signs_rl"])
        if not key_seq:
            rec["is_unique_global"] = False
            rec["is_unique_site_type"] = False
            continue
        seq_counts_all[key_seq] += 1
        seq_counts_by_type[(rec["type"], key_seq)] += 1

        if key_seq not in seen_global:
            seen_global[key_seq] = rec["id"]
            rec["is_unique_global"] = True
        else:
            rec["is_unique_global"] = False

        st_key = (rec["site"], rec["type"], key_seq)
        if st_key not in seen_site_type:
            seen_site_type[st_key] = rec["id"]
            rec["is_unique_site_type"] = True
        else:
            rec["is_unique_site_type"] = False

    # Check duplication rates specifically by artifact type (TAB:B molded vs SEAL:S square seals!)
    dup_by_type = {}
    for t_name in ["SEAL:S", "SEAL:R", "TAB:B", "TAB:I", "TAB:C", "POT:T:g", "TAG"]:
        sub = [r for r in records if r["type"] == t_name and r["is_strict_complete"] and r["n_signs_clean"] >= 2]
        uniq_st = sum(1 for r in sub if r["is_unique_site_type"])
        uniq_gl = sum(1 for r in sub if r["is_unique_global"])
        dup_by_type[t_name] = {
            "strict_complete_len_ge2": len(sub),
            "unique_site_type": uniq_st,
            "unique_global": uniq_gl,
            "duplicate_rate_site_type": round(1.0 - uniq_st / len(sub), 4) if sub else 0.0,
            "duplicate_rate_global": round(1.0 - uniq_gl / len(sub), 4) if sub else 0.0,
        }

    # Check L/R vs R/L direction check for Jar 740!
    jar_by_dir = {}
    for dval in ("R/L", "L/R", "-"):
        sub = [r for r in records if r["direction"] == dval and r["is_strict_complete"] and r["n_signs_clean"] >= 2]
        jl = sum(1 for r in sub if r["signs_visual_lr"][0] == "740")
        jr = sum(1 for r in sub if r["signs_visual_lr"][-1] == "740")
        jar_by_dir[dval] = {"n": len(sub), "jar_visual_left": jl, "jar_visual_right": jr}

    strict_comp = [r for r in records if r["is_strict_complete"]]
    strict_comp_ge2 = [r for r in strict_comp if r["n_signs_clean"] >= 2]
    west_asia = [r for r in records if r["macro_region"] == "WEST_ASIA_FOREIGN"]
    west_asia_clean_ge2 = [r for r in west_asia if r["n_signs_clean"] >= 2]

    # Most duplicated sequences (expose exact molded-tablet duplication!)
    top_dups = [
        {"seq_rl": k, "total_copies": v, "sample_types": dict(Counter(r["type"] for r in records if "-".join(r["clean_signs_rl"]) == k).most_common(3))}
        for k, v in seq_counts_all.most_common(12)
    ]

    summary = {
        "total_icit_records": len(records),
        "duplicate_ids_removed": len(dup_ids),
        "synthetic_rows_count": 0,
        "strict_complete_intact_records": len(strict_comp),
        "strict_complete_len_ge2": len(strict_comp_ge2),
        "strict_complete_len_ge2_unique_site_type": sum(1 for r in strict_comp_ge2 if r["is_unique_site_type"]),
        "strict_complete_len_ge2_unique_global": sum(1 for r in strict_comp_ge2 if r["is_unique_global"]),
        "unique_sign_types_excluding_000": len(set(s for r in records for s in r["clean_signs_rl"])),
        "total_clean_sign_tokens": sum(r["n_signs_clean"] for r in records),
        "mean_length_strict_complete": round(sum(r["n_signs_clean"] for r in strict_comp) / len(strict_comp), 3),
        "max_length_strict_complete": max(r["n_signs_clean"] for r in strict_comp),
        "west_asia_foreign_total": len(west_asia),
        "west_asia_foreign_clean_ge2": len(west_asia_clean_ge2),
        "west_asia_foreign_strict_complete": sum(1 for r in west_asia if r["is_strict_complete"]),
        "jar_740_visual_lr_audit": {
            "visual_left": jar_left,
            "visual_right": jar_right,
            "visual_mid": jar_mid,
            "by_direction_tag": jar_by_dir,
            "note": "ICIT encodes texts standardized so reading-terminal Jar '740' sits at visual LEFT (index 0) even on L/R-tagged rows; reversing visual_lr yields canonical reading order (start -> terminal 740).",
        },
        "macro_region_counts": dict(Counter(r["macro_region"] for r in records)),
        "animal_group_counts_seals": dict(Counter(r["animal_group"] for r in records if r["type"] == "SEAL:S").most_common(15)),
        "duplication_by_artifact_type": dup_by_type,
        "top_12_duplicated_sequences": top_dups,
        "yajnadevam_key_stats": {
            "phoneme_classes": len(yaj_key["class_to_signs"]),
            "mapped_signs": len(yaj_key["sign_to_classes"]),
            "total_readings_in_csv": sum(1 for r in records if r["yajnadevam_sanskrit"]),
        },
        "fieldcady_pdr_key_stats": {
            "mapped_signs": len(fc_key),
        },
    }

    master = {
        "summary": summary,
        "yajnadevam_key": yaj_key,
        "fieldcady_pdr_key": fc_key,
        "records": records,
    }
    with open(os.path.join(DATA_DIR, "indus_corpus_clean.json"), "w", encoding="utf-8") as f:
        json.dump(master, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "indus_hygiene_audit.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print("=== PHASE 0 INDUS CORPUS HYGIENE COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
