"""Fast incremental solver for Wahid al-Molk (V=23, N=770) using exact 23-letter Romanized Persian pool."""

from __future__ import annotations

import json
import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
CORPORA = ROOT / "cache" / "corpora"

MESSAGES = {
    "paaa_rz201_19163_img082": [
        "telegrafat 61 25 28 26 be 48 46 43 21 25 49 ziarat malumast 45 26 22 46 25 61 bandeh beraie 25 48 46 68 62 25 68 49 47 44 25 62 mures 25 21 25 49 61 26 68 25 66 26 62 gardideh 22 46 25 66 25 21 64 43 28 43 65 21 26 bandeh 21 25 61 47 44 28 25 veertibat mostaghim 23 25 hazratachraf",
        "49 43 44 25 45 47 49 26 63 25 29 26 46 matlebchaat 44 25 65 25 23 henuz 26 27 46 21 25 49 47 nekardeh vaghtiham 48 25 61 21 25 44 21 49 43 22 46 48 26 29 Khaili 49 43 25 63 26 61 bachad Khodetan 25 68 25 44 28 25 26 27 46 21 25 49 befarmaid 49 43 25 63 25 61 62 25 61 25 63 62 omdehbastan 25 46 21 44 25 49 26 46 25 63 62 vegereftan 62 25 68 49 47 44 25 62 25 63 62 mostadeist",
        "behartartibi 49 47 21 25 44 47 21 64 25 28 46 bebandeh 23 26 61 26 63 25 44 47 21 25 22 49 25 44 46 25 yag 42 43 65 29 behbandeh 44 26 21 25 21 26 46 25 44 21 gouya Khialedadanham 44 26 21 25 61 25 44 21 49 47 61 68 25 63 43 29 25 47 49 25 44 48 46 25 44 injastgouya 42 61 43 27 61 25 49 47 pichnehade 64 26 68 25 61 25 62 48 46 25 61 26 28 26 46 Kardehast 44 43 49 61 26 46 tchohar",
    ],
    "paaa_rz201_19164_img055": [
        "44439 6426 444310 ziarat 6225 2746 6825 2146",
        "6825 4625 6125 bahazratachraf hamrah 6426 2568",
        "6343 2943 6548 4425 2143 294447 moteasef",
        "machghoul 2527 2125 492562 4625 6362 2549",
        "machkel braye 6225 6849 4744 2562 assasihazer",
        "2246 2664 254421 4947 616825 6343 2925",
        "4749 2544 4846 2544 2325 2621 642529 6426",
        "tchandnefar 6343 6526 2147 2147 272561 2326",
        "6226 612545 Kermanschah 4625 6148 2562 hasabolamr",
        "2326 6129 4744 4943 6226 6425 2746 2645 6425",
        "2846 marhameti 6443 6343 6529 2246 4348 6126",
        "2743 6825 612549 mostadihastem 4943 2746 2561",
        "2561 4525 6149 2547 254421 2527 4663 2562",
        "2562 4726 monazzeman 2326 6126 6325 4425 4421",
        "44435",
    ],
    "paaa_rz201_19162_img208": [
        "telgrafat 68 47 61 25 62 bevasateh 27 26 61 26 45 62 25 47 46 25 vemalum nebudan 68 25 49 47 44 26 46 telgrafat arznachodeh yagmahnimast 23 26 29 44 hastam",
        "tabatabai 63 29 25 49 23 65 29 23 26 46 25 49 ertabatKatbi telgrafi 21 25 61 47 49 braie 62 25 68 49 47 44 bicharte 63 62 26 27 46 29 25 29 vechenakhtan 46 43 48 65 49 25 62 Hazratachraf vesaer",
        "misael 48 65 22 46 47 21 46 muteasafaneh 25 29 49 25 44 46 25 hazer 44 25 22 46 26 21 26 25 44 21 dafalvaght 49 49 48 43 44 25 44 21 ekhtar 61 25 49 47 Kebebandeh 48 25 62 25 23 48 25 61 21 25 44 21",
        "rezaiatbakhch 44 47 63 62 Khubast hazratachraf 21 25 61 25 44 28 25 45 26 22 46 25 61 biavarid bandeh vetabatabai 46 25 49 bevezifeh 25 49 25 29 balkeh 48 25 61 47 bechevad 25 29 49 25 44 46 25 mizuyand 42 65 29 beghadrlozum 49 47 61 26 61 25 44 47 49 braie 49 43 26 49 49 25 62 ham 26 27 21 25 49 22 46 43 21 26 46",
    ],
    "paaa_rz201_19163_img040": [
        "21 25 61 68 25 49 47 44 26 46 telgraf mofassal 45 61 25 44 63 25 64 47 aghdam 22 46 43 21 26 46 46 25 61 62 22 46 26 46 netidjehchod bearz 49 47 61 26 63 25 44 25 49 25 68 63 43 65 26 27 46 25 63 21 25 45 63 43 65 63 mikhoram",
        "49 43 61 62 25 48 25 23 47 44 46 25 49 21 25 61 21 47 47 44 28 25 44 26 21 25 61 25 44 21 49 47 61 68 25 63 43 29 25 47 49 25 44 48 46 25 44 64 26 23 26 61 25 21 26 61 25 22 46 64 25 61 26 21 23 26 61 29 47 44 chodand befarmaied telgrafatra",
        "44 43 49 61 26 46 23 26 27 43 68 25 61 25 44 21 44 43 49 61 26 46 63 26 46",
    ],
}


def tokenize_line(line: str, split_concat: bool = False):
    out = []
    cur_ciph = []
    for p in line.split():
        if p.isdigit():
            if split_concat:
                if p in ("44439", "444310", "44435"):
                    out.append((True, ["44", "43"]))
                    out.append((False, p[4:]))
                else:
                    out.append((True, [p[i : i + 2] for i in range(0, len(p), 2)]))
            else:
                cur_ciph.append(p)
        else:
            if cur_ciph:
                out.append((True, cur_ciph))
                cur_ciph = []
            out.append((False, p))
    if cur_ciph:
        out.append((True, cur_ciph))
    return out


def main() -> None:
    d4 = json.loads((CORPORA / "ngrams" / "fa_rom_4gram.json").read_text(encoding="utf-8"))
    log4, floor4 = d4["probs"], d4["floor_log10"]
    d3 = json.loads((CORPORA / "ngrams" / "fa_rom_3gram.json").read_text(encoding="utf-8"))
    log3, floor3 = d3["probs"], d3["floor_log10"]

    words = {}
    for line in (CORPORA / "wordlists" / "fa_rom_words.txt").read_text(encoding="utf-8").splitlines():
        w, cnt = line.split("\t")
        words[w] = int(cnt)
    bg_cnt = Counter()
    for w, cnt in list(words.items())[:15000]:
        for i in range(len(w) - 1):
            bg_cnt[w[i : i + 2]] += cnt
    bg_tot = sum(bg_cnt.values())
    log2 = {k: math.log10(v / bg_tot) for k, v in bg_cnt.items()}
    floor2 = math.log10(0.01 / bg_tot)

    # Concatenate all cipher spans with '#' boundary markers so we can do fast incremental scoring!
    spans = []
    all_toks = []
    for mid, lines in MESSAGES.items():
        split_concat = (mid == "paaa_rz201_19164_img055")
        for line in lines:
            for is_c, val in tokenize_line(line, split_concat=split_concat):
                if is_c:
                    spans.append(val)
                    all_toks.extend(val)

    vocab = sorted(set(all_toks))
    V = len(vocab)
    v_idx = {t: i for i, t in enumerate(vocab)}

    # Build flat stream with -1 at boundaries
    stream = []
    for sp in spans:
        stream.extend(v_idx[t] for t in sp)
        stream.append(-1)
    N = len(stream)

    pos4 = [i for i in range(N - 3) if -1 not in stream[i : i + 4]]
    pos3 = [i for i in range(N - 2) if -1 not in stream[i : i + 3]]
    pos2 = [i for i in range(N - 1) if -1 not in stream[i : i + 2]]

    aff4 = [[] for _ in range(V)]
    for i in pos4:
        for s in set(stream[i : i + 4]):
            aff4[s].append(i)
    aff3 = [[] for _ in range(V)]
    for i in pos3:
        for s in set(stream[i : i + 3]):
            aff3[s].append(i)
    aff2 = [[] for _ in range(V)]
    for i in pos2:
        for s in set(stream[i : i + 2]):
            aff2[s].append(i)
    occ = [[i for i, x in enumerate(stream) if x == s] for s in range(V)]

    # Exact 23-letter alphabet from Wahid al-Molk inline clear words!
    # Plus check `q`? No, clear text uses `gh`/`k` and has exact V=23!
    plain_23 = list("aehtrbmidnslfcgozkuvyjp")
    # Also boost vowels-adjacent-to-consonants & Persian common words
    # Note: let's also penalize 3 consecutive identical letters or impossible 4-consonant runs slightly? No, 4-gram handles it!

    rng = random.Random(2026)
    freq_rank = [v_idx[t] for t, _ in Counter(all_toks).most_common()]
    best_sc = -1e18
    best_m = None

    for restart in range(40):
        m = [""] * V
        if restart == 0:
            for ci, ch in zip(freq_rank, plain_23):
                m[ci] = ch
        else:
            p2 = list(plain_23)
            rng.shuffle(p2)
            m = p2
        pt = ["#" if x == -1 else m[x] for x in stream]
        cur = (
            sum(log4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], floor4) for i in pos4)
            + 0.4 * sum(log3.get(pt[i]+pt[i+1]+pt[i+2], floor3) for i in pos3)
            + 0.2 * sum(log2.get(pt[i]+pt[i+1], floor2) for i in pos2)
        )
        best_loc_sc = cur
        best_loc_m = list(m)
        steps = 40000
        for st in range(steps):
            temp = max(0.03, 5.0 * ((1.0 - st / steps) ** 1.5))
            a, b = rng.sample(range(V), 2)
            i4 = set(aff4[a]) | set(aff4[b])
            i3 = set(aff3[a]) | set(aff3[b])
            i2 = set(aff2[a]) | set(aff2[b])
            old = (
                sum(log4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], floor4) for i in i4)
                + 0.4 * sum(log3.get(pt[i]+pt[i+1]+pt[i+2], floor3) for i in i3)
                + 0.2 * sum(log2.get(pt[i]+pt[i+1], floor2) for i in i2)
            )
            ma, mb = m[a], m[b]
            m[a], m[b] = mb, ma
            for pos in occ[a]: pt[pos] = mb
            for pos in occ[b]: pt[pos] = ma
            new = (
                sum(log4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], floor4) for i in i4)
                + 0.4 * sum(log3.get(pt[i]+pt[i+1]+pt[i+2], floor3) for i in i3)
                + 0.2 * sum(log2.get(pt[i]+pt[i+1], floor2) for i in i2)
            )
            d = new - old
            if d >= 0 or rng.random() < math.exp(d / temp):
                cur += d
                if cur > best_loc_sc:
                    best_loc_sc, best_loc_m = cur, list(m)
            else:
                m[a], m[b] = ma, mb
                for pos in occ[a]: pt[pos] = ma
                for pos in occ[b]: pt[pos] = mb
        if best_loc_sc > best_sc:
            best_sc = best_loc_sc
            best_m = best_loc_m
        if restart % 5 == 0 or best_loc_sc == best_sc:
            kmap = dict(zip(vocab, best_loc_m))
            sample = " | ".join("".join(kmap[t] for t in sp) for sp in spans[:8])
            print(f"r={restart:2d} sc={best_loc_sc:.1f} | {sample}")

    kmap = dict(zip(vocab, best_m))
    print("\n=== BEST KEY MAPPING ===")
    for tok in vocab:
        print(f"  {tok} -> {kmap[tok]}")
    print("\n=== DECODED TEXTS ===")
    for mid, lines in MESSAGES.items():
        print(f"\n--- {mid} ---")
        split_concat = (mid == "paaa_rz201_19164_img055")
        for line in lines:
            items = tokenize_line(line, split_concat=split_concat)
            rendered = []
            for is_c, val in items:
                if is_c:
                    rendered.append("[" + "".join(kmap[t] for t in val) + "]")
                else:
                    rendered.append(val)
            print("  " + " ".join(rendered))


if __name__ == "__main__":
    main()
