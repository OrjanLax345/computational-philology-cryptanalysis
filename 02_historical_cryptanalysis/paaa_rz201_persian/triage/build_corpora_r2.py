import datetime
import json
import math
import os
import re
import unicodedata
import urllib.request

ROOT = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks\cache\corpora"
NGRAMS_DIR = os.path.join(ROOT, "ngrams")
WORDLISTS_DIR = os.path.join(ROOT, "wordlists")
MANIFEST_PATH = os.path.join(ROOT, "corpora_manifest.json")

HDR = {"User-Agent": "Mozilla/5.0"}

# Standard transliteration map for Persian (Arabic script) -> French-style / Latin romanized Persian
# Strictly standard linguistic mapping (zero cipher leakage)
FA_CHAR_MAP = {
    "ا": "a", "آ": "a", "أ": "a", "إ": "e", "ب": "b", "پ": "p", "ت": "t", "ث": "s",
    "ج": "dj", "چ": "tch", "ح": "h", "خ": "kh", "د": "d", "ذ": "z", "ر": "r", "ز": "z",
    "ژ": "j", "س": "s", "ش": "ch", "ص": "s", "ض": "z", "ط": "t", "ظ": "z", "ع": "a",
    "غ": "gh", "ف": "f", "ق": "gh", "ک": "k", "ك": "k", "گ": "g", "ل": "l", "م": "m",
    "ن": "n", "و": "ou", "ه": "h", "ی": "i", "ي": "i", "ئ": "i", "ة": "eh", "ء": "",
    "ۀ": "eh", "\u200c": "",
}

def fetch_text(url):
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")

def build_weighted_ngrams(word_freq_pairs, n, top_keep=None):
    counts = {}
    total = 0
    for w, freq in word_freq_pairs:
        if len(w) < n:
            continue
        weight = max(1, int(round(math.sqrt(freq))))
        for i in range(len(w) - n + 1):
            g = w[i:i + n]
            counts[g] = counts.get(g, 0) + weight
            total += weight
    floor = math.log10(0.01 / max(1, total))
    items = sorted(counts.items(), key=lambda kv: -kv[1])
    if top_keep:
        items = items[:top_keep]
    probs = {g: round(math.log10(c / total), 5) for g, c in items}
    return {"total_ngrams": total, "unique_ngrams": len(counts), "floor_log10": round(floor, 5), "probs": probs}

def romanize_fa(word):
    out = []
    for ch in word:
        out.append(FA_CHAR_MAP.get(ch, ""))
    res = "".join(out)
    # collapse triple repeats
    res = re.sub(r"([a-z])\1\1+", r"\1\1", res)
    return res

def main():
    manifest = json.load(open(MANIFEST_PATH, encoding="utf-8"))

    # 1. Turkish (tr), Persian (fa), Arabic (ar) from hermitdave/FrequencyWords
    for lc, desc in [("tr", "Turkish (ASCII-folded + original)"), ("fa", "Persian (Arabic script)"), ("ar", "Arabic (Arabic script)")]:
        url = f"https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/{lc}/{lc}_50k.txt"
        raw = fetch_text(url)
        wl_path = os.path.join(WORDLISTS_DIR, f"{lc}_words.txt")
        words_freq = []
        with open(wl_path, "w", encoding="utf-8") as f:
            for ln in raw.splitlines():
                parts = ln.strip().split()
                if len(parts) >= 2 and parts[1].isdigit():
                    w = parts[0].strip()
                    freq = int(parts[1])
                    f.write(f"{w}\t{freq}\n")
                    words_freq.append((w, freq))
        manifest["languages"][lc] = {
            "alphabet": desc,
            "sources": [],
            "wordlist_path": wl_path,
            "wordlist_count": len(words_freq),
            "wordlist_source": url,
        }
        print(f"Wordlist {lc}: {len(words_freq)} words")

        # Build Turkish Latin a-z n-grams (folding ç->c, ğ->g, ı->i, ö->o, ş->s, ü->u)
        if lc == "tr":
            tr_map = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
            wf_az = []
            for w, fr in words_freq:
                wa = re.sub(r"[^a-z]", "", w.translate(tr_map).lower())
                if len(wa) >= 2:
                    wf_az.append((wa, fr))
            ng3 = build_weighted_ngrams(wf_az, 3)
            ng4 = build_weighted_ngrams(wf_az, 4, top_keep=35000)
            p3 = os.path.join(NGRAMS_DIR, "tr_3gram.json")
            p4 = os.path.join(NGRAMS_DIR, "tr_4gram.json")
            json.dump(ng3, open(p3, "w", encoding="utf-8"))
            json.dump(ng4, open(p4, "w", encoding="utf-8"))
            manifest["languages"]["tr"]["ngrams_3_path"] = p3
            manifest["languages"]["tr"]["ngrams_3_unique"] = ng3["unique_ngrams"]
            manifest["languages"]["tr"]["ngrams_4_path"] = p4
            manifest["languages"]["tr"]["ngrams_4_unique"] = ng4["unique_ngrams"]
            print(f"Built tr n-grams: 3g={ng3['unique_ngrams']}, 4g={len(ng4['probs'])}")

        # Build Romanized Persian (fa_rom) wordlist & n-grams from fa_50k.txt
        if lc == "fa":
            wf_rom = []
            rom_path = os.path.join(WORDLISTS_DIR, "fa_rom_words.txt")
            seen_rom = {}
            for w, fr in words_freq:
                wr = romanize_fa(w)
                if len(wr) >= 2 and re.fullmatch(r"[a-z]+", wr):
                    seen_rom[wr] = seen_rom.get(wr, 0) + fr
            rom_items = sorted(seen_rom.items(), key=lambda kv: -kv[1])
            with open(rom_path, "w", encoding="utf-8") as f:
                for wr, fr in rom_items:
                    f.write(f"{wr}\t{fr}\n")
                    wf_rom.append((wr, fr))
            ng3 = build_weighted_ngrams(wf_rom, 3)
            ng4 = build_weighted_ngrams(wf_rom, 4, top_keep=35000)
            p3 = os.path.join(NGRAMS_DIR, "fa_rom_3gram.json")
            p4 = os.path.join(NGRAMS_DIR, "fa_rom_4gram.json")
            json.dump(ng3, open(p3, "w", encoding="utf-8"))
            json.dump(ng4, open(p4, "w", encoding="utf-8"))
            manifest["languages"]["fa_rom"] = {
                "alphabet": "a-z (standard Latin/French-style romanization derived from fa_50k.txt)",
                "sources": [],
                "wordlist_path": rom_path,
                "wordlist_count": len(wf_rom),
                "wordlist_source": url + " (romanized)",
                "ngrams_3_path": p3,
                "ngrams_3_unique": ng3["unique_ngrams"],
                "ngrams_4_path": p4,
                "ngrams_4_unique": ng4["unique_ngrams"],
            }
            print(f"Built fa_rom wordlist={len(wf_rom)}, n-grams: 3g={ng3['unique_ngrams']}, 4g={len(ng4['probs'])}")

    manifest["generated_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Updated {MANIFEST_PATH}")

if __name__ == "__main__":
    main()
