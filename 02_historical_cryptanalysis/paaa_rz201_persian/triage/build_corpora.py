import json
import math
import os
import re
import unicodedata
import urllib.request
from collections import Counter
from datetime import datetime, timezone

BASE_CRACKS = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
CORPORA_DIR = os.path.join(BASE_CRACKS, "cache", "corpora")
RAW_DIR = os.path.join(CORPORA_DIR, "raw")
NGRAM_DIR = os.path.join(CORPORA_DIR, "ngrams")
WORDLIST_DIR = os.path.join(CORPORA_DIR, "wordlists")

for d in (CORPORA_DIR, RAW_DIR, NGRAM_DIR, WORDLIST_DIR):
    os.makedirs(d, exist_ok=True)

HDR = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) HistoricalCryptanalysis/1.0"}

GUTENBERG_SOURCES = {
    "en": [
        {"id": 1342, "title": "Pride and Prejudice", "author": "Jane Austen"},
        {"id": 1661, "title": "The Adventures of Sherlock Holmes", "author": "Arthur Conan Doyle"},
    ],
    "fr": [
        {"id": 17989, "title": "Le Comte de Monte-Cristo, Tome I", "author": "Alexandre Dumas"},
        {"id": 5097, "title": "Vingt mille lieues sous les mers", "author": "Jules Verne"},
    ],
    "de": [
        {"id": 2407, "title": "Die Leiden des jungen Werthers", "author": "Johann Wolfgang von Goethe"},
        {"id": 5323, "title": "Effi Briest", "author": "Theodor Fontane"},
        {"id": 22367, "title": "Die Verwandlung", "author": "Franz Kafka"},
    ],
    "it": [
        {"id": 1232, "title": "Il Principe", "author": "Niccolò Machiavelli"},
        {"id": 24136, "title": "I Promessi Sposi", "author": "Alessandro Manzoni"},
    ],
    "es": [
        {"id": 2000, "title": "Don Quijote", "author": "Miguel de Cervantes"},
    ],
    "la": [
        {"id": 10657, "title": "Commentarii de Bello Gallico", "author": "Julius Caesar"},
        {"id": 47001, "title": "De Officiis", "author": "Marcus Tullius Cicero"},
    ],
    "nl": [
        {"id": 11024, "title": "Max Havelaar", "author": "Multatuli"},
        {"id": 12026, "title": "Camera Obscura", "author": "Nicolaas Beets"},
    ],
}

FREQWORDS_LANGS = ["en", "fr", "it", "es", "de", "nl", "pt", "sv"]


def fetch_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def strip_gutenberg_boilerplate(text: str) -> str:
    start_m = re.search(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", text, re.I | re.S)
    if start_m:
        text = text[start_m.end():]
    end_m = re.search(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK", text, re.I)
    if end_m:
        text = text[:end_m.start()]
    return text


def normalize_az(text: str) -> str:
    # NFKD strip combining marks -> lowercase a-z only
    decomposed = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]", "", stripped.lower())


def normalize_de_umlaut29(text: str) -> str:
    # Preserve ä, ö, ü as distinct letters (29-letter German alphabet), ß -> ss, strip other diacritics
    text = text.lower().replace("ß", "ss")
    out = []
    for ch in text:
        if "a" <= ch <= "z" or ch in ("ä", "ö", "ü"):
            out.append(ch)
        else:
            dec = unicodedata.normalize("NFKD", ch)
            for d in dec:
                if "a" <= d <= "z":
                    out.append(d)
    return "".join(out)


def build_ngram_stats(stream: str, n: int, min_count: int = 1) -> dict:
    total = max(1, len(stream) - n + 1)
    counts = Counter(stream[i:i + n] for i in range(len(stream) - n + 1))
    vocab_size = len(counts)
    # Add-0.1 smoothing
    alpha = 0.1
    denom = total + alpha * max(1, vocab_size)
    log_probs = {}
    for gram, c in counts.items():
        if c >= min_count:
            log_probs[gram] = round(math.log10((c + alpha) / denom), 6)
    floor_log_prob = round(math.log10(alpha / denom), 6)
    return {
        "n": n,
        "total_ngrams": total,
        "unique_ngrams": vocab_size,
        "stored_ngrams": len(log_probs),
        "floor_log10_prob": floor_log_prob,
        "log10_probs": log_probs,
    }


def extract_words_from_text(text: str) -> list[str]:
    decomposed = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    words = re.findall(r"[a-z]{2,}", stripped.lower())
    return words


def main():
    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "zero_cipher_leakage": True,
        "description": "External standard target-language literary corpora, wordlists, and character 3-gram/4-gram log10-probability models.",
        "languages": {},
    }

    # 1. Process Gutenberg literary corpora
    lang_streams = {}
    for lang, books in GUTENBERG_SOURCES.items():
        raw_texts = []
        sources_meta = []
        for b in books:
            gid = b["id"]
            url = f"https://www.gutenberg.org/cache/epub/{gid}/pg{gid}.txt"
            raw_path = os.path.join(RAW_DIR, f"pg{gid}_{lang}.txt")
            if not os.path.exists(raw_path):
                data = fetch_bytes(url)
                with open(raw_path, "wb") as f:
                    f.write(data)
            txt = open(raw_path, encoding="utf-8", errors="replace").read()
            body = strip_gutenberg_boilerplate(txt)
            raw_texts.append(body)
            sources_meta.append({
                "source_type": "Project Gutenberg",
                "gutenberg_id": gid,
                "title": b["title"],
                "author": b["author"],
                "url": url,
                "raw_path": raw_path,
                "body_chars": len(body),
            })

        combined_body = "\n".join(raw_texts)
        az_stream = normalize_az(combined_body)
        lang_streams[lang] = (az_stream, combined_body)

        # Save normalized stream sample / stats & 3-gram / 4-gram models
        ng3 = build_ngram_stats(az_stream, 3, min_count=1)
        ng4 = build_ngram_stats(az_stream, 4, min_count=2)
        p3 = os.path.join(NGRAM_DIR, f"{lang}_3gram.json")
        p4 = os.path.join(NGRAM_DIR, f"{lang}_4gram.json")
        with open(p3, "w", encoding="utf-8") as f:
            json.dump(ng3, f)
        with open(p4, "w", encoding="utf-8") as f:
            json.dump(ng4, f)

        manifest["languages"][lang] = {
            "alphabet": "a-z (26, NFKD diacritics stripped)",
            "corpus_chars_az": len(az_stream),
            "sources": sources_meta,
            "ngrams_3_path": p3,
            "ngrams_3_unique": ng3["unique_ngrams"],
            "ngrams_4_path": p4,
            "ngrams_4_unique": ng4["unique_ngrams"],
            "ngrams_4_stored": ng4["stored_ngrams"],
        }
        print(f"Built {lang} n-grams: chars={len(az_stream):,}, 3g={ng3['unique_ngrams']:,}, 4g={ng4['stored_ngrams']:,}")

    # Special 29-letter German umlaut model (a-z + äöü) for 29-letter WWI ciphers
    if "de" in lang_streams:
        _, de_body = lang_streams["de"]
        de29_stream = normalize_de_umlaut29(de_body)
        ng3_29 = build_ngram_stats(de29_stream, 3, min_count=1)
        ng4_29 = build_ngram_stats(de29_stream, 4, min_count=2)
        p3_29 = os.path.join(NGRAM_DIR, "de_umlaut29_3gram.json")
        p4_29 = os.path.join(NGRAM_DIR, "de_umlaut29_4gram.json")
        with open(p3_29, "w", encoding="utf-8") as f:
            json.dump(ng3_29, f)
        with open(p4_29, "w", encoding="utf-8") as f:
            json.dump(ng4_29, f)
        manifest["languages"]["de_umlaut29"] = {
            "alphabet": "a-z + äöü (29)",
            "corpus_chars": len(de29_stream),
            "sources": manifest["languages"]["de"]["sources"],
            "ngrams_3_path": p3_29,
            "ngrams_3_unique": ng3_29["unique_ngrams"],
            "ngrams_4_path": p4_29,
            "ngrams_4_unique": ng4_29["unique_ngrams"],
            "ngrams_4_stored": ng4_29["stored_ngrams"],
        }
        print(f"Built de_umlaut29 n-grams: chars={len(de29_stream):,}, 3g={ng3_29['unique_ngrams']:,}, 4g={ng4_29['stored_ngrams']:,}")

    # 2. Fetch FrequencyWords wordlists for en, fr, it, es, de, nl, pt, sv + build Latin wordlist from Gutenberg
    for lang in FREQWORDS_LANGS:
        url = f"https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/{lang}/{lang}_50k.txt"
        raw_wl = os.path.join(RAW_DIR, f"{lang}_50k.txt")
        if not os.path.exists(raw_wl):
            data = fetch_bytes(url)
            with open(raw_wl, "wb") as f:
                f.write(data)
        words_clean = []
        seen_w = set()
        for ln in open(raw_wl, encoding="utf-8", errors="replace"):
            parts = ln.strip().split()
            if not parts:
                continue
            w = normalize_az(parts[0])
            if len(w) >= 2 and w not in seen_w:
                seen_w.add(w)
                words_clean.append(w)
        wl_path = os.path.join(WORDLIST_DIR, f"{lang}_words.txt")
        with open(wl_path, "w", encoding="utf-8") as f:
            f.write("\n".join(words_clean) + "\n")

        if lang not in manifest["languages"]:
            manifest["languages"][lang] = {"alphabet": "a-z (26)", "sources": []}
        manifest["languages"][lang]["wordlist_path"] = wl_path
        manifest["languages"][lang]["wordlist_count"] = len(words_clean)
        manifest["languages"][lang]["wordlist_source"] = url
        print(f"Wordlist {lang}: {len(words_clean):,} words")

    # Latin wordlist from Gutenberg Latin texts
    if "la" in lang_streams:
        _, la_body = lang_streams["la"]
        la_counts = Counter(extract_words_from_text(la_body))
        la_words = [w for w, _ in la_counts.most_common()]
        la_wl_path = os.path.join(WORDLIST_DIR, "la_words.txt")
        with open(la_wl_path, "w", encoding="utf-8") as f:
            f.write("\n".join(la_words) + "\n")
        manifest["languages"]["la"]["wordlist_path"] = la_wl_path
        manifest["languages"]["la"]["wordlist_count"] = len(la_words)
        manifest["languages"]["la"]["wordlist_source"] = "Derived from Gutenberg Latin corpus (pg10657, pg47001)"
        print(f"Wordlist la: {len(la_words):,} words")

    manifest_path = os.path.join(CORPORA_DIR, "corpora_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Wrote", manifest_path)


if __name__ == "__main__":
    main()
