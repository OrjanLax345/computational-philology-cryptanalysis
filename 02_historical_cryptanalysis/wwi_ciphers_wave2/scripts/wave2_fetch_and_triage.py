import concurrent.futures
import html as html_lib
import json, os, re, sys, time, urllib.request
from collections import Counter, defaultdict

BRAIN = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CAT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "catalogue.json"))
OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
RAW_HTML = os.path.join(OUT_DIR, "raw_html")
os.makedirs(RAW_HTML, exist_ok=True)


def fetch_url(url, cache_name):
    loc = os.path.join(RAW_HTML, cache_name)
    if os.path.exists(loc) and os.path.getsize(loc) > 500:
        return open(loc, encoding="utf-8", errors="replace").read()
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; HistoricalCryptanalysisResearch/1.0)"})
            data = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="replace")
            open(loc, "w", encoding="utf-8").write(data)
            time.sleep(0.22)
            return data
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Failed after 3 retries: {url}")


def clean_html_text(s):
    s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</(p|div|li|tr|h[1-6]|pre|dt|dd)>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html_lib.unescape(s)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in s.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def extract_page(raw_html, url):
    txt = clean_html_text(raw_html)

    def grab(label):
        m = re.search(rf"(?:^|\n){re.escape(label)}\n([^\n]+)", txt)
        return m.group(1).strip() if m else ""

    # Exact <pre class="ciphertext"> blocks (never absorb non-ciphertext page chrome!)
    ct_pres = re.findall(r'<pre[^>]*class="[^"]*ciphertext[^"]*"[^>]*>([\s\S]*?)</pre>', raw_html, flags=re.I)
    if not ct_pres:
        ct_pres = re.findall(r"<pre[^>]*>([\s\S]*?)</pre>", raw_html, flags=re.I)
    pre_clean = [html_lib.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in ct_pres]
    raw_pre_joined = "\n\n".join(pre_clean)

    # Extract notes/decipherment if present
    m_dec = re.search(
        r"(?:^|\n)(?:Deciphered plaintext|Decipherment|Plaintext|Translation)\n([\s\S]{10,1200}?)(?:\n(?:Notes|Source|Related|©)\b|\Z)",
        txt,
    )
    decipherment = m_dec.group(1).strip() if m_dec else ""
    is_solved = bool(decipherment) or ("Not deciphered" not in txt and ("Deciphered" in txt or "Solved" in txt))

    # Extract clean ciphertext tokens from <pre> blocks:
    # Separate body lines from obvious header lines (containing colons, lowercase prose words, or 'Telegramm')
    body_lines = []
    for ln in raw_pre_joined.splitlines():
        s = ln.strip()
        if not s:
            continue
        # Keep lines that look predominantly like cipher groups (uppercase 3-12 letter groups, 3-5 digit groups, or 3-letter lowercase naval groups)
        if re.search(r"\b\d{4,5}\b", s) or len(re.findall(r"\b[A-Z?]{4,12}\b", s)) >= 2 or len(re.findall(r"\b[a-z]{3,4}\b", s)) >= 4:
            body_lines.append(s)

    body_txt = "\n".join(body_lines)
    # Alpha stream (excluding short lowercase headers)
    alpha_tokens = re.findall(r"\b[A-Z?]{2,12}\b", body_txt)
    stop = {"TELEGRAMM", "GEORGISCHE", "REGIERUNG", "KAISERLICH", "DEUTSCHE", "BOTSCHAFT", "DECYPHER", "COPY", "TELEGRAM", "CHATHAM", "ZANZIBAR", "CHI", "ZIF", "CUI", "VON", "AUS", "BERLIN", "TIFLIS", "GEHEIM", "EILT", "CALL", "MBK", "STOP", "TEXT", "NR"}
    alpha_tokens = [t for t in alpha_tokens if t not in stop]
    alpha_stream = re.sub(r"[^A-Z]", "", "".join(alpha_tokens))
    ioc = 0.0
    if len(alpha_stream) >= 10:
        c = Counter(alpha_stream)
        n = len(alpha_stream)
        ioc = sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

    digit_groups = re.findall(r"\b[0-9?]{4,5}\b", body_txt)
    # Remove obvious years like 1914..1918 if at start
    digit_groups = [g for g in digit_groups if g not in {"1914", "1915", "1916", "1917", "1918", "1908", "1909"}]

    # Grab neighbor message links & overview links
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
        "pre_raw": raw_pre_joined[:3500],
        "decipherment": decipherment[:1200],
        "alpha_len": len(alpha_stream),
        "alpha_uniq": len(set(alpha_stream)),
        "alpha_ioc": round(ioc, 5),
        "digit_n_groups": len(digit_groups),
        "digit_uniq": len(set(digit_groups)),
        "sample_tokens": alpha_tokens[:8] if alpha_tokens else digit_groups[:8],
        "neighbor_urls": neighbors[:3],
        "overview_urls": overviews[:3],
    }


def classify_wave2(e):
    why = str(e.get("why", ""))
    href = (e.get("links") or [{}])[0].get("href", "")
    slug = href.rstrip("/").split("/")[-1]
    tag = slug.split("-")[-1]

    if "Stations URA" in why:
        return "ura_1914"
    if "East Africa" in why:
        return "east_africa_1914"
    if tag == "vb" or "Genoa" in why:
        return "genoa_vb"
    if e["id"] == 3154 or "New York cover" in why:
        return "boyed_1915"
    if "Spanish Foreign Ministry" in why or tag == "spanish":
        return "spanish"
    if "Vatican" in why or tag == "vatican":
        return "vatican"
    if "Georgian" in why or tag == "georgian":
        return "georgian"
    if "Chapultepec" in why:
        return "chapultepec_1918"
    if "Von der Tann" in why:
        return "von_der_tann_1914"
    return None


def main():
    ents = json.loads(open(CAT_PATH, encoding="utf-8").read())["entries"]
    wwi = [e for e in ents if "WWI Cipher Repository" in str(e.get("source", ""))]

    jobs = []
    for e in wwi:
        grp = classify_wave2(e)
        if grp:
            href = (e.get("links") or [{}])[0].get("href", "")
            jobs.append((grp, e, href))

    def do_one(job):
        grp, e, href = job
        slug = href.rstrip("/").split("/")[-1][:75]
        try:
            raw = fetch_url(href, f"t_{e['id']}_{slug}.html")
            info = extract_page(raw, href)
            info["cat_id"] = e["id"]
            info["group"] = grp
            info["title"] = e.get("title", "")
            info["cat_date"] = e.get("date", "")
            info["why"] = e.get("why", "")
            return info
        except Exception as ex:
            return {"cat_id": e["id"], "group": grp, "url": href, "error": str(ex)}

    print(f"Fetching {len(jobs)} Wave 2 WWI targets politely (cached items instant)...")

    results = []
    for job in jobs:
        results.append(do_one(job))

    ok = [r for r in results if "error" not in r]
    errs = [r for r in results if "error" in r]
    target_urls = {r["url"] for r in ok}

    # Fetch overview docs + up to 2 solved siblings per group!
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
        for ov_url in sorted(ov_by_grp[grp])[:2]:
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
            if nb_url in seen or len(solved_siblings[grp]) >= 2:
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
    json.dump(corpus, open(os.path.join(OUT_DIR, "wave2_corpus.json"), "w", encoding="utf-8"), indent=2)

    print(f"\n=== WAVE 2 PHASE 0 COMPLETE: {len(ok)} TARGETS ({len(errs)} errs) + {sum(len(v) for v in solved_siblings.values())} SOLVED SIBLINGS ===")
    print("  Counts by group:", corpus["counts_by_group"])
    for grp, cnt in sorted(corpus["counts_by_group"].items()):
        sub = [r for r in ok if r["group"] == grp]
        iocs = [r["alpha_ioc"] for r in sub if r["alpha_len"] >= 30]
        mean_ioc = round(sum(iocs) / len(iocs), 4) if iocs else 0.0
        mean_alen = round(sum(r["alpha_len"] for r in sub) / len(sub), 1)
        mean_dgrp = round(sum(r["digit_n_groups"] for r in sub) / len(sub), 1)
        dates = Counter(r["cat_date"] for r in sub).most_common(3)
        print(f"  [{grp:<18}] n={cnt:>2} | mean_alen={mean_alen:>5.1f} (mean_IoC={mean_ioc:.4f}) | mean_dgrp={mean_dgrp:>5.1f} | sibs={len(solved_siblings.get(grp,[]))} | top_dates={dates}")


if __name__ == "__main__":
    main()
