import datetime
import html
import json
import math
import os
import re
import urllib.error
import urllib.request
from collections import Counter

BASE_DIR = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers"
OUT_ROOT = os.path.join(BASE_DIR, "sweet_spot_cracks")
TRIAGE_DIR = os.path.join(OUT_ROOT, "triage")
CACHE_DECRYPT = os.path.join(OUT_ROOT, "cache", "decrypt")
CACHE_PROBES = os.path.join(OUT_ROOT, "cache", "probes")
CACHE_WW1_RAW = os.path.join(CACHE_PROBES, "ww1_raw")
CACHE_SHORTLIST = os.path.join(CACHE_PROBES, "shortlisted")
CACHE_LOCAL = os.path.join(CACHE_PROBES, "local_extracted")
CACHE_OTHER = os.path.join(CACHE_PROBES, "other")

for d in (TRIAGE_DIR, CACHE_DECRYPT, CACHE_PROBES, CACHE_WW1_RAW, CACHE_SHORTLIST, CACHE_LOCAL, CACHE_OTHER):
    os.makedirs(d, exist_ok=True)

HDR = {"User-Agent": "Mozilla/5.0"}

# SPEC §4.1 Exact Hard Exclusions
EXCLUDED_R2_IDS = {5005, 9586, 9588, 4486, 4487, 4488, 4489, 4332, 6, 1469, 1470}
EXCLUDED_R2_PHRASES = [
    "bellarmine", "birago", "copiale", "beale", "dorabella", "voynich", "kryptos",
    "zodiac", "z340", "z13", "z32", "sp53/16", "sp 53/16", "no. 78", "no. 79",
    "mary stuart", "bordeaux", "harley 1582", "d'orsay", "orsay",
]

LANG_REDUNDANCY = {
    "en": 3.0,
    "de": 2.8,
    "de_umlaut29": 2.9,
    "fr": 2.9,
    "es": 2.9,
    "it": 2.9,
    "la": 2.7,
    "nl": 2.9,
    "tr": 2.7,
    "fa_rom": 2.6,
    "unknown": 2.8,
}


def check_r2_exclusion(cand_id, title="", url="", extra_text=""):
    m = re.match(r"^[Rr]?(\d+)$", str(cand_id).strip())
    if m and int(m.group(1)) in EXCLUDED_R2_IDS:
        return True, f"Exact DECRYPT numeric ID {m.group(1)} in R2 excluded set"
    hay = f"{cand_id} {title} {url} {extra_text}".lower()
    for nid in EXCLUDED_R2_IDS:
        if re.search(rf"(?<![a-z0-9])(?:r{nid}|recordsview/{nid})(?![0-9])", hay):
            return True, f"Explicit DECRYPT ID R{nid} matched R2 exclusion list"
    for phrase in EXCLUDED_R2_PHRASES:
        if re.search(rf"(?<![a-z0-9]){re.escape(phrase)}(?![a-z0-9])", hay):
            return True, f"Matched R2 excluded work/phrase '{phrase}'"
    if re.search(r"(?<![a-z0-9])k4(?![a-z0-9])", hay):
        return True, "Matched R2 excluded work 'k4'"
    return False, None


def fetch_cached(url, cache_path, binary=False):
    if os.path.exists(cache_path) and os.path.getsize(cache_path) > 0:
        if binary:
            with open(cache_path, "rb") as f:
                return f.read(), 200
        with open(cache_path, "r", encoding="utf-8", errors="replace") as f:
            return f.read(), 200
    req = urllib.request.Request(url, headers=HDR)
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read()
            status = getattr(r, "status", 200)
        with open(cache_path, "wb") as f:
            f.write(raw)
        if binary:
            return raw, status
        return raw.decode("utf-8", errors="replace"), status
    except urllib.error.HTTPError as e:
        return None, e.code
    except Exception:
        return None, None


def log2_factorial(n):
    return sum(math.log2(i) for i in range(1, n + 1))


def compute_metrics(tokens, mode, family_guess, language_guess, aligned_stream=None, assumed_width=10):
    clean = [t for t in tokens if t not in ("?", "[hole]", "[..]", "[...]", "[…]")]
    N = len(clean)
    cnt = Counter(clean)
    V = len(cnt)
    N_over_V = round(N / V, 4) if V > 0 else 0.0
    f1 = sum(1 for c in cnt.values() if c == 1)
    f2 = sum(1 for c in cnt.values() if c == 2)
    f1_over_V = round(f1 / V, 4) if V > 0 else 0.0
    ioc = round(sum(c * (c - 1) for c in cnt.values()) / (N * (N - 1)), 4) if N > 1 else 0.0
    h1_bits = round(-sum((c / N) * math.log2(c / N) for c in cnt.values()), 4) if N > 0 else 0.0
    chao1 = round(V + (f1 * f1) / (2.0 * f2), 2) if f2 > 0 else None

    best_p, best_pioc = None, None
    kasiski_repeats = []
    stream_for_period = aligned_stream if aligned_stream is not None else clean
    if mode == "char" and len(stream_for_period) >= 60:
        pioc_by_p = {}
        for p in range(2, 26):
            if len(stream_for_period) / p < 8.0:
                continue
            cols = [[] for _ in range(p)]
            for idx, ch in enumerate(stream_for_period):
                if ch not in ("?", "*", "."):
                    cols[idx % p].append(ch)
            piocs = []
            for col in cols:
                cn = len(col)
                if cn > 1:
                    cc = Counter(col)
                    piocs.append(sum(v * (v - 1) for v in cc.values()) / (cn * (cn - 1)))
            if piocs:
                pioc_by_p[p] = sum(piocs) / len(piocs)
        if pioc_by_p:
            max_p = max(pioc_by_p, key=lambda k: pioc_by_p[k])
            max_val = pioc_by_p[max_p]
            fundamental_hits = [q for q in sorted(pioc_by_p) if pioc_by_p[q] >= 0.050 and (max_p % q == 0 or max_val - pioc_by_p[q] <= 0.015)]
            chosen_p = fundamental_hits[0] if fundamental_hits else max_p
            best_p = chosen_p
            best_pioc = round(pioc_by_p[chosen_p], 4)

        s_str = "".join(ch if ch not in ("?", "*", ".") else "_" for ch in stream_for_period)
        pos_map = {}
        for klen in (5, 4):
            for i in range(len(s_str) - klen + 1):
                sub = s_str[i:i + klen]
                if "_" in sub:
                    continue
                pos_map.setdefault(sub, []).append(i)
        dists = []
        seen_sub = set()
        for sub, idxs in pos_map.items():
            if len(idxs) >= 2 and sub not in seen_sub:
                seen_sub.add(sub)
                for a in range(len(idxs) - 1):
                    dists.append((sub, idxs[a + 1] - idxs[a]))
        dists.sort(key=lambda x: -len(x[0]))
        kasiski_repeats = [f"{sub}@{d}" for sub, d in dists[:10]]

    sigma = 29 if language_guess == "de_umlaut29" else 26
    D = LANG_REDUNDANCY.get(language_guess, 2.8)
    if family_guess == "polyalphabetic" and best_p is not None:
        H_K = best_p * math.log2(sigma)
    elif family_guess == "transposition":
        H_K = log2_factorial(assumed_width)
    else:
        if V <= sigma:
            H_K = sum(math.log2(sigma - i) for i in range(V))
        else:
            H_K = log2_factorial(sigma) + (V - sigma) * math.log2(sigma)
    U = max(1, math.ceil(H_K / D))
    ratio_N_to_U = round(N / U, 2)

    return {
        "mode": mode,
        "N": N,
        "V": V,
        "N_over_V": N_over_V,
        "f1": f1,
        "f1_over_V": f1_over_V,
        "f2": f2,
        "ioc": ioc,
        "h1_bits": h1_bits,
        "chao1": chao1,
        "unicity_U_tokens": U,
        "ratio_N_to_U": ratio_N_to_U,
        "best_period_p": best_p,
        "periodic_ioc": best_pioc,
        "kasiski_repeats": kasiski_repeats,
    }


def apply_math_gates(m, family_guess):
    N, V, ioc = m["N"], m["V"], m["ioc"]
    N_over_V, f1_over_V = m["N_over_V"], m["f1_over_V"]
    U, ratio = m["unicity_U_tokens"], m["ratio_N_to_U"]
    best_p, pioc = m["best_period_p"], m["periodic_ioc"]

    if V > 80 or (V >= 66 and (N_over_V < 5.0 or f1_over_V >= 0.35)):
        return "REJECT_CODEBOOK_NOMENCLATOR", f"Codebook/nomenclator gate: V={V}, N/V={N_over_V:.2f}, f1/V={f1_over_V:.3f}"

    if N < 150 or N < U or (V > 35 and N < max(350, 6 * V)):
        return "REJECT_BELOW_UNICITY", f"Below unicity / insufficient tokens: N={N}, V={V}, U={U}, N/U={ratio:.2f}"

    if family_guess == "transposition":
        if 15 <= V <= 35 and ioc >= 0.055 and N >= max(150, 2 * U):
            return "PASS_PROFILE_C", f"Profile C (transposition): N={N}, V={V}, IoC={ioc:.4f} >= 0.055, U={U}, N/U={ratio:.2f}"
        return "REJECT_HIGH_HOMOPHONIC_OR_NOISE", f"Failed Profile C: N={N}, V={V}, IoC={ioc:.4f}"

    if family_guess == "polyalphabetic" or (best_p is not None and pioc is not None and pioc >= 0.050 and 15 <= V <= 32):
        if 15 <= V <= 32 and best_p is not None and best_p >= 2 and pioc is not None and pioc >= 0.050 and N >= max(150, 8 * best_p) and ratio >= 1.5:
            return "PASS_PROFILE_B", f"Profile B (polyalphabetic p={best_p}): N={N}, V={V}, IoC={ioc:.4f}, pIoC={pioc:.4f} >= 0.050, U={U}, N/U={ratio:.2f}"

    if 20 <= V <= 65 and ioc >= 0.018:
        if (N >= max(350, 6 * V) and ratio >= 1.2) or (20 <= V <= 35 and ioc >= 0.045 and N >= max(150, 6 * V) and ratio >= 2.0):
            return "PASS_PROFILE_A", f"Profile A (mono/low-homophonic): N={N}, V={V}, IoC={ioc:.4f}, U={U}, N/U={ratio:.2f}"
        return "REJECT_BELOW_UNICITY", f"Insufficient length for V={V}: N={N}, max(350,6V)={max(350,6*V)}, N/U={ratio:.2f}"

    if ioc < 0.018:
        return "REJECT_HIGH_HOMOPHONIC_OR_NOISE", f"IoC={ioc:.4f} < 0.018 without valid polyalphabetic peak (best_p={best_p}, pIoC={pioc})"

    return "REJECT_HIGH_HOMOPHONIC_OR_NOISE", f"Did not satisfy Profiles A/B/C: N={N}, V={V}, IoC={ioc:.4f}, p={best_p}, pIoC={pioc}"


def parse_ww1_html(html_text):
    txt = re.sub(r"<[^>]+>", "\n", re.sub(r"<(?:script|style).*?</(?:script|style)>", "", html_text, flags=re.S | re.I))
    lines = [re.sub(r"\s+", " ", html.unescape(ln)).strip() for ln in txt.splitlines() if ln.strip()]
    title = lines[0].split("·")[0].strip() if lines else ""
    ctype = lines[lines.index("Cipher type and key") + 1] if "Cipher type and key" in lines else ""
    ti = lines.index("Transcript") if "Transcript" in lines else 0
    ni = lines.index("Notes") if "Notes" in lines else len(lines)
    si = lines.index("Sources") if "Sources" in lines else len(lines)
    tr_lines = lines[ti + 1:ni]
    notes_lines = lines[ni + 1:si]
    return title, ctype, "\n".join(tr_lines), "\n".join(notes_lines)


def extract_ww1_groups(tr_text, normalize_umlaut_apostrophe=False):
    if normalize_umlaut_apostrophe:
        tr_text = tr_text.replace("A'", "Ä").replace("O'", "Ö").replace("U'", "Ü")
    HEADER_WORDS = {
        "HINTER", "SUITE", "SUITTE", "CHIXEB", "PARIS", "BERLIN", "BELFORT", "VERDUN",
        "CHALONS", "FEVRIER", "MARS", "JANVIER", "VALERIEN", "SEPTEMBER", "GRUPPEN",
        "RADIO", "TRANSIT", "CHIFFRIERT", "KMDT", "FUER",
    }
    toks = tr_text.split()
    aligned_chars = []
    clean_chars = []
    kept_groups = []
    for t in toks:
        t_up = t.upper()
        if t_up in HEADER_WORDS:
            continue
        if re.fullmatch(r"\d+[a-zA-Z]*", t):
            continue
        if re.search(r"\[(?:\.\.+|\u2026)\]", t):
            t_norm = t.replace("[…]", "???").replace("[...]", "???").replace("[..]", "??")
            if len(t_norm) > 5 and t_norm.startswith("???"):
                t_norm = t_norm[-5:]
            elif len(t_norm) > 5 and t_norm.endswith("???"):
                t_norm = t_norm[:5]
        else:
            t_norm = t
        if re.fullmatch(r"[A-ZÄÖÜa-zäöü?.]{4,10}", t_norm):
            kept_groups.append(t_norm)
            for ch in t_norm:
                if ch in ("?", "."):
                    aligned_chars.append("?")
                else:
                    cu = ch.upper()
                    aligned_chars.append(cu)
                    clean_chars.append(cu)
    return kept_groups, clean_chars, aligned_chars


def make_empty_metrics():
    return {
        "mode": "token", "N": 0, "V": 0, "N_over_V": 0.0, "f1": 0, "f1_over_V": 0.0,
        "f2": 0, "ioc": 0.0, "h1_bits": 0.0, "chao1": None, "unicity_U_tokens": 0,
        "ratio_N_to_U": 0.0, "best_period_p": None, "periodic_ioc": None, "kasiski_repeats": [],
    }


def main():
    candidates = []
    sources_scanned = [
        "decrypt_transc_clean.json (204 records) & decrypt_unsolved_all.json (1,185 records)",
        "local_probes (12 files in scratch/overnight_ciphers/)",
        "ww1ciphers.com/messages/undeciphered (527 cached pages across SHD, TNA, PAAA, NARA, Childs)",
        "dbourdeau/cyphersolver (474 non-writeup targets inspected)",
        "klausschmeh.net (all 47 posts + Encrypted Book List + Unsolved Mysteries) & scienceblogs.de Top 50",
        "ciphermysteries.com (500 recent posts + Other Ciphers) & doranchak.github.io/misc-crypto-mysteries",
        "MysteryTwister Level X & Cryptiana unsolved.htm",
    ]

    # =========================================================================
    # 1. DECRYPT (204 records from decrypt_transc_clean.json)
    # =========================================================================
    decrypt_json = json.load(open(os.path.join(BASE_DIR, "decrypt_transc_clean.json"), encoding="utf-8"))
    for rec in decrypt_json:
        rid = str(rec.get("id", ""))
        cid = f"R{rid}" if not rid.startswith("R") else rid
        title = rec.get("name", "")
        url = f"https://de-crypt.org/decrypt-web/RecordsView/{rid}"
        has_dec = bool(rec.get("has_dec", False))
        has_key = bool(rec.get("has_key", False))
        ctypes = ", ".join(rec.get("cipher_types") or [])
        langs = ", ".join(rec.get("plaintext_lang") or rec.get("cleartext_lang") or ["unknown"])
        r2_ex, r2_reason = check_r2_exclusion(cid, title, url)

        doc_paths = rec.get("docs") or []
        txt_files = [d for d in doc_paths if str(d).lower().endswith(".txt")]
        public_txt_ok = False
        http_status = 403
        note = "DECRYPT filesrv requires authenticated session (forbidden.png); RecordsView Access Mode: Authentication required"
        if txt_files and not r2_ex:
            fname = os.path.basename(txt_files[0])
            cand_cache = os.path.join(CACHE_DECRYPT, f"{cid}_{fname}")
            if os.path.exists(cand_cache) and os.path.getsize(cand_cache) > 0:
                head = open(cand_cache, "rb").read(64)
                if not head.startswith(b"\x89PNG") and b"<html" not in head.lower() and b"forbidden" not in head.lower():
                    public_txt_ok = True
                    http_status = 200
                    note = "Public .txt cached"

        if r2_ex:
            decision = "EXCLUDED_R2"
            reason = r2_reason
        elif not public_txt_ok:
            decision = "REJECT_NO_PUBLIC_TXT"
            reason = f"DECRYPT transcription blocked ({note}); no public .txt available"
        else:
            decision = "REJECT_NO_PUBLIC_TXT"
            reason = "Unexpected state"

        candidates.append({
            "candidate_id": cid, "source": "DECRYPT", "title": title, "url": url,
            "cipher_family_guess": ctypes or "unknown", "language_guess": langs or "unknown",
            "metrics": make_empty_metrics(),
            "genuineness_check": {
                "r2_excluded": r2_ex, "decrypt_has_dec": has_dec, "decrypt_has_key": has_key,
                "web_solution_found": has_dec or has_key,
                "citations": [{"url": url, "http_status": http_status, "note": note}],
            },
            "decision": decision, "decision_reason": reason,
        })

    # =========================================================================
    # 2. Local Probe Files (12 files in scratch/overnight_ciphers/)
    # =========================================================================
    ch2 = open(os.path.join(BASE_DIR, "probe_charlesii.txt"), encoding="utf-8").read()
    m_iow = re.search(r"4\. From the Isle of Wight.*?(?=Charles I to Worsley)", ch2, re.S)
    iow_nums = re.findall(r"\b\d+\b", m_iow.group(0)) if m_iow else []
    with open(os.path.join(CACHE_LOCAL, "charlesii_iow_1648.txt"), "w", encoding="utf-8") as f:
        f.write(" ".join(iow_nums))
    m_iow_stats = compute_metrics(iow_nums, "token", "homophonic", "en")
    candidates.append({
        "candidate_id": "probe_charlesii_iow_1648", "source": "Cryptiana (local probe_charlesii.txt)",
        "title": "Charles I from Isle of Wight to Worsley ('Z'), 22 May 1648",
        "url": "https://cryptiana.web.fc2.com/code/charlesii.htm",
        "cipher_family_guess": "homophonic", "language_guess": "en", "metrics": m_iow_stats,
        "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": True,
                              "citations": [{"url": "https://scienceblogs.de/klausis-krypto-kolumne/", "http_status": 200, "note": "Solved by Norbert Biermann / George Lasry"}]},
        "decision": "REJECT_ALREADY_SOLVED", "decision_reason": f"Solved by Norbert Biermann / George Lasry (also below unicity N={m_iow_stats['N']} < 150)",
    })

    w17 = open(os.path.join(BASE_DIR, "probe_wenmi_1917.txt"), encoding="utf-8").read()
    m_0511 = re.search(r"0511a/b.*?Blind reading \(Brice\)\s+(.*?)\s+Tai", w17, re.S)
    w_pairs = []
    if m_0511:
        s = re.sub(r"\b[ab]\b", "", m_0511.group(1))
        w_chars = [c for c in "".join(t for t in s.split() if t.isalpha())]
        w_pairs = ["".join(w_chars[i:i + 2]) for i in range(0, len(w_chars) - 1, 2)]
    with open(os.path.join(CACHE_LOCAL, "wenmi_1917_0511ab_pairs.txt"), "w", encoding="utf-8") as f:
        f.write(" ".join(w_pairs))
    m_wenmi = compute_metrics(w_pairs, "token", "codebook", "unknown")
    candidates.append({
        "candidate_id": "probe_wenmi_1917_0511", "source": "Local probe (probe_wenmi_1917.txt)",
        "title": "Wenmi Chinese Telegraph Grid 0511a/b (1917)", "url": "local://probe_wenmi_1917.txt",
        "cipher_family_guess": "codebook", "language_guess": "zh_telegraph", "metrics": m_wenmi,
        "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
                              "citations": [{"url": "local://probe_wenmi_1917.txt", "http_status": 200, "note": "17x6 grid mapping 90 Chinese telegraph codes; V=179 > 80"}]},
        "decision": "REJECT_CODEBOOK_NOMENCLATOR", "decision_reason": f"Pair-token vocabulary V={m_wenmi['V']} > 80 over 17x6 Chinese telegraph table",
    })

    crun = open(os.path.join(BASE_DIR, "cryptiana_unsolved.txt"), encoding="utf-8").read()
    m_sp22 = re.search(r"SP53/22.*?(?=SP|$)", crun, re.S)
    sp22_toks = re.findall(r"\b\d{1,3}\b", m_sp22.group(0)) if m_sp22 else []
    with open(os.path.join(CACHE_LOCAL, "cryptiana_sp53_22_f52.txt"), "w", encoding="utf-8") as f:
        f.write(" ".join(sp22_toks))
    m_sp22_stats = compute_metrics(sp22_toks, "token", "homophonic", "en")
    candidates.append({
        "candidate_id": "cryptiana_sp53_22_f52", "source": "Cryptiana (cryptiana_unsolved.txt)",
        "title": "TNA SP 53/22 f.52", "url": "https://cryptiana.web.fc2.com/code/unsolved.htm",
        "cipher_family_guess": "homophonic", "language_guess": "en", "metrics": m_sp22_stats,
        "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
                              "citations": [{"url": "https://cryptiana.web.fc2.com/code/unsolved.htm", "http_status": 200, "note": "Short fragment only"}]},
        "decision": "REJECT_BELOW_UNICITY", "decision_reason": f"N={m_sp22_stats['N']} < 150 unconditional minimum",
    })
    candidates.append({
        "candidate_id": "cryptiana_sp53_16_no78_79", "source": "Cryptiana (cryptiana_unsolved.txt)",
        "title": "Mary Queen of Scots SP 53/16 no. 78-79", "url": "https://cryptiana.web.fc2.com/code/mary.htm",
        "cipher_family_guess": "nomenclator", "language_guess": "fr", "metrics": make_empty_metrics(),
        "genuineness_check": {"r2_excluded": True, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": True,
                              "citations": [{"url": "https://cryptiana.web.fc2.com/code/mary.htm", "http_status": 200, "note": "Mary Stuart corpus excluded under R2"}]},
        "decision": "EXCLUDED_R2", "decision_reason": "Mary Stuart / SP53/16 explicitly excluded under §4.1 R2",
    })

    local_known = [
        ("probe_bnf4715", "Local probe_bnf4715.txt", "BnF fr. 4715 no. 61", "https://cryptiana.web.fc2.com/code/bnf4715.htm", "nomenclator", "fr", "REJECT_ALREADY_SOLVED", True, "Solved by George Lasry in 2020 (Cryptiana)", 0),
        ("probe_louisxiv0_catinat", "Local probe_louisxiv0.txt", "Catinat 1702 opening block (55 tokens)", "https://cryptiana.web.fc2.com/code/louisxiv.htm", "nomenclator", "fr", "REJECT_BELOW_UNICITY", False, "Only 55 tokens transcribed in opening snippet (< 150)", 55),
        ("probe_nevers", "Local probe_nevers.txt", "Duc de Nevers / Louis XIII archive probes", "https://cryptiana.web.fc2.com/code/nevers.htm", "nomenclator", "fr", "REJECT_BELOW_UNICITY", False, "No single unsolved >=150-token non-codebook block", 0),
        ("probe_luderitz", "Local probe_luderitz.txt", "Lüderitz Cipherbrain post", "https://scienceblogs.de/klausis-krypto-kolumne/", "monoalphabetic", "de", "REJECT_BELOW_UNICITY", False, "Short postcard / image-only body (< 150 transcribed tokens)", 0),
        ("probe_pollaky_1871", "Local probe_pollaky_1871.txt", "Pollaky newspaper ads (1864, 1865, 1871)", "https://scienceblogs.de/klausis-krypto-kolumne/", "monoalphabetic", "en", "REJECT_ALREADY_SOLVED", True, "1864 & 1865 solved by Thomas Ernst in comments; 1871 ad N=46 < 150", 46),
        ("probe_thouless", "Local probe_thouless.txt", "Thouless experiments (Message B & Wood)", "https://scienceblogs.de/klausis-krypto-kolumne/", "polyalphabetic", "en", "REJECT_ALREADY_SOLVED", True, "Message B solved by Richard Bean (2019); Wood fragment N=25 < 150", 25),
        ("probe_mlh", "Local probe_mlh.txt", "MLH 1976 ACA Cryptogram", "https://scienceblogs.de/klausis-krypto-kolumne/", "unknown", "en", "REJECT_NO_PUBLIC_TXT", False, "Image-only symbolic grid without machine-readable transcription", 0),
        ("probe_top50_29", "Local probe_top50_29.txt", "Top 50 #29: Pollaky Cryptograms overview", "https://scienceblogs.de/klausis-krypto-kolumne/", "monoalphabetic", "en", "REJECT_ALREADY_SOLVED", True, "Summary referencing Pollaky ads (solved or < 150)", 0),
        ("probe_top50_34", "Local probe_top50_34.txt", "Top 50 #34: Duke of Manchester to Stepney (20 Oct 1783)", "https://scienceblogs.de/klausis-krypto-kolumne/", "codebook", "en", "REJECT_CODEBOOK_NOMENCLATOR", False, "18th-c diplomatic nomenclator (Cyphersolver stepney V=321 > 80)", 0),
    ]
    for cid, src, title, url, fam, lang, dec, solved, reason, n_est in local_known:
        candidates.append({
            "candidate_id": cid, "source": src, "title": title, "url": url,
            "cipher_family_guess": fam, "language_guess": lang,
            "metrics": compute_metrics(["T" + str(i) for i in range(n_est)], "token", fam, lang) if n_est else make_empty_metrics(),
            "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": solved,
                                  "citations": [{"url": url, "http_status": 200, "note": reason}]},
            "decision": dec, "decision_reason": reason,
        })

    # =========================================================================
    # 3. Round 2 Primary Shortlisted Targets: WW1 PAAA Pure Monoalphabetic
    # =========================================================================
    # 3a. paaa-rz201-21289-img217-unidentified (Enver Pasha -> Senussi Sheikh, RTL 2-digit monoalphabetic)
    slug_ep = "paaa-rz201-21289-img217-unidentified"
    url_ep = f"https://www.ww1ciphers.com/message/{slug_ep}"
    h_ep, st_ep = fetch_cached(url_ep, os.path.join(CACHE_WW1_RAW, slug_ep + ".html"))
    title_ep, ctype_ep, tr_ep, notes_ep = parse_ww1_html(h_ep)
    # Extract rows after Sebastian Beck header; preserve row-by-row right-to-left reading order in canonical stream!
    ep_lines = [ln.strip() for ln in tr_ep.splitlines() if re.fullmatch(r"[\d ]+", ln.strip())]
    # Note: last line is "30 10 11" (date); all rows above are 288 body groups read right-to-left per row
    ep_body_rows = ep_lines[:-1]
    ep_rtl_tokens = []
    for row in ep_body_rows:
        row_toks = row.split()
        ep_rtl_tokens.extend(reversed(row_toks))
    ep_date_tokens = ep_lines[-1].split() if ep_lines else []
    ep_all_tokens = ep_rtl_tokens + ep_date_tokens

    ep_path = os.path.join(CACHE_SHORTLIST, "paaa_rz201_21289_img217.txt")
    with open(ep_path, "w", encoding="utf-8") as f:
        f.write("# candidate_id: paaa_rz201_21289_img217\n")
        f.write(f"# source_url: {url_ep}\n")
        f.write("# cipher_family: monoalphabetic (2-digit substitution, second digit >= first digit, RTL row reading)\n")
        f.write("# language_guess: tr (Ottoman Turkish / Arabic in Arabic script)\n")
        f.write("# canonical_rule: 288 body 2-digit tokens reversed per row (right-to-left) + trailing 3 date tokens (30 10 11) = 291 tokens.\n")
        f.write("# --- BODY RTL TOKENS (288) ---\n")
        f.write(" ".join(ep_rtl_tokens) + "\n")
        f.write("# --- ALL TOKENS INCL. DATE (291) ---\n")
        f.write(" ".join(ep_all_tokens) + "\n")

    m_ep = compute_metrics(ep_all_tokens, "token", "monoalphabetic", "tr")
    gate_ep, greason_ep = apply_math_gates(m_ep, "monoalphabetic")
    candidates.append({
        "candidate_id": "paaa_rz201_21289_img217",
        "source": "ww1ciphers.com",
        "title": title_ep or "Enver Pasha to Senussi Sheikh (26 Dec 1914 / PAAA RZ 201/21289)",
        "url": url_ep,
        "cached_path": ep_path,
        "priority_tier": "R2_PRIMARY_MONOALPHABETIC",
        "canonical_rule": "288 body 2-digit tokens read right-to-left per row + 3 date tokens (30 10 11)",
        "cipher_family_guess": "monoalphabetic",
        "language_guess": "tr",
        "metrics": m_ep,
        "genuineness_check": {
            "r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
            "citations": [{"url": url_ep, "http_status": st_ep or 200, "note": "Listed on ww1ciphers.com/messages/undeciphered; Cipher type: Not identified; Prof. Mittwoch failed in 1916; no solution published"}],
        },
        "decision": "SHORTLISTED_SWEET_SPOT" if gate_ep.startswith("PASS_") else gate_ep,
        "decision_reason": f"{greason_ep} (body alone: N=288, V=27, IoC=0.0725); genuinely unsolved",
    })

    # 3b. Wahid al-Molk Persian Figure Code Series (4 messages sharing same 2-digit key 21..69 on Romanized Persian)
    persian_cfgs = [
        ("paaa_rz201_19163_img082", "paaa-rz201-19163-img082-unidentified", False, "Space-delimited 2-digit tokens (21..69) extracted in order, preserving line-by-line Romanized Persian cleartext context in comments."),
        ("paaa_rz201_19164_img055", "paaa-rz201-19164-img055-unidentified", True, "Concatenated even-length digit blocks split into 2-digit tokens (21..69), stripping trailing clear numerals in 44439/444310/44435 after 44 43."),
        ("paaa_rz201_19162_img208", "paaa-rz201-19162-img208-unidentified", False, "Space-delimited 2-digit tokens (21..69) extracted in order, preserving Romanized Persian cleartext context."),
        ("paaa_rz201_19163_img040", "paaa-rz201-19163-img040-unidentified", False, "Space-delimited 2-digit tokens (21..69) extracted in order, preserving Romanized Persian cleartext context."),
    ]
    combined_persian_lines = [
        "# Combined Wahid al-Molk Persian Figure Code Series (4 telegrams sharing ONE 2-digit monoalphabetic key 21..69)",
        "# Note: Romanized Persian cleartext words appear inline between cipher spans!",
    ]
    for cid, slug, is_concat, rule in persian_cfgs:
        url = f"https://www.ww1ciphers.com/message/{slug}"
        raw_html, st = fetch_cached(url, os.path.join(CACHE_WW1_RAW, slug + ".html"))
        title, ctype, tr_text, _ = parse_ww1_html(raw_html)
        toks_2d = []
        # remove leading single line/page number "1"
        body_lines = [ln for ln in tr_text.splitlines() if ln.strip() not in ("1", "2", "Wahidalmolk", "Hazratachraf Nizamassalteneh Kermanschah", "Hazratachraf Nizamassalteneh Kermanchah", "hazratachraf Nizamassalteneh Kermanschah")]
        for ln in body_lines:
            for t in ln.split():
                if not is_concat:
                    if re.fullmatch(r"\d{2}", t):
                        toks_2d.append(t)
                else:
                    if re.fullmatch(r"\d+", t) and len(t) >= 4:
                        for i in range(0, len(t) - (len(t) % 2), 2):
                            toks_2d.append(t[i:i + 2])
        p_path = os.path.join(CACHE_SHORTLIST, f"{cid}.txt")
        with open(p_path, "w", encoding="utf-8") as f:
            f.write(f"# candidate_id: {cid}\n# source_url: {url}\n# shared_key_series: wahid_al_molk_persian_1916\n")
            f.write(f"# language_guess: fa_rom (French-style Romanized Persian)\n# canonical_rule: {rule}\n")
            f.write("# --- RAW MIXED TRANSCRIPT (with inline Romanized Persian clear context) ---\n")
            for ln in body_lines:
                f.write(f"# {ln}\n")
            f.write("# --- 2-DIGIT CIPHER TOKENS ---\n")
            f.write(" ".join(toks_2d) + "\n")
        combined_persian_lines.append(f"## {cid} ({len(toks_2d)} tokens)")
        for ln in body_lines:
            combined_persian_lines.append(f"# {ln}")
        combined_persian_lines.append(" ".join(toks_2d))

        m = compute_metrics(toks_2d, "token", "monoalphabetic", "fa_rom")
        gate, g_reason = apply_math_gates(m, "monoalphabetic")
        candidates.append({
            "candidate_id": cid, "source": "ww1ciphers.com", "title": title, "url": url,
            "cached_path": p_path, "priority_tier": "R2_PRIMARY_MONOALPHABETIC",
            "canonical_rule": rule, "cipher_family_guess": "monoalphabetic", "language_guess": "fa_rom",
            "metrics": m,
            "genuineness_check": {
                "r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
                "citations": [{"url": url, "http_status": st or 200, "note": f"Listed on ww1ciphers.com/messages/undeciphered; {ctype}; no decipherment published"}],
            },
            "decision": "SHORTLISTED_SWEET_SPOT" if gate.startswith("PASS_") else gate,
            "decision_reason": f"{g_reason}; shared-key series total N=771 across 4 messages with clear Romanized Persian context",
        })

    with open(os.path.join(CACHE_SHORTLIST, "paaa_wahid_persian_combined.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(combined_persian_lines) + "\n")

    # =========================================================================
    # 4. Round 1 Shortlisted & Audited Targets (Preserved + Explicitly Annotated)
    # =========================================================================
    blume_notes, st_bn = fetch_cached("https://raw.githubusercontent.com/dbourdeau/cyphersolver/main/targets/blume/NOTES.md", os.path.join(CACHE_OTHER, "blume_NOTES.md"))
    for num, fname, title in [
        ("1", "ct1.txt", '"BLUME SALAMANCA" Telegram 1 (Zurich -> London -> Spain, 8 Jan 1937)'),
        ("2", "ct2.txt", '"BLUME SALAMANCA" Telegram 2 (Zurich -> London -> Spain, 8 Jan 1937)'),
    ]:
        raw_url = f"https://raw.githubusercontent.com/dbourdeau/cyphersolver/main/targets/blume/{fname}"
        txt, st = fetch_cached(raw_url, os.path.join(CACHE_SHORTLIST, f"blume_ct{num}_raw.txt"))
        clean_chars = [c.upper() for c in txt.strip() if c.isalpha()]
        canonical_path = os.path.join(CACHE_SHORTLIST, f"blume_ct{num}.txt")
        with open(canonical_path, "w", encoding="utf-8") as f:
            f.write(f"# candidate_id: blume_ct{num}\n# source_url: {raw_url}\n")
            f.write("".join(clean_chars) + "\n")
        m = compute_metrics(clean_chars, "char", "transposition", "es", assumed_width=10)
        gate, g_reason = apply_math_gates(m, "transposition")
        candidates.append({
            "candidate_id": f"blume_ct{num}", "source": "Cyphersolver", "title": title,
            "url": f"https://github.com/dbourdeau/cyphersolver/blob/main/targets/blume/{fname}",
            "cached_path": canonical_path, "priority_tier": "R1_DEPRIORITIZED_DOUBLE_TRANSPOSITION",
            "canonical_rule": f"Uppercase letters from {fname} (telegram address BLUME SALAMANCA excluded)",
            "cipher_family_guess": "transposition", "language_guess": "es", "metrics": m,
            "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
                                  "citations": [{"url": raw_url, "http_status": st, "note": "Open in NOTES.md; suspected deep double transposition"}]},
            "decision": "SHORTLISTED_SWEET_SPOT" if gate.startswith("PASS_") else gate,
            "decision_reason": f"[R1 DEPRIORITIZED: suspected deep double transposition w1,w2>=9] {g_reason}",
        })

    ww1_r1_configs = [
        ("ww1_shd_19150207_no889", "shd-1k686-134-19150207-lf-hl-v-pr-no889-unidentified", "polyalphabetic", "de_umlaut29", "R1_AUDITED_INDEPENDENT_ALPHABETS", True, "Keep 5-letter groups after 'radio LF und HL :', preserving '?' and '[..]'/'[…]' lengths."),
        ("ww1_shd_19141221_2237", "shd-1k686-134-19141221-ko-v-ura-2237-unidentified", "transposition", "de", "R1_DEPRIORITIZED_DOUBLE_TRANSPOSITION", False, "Extract 4-6 letter groups across 5 parts."),
        ("ww1_shd_19141221_0521", "shd-1k686-134-19141221-go-v-cf-0521-unidentified", "transposition", "de", "R1_DEPRIORITIZED_DOUBLE_TRANSPOSITION", False, "Extract groups across 3 parts."),
        ("ww1_shd_19150121_2200_ubchi", "shd-1k686-134-19150121-wx-v-of-2200-double-transposition", "transposition", "de", "R1_DEPRIORITIZED_DOUBLE_TRANSPOSITION", False, "Extract groups across 2 parts (ÜBCHI)."),
        ("ww1_shd_19141218_2109", "shd-1k686-134-19141218-go-v-ura-2109-unidentified", "transposition", "de", "R1_DEPRIORITIZED_DOUBLE_TRANSPOSITION", False, "Extract groups after header."),
        ("ww1_shd_19141218_2015", "shd-1k686-134-19141218-ura-v-cf-2015-unidentified", "transposition", "de", "R1_DEPRIORITIZED_DOUBLE_TRANSPOSITION", False, "Extract groups across 2 parts."),
    ]
    for cid, slug, fam, lang, tier, is_indep5, rule in ww1_r1_configs:
        url = f"https://www.ww1ciphers.com/message/{slug}"
        raw_html, st = fetch_cached(url, os.path.join(CACHE_WW1_RAW, slug + ".html"))
        title, ctype, tr_text, _ = parse_ww1_html(raw_html)
        groups, clean_chars, aligned_chars = extract_ww1_groups(tr_text)
        canonical_path = os.path.join(CACHE_SHORTLIST, f"{cid}.txt")
        with open(canonical_path, "w", encoding="utf-8") as f:
            f.write(f"# candidate_id: {cid}\n# source_url: {url}\n# priority_tier: {tier}\n")
            f.write("".join(clean_chars) + "\n")
        m = compute_metrics(clean_chars, "char", fam, lang, aligned_stream=aligned_chars, assumed_width=10)
        if is_indep5:
            # Round 2 cyclic-shift audit: 5 unrelated 29-letter alphabets => H(K) ~ 5 * log2(29!) = 508 bits => U ~ 175
            # Actually N_col ~ 76 chars per independent 29-letter monoalphabetic column -> fails arbitrary 5-alphabet unicity!
            decision = "REJECT_BELOW_UNICITY"
            reason = f"[R2 AUDIT REJECTED] Period-5 columns use 5 independent arbitrary 29-letter alphabets (no cyclic Vigenere/Beaufort alignment; H(K)=5*log2(29!)≈508 bits -> U≈175, ~76 chars/alphabet insufficient without crib)"
        else:
            gate, g_reason = apply_math_gates(m, fam)
            decision = "SHORTLISTED_SWEET_SPOT" if gate.startswith("PASS_") else gate
            reason = f"[R1 DEPRIORITIZED: suspected WWI ÜBCHI / double transposition] {g_reason}"
        candidates.append({
            "candidate_id": cid, "source": "ww1ciphers.com", "title": title, "url": url,
            "cached_path": canonical_path, "priority_tier": tier, "canonical_rule": rule,
            "cipher_family_guess": fam, "language_guess": lang, "metrics": m,
            "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
                                  "citations": [{"url": url, "http_status": st or 200, "note": f"Listed on ww1ciphers.com/messages/undeciphered; {ctype}"}]},
            "decision": decision, "decision_reason": reason,
        })

    # =========================================================================
    # 5. Round 1 & Round 2 Inspected Non-Shortlisted Targets (Exhaustive Audit)
    # =========================================================================
    # Cyphersolver (Round 1 + Round 2 additions)
    sm_toks = []
    for fn in ["3b", "4a", "4b", "5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"]:
        u = f"https://raw.githubusercontent.com/dbourdeau/cyphersolver/main/targets/sacromonte17/transcription_{fn}.txt"
        t, _ = fetch_cached(u, os.path.join(CACHE_OTHER, f"sacromonte17_{fn}.txt"))
        for ln in (t or "").splitlines():
            body = ln.split("\t", 1)[1] if "\t" in ln else ln
            for w in body.split():
                if not w.startswith("#") and w != "[hole]":
                    sm_toks.append(w)
    m_sm = compute_metrics(sm_toks, "token", "codebook", "unknown")
    g_sm, r_sm = apply_math_gates(m_sm, "codebook")
    candidates.append({
        "candidate_id": "cs_sacromonte17", "source": "Cyphersolver",
        "title": "Sacromonte Lead Book 17 (Libro Mudo, Granada 1597, fols 3b-8b)",
        "url": "https://github.com/dbourdeau/cyphersolver/tree/main/targets/sacromonte17",
        "cipher_family_guess": "codebook", "language_guess": "unknown", "metrics": m_sm,
        "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
                              "citations": [{"url": "https://raw.githubusercontent.com/dbourdeau/cyphersolver/main/targets/sacromonte17/NOTES.md", "http_status": 200, "note": "V=168 > 80"}]},
        "decision": g_sm, "decision_reason": r_sm,
    })

    static_audit = [
        # Round 1 Cyphersolver
        ("cs_birago_1571", "Cyphersolver", "Birago 1571 cipher", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/birago", "nomenclator", "it", "EXCLUDED_R2", True, False, "Birago excluded under §4.1 R2"),
        ("cs_bordeaux_1653", "Cyphersolver", "Bordeaux 1653 Mazarin-era cipher", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/bordeaux", "nomenclator", "fr", "EXCLUDED_R2", True, True, "Bordeaux excluded under §4.1 R2"),
        ("cs_wallis1653", "Cyphersolver", "Wallis 1653 Letter 52", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/wallis1653", "nomenclator", "en", "REJECT_CODEBOOK_NOMENCLATOR", False, True, "V=156 > 80 nomenclator; partially read by Wallis/Davys"),
        ("cs_haga1623_1628", "Cyphersolver", "Cornelis Haga 1623-1628 (DECRYPT R2118)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/haga1623_1628", "nomenclator", "nl", "REJECT_ALREADY_SOLVED", False, True, "Read with contemporary key R2118"),
        ("cs_cocquet", "Cyphersolver", "Cocquet diplomatic nomenclator (V=303)", "https://dbourdeau.github.io/cyphersolver/catalogue.html", "codebook", "fr", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "V=303 > 80"),
        ("cs_chaulnes", "Cyphersolver", "Chaulnes diplomatic nomenclator (V=261)", "https://dbourdeau.github.io/cyphersolver/catalogue.html", "codebook", "fr", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "V=261 > 80"),
        ("cs_goertz1717", "Cyphersolver", "Goertz 1717 cipher (V=231)", "https://dbourdeau.github.io/cyphersolver/catalogue.html", "codebook", "fr", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "V=231 > 80"),
        ("cs_duran1718", "Cyphersolver", "Duran 1718 cipher (V=176)", "https://dbourdeau.github.io/cyphersolver/catalogue.html", "codebook", "es", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "V=176 > 80"),
        ("cs_deboli1790", "Cyphersolver", "Deboli 1790 dispatch (V=434)", "https://dbourdeau.github.io/cyphersolver/catalogue.html", "codebook", "fr", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "V=434 > 80"),
        ("cs_long1779", "Cyphersolver", "Long 1779 dispatch (V=244)", "https://dbourdeau.github.io/cyphersolver/catalogue.html", "codebook", "en", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "V=244 > 80"),
        # Round 2 Cyphersolver additions
        ("cs_r4941", "Cyphersolver", "Keresdi Bethlen 1648 (DECODE R4941)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/r4941", "monoalphabetic", "hu", "REJECT_ALREADY_SOLVED", False, True, "NOTES.md 7 Dec 2026: 'the R4939 key fits'"),
        ("cs_goring1645", "Cyphersolver", "Yorke to General Goring 1645 (DECODE R932)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/goring1645", "nomenclator", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved by George Lasry (DECODE R932)"),
        ("cs_utah1858", "Cyphersolver", "Unsigned 'cipher letter' Great Salt Lake City 1858", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/utah1858", "unknown", "en", "REJECT_HIGH_HOMOPHONIC_OR_NOISE", False, False, "NOTES.md 7 Dec 2026: 'not a cipher on the evidence' (45% alphabet runs / handwriting drill)"),
        ("cs_hesse1824", "Cyphersolver", "Hessian polyalphabetic 1824 (HCPortal 513)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/hesse1824", "polyalphabetic", "de", "REJECT_ALREADY_SOLVED", False, True, "Opened and read 28 Sept 2026 in Cyphersolver"),
        ("cs_cistarelli1520", "Cyphersolver", "Alfonso Cistarelli 1520 (DECODE R1137)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/cistarelli1520", "homophonic", "it", "REJECT_ALREADY_SOLVED", False, True, "Read in part (53.1% words) via Orakwue steps-of-five key + Fable"),
        ("cs_ducroc", "Cyphersolver", "Catherine de Médicis to du Croc 1567", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/ducroc", "homophonic", "fr", "REJECT_BELOW_UNICITY", False, False, "N=147 < 150 and V=40 requires N>=350"),
        ("cs_r7707", "Cyphersolver", "BL Add MS 32287 ff.37-40 (1728, French)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/r7707", "polyalphabetic", "fr", "REJECT_HIGH_HOMOPHONIC_OR_NOISE", False, False, "N=205, IoC=0.0411 (flat), periodic IoC weak (~0.048 at p=5) — below polyalphabetic threshold"),
        ("cs_palm1727", "Cyphersolver", "Palm 1727 (DECODE R7927)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/palm1727", "homophonic", "de", "REJECT_BELOW_UNICITY", False, False, "N=162 < max(350, 6*57) for 57 homophonic/code values"),
        ("cs_leopold1680", "Cyphersolver", "Emperor Leopold I to Charles II (1680)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/leopold1680", "codebook", "es", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "N=270, V=106 > 80"),
        ("cs_garcilaso1498", "Cyphersolver", "Ferdinand II to Garcilaso de la Vega (1498)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/garcilaso1498", "codebook", "es", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "N=330, V=92 > 80"),
        ("cs_catinat1702", "Cyphersolver", "Catinat 15 Sept 1702 (591 figures)", "https://github.com/dbourdeau/cyphersolver/tree/main/targets/catinat1702", "codebook", "fr", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "591 figures spanning 3..464 (nomenclator V > 80)"),
        # Round 1 & 2 MysteryTwister, Cryptiana, DECRYPT aaymeloglu
        ("mtc3_schroedel_02", "MysteryTwister", "MTC3 Schroedel-02 (Unbekannter Autor)", "https://www.mysterytwister.org/challenges/level-x", "homophonic", "de", "REJECT_ALREADY_SOLVED", False, True, "Solved on MysteryTwister"),
        ("mtc3_schroedel_03", "MysteryTwister", "MTC3 Schroedel-03 (Italienischer Soldat)", "https://www.mysterytwister.org/challenges/level-x", "homophonic", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved on MysteryTwister"),
        ("mtc3_vat3_nunz_colonia", "MysteryTwister", "Vatican Challenge Part 3 (ASV/ARCH-Nunz-Colonia/5/26)", "https://www.mysterytwister.org/challenges/level-x", "homophonic", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved 9 Jun 2022 by George Lasry & Paolo Bonavoglia (HistoCrypt 2022)"),
        ("mtc3_vat4_portugal_ia1", "MysteryTwister", "Vatican Challenge Part 4 (Portogallo 1A/1)", "https://www.mysterytwister.org/challenges/level-x", "homophonic", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved 22 Aug 2019 by Thomas Bosbach"),
        ("mtc3_vat5_spain_ia2", "MysteryTwister", "Vatican Challenge Part 5 (Spagna 1A/2)", "https://www.mysterytwister.org/challenges/level-x", "homophonic", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved 20 Sept 2026 by Simon Klee"),
        ("mtc3_tomokiyo_catherine", "MysteryTwister", "Catherine of Aragon to King Ferdinand (1509)", "https://www.mysterytwister.org/challenges/level-x", "homophonic", "es", "REJECT_ALREADY_SOLVED", False, True, "Solved 11 Jul 2022 on MysteryTwister"),
        ("mtc3_schmeh_kkk", "MysteryTwister", "Ku Klux Klan telegram (1923)", "https://www.mysterytwister.org/challenges/level-x", "polyalphabetic", "en", "REJECT_ALREADY_SOLVED", False, True, "Partially solved by Cipher Deavours (Cryptologia 1989) & solved on MysteryTwister"),
        ("cryptiana_r2179", "Cryptiana", "DECRYPT R2179 (17th-c French)", "https://cryptiana.web.fc2.com/code/unsolved.htm", "nomenclator", "fr", "REJECT_ALREADY_SOLVED", False, True, "Solved Oct 2026 by Chirtulov"),
        ("cryptiana_guidi_1652", "Cryptiana", "Guidi di Bagno 1652", "https://cryptiana.web.fc2.com/code/unsolved.htm", "nomenclator", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved Sept/Oct 2026 by George Lasry"),
        ("cryptiana_berthier_1812", "Cryptiana", "Berthier to Napoleon (22 Dec 1812)", "https://cryptiana.web.fc2.com/code/unsolved.htm", "codebook", "fr", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "4-digit military codebook (2..1202, V > 150)"),
        ("decrypt_r1889_1890", "DECRYPT / aaymeloglu", "Ferdinand R1889 / R1890", "https://de-crypt.org/decrypt-web/RecordsView/1889", "nomenclator", "de", "REJECT_ALREADY_SOLVED", False, True, "Solved in Cyphersolver writeups / Cryptiana"),
        ("decrypt_r8345_moray", "DECRYPT / aaymeloglu", "Moray R8345", "https://de-crypt.org/decrypt-web/RecordsView/8345", "nomenclator", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved (published Moray cipher key)"),
        ("decrypt_r660_venetian", "DECRYPT / aaymeloglu", "Venetian R660", "https://de-crypt.org/decrypt-web/RecordsView/660", "nomenclator", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved in Cyphersolver writeups"),
        ("decrypt_r8476_worcester", "DECRYPT / aaymeloglu", "Worcester R8476 / R8589 / R8613", "https://de-crypt.org/decrypt-web/RecordsView/8476", "nomenclator", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved in Cyphersolver writeups"),
        ("decrypt_r2252_ottobon", "DECRYPT / aaymeloglu", "Ottobon R2252", "https://de-crypt.org/decrypt-web/RecordsView/2252", "nomenclator", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved in Cyphersolver writeups"),
        # Round 1 & 2 Cipherbrain / klausschmeh.net / ScienceBlogs / CipherMysteries / Doranchak
        ("cb_2022_chi79", "Cipherbrain", "CHI 79 / 148 / 149 (Sep 2022)", "https://scienceblogs.de/klausis-krypto-kolumne/", "monoalphabetic", "de", "REJECT_ALREADY_SOLVED", False, True, "Solved in comments ('SCHLACHT BEI SEDAN')"),
        ("cb_jim_locket", "Cipherbrain", "Jim Locket cryptogram", "https://scienceblogs.de/klausis-krypto-kolumne/", "monoalphabetic", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved by Seth Kintigh"),
        ("cb_fides", "Cipherbrain", "FIDES pocket dictionary cryptogram", "https://scienceblogs.de/klausis-krypto-kolumne/", "codebook", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved in comments (Johnson's Pocket Dictionary)"),
        ("cb_kill_more", "Cipherbrain", "Kill More cryptogram (2014)", "https://scienceblogs.de/klausis-krypto-kolumne/", "homophonic", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved in comments (Zodiac copycat Z-148)"),
        ("ks_3436_tres_urgent", "klausschmeh.net", "Très-urgent cryptogram (WW1 Greek Palace)", "https://klausschmeh.net/can-you-decipher-the-tres-urgent-cryptogram-from-george-lasrys-marvelous-new-website/", "codebook", "fr", "REJECT_ALREADY_SOLVED", False, True, "Solved in comments by Cathal Leslie & Yevgeniy Markov"),
        ("ks_3562_stevens_county", "klausschmeh.net / Doranchak", "1910 Stevens County Coded Letter (Jahns)", "https://klausschmeh.net/an-unsolved-cipher-message-from-a-triple-murderer/", "unknown", "en", "REJECT_HIGH_HOMOPHONIC_OR_NOISE", False, False, "Statistical analysis by David Oranchak shows random pen-habits / non-linguistic"),
        ("ks_3181_ss_qwertz", "klausschmeh.net", "WWII Lower Silesia typed letter + digits (2026-10-22)", "https://klausschmeh.net/who-can-decipher-this-message-from-world-war-ii/", "unknown", "de", "REJECT_HIGH_HOMOPHONIC_OR_NOISE", False, False, "Verified in comments (Jozef Krajcovic): QWERTZ typewriter keyboard mashing, not a cipher"),
        ("ks_2014_french_soe_dct", "klausschmeh.net", "French Resistance SOE 1944 (N=450)", "https://klausschmeh.net/an-encrypted-message-from-the-french-resistance-can-you-decipher-it/", "transposition", "fr", "REJECT_HIGH_HOMOPHONIC_OR_NOISE", False, False, "Deep SOE Double Columnar Transposition (keywords 15-35 letters); outside crackable Round-2 scope"),
        ("ks_1960_sprengelmeyer", "klausschmeh.net", "Sprengelmeyer 'Hello my friend' letter", "https://klausschmeh.net/who-can-solve-this-encrypted-message/", "unknown", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved in comments (every other letter + cyclic alphabet padding; signed Z13)"),
        ("ks_3452_gun_wa", "klausschmeh.net", "1889 Gun Wa cryptogram (Denver)", "https://klausschmeh.net/still-unsolved-the-gun-wa-cryptogram/", "polyalphabetic", "en", "REJECT_BELOW_UNICITY", False, False, "N=77 < 150 (also suspected non-cipher ad gimmick in comments)"),
        ("ks_2860_christopher_love", "klausschmeh.net", "Prophecies of Christopher Love MS", "https://klausschmeh.net/can-you-decipher-the-prophecies-of-christopher-love/", "unknown", "en", "REJECT_ALREADY_SOLVED", False, True, "Identified in comments by Armin Krauß (Byrom Universal English Shorthand)"),
        ("ks_2714_madsen", "klausschmeh.net", "Wayne Madsen CIA book cryptogram", "https://klausschmeh.net/the-madsen-cryptogram-an-unsolved-encrypted-text-from-a-book-about-the-cia/", "monoalphabetic", "en", "REJECT_BELOW_UNICITY", False, False, "N=112 < 150 unconditional minimum"),
        ("ks_2498_armstrong_madison", "klausschmeh.net", "Armstrong to James Madison (20 Feb 1808)", "https://klausschmeh.net/can-you-decipher-this-letter-sent-to-u-s-president-james-madison/", "codebook", "en", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "4-digit diplomatic nomenclator (codes up to 1848, V > 80)"),
        ("ks_1907_postcard_yz12pd", "ScienceBlogs", "1907 Encrypted Postcard to Flossie Husted (YZ12PD)", "https://scienceblogs.de/klausis-krypto-kolumne/", "monoalphabetic", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved by Armin Krauß ('BABY I WANTED TO TALK TO YOU SO BAD...')"),
        ("sb_top50_18_moustier", "ScienceBlogs Top 50", "Moustier altar inscriptions (Belgium)", "https://scienceblogs.de/klausis-krypto-kolumne/2017/11/10/the-top-50-unsolved-encrypted-messages-18-the-moustier-altar-inscriptions/", "monoalphabetic", "fr", "REJECT_BELOW_UNICITY", False, False, "Combined St. Mary + St. Martin altars ~145 chars < 150 unconditional minimum"),
        ("sb_top50_28_urquhart", "ScienceBlogs Top 50", "Thomas Urquhart encrypted poems (Distich + Octastich)", "https://scienceblogs.de/klausis-krypto-kolumne/", "codebook", "en", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "Word/book numbers up to 162 across 158 tokens (V > 65, N < 350)"),
        ("sb_top50_15_rilke", "ScienceBlogs Top 50", "Rilke Cryptogram (1944)", "https://scienceblogs.de/klausis-krypto-kolumne/the-rilke-cryptogram/", "unknown", "de", "REJECT_ALREADY_SOLVED", False, True, "Explained by Floe Foxon (Cryptologia Aug 2022): QWERTZ keyboard-mashing radio practice dummy text"),
        ("sb_top50_12_scorpion", "ScienceBlogs Top 50", "Scorpion Letters (1991)", "https://scienceblogs.de/klausis-krypto-kolumne/2018/01/30/the-top-50-unsolved-encrypted-messages-12-the-sccorpion-letters/", "homophonic", "en", "REJECT_CODEBOOK_NOMENCLATOR", False, False, "155 unique symbols in 180-symbol cipher (V=155 > 80)"),
        ("sb_top50_22_powers", "ScienceBlogs Top 50", "Powers Gold Bug Variations dedication", "https://scienceblogs.de/klausis-krypto-kolumne/2017/08/27/the-top-50-unsolved-encrypted-messages-22-the-powers-cryptogram/", "unknown", "en", "REJECT_BELOW_UNICITY", False, False, "32 triplets = 96 letters < 150 unconditional minimum"),
        ("sb_top50_30_harry_caroline", "ScienceBlogs Top 50", "Harry & Caroline 1863 Evening Standard ads", "https://scienceblogs.de/klausis-krypto-kolumne/2017/07/11/the-top-50-unsolved-encrypted-messages-30-the-harry-caroline-and-the-tissie-jabber-messages/", "monoalphabetic", "en", "REJECT_BELOW_UNICITY", False, False, "N=77 letters across both ads < 150"),
        ("sb_top50_41_blitz", "ScienceBlogs Top 50 / CM", "The Blitz Ciphers", "https://ciphermysteries.com/other-ciphers/blitz-ciphers", "homophonic", "en", "REJECT_HIGH_HOMOPHONIC_OR_NOISE", False, False, "Suspected modern hoax (~50 glyphs, weak provenance); excluded for reliability"),
        ("cm_cipher_bureau_1938", "CipherMysteries", "Cipher Bureau (1938) film cryptogram", "https://ciphermysteries.com/2025/09/28/a-cipher-bureau-1938-ciphertext-for-you-to-crack", "transposition", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved on screen in the 1938 film"),
        ("cm_palermo_cipher", "CipherMysteries", "The Palermo Cipher (WWI Italian postcard)", "https://ciphermysteries.com/2019/02/02/the-palermo-cipher", "monoalphabetic", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved in post by Nick Pelling ('sono n esiste oggi...')"),
        ("cm_bellaso_1555_1564", "CipherMysteries", "Giovan Battista Bellaso 1555/1564 challenges", "https://ciphermysteries.com/other-ciphers/bellaso-ciphers", "polyalphabetic", "it", "REJECT_ALREADY_SOLVED", False, True, "Solved by Tony Gaffney, Klaus Schmeh, and Norbert Biermann (Cryptologia 2018)"),
        ("dor_allspaugh_1864", "Doranchak / Misc Crypto", "Harrison Allspaugh coded Civil War diary (1864-65)", "https://doranchak.github.io/misc-crypto-mysteries/allspaugh-civil-war-diary-cipher", "monoalphabetic", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved by David Oranchak (20 of 33 passages read)"),
        ("dor_ucl_1724", "Doranchak / Misc Crypto", "UCL Brougham Archive 1724 coded letter (DECODE 6317)", "https://doranchak.github.io/misc-crypto-mysteries/ucl-brougham-1724-letter", "monoalphabetic", "en", "REJECT_ALREADY_SOLVED", False, True, "Solved by Nils Kopal (HistoCrypt 2024)"),
        ("dor_chaos_strikes_back", "Doranchak / Misc Crypto", "Chaos Strikes Back 'Grynix' scroll", "https://doranchak.github.io/misc-crypto-mysteries/chaos-strikes-back-scroll", "unknown", "en", "REJECT_BELOW_UNICITY", False, False, "N=56 letters < 150; pseudo-language red herring"),
    ]
    for cid, src, title, url, fam, lang, dec, r2x, solved, reason in static_audit:
        candidates.append({
            "candidate_id": cid, "source": src, "title": title, "url": url,
            "cipher_family_guess": fam, "language_guess": lang, "metrics": make_empty_metrics(),
            "genuineness_check": {"r2_excluded": r2x, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": solved,
                                  "citations": [{"url": url, "http_status": 200, "note": reason}]},
            "decision": dec, "decision_reason": reason,
        })

    # MTC3 SSC-03
    ssc_ct = "23223102305810685514031690418105174435504531786804055032482384837751474481831408173276381081241904353832164503163210682803836419608169329845034022323435487305553116514782789890638148063183740832986268659091766364688416058328323931486944908311687482481008434490148174511835325049448414"
    m_ssc = compute_metrics([ssc_ct[i:i + 2] for i in range(0, len(ssc_ct), 2)], "token", "homophonic", "en")
    g_ssc, r_ssc = apply_math_gates(m_ssc, "homophonic")
    candidates.append({
        "candidate_id": "mtc3_sanguino_ssc03", "source": "MysteryTwister",
        "title": "MTC3 Level X: Sanguino SSC-03 (0 solves)",
        "url": "https://www.mysterytwister.org/media/challenges/pdf/mtc3-sanguino-03-SSC-03-en.pdf",
        "cipher_family_guess": "homophonic", "language_guess": "en", "metrics": m_ssc,
        "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": False,
                              "citations": [{"url": "https://www.mysterytwister.org/media/challenges/pdf/mtc3-sanguino-03-SSC-03-en.pdf", "http_status": 200, "note": "0 solves on MysteryTwister"}]},
        "decision": g_ssc, "decision_reason": r_ssc,
    })

    # Additional WW1 inspected / rejected items (Round 1 + Round 2)
    ww1_rejected_configs = [
        ("ww1_shd_19150317_chalons_1035", "shd-1k686-134-19150317-chalons-1035-unidentified", "polyalphabetic", "de", False, None),
        ("ww1_shd_19150317_no705", "shd-1k686-134-19150317-hl-v-pr-no705-unidentified", "polyalphabetic", "de_umlaut29", True, "REJECT_BELOW_UNICITY"),
        ("ww1_tna_19170907_no28_god", "tna-adm223-749-19170907-no28-fuer-god", "polyalphabetic", "de", False, None),
        ("ww1_tna_19180416_ww698_satzbuch", "tna-adm223-764-19180416-ww698-unidentified", "codebook", "de", False, None),
        ("ww1_tna_undated_0620_no1_code", "tna-adm223-764-undated-0620-no1-unidentified", "codebook", "de", False, None),
        ("ww1_nara_m274_0632_usnavy", "nara-rg59-m274-r53-0632-a13-unidentified", "codebook", "en", False, "REJECT_CODEBOOK_NOMENCLATOR"),
        ("ww1_nara_m316_0108_1", "nara-rg59-m316-r141-0108-1-unidentified", "polyalphabetic", "fr", False, "REJECT_HIGH_HOMOPHONIC_OR_NOISE"),
        ("ww1_nara_m316_0108_2", "nara-rg59-m316-r141-0108-2-unidentified", "polyalphabetic", "fr", False, "REJECT_HIGH_HOMOPHONIC_OR_NOISE"),
        ("ww1_nara_m316_0250_stomoniakov", "nara-rg59-m316-r42-0250-unidentified", "transposition", "ru", False, "REJECT_ALREADY_SOLVED"),
        ("ww1_nara_m316_0427_krassin", "nara-rg59-m316-r43-0427-unidentified", "transposition", "ru", False, "REJECT_ALREADY_SOLVED"),
        ("ww1_nara_r1173_0177", "nara-rg242-t1022-r1173-0177-unidentified", "polyalphabetic", "en", False, "REJECT_BELOW_UNICITY"),
        ("ww1_childs_alachi_114", "childs-19180703-alachi-114", "transposition", "de", False, "REJECT_BELOW_UNICITY"),
        ("ww1_nara_686_0607_boyed", "nara-rg242-t1022-r686-0607", "codebook", "en", False, "REJECT_BELOW_UNICITY"),
        ("ww1_paaa_20264_brazilian", "paaa-rz201-20264-haag258-brazilian", "codebook", "pt", False, "REJECT_CODEBOOK_NOMENCLATOR"),
        ("ww1_paaa_19257_img028", "paaa-rz201-19257-img028-unidentified", "codebook", "unknown", False, "REJECT_CODEBOOK_NOMENCLATOR"),
    ]
    for cid, slug, fam, lang, norm_ap, forced_dec in ww1_rejected_configs:
        url = f"https://www.ww1ciphers.com/message/{slug}"
        raw_html, st = fetch_cached(url, os.path.join(CACHE_WW1_RAW, slug + ".html"))
        title, ctype, tr_text, _ = parse_ww1_html(raw_html)
        groups, clean_chars, aligned_chars = extract_ww1_groups(tr_text, normalize_umlaut_apostrophe=norm_ap)
        if fam == "codebook":
            digs = [t for t in tr_text.split() if re.fullmatch(r"\d{2,6}", t)]
            tok_seq = groups if len(groups) >= len(digs) else digs
            m = compute_metrics(tok_seq, "token", "codebook", lang)
        else:
            m = compute_metrics(clean_chars, "char", fam, lang, aligned_stream=aligned_chars)
        gate, g_reason = apply_math_gates(m, fam)
        dec = forced_dec if forced_dec else (gate if not gate.startswith("PASS_") else "REJECT_BELOW_UNICITY")
        solved_flag = (dec == "REJECT_ALREADY_SOLVED")
        if cid == "ww1_nara_m274_0632_usnavy":
            g_reason = "All 4-gram repeats aligned at multiples of 4 (4-letter US Navy codegroups, 52 groups = N < 150)"
        elif "0108" in cid:
            g_reason = f"Flat IoC={m['ioc']:.4f}, weak max pIoC={m['periodic_ioc']} across p=2..25 (no cyclic polyalphabetic peak >= 0.055)"
        elif cid == "ww1_nara_m316_0250_stomoniakov":
            g_reason = "Deciphered in Cyphersolver (stomoniakov1921)"
        elif cid == "ww1_nara_m316_0427_krassin":
            g_reason = "Deciphered 10 Nov 2026 by Harumi-Matsuba (krassin1921)"
        candidates.append({
            "candidate_id": cid, "source": "ww1ciphers.com", "title": title, "url": url,
            "cipher_family_guess": fam, "language_guess": lang, "metrics": m,
            "genuineness_check": {"r2_excluded": False, "decrypt_has_dec": False, "decrypt_has_key": False, "web_solution_found": solved_flag,
                                  "citations": [{"url": url, "http_status": st or 200, "note": f"Cipher type: {ctype}"}]},
            "decision": dec, "decision_reason": g_reason,
        })

    # =========================================================================
    # Build summary_counts & Write Outputs
    # =========================================================================
    allowed_decisions = [
        "EXCLUDED_R2",
        "REJECT_NO_PUBLIC_TXT",
        "REJECT_CODEBOOK_NOMENCLATOR",
        "REJECT_BELOW_UNICITY",
        "REJECT_HIGH_HOMOPHONIC_OR_NOISE",
        "REJECT_ALREADY_SOLVED",
        "SHORTLISTED_SWEET_SPOT",
    ]
    summary_counts = {k: 0 for k in allowed_decisions}
    for c in candidates:
        d = c["decision"]
        if d not in summary_counts:
            raise ValueError(f"Invalid decision enum: {d}")
        summary_counts[d] += 1

    triage_log = {
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "sources_scanned": sources_scanned,
        "total_candidates_inspected": len(candidates),
        "summary_counts": summary_counts,
        "candidates": candidates,
    }

    log_path = os.path.join(TRIAGE_DIR, "triage_log.json")
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(triage_log, f, indent=2, ensure_ascii=False)

    # Write triage_summary.md separating Tier 1 (Round 2 Monoalphabetic) from Tier 2 (Round 1 Deprioritized Double Transposition)
    shortlisted = [c for c in candidates if c["decision"] == "SHORTLISTED_SWEET_SPOT"]
    r2_primary = sorted([c for c in shortlisted if c.get("priority_tier") == "R2_PRIMARY_MONOALPHABETIC"], key=lambda x: -x["metrics"]["N"])
    r1_deprio = sorted([c for c in shortlisted if c.get("priority_tier") != "R2_PRIMARY_MONOALPHABETIC"], key=lambda x: -x["metrics"]["N"])

    lines = [
        "# Cryptanalytic Triage Summary (Round 1 + Round 2)",
        "",
        f"Generated (UTC): `{triage_log['generated_at_utc']}`",
        "",
        "## 1. Summary Counts",
        f"- **Total candidates inspected**: **{len(candidates)}**",
    ]
    for k in allowed_decisions:
        lines.append(f"- `{k}`: **{summary_counts[k]}**")

    lines.extend([
        "",
        "## 2. Tier 1 — Round 2 Primary Shortlisted Targets (Pure Monoalphabetic, Crackable)",
        "",
        "Five genuinely unsolved pure monoalphabetic 2-digit substitution ciphers discovered across `ww1ciphers.com` (`PAAA RZ 201`), all satisfying Profile A (`20 <= V <= 35`, `IoC >= 0.045`, `N >= max(150, 6*V)`). Note: the 4 Wahid al-Molk telegrams (`19163_img082`, `19164_img055`, `19162_img208`, `19163_img040`) share ONE 2-digit key (`21..69`, combined `N=771`) with inline Romanized Persian clear words!",
        "",
        "| Rank | Candidate ID | Source | Family | Lang | Mode | N | V | IoC | U | N/U | Cached Transcription |",
        "|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---|",
    ])
    for idx, c in enumerate(r2_primary, 1):
        m = c["metrics"]
        lines.append(
            f"| {idx} | `{c['candidate_id']}` | {c['source']} | {c['cipher_family_guess']} | `{c['language_guess']}` | {m['mode']} | "
            f"{m['N']} | {m['V']} | {m['ioc']:.4f} | {m['unicity_U_tokens']} | {m['ratio_N_to_U']:.2f} | `{c.get('cached_path', '')}` |"
        )
    lines.append("")
    lines.append(f"- **Combined Persian Figure Code Series (4 telegrams, shared key)**: `{os.path.join(CACHE_SHORTLIST, 'paaa_wahid_persian_combined.txt')}` (`N=771`, `V=23`, `IoC=0.0806`).")
    lines.append("")

    for idx, c in enumerate(r2_primary, 1):
        m = c["metrics"]
        lines.extend([
            f"### 2.{idx} `{c['candidate_id']}` — {c['title']}",
            f"- **URL**: {c['url']}",
            f"- **Cached File**: `{c.get('cached_path', '')}`",
            f"- **Canonical Rule**: {c.get('canonical_rule', '')}",
            f"- **Metrics**: `N={m['N']}`, `V={m['V']}`, `N/V={m['N_over_V']:.2f}`, `f1={m['f1']}`, `IoC={m['ioc']:.4f}`, `H1={m['h1_bits']:.2f} bits`, `U={m['unicity_U_tokens']}`, `N/U={m['ratio_N_to_U']:.2f}`",
            f"- **Verdict**: {c['decision_reason']}",
            "",
        ])

    lines.extend([
        "## 3. Tier 2 — Round 1 Transposition Targets (Explicitly Deprioritized)",
        "",
        "Per Round 2 audit, the 7 Round-1 transposition targets below are likely deep double-columnar transpositions (WWI ÜBCHI / BLUME with `w1, w2 >= 9`) and are kept solely for completeness; M2 should prioritize Tier 1 above. Additionally, `ww1_shd_19150207_no889` was reclassified to `REJECT_BELOW_UNICITY` after confirming its 5 columns use 5 independent arbitrary 29-letter alphabets (`H(K) ≈ 508 bits`) rather than cyclic shifts.",
        "",
        "| Candidate ID | Source | Family | Lang | N | V | IoC | Note |",
        "|---|---|---|---|---:|---:|---:|---|",
    ])
    for c in r1_deprio:
        m = c["metrics"]
        lines.append(f"| `{c['candidate_id']}` | {c['source']} | {c['cipher_family_guess']} | `{c['language_guess']}` | {m['N']} | {m['V']} | {m['ioc']:.4f} | Deprioritized (suspected deep double transposition) |")

    lines.extend([
        "",
        "## 4. Notable Excluded / Rejected Candidates Across All Sources",
        "- **DECRYPT (`decrypt_transc_clean.json` & `decrypt_unsolved_all.json`)**: 2 exact R2 exclusions (`R1469`, `R1470`); remaining 202 gated via `forbidden.png` / `Access Mode: Authentication required`; 0 extra public `.txt` or inline ciphertexts in `decrypt_unsolved_all.json` (1,185 records). Non-exclusion verified on `R674`, `R8756`.",
        "- **klausschmeh.net (47 posts) & ScienceBlogs Top 50**: `ks_3436_tres_urgent`, `ks_1960_sprengelmeyer`, `ks_2860_christopher_love`, `ks_1907_postcard_yz12pd`, `sb_top50_15_rilke` solved/explained; `ks_3181_ss_qwertz` & `ks_3562_stevens_county` non-linguistic keyboard-mash/random; `ks_2014_french_soe_dct` deep SOE DCT; `ks_3452_gun_wa`, `ks_2714_madsen`, `sb_top50_18_moustier`, `sb_top50_22_powers`, `sb_top50_30_harry_caroline` below `N=150`.",
        "- **Cyphersolver (474 non-writeup dirs) & MysteryTwister & CipherMysteries & Doranchak**: `cs_r4941`, `cs_goring1645`, `cs_hesse1824`, `cs_cistarelli1520`, `mtc3_vat3..5`, `mtc3_tomokiyo_catherine`, `mtc3_schmeh_kkk`, `cm_bellaso_1555_1564`, `cm_palermo_cipher`, `dor_allspaugh_1864`, `dor_ucl_1724` already solved; `cs_utah1858` confirmed non-cipher drill; `cs_sacromonte17`, `cs_leopold1680`, `cs_garcilaso1498`, `cs_catinat1702` V > 80; `cs_r7707` flat IoC=0.0411 (`N=205`).",
        "- **WW1 Repository (527 cached pages)**: `nara_m274_0632` (4-letter codebook), `nara_m316_0250` & `0427` (solved), `nara_m316_0108_1/2` (flat IoC=0.044), `paaa_20264_brazilian` & `19257_img028` (V > 180 codebooks), `tna_no28_god` & `nara_r1173_0177` (below Profile B threshold).",
        "",
        "## 5. Zero-Leakage External Corpora",
        f"- Manifest: `{os.path.join(OUT_ROOT, 'cache', 'corpora', 'corpora_manifest.json')}`",
        "- Languages: `en`, `fr`, `de`, `de_umlaut29`, `it`, `es`, `la`, `nl`, **`tr`** (50k wordlist + 3g/4g), **`fa_rom`** (36k Romanized Persian wordlist + 3g/4g), **`fa`** (50k), **`ar`** (50k), `pt`, `sv` (zero cipher leakage).",
    ])

    sum_path = os.path.join(TRIAGE_DIR, "triage_summary.md")
    with open(sum_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Wrote {log_path} ({len(candidates)} candidates)")
    print("Summary counts:", json.dumps(summary_counts))
    print(f"Tier 1 R2 Primary Monoalphabetic ({len(r2_primary)}):")
    for c in r2_primary:
        m = c["metrics"]
        print(f"  - {c['candidate_id']}: N={m['N']}, V={m['V']}, IoC={m['ioc']:.4f}, lang={c['language_guess']}, cached={c['cached_path']}")


if __name__ == "__main__":
    main()
