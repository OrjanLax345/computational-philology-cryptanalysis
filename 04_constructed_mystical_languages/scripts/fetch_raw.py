import urllib.request, os, json

BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\enochian_work"
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)

FILES = [
    ("keys.csv", "https://raw.githubusercontent.com/enochian-osp/data/master/keys/keys.csv"),
    ("dictionary.json", "https://raw.githubusercontent.com/enochian-osp/data/master/dictionary/dictionary.json"),
    ("letters.json", "https://raw.githubusercontent.com/enochian-osp/data/master/letters/letters.json"),
    ("sl3189.htm", "https://www.esotericarchives.com/dee/sl3189.htm"),
    ("tfr.htm", "https://www.esotericarchives.com/dee/tfr/tfr.htm"),
    ("tfr2.htm", "https://www.esotericarchives.com/dee/tfr/tfr2.htm"),
]

for fn, url in FILES:
    loc = os.path.join(RAW, fn)
    if os.path.exists(loc) and os.path.getsize(loc) > 500:
        print(f"CACHED {fn}: {os.path.getsize(loc):,} bytes")
        continue
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        b = urllib.request.urlopen(req, timeout=30).read()
        open(loc, "wb").write(b)
        print(f"DL OK  {fn}: {len(b):,} bytes")
    except Exception as e:
        # Try 'main' branch fallback for GitHub
        if "/master/" in url:
            try:
                req = urllib.request.Request(url.replace("/master/", "/main/"), headers={"User-Agent": "Mozilla/5.0"})
                b = urllib.request.urlopen(req, timeout=30).read()
                open(loc, "wb").write(b)
                print(f"DL OK  {fn} (main): {len(b):,} bytes")
                continue
            except Exception as e2:
                print(f"ERR    {fn}: {e2}")
                continue
        print(f"ERR    {fn}: {e}")

# Quick schema peek
print("\n--- keys.csv (first 8 lines) ---")
if os.path.exists(os.path.join(RAW, "keys.csv")):
    for line in open(os.path.join(RAW, "keys.csv"), encoding="utf-8", errors="ignore").readlines()[:8]:
        print(" ", line.strip()[:140])

print("\n--- dictionary.json (sample) ---")
if os.path.exists(os.path.join(RAW, "dictionary.json")):
    dj = json.load(open(os.path.join(RAW, "dictionary.json"), encoding="utf-8"))
    print(" type:", type(dj), "len:", len(dj))
    print(" sample:", str(dj[:2] if isinstance(dj, list) else list(dj.items())[:2])[:400])

print("\n--- letters.json (sample) ---")
if os.path.exists(os.path.join(RAW, "letters.json")):
    lj = json.load(open(os.path.join(RAW, "letters.json"), encoding="utf-8"))
    print(" type:", type(lj), "len:", len(lj))
    print(" sample:", str(lj[:3] if isinstance(lj, list) else list(lj.items())[:3])[:400])

print("\n--- sl3189.htm (table structure peek) ---")
if os.path.exists(os.path.join(RAW, "sl3189.htm")):
    txt = open(os.path.join(RAW, "sl3189.htm"), encoding="utf-8", errors="ignore").read()
    import re
    tables = re.findall(r"<table[^>]*>", txt, re.I)
    pres = re.findall(r"<pre[^>]*>", txt, re.I)
    print(" <table> count:", len(tables), "<pre> count:", len(pres))
    # Print a slice around first table or pre
    m = re.search(r"(?:<table|<pre|Leaf\s*1|49)", txt, re.I)
    if m:
        print(" snippet:", txt[m.start():m.start()+700].replace("\n", " "))
