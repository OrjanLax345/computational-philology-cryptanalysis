"""Deep SA solver for ww1_shd_19150207_no889 using 2/3/4-grams + German word matches."""

from __future__ import annotations

import json
import math
import random
import unicodedata
import re
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM4_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"
NGRAM3_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_3gram.json"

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


def expand_groups(groups: list[str], ellipsis_len: int = 3) -> list[str]:
    tokens: list[str] = []
    for g in groups:
        i = 0
        while i < len(g):
            if g[i : i + 3] == "[…]":
                tokens.extend(["?"] * ellipsis_len)
                i += 3
            elif g[i : i + 4] == "[..]":
                tokens.extend(["?"] * 2)
                i += 4
            else:
                tokens.append(g[i])
                i += 1
    return tokens


def main() -> None:
    d4 = json.loads(NGRAM4_PATH.read_text(encoding="utf-8"))
    log4, floor4 = d4["log10_probs"], d4["floor_log10_prob"]
    d3 = json.loads(NGRAM3_PATH.read_text(encoding="utf-8"))
    log3, floor3 = d3["log10_probs"], d3["floor_log10_prob"]

    # Build 2-gram log10 probs from raw German corpus (with umlauts)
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

    # Unigram log probs
    ug_cnt = Counter(clean_chars)
    ug_tot = sum(ug_cnt.values())
    log1 = {c: math.log10((ug_cnt.get(c, 0) + 0.5) / ug_tot) for c in ALPHA_LOW}

    tokens = expand_groups(GROUPS, 3)
    N = len(tokens)
    pos4 = [i for i in range(N - 3) if "?" not in tokens[i : i + 4]]
    pos3 = [i for i in range(N - 2) if "?" not in tokens[i : i + 3]]
    pos2 = [i for i in range(N - 1) if "?" not in tokens[i : i + 2]]

    c_idx = {c: i for i, c in enumerate(ALPHA)}
    tok_ids = [-1 if t == "?" else c_idx[t] for t in tokens]
    cols = [i % 5 for i in range(N)]

    # Pre-index positions affected by (col, sym_id) for FAST incremental or local scoring!
    # Actually let's measure speed: full eval on 350 items takes ~120 us in Python.
    # Let's index positions per (col, sym_id) for 20x faster incremental scoring!
    affected4 = [[[] for _ in range(29)] for _ in range(5)]
    for i in pos4:
        seen = set()
        for k in range(4):
            key = (cols[i + k], tok_ids[i + k])
            if key not in seen:
                seen.add(key)
                affected4[key[0]][key[1]].append(i)

    affected3 = [[[] for _ in range(29)] for _ in range(5)]
    for i in pos3:
        seen = set()
        for k in range(3):
            key = (cols[i + k], tok_ids[i + k])
            if key not in seen:
                seen.add(key)
                affected3[key[0]][key[1]].append(i)

    affected2 = [[[] for _ in range(29)] for _ in range(5)]
    for i in pos2:
        seen = set()
        for k in range(2):
            key = (cols[i + k], tok_ids[i + k])
            if key not in seen:
                seen.add(key)
                affected2[key[0]][key[1]].append(i)

    de_freq_order = list("enisratdhulcgmobwfkzvüpäjöyqx")
    init_maps = []
    col_counts = []
    for col in range(5):
        cnt = Counter(tok_ids[i] for i in range(col, N, 5) if tok_ids[i] != -1)
        col_counts.append(cnt)
        ranked = [ci for ci, _ in cnt.most_common()] + [ci for ci in range(29) if ci not in cnt]
        m = [""] * 29
        for r, ch in zip(ranked, de_freq_order):
            m[r] = ch
        init_maps.append(m)

    # Which symbols actually occur in each column?
    used_syms = [[ci for ci in range(29) if col_counts[col].get(ci, 0) > 0] for col in range(5)]

    def full_score(maps):
        pt = ["?" if tok_ids[i] == -1 else maps[cols[i]][tok_ids[i]] for i in range(N)]
        s4 = sum(log4.get(pt[i] + pt[i + 1] + pt[i + 2] + pt[i + 3], floor4) for i in pos4)
        s3 = sum(log3.get(pt[i] + pt[i + 1] + pt[i + 2], floor3) for i in pos3)
        s2 = sum(log2.get(pt[i] + pt[i + 1], floor2) for i in pos2)
        s1 = sum(log1[pt[i]] for i in range(N) if tok_ids[i] != -1)
        return s4 + 0.4 * s3 + 0.2 * s2 + 0.05 * s1

    rng = random.Random(2026)
    best_global_sc = -1e18
    best_global_maps = None

    for restart in range(24):
        maps = [list(m) for m in init_maps]
        if restart > 0:
            for col in range(5):
                if restart % 3 == 1:
                    rng.shuffle(maps[col])
                else:
                    for _ in range(12):
                        a, b = rng.sample(range(29), 2)
                        maps[col][a], maps[col][b] = maps[col][b], maps[col][a]

        pt = ["?" if tok_ids[i] == -1 else maps[cols[i]][tok_ids[i]] for i in range(N)]
        cur_sc = full_score(maps)
        best_local_sc = cur_sc
        best_local_maps = [list(m) for m in maps]

        steps = 40000
        for step in range(steps):
            temp = max(0.05, 8.0 * ((1.0 - step / steps) ** 1.5))
            col = rng.randrange(5)
            # Pick at least one used symbol in that column
            a = rng.choice(used_syms[col])
            b = rng.randrange(29)
            if a == b:
                continue

            # Incremental delta!
            idxs4 = set(affected4[col][a]) | set(affected4[col][b])
            idxs3 = set(affected3[col][a]) | set(affected3[col][b])
            idxs2 = set(affected2[col][a]) | set(affected2[col][b])

            old_part = (
                sum(log4.get(pt[i] + pt[i + 1] + pt[i + 2] + pt[i + 3], floor4) for i in idxs4)
                + 0.4 * sum(log3.get(pt[i] + pt[i + 1] + pt[i + 2], floor3) for i in idxs3)
                + 0.2 * sum(log2.get(pt[i] + pt[i + 1], floor2) for i in idxs2)
                + 0.05 * (
                    col_counts[col][a] * log1[maps[col][a]]
                    + col_counts[col][b] * log1[maps[col][b]]
                )
            )

            # Apply swap
            ma, mb = maps[col][a], maps[col][b]
            maps[col][a], maps[col][b] = mb, ma
            # Update pt at occurrences
            occ_a = [i for i in range(col, N, 5) if tok_ids[i] == a]
            occ_b = [i for i in range(col, N, 5) if tok_ids[i] == b]
            for i in occ_a:
                pt[i] = mb
            for i in occ_b:
                pt[i] = ma

            new_part = (
                sum(log4.get(pt[i] + pt[i + 1] + pt[i + 2] + pt[i + 3], floor4) for i in idxs4)
                + 0.4 * sum(log3.get(pt[i] + pt[i + 1] + pt[i + 2], floor3) for i in idxs3)
                + 0.2 * sum(log2.get(pt[i] + pt[i + 1], floor2) for i in idxs2)
                + 0.05 * (
                    col_counts[col][a] * log1[mb]
                    + col_counts[col][b] * log1[ma]
                )
            )

            delta = new_part - old_part
            if delta >= 0 or rng.random() < math.exp(delta / temp):
                cur_sc += delta
                if cur_sc > best_local_sc:
                    best_local_sc = cur_sc
                    best_local_maps = [list(m) for m in maps]
            else:
                maps[col][a], maps[col][b] = ma, mb
                for i in occ_a:
                    pt[i] = ma
                for i in occ_b:
                    pt[i] = mb

        if best_local_sc > best_global_sc:
            best_global_sc = best_local_sc
            best_global_maps = best_local_maps
        pt_loc = "".join("?" if tok_ids[i] == -1 else best_local_maps[cols[i]][tok_ids[i]] for i in range(N))
        s4_mean = sum(log4.get(pt_loc[i:i+4], floor4) for i in pos4) / len(pos4)
        print(f"Restart {restart:2d}: score={best_local_sc:.1f} mean4={s4_mean:.3f} | {pt_loc[:90]}")

    pt = "".join("?" if tok_ids[i] == -1 else best_global_maps[cols[i]][tok_ids[i]] for i in range(N))
    s4_mean = sum(log4.get(pt[i:i+4], floor4) for i in pos4) / len(pos4)
    print(f"\n=== BEST OVERALL (mean4={s4_mean:.4f}) ===")
    for off in range(0, N, 85):
        print(f"  {off:3d}: {pt[off:off+85]}")
    print("\n=== COLUMN MAPPINGS (Cipher -> Plain) ===")
    for col in range(5):
        pairs = " ".join(f"{ALPHA[ci]}->{best_global_maps[col][ci]}" for ci in range(29) if col_counts[col][ci] > 0)
        print(f"Col {col}: {pairs}")

    out_path = ROOT / "solvers" / "no889_best.json"
    out_path.write_text(json.dumps({
        "mean4": s4_mean,
        "plaintext": pt,
        "maps": [dict(zip(ALPHA, m)) for m in best_global_maps],
    }, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
