"""
Politely fetch the remaining 104 Wave 5 URLs (which hit HTTP 429 under parallel fetch)
using single-threaded requests with polite spacing and exponential backoff,
then rebuild complete wave5_corpus.json (332 / 332 untouched ww1ciphers.com targets).
"""
import html as html_lib
import json
import os
import re
import time
import urllib.error
import urllib.request
from collections import Counter

BRAIN = os.environ.get("RESEARCH_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAT_PATH = os.path.join(BRAIN, "scratch", "catalogue.json")
OUT_DIR = os.path.join(BRAIN, "scratch", "wwi_wave5")
RAW_DIR = os.path.join(OUT_DIR, "raw_html")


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
            for m in re.findall(r'"(?:id|cat_id|msg_id)"\s*:\s*"?(\d+)"?', open(p, encoding="utf-8").read()):
                seen.add(int(m))
    return seen


def slug_from_url(url):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", url.rstrip("/").split("/")[-1])[:80]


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


def parse_item(item, raw, url, fname):
    cleaned = re.sub(r"<sup[^>]*>[\s\S]*?</sup>", "", raw, flags=re.I)
    pres = [
        html_lib.unescape(re.sub(r"<[^>]+>", "", p)).strip()
        for p in re.findall(r"<pre[^>]*>([\s\S]*?)</pre>", cleaned, flags=re.I)
    ]
    pres = [p for p in pres if p]
    txt_no_script = re.sub(r"<(script|style)[^>]*>[\s\S]*?</\1>", " ", cleaned, flags=re.I)
    plain = html_lib.unescape(re.sub(r"<[^>]+>", "\n", txt_no_script))
    plain_lines = [re.sub(r"\s+", " ", ln).strip() for ln in plain.splitlines() if ln.strip()]
    h1 = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", cleaned, flags=re.I)
    h1_txt = html_lib.unescape(re.sub(r"<[^>]+>", " ", h1.group(1))).strip() if h1 else ""
    best_pre = max(pres, key=len) if pres else ""
    toks = best_pre.split()
    digits_only = sum(1 for t in toks if re.fullmatch(r"\d+", t))
    letters_only = sum(1 for t in toks if re.fullmatch(r"[A-Za-z]+", t))
    tok_lens = Counter(len(t) for t in toks)
    top_len = tok_lens.most_common(1)[0][0] if tok_lens else 0
    rec = {
        "id": item["id"],
        "year": item.get("year"),
        "date": item.get("date"),
        "title": item.get("title", ""),
        "why": item.get("why", ""),
        "solvability": item.get("solvability"),
        "url": url,
        "raw_html_file": fname,
        "h1": h1_txt,
        "n_pre_blocks": len(pres),
        "n_tokens": len(toks),
        "digits_only_toks": digits_only,
        "letters_only_toks": letters_only,
        "dominant_tok_len": top_len,
        "pre_blocks": pres,
        "meta_snippet": " | ".join(plain_lines[:25])[:700],
    }
    rec["track"] = assign_track(rec)
    return rec


def main():
    cat = json.load(open(CAT_PATH, encoding="utf-8"))
    items = cat if isinstance(cat, list) else cat.get("entries", cat.get("items", []))
    seen = get_seen_ids()
    targets = [
        x for x in items
        if "ww1ciphers.com" in json.dumps(x).lower() and int(x.get("id", -1)) not in seen
    ]
    # Prioritize IDs >= 7430 first so Track 1 is guaranteed 100% fetched even if rate-limit pauses
    targets.sort(key=lambda x: (0 if x["id"] >= 7430 else 1, x["id"]))

    results, errors = [], []
    newly_fetched = 0
    for item in targets:
        mid = item["id"]
        url = next((l.get("href", "") for l in (item.get("links") or []) if "ww1ciphers.com" in l.get("href", "")), "")
        if not url:
            continue
        fname = f"t_{mid}_{slug_from_url(url)}.html"
        loc = os.path.join(RAW_DIR, fname)
        raw = None
        if os.path.exists(loc) and os.path.getsize(loc) > 500:
            raw = open(loc, encoding="utf-8", errors="replace").read()
        else:
            delay = 0.55
            for attempt in range(5):
                try:
                    time.sleep(delay)
                    req = urllib.request.Request(
                        url,
                        headers={"User-Agent": "Mozilla/5.0 (compatible; HistoricalCryptanalysisResearch/1.0)"},
                    )
                    raw = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="replace")
                    open(loc, "w", encoding="utf-8").write(raw)
                    newly_fetched += 1
                    break
                except urllib.error.HTTPError as e:
                    if e.code == 429:
                        delay = min(12.0, 2.5 * (attempt + 1))
                        time.sleep(delay)
                    else:
                        if attempt == 4:
                            errors.append({"id": mid, "url": url, "error": str(e)})
                        break
                except Exception as e:
                    if attempt == 4:
                        errors.append({"id": mid, "url": url, "error": str(e)})
                    time.sleep(2.0)
        if raw is not None:
            results.append(parse_item(item, raw, url, fname))

    results.sort(key=lambda r: (r["track"], r["id"]))
    by_track = Counter(r["track"] for r in results)
    corpus = {
        "campaign": "WWI Wave 5 — Remaining ww1ciphers.com Unsolved Vault",
        "total_fetched": len(results),
        "newly_fetched_pass2": newly_fetched,
        "total_errors": len(errors),
        "by_track": dict(by_track),
        "errors": errors,
        "records": results,
    }
    with open(os.path.join(OUT_DIR, "wave5_corpus.json"), "w", encoding="utf-8") as fh:
        json.dump(corpus, fh, indent=2, ensure_ascii=False)
    print(f"PASS 2 COMPLETE! Total cached={len(results)} / {len(targets)} (newly={newly_fetched}, errors={len(errors)})")
    print("Tracks:", dict(by_track))
    print("\n=== TRACK 1 (PAAA 7430..7466) ===")
    for r in [x for x in results if x["track"] == "track1_paaa_unidentified_7430_7466"]:
        print(f"  ID {r['id']} | toks={r['n_tokens']:3d} dig={r['digits_only_toks']:3d} let={r['letters_only_toks']:3d} domLen={r['dominant_tok_len']} | {r['why'][:50]}")


if __name__ == "__main__":
    main()
