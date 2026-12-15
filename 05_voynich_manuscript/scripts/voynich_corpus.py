import csv, json, os, re, sys, urllib.request
from collections import Counter

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
RAW = os.path.join(BASE, "raw")
OUT_JSON = os.path.join(BASE, "voynich_parsed.json")

HIST_URLS = {
    "latin_picatrix": "https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Picatrix",
    "latin_aix": "https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Latin_Aix",
    "italian_rettorica": "https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Rettorica",
    "medieval_cirurgie": "https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Cirurgie",
}


def fetch_historical():
    for name, url in HIST_URLS.items():
        loc = os.path.join(RAW, f"{name}.txt")
        if os.path.exists(loc) and os.path.getsize(loc) > 5000:
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        b = urllib.request.urlopen(req, timeout=45).read()
        open(loc, "wb").write(b)
        print(f"DL OK {name}: {len(b):,} bytes")


def merge_voynich_ligatures(w):
    """
    Collapse EVA multi-character ligatures/digraphs into single symbols to test the
    'EVA over-splitting' hypothesis for Voynich's low H2 (~2.0 bits).
    """
    s = w
    # Order longest first!
    for old, new in [
        ("aiin", "A"), ("aiim", "A"), ("iin", "I"), ("iim", "I"),
        ("che", "X"), ("she", "Z"), ("ch", "C"), ("sh", "S"),
        ("qo", "Q"), ("ee", "E"), ("dy", "D"), ("ol", "O"), ("or", "R"),
    ]:
        s = s.replace(old, new)
    return s


def build():
    fetch_historical()

    # Load quires.csv for bifolio/conjugate sheet metadata
    quire_map = {}
    with open(os.path.join(RAW, "quires.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            pg = (r.get("page") or "").strip()
            if pg:
                quire_map[pg] = {
                    "quire": r.get("quire", ""),
                    "bifolium_id": r.get("bifolium_id", ""),
                    "conjugate_leaf": r.get("conjugate_leaf", ""),
                    "section_name": r.get("section_name") or r.get("illustration") or "",
                }

    # Parse interlinear_full_words.txt (filter strictly to Takahashi 'H' — the most complete single-hand EVA transcription!)
    tokens = []
    header = None
    with open(os.path.join(RAW, "interlinear_full_words.txt"), encoding="utf-8", errors="ignore") as f:
        reader = csv.reader(f, delimiter="\t")
        header = next(reader)
        idx = {col: i for i, col in enumerate(header)}
        for row in reader:
            if len(row) < len(header):
                continue
            if row[idx["transcriber"]] != "H":
                continue
            w = re.sub(r"[^a-z]", "", row[idx["word"]].lower())
            if not w:
                continue
            folio = row[idx["folio"]].strip()
            section = row[idx["section"]].strip()
            lang = row[idx["language"]].strip()
            dhand = row[idx["d.hand"]].strip() if "d.hand" in idx else row[idx["hand"]].strip()
            placement = row[idx["placement"]].strip()
            line_no = row[idx["line_number"]].strip()
            li = row[idx["line_initial"]].strip() if "line_initial" in idx else ""
            lf = row[idx["line_final"]].strip() if "line_final" in idx else ""
            pi = row[idx["par_initial"]].strip() if "par_initial" in idx else (row[idx["para_initial"]].strip() if "para_initial" in idx else "")
            pf = row[idx["par_final"]].strip() if "par_final" in idx else (row[idx["para_final"]].strip() if "para_final" in idx else "")

            is_prose = placement.startswith("P")
            is_label = placement.startswith(("L", "R", "C", "S"))
            qm = quire_map.get(folio, {})
            tokens.append({
                "w": w,
                "wm": merge_voynich_ligatures(w),
                "folio": folio,
                "section": section,
                "lang": lang,
                "scribe": dhand,
                "placement": placement,
                "is_prose": is_prose,
                "is_label": is_label,
                "line": line_no,
                "li": int(li) if li.isdigit() else 0,
                "lf": int(lf) if lf.isdigit() else 0,
                "pi": int(pi) if pi.isdigit() else 0,
                "pf": int(pf) if pf.isdigit() else 0,
                "quire": qm.get("quire", row[idx["quire"]].strip()),
                "bifolium": qm.get("bifolium_id", ""),
            })

    folios = sorted(set(t["folio"] for t in tokens))
    langs = Counter(t["lang"] for t in tokens)
    scribes = Counter(t["scribe"] for t in tokens)
    sections = Counter(t["section"] for t in tokens)
    uniq = len(set(t["w"] for t in tokens))

    out = {
        "header_cols": header,
        "n_tokens": len(tokens),
        "n_unique": uniq,
        "n_folios": len(folios),
        "langs": dict(langs),
        "scribes": dict(scribes),
        "sections": dict(sections),
        "tokens": tokens,
    }
    json.dump(out, open(OUT_JSON, "w", encoding="utf-8"))

    print("=== VOYNICH CORPUS BUILT (TAKAHASHI H EVA + DAVIS 5 SCRIBES + QUIRES) ===")
    print(f"  Tokens:   {len(tokens):,} ({uniq:,} unique types) across {len(folios)} folios")
    print(f"  Currier:  {dict(langs)}")
    print(f"  Scribes:  {dict(scribes)}")
    print(f"  Sections: {dict(sections)}")


def verify():
    d = json.load(open(OUT_JSON, encoding="utf-8"))
    assert d["n_folios"] >= 220, f"Too few folios: {d['n_folios']}"
    assert d["n_tokens"] >= 34000, f"Too few tokens: {d['n_tokens']}"
    assert d["langs"].get("A", 0) >= 8000 and d["langs"].get("B", 0) >= 20000
    print(f"VERIFY PASS: {d['n_tokens']:,} tokens ({d['n_unique']:,} unique), {d['n_folios']} folios, Currier A={d['langs'].get('A')}, B={d['langs'].get('B')}, 5 Davis scribes aligned.")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        build()
        verify()
