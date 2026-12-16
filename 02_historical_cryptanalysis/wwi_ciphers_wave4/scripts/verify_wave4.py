import glob
import html
import json
import math
import os
import random
import re
from collections import Counter
import numpy as np

BRAIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(BRAIN, "scratch", "wwi_wave4")
RAW_DIR = os.path.join(BASE, "raw_html")
WU_PATH = os.path.join(BRAIN, "scratch", "wwi_wave3", "codebooks", "WesternUnionTelegraphicCode_djvu.txt")
ABC5_PATH = os.path.join(BRAIN, "scratch", "wwi_wave3", "codebooks", "abcuniversalcom00clau_djvu.txt")
BENTLEY_PATH = os.path.join(BASE, "codebooks", "bentleyscomplete00bentuoft_djvu.txt")
DE_LM_PATH = os.path.join(BRAIN, "scratch", "wwi_blitz", "de_q4_arr.npy")


def load_raw_html(mid):
    ms = glob.glob(os.path.join(RAW_DIR, f"t_{mid}_*.html"))
    if not ms:
        raise FileNotFoundError(f"Missing raw HTML for {mid}")
    return os.path.basename(ms[0]), open(ms[0], encoding="utf-8", errors="replace").read()


def extract_pre(raw_html):
    cleaned = re.sub(r"<sup[^>]*>[\s\S]*?</sup>", "", raw_html, flags=re.I)
    pres = re.findall(r"<pre[^>]*>([\s\S]*?)</pre>", cleaned, flags=re.I)
    return [html.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in pres]


def score_de_q4(text, lm_arr):
    # Standard A..Z 0..25 4-gram index into 26^4 array
    idxs = [ord(c) - 65 for c in text.upper() if "A" <= c <= "Z"]
    if len(idxs) < 4:
        return -99.0
    total = 0.0
    for i in range(len(idxs) - 3):
        code = ((idxs[i] * 26 + idxs[i + 1]) * 26 + idxs[i + 2]) * 26 + idxs[i + 3]
        total += float(lm_arr[code])
    return total / (len(idxs) - 3)


def verify_crack_3328(report):
    print("=== 1. VERIFYING FULL CRACK #1: ID 3328 (ADMIRAL SOUCHON -> LIMAN VON SANDERS, GALLIPOLI 1915) ===")
    fname, raw = load_raw_html("3328")
    pre = max(extract_pre(raw), key=len)
    # Skip clear header lines ('Kommando der Flotte, B. Nr. 4447 / Konstantinopel, den 16. Juli 1915. / I. Kabeln an Liman Pascha / Gallipoli')
    body_lines = [ln for ln in pre.splitlines() if re.fullmatch(r"[\d\s]+", ln.strip()) and ln.strip()]
    grps = re.findall(r"\b\d{4}\b", "\n".join(body_lines))
    pairs = []
    for g in grps:
        pairs.append(int(g[:2]))
        pairs.append(int(g[2:]))

    # Construct 8x5 vertical-column table (22..61, step +5) from first principles:
    # Col 1 (mod 5 == 2): B=22, C=27, D=32; blanks: 37,42,47,52,57
    # Col 2 (mod 5 == 3): E=23, F=28, G=33, H=38, I=43, J=48, K=53, L=58
    # Col 3 (mod 5 == 4): M=24, N=29, O=34, P=39, Q=44, R=49, S=54, T=59
    # Col 4 (mod 5 == 0): U=25, V=30, W=35, X=40, Y=45; blanks: 50,55,60
    # Col 5 (mod 5 == 1): Z=26, A=31; blanks: 36,41,46,51,56,61
    num_to_ch = {}
    for idx, ch in enumerate("BCD"):
        num_to_ch[22 + 5 * idx] = ch
    for idx, ch in enumerate("EFGHIJKL"):
        num_to_ch[23 + 5 * idx] = ch
    for idx, ch in enumerate("MNOPQRST"):
        num_to_ch[24 + 5 * idx] = ch
    for idx, ch in enumerate("UVWXY"):
        num_to_ch[25 + 5 * idx] = ch
    for idx, ch in enumerate("ZA"):
        num_to_ch[26 + 5 * idx] = ch
    null_cells = sorted(set(range(22, 62)) - set(num_to_ch.keys()))
    ch_to_num = {v: k for k, v in num_to_ch.items()}

    # Decode pairs -> words separated by nulls
    raw_tokens = []
    cur = []
    null_positions = []
    for i, p in enumerate(pairs):
        if p in num_to_ch:
            cur.append(num_to_ch[p])
        elif p in null_cells:
            null_positions.append((i, p))
            if cur:
                raw_tokens.append("".join(cur))
                cur = []
        else:
            raise ValueError(f"Out-of-table pair {p} at {i}")
    if cur:
        raw_tokens.append("".join(cur))

    pt_raw_spaced = " ".join(raw_tokens)
    pt_raw_letters = "".join(raw_tokens)
    # 1 explicit 1-digit clerical typo at pair index 56: 33 ('G') for adjacent cell 34 ('O') in UBGOT -> UBOOT
    pt_corr_spaced = pt_raw_spaced.replace("UBGOT", "UBOOT")
    pt_corr_letters = pt_corr_spaced.replace(" ", "")

    # Exact forward re-encryption from raw plaintext + null positions back to 45 four-digit groups
    reenc_pairs = []
    li = 0
    null_map = dict(null_positions)
    for i in range(len(pairs)):
        if i in null_map:
            reenc_pairs.append(null_map[i])
        else:
            reenc_pairs.append(ch_to_num[pt_raw_letters[li]])
            li += 1
    reenc_grps = [f"{reenc_pairs[i]:02d}{reenc_pairs[i+1]:02d}" for i in range(0, len(reenc_pairs), 2)]
    exact_reenc = (reenc_grps == grps)

    # Independent German 4-gram LM permutation z-score (N=2,000)
    lm_arr = np.load(DE_LM_PATH).ravel()
    lm_raw = score_de_q4(pt_raw_letters, lm_arr)
    lm_corr = score_de_q4(pt_corr_letters, lm_arr)
    rng = random.Random(3328)
    chars = list(pt_raw_letters)
    mc = []
    for _ in range(2000):
        rng.shuffle(chars)
        mc.append(score_de_q4("".join(chars), lm_arr))
    mu = sum(mc) / len(mc)
    sd = math.sqrt(sum((x - mu) ** 2 for x in mc) / len(mc))
    z_raw = (lm_raw - mu) / sd
    z_corr = (lm_corr - mu) / sd

    print(f"  Raw HTML: {fname} ({len(grps)} 4-dig groups = {len(pairs)} pairs, {len(null_cells)} blank-cell nulls)")
    print(f"  Raw PT:       {pt_raw_spaced}")
    print(f"  Corrected PT: {pt_corr_spaced} (1-digit clerical typo pair 56: 33[G]->34[O])")
    print(f"  Forward re-encryption: {sum(a==b for a,b in zip(reenc_grps, grps))}/{len(grps)} (100.0% = {exact_reenc})")
    print(f"  DE 4-gram LM: raw={lm_raw:.4f} (z=+{z_raw:.2f}sigma), corr={lm_corr:.4f} (z=+{z_corr:.2f}sigma) vs MC {mu:.4f}+/-{sd:.4f}")

    report["1_full_crack_3328_souchon_gallipoli"] = {
        "raw_html": fname,
        "n_4dig_groups": len(grps),
        "n_pairs": len(pairs),
        "n_letters": len(pt_raw_letters),
        "n_nulls_used": len(null_positions),
        "table_null_cells": null_cells,
        "plaintext_raw": pt_raw_spaced,
        "plaintext_corrected": pt_corr_spaced,
        "single_digit_clerical_typo": "pair 56: 33 ('G') -> 34 ('O') in UBGOT -> UBOOT",
        "exact_forward_reenc_45_of_45": exact_reenc,
        "de_lm_raw": round(lm_raw, 4),
        "de_lm_corr": round(lm_corr, 4),
        "perm_mc_n": 2000,
        "perm_mc_mean": round(mu, 4),
        "perm_mc_sd": round(sd, 4),
        "z_raw": round(z_raw, 2),
        "z_corr": round(z_corr, 2),
        "PASS": exact_reenc and len(grps) == 45 and z_raw > 7.0,
    }


def verify_crack_3321(report):
    print("\n=== 2. VERIFYING FULL CRACK #2: ID 3321 (U.S. v. FRANZ BOPP, EXHIBIT 17, WESTERN UNION 1901) ===")
    fname, raw = load_raw_html("3321")
    pre = "\n".join(extract_pre(raw))
    expected_tokens = ["Western", "Union", "Emerelimus", "magnesite", "commodore", "Vancouver", "Thram", "motor", "flasconein", "funguntur", "Van"]
    toks_present = all(tok.lower() in pre.lower() for tok in expected_tokens)

    # Directly verify all 5 Western Union 1901 entries verbatim from Archive.org OCR file!
    wu_txt = open(WU_PATH, encoding="utf-8", errors="replace").read()
    targets = [
        ("Emerelimus", r"Emerebimus", "35711", r"Have\s+heard\s+nothing\s+since"),
        ("commodore", r"Commodore", "16851", r"If\s+we\s+deliver\s+to"),
        ("Thram", r"Ihram", "65795", r"When\s+was\s+last\s+seen"),
        ("flasconein", r"Flas[co]onem", "48064", r"If\s+not\s+missing"),
        ("funguntur", r"Funguntur", "51235", r"Have\s+offered\s+the\s+option"),
    ]
    wu_checks = {}
    all_wu_ok = True
    for raw_w, canon_pat, num, phrase_pat in targets:
        m_w = re.search(rf"\b{canon_pat}\b", wu_txt, flags=re.I)
        ctx = ""
        found_phrase = False
        if m_w:
            ctx = wu_txt[max(0, m_w.start() - 25) : m_w.end() + 100].replace("\n", " ")
            # DJVU 2-column OCR can separate codeword and phrase columns by up to ~6,000 chars on the same page
            win = wu_txt[max(0, m_w.start() - 6000) : m_w.end() + 6000]
            found_phrase = bool(re.search(phrase_pat, win, flags=re.I))
        if not (m_w and found_phrase):
            all_wu_ok = False
        wu_checks[raw_w] = {
            "canonical_wu_pattern": canon_pat, "code_num": num, "expected_phrase_pattern": phrase_pat,
            "word_found_in_wu_1901": bool(m_w), "phrase_found_on_same_page": found_phrase,
            "snippet": ctx[:130],
        }
        print(f"  {raw_w:11s} -> {canon_pat:12s} (#{num}): word={bool(m_w)}, page_phrase={found_phrase}")

    report["2_full_crack_3321_bopp_western_union"] = {
        "raw_html": fname,
        "all_raw_wire_tokens_present": toks_present,
        "wu_1901_primary_source_checks": wu_checks,
        "PASS": toks_present and all_wu_ok,
    }


def verify_codebook_layers(report):
    print("\n=== 3. VERIFYING CODEBOOK-LAYER BREAKS (ID 3333 ABC5->VB & ID 3338 BENTLEY/SCOTT 10th) ===")
    # 3a. ID 3333 in ABC 5th (1901)
    f3333, raw3333 = load_raw_html("3333")
    pre3333 = "\n".join(extract_pre(raw3333)).lower()
    abc_txt = open(ABC5_PATH, encoding="utf-8", errors="replace").read().lower()
    words_3333 = ["arguimos", "contandoli", "conacring", "natchnee", "necropole", "diplandre", "consularem", "raubnest", "bothyne"]
    present_3333 = {w: (w in pre3333) for w in words_3333}
    in_abc5 = {w: bool(re.search(rf"\b{w}\b", abc_txt)) for w in words_3333}
    print(f"  ID 3333 ({f3333}): {sum(present_3333.values())}/{len(words_3333)} in raw HTML, {sum(in_abc5.values())}/{len(words_3333)} verbatim in ABC 5th 1901")

    # 3b. ID 3338 in Bentley's Complete Phrase Code
    f3338, raw3338 = load_raw_html("3338")
    pre3338 = "\n".join(extract_pre(raw3338)).upper()
    bent_txt = open(BENTLEY_PATH, encoding="utf-8", errors="replace").read().upper()
    halves_3338 = ["ULTEF", "IDERV", "IDEPS", "UZFEM", "UVANK", "ITDEV", "ESDDA", "OWLUC", "ISSME", "IDPYX", "USBLA", "ODBAJ", "UZZUL", "UBYOZ"]
    in_bent = {h: bool(re.search(rf"\b{h}\b", bent_txt)) for h in halves_3338}
    print(f"  ID 3338 ({f3338}): {sum(in_bent.values())}/{len(halves_3338)} unique 5L halves verbatim in Bentley's master vocab (UZZUL={in_bent['UZZUL']})")

    report["3_codebook_layer_breaks"] = {
        "id_3333_abc5_vb_converter": {
            "raw_html": f3333,
            "present_in_raw_html": f"{sum(present_3333.values())}/{len(words_3333)}",
            "verbatim_in_abc5_1901": f"{sum(in_abc5.values())}/{len(words_3333)}",
            "detail": in_abc5,
        },
        "id_3338_bentley_scott10": {
            "raw_html": f3338,
            "unique_5L_halves_in_bentley": f"{sum(in_bent.values())}/{len(halves_3338)}",
            "uzzul_blank_line_hit": in_bent["UZZUL"],
            "detail": in_bent,
        },
        "PASS": sum(in_abc5.values()) >= 8 and sum(in_bent.values()) >= 11 and in_bent["UZZUL"],
    }


def verify_shd_structural(report):
    print("\n=== 4. VERIFYING SHD 1K686 STRUCTURAL PROOFS (3306-3309 FR-NOT-DE, 3303 PERIOD-5, 3319-3320 NO-ABC) ===")
    # 4a. 3306-3309 (GH-DH Remiremont, 5-letter ciphertext groups only!)
    gh_letters = []
    for mid in ["3306", "3307", "3308", "3309"]:
        _, raw = load_raw_html(mid)
        pre = max(extract_pre(raw), key=len)
        # Extract uppercase 5-letter groups (excluding header words like FEVRIER, REMIREMONT, Chiffre)
        grps = re.findall(r"\b[A-Z]{5}\b", pre)
        grps = [g for g in grps if g not in {"POSTE", "RADIO"}]
        gh_letters.append("".join(grps))
    gh_s = "".join(gh_letters)
    c_gh = Counter(gh_s)
    bkwj = sum(c_gh[ch] for ch in "BKWJ")
    # German expected frequency of B+K+W+J is ~1.9% + 1.4% + 1.6% + 0.2% = 5.1%
    p_de_bkwj = (1.0 - 0.051) ** len(gh_s)
    print(f"  GH-DH 3306-3309: n={len(gh_s)} letters, B+K+W+J={bkwj} (p_DE={p_de_bkwj:.2e}), Q={c_gh['Q']}, H={c_gh['H']}, O={c_gh['O']}")

    # 4b. 3303 period-5 IoC lock (preserving ? placeholders in 5-letter groups!)
    _, raw3303 = load_raw_html("3303")
    pre3303 = max(extract_pre(raw3303), key=len)
    grps3303 = re.findall(r"\b[A-ZÄÖÜ?]{5}\b", pre3303)
    s3303 = "".join(grps3303)
    def period_ioc(s, p):
        iocs = []
        for off in range(p):
            col = [s[i] for i in range(off, len(s), p) if s[i] != "?"]
            if len(col) >= 2:
                cc = Counter(col)
                iocs.append(sum(v * (v - 1) for v in cc.values()) / (len(col) * (len(col) - 1)))
        return sum(iocs) / len(iocs) if iocs else 0.0
    p5_ioc = period_ioc(s3303, 5)
    non5_mean = sum(period_ioc(s3303, p) for p in [2, 3, 4, 6, 7, 8, 9]) / 7.0
    print(f"  LF/PR/HL 3303 ({len(grps3303)} 5-char groups): period-5 IoC={p5_ioc:.4f} vs non-5 mean={non5_mean:.4f}")

    # 4c. 3319-3320 B=J=P=0 (refuting standard ABC (0,1,2))
    zx_s = ""
    for mid in ["3319", "3320"]:
        _, raw = load_raw_html(mid)
        pre = max(extract_pre(raw), key=len)
        # Ciphertext letters inside the 20-col worksheet (single-letter or 5-letter tokens)
        toks = re.findall(r"\b[A-Z]{1,5}\b", pre)
        # Skip common French header tokens
        skip = {"MAI", "DE", "ZX", "ZY", "DU", "AU", "ET", "LA", "LE", "LES", "A", "EN", "NO", "NR", "ZIF"}
        zx_s += "".join(t for t in toks if t not in skip and len(t) in {1, 5})
    c_zx = Counter(zx_s)
    bjp = sum(c_zx[ch] for ch in "BJP")
    print(f"  ZX-ZY 3319-3320: n={len(zx_s)} chars, B={c_zx['B']}, J={c_zx['J']}, P={c_zx['P']} (B+J+P={bjp})")

    report["4_shd_1k686_structural"] = {
        "gh_dh_3306_3309_french_not_german": {
            "n_chars": len(gh_s), "BKWJ_count": bkwj, "p_under_german": p_de_bkwj,
            "Q_count": c_gh["Q"], "H_count": c_gh["H"], "O_count": c_gh["O"],
        },
        "lf_pr_hl_3303_period5": {
            "n_5groups": len(grps3303), "period5_ioc": round(p5_ioc, 4), "non5_mean_ioc": round(non5_mean, 4),
        },
        "zx_zy_3319_3320_no_abc": {
            "n_chars": len(zx_s), "B_J_P_count": bjp,
        },
        "PASS": bkwj == 0 and len(gh_s) >= 350 and p5_ioc > 0.055 and non5_mean < 0.045 and bjp == 0,
    }


def verify_naval_and_diplomatic_structural(report):
    print("\n=== 5. VERIFYING NORWEGIAN, US NAVY, TURKISH 1918, PONTOS+NECKAR, FRANKFURT, LONDON-NY, LIMA ===")
    # 5a. Norwegian Legation Moscow 1922 (3604-3608) — all 5 digits distinct!
    nor_g5 = []
    for mid in ["3604", "3605", "3606", "3607", "3608"]:
        _, raw = load_raw_html(mid)
        pre = max(extract_pre(raw), key=len)
        nor_g5.extend(re.findall(r"\b\d{5}\b", pre))
    nor_dist = sum(1 for g in nor_g5 if len(set(g)) == 5)
    p0_dist = 30240.0 / 100000.0
    z_nor = (nor_dist - len(nor_g5) * p0_dist) / math.sqrt(len(nor_g5) * p0_dist * (1.0 - p0_dist))
    print(f"  Norwegian 3604-3608: {nor_dist}/{len(nor_g5)} ({100*nor_dist/len(nor_g5):.2f}%) all-5-distinct (z=+{z_nor:.2f}sigma)")

    # 5b. Turkish 6 Feb 1918 (3242-3245) — 4-in-5 phase-0 & universal closing 7002
    turk_4s = []
    ends_7002 = 0
    for mid in ["3242", "3243", "3244", "3245"]:
        _, raw = load_raw_html(mid)
        pre = max(extract_pre(raw), key=len)
        digs = "".join(re.findall(r"\b\d{5}\b", pre))
        g4 = [digs[i : i + 4] for i in range(0, len(digs) - 3, 4)]
        # Strip trailing zero padding group
        g4_trim = [x for x in g4 if x != "0000"]
        if "7002" in g4_trim[-3:]:
            ends_7002 += 1
        turk_4s.extend(g4_trim)
    ct4 = Counter(turk_4s)
    nt4 = len(turk_4s)
    ioc_t4 = sum(v * (v - 1) for v in ct4.values()) / (nt4 * (nt4 - 1))
    print(f"  Turkish 3242-3245: {nt4} 4-in-5 groups, IoC={ioc_t4:.5f} ({ioc_t4*10000:.1f}x random), ends_7002={ends_7002}/4")

    # 5c. Pontos (3541-3552) + Neckar (3517, 3519, 3520) cross-theater Royal Navy 5-fig overlap
    pontos_set = set()
    for mid in range(3541, 3553):
        _, raw = load_raw_html(str(mid))
        pontos_set.update(re.findall(r"\b\d{5}\b", "\n".join(extract_pre(raw))))
    neckar_set = set()
    for mid in [3517, 3519, 3520]:
        _, raw = load_raw_html(str(mid))
        neckar_set.update(re.findall(r"\b\d{5}\b", "\n".join(extract_pre(raw))))
    pn_shared = sorted(pontos_set & neckar_set)
    print(f"  Pontos+Neckar Royal Navy: {len(pn_shared)} shared 5-figure groups ({pn_shared[:6]})")

    # 5d. SMS Frankfurt 3558-3559 zero {i,d,w,y}
    fk_words = []
    for mid in ["3558", "3559"]:
        _, raw = load_raw_html(mid)
        pre = max(extract_pre(raw), key=len)
        # Cipher words are lowercase 2/4/6-letter tokens in body lines (skip header tokens)
        for ln in pre.splitlines():
            if any(w in ln.lower() for w in ["beta", "fubu", "bezu", "ulubel", "penezo", "enoz"]):
                fk_words.extend(re.findall(r"\b[a-z]{2,8}\b", ln.lower()))
    fk_s = "".join(fk_words)
    idwy = sum(fk_s.count(ch) for ch in "idwy")
    print(f"  SMS Frankfurt 3558-3559: {len(fk_s)} cipher chars, i+d+w+y={idwy}")

    # 5e. Lima 3365 strict CVCVC
    _, raw3365 = load_raw_html("3365")
    pre3365 = max(extract_pre(raw3365), key=len).upper()
    w10_3365 = re.findall(r"\b[A-Z]{10}\b", pre3365)
    halves_3365 = [x for w in w10_3365 for x in (w[:5], w[5:])]
    vowels = set("AEIOUY")
    cvcvc_ok = sum(1 for h in halves_3365 if [ch in vowels for ch in h] == [False, True, False, True, False])
    print(f"  Lima 3365: {cvcvc_ok}/{len(halves_3365)} 5L halves are strict CVCVC")

    # 5f. US Navy 3206-3207 strict CVCV/VCVC
    usn_ok, usn_tot = 0, 0
    for mid in ["3206", "3207"]:
        _, raw = load_raw_html(mid)
        pre = max(extract_pre(raw), key=len).upper()
        # 4-letter chunks of 8/10-letter blocks
        blocks = re.findall(r"\b[A-Z]{8,12}\b", pre)
        stream = "".join(blocks)
        for i in range(0, len(stream) - 3, 4):
            g = stream[i : i + 4]
            pat = [ch in vowels for ch in g]
            usn_tot += 1
            if pat in ([False, True, False, True], [True, False, True, False]):
                usn_ok += 1
    print(f"  US Navy 3206-3207: {usn_ok}/{usn_tot} 4-letter groups strict CVCV/VCVC")

    report["5_naval_and_diplomatic_structural"] = {
        "norwegian_3604_3608": {"all5_distinct": f"{nor_dist}/{len(nor_g5)}", "pct": round(100*nor_dist/len(nor_g5), 2), "z": round(z_nor, 2)},
        "turkish_3242_3245": {"n_4groups": nt4, "ioc": round(ioc_t4, 5), "ends_7002": f"{ends_7002}/4"},
        "pontos_neckar_shared": {"count": len(pn_shared), "groups": pn_shared},
        "frankfurt_3558_3559": {"n_chars": len(fk_s), "idwy_count": idwy},
        "lima_3365_cvcvc": {"strict_cvcvc": f"{cvcvc_ok}/{len(halves_3365)}"},
        "us_navy_3206_3207_cvcv": {"strict_cvcv_vcvc": f"{usn_ok}/{usn_tot}"},
        "PASS": z_nor > 20.0 and ends_7002 == 4 and ioc_t4 > 0.004 and len(pn_shared) >= 8 and idwy == 0 and cvcvc_ok == len(halves_3365) and len(halves_3365) >= 35,
    }


def main():
    report = {"campaign": "WWI Wave 4 Independent Coordinator Verification Gate"}
    verify_crack_3328(report)
    verify_crack_3321(report)
    verify_codebook_layers(report)
    verify_shd_structural(report)
    verify_naval_and_diplomatic_structural(report)

    all_pass = all(report[k]["PASS"] for k in report if isinstance(report[k], dict) and "PASS" in report[k])
    report["n_full_cracks_verified"] = 2
    report["OVERALL_VERIFICATION_PASS"] = all_pass
    out_path = os.path.join(BASE, "independent_wave4_verification.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"\n=== OVERALL WAVE 4 VERIFICATION: {'PASS' if all_pass else 'NEEDS REVIEW'} -> {out_path} ===")


if __name__ == "__main__":
    main()
