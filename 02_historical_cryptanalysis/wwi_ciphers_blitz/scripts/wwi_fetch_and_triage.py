import html as html_lib
import json, math, os, re, sys, time, urllib.request
from collections import Counter, defaultdict

BRAIN = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CAT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "catalogue.json"))
OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
RAW_HTML = os.path.join(OUT_DIR, "raw_html")
os.makedirs(RAW_HTML, exist_ok=True)

WANTED_TAGS = {"transposition", "adfgx", "adfgvx", "abc", "letter", "sb9", "swedish", "dutch"}


def fetch_url(url, cache_name):
    loc = os.path.join(RAW_HTML, cache_name)
    if os.path.exists(loc) and os.path.getsize(loc) > 500:
        return open(loc, encoding="utf-8", errors="replace").read()
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; HistoricalCryptanalysisResearch/1.0)"})
    data = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="replace")
    open(loc, "w", encoding="utf-8").write(data)
    time.sleep(0.08)
    return data


def clean_html_text(s):
    s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</(p|div|li|tr|h[1-6]|pre|dt|dd)>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html_lib.unescape(s)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in s.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def extract_page_fields(raw_html, url):
    """Extract metadata, exact Transcript, Decipherment/Translation (if solved!), cipher overview link, and prev/next links."""
    txt = clean_html_text(raw_html)
    # Extract prev/next message hrefs and cipher overview hrefs
    links = re.findall(r'href="([^"]+)"', raw_html)
    msg_neighbors = []
    overview_links = []
    for lk in links:
        if "/message/" in lk and lk != url and not lk.endswith(url.split("/")[-1]):
            full = lk if lk.startswith("http") else "https://www.ww1ciphers.com" + lk
            if full not in msg_neighbors:
                msg_neighbors.append(full)
        elif any(seg in lk for seg in ["/military/", "/diplomatic/", "/navy/", "/agent/", "/non-german/"]) and "/message/" not in lk:
            full = lk if lk.startswith("http") else "https://www.ww1ciphers.com" + lk
            if full not in overview_links and len(full.split("/")) >= 5:
                overview_links.append(full)

    # Extract key labeled sections from cleaned text
    def grab_field(label):
        m = re.search(rf"(?:^|\n){re.escape(label)}\n([^\n]+)", txt)
        return m.group(1).strip() if m else ""

    # Grab Transcript block (usually between 'Transcript' and next section header like 'Decipherment', 'Notes', 'Source', 'Related', 'Key', 'Back to')
    m_tr = re.search(
        r"(?:^|\n)Transcript\n([\s\S]+?)(?:\n(?:Decipherment|Translation|Plaintext|Key|Notes|Analysis|Comments|Archive|Related|Source|©|The WWI Cipher Repository)\b|\Z)",
        txt,
    )
    transcript = m_tr.group(1).strip() if m_tr else ""

    # Also check <pre> blocks in raw HTML (often holds the exact raw ciphertext!)
    pre_blocks = [clean_html_text(m.group(1)) for m in re.finditer(r"<pre[^>]*>([\s\S]*?)</pre>", raw_html, flags=re.I)]
    if pre_blocks and (not transcript or len(pre_blocks[0]) > len(transcript) * 0.5):
        transcript_pre = "\n".join(pre_blocks)
    else:
        transcript_pre = ""

    # Check if page has a Decipherment / Plaintext section (for solved calibration siblings!)
    m_dec = re.search(
        r"(?:^|\n)(?:Decipherment|Plaintext|German text|Original text)\n([\s\S]{10,1200}?)(?:\n(?:Translation|Notes|Source|Related|©)\b|\Z)",
        txt,
    )
    decipherment = m_dec.group(1).strip() if m_dec else ""
    is_solved = bool(decipherment) or ("Not deciphered" not in txt and ("Deciphered" in txt or "Solved" in txt))

    # Extract candidate cipher groups (uppercase 2-10 char alpha or digit groups) from transcript
    src_tr = transcript_pre if transcript_pre else transcript
    # Skip header line if it looks like date/callsign metadata before groups
    alpha_groups = re.findall(r"\b[A-Z]{4,10}\b", src_tr)
    # Filter out common non-cipher header words
    stop_hdr = {"JANV", "FEVR", "MARS", "AVRIL", "MAI", "JUIN", "JUIL", "AOUT", "SEPT", "OCT", "NOV", "DEC", "HTTP", "HTTPS", "FROM", "STOP", "TEXT", "FUNK", "CHIFFRE", "NR"}
    alpha_groups = [g for g in alpha_groups if g not in stop_hdr]
    digit_groups = re.findall(r"\b\d{3,6}\b", src_tr)

    # Compute IoC on alpha stream
    alpha_stream = "".join(alpha_groups)
    ioc = 0.0
    if len(alpha_stream) >= 10:
        c = Counter(alpha_stream)
        n = len(alpha_stream)
        ioc = sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

    # Compute IoC on digit groups (if numeric code!)
    dig_ioc = 0.0
    if len(digit_groups) >= 5:
        c = Counter(digit_groups)
        n = len(digit_groups)
        dig_ioc = sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

    return {
        "url": url,
        "date_field": grab_field("Date"),
        "archive_ref": grab_field("Archive reference"),
        "cipher_type_key": grab_field("Cipher type and key"),
        "from_to": grab_field("From / to"),
        "where_route": grab_field("Where / route"),
        "is_solved": is_solved,
        "transcript": transcript[:3000],
        "pre_blocks": pre_blocks[:4],
        "decipherment": decipherment[:1500],
        "alpha_groups": alpha_groups,
        "alpha_len": len(alpha_stream),
        "alpha_uniq": len(set(alpha_stream)),
        "alpha_ioc": round(ioc, 5),
        "digit_groups": digit_groups,
        "digit_n_groups": len(digit_groups),
        "digit_uniq_groups": len(set(digit_groups)),
        "digit_ioc": round(dig_ioc, 5),
        "neighbor_urls": msg_neighbors[:4],
        "overview_urls": overview_links[:3],
    }


def main():
    ents = json.loads(open(CAT_PATH, encoding="utf-8").read())["entries"]
    wwi = [e for e in ents if "WWI Cipher Repository" in str(e.get("source", ""))]

    targets = []
    for e in wwi:
        href = (e.get("links") or [{}])[0].get("href", "")
        tag = href.rstrip("/").split("/")[-1].split("-")[-1]
        if tag in WANTED_TAGS:
            targets.append((tag, e, href))

    print(f"Fetching {len(targets)} undeciphered WWI target pages from ww1ciphers.com...")
    parsed_targets = []
    candidate_neighbors = defaultdict(list)
    candidate_overviews = defaultdict(set)

    for idx, (tag, e, href) in enumerate(targets, 1):
        slug = href.rstrip("/").split("/")[-1]
        try:
            raw = fetch_url(href, f"t_{e['id']}_{slug}.html")
            info = extract_page_fields(raw, href)
            info["cat_id"] = e["id"]
            info["tag"] = tag
            info["title"] = e.get("title", "")
            info["cat_date"] = e.get("date", "")
            info["why"] = e.get("why", "")
            parsed_targets.append(info)
            for nb in info["neighbor_urls"]:
                candidate_neighbors[tag].append(nb)
            for ov in info["overview_urls"]:
                candidate_overviews[tag].add(ov)
        except Exception as ex:
            print(f"  ERR {e['id']} ({slug}): {ex}")

    # Fetch 2-3 solved calibration siblings + cipher overview pages per family!
    target_urls = {t["url"] for t in parsed_targets}
    solved_siblings = defaultdict(list)
    overview_docs = {}

    for tag in sorted(WANTED_TAGS):
        # Fetch up to 2 overview pages per tag
        for ov_url in sorted(candidate_overviews[tag])[:2]:
            ov_slug = re.sub(r"[^a-zA-Z0-9_-]", "_", ov_url.replace("https://www.ww1ciphers.com/", ""))[:80]
            try:
                raw = fetch_url(ov_url, f"ov_{tag}_{ov_slug}.html")
                txt = clean_html_text(raw)
                overview_docs[f"{tag}::{ov_url}"] = txt[:4500]
                # Also grab solved message links from the overview page!
                for m in re.finditer(r'href="(/message/[^"]+)"', raw):
                    u2 = "https://www.ww1ciphers.com" + m.group(1)
                    if u2 not in target_urls and u2 not in candidate_neighbors[tag]:
                        candidate_neighbors[tag].append(u2)
            except Exception as ex:
                print(f"  OV ERR {ov_url}: {ex}")

        # Fetch up to 4 non-target neighbor pages to collect >= 2 solved calibration siblings per tag!
        seen_nb = set()
        for nb_url in candidate_neighbors[tag]:
            if nb_url in target_urls or nb_url in seen_nb:
                continue
            seen_nb.add(nb_url)
            if len(solved_siblings[tag]) >= 3:
                break
            nb_slug = nb_url.rstrip("/").split("/")[-1][:70]
            try:
                raw = fetch_url(nb_url, f"sib_{tag}_{nb_slug}.html")
                info = extract_page_fields(raw, nb_url)
                if info["is_solved"] or info["decipherment"]:
                    info["tag"] = tag
                    solved_siblings[tag].append(info)
            except Exception:
                pass

    # Group undeciphered targets into same-day clusters
    clusters = defaultdict(list)
    for t in parsed_targets:
        clusters[(t["tag"], t["cat_date"])].append(t["cat_id"])
    multi_clusters = {f"{tag}::{dt}": ids for (tag, dt), ids in clusters.items() if len(ids) >= 2}

    corpus = {
        "n_targets": len(parsed_targets),
        "by_tag_counts": dict(Counter(t["tag"] for t in parsed_targets)),
        "same_day_depth_clusters": multi_clusters,
        "targets": parsed_targets,
        "solved_siblings": dict(solved_siblings),
        "overview_docs": overview_docs,
    }
    json.dump(corpus, open(os.path.join(OUT_DIR, "wwi_corpus.json"), "w", encoding="utf-8"), indent=2)

    print(f"\n=== PHASE 0 COMPLETE: {len(parsed_targets)} UNDECIPHERED TARGETS + {sum(len(v) for v in solved_siblings.values())} SOLVED SIBLINGS ===")
    print("  Counts by tag:", corpus["by_tag_counts"])
    print("  Same-day depth clusters:", multi_clusters)
    print("\n  --- TARGET TRIAGE SUMMARY (ALL 55) ---")
    for tag in sorted(WANTED_TAGS):
        sub = [t for t in parsed_targets if t["tag"] == tag]
        sib_n = len(solved_siblings.get(tag, []))
        print(f"\n  [{tag.upper()}] ({len(sub)} undeciphered, {sib_n} solved calibration siblings fetched)")
        for t in sorted(sub, key=lambda x: (x["cat_date"], x["cat_id"])):
            print(
                f"    ID={t['cat_id']} | {t['cat_date'][:18]:<18} | a_len={t['alpha_len']:>3} (u={t['alpha_uniq']:>2}, IoC={t['alpha_ioc']:.4f}) "
                f"| d_grp={t['digit_n_groups']:>3} (u={t['digit_uniq_groups']:>3}) | {t['cipher_type_key'][:42]} | {t['from_to'][:28]}"
            )


if __name__ == "__main__":
    main()
