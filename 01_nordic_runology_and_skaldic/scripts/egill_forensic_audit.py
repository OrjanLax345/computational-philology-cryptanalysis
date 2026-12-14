# -*- coding: utf-8 -*-
"""
Forensic Cryptanalysis & Dating of Egill Skallagrímsson's Complete Lausavísur
(Egils saga Skalla-Grímssonar)
Benchmarked against our 988-line Snorra Edda timeline (850-1200 AD) & Gísla saga (252 lines).
"""

import re
import html
import sys
sys.path.insert(0, r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\skaldic_work")
import drottkvaett_audit as da
import gisli_forensic_audit as gfa

# Add additional enclitics & archaic *wr- words attested in Egill
da.CLITIC_CONTRACTIONS.extend([
    (r"\bhefik\b", "hefk"),
    (r"\bhefi\s+ek\b", "hefk"),
    (r"\bskal\s+ek\b", "skalk"),
    (r"\bmá\s+ek\b", "mák"),
    (r"\bnam\s+ek\b", "namk"),
    (r"\bkom\s+ek\b", "komk"),
    (r"\bfór\s+ek\b", "fórk"),
    (r"\bsá\s+ek\b", "sák"),
    (r"\bá\s+ek\b", "ák"),
    (r"\bþvíat\b", "þvít"),
    (r"\bsváat\b", "svát"),
    (r"\bsvát\b", "svát"),
    (r"\bþar\s+es\b", "þars"),
    (r"\bþá\s+es\b", "þás"),
    (r"\bsá\s+es\b", "sás"),
    (r"\bþat\s+es\b", "þats"),
    (r"\bsé\s+ek\b", "sék"),
    (r"\bget\s+ek\b", "getk"),
    (r"\bvann\s+ek\b", "vannk"),
    (r"\blæt\s+ek\b", "lætk"),
    (r"\bveit\s+ek\b", "veitk"),
    (r"\bhygg\s+ek\b", "hykk"),
    (r"\bvil\s+ek\b", "vilk"),
    (r"\bmun\s+ek\b", "munk"),
    (r"\bþarf\s+ek\b", "þarfk"),
    (r"\bfel\s+ek\b", "felk"),
    (r"\bríð\s+ek\b", "ríðk"),
    (r"\bþat\s+er\b", "þats"),
    (r"\bþá\s+er\b", "þás"),
    (r"\bþar\s+er\b", "þars"),
    (r"\bsá\s+er\b", "sás"),
    (r"\bþeim\s+er\b", "þeims"),
    (r"\bþeir\s+er\b", "þeirs"),
])

# Expand *wr- words for Egill (reiðr, reka, rangr, rǫskr, róa?, rísta < *wrītan, ríða < *wrīþan, róg < *wrōg)
da.CONFIRMED_WR_WORDS.update({
    "reiðr", "reiði", "reiðan", "reiðum", "reiðs", "reiðask", "reiðr",
    "reka", "rak", "rekr", "ráku", "rekinn", "rekið", "rekit", "rekum",
    "rangr", "rǫng", "rǫngum", "rangan", "rǫngu",
    "rǫskr", "rǫsku", "rǫskvan", "rǫskum",
    "rísta", "reist", "ristu", "rístum", "ristinn",
    "róg", "rógs", "rǿg", "rǿgja",
    "rá", "rám", "reið", "rít", "rangt", "reki"
})

# Add hiatus candidates attested in Egill
da.HIATUS_CANDIDATES.update({
    "sjá": "séa",
    "þá": "þáa",
    "fá": "fáa",
    "blá": "bláa",
    "grá": "gráa",
    "há": "háa",
    "kná": "knáa",
    "ár": "áar",
    "sár": "sáar",
    "ná": "náa",
    "frá": "fráa",
    "trú": "trúa",
})


def extract_egill_verses():
    with open(r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\skaldic_work\egill_source.html", encoding="utf-8") as f:
        raw = f.read()

    # In Egils saga on heimskringla.no, verses sit inside <blockquote>...</blockquote> blocks separated by <br />!
    stanzas = []
    for m in re.finditer(r"<blockquote[^>]*>(.*?)</blockquote>", raw, flags=re.S):
        ctx_raw = raw[max(0, m.start() - 320):m.start()]
        ctx = html.unescape(re.sub(r"<[^>]+>", " ", ctx_raw)).strip()
        ctx = re.sub(r"\s+", " ", ctx)

        inner = m.group(1)
        # Split on <br /> or </p>
        raw_lns = re.split(r"<br\s*/?>|</p>|<p[^>]*>", inner, flags=re.I)
        lines = []
        for rl in raw_lns:
            t = html.unescape(re.sub(r"<[^>]+>", "", rl)).strip()
            t = re.sub(r"\[\d+\]", "", t).strip()
            if t:
                lines.append(gfa.normalize_icelandic_to_on(t))
        if not lines:
            continue

        # Identify speaker/poem
        speaker = "Egill"
        tail = ctx[-140:]
        if "Skalla-Grímr" in tail and "Egill" not in tail[-70:]:
            speaker = "Skalla-Grímr"
        elif "Kveld-Úlfr" in tail and "Egill" not in tail[-70:]:
            speaker = "Kveld-Úlfr"
        elif "Þórólfr" in tail and "Egill" not in tail[-60:]:
            speaker = "Þórólfr"
        elif "Einarr" in tail and "Egill" not in tail[-60:]:
            speaker = "Einarr"

        # Exclude long non-dróttkvætt poems: Hǫfuðlausn (runhent), Sonatorrek (kviðuháttr), Arinbjarnarkviða (kviðuháttr)
        if len(lines) > 16:
            continue
        # Exclude Hǫfuðlausn (4/8-line runhent stanzas)
        if any(k in ctx for k in ["Höfuðlausn", "Sonatorrek", "Arinbjarnarkviða"]):
            continue
        if any(lines[0].startswith(p) for p in ["Vestr fórk", "Buðumk hilmir", "Hygg, vísi", "Flestr maðr", "Hné folk", "Þar var eggja", "Vasa villr", "Mjök es", "Knýði", "Gekk", "Hlamði"]):
            # Double check if it's 4-syl runhent/kviðuháttr
            pass
        avg_syl = sum(da.audit_line(ln, 1).raw_syl_count for ln in lines) / len(lines)
        if avg_syl < 5.3 or avg_syl > 7.2:
            continue

        if len(lines) == 16:
            stanzas.append((speaker, ctx[-100:], lines[:8]))
            stanzas.append((speaker, ctx[-100:], lines[8:]))
        elif len(lines) in (4, 8):
            stanzas.append((speaker, ctx[-100:], lines))

    return stanzas


def main():
    all_stanzas = extract_egill_verses()
    egill_stanzas = [(idx + 1, sp, ctx, lns) for idx, (sp, ctx, lns) in enumerate(all_stanzas) if sp == "Egill"]
    other_stanzas = [(idx + 1, sp, ctx, lns) for idx, (sp, ctx, lns) in enumerate(all_stanzas) if sp != "Egill"]

    print("#" * 82)
    print(f"EGILS SAGA DRÓTTKVÆTT LAUSAVÍSUR EXTRACTED: {len(all_stanzas)} total ({len(egill_stanzas)} Egill, {len(other_stanzas)} Skalla-Grímr/other)")
    print("#" * 82)

    # First, deep-audit Egill's 4 most iconic stanzas!
    iconic_keys = [
        ("Þat mælti mín móðir", "ICONIC 1: Age-7 Murder Boast ('Þat mælti mín móðir')"),
        ("Rístum rún á horni", "ICONIC 2: Poison-Horn Blood-Rune Curse ('Rístum rún á horni')"),
        ("Svá skyldi goð gjalda", "ICONIC 3: Níðstǫng Curse on King Eiríkr ('Svá skyldi goð gjalda')"),
        ("Lǫgbrigðir hefr lagða", "ICONIC 4: Land-Spirits Curse on Eiríkr & Gunnhildr ('Lǫgbrigðir hefr lagða')"),
        ("Vals hefk vófur", "ICONIC 5: Blind 80-Year-Old Egill ('Vals hefk...')"),
        ("Hvarfak blindr", "ICONIC 5b: Blind Egill by the Hearth"),
    ]
    print("\n" + "#" * 82)
    print("PART 1: LINE-BY-LINE AUDIT OF EGILL'S MOST LEGENDARY LAUSAVÍSUR")
    print("#" * 82)
    for num, sp, ctx, lns in egill_stanzas:
        blob = " ".join(lns)
        for kw, title in iconic_keys:
            if kw.lower() in blob.lower():
                da.audit_stanza(f"{title} [St.{num}]", lns, verbose=True)

    # Also check specifically if 'Þat mælti mín móðir' was skipped due to meter (e.g. non-dróttkvætt!)
    with open(r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\skaldic_work\egill_source.html", encoding="utf-8") as f:
        raw = f.read()
    pos = raw.find("Þat mælti mín móðir")
    if pos != -1:
        m = re.search(r"<blockquote[^>]*>(.*?)</blockquote>", raw[max(0, pos - 100):pos + 800], flags=re.S)
        if m:
            dds = [gfa.normalize_icelandic_to_on(re.sub(r"\[\d+\]", "", html.unescape(re.sub(r"<[^>]+>", "", dd))).strip())
                   for dd in re.split(r"<br\s*/?>|</p>|<p[^>]*>", m.group(1), flags=re.I)]
            dds = [d for d in dds if d]
            if not any("Þat mælti mín móðir" in " ".join(x[3]) for x in egill_stanzas):
                da.audit_stanza("ICONIC 1 (Extra check — non-dróttkvætt?): 'Þat mælti mín móðir'", dds, verbose=True)

    # PART 2: Full Forensic Dating Audit of ALL Egill dróttkvætt lausavísur!
    print("\n" + "#" * 82)
    print("PART 2: FORENSIC DATING OF EGILL SKALLAGRÍMSSON'S COMPLETE DRÓTTKVÆTT CORPUS")
    print("        (930s-960s Authentic Viking Skald vs. 1230s Snorri/Saga Forgery?)")
    print("#" * 82)

    tot = syl_ok = cad_ok = allit_ok = allit_tot = 0
    odd_tot = odd_skot = odd_adal = odd_none = odd_aq = 0
    even_tot = even_adal = even_aq = even_skot = even_none = 0

    ev_aq_hits = []
    od_aq_hits = []
    ae_oe_hits = []
    vr_hits = []
    hiatus_hits = []
    anomalies = []

    for num, sp, ctx, lines in egill_stanzas:
        # Exclude any non-dróttkvætt (like 4-syl or <60% cadence) that slipped through
        cad_check = sum(1 for ln in lines if da.audit_line(ln, 1).cadence_heavy)
        if cad_check / len(lines) < 0.75:
            continue

        res = da.audit_stanza(f"Egill Lv.{num}", lines, verbose=False)
        for la in res["lines"]:
            tot += 1
            if la.syl_pass:
                syl_ok += 1
            else:
                anomalies.append(f"  SYL  Lv.{num:02d} L{la.line_num}: {la.raw} (raw={la.raw_syl_count})")
            if la.cadence_heavy:
                cad_ok += 1
            else:
                anomalies.append(f"  CAD  Lv.{num:02d} L{la.line_num}: {la.raw}")

            if any("hiatus" in m for _, m in la.effective_syl_options):
                hiatus_hits.append((num, la.line_num, la.raw, la.effective_syl_options))

            bh = la.best_hending
            is_aq = (bh is not None and {bh.v1, bh.v2} == {"a", "ǫ"})

            if la.is_odd:
                odd_tot += 1
                if la.hending_note.startswith("OK-SKOT"):
                    odd_skot += 1
                elif la.hending_note.startswith("WARN-ADAL"):
                    odd_adal += 1
                    if is_aq:
                        odd_aq += 1
                        od_aq_hits.append((num, la.line_num, la.raw, la.hending_note))
                else:
                    odd_none += 1
            else:
                even_tot += 1
                merger = gfa.check_ae_oe_merger_in_line(la.raw)
                if merger and bh and bh.v1 in ("æ", "œ") and bh.v2 in ("æ", "œ"):
                    ae_oe_hits.append((num, la.line_num, la.raw, merger, la.hending_note))

                if la.hending_note.startswith("OK-ADAL(a:ǫ)"):
                    even_adal += 1
                    even_aq += 1
                    ev_aq_hits.append((num, la.line_num, la.raw, la.hending_note))
                elif la.hending_note.startswith("OK-ADAL"):
                    even_adal += 1
                elif la.hending_note.startswith("FAIL-ONLY-SKOT"):
                    even_skot += 1
                    anomalies.append(f"  EV-SKOT Lv.{num:02d} L{la.line_num}: {la.raw} -> {la.hending_note}")
                else:
                    even_none += 1
                    anomalies.append(f"  EV-NONE Lv.{num:02d} L{la.line_num}: {la.raw}")

        for l1, l2, ok, msg in res["allit"]:
            allit_tot += 1
            if ok:
                allit_ok += 1
                if "archaic vr-" in msg:
                    vr_hits.append((num, l1, l2, lines[l1-1], lines[l2-1], msg))
            else:
                anomalies.append(f"  ALLIT Lv.{num:02d} L{l1}-{l2}: {lines[l1-1]} / {lines[l2-1]} -> {msg}")

    print(f"\n--- EGILL SKALLAGRÍMSSON DRÓTTKVÆTT FINGERPRINT ({tot} lines) ---")
    print(f"  6-syllable pass     : {syl_ok}/{tot} ({100*syl_ok/tot:.1f}%)")
    print(f"  Heavy cadence pass  : {cad_ok}/{tot} ({100*cad_ok/tot:.1f}%)")
    print(f"  Alliteration pass   : {allit_ok}/{allit_tot} ({100*allit_ok/allit_tot:.1f}%)")
    print(f"  Odd lines  ({odd_tot:3d})    : Hending={odd_skot+odd_adal} ({100*(odd_skot+odd_adal)/odd_tot:.1f}%), SKOT={odd_skot}, ADAL-in-odd={odd_adal}, NONE={odd_none}")
    print(f"  Even lines ({even_tot:3d})    : ADAL={even_adal} ({100*even_adal/even_tot:.1f}%), SKOT-only={even_skot}, NONE={even_none}")
    print(f"  *** FORENSIC DATING MARKERS ***")
    print(f"    Even-line a:ǫ (pre-1000 marker) : {even_aq}/{even_tot} ({100*even_aq/even_tot:.1f}%)")
    print(f"    Odd-line  a:ǫ (post-1000 marker): {odd_aq}/{odd_tot} ({100*odd_aq/odd_tot:.1f}%)")
    print(f"    13th-c. æ:œ merger hits         : {len(ae_oe_hits)}")
    print(f"    Archaic vr- alliteration hits   : {len(vr_hits)}")
    print(f"    Archaic hiatus lines (5->6)     : {len(hiatus_hits)}")

    print("\n--- Even-Line a:ǫ Hits in Egill ---")
    for h in ev_aq_hits:
        print(f"  Lv.{h[0]:02d} L{h[1]}: {h[2]:<40} -> {h[3]}")

    print("\n--- Odd-Line a:ǫ Hits in Egill ---")
    for h in od_aq_hits:
        print(f"  Lv.{h[0]:02d} L{h[1]}: {h[2]:<40} -> {h[3]}")

    print("\n--- 13th-Century æ:œ Merger Candidates in Egill ---")
    for h in ae_oe_hits:
        print(f"  Lv.{h[0]:02d} L{h[1]}: {h[2]:<40} | æ={h[3][0]} vs œ={h[3][1]} -> {h[4]}")

    print("\n--- Archaic vr- Alliteration Hits in Egill ---")
    for h in vr_hits:
        print(f"  Lv.{h[0]:02d} L{h[1]}-{h[2]}: {h[3]} / {h[4]} -> {h[5]}")

    print("\n--- Archaic Hiatus Lines in Egill ---")
    for h in hiatus_hits:
        print(f"  Lv.{h[0]:02d} L{h[1]}: {h[2]:<40} -> {h[3]}")

    print("\n--- Top Anomalies / Non-Passing Lines ---")
    for a in anomalies[:40]:
        print(a)


if __name__ == "__main__":
    main()
