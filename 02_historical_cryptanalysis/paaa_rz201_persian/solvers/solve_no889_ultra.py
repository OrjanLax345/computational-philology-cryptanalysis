"""Ultra SA solver for ww1_shd_19150207_no889 with 4-gram + 3-gram + German wordlist match."""

from __future__ import annotations

import json
import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM4_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"
NGRAM3_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_3gram.json"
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


def load_top_words(limit: int = 8000) -> set[str]:
    words = set()
    for line in WORDLIST_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
        w = line.strip().lower()
        if 3 <= len(w) <= 14 and all(c in ALPHA_LOW for c in w):
            words.add(w)
            if len(words) >= limit:
                break
    # Also add common German umlaut words / numbers / military words
    for w in ("zehn", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun",
              "zwanzig", "dreissig", "hundert", "tausend", "uhr", "nord", "süd", "ost", "west",
              "bahnhof", "regiment", "bataillon", "kompanie", "division", "armee", "feind",
              "meldung", "befehl", "station", "funk", "nach", "über", "für", "gegen", "zwischen"):
        words.add(w)
    return words


def word_dp_score(s: str, words: set[str]) -> float:
    # Fast DP word coverage score across non-? segments
    n = len(s)
    dp = [0.0] * (n + 1)
    for i in range(n):
        if dp[i] > dp[i + 1]:
            dp[i + 1] = dp[i]
        if s[i] == "?":
            continue
        for L in range(3, min(13, n - i + 1)):
            sub = s[i : i + L]
            if "?" in sub:
                break
            if sub in words:
                val = dp[i] + (L * L * 0.25)
                if val > dp[i + L]:
                    dp[i + L] = val
    return dp[n]


def main() -> None:
    d4 = json.loads(NGRAM4_PATH.read_text(encoding="utf-8"))
    log4, floor4 = d4["log10_probs"], d4["floor_log10_prob"]
    d3 = json.loads(NGRAM3_PATH.read_text(encoding="utf-8"))
    log3, floor3 = d3["log10_probs"], d3["floor_log10_prob"]

    raw_dir = ROOT / "cache" / "corpora" / "raw"
    raw_txt = " ".join(
        (raw_dir / fn).read_text(encoding="utf-8", errors="ignore")
        for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt")
    ).lower()
    allowed = set(ALPHA_LOW)
    clean_chars = "".join(c for c in raw_txt if c in allowed)
    bg_cnt = Counter(clean_chars[i : i + 2] for i in range(len(clean_chars) - 1))
    bg_tot = sum(bg_cnt.values())
    log2 = {k: math.log10(v / bg_tot) for k, v in bg_cnt.items()}
    floor2 = math.log10(0.01 / bg_tot)
    ug_cnt = Counter(clean_chars)
    ug_tot = sum(ug_cnt.values())
    log1 = {c: math.log10((ug_cnt.get(c, 0) + 0.5) / ug_tot) for c in ALPHA_LOW}

    words = load_top_words(10000)
    tokens = expand_groups(GROUPS)
    N = len(tokens)
    pos4 = [i for i in range(N - 3) if "?" not in tokens[i : i + 4]]
    pos3 = [i for i in range(N - 2) if "?" not in tokens[i : i + 3]]
    pos2 = [i for i in range(N - 1) if "?" not in tokens[i : i + 2]]

    c_idx = {c: i for i, c in enumerate(ALPHA)}
    tok_ids = [-1 if t == "?" else c_idx[t] for t in tokens]
    cols = [i % 5 for i in range(N)]

    affected4 = [[[] for _ in range(29)] for _ in range(5)]
    for i in pos4:
        for k in set((cols[i + k], tok_ids[i + k]) for k in range(4)):
            affected4[k[0]][k[1]].append(i)
    affected3 = [[[] for _ in range(29)] for _ in range(5)]
    for i in pos3:
        for k in set((cols[i + k], tok_ids[i + k]) for k in range(3)):
            affected3[k[0]][k[1]].append(i)
    affected2 = [[[] for _ in range(29)] for _ in range(5)]
    for i in pos2:
        for k in set((cols[i + k], tok_ids[i + k]) for k in range(2)):
            affected2[k[0]][k[1]].append(i)

    col_counts = [
        Counter(tok_ids[i] for i in range(col, N, 5) if tok_ids[i] != -1)
        for col in range(5)
    ]
    used_syms = [[ci for ci in range(29) if col_counts[col].get(ci, 0) > 0] for col in range(5)]
    de_freq_order = list("enisratdhulcgmobwfkzvüpäjöyqx")

    rng = random.Random(31415)
    best_global_sc = -1e18
    best_global_maps = None

    for restart in range(24):
        maps = []
        for col in range(5):
            ranked = [ci for ci, _ in col_counts[col].most_common()] + [ci for ci in range(29) if ci not in col_counts[col]]
            p_list = list(de_freq_order)
            if restart > 0:
                rng.shuffle(p_list)
            m = [""] * 29
            for ci, ch in zip(ranked, p_list):
                m[ci] = ch
            maps.append(m)

        pt = ["?" if tok_ids[i] == -1 else maps[cols[i]][tok_ids[i]] for i in range(N)]
        cur_sc = (
            sum(log4.get(pt[i] + pt[i + 1] + pt[i + 2] + pt[i + 3], floor4) for i in pos4)
            + 0.4 * sum(log3.get(pt[i] + pt[i + 1] + pt[i + 2], floor3) for i in pos3)
            + 0.2 * sum(log2.get(pt[i] + pt[i + 1], floor2) for i in pos2)
            + 0.05 * sum(log1[pt[i]] for i in range(N) if tok_ids[i] != -1)
        )
        best_loc_sc = cur_sc
        best_loc_maps = [list(m) for m in maps]

        steps = 80000
        for step in range(steps):
            temp = max(0.03, 7.0 * ((1.0 - step / steps) ** 1.6))
            col = rng.randrange(5)
            a = rng.choice(used_syms[col])
            b = rng.randrange(29)
            if a == b:
                continue

            idxs4 = set(affected4[col][a]) | set(affected4[col][b])
            idxs3 = set(affected3[col][a]) | set(affected3[col][b])
            idxs2 = set(affected2[col][a]) | set(affected2[col][b])
            old_part = (
                sum(log4.get(pt[i] + pt[i + 1] + pt[i + 2] + pt[i + 3], floor4) for i in idxs4)
                + 0.4 * sum(log3.get(pt[i] + pt[i + 1] + pt[i + 2], floor3) for i in idxs3)
                + 0.2 * sum(log2.get(pt[i] + pt[i + 1], floor2) for i in idxs2)
                + 0.05 * (col_counts[col][a] * log1[maps[col][a]] + col_counts[col][b] * log1[maps[col][b]])
            )

            ma, mb = maps[col][a], maps[col][b]
            maps[col][a], maps[col][b] = mb, ma
            occ_a = [i for i in range(col, N, 5) if tok_ids[i] == a]
            occ_b = [i for i in range(col, N, 5) if tok_ids[i] == b]
            for i in occ_a: pt[i] = mb
            for i in occ_b: pt[i] = ma

            new_part = (
                sum(log4.get(pt[i] + pt[i + 1] + pt[i + 2] + pt[i + 3], floor4) for i in idxs4)
                + 0.4 * sum(log3.get(pt[i] + pt[i + 1] + pt[i + 2], floor3) for i in idxs3)
                + 0.2 * sum(log2.get(pt[i] + pt[i + 1], floor2) for i in idxs2)
                + 0.05 * (col_counts[col][a] * log1[mb] + col_counts[col][b] * log1[ma])
            )
            delta = new_part - old_part
            if delta >= 0 or rng.random() < math.exp(delta / temp):
                cur_sc += delta
                if cur_sc > best_loc_sc:
                    best_loc_sc = cur_sc
                    best_loc_maps = [list(m) for m in maps]
            else:
                maps[col][a], maps[col][b] = ma, mb
                for i in occ_a: pt[i] = ma
                for i in occ_b: pt[i] = mb

        # Polish with word_dp_score + 4-gram hill-climbing!
        maps = [list(m) for m in best_loc_maps]
        pt_str = "".join("?" if tok_ids[i] == -1 else maps[cols[i]][tok_ids[i]] for i in range(N))
        def polish_score(s: str) -> float:
            s4 = sum(log4.get(s[i:i+4], floor4) for i in pos4)
            return s4 + 0.35 * word_dp_score(s, words)
        ps = polish_score(pt_str)
        improved = True
        while improved:
            improved = False
            for col in range(5):
                for a in used_syms[col]:
                    for b in range(29):
                        if a == b: continue
                        maps[col][a], maps[col][b] = maps[col][b], maps[col][a]
                        s2 = "".join("?" if tok_ids[i] == -1 else maps[cols[i]][tok_ids[i]] for i in range(N))
                        ps2 = polish_score(s2)
                        if ps2 > ps + 1e-6:
                            ps = ps2
                            pt_str = s2
                            improved = True
                        else:
                            maps[col][a], maps[col][b] = maps[col][b], maps[col][a]

        m4 = sum(log4.get(pt_str[i:i+4], floor4) for i in pos4) / len(pos4)
        print(f"Restart {restart:2d}: polish={ps:.1f} mean4={m4:.4f} | {pt_str[:90]}")
        if ps > best_global_sc:
            best_global_sc = ps
            best_global_maps = [list(m) for m in maps]

    pt = "".join("?" if tok_ids[i] == -1 else best_global_maps[cols[i]][tok_ids[i]] for i in range(N))
    m4 = sum(log4.get(pt[i:i+4], floor4) for i in pos4) / len(pos4)
    print(f"\n=== ULTRA BEST (polish={best_global_sc:.1f}, mean4={m4:.4f}) ===")
    for off in range(0, N, 85):
        print(f"  {off:3d}: {pt[off:off+85]}")


if __name__ == "__main__":
    main()
