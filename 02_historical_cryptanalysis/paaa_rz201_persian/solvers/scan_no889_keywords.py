"""Vectorized keyword-alphabet scan (Quagmire I/II/III, Vig & Beaufort) on ww1_shd_19150207_no889."""

from __future__ import annotations

import json
import time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM4_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"
WORDLIST_PATH = ROOT / "cache" / "corpora" / "wordlists" / "de_words.txt"

GROUPS = (
    "OAUÜK IJF?F BIGQK WRHER OÄAKN IPNVF XKBHN QQI?I BRWEH "
    "SRTXA QEEUJ PCKH? XJVJV BYXUS BIGIL ?M?UR JÄTYN RMEJH "
    "KGNZ? XYKDU FOFJW QPADÜ QEAQQ HUTPZ QÄJYH OFÖQM PTRJW "
    "PGÖ?U BRNZO BETGA EENYP M?ELV OTVTW […]?F QAGQV CKÖLF "
    "QÄÖEN QQI?? BRWEH […]ON FMN?N ?GZKG ?PÖFY BNN[..] […]XV "
    "IÄAQD QPTRS XEAVB QPGVS EASYJ IIHQF QAGÜN CLU?V QASBE "
    "QPNQX BWIDA HERÄS TATÄW ÜNSE? CCK?F QAGQS KLLFC BNFMA "
    "?RTIV PTFJS XSGJN AEFQG QBHVN ÖIGPA IUÖNR KNGÄÄ NCTRR "
    "XPPIE BGOHN JÖXBE OFDHQ QÄIEN TÜGGV [..]ÄIN IÜGGV KÄNQW"
).split()

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"
ALPHA_LOW = ALPHA.lower()


def expand_groups(groups: list[str]) -> list[str]:
    tokens: list[str] = []
    for g in groups:
        i = 0
        while i < len(g):
            if g[i : i + 3] == "[…]":
                tokens.extend(["?"] * 3)
                i += 3
            elif g[i : i + 4] == "[..]":
                tokens.extend(["?"] * 2)
                i += 4
            else:
                tokens.append(g[i])
                i += 1
    return tokens


def make_kw_alpha(kw: str, base: str = ALPHA) -> str:
    seen = set()
    out = []
    for ch in kw.upper() + base:
        if ch in base and ch not in seen:
            seen.add(ch)
            out.append(ch)
    return "".join(out)


def main() -> None:
    t0 = time.time()
    d4 = json.loads(NGRAM4_PATH.read_text(encoding="utf-8"))
    log4, floor4 = d4["log10_probs"], d4["floor_log10_prob"]

    raw_dir = ROOT / "cache" / "corpora" / "raw"
    raw_txt = " ".join(
        (raw_dir / fn).read_text(encoding="utf-8", errors="ignore")
        for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt")
    ).lower()
    allowed = set(ALPHA_LOW)
    ug_cnt = Counter(c for c in raw_txt if c in allowed)
    ug_tot = sum(ug_cnt.values())
    # Standard German frequency vector in ALPHA order
    P_STD = np.array([ug_cnt[c] / ug_tot for c in ALPHA_LOW], dtype=np.float64)

    tokens = expand_groups(GROUPS)
    N = len(tokens)
    pos4 = [i for i in range(N - 3) if "?" not in tokens[i : i + 4]]
    c_idx = {c: i for i, c in enumerate(ALPHA)}

    # Column cipher counts (5 x 29)
    C_COUNTS = np.zeros((5, 29), dtype=np.float64)
    for i, t in enumerate(tokens):
        if t != "?":
            C_COUNTS[i % 5, c_idx[t]] += 1.0
    C_PROBS = C_COUNTS / C_COUNTS.sum(axis=1, keepdims=True)

    # Load words + add standard German/WW1 keywords
    words = [w.strip() for w in WORDLIST_PATH.read_text(encoding="utf-8", errors="ignore").splitlines() if w.strip()]
    extra = [
        "KAISER", "WILHELM", "DEUTSCHLAND", "BERLIN", "KRONPRINZ", "HINDENBURG",
        "LUDENDORFF", "FALKENHAYN", "FRANKREICH", "PREUSSEN", "BAYERN", "SACHSEN",
        "VERDUN", "YPERN", "FLANDERN", "SOMME", "MARNE", "ELSASS", "LOTHRINGEN",
        "FEBRUAR", "JANUAR", "SIEGFRIED", "WOTAN", "WALKÜRE", "BLÜCHER", "BISMARCK",
        "MOLTKE", "SCHLIEFFEN", "ARMEE", "DIVISION", "KORPS", "REGIMENT", "BATAILLON",
        "FUNKER", "FUNKSTATION", "CHIFFRE", "SCHLÜSSEL", "GEHEIM", "GENERALSTAB",
        "OBERSTE", "HEERESLEITUNG", "ZEPPELIN", "ARTILLERIE", "INFANTERIE", "KAVALLERIE",
        "", "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ",
    ]
    all_kws = list(dict.fromkeys(extra + words))
    print(f"Testing {len(all_kws)} keyword-mixed alphabets...")

    # Prebuild all unique permutations (M x 29)
    seen_alphas = set()
    perms = []
    kw_names = []
    for kw in all_kws:
        for base in (ALPHA, "AÄBCDEFGHIJKLMNOÖPQRSTUÜVWXYZ", "ABCDEFGHIJKLMNOPQRSTUVWXYZÜÖÄ"):
            a = make_kw_alpha(kw, base)
            if a not in seen_alphas:
                seen_alphas.add(a)
                perms.append([c_idx[ch] for ch in a])
                kw_names.append(kw or "<BASE>")
    P_MAT = np.array(perms, dtype=np.int32)  # (M, 29)
    M = P_MAT.shape[0]
    print(f"Unique 29-letter alphabets: {M} (built in {time.time()-t0:.1f}s)")

    # Test Quagmire III (Vigenere & Beaufort on same mixed alphabet `a`):
    # For each alphabet `a` (row m), P_mixed[m, s] = P_STD[P_MAT[m, s]].
    # In Vigenere: C_col[a[(i + shift) % 29]] ~ P_mixed[m, i], so dot(C_PROBS[:, a], roll(P_mixed, shift))!
    # Let's compute chi2 or cosine similarity across all M alphabets and 29 shifts!
    # Let's process in chunks of 5000 alphabets.
    idx_grid = np.arange(29)
    shifts = np.arange(29)[:, None]  # (29, 1)
    roll_fwd = (idx_grid[None, :] - shifts) % 29  # (29, 29): shifted[s, j] = vec[(j - s) % 29]
    roll_rev = (shifts - idx_grid[None, :]) % 29  # Beaufort

    top_results = []
    chunk = 4000
    for start in range(0, M, chunk):
        end = min(M, start + chunk)
        pm = P_MAT[start:end]  # (B, 29)
        # Cipher probs reordered by pm: (B, 5, 29)
        c_reord = C_PROBS[:, pm].transpose(1, 0, 2)  # (B, 5, 29)
        p_reord = P_STD[pm]  # (B, 29)

        # Vigenere: plain_shifted[b, s, j] = p_reord[b, (j - s) % 29]
        p_vig = p_reord[:, roll_fwd]  # (B, 29_s, 29_j)
        # Cosine / dot product score: sum over j of c_reord[b, col, j] * p_vig[b, s, j]
        #Wait: normalize or use chi2-like dot(c, log(p)) or dot(c, p)!
        # Dot(c, p) is fast and strongly peaked at exact match!
        # Even better: log-likelihood sum_j c[col, j] * log(p[s, j]) -> (B, 5, 29_s)
        logp_vig = np.log(p_vig + 1e-6)  # (B, 29_s, 29_j)
        ll_vig = np.einsum("bcj,bsj->bcs", c_reord, logp_vig)  # (B, 5, 29)
        best_vig_ll = ll_vig.max(axis=2).sum(axis=1)  # (B,)
        best_vig_sh = ll_vig.argmax(axis=2)  # (B, 5)

        p_beau = p_reord[:, roll_rev]
        logp_beau = np.log(p_beau + 1e-6)
        ll_beau = np.einsum("bcj,bsj->bcs", c_reord, logp_beau)
        best_beau_ll = ll_beau.max(axis=2).sum(axis=1)
        best_beau_sh = ll_beau.argmax(axis=2)

        # Keep top 5 from chunk
        for b_idx in np.argsort(-best_vig_ll)[:5]:
            top_results.append((float(best_vig_ll[b_idx]), "vigenere_q3", start + int(b_idx), best_vig_sh[b_idx].tolist()))
        for b_idx in np.argsort(-best_beau_ll)[:5]:
            top_results.append((float(best_beau_ll[b_idx]), "beaufort_q3", start + int(b_idx), best_beau_sh[b_idx].tolist()))

    # Also test Quagmire II (plain standard A-ZÄÖÜ, cipher mixed `pm`)
    logp_std_vig = np.log(P_STD[roll_fwd] + 1e-6)  # (29_s, 29_j)
    logp_std_beau = np.log(P_STD[roll_rev] + 1e-6)
    for start in range(0, M, chunk):
        end = min(M, start + chunk)
        pm = P_MAT[start:end]
        c_reord = C_PROBS[:, pm].transpose(1, 0, 2)  # (B, 5, 29)
        ll_vig = np.einsum("bcj,sj->bcs", c_reord, logp_std_vig)
        best_vig_ll = ll_vig.max(axis=2).sum(axis=1)
        best_vig_sh = ll_vig.argmax(axis=2)

        ll_beau = np.einsum("bcj,sj->bcs", c_reord, logp_std_beau)
        best_beau_ll = ll_beau.max(axis=2).sum(axis=1)
        best_beau_sh = ll_beau.argmax(axis=2)

        for b_idx in np.argsort(-best_vig_ll)[:5]:
            top_results.append((float(best_vig_ll[b_idx]), "q2_vig", start + int(b_idx), best_vig_sh[b_idx].tolist()))
        for b_idx in np.argsort(-best_beau_ll)[:5]:
            top_results.append((float(best_beau_ll[b_idx]), "q2_beau", start + int(b_idx), best_beau_sh[b_idx].tolist()))

    top_results.sort(key=lambda x: -x[0])
    print(f"Scan finished in {time.time()-t0:.1f}s. Top 15 by unigram log-likelihood (evaluating 4-grams):")

    scored_4 = []
    for ll, mode, m_idx, sh in top_results[:100]:
        pm = P_MAT[m_idx]
        alpha_str = "".join(ALPHA[i] for i in pm)
        inv = {ALPHA[pm[j]]: j for j in range(29)}
        dec = []
        for i, t in enumerate(tokens):
            if t == "?":
                dec.append("?")
            else:
                s = sh[i % 5]
                if mode == "vigenere_q3":
                    ci = inv[t]
                    dec.append(ALPHA[(ci - s) % 29].lower())
                elif mode == "beaufort_q3":
                    ci = inv[t]
                    dec.append(ALPHA[(s - ci) % 29].lower())
                elif mode == "q2_vig":
                    ci = inv[t]
                    dec.append(ALPHA[(ci - s) % 29].lower())
                elif mode == "q2_beau":
                    ci = inv[t]
                    dec.append(ALPHA[(s - ci) % 29].lower())
        pt = "".join(dec)
        m4 = sum(log4.get(pt[i : i + 4], floor4) for i in pos4) / len(pos4)
        scored_4.append((m4, ll, mode, kw_names[m_idx], alpha_str, sh, pt))

    scored_4.sort(key=lambda x: -x[0])
    for m4, ll, mode, kw, alpha_str, sh, pt in scored_4[:10]:
        print(f"  mean4={m4:.4f} ll={ll:.3f} {mode} kw={kw} sh={sh} alpha={alpha_str}")
        print(f"    {pt[:140]}")


if __name__ == "__main__":
    main()
