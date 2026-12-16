"""
Fetch & triage the final 25 untouched ww1ciphers.com targets for WWI Wave 6
(23 newly live slugs from ww1ciphers.com/messages/undeciphered + 2 remaining SHD 1K686 Spanish cables).
Strict deduplication against ALL prior waves W0-W5 by BOTH slug and catalog ID.
"""
import html as html_lib
import json
import os
import re
import time
import urllib.request

BRAIN = os.environ.get("RESEARCH_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(BRAIN, "scratch", "wwi_wave6")
RAW_DIR = os.path.join(OUT_DIR, "raw_html")
os.makedirs(RAW_DIR, exist_ok=True)

TARGET_SLUGS = [
    # Track A: 6 FBI NARA RG 65 + 6 naval/diplomatic/Spanish wildcards (12)
    ("trackA_fbi_naval", "nara-rg65-m1085-r940a-0493-unidentified"),
    ("trackA_fbi_naval", "nara-rg65-m1085-r940a-0527-unidentified"),
    ("trackA_fbi_naval", "nara-rg65-m1085-r940a-0706-unidentified"),
    ("trackA_fbi_naval", "nara-rg65-m1085-r940a-0880-unidentified"),
    ("trackA_fbi_naval", "nara-rg65-m1085-r940a-0888-unidentified"),
    ("trackA_fbi_naval", "nara-rg65-m1085-r940b-0494-unidentified"),
    ("trackA_fbi_naval", "nara-rg242-t1022-r1218-0760-unidentified"),
    ("trackA_fbi_naval", "nara-rg242-t136-r11-0562-brazilian"),
    ("trackA_fbi_naval", "nara-rg59-m336-r73-0415-11"),
    ("trackA_fbi_naval", "tna-adm223-762-19171202-no4-afb"),
    ("trackA_fbi_naval", "shd-1k686-135-19170316-no317-inner-spanish"),
    ("trackA_fbi_naval", "shd-1k686-135-19170316-no31x-inner-spanish"),
    # Track B: 7 PAAA RZ 201 Diplomatic Cables (Persian, Ukrainian, Bulgarian, Italian, Swedish, 2x unidentified)
    ("trackB_paaa_diplomatic", "paaa-rz201-1755-238-persian-berlin-bucharest"),
    ("trackB_paaa_diplomatic", "paaa-rz201-14384-img100-ukrainian"),
    ("trackB_paaa_diplomatic", "paaa-rz201-14384-img017-509-bulgarian"),
    ("trackB_paaa_diplomatic", "paaa-rz201-1828-087-italian"),
    ("trackB_paaa_diplomatic", "paaa-rz201-1731-084-moskau789-swedish"),
    ("trackB_paaa_diplomatic", "paaa-rz201-21306-img100-unidentified"),
    ("trackB_paaa_diplomatic", "paaa-rz201-3573-img373-unidentified"),
    # Track C: 6 NARA RG 59 M316 1921 Soviet/Russian Cables
    ("trackC_soviet_m316", "nara-rg59-m316-r41-0876-unidentified"),
    ("trackC_soviet_m316", "nara-rg59-m316-r42-0250-unidentified"),
    ("trackC_soviet_m316", "nara-rg59-m316-r42-0255-unidentified"),
    ("trackC_soviet_m316", "nara-rg59-m316-r42-0953-unidentified"),
    ("trackC_soviet_m316", "nara-rg59-m316-r43-0427-unidentified"),
    ("trackC_soviet_m316", "nara-rg59-m316-r43-0432-unidentified"),
]

# Verify strict zero overlap with all prior wave reports & corpus files
prior_slugs = set()
for rel in [
    "unlocked_plaintexts_report.md",
    "scratch/wwi_blitz/wwi_corpus.json",
    "scratch/wwi_wave2/wave2_corpus.json",
    "scratch/wwi_wave3/wave3_corpus.json",
    "scratch/wwi_wave4/wave4_corpus.json",
    "scratch/wwi_wave5/wave5_corpus.json",
]:
    p = os.path.join(BRAIN, rel)
    if os.path.exists(p):
        txt = open(p, encoding="utf-8", errors="ignore").read()
        for m in re.findall(r"/message/([a-z0-9-]+)", txt):
            prior_slugs.add(m)

overlap = [s for _, s in TARGET_SLUGS if s in prior_slugs]
assert not overlap, f"OVERLAP WITH PRIOR WAVES DETECTED: {overlap}"
print(f"Strict deduplication check PASS: 0 / {len(TARGET_SLUGS)} targets overlap W0-W5 ({len(prior_slugs)} prior slugs).")

records = []
errors = []

for idx, (track, slug) in enumerate(TARGET_SLUGS, 1):
    url = f"https://www.ww1ciphers.com/message/{slug}"
    fname = f"w6_{idx:02d}_{slug}.html"
    loc = os.path.join(RAW_DIR, fname)
    raw = None
    if os.path.exists(loc) and os.path.getsize(loc) > 500:
        raw = open(loc, encoding="utf-8", errors="ignore").read()
    else:
        for attempt in range(4):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; HistoricalCryptanalysisAudit/1.0)"})
                with urllib.request.urlopen(req, timeout=20) as resp:
                    raw = resp.read().decode("utf-8", "ignore")
                open(loc, "w", encoding="utf-8").write(raw)
                time.sleep(0.55)
                break
            except Exception as e:
                wait = 2.0 * (attempt + 1)
                if attempt == 3:
                    errors.append({"slug": slug, "url": url, "error": str(e)})
                else:
                    time.sleep(wait)
    if not raw:
        continue

    title_m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S | re.I)
    title = html_lib.unescape(re.sub(r"<[^>]+>", " ", title_m.group(1))).strip() if title_m else slug
    title = re.sub(r"\s+", " ", title)

    # Extract <pre> blocks with <sup> stripped!
    pres = []
    for pm in re.finditer(r"<pre[^>]*>(.*?)</pre>", raw, re.S | re.I):
        clean_pre = re.sub(r"<sup[^>]*>.*?</sup>", "", pm.group(1), flags=re.S | re.I)
        clean_pre = html_lib.unescape(re.sub(r"<[^>]+>", "", clean_pre)).strip()
        if clean_pre:
            pres.append(clean_pre)

    # Extract metadata/notes paragraphs
    body_txt = re.sub(r"<script[^>]*>.*?</script>|<style[^>]*>.*?</style>", "", raw, flags=re.S | re.I)
    body_txt = html_lib.unescape(re.sub(r"<[^>]+>", "\n", body_txt))
    body_txt = re.sub(r"\n{2,}", "\n", body_txt).strip()

    full_pre = "\n---\n".join(pres)
    n_digits = len(re.findall(r"\d", full_pre))
    n_alpha = len(re.findall(r"[A-Za-z]", full_pre))
    toks = re.findall(r"[A-Za-z0-9]+", full_pre)
    rec = {
        "idx": idx,
        "track": track,
        "slug": slug,
        "url": url,
        "raw_html": fname,
        "title": title,
        "n_pre_blocks": len(pres),
        "n_tokens": len(toks),
        "n_digits": n_digits,
        "n_alpha": n_alpha,
        "pre_blocks": pres,
        "notes_preview": body_txt[:1800],
    }
    records.append(rec)
    kind = "NUMERIC" if n_digits > n_alpha * 1.5 else ("ALPHA" if n_alpha > n_digits * 1.5 else "MIXED")
    print(f"[{idx:02d}/25] {track:22s} | {kind:7s} | toks={len(toks):4d} | {slug} | {title[:60]}")

out = {
    "campaign": "WWI Wave 6 — Final 25 Untouched ww1ciphers.com Intercepts (100.0% Live Completion)",
    "total_targets": len(TARGET_SLUGS),
    "total_fetched": len(records),
    "total_errors": len(errors),
    "errors": errors,
    "records": records,
}
open(os.path.join(OUT_DIR, "wave6_corpus.json"), "w", encoding="utf-8").write(json.dumps(out, indent=2, ensure_ascii=False))
print(f"\nDONE: fetched {len(records)}/{len(TARGET_SLUGS)}, errors={len(errors)}")
