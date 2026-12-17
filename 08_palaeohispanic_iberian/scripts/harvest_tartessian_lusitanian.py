"""Harvest authentic Tartessian (AEMAP) and Lusitanian (Hesperia) inscriptions."""
import html as htmllib
import json
import os
import re
import time
import urllib.parse
import urllib.request

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw")
os.makedirs(BASE, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (computational-philology-research)"}


def fetch(url, data=None, timeout=25):
    req = urllib.request.Request(url, data=data, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def clean_html_text(s):
    s = re.sub(r"<script[^>]*>.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style[^>]*>.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</(?:p|div|li|tr|h[1-6]|dt|dd)>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = htmllib.unescape(s)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in s.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def harvest_aemap():
    # 1. Get all 62 IDs from the GeoJSON map endpoint (fixing trailing commas in JS)
    qs = "&selected_facets=inscriptions_script:Palaeohispanic&query_type=inscriptions"
    raw = fetch("https://aemap.ac.uk/search/map/?&mime_type=application/json" + qs)
    m = re.search(r"parseMapResults\((.*)\);?\s*$", raw, re.S)
    jtxt = m.group(1) if m else raw
    # Remove JS trailing commas before ] or }
    jtxt = re.sub(r",\s*([\]}])", r"\1", jtxt)
    geo = json.loads(jtxt)
    feats = geo.get("features", [])
    print(f"AEMAP Palaeohispanic GeoJSON features: {len(feats)}")

    records = []
    for idx, feat in enumerate(feats):
        props = feat.get("properties", {})
        rec_id = str(props.get("id", ""))
        name = props.get("name", "")
        coords = feat.get("geometry", {}).get("coordinates", [None, None])
        view_url = f"https://aemap.ac.uk/view/ogamsite/{rec_id}"
        try:
            vhtml = fetch(view_url, timeout=20)
        except Exception as e:
            print(f"  WARN failed {view_url}: {e}")
            continue
        vtxt = clean_html_text(vhtml)

        # Parse inscription strings: look for "Inscription N :" lines
        inscriptions = []
        for im in re.finditer(r"Inscription\s*\d+\s*:\s*([^\n]+)", vtxt):
            val = im.group(1).strip()
            if val:
                inscriptions.append(val)

        # Also check HTML structure around Inscriptions for multi-line or structured fields
        # Extract MLH / J. reference if present
        j_refs = sorted(set(re.findall(r"\bJ\.\d+\.\d+[a-z]?\b", vtxt)))
        # Extract Script field
        script_m = re.findall(r"Script\s*\n\s*([^\n]+)", vtxt)
        lang_m = re.findall(r"Language\s*\n\s*([^\n]+)", vtxt)

        records.append({
            "aemap_id": rec_id,
            "site_name": name,
            "lon": coords[0],
            "lat": coords[1],
            "j_refs": j_refs,
            "inscriptions": inscriptions,
            "scripts": script_m,
            "languages": lang_m,
            "raw_text_view": vtxt,
            "source_url": view_url,
        })
        if (idx + 1) % 15 == 0 or idx == len(feats) - 1:
            print(f"  Fetched {idx + 1}/{len(feats)} AEMAP records...")
        time.sleep(0.15)

    out_path = os.path.join(BASE, "aemap_tartessian_raw.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(records)} AEMAP records to {out_path}")
    non_empty = sum(1 for r in records if r["inscriptions"])
    print(f"  Records with extracted 'Inscription N :' strings: {non_empty}/{len(records)}")
    return records


def harvest_lusitanian():
    data = urllib.parse.urlencode({"lengua": "LUSITANO", "enviar1": "Buscar"}).encode("utf-8")
    body = fetch("http://hesperia.ucm.es/consulta_hesperia/buscador_por_lengua.php", data=data)
    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S | re.I)
    records = []
    for r in rows[1:]:
        tds = re.findall(r"<td[^>]*>(.*?)</td>", r, re.S | re.I)
        if len(tds) < 4:
            continue
        site = clean_html_text(tds[0]).replace("\n", " ")
        ref_mlh = clean_html_text(tds[1]).replace("\n", " ")
        ref_hesp = clean_html_text(tds[2]).replace("\n", " ")
        text = clean_html_text(tds[3])
        id_m = re.search(r"id=(\d+)", r)
        records.append({
            "hesperia_id": id_m.group(1) if id_m else "",
            "site": site,
            "refMLH": ref_mlh,
            "refHesperia": ref_hesp,
            "raw_text": text,
            "language": "LUSITANO",
        })
    out_path = os.path.join(BASE, "hesperia_lusitanian_raw.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(records)} Hesperia Lusitanian records to {out_path}")
    return records


if __name__ == "__main__":
    harvest_aemap()
    harvest_lusitanian()
