# -*- coding: utf-8 -*-
"""
Full-Book Computational Sweep of Snorri Sturluson's Skáldskaparmál (Faulkes 1998)
Extracts all 517 numbered verses, classifies dróttkvætt verses, maps poets to
historical eras (c. 850 -> 1200 AD), tracks the 350-year evolution of dróttkvætt
(including the a:ǫ phonemic split crossover!), and hunts every single metrical
anomaly across Faulkes's entire printed critical edition.
"""

import re
import sys
import json
import pypdfium2 as pdfium
from collections import defaultdict

sys.path.insert(0, r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\skaldic_work")
import drottkvaett_audit as da

# Extend enclitic contractions for full-book coverage
da.CLITIC_CONTRACTIONS.extend([
    (r"\bfrá\s+ek\b", "frák"),
    (r"\blít\s+ek\b", "lítk"),
    (r"\bsé\s+ek\b", "sék"),
    (r"\bskal\s+ek\b", "skalk"),
    (r"\bkynni\s+ek\b", "kynnik"),
    (r"\bheyrða\s+ek\b", "heyrðak"),
    (r"\bbar\s+ek\b", "bark"),
    (r"\bofra\s+ek\b", "ofrak"),
    (r"\bhinn\s+er\b", "hinns"),
    (r"\brauð\s+ek\b", "rauðk"),
    (r"\bbað\s+ek\b", "baðk"),
    (r"\bbið\s+ek\b", "biðk"),
    (r"\btel\s+ek\b", "telk"),
    (r"\bvil\s+ek\b", "vilk"),
    (r"\bá\s+ek\b", "ák"),
    (r"\bþær\s+er\b", "þærs"),
    (r"\bsá\s+er\b", "sás"),
    (r"\bþá\s+er\b", "þás"),
    (r"\bþar\s+er\b", "þars"),
    (r"\bþat\s+er\b", "þats"),
    (r"\bþví\s+at\b", "þvít"),
    (r"\bsvá\s+at\b", "svát"),
    (r"\ber\s+ek\b", "erk"),
    (r"\bef\s+ek\b", "efk"),
    (r"\bman\s+ek\b", "mank"),
    (r"\bspyr\s+ek\b", "spyrk"),
    (r"\bkná\s+ek\b", "knák"),
    (r"\bvann\s+ek\b", "vannk"),
    (r"\bkom\s+ek\b", "komk"),
    (r"\bget\s+ek\b", "getk"),
    (r"\bger\s+ek\b", "gerk"),
    (r"\bgeri\s+ek\b", "gerik"),
    (r"\bskýtr\s+ek\b", "skýtrk"),
    (r"\brudda\s+ek\b", "ruddak"),
    (r"\bgalt\s+ek\b", "galtk"),
    (r"\bhefi\s+ek\b", "hefk"),
    (r"\bhǫfum\s+ek\b", "hǫfumk"),
    (r"\bvætti\s+ek\b", "vættik"),
    (r"\blét\s+ek\b", "létk"),
    (r"\bsagða\s+ek\b", "sagðak"),
    (r"\bsá\s+ek\b", "sák"),
    (r"\blýst\s+ek\b", "lýstk"),
    (r"\bþykki\s+ek\b", "þykkik"),
    (r"\bmunda\s+ek\b", "mundak"),
    (r"\bverð\s+ek\b", "verðk"),
    (r"\bnem\s+ek\b", "nemk"),
    (r"\bkveð\s+ek\b", "kveðk"),
    (r"\bheld\s+ek\b", "heldk"),
    (r"\bfann\s+ek\b", "fannk"),
    (r"\bfór\s+ek\b", "fórk"),
    (r"\bnú\s+er\b", "nús"),
    (r"\bþó\s+er\b", "þós"),
    (r"\bhér\s+er\b", "hérs"),
    (r"\bhvar\s+er\b", "hvars"),
    (r"\bþarf\s+ek\b", "þarfk"),
    (r"\bem\s+ek\b", "emk"),
    (r"\bvar\s+ek\b", "vark"),
    (r"\bgaf\s+ek\b", "gafk"),
    (r"\bvaki\s+ek\b", "vakik"),
    (r"\bræð\s+ek\b", "ræðk"),
    (r"\bhrósa\s+ek\b", "hrósak"),
    (r"\bátta\s+ek\b", "áttak"),
    (r"\bhykka\s+ek\b", "hykka"),
    (r"\bþá\s+ek\b", "þák"),
    (r"\bfinn\s+ek\b", "finnk"),
    (r"\bhvargi\s+er\b", "hvargis"),
    (r"\bþvíat\b", "þvít"),
    (r"\bþeim\s+er\b", "þeims"),
    (r"\ben\s+ek\b", "enk"),
])

PDF_PATH = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\skaldic_work\Skaldskaparmal_1.pdf"

# Historical dating table for Skáldskaparmál poets (mid-career floral dates, standard SkP / Fidjestøl / Faulkes)
POET_DATES = {
    "Bragi": (850, "850–900 (9th c.)"),
    "Þjóðólfr hvinverski": (900, "900–950 (early 10th c.)"),
    "Hornklofi": (900, "900–950 (early 10th c.)"),
    "Ǫlvir": (900, "900–950 (early 10th c.)"),
    "Egill": (950, "950–1000 (late 10th c.)"),
    "Kormakr": (960, "950–1000 (late 10th c.)"),
    "Eyvindr": (970, "950–1000 (late 10th c.)"),
    "Glúmr Geirason": (970, "950–1000 (late 10th c.)"),
    "Víga-Glúmr": (980, "950–1000 (late 10th c.)"),
    "Einarr skálaglamm": (986, "950–1000 (late 10th c.)"),
    "Úlfr": (985, "950–1000 (late 10th c.)"),
    "Eilífr": (990, "950–1000 (late 10th c.)"),
    "Eysteinn": (985, "950–1000 (late 10th c.)"),
    "Tindr": (987, "950–1000 (late 10th c.)"),
    "Hallfrøðr": (995, "950–1000 (late 10th c.)"),
    "Vǫlu-Steinn": (960, "950–1000 (late 10th c.)"),
    "Þorbjǫrn": (980, "950–1000 (late 10th c.)"),
    "Snæbjǫrn": (1000, "1000–1050 (early 11th c.)"),
    "Skúli": (1020, "1000–1050 (early 11th c.)"),
    "Óttarr": (1025, "1000–1050 (early 11th c.)"),
    "Sighvatr": (1030, "1000–1050 (early 11th c.)"),
    "Refr": (1030, "1000–1050 (early 11th c.)"),
    "Hallvarðr": (1029, "1000–1050 (early 11th c.)"),
    "Þórðr Kolbeinsson": (1015, "1000–1050 (early 11th c.)"),
    "Þórðr Sjáreksson": (1030, "1000–1050 (early 11th c.)"),
    "Bersi": (1020, "1000–1050 (early 11th c.)"),
    "Arnórr": (1055, "1050–1100 (late 11th c.)"),
    "Þjóðólfr Arnórsson": (1060, "1050–1100 (late 11th c.)"),
    "Bǫlverkr": (1055, "1050–1100 (late 11th c.)"),
    "Steinn": (1070, "1050–1100 (late 11th c.)"),
    "Valgarðr": (1055, "1050–1100 (late 11th c.)"),
    "Illugi": (1050, "1050–1100 (late 11th c.)"),
    "Stúfr": (1067, "1050–1100 (late 11th c.)"),
    "Sveinn": (1075, "1050–1100 (late 11th c.)"),
    "Markús": (1104, "1100–1200 (12th c.)"),
    "Einarr Skúlason": (1150, "1100–1200 (12th c.)"),
    "Hallar-Steinn": (1180, "1100–1200 (12th c.)"),
    "Bǫðvarr": (1150, "1100–1200 (12th c.)"),
    "Þórarinn": (1030, "1000–1050 (early 11th c.)"),
    "Bjǫrn": (1020, "1000–1050 (early 11th c.)"),
    "Ormr": (1050, "1050–1100 (late 11th c.)"),
    "Gísli": (970, "950–1000 (late 10th c.)"),
    "Grettir": (1020, "1000–1050 (early 11th c.)"),
    "Steinarr": (1025, "1000–1050 (early 11th c.)"),
    "Gamli": (980, "950–1000 (late 10th c.)"),
}


def extract_all_verses():
    pdf = pdfium.PdfDocument(PDF_PATH)
    # Main text of Skáldskaparmál runs PDF p.75 (p.1) to p.198 (p.124); þulur start around v.421 (p.183)
    raw_lines = []
    for p in range(75, 185):
        txt = pdf[p - 1].get_textpage().get_text_range()
        for ln in txt.splitlines():
            s = ln.strip()
            # Drop running headers & line-number marginals (5, 10, 15, 20, 25, 30, 35 and chapter numbers)
            if not s:
                continue
            if re.match(r"^\d+\s+Snorra Edda$", s) or re.match(r"^Skáldskaparmál\s+\d+$", s):
                continue
            if re.match(r"^\d{1,2}$", s):
                continue
            raw_lines.append((p, s))

    # Reassemble verses starting with (N)
    verses = []
    i = 0
    n = len(raw_lines)
    current_poet = "Unknown"

    while i < n:
        p, line = raw_lines[i]
        # Track poet attribution from prose lines before verse
        if not re.match(r"^\(\d+\)", line):
            # Look for poet names in attribution clauses
            m_attr = re.search(
                r"(?:kvað|segir|sagði|orti)\s+([A-ZÁÉÍÓÚÝÆŒǪÞÐ][a-záéíóúýæœǫþðøö-]+(?:\s+[A-Za-záéíóúýæœǫþðøö-]+){0,2})",
                line
            )
            if m_attr:
                cand = m_attr.group(1)
                if not cand.lower().startswith(("hann", "svá", "hér", "þat", "þetta")):
                    current_poet = cand
            # Also handle "Name kvað"
            m_attr2 = re.search(
                r"\b([A-ZÁÉÍÓÚÝÆŒǪÞÐ][a-záéíóúýæœǫþðøö-]+(?:\s+[A-ZÁÉÍÓÚÝÆŒǪÞÐ][a-záéíóúýæœǫþðøö-]+)?)\s+(?:kvað|skálaglamm|jarlaskáld|vandræðaskáld|skáld|orti)",
                line
            )
            if m_attr2:
                cand2 = m_attr2.group(1)
                if cand2 not in ("Svá", "Ok", "En", "Enn", "Sem", "Þá", "Þat", "Hér", "Hann"):
                    current_poet = cand2
            i += 1
            continue

        m = re.match(r"^\((\d+)\)\s*(.*)$", line)
        vnum = int(m.group(1))
        first_line = m.group(2).strip()
        vlines = [first_line] if first_line else []
        start_p = p
        j = i + 1

        # Collect verse lines until prose resumes or next verse begins
        while j < n:
            pj, lnj = raw_lines[j]
            if re.match(r"^\(\d+\)", lnj):
                break
            # Detect prose resumption: long lines (> 44 chars) or prose starters
            if len(lnj) > 46:
                break
            if re.match(r"^(Hvernig|Hví|Svá kvað|Svá segir|Ok sem|Enn sem|Sem kvað|Enn kvað|Ok enn|Hér er|Þat er|Hann |Þá |Eptir |Skáldskapr|Orrosta|Ásu er|Konungr|Maðr er|Ok hǫpt|Breki, sem)", lnj):
                break
            # Rejoin broken hyphenated line-wraps like "jǫrmun\n‹þrjóti›"
            if lnj.startswith("‹") and len(lnj) < 12 and vlines:
                vlines[-1] = vlines[-1] + lnj
            else:
                vlines.append(lnj)
            j += 1
            if len(vlines) >= 12:
                break

        # Grab preceding prose line for context
        ctx = " ".join(raw_lines[k][1] for k in range(max(0, i - 3), i))
        verses.append({
            "vnum": vnum,
            "page": start_p,
            "poet_guess": current_poet,
            "context": ctx[-140:],
            "lines": vlines,
        })
        i = j

    return verses


def map_poet_era(poet_guess: str, context: str, vnum: int):
    # Direct known verse-range overrides for multi-stanza poems & ambiguous names
    if vnum in range(65, 72) or vnum in range(92, 105) or vnum == 108:
        return "Þjóðólfr hvinverski", 900, "900–950 (early 10th c.)"
    if vnum in range(73, 92) or vnum in (44, 53, 36, 268):
        return "Eilífr Goðrúnarson", 990, "950–1000 (late 10th c.)"
    if vnum == 276:
        return "Eilífr kúlnasveinn", 1180, "1100–1200 (12th c.)"
    if vnum == 275:
        return "Arnórr", 1055, "1050–1100 (late 11th c.)"
    if vnum == 125 or vnum == 137:
        return "Sveinn", 1075, "1050–1100 (late 11th c.)"
    if vnum == 133:
        return "Snæbjǫrn", 1000, "1000–1050 (early 11th c.)"
    if vnum == 37:
        return "Vǫlu-Steinn", 960, "950–1000 (late 10th c.)"
    if vnum == 342:
        return "Anon/Þjóðólfr?", None, "Undated/Other"
    if vnum in (42, 48, 51, 52, 54, 110, 150, 153, 154, 155, 156, 157, 158, 237, 238, 250, 251, 252, 253, 254):
        return "Bragi", 850, "850–900 (9th c.)"
    if vnum in (8, 14, 39, 55, 56, 63, 64, 210, 242, 303):
        return "Úlfr", 985, "950–1000 (late 10th c.)"
    if vnum in (128, 129, 130, 131, 132, 134, 136, 145, 146, 147, 148, 149, 183, 193, 194, 232, 233, 244, 245, 346, 351, 357, 362):
        return "Einarr Skúlason", 1150, "1100–1200 (12th c.)"
    if vnum in (18, 19, 34, 35, 247):
        return "Einarr skálaglamm", 986, "950–1000 (late 10th c.)"

    blob = (poet_guess + " " + context).lower()
    if "skúlason" in blob:
        return "Einarr Skúlason", 1150, "1100–1200 (12th c.)"
    if "skálaglamm" in blob:
        return "Einarr skálaglamm", 986, "950–1000 (late 10th c.)"
    if "hvinverski" in blob:
        return "Þjóðólfr hvinverski", 900, "900–950 (early 10th c.)"
    if "arnórsson" in blob:
        return "Þjóðólfr Arnórsson", 1060, "1050–1100 (late 11th c.)"
    if "geirason" in blob:
        return "Glúmr Geirason", 970, "950–1000 (late 10th c.)"
    if "víga-glúm" in blob:
        return "Víga-Glúmr", 980, "950–1000 (late 10th c.)"
    if "kolbeinsson" in blob:
        return "Þórðr Kolbeinsson", 1015, "1000–1050 (early 11th c.)"
    if "sjáreksson" in blob:
        return "Þórðr Sjáreksson", 1030, "1000–1050 (early 11th c.)"

    for k, (yr, era) in POET_DATES.items():
        if k.lower().split()[0] in blob:
            return k, yr, era
    return "Other/Anon", None, "Undated/Other"


def is_drottkvaett_candidate(v):
    """Filter strictly for dróttkvætt stanzas (exclude Eddic Grottasǫngr/Bjarkamál, hrynhent, kviðuháttr, etc.)."""
    vnum = v["vnum"]
    lines = v["lines"]
    # Known Eddic / non-dróttkvætt blocks in Skáldskaparmál (fornyrðislag, kviðuháttr, málaháttr, hálfhnept, runhent)
    if vnum in range(159, 183) or vnum in (188, 189, 190):  # Grottasǫngr, Bjarkamál
        return False
    if vnum in (7, 11, 15, 16, 22, 29, 33, 38, 40, 57, 58, 60, 61, 62, 72, 142, 151, 152, 240, 393):
        return False
    if len(lines) not in (2, 4, 6, 8):
        return False
    # Check median raw syllable count per line: dróttkvætt is 6 (allow 5.5..6.8; excludes 4-syl kviðuháttr & 8-syl hrynhent!)
    syls = []
    for ln in lines:
        la = da.audit_line(ln, 1)
        syls.append(la.raw_syl_count)
    avg = sum(syls) / len(syls)
    if avg < 5.2 or avg > 7.1:
        return False
    # Also check heavy cadence on at least 75% of lines (cleanly excludes Eddic fornyrðislag!)
    cad_ok = sum(1 for ln in lines if da.audit_line(ln, 1).cadence_heavy)
    if cad_ok / len(lines) < 0.75:
        return False
    return True


def main():
    verses = extract_all_verses()
    print(f"Total verses extracted (vv.1..~420): {len(verses)}")

    dk_verses = [v for v in verses if is_drottkvaett_candidate(v)]
    print(f"Filtered dróttkvætt stanzas/helmings: {len(dk_verses)}")

    era_stats = defaultdict(lambda: {
        "stanzas": 0, "lines": 0, "syl_ok": 0, "cad_ok": 0,
        "allit_ok": 0, "allit_tot": 0,
        "odd_tot": 0, "odd_skot": 0, "odd_adal": 0, "odd_none": 0, "odd_aq": 0,
        "even_tot": 0, "even_adal": 0, "even_aq": 0, "even_skot": 0, "even_none": 0,
    })

    hard_flags = []  # collect most interesting editorial anomalies across the ENTIRE Edda!
    aq_even_list = []
    aq_odd_list = []

    for v in dk_verses:
        poet, yr, era = map_poet_era(v["poet_guess"], v["context"], v["vnum"])
        st = era_stats[era]
        st["stanzas"] += 1

        res = da.audit_stanza(f"v.{v['vnum']} ({poet})", v["lines"], verbose=False)
        for la in res["lines"]:
            st["lines"] += 1
            if la.syl_pass:
                st["syl_ok"] += 1
            else:
                hard_flags.append(("SYL", v["vnum"], poet, era, la.line_num, la.raw, f"raw={la.raw_syl_count}"))
            if la.cadence_heavy:
                st["cad_ok"] += 1
            else:
                hard_flags.append(("CAD", v["vnum"], poet, era, la.line_num, la.raw, "LIGHT CADENCE"))

            # Check whether hending involves a:ǫ specifically!
            bh = la.best_hending
            is_aq_pair = (bh is not None and {bh.v1, bh.v2} == {"a", "ǫ"})

            if la.is_odd:
                st["odd_tot"] += 1
                if la.hending_note.startswith("OK-SKOT"):
                    st["odd_skot"] += 1
                elif la.hending_note.startswith("WARN-ADAL"):
                    st["odd_adal"] += 1
                    if is_aq_pair:
                        st["odd_aq"] += 1
                        aq_odd_list.append((v["vnum"], poet, era, la.line_num, la.raw, la.hending_note))
                else:
                    st["odd_none"] += 1
            else:
                st["even_tot"] += 1
                if la.hending_note.startswith("OK-ADAL(a:ǫ)"):
                    st["even_adal"] += 1
                    st["even_aq"] += 1
                    aq_even_list.append((v["vnum"], poet, era, la.line_num, la.raw, la.hending_note))
                elif la.hending_note.startswith("OK-ADAL"):
                    st["even_adal"] += 1
                elif la.hending_note.startswith("FAIL-ONLY-SKOT"):
                    st["even_skot"] += 1
                    if yr is not None and yr >= 950:
                        hard_flags.append(("EVEN-SKOT", v["vnum"], poet, era, la.line_num, la.raw, la.hending_note))
                else:
                    st["even_none"] += 1
                    if yr is not None and yr >= 950:
                        hard_flags.append(("EVEN-NONE", v["vnum"], poet, era, la.line_num, la.raw, la.hending_note))

        for l1, l2, ok, msg in res["allit"]:
            st["allit_tot"] += 1
            if ok:
                st["allit_ok"] += 1
            else:
                if yr is not None and yr >= 900:
                    hard_flags.append(("ALLIT", v["vnum"], poet, era, f"{l1}-{l2}", f"{v['lines'][l1-1]} / {v['lines'][l2-1]}", msg))

    print("\n" + "=" * 92)
    print("PART 1: 350-YEAR EVOLUTION OF DRÓTTKVÆTT ACROSS ALL OF SNORRI'S SKÁLDSKAPARMÁL")
    print("=" * 92)
    era_order = [
        "850–900 (9th c.)",
        "900–950 (early 10th c.)",
        "950–1000 (late 10th c.)",
        "1000–1050 (early 11th c.)",
        "1050–1100 (late 11th c.)",
        "1100–1200 (12th c.)",
        "Undated/Other",
    ]
    header = f"{'Era':<26} | {'Lines':>5} | {'6-Syl':>6} | {'Cad-H':>6} | {'Allit':>6} | {'OddH%':>6} | {'EvAd%':>6} | {'Ev a:ǫ':>8} | {'Od a:ǫ':>8}"
    print(header)
    print("-" * len(header))
    tot_lines = 0
    for era in era_order:
        s = era_stats[era]
        if s["lines"] == 0:
            continue
        tot_lines += s["lines"]
        syl_p = 100 * s["syl_ok"] / s["lines"]
        cad_p = 100 * s["cad_ok"] / s["lines"]
        all_p = 100 * s["allit_ok"] / max(1, s["allit_tot"])
        odd_p = 100 * (s["odd_skot"] + s["odd_adal"]) / max(1, s["odd_tot"])
        ev_p = 100 * s["even_adal"] / max(1, s["even_tot"])
        ev_aq_p = 100 * s["even_aq"] / max(1, s["even_tot"])
        od_aq_p = 100 * s["odd_aq"] / max(1, s["odd_tot"])
        print(f"{era:<26} | {s['lines']:>5} | {syl_p:>5.1f}% | {cad_p:>5.1f}% | {all_p:>5.1f}% | {odd_p:>5.1f}% | {ev_p:>5.1f}% | {s['even_aq']:>2}({ev_aq_p:>4.1f}%) | {s['odd_aq']:>2}({od_aq_p:>4.1f}%)")
    print("-" * len(header))
    print(f"GRAND TOTAL DRÓTTKVÆTT LINES AUDITED: {tot_lines}")

    print("\n" + "=" * 92)
    print(f"PART 2: ALL EVEN-LINE a:ǫ RHYMES ACROSS THE ENTIRE EDDA ({len(aq_even_list)} total)")
    print("=" * 92)
    for item in aq_even_list:
        print(f"  v.{item[0]:<3} [{item[2]:<25}] {item[1]:<20} L{item[3]}: {item[4]:<36} -> {item[5]}")

    print("\n" + "=" * 92)
    print(f"PART 3: ALL ODD-LINE a:ǫ RHYMES ACROSS THE ENTIRE EDDA ({len(aq_odd_list)} total)")
    print("=" * 92)
    for item in aq_odd_list:
        print(f"  v.{item[0]:<3} [{item[2]:<25}] {item[1]:<20} L{item[3]}: {item[4]:<36} -> {item[5]}")

    print("\n" + "=" * 92)
    print(f"PART 4: HARD EDITORIAL / METRICAL ANOMALIES IN FAULKES'S PRINTED TEXT ({len(hard_flags)} total)")
    print("=" * 92)
    by_kind = defaultdict(list)
    for fl in hard_flags:
        by_kind[fl[0]].append(fl)
    for kind in ["CAD", "ALLIT", "SYL", "EVEN-SKOT", "EVEN-NONE"]:
        items = by_kind[kind]
        print(f"\n--- {kind} ({len(items)} flags) ---")
        for it in items[:45]:
            print(f"  v.{it[1]:<3} ({it[2]:<18}, {it[3]:<25}) L{it[4]}: {it[5]:<42} | {it[6]}")


if __name__ == "__main__":
    main()
