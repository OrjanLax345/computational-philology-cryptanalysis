"""
Track 1: Clean Deduplicated Meroitic Corpus & Multi-Family Comparative Lexicon Builder.
- Downloads authentic open-license Meroitic inscriptions from MikeKovetsky/meroitic
  (core + Karanog + Faras + Meroe + MI1/MI2 + JEA4/11) and unpadded royal narratives
  from Joshua-Otten/Meroitic-Corpus (STRICTLY REJECTING synthetic mero-corpus.txt).
- Downloads KELLIA Comprehensive Coptic Lexicon (v1.2, 12.3 MB) + egyptian_etymologies.tab,
  DigitalOldNubianCorpus sample XML, and extracts NES + Beja + Greek + 4 negative-control
  outgroups (Finnish, Basque, Japanese, Swahili/Bantu) from lexibank/asjp.
- Strictly deduplicates all Meroitic inscriptions by canonical REM ID & text hash,
  normalizes transliterations, and emits meroitic_corpus_clean.json + comparative caches.
"""
import csv
import hashlib
import io
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

OUT = os.environ.get("MEROITIC_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(OUT, "raw")
os.makedirs(RAW, exist_ok=True)


def fetch(url, fname):
    loc = os.path.join(RAW, fname)
    if os.path.exists(loc) and os.path.getsize(loc) > 100:
        return loc
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (ComputationalPhilology/1.0)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    open(loc, "wb").write(data)
    print(f"  [DL] {fname} ({len(data):,} bytes)")
    return loc


# 1. MikeKovetsky/meroitic authentic open-license files
MK_BASE = "https://raw.githubusercontent.com/MikeKovetsky/meroitic/main/"
MK_FILES = [
    ("data/inscriptions.jsonl", "mk_inscriptions.jsonl"),
    ("data/gold_lexicon.json", "mk_gold_lexicon.json"),
    ("data/gold_morphology.json", "mk_gold_morphology.json"),
    ("data/nes/meroitic_wiktionary.tsv", "mk_meroitic_wiktionary.tsv"),
    ("data/expansion/karanog/griffith_karanog.jsonl", "mk_karanog.jsonl"),
    ("data/expansion/faras/griffith_faras.jsonl", "mk_faras.jsonl"),
    ("data/expansion/griffith_meroe.jsonl", "mk_meroe.jsonl"),
    ("data/expansion/griffith_mi1a.jsonl", "mk_mi1a.jsonl"),
    ("data/expansion/griffith_mi1b.jsonl", "mk_mi1b.jsonl"),
    ("data/expansion/griffith_mi2a.jsonl", "mk_mi2a.jsonl"),
    ("data/expansion/griffith_mi2b.jsonl", "mk_mi2b.jsonl"),
    ("data/expansion/jea/griffith_jea11.jsonl", "mk_jea11.jsonl"),
    ("data/expansion/jea/griffith_jea4.jsonl", "mk_jea4.jsonl"),
    ("data/expansion/jea/griffith1917_rem1003.txt", "mk_griffith1917_rem1003.txt"),
]

# 2. Joshua-Otten/Meroitic-Corpus unpadded primary narratives & bilingual dicts ONLY (NO mero-corpus.txt!)
JO_BASE = "https://raw.githubusercontent.com/Joshua-Otten/Meroitic-Corpus/main/"
JO_FILES = [
    ("Data/HamadabStelaOfAmanirenasNarrative.txt", "jo_hamadab_rem1003.txt"),
    ("Data/TanyidamaniNarrative.txt", "jo_tanyidamani_rem1044.txt"),
    ("Data/KalabshaMeroiticInscriptionOfKharamadoyeNarrative.txt", "jo_kharamadoye_rem0094.txt"),
    ("Data/Kalabsha_Millet.txt", "jo_kalabsha_millet.txt"),
    ("Data/MilletExamples.txt", "jo_millet_examples.txt"),
    ("Data/RillyExamples.txt", "jo_rilly_examples.txt"),
    ("Data/LobbanVocabList.txt", "jo_lobban_vocab.txt"),
    ("bilingual_dicts/nouns_mr-eg.txt", "jo_nouns_mr_eg.txt"),
    ("bilingual_dicts/verb_mr-eg.txt", "jo_verb_mr_eg.txt"),
    ("bilingual_dicts/adj_mr-eg.txt", "jo_adj_mr_eg.txt"),
    ("bilingual_dicts/titularies_mr-eg.dict", "jo_titularies_mr_eg.dict"),
    ("bilingual_dicts/num_mr-eg.dict", "jo_num_mr_eg.dict"),
    ("bilingual_dicts/names_mr-eg.txt", "jo_names_mr_eg.txt"),
    ("bilingual_dicts/prep_mr-eg.txt", "jo_prep_mr_eg.txt"),
]

# 3. KELLIA Comprehensive Coptic Lexicon + Egyptian Etymologies + DITCON Old Nubian
KELLIA_BASE = "https://raw.githubusercontent.com/KELLIA/dictionary/master/"
KELLIA_FILES = [
    ("xml/Comprehensive_Coptic_Lexicon-v1.2-2020.xml", "kellia_coptic_v1.2.xml"),
    ("data/egyptian_etymologies.tab", "kellia_egyptian_etymologies.tab"),
    ("data/supplemental_entries.tab", "kellia_supplemental_entries.tab"),
]

print("=== Downloading open primary Meroitic & comparative sources ===")
for rel, fn in MK_FILES:
    fetch(MK_BASE + rel, fn)
for rel, fn in JO_FILES:
    fetch(JO_BASE + rel, fn)
for rel, fn in KELLIA_FILES:
    try:
        fetch(KELLIA_BASE + rel, fn)
    except Exception:
        fetch(KELLIA_BASE.replace("/master/", "/main/") + rel, fn)

fetch("https://raw.githubusercontent.com/somiyagawa/DigitalOldNubianCorpus/master/oldNubianCorpusSampleTest.xml", "ditcon_old_nubian_sample.xml")


def extract_text_from_rec(rec):
    for k in ("text_corpus", "open_text", "text", "text_std", "transcription", "transliteration", "meroitic", "raw_text"):
        v = rec.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    lines = rec.get("lines")
    if isinstance(lines, dict) and lines:
        return " ".join(str(v) for _, v in sorted(lines.items(), key=lambda kv: int(kv[0]) if str(kv[0]).isdigit() else 999))
    if isinstance(lines, list) and lines:
        return " ".join(str(x) for x in lines if str(x).strip())
    return ""


def norm_rem_id(rec, src_name, idx):
    raw_id = rec.get("rem") or rec.get("rem_id") or rec.get("id") or rec.get("label") or rec.get("number")
    if isinstance(raw_id, list):
        raw_id = raw_id[0] if raw_id else None
    if not raw_id or str(raw_id).strip() in ("", "None"):
        return f"{src_name}_{idx:04d}"
    s = str(raw_id).strip()
    m = re.search(r"(?:REM\s*)?0*(\d+[A-Za-z]?)$", s, re.I)
    if m and (s.isdigit() or "REM" in s.upper() or re.fullmatch(r"\d+[A-Za-z]?", s)):
        body = m.group(1)
        num = re.match(r"\d+", body).group(0)
        suf = body[len(num):].upper()
        return f"REM_{int(num):04d}{suf}"
    return f"{src_name}_{re.sub(r'[^A-Za-z0-9]+', '_', s)}"


def tokenize_meroitic(text):
    # Preserve exact case-sensitive Rilly/corpus tokens (S=se, N=ne, X=h/x, etc.)!
    clean = re.sub(r"\(\d+\)", " ", text)
    clean = re.sub(r"\[\s*[.\-?0-9\s]+\s*\]", " ", clean)
    clean = clean.replace("[", "").replace("]", "").replace("(", "").replace(")", "")
    clean = re.sub(r"[/:;,!?|]+", " ", clean)
    toks = []
    for raw_t in re.split(r"\s+", clean):
        # Skip tokens containing heavy damage '...'
        if ".." in raw_t:
            continue
        t = re.sub(r"[^A-Za-z0-9\-_=']", "", raw_t).strip("-_=.'")
        if not t:
            continue
        if re.fullmatch(r"\d+", t):
            continue
        if len(t) == 1 and t not in ("a", "e", "i", "o", "s", "l", "S", "N"):
            continue
        toks.append(t)
    return toks


# Merge and strictly deduplicate ALL JSONL inscription files
jsonl_sources = [
    ("core", "mk_inscriptions.jsonl"),
    ("karanog", "mk_karanog.jsonl"),
    ("faras", "mk_faras.jsonl"),
    ("meroe", "mk_meroe.jsonl"),
    ("mi1a", "mk_mi1a.jsonl"),
    ("mi1b", "mk_mi1b.jsonl"),
    ("mi2a", "mk_mi2a.jsonl"),
    ("mi2b", "mk_mi2b.jsonl"),
    ("jea11", "mk_jea11.jsonl"),
    ("jea4", "mk_jea4.jsonl"),
]

by_rem = {}
seen_hashes = set()
raw_rows_read = 0
dups_skipped = 0

for src_name, fn in jsonl_sources:
    fp = os.path.join(RAW, fn)
    with open(fp, encoding="utf-8", errors="ignore") as f:
        for idx, line in enumerate(f):
            line = line.strip()
            if not line:
                continue
            raw_rows_read += 1
            rec = json.loads(line)
            rid = norm_rem_id(rec, src_name, idx)
            txt = extract_text_from_rec(rec)
            if not txt:
                continue
            h = hashlib.sha256(re.sub(r"\s+", " ", txt.lower()).encode("utf-8")).hexdigest()[:16]
            if rid in by_rem or h in seen_hashes:
                # Keep the richer version if same REM ID has longer text
                if rid in by_rem and len(txt) > len(by_rem[rid]["text"]):
                    by_rem[rid]["text"] = txt
                    by_rem[rid]["tokens"] = tokenize_meroitic(txt)
                    by_rem[rid]["n_tokens"] = len(by_rem[rid]["tokens"])
                    by_rem[rid]["source"] = src_name
                dups_skipped += 1
                continue
            seen_hashes.add(h)
            toks = tokenize_meroitic(txt)
            by_rem[rid] = {
                "rem_id": rid,
                "source": src_name,
                "site": rec.get("site") or rec.get("provenance") or rec.get("findspot") or "",
                "genre": rec.get("kind") or rec.get("genre") or rec.get("object") or rec.get("type") or "",
                "date": rec.get("date") or rec.get("period") or "",
                "text": txt,
                "tokens": toks,
                "n_tokens": len(toks),
            }

all_toks = [t for r in by_rem.values() for t in r["tokens"]]
unique_toks = Counter(all_toks)  # case-sensitive!
print(f"\n=== Meroitic Clean Deduplicated Corpus Summary ===")
print(f"  Raw JSONL rows scanned: {raw_rows_read}")
print(f"  Duplicates skipped:     {dups_skipped}")
print(f"  Unique authentic texts: {len(by_rem)}")
print(f"  Total running tokens:   {len(all_toks):,}")
print(f"  Unique surface types:   {len(unique_toks):,}")
print(f"  By source:              {Counter(r['source'] for r in by_rem.values())}")
print(f"  Top 15 tokens:          {unique_toks.most_common(15)}")

# Parse KELLIA Coptic XML into a compact JSON lookup (lemma, Coptic script, translit, English gloss, Egyptian etymology)
print("\n=== Parsing KELLIA Coptic Lexicon + Egyptian Etymologies ===")
etym_map = {}
with open(os.path.join(RAW, "kellia_egyptian_etymologies.tab"), encoding="utf-8", errors="ignore") as f:
    for line in f:
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 2:
            etym_map[parts[0].strip()] = parts[1:]

# Coptic to rough Latin/IPA phonetic transcription for comparative alignment
COPTIC_MAP = {
    "ⲁ": "a", "ⲃ": "b", "ⲅ": "g", "ⲇ": "d", "ⲉ": "e", "ⲍ": "z", "ⲏ": "e", "ⲑ": "th",
    "ⲓ": "i", "ⲕ": "k", "ⲗ": "l", "ⲙ": "m", "ⲛ": "n", "ⲝ": "ks", "ⲟ": "o", "ⲡ": "p",
    "ⲣ": "r", "ⲥ": "s", "ⲧ": "t", "ⲩ": "u", "ⲫ": "ph", "ⲭ": "kh", "ⲯ": "ps", "ⲱ": "o",
    "ϣ": "sh", "ϥ": "f", "ϧ": "x", "ϩ": "h", "ϫ": "j", "ϭ": "k", "ϯ": "ti",
}


def coptic_to_latin(s):
    out = []
    for ch in s.lower():
        if ch in COPTIC_MAP:
            out.append(COPTIC_MAP[ch])
        elif ch.isascii() and ch.isalpha():
            out.append(ch)
    return "".join(out)


coptic_entries = []
tree = ET.parse(os.path.join(RAW, "kellia_coptic_v1.2.xml"))
root = tree.getroot()
ns = {"t": "http://www.tei-c.org/ns/1.0"}
for entry in root.findall(".//t:entry", ns):
    eid = entry.attrib.get("{http://www.w3.org/XML/1998/namespace}id", "")
    # Grab Sahidic/head orthography
    orths = [o.text.strip() for o in entry.findall(".//t:form/t:orth", ns) if o.text and o.text.strip()]
    if not orths:
        continue
    pos_el = entry.find(".//t:gramGrp/t:pos", ns)
    pos = pos_el.text.strip() if (pos_el is not None and pos_el.text) else ""
    glosses = []
    for cit in entry.findall(".//t:sense/t:cit[@xml:lang='en']/t:quote", {"t": "http://www.tei-c.org/ns/1.0", "xml": "http://www.w3.org/XML/1998/namespace"}):
        if cit.text and cit.text.strip():
            glosses.append(cit.text.strip())
    if not glosses:
        for g in entry.findall(".//t:sense//t:quote", ns):
            if g.text and g.text.strip():
                glosses.append(g.text.strip())
                break
    # Egyptian etymon if present in <etym>
    etym_el = entry.find(".//t:etym//t:mentioned", ns)
    eg_etym = etym_el.text.strip() if (etym_el is not None and etym_el.text) else ""
    head = orths[0]
    lat = coptic_to_latin(head)
    if len(lat) >= 2:
        coptic_entries.append({
            "id": eid,
            "coptic": head,
            "latin": lat,
            "pos": pos,
            "gloss": "; ".join(glosses[:3])[:180],
            "egyptian_etym": eg_etym,
        })

print(f"  Parsed {len(coptic_entries):,} Coptic lexicon entries from KELLIA XML (Egyptian etym rows: {len(etym_map):,}).")
open(os.path.join(OUT, "kellia_coptic_parsed.json"), "w", encoding="utf-8").write(json.dumps(coptic_entries, ensure_ascii=False))

# Download ASJP languages.csv and stream-filter forms.csv for NES + Beja + Greek + 4 Negative Controls!
print("\n=== Extracting NES, Beja, Greek & 4 Negative Controls from lexibank/asjp ===")
ASJP_BASE = "https://raw.githubusercontent.com/lexibank/asjp/master/cldf/"
lang_fp = fetch(ASJP_BASE + "languages.csv", "asjp_languages.csv")
param_fp = fetch(ASJP_BASE + "parameters.csv", "asjp_parameters.csv")

param_map = {}
with open(param_fp, encoding="utf-8") as f:
    for row in csv.DictReader(f):
        param_map[row["ID"]] = row.get("Concepticon_Gloss") or row.get("Name") or row["ID"]

# Target language glottocodes / names
TARGET_GROUPS = {
    "NES_Nubian": ["nobi1240", "dong1288", "kenu1236", "mido1242", "birg1239", "dill1242", "ghul1239", "kada1285", "kark1257", "wali1262", "dair1239"],
    "NES_Nara": ["nara1262"],
    "NES_Taman": ["tama1338", "mara1402", "sung1252", "assu1238"],
    "NES_Nyima": ["nyim1244", "afit1238"],
    "Contact_Beja": ["beja1238"],
    "Contact_Greek": ["mode1248", "anci1242"],
    "Contact_Egyptian_Coptic": ["copt1239"],
    "NegCtrl_Finnish": ["finn1318"],
    "NegCtrl_Basque": ["basq1248"],
    "NegCtrl_Japanese": ["nucl1643"],
    "NegCtrl_Swahili": ["swah1253"],
}
glotto_to_group = {g: grp for grp, gls in TARGET_GROUPS.items() for g in gls}
wanted_lang_ids = {}
with open(lang_fp, encoding="utf-8") as f:
    for row in csv.DictReader(f):
        gl = row.get("Glottocode", "")
        if gl in glotto_to_group:
            wanted_lang_ids[row["ID"]] = {
                "group": glotto_to_group[gl],
                "name": row.get("Name", ""),
                "glottocode": gl,
            }
print(f"  Matched {len(wanted_lang_ids)} ASJP doculects across {len(set(v['group'] for v in wanted_lang_ids.values()))} target/control groups.")

# Stream forms.csv without saving the full 51 MB file if not needed, keeping only wanted rows!
asjp_out = {grp: [] for grp in TARGET_GROUPS}
req = urllib.request.Request(ASJP_BASE + "forms.csv", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=120) as resp:
    reader = csv.DictReader(io.TextIOWrapper(resp, encoding="utf-8", errors="ignore"))
    for row in reader:
        lid = row.get("Language_ID", "")
        if lid in wanted_lang_ids:
            meta = wanted_lang_ids[lid]
            asjp_out[meta["group"]].append({
                "lang": meta["name"],
                "glottocode": meta["glottocode"],
                "concept": param_map.get(row.get("Parameter_ID", ""), row.get("Parameter_ID", "")),
                "form": row.get("Form", ""),
                "asjp": row.get("Value", row.get("Form", "")),
            })

for grp, rows in asjp_out.items():
    print(f"    {grp:24s}: {len(rows):4d} forms")

open(os.path.join(OUT, "asjp_comparative.json"), "w", encoding="utf-8").write(json.dumps(asjp_out, indent=2, ensure_ascii=False))

# Emit master clean deduplicated Meroitic corpus JSON
master = {
    "campaign": "Meroitic Full-Force Computational Linguistics — Track 1 Clean Deduplicated Corpus",
    "synthetic_mero_corpus_excluded": True,
    "n_inscriptions": len(by_rem),
    "n_running_tokens": len(all_toks),
    "n_unique_types": len(unique_toks),
    "source_counts": dict(Counter(r["source"] for r in by_rem.values())),
    "inscriptions": list(by_rem.values()),
}
open(os.path.join(OUT, "meroitic_corpus_clean.json"), "w", encoding="utf-8").write(json.dumps(master, indent=2, ensure_ascii=False))
print(f"\nSAVED meroitic_corpus_clean.json ({len(by_rem)} unique authentic inscriptions, {len(all_toks):,} tokens)!")
