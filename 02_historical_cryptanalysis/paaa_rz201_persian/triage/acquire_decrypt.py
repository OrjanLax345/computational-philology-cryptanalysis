import json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_IN = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers"
CRACKS_DIR = os.path.join(BASE_IN, "sweet_spot_cracks")
OUT_DECRYPT = os.path.join(CRACKS_DIR, "cache", "decrypt")
os.makedirs(OUT_DECRYPT, exist_ok=True)
os.makedirs(os.path.join(CRACKS_DIR, "triage"), exist_ok=True)

EXCLUDED_IDS = {"5005", "9586", "9588", "4486", "4487", "4488", "4489", "4332", "6", "1469", "1470"}
EXCLUDED_SLUGS = [
    "sforza 1597", "casimir 1618", "lope hurtado 1524", "lope hurtado",
    "wilkinson", "agent 13", "caulaincourt 1814 n131", "caulaincourt",
    "reede 1796", "fleury 1585", "willem lodewijk", "rålamb 1657", "ralamb 1657",
    "hildegard lingua ignota", "hildegard", "liber linteus",
    "baner_1640", "birago_1571", "sp53_16_78_79", "manchester_1783", "van_gelder_1809"
]

def is_r2_excluded(rid: str, title: str = "", url: str = "") -> tuple[bool, str]:
    norm_id = rid.strip().lstrip("Rr")
    if norm_id in EXCLUDED_IDS:
        return True, f"Normalized DECRYPT ID {norm_id} in hard exclusion list"
    hay = f"{title} {url}".lower()
    for s in EXCLUDED_SLUGS:
        if s in hay:
            return True, f"Named exclusion '{s}' matched in title/url"
    return False, ""

HDR = {"User-Agent": "Mozilla/5.0"}

records = json.load(open(os.path.join(BASE_IN, "decrypt_transc_clean.json"), encoding="utf-8"))
print(f"Loaded {len(records)} records from decrypt_transc_clean.json")

def fetch_doc(rec):
    rid = str(rec["id"])
    name = rec.get("name", "")
    url = f"https://de-crypt.org/decrypt-web/RecordsView/{rid}"
    excl, reason = is_r2_excluded(rid, name, url)
    if excl:
        return {"id": rid, "status": "EXCLUDED_R2", "reason": reason, "files": []}
    txt_docs = [d for d in rec.get("docs", []) if d.get("file", "").lower().endswith(".txt")]
    if not txt_docs:
        return {"id": rid, "status": "NO_TXT_DOC", "reason": "No .txt doc listed", "files": []}
    saved = []
    errors = []
    for d in txt_docs:
        fn = d["file"]
        furl = f"https://de-crypt.org/decrypt-custom/filesrv/?file={fn}"
        out_path = os.path.join(OUT_DECRYPT, f"R{rid}_{fn}")
        try:
            req = urllib.request.Request(furl, headers=HDR)
            with urllib.request.urlopen(req, timeout=15) as r:
                raw = r.read()
                cd = r.headers.get("Content-Disposition", "")
                ctype = r.headers.get("Content-Type", "")
            if ("forbidden.png" in cd.lower() or raw.startswith(b"\x89PNG")
                or b"<html" in raw[:400].lower() or b"<!doctype" in raw[:400].lower()):
                errors.append(f"{fn}: blocked/non-text ({ctype}, {cd})")
                continue
            txt = raw.decode("utf-8", errors="replace").strip()
            if len(txt) < 20:
                errors.append(f"{fn}: too short ({len(txt)} chars)")
                continue
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(txt)
            saved.append({"file": fn, "label": d.get("label", ""), "path": out_path, "chars": len(txt)})
        except Exception as e:
            errors.append(f"{fn}: {e}")
    if saved:
        return {"id": rid, "status": "OK", "files": saved, "errors": errors}
    return {"id": rid, "status": "REJECT_NO_PUBLIC_TXT", "reason": "; ".join(errors), "files": []}

results = []
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = [ex.submit(fetch_doc, r) for r in records]
    for f in as_completed(futs):
        results.append(f.result())

ok = [x for x in results if x["status"] == "OK"]
excl = [x for x in results if x["status"] == "EXCLUDED_R2"]
no_pub = [x for x in results if x["status"] == "REJECT_NO_PUBLIC_TXT"]
print(f"OK public .txt: {len(ok)}, EXCLUDED_R2: {len(excl)}, REJECT_NO_PUBLIC_TXT: {len(no_pub)}")
for x in sorted(ok, key=lambda z: int(z["id"])):
    print(f"  R{x['id']:<5} -> {[f['file'] + ' (' + str(f['chars']) + 'c)' for f in x['files']]}")
