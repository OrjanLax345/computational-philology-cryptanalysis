"""
Fetch & triage all remaining untouched ww1ciphers.com targets for WWI Wave 5.
Caches raw HTML strictly under scratch/wwi_wave5/raw_html/ and emits wave5_corpus.json
partitioned cleanly across 4 specialist tracks.
"""
import concurrent.futures
import html as html_lib
import json
import os
import re
import time
import urllib.request
from collections import Counter

BRAIN = os.environ.get("RESEARCH_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAT_PATH = os.path.join(BRAIN, "scratch", "catalogue.json")
OUT_DIR = os.path.join(BRAIN, "scratch", "wwi_wave5")
RAW_DIR = os.path.join(OUT_DIR, "raw_html")
os.makedirs(RAW_DIR, exist_ok=True)


def get_seen_ids():
    seen = set()
    for rel in [
        "scratch/wwi_blitz/wwi_corpus.json",
        "scratch/wwi_wave2/wave2_corpus.json",
        "scratch/wwi_wave3/wave3_corpus.json",
        "scratch/wwi_wave4/wave4_corpus.json",
    ]:
        p = os.path.join(BRAIN, rel)
        if os.path.exists(p):
            txt = open(p, encoding="utf-8").read()
            for m in re.findall(r'"(?:id|cat_id|msg_id)"\s*:\s*"?(\d+)"?', txt):
                seen.add(int(m))
    return seen


def slug_from_url(url):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", url.rstrip("/").split("/")[-1])[:80]


def fetch_one(item):
    mid = item["id"]
    links = item.get("links") or []
    url = ""
    for l in links:
        href = l.get("href", "")
        if "ww1ciphers.com" in href:
            url = href
            break
    if not url:
        return None
    fname = f"t_{mid}_{slug_from_url(url)}.html"
    loc = os.path.join(RAW_DIR, fname)
    raw = None
    if os.path.exists(loc) and os.path.getsize(loc) > 500:
        raw = open(loc, encoding="utf-8", errors="replace").read()
    else:
        for attempt in range(3):
            try:
                req = urllib.request.Request(
                    url,
                    headers={"User-Agent": "Mozilla/5.0 (compatible; HistoricalCryptanalysisResearch/1.0)"},
                )
                raw = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="replace")
                open(loc, "w", encoding="utf-8").write(raw)
                break
            except Exception as e:
                if attempt == 2:
                    return {"id": mid, "url": url, "error": str(e)}
                time.sleep(1.0 * (attempt + 1))

    # Strip <sup> footnote tags BEFORE extracting <pre> ciphertext blocks!
    cleaned = re.sub(r"<sup[^>]*>[\s\S]*?</sup>", "", raw, flags=re.I)
    pres = [
        html_lib.unescape(re.sub(r"<[^>]+>", "", p)).strip()
        for p in re.findall(r"<pre[^>]*>([\s\S]*?)</pre>", cleaned, flags=re.I)
    ]
    pres = [p for p in pres if p]

    # Extract concise metadata text
    txt_no_script = re.sub(r"<(script|style)[^>]*>[\s\S]*?</\1>", " ", cleaned, flags=re.I)
    plain = html_lib.unescape(re.sub(r"<[^>]+>", "\n", txt_no_script))
    plain_lines = [re.sub(r"\s+", " ", ln).strip() for ln in plain.splitlines() if ln.strip()]
    h1 = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", cleaned, flags=re.I)
    h1_txt = html_lib.unescape(re.sub(r"<[^>]+>", " ", h1.group(1))).strip() if h1 else ""

    # Check if already marked solved/deciphered on live site
    page_low = plain.lower()
    live_status = "UNDECIPHERED"
    if "deciphered by" in page_low or "solved by" in page_low or "status: deciphered" in page_low:
        live_status = "POSSIBLY_SOLVED_LIVE"

    best_pre = max(pres, key=len) if pres else ""
    toks = best_pre.split()
    n_tok = len(toks)
    # Classify token alphabet
    digits_only = sum(1 for t in toks if re.fullmatch(r"\d+", t))
    letters_only = sum(1 for t in toks if re.fullmatch(r"[A-Za-z]+", t))
    tok_lens = Counter(len(t) for t in toks)
    top_len = tok_lens.most_common(1)[0][0] if tok_lens else 0

    return {
        "id": mid,
        "year": item.get("year"),
        "date": item.get("date"),
        "title": item.get("title", ""),
        "why": item.get("why", ""),
        "solvability": item.get("solvability"),
        "url": url,
        "raw_html_file": fname,
        "h1": h1_txt,
        "live_status": live_status,
        "n_pre_blocks": len(pres),
        "n_tokens": n_tok,
        "digits_only_toks": digits_only,
        "letters_only_toks": letters_only,
        "dominant_tok_len": top_len,
        "pre_blocks": pres,
        "meta_snippet": " | ".join(plain_lines[:25])[:700],
    }


def assign_track(rec):
    mid = rec["id"]
    why = (rec.get("why") or "").lower()
    if mid >= 7430:
        return "track1_paaa_unidentified_7430_7466"
    if "hintze" in why or "admiralstab" in why or "marinekorps" in why:
        return "track3_hintze_admiralstab"
    if "turkish" in why or "ottoman" in why or (7289 <= mid <= 7380):
        return "track4_ottoman_and_w4_followups"
    return "track2_wireless_naval_royal_diplomatic"


def main():
    cat = json.load(open(CAT_PATH, encoding="utf-8"))
    items = cat if isinstance(cat, list) else cat.get("entries", cat.get("items", []))
    seen = get_seen_ids()
    targets = [
        x for x in items
        if "ww1ciphers.com" in json.dumps(x).lower() and int(x.get("id", -1)) not in seen
    ]
    print(f"Fetching {len(targets)} completely untouched ww1ciphers.com targets...")

    results = []
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(fetch_one, targets):
            if res is None:
                continue
            if "error" in res:
                errors.append(res)
            else:
                res["track"] = assign_track(res)
                results.append(res)

    results.sort(key=lambda r: (r["track"], r["id"]))
    by_track = Counter(r["track"] for r in results)
    live_solved = [r["id"] for r in results if r["live_status"] != "UNDECIPHERED"]

    corpus = {
        "campaign": "WWI Wave 5 — Remaining ww1ciphers.com Unsolved Vault",
        "total_fetched": len(results),
        "total_errors": len(errors),
        "by_track": dict(by_track),
        "possibly_solved_live": live_solved,
        "errors": errors,
        "records": results,
    }
    out_json = os.path.join(OUT_DIR, "wave5_corpus.json")
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(corpus, fh, indent=2, ensure_ascii=False)

    print(f"\nDONE! Fetched {len(results)} / {len(targets)} untouched ww1ciphers.com pages (errors={len(errors)}).")
    print("Track breakdown:", dict(by_track))
    print("Possibly already solved live:", len(live_solved), live_solved[:10])
    # Show summary of Track 1 (7430-7466) and Track 2 highlights
    print("\n=== TRACK 1 HIGHLIGHTS (PAAA 7430..7466) ===")
    for r in [x for x in results if x["track"] == "track1_paaa_unidentified_7430_7466"]:
        print(f"  ID {r['id']} | toks={r['n_tokens']:3d} dig={r['digits_only_toks']:3d} let={r['letters_only_toks']:3d} domLen={r['dominant_tok_len']} | {r['why'][:50]}")
    print("\n=== TRACK 2 HIGHLIGHTS (WIRELESS / NAVAL / ROYAL) ===")
    for r in [x for x in results if x["track"] == "track2_wireless_naval_royal_diplomatic"][:40]:
        print(f"  ID {r['id']} | toks={r['n_tokens']:3d} dig={r['digits_only_toks']:3d} let={r['letters_only_toks']:3d} domLen={r['dominant_tok_len']} | {r['why'][:50]}")


if __name__ == "__main__":
    main()
