import html as html_lib
import json, os, re, time, urllib.request
from collections import Counter, defaultdict

BRAIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT_PATH = os.path.join(BRAIN, "scratch", "catalogue.json")
W1_PATH = os.path.join(BRAIN, "scratch", "wwi_blitz", "wwi_corpus.json")
W2_PATH = os.path.join(BRAIN, "scratch", "wwi_wave2", "wave2_corpus.json")
W3_PATH = os.path.join(BRAIN, "scratch", "wwi_wave3", "wave3_corpus.json")
OUT_DIR = os.path.join(BRAIN, "scratch", "wwi_wave4")
RAW_HTML = os.path.join(OUT_DIR, "raw_html")
os.makedirs(RAW_HTML, exist_ok=True)


def fetch_url(url, cache_name):
    loc = os.path.join(RAW_HTML, cache_name)
    if os.path.exists(loc) and os.path.getsize(loc) > 500:
        return open(loc, encoding="utf-8", errors="replace").read()
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (compatible; HistoricalCryptanalysisResearch/1.0)"},
            )
            data = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="replace")
            open(loc, "w", encoding="utf-8").write(data)
            time.sleep(0.18)
            return data
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Failed: {url}")


def clean_html_text(s):
    s = re.sub(r"<sup[^>]*>[\s\S]*?</sup>", "", s, flags=re.I)
    s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</(p|div|li|tr|h[1-6]|pre|dt|dd)>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html_lib.unescape(s)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in s.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def extract_page(raw_html, url):
    # Strip <sup> footnote markers BEFORE <pre> extraction!
    no_sup = re.sub(r"<sup[^>]*>[\s\S]*?</sup>", "", raw_html, flags=re.I)
    txt = clean_html_text(no_sup)

    def grab(label):
        m = re.search(rf"(?:^|\n){re.escape(label)}\n([^\n]+)", txt)
        return m.group(1).strip() if m else ""

    ct_pres = re.findall(r'<pre[^>]*class="[^"]*ciphertext[^"]*"[^>]*>([\s\S]*?)</pre>', no_sup, flags=re.I)
    if not ct_pres:
        ct_pres = re.findall(r"<pre[^>]*>([\s\S]*?)</pre>", no_sup, flags=re.I)
    pre_clean = [html_lib.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in ct_pres]
    raw_pre = "\n\n".join(pre_clean)

    m_dec = re.search(
        r"(?:^|\n)(?:Deciphered plaintext|Decipherment|Plaintext|Translation)\n([\s\S]{10,1200}?)(?:\n(?:Notes|Source|Related|©)\b|\Z)",
        txt,
    )
    decipherment = m_dec.group(1).strip() if m_dec else ""
    is_solved = bool(decipherment) or ("Not deciphered" not in txt and ("Deciphered" in txt or "Solved" in txt))

    d_grps = re.findall(r"\b[0-9?]{3,5}\b", raw_pre)
    d_grps = [g for g in d_grps if g not in {"1914", "1915", "1916", "1917", "1918", "1919", "1920", "1921", "1922", "1923"}]
    d_stream = re.sub(r"[^0-9]", "", "".join(d_grps))
    p2_ioc, p2_uniq = 0.0, 0
    if len(d_stream) >= 40:
        pairs = [d_stream[i : i + 2] for i in range(0, len(d_stream) - 1, 2)]
        c2 = Counter(pairs)
        p2_uniq = len(c2)
        n2 = len(pairs)
        p2_ioc = sum(v * (v - 1) for v in c2.values()) / (n2 * (n2 - 1))

    # Alpha words / letter groups (>=3 letters)
    a_words = re.findall(r"\b[A-Za-z]{3,14}\b", raw_pre)
    a_stream = "".join(w.upper() for w in a_words)
    a_ioc = 0.0
    if len(a_stream) >= 20:
        ca = Counter(a_stream)
        na = len(a_stream)
        a_ioc = sum(v * (v - 1) for v in ca.values()) / (na * (na - 1))

    links = re.findall(r'href="([^"]+)"', raw_html)
    neighbors, overviews = [], []
    for lk in links:
        if "/message/" in lk and not lk.endswith(url.split("/")[-1]):
            full = lk if lk.startswith("http") else "https://www.ww1ciphers.com" + lk
            if full not in neighbors:
                neighbors.append(full)
        elif any(seg in lk for seg in ["/code/", "/military/", "/diplomatic/", "/navy/", "/agent/", "/commercial/", "/non-german/"]) and "/message/" not in lk:
            full = lk if lk.startswith("http") else "https://www.ww1ciphers.com" + lk
            if full not in overviews and len(full.split("/")) >= 4:
                overviews.append(full)

    return {
        "url": url,
        "date_field": grab("Date"),
        "archive_ref": grab("Archive reference"),
        "cipher_type_key": grab("Cipher type and key"),
        "from_to": grab("From / to"),
        "where_route": grab("Where / route"),
        "is_solved": is_solved,
        "pre_raw": raw_pre[:4000],
        "decipherment": decipherment[:1200],
        "digit_n_groups": len(d_grps),
        "digit_uniq": len(set(d_grps)),
        "p2_uniq": p2_uniq,
        "p2_ioc": round(p2_ioc, 5),
        "alpha_n_words": len(a_words),
        "alpha_n_chars": len(a_stream),
        "alpha_ioc": round(a_ioc, 5),
        "sample_tokens": a_words[:10] if len(a_words) >= len(d_grps) else d_grps[:10],
        "neighbor_urls": neighbors[:3],
        "overview_urls": overviews[:3],
    }


def main():
    ents = json.loads(open(CAT_PATH, encoding="utf-8").read())["entries"]
    done_ids = set()
    for p in (W1_PATH, W2_PATH, W3_PATH):
        if os.path.exists(p):
            done_ids |= {t["cat_id"] for t in json.load(open(p, encoding="utf-8"))["targets"]}

    wwi = [e for e in ents if "WWI Cipher Repository" in str(e.get("source", "")) and e["id"] not in done_ids]

    jobs = []
    caps = defaultdict(int)
    for e in wwi:
        href = (e.get("links") or [{}])[0].get("href", "")
        if not href:
            continue
        title = str(e.get("title", ""))
        why = str(e.get("why", ""))
        blob = (title + " " + why + " " + href).lower()
        grp = None

        # Skip Hintze Code 27 & AFB (already extensively audited in Wave 3) & remaining bulk Madrid/Turkish 5-fig
        if "hintze" in blob or "fernschreiben" in blob or "-afb" in href.lower():
            continue

        # Bucket 1: Commercial & 10-letter Cable Codewords + SMS Meteor 5-letter code words
        if any(k in blob for k in [
            "code words", "ten-letter", "crefelf", "crefeld", "meteor",
            "new york–south america", "new york–manila", "san francisco–honolulu",
            "spanish coast 1917", "buenos aires cables"
        ]):
            grp = "codewords"

        # Bucket 2: Remaining SHD 1K686 & 1914-1915 Military Station Letter/Figure Wireless
        elif any(k in blob for k in [
            "shd 1k686", "stations lf", "stations gh", "stations hr", "stations zx",
            "stations 96", "stations gd", "stations th", "stations dl", "western front 1914",
            "constantinople–berlin 1915", "madrid–berlin and tetuan"
        ]):
            grp = "shd_wireless"

        # Bucket 3: High-Seas Naval Wireless (Pontos, Neckar, Frankfurt, Regensburg, London-NY)
        elif any(k in blob for k in [
            "pontos", "neckar", "frankfurt", "regensburg", "westfalen",
            "london wireless"
        ]):
            grp = "naval_wireless"

        # Bucket 4: Scandinavia, Mexico 1916, San Francisco 5-fig, Turkish Charge 1918 & Wildcards
        elif any(k in blob for k in [
            "german military traffic to stockholm", "norwegian legation",
            "swedish channel, mexico", "san francisco cable copies",
            "turkish chargé", "undated intercepts of a typed series"
        ]):
            grp = "scand_mexico"

        elif caps["misc_wildcards"] < 15 and "turkish diplomatic" not in blob and "berlin–stockholm 1918" not in blob:
            grp = "scand_mexico"
            caps["misc_wildcards"] += 1

        if grp:
            jobs.append((grp, e, href))

    print(f"Fetching {len(jobs)} Wave 4 WWI targets politely from ww1ciphers.com...")
    ok, errs = [], []
    for idx, (grp, e, href) in enumerate(jobs, 1):
        slug = href.rstrip("/").split("/")[-1][:75]
        try:
            raw = fetch_url(href, f"t_{e['id']}_{slug}.html")
            info = extract_page(raw, href)
            info["cat_id"] = e["id"]
            info["group"] = grp
            info["title"] = title = e.get("title", "")
            info["cat_date"] = e.get("date", "")
            info["why"] = e.get("why", "")
            ok.append(info)
        except Exception as ex:
            errs.append({"cat_id": e["id"], "group": grp, "err": str(ex)})
        if idx % 30 == 0 or idx == len(jobs):
            print(f"  ... fetched {idx}/{len(jobs)} ({len(errs)} errs)")

    target_urls = {r["url"] for r in ok}
    overviews = {}
    solved_siblings = defaultdict(list)
    ov_by_grp = defaultdict(set)
    nb_by_grp = defaultdict(list)
    for r in ok:
        for ov in r.get("overview_urls", []):
            ov_by_grp[r["group"]].add(ov)
        for nb in r.get("neighbor_urls", []):
            if nb not in target_urls:
                nb_by_grp[r["group"]].append(nb)

    for grp in sorted(ov_by_grp.keys()):
        for ov_url in sorted(ov_by_grp[grp])[:3]:
            ov_slug = re.sub(r"[^a-zA-Z0-9_-]", "_", ov_url.replace("https://www.ww1ciphers.com/", ""))[:75]
            try:
                raw = fetch_url(ov_url, f"ov_{grp}_{ov_slug}.html")
                overviews[f"{grp}::{ov_url}"] = clean_html_text(raw)[:4000]
                for m in re.finditer(r'href="(/message/[^"]+)"', raw):
                    u2 = "https://www.ww1ciphers.com" + m.group(1)
                    if u2 not in target_urls and u2 not in nb_by_grp[grp]:
                        nb_by_grp[grp].append(u2)
            except Exception:
                pass
        seen = set()
        for nb_url in nb_by_grp[grp]:
            if nb_url in seen or len(solved_siblings[grp]) >= 3:
                break
            seen.add(nb_url)
            nb_slug = nb_url.rstrip("/").split("/")[-1][:70]
            try:
                raw = fetch_url(nb_url, f"sib_{grp}_{nb_slug}.html")
                info = extract_page(raw, nb_url)
                if info["is_solved"] or info["decipherment"]:
                    info["group"] = grp
                    solved_siblings[grp].append(info)
            except Exception:
                pass

    corpus = {
        "n_targets": len(ok),
        "n_errors": len(errs),
        "counts_by_group": dict(Counter(r["group"] for r in ok)),
        "targets": ok,
        "solved_siblings": dict(solved_siblings),
        "overview_docs": overviews,
    }
    json.dump(corpus, open(os.path.join(OUT_DIR, "wave4_corpus.json"), "w", encoding="utf-8"), indent=2)

    print(f"\n=== WAVE 4 PHASE 0 COMPLETE: {len(ok)} TARGETS ({len(errs)} errs) + {sum(len(v) for v in solved_siblings.values())} SOLVED SIBLINGS ===")
    for grp, cnt in sorted(corpus["counts_by_group"].items()):
        sub = [r for r in ok if r["group"] == grp]
        aiocs = [r["alpha_ioc"] for r in sub if r["alpha_ioc"] > 0]
        p2s = [r["p2_ioc"] for r in sub if r["p2_ioc"] > 0]
        ma_ioc = round(sum(aiocs) / len(aiocs), 4) if aiocs else 0.0
        max_aioc = round(max(aiocs), 4) if aiocs else 0.0
        max_p2 = round(max(p2s), 4) if p2s else 0.0
        md = round(sum(r["digit_n_groups"] for r in sub) / len(sub), 1)
        ma = round(sum(r["alpha_n_words"] for r in sub) / len(sub), 1)
        print(f"  [{grp:<15}] n={cnt:>2} | mean_a_words={ma:>5.1f} (a_IoC={ma_ioc:.4f}, max={max_aioc:.4f}) | mean_dgrp={md:>5.1f} (max_p2={max_p2:.4f}) | sibs={len(solved_siblings.get(grp,[]))}")

    print("\nTOP HIGH-ALPHA-IoC (>= 0.060) OR HIGH-p2-IoC (>= 0.020) LEADS:")
    for r in sorted(ok, key=lambda x: -(max(x["alpha_ioc"], x["p2_ioc"])))[:25]:
        if r["alpha_ioc"] >= 0.055 or r["p2_ioc"] >= 0.018:
            print(f"  ID {r['cat_id']} [{r['group']:<14}] a_w={r['alpha_n_words']:>3} a_IoC={r['alpha_ioc']:.4f} d_g={r['digit_n_groups']:>3} p2={r['p2_ioc']:.4f} | {r['why'][:42]} | {r['sample_tokens'][:5]}")


if __name__ == "__main__":
    main()
