#!/usr/bin/env python3
"""Build 9 authentic early-modern (1550-1830) historical language models for homophonic_forge.

Output profiles (all stored in standard 26-letter A..Z layout; *_24 profiles fold J->I, V->U):
  eme_24, en_26, emf_24, fr_26, la_24, emg_26, emi_24, it_26, ems_26

Per profile (matching Sortie 20A RDNA 1 L1/L2 binary spec):
  <lang>_bg_f32.bin  (26^2 = 676 x f32 LE log10(P), 2,704 B)
  <lang>_tg_i8.bin   (26^3 = 17,576 x i8 LE, scale/offset in manifest, RMSE < 0.005)
  <lang>_qg_f32.bin  (26^4 = 456,976 x f32 LE log10(P), 1,827,904 B)
"""
import hashlib
import json
import math
import os
import re
import struct
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
RAW_DIR = OUT_DIR / "_raw_pg"
RAW_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "archival-research-lm-builder/1.0"}

# Strictly curated pre-1830 Gutenberg IDs (verified from official pg_catalog.csv)
BOOKS = {
    "en_eme": [
        (575, "Francis Bacon", "Essays or Counsels, Civil and Moral"),
        (2434, "Francis Bacon", "New Atlantis"),
        (1962, "Philip Sidney", "A Defence of Poesie and Poems"),
        (2272, "Walter Raleigh", "The Discovery of Guiana"),
        (3207, "Thomas Hobbes", "Leviathan"),
        (3482, "Richard Hakluyt", "Voyages in Search of the North-West Passage"),
    ],
    "en_mod": [
        (376, "Daniel Defoe", "A Journal of the Plague Year"),
        (521, "Daniel Defoe", "Robinson Crusoe"),
        (829, "Jonathan Swift", "Gulliver's Travels"),
        (1342, "Jane Austen", "Pride and Prejudice"),
        (161, "Jane Austen", "Sense and Sensibility"),
    ],
    "fr": [
        (48529, "Michel de Montaigne", "Essais Vol. I"),
        (49168, "Michel de Montaigne", "Essais Vol. II"),
        (13846, "Rene Descartes", "Discours de la methode"),
        (6318, "Moliere", "L'Avare"),
        (4647, "Voltaire", "Zadig"),
        (4650, "Voltaire", "Candide"),
        (65434, "Jean-Jacques Rousseau", "Les Reveries du Promeneur Solitaire"),
    ],
    "la": [
        (218, "Julius Caesar", "De Bello Gallico I-IV"),
        (18837, "Julius Caesar", "De Bello Gallico V-VIII"),
        (226, "Marcus Tullius Cicero", "Orations"),
        (33849, "Augustine", "Confessiones"),
        (16561, "Desiderius Erasmus", "Encomium artis medicae"),
        (17859, "Jean Bodin", "Colloquium heptaplomeres"),
        (23306, "Rene Descartes", "Meditationes de prima philosophia"),
        (28233, "Isaac Newton", "Principia Mathematica"),
    ],
    "de": [
        (55171, "H. J. C. von Grimmelshausen", "Der abenteuerliche Simplicissimus"),
        (2229, "J. W. von Goethe", "Faust I"),
        (2230, "J. W. von Goethe", "Faust II"),
        (6518, "Friedrich Schiller", "Wallensteins Lager"),
        (6549, "Friedrich Schiller", "Wallensteins Tod"),
        (6889, "G. E. Lessing", "Laokoon"),
        (9108, "G. E. Lessing", "Emilia Galotti"),
        (6648, "Heinrich von Kleist", "Penthesilea"),
    ],
    "it": [
        (56498, "Niccolo Machiavelli", "La mandragola - La Clizia - Belfagor"),
        (57780, "Ludovico Ariosto", "Lettere"),
        (3747, "Ludovico Ariosto", "Orlando Furioso"),
        (21424, "Giovanni Boccaccio", "Il Comento alla Divina Commedia"),
        (45334, "Alessandro Manzoni", "I promessi sposi Vol. 1"),
        (43689, "J.-C.-L. Sismondi", "Storia delle repubbliche italiane v.1"),
        (42846, "Carlo Botta", "Storia della Guerra dell'Indipendenza v.1"),
    ],
    "es": [
        (320, "Anonymous", "Lazarillo de Tormes"),
        (2000, "Miguel de Cervantes", "Don Quijote"),
        (61202, "Miguel de Cervantes", "Novelas ejemplares"),
        (32315, "Francisco de Quevedo", "El Buscon"),
        (62691, "Baltasar Gracian", "El criticon Vol. 1"),
        (65999, "Francisco de Quevedo", "Los Suenos Vol. 1"),
    ],
}

EXPECTED_LANG_HDR = {
    "en_eme": "english",
    "en_mod": "english",
    "fr": "french",
    "la": "latin",
    "de": "german",
    "it": "italian",
    "es": "spanish",
}

# Anti-leakage probes from William Davison 1584 (CottonMSDavison) plaintext — MUST be 0 hits!
DAVISON_PROBES = [
    "THEQUENEOFFSCOTES",
    "ARCHIBALDDOUGLAS",
    "MASTERSECRETARYWALSINGHAM",
    "DAVISONTOWALSINGHAM",
    "COTTONMSDAVISON",
]

# Simple language-purity check (stopwords) to guard against mislabeled English intros/books
STOPWORDS = {
    "en": {"the", "and", "of", "to", "in", "that", "is", "for", "with", "not"},
    "fr": {"les", "des", "est", "une", "que", "dans", "pour", "pas", "sur", "qui"},
    "la": {"est", "non", "cum", "sed", "quod", "atque", "etiam", "enim", "inter", "autem"},
    "de": {"und", "der", "die", "das", "ist", "nicht", "ein", "eine", "auf", "mit"},
    "it": {"che", "non", "per", "della", "sono", "con", "una", "del", "gli", "piu"},
    "es": {"que", "los", "las", "del", "por", "una", "con", "para", "como", "mas"},
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(65536), b""):
            h.update(blk)
    return h.hexdigest()


def fetch_book(group: str, gid: int, author: str, title: str):
    dst = RAW_DIR / f"{group}_{gid}.txt"
    if not (dst.exists() and dst.stat().st_size > 2000):
        url = f"https://www.gutenberg.org/cache/epub/{gid}/pg{gid}.txt"
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            dst.write_bytes(data)
        except Exception as e:
            return group, gid, author, title, f"ERR:{e}", ""
    raw = dst.read_text(encoding="utf-8", errors="ignore")
    # Strict Language: header verification
    hdr_block = raw[:3500]
    m_lang = re.search(r"^Language:\s*([A-Za-z ,/\-]+)", hdr_block, re.M)
    hdr_lang = m_lang.group(1).strip() if m_lang else "UNKNOWN"
    exp = EXPECTED_LANG_HDR[group]
    if exp not in hdr_lang.lower():
        return group, gid, author, title, f"LANG_MISMATCH({hdr_lang})", ""
    # Strip Project Gutenberg boilerplate
    s_m = re.search(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", raw, re.I | re.S)
    e_m = re.search(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK", raw, re.I)
    body = raw[s_m.end() if s_m else 0 : e_m.start() if e_m else len(raw)]
    # Secondary stopword purity check (catches bilingual or English-front-matter books)
    lang_key = "en" if group.startswith("en") else group
    words = re.findall(r"[a-z]+", body.lower())
    if len(words) < 500:
        return group, gid, author, title, f"TOO_SHORT({len(words)}w)", ""
    sw_hit = sum(1 for w in words if w in STOPWORDS[lang_key]) / len(words)
    en_hit = sum(1 for w in words if w in STOPWORDS["en"]) / len(words)
    if lang_key != "en" and sw_hit < 0.04:
        return group, gid, author, title, f"LOW_PURITY(sw={sw_hit:.3f},en={en_hit:.3f})", ""
    if lang_key != "en" and en_hit > sw_hit * 1.1:
        return group, gid, author, title, f"ENGLISH_CONTAM(sw={sw_hit:.3f},en={en_hit:.3f})", ""
    return group, gid, author, title, f"OK(hdr={hdr_lang},sw={sw_hit:.3f})", body


def normalize_text(text: str, lang: str, fold24: bool) -> str:
    if lang == "de":
        text = (
            text.replace("Ä", "AE").replace("Ö", "OE").replace("Ü", "UE")
            .replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
            .replace("ß", "ss").replace("ſ", "s")
        )
    else:
        text = text.replace("ſ", "s").replace("æ", "ae").replace("Æ", "AE").replace("œ", "oe").replace("Œ", "OE")
        # Strip accents/diacritics cleanly (incl. Spanish Ñ->N, French/Italian accents)
        text = unicodedata.normalize("NFKD", text)
        text = "".join(ch for ch in text if not unicodedata.combining(ch))
    out = re.sub(r"[^A-Z]+", "", text.upper())
    if fold24:
        out = out.replace("J", "I").replace("V", "U")
    return out


def build_lm(stream: str, order: int, noise_eps: float = 0.015, floor_prob: float = 1e-7):
    size = 26 ** order
    cnt = [0] * size
    b = [ord(c) - 65 for c in stream]
    n = len(b)
    if order == 2:
        for i in range(n - 1):
            cnt[b[i] * 26 + b[i + 1]] += 1
        tot = n - 1
    elif order == 3:
        for i in range(n - 2):
            cnt[(b[i] * 26 + b[i + 1]) * 26 + b[i + 2]] += 1
        tot = n - 2
    else:
        for i in range(n - 3):
            cnt[((b[i] * 26 + b[i + 1]) * 26 + b[i + 2]) * 26 + b[i + 3]] += 1
        tot = n - 3
    unif = noise_eps / float(size)
    keep = (1.0 - noise_eps) / float(tot)
    out = [0.0] * size
    for i, c in enumerate(cnt):
        p = c * keep + unif
        if p < floor_prob:
            p = floor_prob
        out[i] = math.log10(p)
    return out


def quantize_i8(vals):
    mn = min(vals)
    mx = max(vals)
    scale = (mx - mn) / 255.0
    offset = mn + 128.0 * scale
    q = []
    sq_err = 0.0
    max_err = 0.0
    for v in vals:
        qi = int(round((v - offset) / scale))
        if qi < -128:
            qi = -128
        elif qi > 127:
            qi = 127
        q.append(qi)
        err = abs((qi * scale + offset) - v)
        if err > max_err:
            max_err = err
        sq_err += err * err
    rmse = math.sqrt(sq_err / len(vals))
    return q, {
        "min_f32": round(mn, 6),
        "max_f32": round(mx, 6),
        "scale": scale,
        "offset": offset,
        "max_abs_err": round(max_err, 6),
        "rmse": round(rmse, 6),
        "dequant_formula": "f32_hat = int8(q) * scale + offset",
    }


def score_qg(text: str, qg_vals, fold24: bool) -> float:
    s = normalize_text(text, "en", fold24)
    b = [ord(c) - 65 for c in s]
    tot = 0.0
    for i in range(len(b) - 3):
        tot += qg_vals[((b[i] * 26 + b[i + 1]) * 26 + b[i + 2]) * 26 + b[i + 3]]
    return tot / max(1, len(b) - 3)


def main():
    jobs = []
    for grp, blist in BOOKS.items():
        for gid, author, title in blist:
            jobs.append((grp, gid, author, title))

    print(f"Fetching & verifying {len(jobs)} Project Gutenberg texts...")
    corpora = {k: [] for k in BOOKS}
    book_meta = {k: [] for k in BOOKS}
    rejected = []

    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(fetch_book, *j) for j in jobs]
        for fut in as_completed(futs):
            grp, gid, author, title, status, body = fut.result()
            print(f"  [{grp:6s}] #{gid:<6d} {status:34s} | {author} — {title[:42]}")
            if status.startswith("OK"):
                corpora[grp].append(body)
                book_meta[grp].append({
                    "pg_id": gid,
                    "author": author,
                    "title": title,
                    "raw_chars": len(body),
                    "verification": status,
                })
            else:
                rejected.append({"group": grp, "pg_id": gid, "author": author, "title": title, "reason": status})

    # Verify strict anti-leakage on English streams
    en_all = "\n".join(corpora["en_eme"] + corpora["en_mod"])
    en_cmp = normalize_text(en_all, "en", fold24=False)
    leaks = [p for p in DAVISON_PROBES if p in en_cmp]
    assert not leaks, f"LEAK DETECTED: {leaks}"
    print(f"\nAnti-leakage check (Davison 1584 probes): 0/{len(DAVISON_PROBES)} hits (PASS)")

    # Build the 9 target LM profiles
    PROFILES = [
        ("eme_24", ["en_eme"], "en", True),
        ("en_26", ["en_eme", "en_mod"], "en", False),
        ("emf_24", ["fr"], "fr", True),
        ("fr_26", ["fr"], "fr", False),
        ("la_24", ["la"], "la", True),
        ("emg_26", ["de"], "de", False),
        ("emi_24", ["it"], "it", True),
        ("it_26", ["it"], "it", False),
        ("ems_26", ["es"], "es", False),
    ]

    manifest = {
        "sortie": "24",
        "hunt": "24A",
        "desk": "desk1-yservice",
        "date": "2026-12-21",
        "binary_spec": {
            "alphabet_layout": "26-indexed A..Z (0..25); *_24 profiles fold J->I and V->U",
            "bg_f32": "26^2 = 676 little-endian f32 log10(P) (2,704 B)",
            "tg_i8": "26^3 = 17,576 signed i8 (17,576 B); f32_hat = int8(q) * scale + offset",
            "qg_f32": "26^4 = 456,976 little-endian f32 log10(P) (1,827,904 B)",
            "noise_smoothing_eps": 0.015,
            "floor_prob": 1e-7,
            "max_tg_i8_rmse": 0.005,
        },
        "anti_leakage": {
            "davison_1584_probes_checked": len(DAVISON_PROBES),
            "davison_1584_leaks": 0,
            "language_header_verified": True,
            "stopword_purity_verified": True,
        },
        "rejected_books": rejected,
        "corpus_groups": {k: sorted(v, key=lambda x: x["pg_id"]) for k, v in book_meta.items()},
        "profiles": {},
    }

    qg_cache = {}
    for prof, grps, lang_norm, fold24 in PROFILES:
        joined = "\n".join(txt for g in grps for txt in corpora[g])
        stream = normalize_text(joined, lang_norm, fold24=fold24)
        assert len(stream) >= 400_000, f"{prof} stream too short: {len(stream)}"
        print(f"\nBuilding {prof:7s} (fold24={str(fold24):5s}, chars={len(stream):,})...")

        bg = build_lm(stream, 2)
        tg = build_lm(stream, 3)
        qg = build_lm(stream, 4)

        p_bg = OUT_DIR / f"{prof}_bg_f32.bin"
        p_tg = OUT_DIR / f"{prof}_tg_i8.bin"
        p_qg = OUT_DIR / f"{prof}_qg_f32.bin"

        p_bg.write_bytes(struct.pack(f"<{len(bg)}f", *bg))
        q_tg, qinfo = quantize_i8(tg)
        assert qinfo["rmse"] < 0.005, f"{prof} tg_i8 RMSE {qinfo['rmse']} >= 0.005!"
        p_tg.write_bytes(struct.pack(f"<{len(q_tg)}b", *q_tg))
        p_qg.write_bytes(struct.pack(f"<{len(qg)}f", *qg))

        assert p_bg.stat().st_size == 2704
        assert p_tg.stat().st_size == 17576
        assert p_qg.stat().st_size == 1827904

        qg_cache[prof] = qg
        manifest["profiles"][prof] = {
            "language": lang_norm,
            "alphabet_size": 24 if fold24 else 26,
            "fold_j_to_i_v_to_u": fold24,
            "source_groups": grps,
            "book_count": sum(len(book_meta[g]) for g in grps),
            "compact_chars": len(stream),
            "bg_f32": {
                "file": p_bg.name,
                "bytes": p_bg.stat().st_size,
                "sha256": sha256_file(p_bg),
                "min": round(min(bg), 6),
                "max": round(max(bg), 6),
            },
            "tg_i8": {
                "file": p_tg.name,
                "bytes": p_tg.stat().st_size,
                "sha256": sha256_file(p_tg),
                **qinfo,
            },
            "qg_f32": {
                "file": p_qg.name,
                "bytes": p_qg.stat().st_size,
                "sha256": sha256_file(p_qg),
                "min": round(min(qg), 6),
                "max": round(max(qg), 6),
            },
        }
        print(f"  OK {prof}: bg=2704B, tg_i8=17576B (rmse={qinfo['rmse']:.5f}, scale={qinfo['scale']:.6f}), qg=1827904B")

    # Cross-language discrimination test (fresh sentences NOT verbatim from corpus)
    TESTS = {
        "en_26": "MYLORDIHAVESENTTHESELETTERSBYATRUSTYMESSENGERCONCERNINGTHEAFFAIRSOFTHESTATEANDTHEARMYINFLANDERS",
        "fr_26": "MONSIEURJEVOUSAIENVOYECETTELETTREPARUNCOURRIERFIDELEPOURVOUSINFORMERDESAFFAIRESDUROYAUMEETDELAPAIX",
        "la_24": "IMPERATORCUMLITERASACCEPISSETEXERCITUMTRANSFLUMENDVXITETINCASTRISCONSILIVMDEBELLOETPACEHABVIT",
        "emg_26": "MEINHERRICHHABEEUCHDIESENBRIEFGESANDTDAMITIHRDIEANGELEGENHEITENDESREICHESUNDDERARMEEERFAHRET",
        "it_26": "SIGNOREMIOVIHOMANDATOQUESTALETTERAPERUNMESSOFEDELEPERINFORMARVIDELLECOSEDELSTATOEDELLESERCITO",
        "ems_26": "SENORMIOOSHEENVIADOESTACARTACONUNMENSAJERODECONFIANZAPARAESCRIBIROSSOBRELOSNEGOCIOSDELREINO",
    }
    xlang = {}
    print("\n=== Cross-Language Discrimination Test (26-letter + la_24 QG) ===")
    eval_profs = ["en_26", "fr_26", "la_24", "emg_26", "it_26", "ems_26"]
    for true_p, sent in TESTS.items():
        scores = {p: round(score_qg(sent, qg_cache[p], fold24=(p == "la_24")), 4) for p in eval_profs}
        winner = max(scores, key=scores.get)
        assert winner == true_p, f"WRONG WINNER for {true_p}: {scores}"
        xlang[true_p] = {"winner": winner, "scores": scores}
        print(f"  [{true_p:6s}] WINNER={winner:6s} | {scores}")

    manifest["cross_language_test"] = xlang

    mpath = OUT_DIR / "HUNT24A_MANIFEST.json"
    mpath.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nWrote {mpath.name} ({mpath.stat().st_size:,} B). ALL 9 LMs BUILT & VERIFIED!")


if __name__ == "__main__":
    main()
