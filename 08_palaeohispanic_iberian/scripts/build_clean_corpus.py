"""Phase 0: Build deduplicated, hygiene-audited Palaeohispanic master corpus (Iberian, Celtiberian, Tartessian, Lusitanian)."""
import csv
import hashlib
import json
import os
import re
import unicodedata
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE, "raw")
DATA_DIR = os.path.join(BASE, "data")
os.makedirs(DATA_DIR, exist_ok=True)


def strip_combining_marks_keep_r_s(s):
    """Preserve Iberian r/ŕ and s/ś distinctions while removing sub-dots (damaged letter marks like ḳ)."""
    # Normalize to NFD, keep acute accent ONLY on r/s/R/S, drop underdots/macrons/etc.
    out = []
    nfd = unicodedata.normalize("NFD", s)
    i = 0
    while i < len(nfd):
        ch = nfd[i]
        # collect combining chars
        comb = []
        j = i + 1
        while j < len(nfd) and unicodedata.category(nfd[j]) == "Mn":
            comb.append(nfd[j])
            j += 1
        if ch in ("r", "R", "s", "S") and "\u0301" in comb:
            out.append(unicodedata.normalize("NFC", ch + "\u0301"))
        else:
            out.append(ch)
        i = j
    return "".join(out)


def ascii_fold_iberian(s):
    """Fold ŕ->r, ś->s, Greek/specials to lowercase ASCII for cross-language comparison."""
    s = strip_combining_marks_keep_r_s(s).lower()
    s = s.replace("ŕ", "r").replace("ś", "s").replace("ḿ", "m").replace("ń", "n")
    s = s.replace("ñ", "n").replace("ç", "s").replace("φ", "p").replace("θ", "t")
    return s


def tokenize_iberian(raw_text):
    """Extract clean tokens and completeness flags from a Hesperia transcription string."""
    if not raw_text:
        return [], []
    t = strip_combining_marks_keep_r_s(raw_text)
    # Remove editorial notes like 'vid. comentario...'
    if "vid." in t.lower() or "comentario" in t.lower():
        return [], []
    # Replace editorial brackets with sentinel markers so we know if a token is damaged
    # First mark lacunae [---], [...], [1-2], etc.
    t = re.sub(r"\[[^\]]*\]", " §LAC§ ", t)
    t = re.sub(r"------\??", " §LAC§ ", t)
    # Remove uncertainty parentheses (a) -> a, angle brackets <a > -> a, braces {a} -> ''
    t = re.sub(r"\{[^}]*\}", "", t)
    t = t.replace("<", "").replace(">", "").replace("(", "").replace(")", "")
    # Remove line-break hyphens joining words across lines: "iunsti- r" or "iunsti-\nr"
    t = re.sub(r"-\s+", "", t)
    # Split on Iberian word dividers (: ⋮ · . / | whitespace newlines , ;)
    raw_parts = re.split(r"[:⋮·•.,;/|\s\n\r]+", t)
    tokens_all = []
    tokens_complete = []
    for idx, part in enumerate(raw_parts):
        if not part or part == "§LAC§":
            continue
        # Keep only letters (incl. ŕ, ś, Greek letters if Greco-Iberian)
        cleaned = re.sub(r"[^a-zA-ZŕśŔŚα-ωΑ-Ωά-ώΆ-Ώ]", "", part).lower()
        if not cleaned:
            continue
        # Check if part itself had damage markers (+, ?, -) or adjacent to §LAC§
        damaged = any(c in part for c in ("+", "?", "-"))
        if idx > 0 and raw_parts[idx - 1] == "§LAC§":
            damaged = True
        if idx + 1 < len(raw_parts) and raw_parts[idx + 1] == "§LAC§":
            damaged = True
        tokens_all.append(cleaned)
        if not damaged:
            tokens_complete.append(cleaned)
    return tokens_all, tokens_complete


def classify_hesperia_group(signary, ref_mlh, source_file):
    s = (signary or "").upper().strip()
    if "GRECOIBERICO" in s:
        return "IBERIAN_GRECOIBERICO"
    if "MERIDIONAL" in s:
        return "IBERIAN_MERIDIONAL"
    if "LEVANTINO" in s and "CELTIBERICO" not in s:
        return "IBERIAN_LEVANTINO"
    if "CELTIBERICO" in s or "CELTIBÉRICO" in s or (ref_mlh or "").startswith("K."):
        return "CELTIBERIAN"
    if "LATINO" in s:
        return "OTHER_LATIN_SCRIPT"
    if "GRIEGO" in s:
        return "OTHER_GREEK_SCRIPT"
    return "IBERIAN_OTHER" if source_file == "iberian" else "OTHER"


def parse_hesperia_csv():
    path = os.path.join(RAW_DIR, "palaeohispanic_dataset.csv")
    # Also load raw CSVs to check exact source lineage
    ib_refs = set()
    with open(os.path.join(RAW_DIR, "iberian_raw.csv"), encoding="utf-8", errors="replace") as f:
        for r in csv.DictReader(f, delimiter=";"):
            ib_refs.add(r.get("refHesperia", "").strip())
    ce_refs = set()
    with open(os.path.join(RAW_DIR, "celtiberian_raw.csv"), encoding="utf-8", errors="replace") as f:
        for r in csv.DictReader(f, delimiter=";"):
            ce_refs.add(r.get("refHesperia", "").strip())

    records = []
    seen_ref = set()
    seen_hash = {}
    dup_by_ref = []
    dup_by_text = []
    forgeries_purged = []

    with open(path, encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f):
            ref_h = (row.get("refHesperia") or "").strip()
            ref_m = (row.get("refMLH") or "").strip()
            raw_text = (row.get("text") or "").strip()
            site_s = (row.get("site") or "").strip()
            if "falsa" in (ref_h + " " + ref_m + " " + site_s).lower():
                forgeries_purged.append(ref_h)
                continue
            if ref_h in seen_ref:
                dup_by_ref.append(ref_h)
                continue
            seen_ref.add(ref_h)

            src_tag = "celtiberian" if ref_h in ce_refs and ref_h not in ib_refs else "iberian"
            group = classify_hesperia_group(row.get("signary", ""), ref_m, src_tag)
            toks_all, toks_complete = tokenize_iberian(raw_text)

            norm_str = " ".join(toks_all)
            h = hashlib.sha256((group + "|" + norm_str).encode("utf-8")).hexdigest()[:16] if len(norm_str) >= 12 else None
            is_text_dup = False
            if h and h in seen_hash:
                dup_by_text.append((ref_h, seen_hash[h], norm_str[:60]))
                is_text_dup = True
            elif h:
                seen_hash[h] = ref_h

            def to_float(v):
                try:
                    return float(v) if v not in ("", None, "nan", "NaN") else None
                except Exception:
                    return None

            rec = {
                "id": ref_h,
                "refMLH": ref_m,
                "corpus": "HESPERIA",
                "group": group,
                "site": (row.get("site") or "").strip(),
                "municipality": (row.get("municipality") or "").strip(),
                "province": (row.get("province") or "").strip(),
                "material": (row.get("material") or "").strip().upper(),
                "medium": (row.get("medium") or "").strip().upper(),
                "writing_direction": (row.get("writing_direction") or "").strip().upper(),
                "technique": (row.get("technique") or "").strip().upper(),
                "signary": (row.get("signary") or "").strip().upper(),
                "dual_system": (row.get("dual_system") or "").strip().upper(),
                "separators": (row.get("separators") or "").strip().upper(),
                "dating_str": (row.get("dating") or "").strip(),
                "dating_min": to_float(row.get("dating_min")),
                "dating_max": to_float(row.get("dating_max")),
                "dating_mean": to_float(row.get("dating_mean")),
                "lat": to_float(row.get("municipality_latitude")) or to_float(row.get("province_latitude")),
                "lon": to_float(row.get("municipality_longitude")) or to_float(row.get("province_longitude")),
                "raw_text": raw_text,
                "tokens_all": toks_all,
                "tokens_complete": toks_complete,
                "char_len": sum(len(t) for t in toks_all),
                "is_long_duplicate": is_text_dup,
            }
            records.append(rec)

    return records, {
        "total_rows_read": len(records) + len(dup_by_ref) + len(forgeries_purged),
        "forgeries_purged_count": len(forgeries_purged),
        "forgeries_purged": forgeries_purged,
        "unique_ref_records": len(records),
        "dup_by_ref": dup_by_ref,
        "long_text_duplicates_flagged": dup_by_text,
    }


def collapse_tartessian_redundant_vowels(s):
    """Collapse Southwestern script homorganic redundant vowels after stops: baa->ba, koo->ko, tee->te, etc."""
    # In Tartessian epigraphy, syllabograms for stops (b, p, t, d, k, g) are typically followed by a redundant
    # matching vowel (e.g. baa, bee, bii, boo, buu, taa, tee, tii, too, tuu, kaa, kee, kii, koo, kuu).
    # Also collapse doubled vowels generally when immediately following a stop.
    return re.sub(r"([bptdkg])([aeiou])\2+", r"\1\2", s)


def parse_aemap_tartessian():
    path = os.path.join(RAW_DIR, "aemap_tartessian_raw.json")
    raw_sites = json.load(open(path, encoding="utf-8"))
    inscriptions = []
    seen_hashes = {}
    dups = []
    excluded_non_tartessian = []

    for site in raw_sites:
        vtxt = site.get("raw_text_view", "")
        # Each individual inscription inside a site view has a block:
        # Name <text (possibly multi-line until 'Script')>
        # Script <script>
        # Reference <ref>
        # Language <lang>
        blocks = re.findall(
            r"Name\s*\n(.*?)\nScript\s*\n([^\n]+)\nReference\s*\n([^\n]+)\nLanguage\s*\n([^\n]+)",
            vtxt,
            re.S,
        )
        # Fallback for single-line "Name ... Script ... Reference ... Language ..."
        if not blocks:
            blocks = re.findall(
                r"Name\s+([^\n]+)\nScript\s+([^\n]+)\nReference\s+([^\n]+)\nLanguage\s+([^\n]+)",
                vtxt,
            )
        for bi, (name_txt, script_txt, ref_txt, lang_txt) in enumerate(blocks, 1):
            raw_ins = re.sub(r"\s+", " ", name_txt).strip()
            # Only keep genuine Tartessian script items (exclude Celtiberian mixed into AEMAP Palaeohispanic facet)
            if "tartessian" not in script_txt.lower() or "celtiberian" in (script_txt + " " + lang_txt).lower():
                excluded_non_tartessian.append((site["aemap_id"], ref_txt.strip(), script_txt.strip()))
                continue
            # Clean raw text into tokens (preserving Koch's segmentation) AND scriptio continua (no spaces)
            norm = strip_combining_marks_keep_r_s(raw_ins).lower()
            # Replace lacunae / editorial brackets
            norm_no_lac = re.sub(r"\[[^\]]*\]", " ", norm)
            norm_no_lac = norm_no_lac.replace("(", "").replace(")", "").replace("|", " ").replace("·", " ").replace("‑", "-").replace("-", " ")
            # Keep letters incl ŕ, ś
            toks_koch = [re.sub(r"[^a-zŕś]", "", w) for w in re.split(r"[\s.:;,/?]+", norm_no_lac)]
            toks_koch = [w for w in toks_koch if w]
            continua = "".join(toks_koch)
            if len(continua) < 3:
                continue
            collapsed_continua = collapse_tartessian_redundant_vowels(ascii_fold_iberian(continua))
            collapsed_toks_koch = [collapse_tartessian_redundant_vowels(ascii_fold_iberian(w)) for w in toks_koch]

            h = hashlib.sha256(continua.encode("utf-8")).hexdigest()[:16]
            if h in seen_hashes:
                dups.append((site["aemap_id"], ref_txt.strip(), seen_hashes[h]))
                continue
            seen_hashes[h] = f"AEMAP_{site['aemap_id']}_{bi}"

            j_m = re.search(r"\bJ\.\d+\.\d+[a-z]?\b", ref_txt + " " + vtxt)
            inscriptions.append({
                "id": f"AEMAP_{site['aemap_id']}_{bi}",
                "aemap_id": site["aemap_id"],
                "refMLH": j_m.group(0) if j_m else ref_txt.strip()[:40],
                "reference_raw": ref_txt.strip(),
                "corpus": "AEMAP_TARTESSIAN",
                "group": "TARTESSIAN_SW",
                "site": site["site_name"],
                "lat": site["lat"],
                "lon": site["lon"],
                "script": script_txt.strip(),
                "koch_language_label": lang_txt.strip(),
                "raw_text": raw_ins,
                "tokens_koch_segmented": toks_koch,
                "tokens_koch_collapsed": collapsed_toks_koch,
                "scriptio_continua": continua,
                "scriptio_continua_collapsed": collapsed_continua,
                "char_len": len(continua),
            })

    return inscriptions, {
        "aemap_sites_read": len(raw_sites),
        "unique_tartessian_inscriptions": len(inscriptions),
        "excluded_non_tartessian_celtiberian": len(excluded_non_tartessian),
        "duplicates_removed": len(dups),
        "koch_label_counts": dict(Counter(x["koch_language_label"] for x in inscriptions)),
    }


def parse_hesperia_lusitanian():
    path = os.path.join(RAW_DIR, "hesperia_lusitanian_raw.json")
    raw_recs = json.load(open(path, encoding="utf-8"))
    out = []
    seen = set()
    for r in raw_recs:
        ref_h = r.get("refHesperia", "").strip()
        if ref_h in seen:
            continue
        seen.add(ref_h)
        raw_t = r.get("raw_text", "")
        toks_all, toks_comp = tokenize_iberian(raw_t)
        if not toks_all:
            continue
        out.append({
            "id": ref_h,
            "refMLH": r.get("refMLH", ""),
            "corpus": "HESPERIA_LUSITANIAN",
            "group": "LUSITANIAN",
            "site": r.get("site", ""),
            "raw_text": raw_t,
            "tokens_all": toks_all,
            "tokens_complete": toks_comp,
            "char_len": sum(len(t) for t in toks_all),
        })
    return out


def main():
    hesp_recs, hesp_audit = parse_hesperia_csv()
    tart_recs, tart_audit = parse_aemap_tartessian()
    lus_recs = parse_hesperia_lusitanian()

    # Check if dual_system_dataset.csv had chunked duplicates (document in hygiene audit!)
    dual_path = os.path.join(RAW_DIR, "dual_system_dataset.csv")
    with open(dual_path, encoding="utf-8", errors="replace") as f:
        dual_refs = [r["refHesperia"] for r in csv.DictReader(f)]
    dual_audit = {
        "dual_system_csv_total_rows": len(dual_refs),
        "dual_system_csv_unique_refs": len(set(dual_refs)),
        "dual_system_csv_excluded_reason": "Contains chunked multi-row duplicates (e.g. Z.09.03 repeated 222x); excluded from primary statistics to prevent severe inflation.",
    }

    group_counts = Counter(r["group"] for r in hesp_recs)
    iber_recs = [r for r in hesp_recs if r["group"].startswith("IBERIAN_") and not r["is_long_duplicate"]]
    celt_recs = [r for r in hesp_recs if r["group"] == "CELTIBERIAN" and not r["is_long_duplicate"]]

    master = {
        "hesperia_all": hesp_recs,
        "tartessian": tart_recs,
        "lusitanian": lus_recs,
        "summary": {
            "hesperia_unique_records": len(hesp_recs),
            "hesperia_by_group": dict(group_counts),
            "iberian_unique_nondup": len(iber_recs),
            "iberian_tokens_all": sum(len(r["tokens_all"]) for r in iber_recs),
            "iberian_tokens_complete": sum(len(r["tokens_complete"]) for r in iber_recs),
            "iberian_lead_plaques": sum(1 for r in iber_recs if r["material"] == "PLOMO"),
            "iberian_greco_iberian": sum(1 for r in iber_recs if r["group"] == "IBERIAN_GRECOIBERICO"),
            "celtiberian_unique_nondup": len(celt_recs),
            "celtiberian_tokens_all": sum(len(r["tokens_all"]) for r in celt_recs),
            "tartessian_unique": len(tart_recs),
            "tartessian_total_chars": sum(r["char_len"] for r in tart_recs),
            "lusitanian_unique": len(lus_recs),
            "lusitanian_tokens_all": sum(len(r["tokens_all"]) for r in lus_recs),
        },
    }

    hygiene = {
        "hesperia_audit": hesp_audit,
        "dual_system_csv_audit": dual_audit,
        "tartessian_audit": tart_audit,
        "lusitanian_count": len(lus_recs),
        "synthetic_rows_count": 0,
        "summary": master["summary"],
    }

    with open(os.path.join(DATA_DIR, "palaeohispanic_corpus_clean.json"), "w", encoding="utf-8") as f:
        json.dump(master, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "corpus_hygiene_audit.json"), "w", encoding="utf-8") as f:
        json.dump(hygiene, f, ensure_ascii=False, indent=2)

    print("=== PHASE 0 MASTER CORPUS HYGIENE COMPLETE ===")
    print(json.dumps(hygiene["summary"], indent=2, ensure_ascii=False))
    print("\nHesperia long-text duplicates flagged:", len(hesp_audit["long_text_duplicates_flagged"]))
    for d in hesp_audit["long_text_duplicates_flagged"][:5]:
        print("  dup:", d)
    print("\nTartessian Koch label breakdown:", tart_audit["koch_label_counts"])
    print("Top 5 longest Tartessian stelae:")
    for t in sorted(tart_recs, key=lambda x: -x["char_len"])[:5]:
        print(f"  {t['id']} ({t['refMLH']}, {t['char_len']} chars): {t['scriptio_continua'][:80]}...")


if __name__ == "__main__":
    main()
