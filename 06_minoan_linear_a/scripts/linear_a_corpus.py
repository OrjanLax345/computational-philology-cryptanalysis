import csv, json, os, re, sys, urllib.request
from collections import Counter

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)

URLS = {
    "LinearAInscriptions.js": "https://raw.githubusercontent.com/mwenge/lineara.xyz/master/LinearAInscriptions.js",
    "ideograms.js": "https://raw.githubusercontent.com/mwenge/lineara.xyz/master/ideograms.js",
    "annotations.js": "https://raw.githubusercontent.com/mwenge/lineara.xyz/master/annotations.js",
    "lb_words.csv": "https://raw.githubusercontent.com/InsiderPhD/Linear-B-Dataset/master/word-sets/words.csv",
    "lb_tablets.csv": "https://raw.githubusercontent.com/InsiderPhD/Linear-B-Dataset/master/tablet-sets/tablets.csv",
}

# Exact Unicode Aegean Numbers block (U+10107..U+10133) -> integer value
AEGEAN_NUM = {}
for i in range(9):
    AEGEAN_NUM[chr(0x10107 + i)] = i + 1              # 1..9
for i in range(9):
    AEGEAN_NUM[chr(0x10110 + i)] = (i + 1) * 10       # 10..90
for i in range(9):
    AEGEAN_NUM[chr(0x10119 + i)] = (i + 1) * 100      # 100..900
for i in range(9):
    AEGEAN_NUM[chr(0x10122 + i)] = (i + 1) * 1000     # 1000..9000
for i in range(9):
    AEGEAN_NUM[chr(0x1012B + i)] = (i + 1) * 10000    # 10000..90000

# Standard GORILA / Bennett / Unicode Linear A Fraction sign labels (U+10740..U+10755 = A701..A732)
# Named strictly by neutral Unicode codepoint / Bennett-GORILA letter (NEVER pre-baked numerical values!)
FRAC_CODE_NAMES = {
    0x10740: "A701_A", 0x10741: "A702_B", 0x10742: "A703_D", 0x10743: "A704_E",
    0x10744: "A705_F", 0x10745: "A706_H", 0x10746: "A707_J", 0x10747: "A708_K",
    0x10748: "A709_L", 0x10749: "A709_2_L2", 0x1074A: "A709_3_L3", 0x1074B: "A709_4_L4",
    0x1074C: "A709_6_L6", 0x1074D: "A710_W", 0x1074E: "A711_X", 0x1074F: "A712_Y",
    0x10750: "A713_OMEGA", 0x10751: "A714_ABB", 0x10752: "A715_BB", 0x10753: "A717_DD",
    0x10754: "A726_EY", 0x10755: "A732_JE",
}

LACUNA_CHAR = "\U0001076b"  # Linear A lacuna / broken sign marker in lineara.xyz


def download_all():
    for fn, url in URLS.items():
        loc = os.path.join(RAW, fn)
        if os.path.exists(loc) and os.path.getsize(loc) > 500:
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            data = urllib.request.urlopen(req, timeout=45).read()
        except Exception:
            req2 = urllib.request.Request(url.replace("/master/", "/main/"), headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req2, timeout=45).read()
        open(loc, "wb").write(data)
        print(f"DL OK {fn}: {len(data):,} bytes")


def parse_js_map(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"new\s+Map\s*\(\s*\[", txt)
    if not m:
        raise ValueError(f"Could not locate new Map([ in {path}")
    arr_str = txt[m.end() - 1:]
    arr_str = re.sub(r"\\u\{([0-9a-fA-F]+)\}", lambda m: chr(int(m.group(1), 16)), arr_str)
    arr_str = re.sub(r",\s*([\]}])", r"\1", arr_str)
    pairs, _ = json.JSONDecoder().raw_decode(arr_str)
    return pairs


def load_ideogram_map():
    return {k: v for k, v in parse_js_map(os.path.join(RAW, "ideograms.js"))}


SYL_3LET = {"NWA", "TWE", "DWE", "TWO", "PTE", "RAI", "RYA", "TYA", "SWA", "KWA"}


def is_commodity_ideogram(sym):
    """True ONLY for true commodity/entity ideograms (GRA, VIN, OLIV, OLE, VIR, CAP, ligatures A+B), NOT syllabograms like PA₃, RA₂, NWA, or embedded *nnn signs."""
    if not sym:
        return True
    if "+" in sym:
        return True
    # Strip subscript digits (PA₃ -> PA, RA₂ -> RA)
    base = re.sub(r"[₀₁₂₃₄₅₆₇₈₉0-9]", "", sym)
    if base in SYL_3LET:
        return False
    # True alphabetic commodity ideograms are 3+ uppercase letters (GRA, VIN, OLIV, OLE, CYP, FIC, VIR, CAP, AROM, GAL, etc.)
    if len(base) >= 3 and base.isalpha() and base.isupper():
        return True
    return False


def parse_raw_unicode_line(line_str, ideo_map):
    """
    Parse a raw Unicode Linear A line from parsedInscription into exact BLIND tokens:
      - syllabic words (contiguous Linear A syllabograms -> hyphenated phonetics)
      - ideograms / ligatures (GRA, VIN, OLIV, OLE, VIR+KA, etc.)
      - exact Aegean integer values (sum of adjacent Aegean numeral chars)
      - BLIND raw Linear A fraction glyph IDs (U+10740..U+10755 -> neutral label like 'A707_J', ZERO pre-baked values!)
      - lacuna markers (U+1076b)
    """
    tokens = []
    i = 0
    n = len(line_str)
    while i < n:
        ch = line_str[i]
        cp = ord(ch)
        if ch.isspace():
            i += 1
            continue
        if ch in ("𐄁", "𐄀", "·", ".", ","):
            tokens.append({"kind": "PUNCT", "val": ch})
            i += 1
            continue
        if ch == LACUNA_CHAR:
            tokens.append({"kind": "LACUNA", "val": "LAC"})
            i += 1
            continue
        if ch in AEGEAN_NUM:
            val = 0
            raw = []
            while i < n and line_str[i] in AEGEAN_NUM:
                val += AEGEAN_NUM[line_str[i]]
                raw.append(line_str[i])
                i += 1
            tokens.append({"kind": "INT", "val": val, "raw": "".join(raw)})
            continue
        if 0x10740 <= cp <= 0x10767:
            lbl = FRAC_CODE_NAMES.get(cp, f"U{cp:05X}")
            tokens.append({"kind": "FRAC", "val": lbl, "raw": ch, "cp": f"U+{cp:05X}"})
            i += 1
            continue
        sym = ideo_map.get(ch)
        if sym and not is_commodity_ideogram(sym):
            # Collect contiguous syllabograms / phonetic signs (including embedded undeciphered *301, *306, *118!)
            syls = []
            raws = []
            while i < n:
                c2 = line_str[i]
                cp2 = ord(c2)
                if c2.isspace() or c2 in ("𐄁", "𐄀", LACUNA_CHAR) or c2 in AEGEAN_NUM or (0x10740 <= cp2 <= 0x10767):
                    break
                s2 = ideo_map.get(c2)
                if not s2 or is_commodity_ideogram(s2):
                    break
                syls.append(s2)
                raws.append(c2)
                i += 1
            if syls:
                # If single undeciphered *nnn sign alone before a number, treat as IDEOGRAM; otherwise SYLLABIC
                if len(syls) == 1 and syls[0].startswith("*"):
                    tokens.append({"kind": "IDEOGRAM", "val": syls[0], "raw": raws[0]})
                else:
                    tokens.append({"kind": "SYLLABIC", "val": "-".join(syls), "syls": syls, "raw": "".join(raws)})
                continue
        tokens.append({"kind": "IDEOGRAM", "val": sym or f"U{cp:05X}", "raw": ch})
        i += 1
    return tokens


def parse_linear_b():
    """Parse both Linear B dictionary (words.csv) and full running tablet corpus (tablets.csv)."""
    lb_dict_words = []
    with open(os.path.join(RAW, "lb_words.csv"), encoding="utf-8", errors="replace") as f:
        r = csv.DictReader(f)
        for row in r:
            w = (row.get("word") or "").strip().lower()
            w = re.sub(r"[()\[\]]", "", w)
            if re.match(r"^[a-z0-9*]+(?:-[a-z0-9*]+)+$", w):
                lb_dict_words.append({"word": w, "definition": (row.get("definition") or "").strip()})

    lb_running_words = []
    n_tablets = 0
    with open(os.path.join(RAW, "lb_tablets.csv"), encoding="utf-8", errors="replace") as f:
        r = csv.DictReader(f, delimiter=";")
        for row in r:
            n_tablets += 1
            insc = (row.get("inscription") or "").strip().lower()
            if not insc:
                continue
            for chunk in re.split(r"[\s,;/]+", insc):
                c = re.sub(r"[()\[\].?]", "", chunk).strip("-")
                if "-" in c and re.match(r"^[a-z0-9*]+(?:-[a-z0-9*]+)+$", c):
                    lb_running_words.append(c)

    return {
        "n_dict_entries": len(lb_dict_words),
        "n_tablets": n_tablets,
        "n_running_tokens": len(lb_running_words),
        "n_running_unique": len(set(lb_running_words)),
        "dict_words": lb_dict_words,
        "running_words": lb_running_words,
    }


def build():
    download_all()
    ideo_map = load_ideogram_map()
    raw_inscr = parse_js_map(os.path.join(RAW, "LinearAInscriptions.js"))

    records = []
    kind_counts = Counter()
    frac_counts = Counter()
    site_counts = Counter()
    support_counts = Counter()
    syllabic_all = []
    syllabic_multi = []

    for name, obj in raw_inscr:
        pi_txt = obj.get("parsedInscription") or obj.get("transcription") or ""
        raw_lines = [parse_raw_unicode_line(ln, ideo_map) for ln in pi_txt.split("\n")]
        flat_toks = []
        for ln in raw_lines:
            for t in ln:
                flat_toks.append(t)
                kind_counts[t["kind"]] += 1
                if t["kind"] == "FRAC":
                    frac_counts[t["val"]] += 1
                elif t["kind"] == "SYLLABIC":
                    syllabic_all.append(t["val"])
                    if len(t["syls"]) >= 2:
                        syllabic_multi.append(t["val"])

        site = (obj.get("site") or "Unknown").strip()
        support = (obj.get("support") or "Unknown").strip()
        site_counts[site] += 1
        support_counts[support] += 1

        records.append({
            "id": name,
            "site": site,
            "support": support,
            "scribe": (obj.get("scribe") or "Unknown").strip(),
            "context": (obj.get("context") or "").strip(),
            "findspot": (obj.get("findspot") or "").strip(),
            "parsedInscription": pi_txt,
            "transliteratedWords": obj.get("transliteratedWords") or [],
            "raw_lines": raw_lines,
        })

    lb = parse_linear_b()

    out_la = {
        "n_inscriptions": len(records),
        "token_kind_counts": dict(kind_counts),
        "n_syllabic_all": len(syllabic_all),
        "n_syllabic_multi": len(syllabic_multi),
        "n_unique_multi": len(set(syllabic_multi)),
        "top_sites": dict(site_counts.most_common(15)),
        "supports": dict(support_counts.most_common(15)),
        "blind_raw_fractions": dict(frac_counts.most_common(30)),
        "inscriptions": records,
    }
    json.dump(out_la, open(os.path.join(BASE, "linear_a_parsed.json"), "w", encoding="utf-8"))
    json.dump(lb, open(os.path.join(BASE, "linear_b_parsed.json"), "w", encoding="utf-8"))

    print("=== WORKSTREAM 1: LINEAR A (BLIND RAW UNICODE) + LINEAR B CALIBRATION CORPUS ===")
    print(f"  Linear A Inscriptions: {len(records):,} ({site_counts['Haghia Triada']} Hagia Triada, {support_counts['Tablet']} Tablets, {support_counts['Stone vessel']} Stone vessels)")
    print(f"  Raw Unicode Tokens:    {dict(kind_counts)}")
    print(f"  Syllabic (>=2 syl):    {len(syllabic_multi):,} tokens ({len(set(syllabic_multi)):,} unique multi-syllable words)")
    print(f"  BLIND Raw Fractions:   {dict(frac_counts.most_common(16))}")
    print(f"  Linear B Calibration:  {lb['n_tablets']:,} tablets -> {lb['n_running_tokens']:,} running tokens ({lb['n_running_unique']:,} unique), {lb['n_dict_entries']:,} dict lemmas")


def verify():
    la = json.load(open(os.path.join(BASE, "linear_a_parsed.json"), encoding="utf-8"))
    lb = json.load(open(os.path.join(BASE, "linear_b_parsed.json"), encoding="utf-8"))
    assert la["n_inscriptions"] >= 1700
    assert la["n_syllabic_all"] >= 2000
    assert la["n_syllabic_multi"] >= 1250
    assert sum(la["blind_raw_fractions"].values()) >= 400
    assert lb["n_running_tokens"] >= 15000
    print(f"VERIFY PASS: {la['n_inscriptions']:,} Linear A inscriptions ({la['n_syllabic_all']:,} syllabic tokens, {sum(la['blind_raw_fractions'].values())} raw fraction signs) + {lb['n_running_tokens']:,} Linear B running calibration tokens.")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        build()
        verify()
