import os, re, sys, json, sqlite3, subprocess, unicodedata, urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

BASE_DIR = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\herculaneum"
CORPUS_DIR = os.path.join(BASE_DIR, "corpus")
DCLP_REPO = os.path.join(CORPUS_DIR, "idp_data")
PERSEUS_DIR = os.path.join(CORPUS_DIR, "perseus")
DB_PATH = os.path.join(BASE_DIR, "herc_concordance.db")
os.makedirs(PERSEUS_DIR, exist_ok=True)

PERSEUS_RAW = "https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/master/data/"
PERSEUS_FILES = [
    ("Diogenes Laertius", "Lives of Eminent Philosophers", "tlg0004/tlg001/tlg0004.tlg001.perseus-grc2.xml"),
    ("Plato", "Republic", "tlg0059/tlg030/tlg0059.tlg030.perseus-grc2.xml"),
    ("Aristotle", "Nicomachean Ethics", "tlg0086/tlg010/tlg0086.tlg010.perseus-grc2.xml"),
    ("Aristotle", "Eudemian Ethics", "tlg0086/tlg009/tlg0086.tlg009.perseus-grc2.xml"),
    ("Aristotle", "Metaphysics", "tlg0086/tlg025/tlg0086.tlg025.perseus-grc2.xml"),
    ("Aristotle", "Rhetoric", "tlg0086/tlg038/tlg0086.tlg038.perseus-grc2.xml"),
    ("Aristotle", "Politics", "tlg0086/tlg035/tlg0086.tlg035.perseus-grc2.xml"),
    ("Epictetus", "Discourses", "tlg0557/tlg001/tlg0557.tlg001.perseus-grc1.xml"),
    ("Epictetus", "Enchiridion", "tlg0557/tlg002/tlg0557.tlg002.perseus-grc1.xml"),
    ("Marcus Aurelius", "Meditations", "tlg0562/tlg001/tlg0562.tlg001.perseus-grc2.xml"),
    ("Plutarch", "De Stoicorum repugnantiis", "tlg0007/tlg136/tlg0007.tlg136.perseus-grc2.xml"),
    ("Plutarch", "De communibus notitiis", "tlg0007/tlg138/tlg0007.tlg138.perseus-grc2.xml"),
    ("Plutarch", "Non posse suaviter vivi (Epicurus)", "tlg0007/tlg139/tlg0007.tlg139.perseus-grc2.xml"),
    ("Plutarch", "Adversus Colotem (Epicurus)", "tlg0007/tlg140/tlg0007.tlg140.perseus-grc2.xml"),
    ("Plutarch", "An recte dictum sit latenter esse vivendum", "tlg0007/tlg141/tlg0007.tlg141.perseus-grc2.xml"),
]


def norm_greek(s):
    """Strip diacritics, lowercase, normalize final sigma, keep only Greek letters and spaces."""
    if not s:
        return ""
    nfd = unicodedata.normalize("NFD", s)
    out = []
    for ch in nfd:
        if unicodedata.combining(ch):
            continue
        cl = ch.lower()
        if cl == "ς":
            cl = "σ"
        if "\u03b1" <= cl <= "\u03c9":
            out.append(cl)
        elif cl.isspace():
            out.append(" ")
    return re.sub(r"\s+", " ", "".join(out)).strip()


def norm_greek_nospace(s):
    return norm_greek(s).replace(" ", "")


def fetch_dclp():
    dclp_dir = os.path.join(DCLP_REPO, "DCLP")
    if os.path.isdir(dclp_dir) and len(os.listdir(dclp_dir)) > 5:
        print(f"DCLP already present at {dclp_dir}")
        return dclp_dir
    os.makedirs(CORPUS_DIR, exist_ok=True)
    if not os.path.isdir(os.path.join(DCLP_REPO, ".git")):
        print("Sparse-cloning github.com/papyri/idp.data (DCLP only)...")
        subprocess.run(
            ["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse",
             "https://github.com/papyri/idp.data.git", DCLP_REPO],
            check=True,
        )
    subprocess.run(["git", "-C", DCLP_REPO, "sparse-checkout", "set", "DCLP"], check=True)
    print("DCLP checkout complete.")
    return dclp_dir


def fetch_perseus():
    downloaded = []
    for author, work, rel in PERSEUS_FILES:
        fn = os.path.basename(rel)
        local = os.path.join(PERSEUS_DIR, fn)
        if not (os.path.exists(local) and os.path.getsize(local) > 2000):
            # Try grc2, grc1, opp-grc1 fallback if needed
            candidates = [rel]
            if "perseus-grc2.xml" in rel:
                candidates.append(rel.replace("perseus-grc2.xml", "perseus-grc1.xml"))
            elif "perseus-grc1.xml" in rel:
                candidates.append(rel.replace("perseus-grc1.xml", "perseus-grc2.xml"))
            ok = False
            for c in candidates:
                try:
                    req = urllib.request.Request(PERSEUS_RAW + c, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=30) as r:
                        b = r.read()
                    if len(b) > 2000:
                        open(local, "wb").write(b)
                        ok = True
                        print(f"  Downloaded {fn} ({len(b)//1024} KB)")
                        break
                except Exception:
                    continue
            if not ok:
                print(f"  [WARN] Could not fetch {rel}")
                continue
        downloaded.append((author, work, local))
    return downloaded


def extract_xml_text(elem):
    parts = []
    for t in elem.itertext():
        if t:
            parts.append(t)
    return " ".join(parts)


def parse_dclp_herculaneum(dclp_dir):
    """Scan all DCLP XML files; index ALL Herculaneum papyri (P.Herc.) + collect general Greek vocab."""
    herc_docs = []
    all_vocab = Counter()
    total_xml = 0
    parse_err = 0

    for root_dir, _, files in os.walk(dclp_dir):
        for fn in files:
            if not fn.endswith(".xml"):
                continue
            total_xml += 1
            path = os.path.join(root_dir, fn)
            try:
                raw_bytes = open(path, "rb").read()
            except Exception:
                parse_err += 1
                continue
            # Fast byte pre-check for Herculaneum / P.Herc.
            is_herc = (b"Herc" in raw_bytes or b"herc" in raw_bytes or b"Ercolano" in raw_bytes or b"Philodem" in raw_bytes or b"Epicur" in raw_bytes)
            if not is_herc:
                continue
            try:
                tree = ET.fromstring(raw_bytes)
            except Exception:
                parse_err += 1
                continue

            ns = {"tei": "http://www.tei-c.org/ns/1.0"}
            title_el = tree.find(".//tei:titleStmt/tei:title", ns)
            title = "".join(title_el.itertext()).strip() if title_el is not None else fn
            idnos = ["".join(el.itertext()).strip() for el in tree.findall(".//tei:publicationStmt/tei:idno", ns)]
            tm_id = ""
            for el in tree.findall(".//tei:publicationStmt/tei:idno", ns):
                if el.attrib.get("type") == "TM":
                    tm_id = "".join(el.itertext()).strip()

            # Check provenance / title / idnos for P.Herc. number
            header_text = title + " " + " ".join(idnos)
            m_pherc = re.search(r"P\.?\s*Herc\.?\s*([0-9]+[A-Za-z]?|Paris\s*[0-9]+)", header_text, re.I)
            pherc_no = m_pherc.group(1).replace(" ", "") if m_pherc else ""

            # Author / work from bibl or title
            author_el = tree.find(".//tei:bibl[@type='ancient']//tei:author", ns)
            author = "".join(author_el.itertext()).strip() if author_el is not None else ""
            if not author:
                if "Philodem" in header_text: author = "Philodemus"
                elif "Epicur" in header_text: author = "Epicurus"
                elif "Demetri" in header_text: author = "Demetrius Laco"
                elif "Polystrat" in header_text: author = "Polystratus"
                elif "Chrysipp" in header_text: author = "Chrysippus"
                elif "Metrodor" in header_text: author = "Metrodorus"
                else: author = "Incertus"

            edition = tree.find(".//tei:div[@type='edition']", ns)
            if edition is None:
                continue
            # Remove apparatus / note / gap tags text cleanly? Keep letters inside supplied/unclear/ab
            raw_grc = extract_xml_text(edition)
            norm = norm_greek(raw_grc)
            words = [w for w in norm.split() if len(w) >= 2]
            if not words and not pherc_no:
                continue
            for w in words:
                all_vocab[w] += 1

            rel_id = os.path.relpath(path, dclp_dir).replace("\\", "_").replace("/", "_")
            doc_id = f"DCLP_{os.path.splitext(rel_id)[0]}"
            herc_docs.append({
                "doc_id": doc_id,
                "source": "DCLP",
                "pherc_no": pherc_no,
                "tm_id": tm_id,
                "author": author,
                "work": title[:160],
                "title": title[:240],
                "raw_text": raw_grc[:120000],
                "norm_text": norm,
                "n_words": len(words),
            })

    print(f"DCLP scan: {total_xml} total XMLs, {len(herc_docs)} Herculaneum/Epicurean docs indexed ({parse_err} parse errors)")
    return herc_docs, all_vocab


def parse_perseus_files(files):
    docs = []
    vocab = Counter()
    for author, work, path in files:
        try:
            tree = ET.parse(path).getroot()
        except Exception as e:
            print(f"  [ERR] Failed to parse {path}: {e}")
            continue
        body = None
        for el in tree.iter():
            if el.tag.endswith("body"):
                body = el
                break
        if body is None:
            body = tree
        raw_grc = extract_xml_text(body)
        norm = norm_greek(raw_grc)
        words = [w for w in norm.split() if len(w) >= 2]
        for w in words:
            vocab[w] += 1
        doc_id = f"PERSEUS_{os.path.splitext(os.path.basename(path))[0]}"
        docs.append({
            "doc_id": doc_id,
            "source": "PERSEUS",
            "pherc_no": "",
            "tm_id": "",
            "author": author,
            "work": work,
            "title": f"{author}, {work}",
            "raw_text": raw_grc[:600000],
            "norm_text": norm,
            "n_words": len(words),
        })
    print(f"Perseus parse: {len(docs)} treatises, {sum(d['n_words'] for d in docs):,} words, {len(vocab):,} unique forms")
    return docs, vocab


def build_db():
    dclp_dir = fetch_dclp()
    perseus_files = fetch_perseus()

    herc_docs, dclp_vocab = parse_dclp_herculaneum(dclp_dir)
    pers_docs, pers_vocab = parse_perseus_files(perseus_files)

    all_docs = herc_docs + pers_docs
    total_vocab = dclp_vocab + pers_vocab
    doc_freq = Counter()
    for d in all_docs:
        for w in set(d["norm_text"].split()):
            if len(w) >= 2:
                doc_freq[w] += 1

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE documents (
            doc_id TEXT PRIMARY KEY,
            source TEXT,
            pherc_no TEXT,
            tm_id TEXT,
            author TEXT,
            work TEXT,
            title TEXT,
            norm_text TEXT,
            norm_nospace TEXT,
            n_words INTEGER
        )
    """)
    cur.execute("""
        CREATE TABLE vocab (
            norm_word TEXT PRIMARY KEY,
            doc_count INTEGER,
            total_count INTEGER
        )
    """)
    cur.executemany(
        "INSERT INTO documents VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [(d["doc_id"], d["source"], d["pherc_no"], d["tm_id"], d["author"], d["work"], d["title"],
          d["norm_text"], d["norm_text"].replace(" ", ""), d["n_words"]) for d in all_docs]
    )
    cur.executemany(
        "INSERT INTO vocab VALUES (?, ?, ?)",
        [(w, doc_freq[w], c) for w, c in total_vocab.items()]
    )
    conn.commit()
    conn.close()
    print(f"Built {DB_PATH}: {len(all_docs)} documents, {len(total_vocab):,} unique normalized Greek forms.")


def query_regex(pattern, nospace=False, limit=20):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    col = "norm_nospace" if nospace else "norm_text"
    rx = re.compile(pattern)
    hits = []
    for doc_id, src, pherc, author, title, txt in cur.execute(f"SELECT doc_id, source, pherc_no, author, title, {col} FROM documents"):
        for m in rx.finditer(txt):
            lo = max(0, m.start() - 40)
            hi = min(len(txt), m.end() + 40)
            hits.append((src, pherc, author, title[:70], m.group(0), txt[lo:hi]))
            if len(hits) >= limit:
                break
        if len(hits) >= limit:
            break
    conn.close()
    return hits


def check_target_phercs():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    targets = ["9", "139", "172", "211", "306", "343", "500", "800", "814", "841", "1447", "1667", "Paris4"]
    print("\n=== DCLP RECORDS MATCHING OUR 14 VESUVIUS SCROLLS ===")
    for t in targets:
        rows = cur.execute(
            "SELECT doc_id, pherc_no, tm_id, author, title, n_words FROM documents WHERE source='DCLP' AND (pherc_no=? OR title LIKE ? OR title LIKE ?)",
            (t, f"%Herc. {t} %", f"%Herc. {t},%")
        ).fetchall()
        # Also exact end-of-string match
        rows2 = cur.execute(
            "SELECT doc_id, pherc_no, tm_id, author, title, n_words FROM documents WHERE source='DCLP' AND (title LIKE ? OR pherc_no LIKE ?)",
            (f"%Herc. {t}", f"{t}%")
        ).fetchall()
        merged = {r[0]: r for r in rows + rows2}
        # Filter strictly for exact number match on P.Herc.
        exact = []
        rx = re.compile(rf"(?:^|[^0-9]){re.escape(t)}(?:[A-Za-z]?)(?:[^0-9]|$)")
        for r in merged.values():
            if r[1] == t or rx.search(r[4]):
                exact.append(r)
        if exact:
            for r in exact[:5]:
                print(f"  P.Herc. {t:<7} -> {r[0]} | TM={r[2]} | {r[3]} | words={r[5]} | {r[4][:80]}")
        else:
            print(f"  P.Herc. {t:<7} -> [NOT IN DCLP XML — UNEDITED / UNDIGITIZED!]")
    conn.close()


def run_attribution():
    """Run automated concordance & stylometry for PHerc. 9B and PHerc. 1667."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # 1. PHerc. 9B key phrases & vocabulary fingerprint
    print("\n=== CONCORDANCE SEARCH: P.HERC. 9B (Scriptor Graecus incertus) ===")
    queries_9b = [
        ("προσονομάζε-", r"προσονομαζε[α-ω]*", False),
        ("ὀνομάζεται + δόξα (within 180 chars)", r"ονομαζε.{0,180}δοξ|δοξ.{0,180}ονομαζε", False),
        ("φύσει + ὀνομάζε- (within 220 chars)", r"φυσει.{0,220}ονομαζε|ονομαζε.{0,220}φυσει", False),
        ("φύσει + ὀνειδ- (within 250 chars)", r"φυσει.{0,250}ονειδ|ονειδ.{0,250}φυσει", False),
        ("δυνάμει + φύσει (within 150 chars)", r"δυναμει.{0,150}φυσει|φυσει.{0,150}δυναμει", False),
        ("κοινων- + φύσει (within 200 chars)", r"κοινων.{0,200}φυσει|φυσει.{0,200}κοινων", False),
    ]
    for label, pat, ns in queries_9b:
        hits = query_regex(pat, nospace=ns, limit=8)
        print(f"  [{label}] -> {len(hits)} hits")
        for h in hits[:4]:
            print(f"     {h[0]} (PHerc={h[1]}) {h[2]} | {h[3]} :: ...{h[5]}...")

    # 2. PHerc. 1667 Stoic ethics key phrases
    print("\n=== CONCORDANCE SEARCH: P.HERC. 1667 (Stoic Ethics) ===")
    queries_1667 = [
        ("παρὰ καθῆκον", r"παρα\s+καθηκον", False),
        ("προαίρεσιν + ἀγαθ/κακ (within 200 chars)", r"προαιρεσ[α-ω]*.{0,200}(?:αγαθ|κακ)", False),
        ("εὐδαιμονεῖν + αἰσχρ (within 250 chars)", r"ευδαιμον.{0,250}αισχρ|αισχρ.{0,250}ευδαιμον", False),
        ("αὐτὴν ἔχοντες προαίρεσιν / ἔχοντ- προαίρεσιν", r"εχοντ[α-ω]*\s+προαιρεσιν|προαιρεσιν\s+εχοντ", False),
        ("τῆς ζητήσεως", r"τησ\s+ζητησεωσ", False),
    ]
    for label, pat, ns in queries_1667:
        hits = query_regex(pat, nospace=ns, limit=8)
        print(f"  [{label}] -> {len(hits)} hits")
        for h in hits[:4]:
            print(f"     {h[0]} (PHerc={h[1]}) {h[2]} | {h[3]} :: ...{h[5]}...")

    # 3. Vocabulary stylometry: score every author/corpus on overlap with PHerc 9B and PHerc 1667 stems
    stems_9b = ["ονομαζ", "προσονομαζ", "φυσει", "δοξ", "ονειδ", "δυναμ", "κοινων", "μονον", "κατα"]
    stems_1667 = ["καθηκον", "προαιρεσ", "ευδαιμον", "αισχρ", "αγαθων", "κακων", "ζητησεωσ", "ποιουντ", "ψυχ"]

    author_words = defaultdict(int)
    author_9b = defaultdict(lambda: Counter())
    author_1667 = defaultdict(lambda: Counter())
    for src, author, txt, nw in cur.execute("SELECT source, author, norm_text, n_words FROM documents WHERE n_words >= 50"):
        key = f"{src}:{author}"
        author_words[key] += nw
        for st in stems_9b:
            c = len(re.findall(st, txt))
            if c: author_9b[key][st] += c
        for st in stems_1667:
            c = len(re.findall(st, txt))
            if c: author_1667[key][st] += c

    print("\n=== STYLOMETRY: STEM COVERAGE & DENSITY PER 10,000 WORDS ===")
    print("  -- PHerc. 9B target stems --")
    rows_9b = []
    for k, nw in author_words.items():
        if nw < 500: continue
        n_stems = len(author_9b[k])
        rate = sum(author_9b[k].values()) * 10000.0 / nw
        rows_9b.append((n_stems, rate, k, nw, dict(author_9b[k])))
    for r in sorted(rows_9b, reverse=True)[:10]:
        print(f"    {r[2]:<28} words={r[3]:7d} stems={r[0]}/{len(stems_9b)} rate={r[1]:5.1f}/10k")

    print("  -- PHerc. 1667 target stems --")
    rows_1667 = []
    for k, nw in author_words.items():
        if nw < 500: continue
        n_stems = len(author_1667[k])
        rate = sum(author_1667[k].values()) * 10000.0 / nw
        rows_1667.append((n_stems, rate, k, nw, dict(author_1667[k])))
    for r in sorted(rows_1667, reverse=True)[:10]:
        print(f"    {r[2]:<28} words={r[3]:7d} stems={r[0]}/{len(stems_1667)} rate={r[1]:5.1f}/10k")
    conn.close()


def self_test():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    n_docs = cur.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
    n_dclp = cur.execute("SELECT COUNT(*) FROM documents WHERE source='DCLP'").fetchone()[0]
    n_pers = cur.execute("SELECT COUNT(*) FROM documents WHERE source='PERSEUS'").fetchone()[0]
    n_vocab = cur.execute("SELECT COUNT(*) FROM vocab").fetchone()[0]
    conn.close()

    # Check known ground truth: Epicurus Letter to Menoeceus in Diogenes Laertius Bk 10
    h1 = query_regex(r"μητε\s+νεοσ\s+τισ\s+ων\s+μελλετω\s+φιλοσοφειν", limit=3)
    h2 = query_regex(r"επικουροσ", limit=3)
    assert n_docs >= 20, f"Too few docs: {n_docs}"
    assert n_dclp >= 50, f"Too few DCLP Herculaneum docs: {n_dclp}"
    assert n_pers >= 10, f"Too few Perseus docs: {n_pers}"
    assert len(h1) >= 1, "Failed to retrieve Epicurus Letter to Menoeceus in Diogenes Laertius!"
    assert len(h2) >= 1, "Failed to retrieve Epicurus references!"
    print(f"SELF-TEST PASS: {n_docs} docs ({n_dclp} DCLP Herculaneum + {n_pers} Perseus), {n_vocab:,} unique Greek forms, ground-truth Epicurus retrieval OK.")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    elif "--attribute" in sys.argv:
        check_target_phercs()
        run_attribution()
    elif "--query" in sys.argv:
        idx = sys.argv.index("--query")
        pat = sys.argv[idx + 1]
        for h in query_regex(pat, limit=25):
            print(f"{h[0]} (PHerc={h[1]}) {h[2]} | {h[3]} :: {h[5]}")
    else:
        build_db()
        self_test()
        check_target_phercs()
        run_attribution()
