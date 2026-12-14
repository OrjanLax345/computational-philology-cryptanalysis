import csv, html, json, os, re, sys
from collections import Counter

BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\enochian_work"
RAW = os.path.join(BASE, "raw")
OUT_CORPUS = os.path.join(BASE, "enochian_corpus.json")
OUT_LOAGAETH = os.path.join(BASE, "loagaeth_parsed.json")

CALL_DATES = {
    1: "1584-04-13", 2: "1584-04-14", 3: "1584-04-17", 4: "1584-04-18",
    5: "1584-04-19", 6: "1584-04-20", 7: "1584-04-21", 8: "1584-04-23",
    9: "1584-04-25", 10: "1584-04-26", 11: "1584-04-27", 12: "1584-04-28",
    13: "1584-04-30", 14: "1584-05-01", 15: "1584-05-02", 16: "1584-05-03",
    17: "1584-05-04", 18: "1584-05-05", 19: "1584-05-22",
}


def clean_tok(s):
    return re.sub(r"[^A-Za-z]", "", s or "").lower()


def parse_calls():
    # Primary Enochian text: Sloane MS 3191 via Nydrath/Enochian Calls/original (all 48 Calls)
    orig_lines = [l.strip() for l in open(os.path.join(RAW, "calls_original.txt"), encoding="utf-8").read().splitlines() if l.strip()]
    # Dee's 1584 word-by-word English translations from keys.csv (Calls 1-18)
    csv_rows = list(csv.DictReader(open(os.path.join(RAW, "keys.csv"), encoding="utf-8")))
    by_k = {}
    for r in csv_rows:
        by_k.setdefault(int(r["key"]), []).append(r)

    base_calls = []
    for k in range(1, 20):  # 19 distinct base Calls (Calls 1-18 + Call 19 base template)
        raw_text = orig_lines[k - 1]
        raw_toks = [w for w in raw_text.split() if any(c.isalpha() for c in w)]
        norm_toks = [clean_tok(w) for w in raw_toks]
        eng_glosses = [r["english"].strip() for r in sorted(by_k.get(k, []), key=lambda x: int(x["subkey"])) if r["english"].strip()]
        base_calls.append({
            "call_id": k,
            "date_1584": CALL_DATES[k],
            "raw_enochian": raw_text,
            "tokens": norm_toks,
            "raw_tokens": raw_toks,
            "n_tokens": len(norm_toks),
            "dee_english_glosses": eng_glosses,
            "dee_english_text": " ".join(eng_glosses),
        })

    # Also extract all 30 Aethyr names (Calls 19..48)
    aethyrs = []
    for idx in range(18, len(orig_lines)):
        m = re.search(r"\bpraf\s+([A-Z]{3})\b", orig_lines[idx])
        aethyrs.append({"call_no": idx + 1, "aethyr": m.group(1) if m else f"A{idx-17}", "text": orig_lines[idx]})

    return base_calls, aethyrs


def parse_dictionary():
    dj = json.load(open(os.path.join(RAW, "dictionary.json"), encoding="utf-8"))
    entries = {}
    for word, info in dj.items():
        w = clean_tok(word)
        if not w:
            continue
        meanings = [str(m.get("meaning", "")).strip() for m in (info.get("meanings") or []) if m.get("meaning") is not None]
        sources = sorted(set(str(m.get("source", "")) for m in (info.get("meanings") or []) if m.get("source")))
        entries[word] = {
            "norm": w,
            "meanings": meanings,
            "sources": sources,
            "gematria": info.get("gematria") or [],
        }
    return entries


def parse_letters():
    return json.load(open(os.path.join(RAW, "letters.json"), encoding="utf-8"))


def parse_loagaeth():
    raw_html = open(os.path.join(RAW, "sl3189.htm"), encoding="utf-8", errors="ignore").read()
    pattern = re.compile(r"<pre[^>]*>(.*?)</pre>", re.I | re.S)
    tables = []
    total_cells = 0
    total_chars = 0
    for idx, m in enumerate(pattern.finditer(raw_html), 1):
        ctx = raw_html[max(0, m.start() - 400):m.start()]
        ctx_txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ctx))).strip()
        leaf_m = re.search(r"((?:Leaf|Folio|Table|Page)\s*[0-9A-Za-z.\-]+|f\.\s*[0-9]+[rv]?)", ctx_txt, re.I)
        label = leaf_m.group(1) if leaf_m else f"PreBlock_{idx:02d}"

        body = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        raw_lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
        grid = []
        for ln in raw_lines:
            parts = ln.split()
            if parts and re.fullmatch(r"\d+\.?", parts[0]):
                parts = parts[1:]
            if parts and re.fullmatch(r"\d+\.?", parts[-1]):
                parts = parts[:-1]
            cells = [re.sub(r"[^A-Za-z0-9]", "", p) for p in parts]
            cells = [c for c in cells if any(ch.isalpha() for ch in c)]
            if len(cells) >= 3:
                grid.append(cells)

        if len(grid) >= 5:
            n_rows = len(grid)
            mode_cols = Counter(len(r) for r in grid).most_common(1)[0][0]
            ncells = sum(len(r) for r in grid)
            nchars = sum(len(c) for r in grid for c in r)
            tables.append({
                "index": idx, "label": label, "n_rows": n_rows, "mode_cols": mode_cols,
                "is_49x49_like": (45 <= n_rows <= 52 and 40 <= mode_cols <= 52),
                "n_cells": ncells, "n_chars": nchars, "grid": grid,
            })
            total_cells += ncells
            total_chars += nchars

    return {
        "source": "British Library Sloane MS 3189 (Joseph H. Peterson, Esoteric Archives)",
        "n_tables": len(tables),
        "n_49x49_like": sum(1 for t in tables if t["is_49x49_like"]),
        "total_cells": total_cells,
        "total_chars": total_chars,
        "tables": tables,
    }


def extract_dee_english():
    words = []
    for fn in ("tfr.htm", "tfr2.htm", "tfr3.htm"):
        p = os.path.join(RAW, fn)
        if not os.path.exists(p):
            continue
        txt = html.unescape(re.sub(r"<[^>]+>", " ", open(p, encoding="utf-8", errors="ignore").read()))
        words.extend(t.lower() for t in re.findall(r"\b[A-Za-z]{2,16}\b", txt))
    return words


def build():
    base_calls, aethyrs = parse_calls()
    dictionary = parse_dictionary()
    letters = parse_letters()
    loagaeth = parse_loagaeth()
    dee_eng = extract_dee_english()

    base_toks = [t for c in base_calls for t in c["tokens"]]
    all48_toks = [clean_tok(w) for c in base_calls[:18] for w in c["raw_tokens"]] + \
                 [clean_tok(w) for a in aethyrs for w in a["text"].split() if clean_tok(w)]
    unique_base = sorted(set(base_toks))

    corpus = {
        "n_base_calls": len(base_calls),
        "n_aethyr_calls": len(aethyrs),
        "base_call_tokens": len(base_toks),
        "all48_call_tokens": len(all48_toks),
        "unique_call_tokens": len(unique_base),
        "n_dictionary_entries": len(dictionary),
        "n_letters": len(letters),
        "dee_1584_english_words": len(dee_eng),
        "calls": base_calls,
        "aethyrs": [a["aethyr"] for a in aethyrs],
        "dictionary": dictionary,
        "letters": letters,
    }
    json.dump(corpus, open(OUT_CORPUS, "w", encoding="utf-8"), indent=2)
    json.dump(loagaeth, open(OUT_LOAGAETH, "w", encoding="utf-8"))
    open(os.path.join(BASE, "dee_1584_english.txt"), "w", encoding="utf-8").write(" ".join(dee_eng))

    print("=== ENOCHIAN PRIMARY CORPUS BUILT ===")
    print(f"  Base Calls:         {len(base_calls)} distinct Calls (+ {len(aethyrs)} Aethyrs = 48 Keys)")
    print(f"  Tokens (19 base):   {len(base_toks):,} tokens ({len(unique_base)} unique lemmas)")
    print(f"  Tokens (all 48):    {len(all48_toks):,} running tokens")
    print(f"  Dictionary entries: {len(dictionary):,}")
    print(f"  Alphabet letters:   {len(letters)}")
    print(f"  Liber Loagaeth:     {loagaeth['n_tables']} tables ({loagaeth['n_49x49_like']} near-49x49), {loagaeth['total_cells']:,} cells, {loagaeth['total_chars']:,} chars")
    print(f"  Dee 1584 English:   {len(dee_eng):,} words (TFR 1-3 exact 1584 control!)")


def verify():
    c = json.load(open(OUT_CORPUS, encoding="utf-8"))
    l = json.load(open(OUT_LOAGAETH, encoding="utf-8"))
    assert c["n_base_calls"] == 19, f"Expected 19 base calls, got {c['n_base_calls']}"
    assert c["n_aethyr_calls"] == 30, f"Expected 30 Aethyrs, got {c['n_aethyr_calls']}"
    assert c["base_call_tokens"] >= 1100, f"Too few base tokens: {c['base_call_tokens']}"
    assert c["all48_call_tokens"] >= 3500, f"Too few total 48-key tokens: {c['all48_call_tokens']}"
    assert c["unique_call_tokens"] >= 400, f"Too few unique call lemmas: {c['unique_call_tokens']}"
    assert c["n_dictionary_entries"] >= 1500
    assert c["n_letters"] == 21
    assert l["n_tables"] >= 45 and l["total_cells"] >= 100000
    for cl in c["calls"]:
        assert cl["n_tokens"] >= 30, f"Empty/short Call {cl['call_id']}"
    print(f"VERIFY PASS: 19 base Calls ({c['base_call_tokens']:,} tokens, {c['unique_call_tokens']} unique; {c['all48_call_tokens']:,} across all 48 Keys), {c['n_dictionary_entries']:,} dict entries, {c['n_letters']} letters, {l['n_tables']} Loagaeth tables ({l['total_cells']:,} cells).")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        build()
        verify()
