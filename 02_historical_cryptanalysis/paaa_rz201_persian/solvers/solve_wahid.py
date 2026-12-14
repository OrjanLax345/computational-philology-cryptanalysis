"""Crack the shared-key Wahid al-Molk Persian figure code series (4 telegrams, N=771, V=23)."""

from __future__ import annotations

import json
import math
import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
PROBES = ROOT / "cache" / "probes" / "shortlisted"
CORPORA = ROOT / "cache" / "corpora"

# Exact line-by-line mixed clear + cipher spans from the 4 Wahid al-Molk messages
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


def tokenize_line(line: str, split_concat: bool = False) -> list[tuple[bool, list[str] | str]]:
    """Return list of (is_cipher, token_list_or_clear_word)."""
    out = []
    # Keep runs of spaced 2-digit tokens together as one cipher block (separated by clear words!)
    parts = line.split()
    cur_ciph = []
    for p in parts:
        if p.isdigit():
            if split_concat:
                # 44439 -> 44 43 + clear '9'; 444310 -> 44 43 + clear '10'; 44435 -> 44 43 + clear '5'
                if p in ("44439", "444310", "44435"):
                    out.append((True, ["44", "43"]))
                    out.append((False, p[4:]))
                else:
                    # even length 2-digit chunks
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

    # Also build fa_rom 2-gram & word set from fa_rom_words.txt
    words = {}
    for line in (CORPORA / "wordlists" / "fa_rom_words.txt").read_text(encoding="utf-8").splitlines():
        w, cnt = line.split("\t")
        words[w] = int(cnt)
    top_words = {w for w, c in words.items() if len(w) >= 2 and c >= 200}

    # Build 2-gram log10 probs from fa_rom_words weighted by count
    bg_cnt = Counter()
    ug_cnt = Counter()
    for w, cnt in list(words.items())[:15000]:
        for c in w:
            ug_cnt[c] += cnt
        for i in range(len(w) - 1):
            bg_cnt[w[i : i + 2]] += cnt
    bg_tot = sum(bg_cnt.values())
    log2 = {k: math.log10(v / bg_tot) for k, v in bg_cnt.items()}
    floor2 = math.log10(0.01 / bg_tot)

    # Extract all cipher spans across the 4 messages
    spans = []
    all_toks = []
    for mid, lines in MESSAGES.items():
        split_concat = (mid == "paaa_rz201_19164_img055")
        for line in lines:
            items = tokenize_line(line, split_concat=split_concat)
            for idx, (is_c, val) in enumerate(items):
                if is_c:
                    left_clear = items[idx - 1][1] if idx > 0 and not items[idx - 1][0] else ""
                    right_clear = items[idx + 1][1] if idx + 1 < len(items) and not items[idx + 1][0] else ""
                    spans.append((mid, val, left_clear, right_clear))
                    all_toks.extend(val)

    vocab = sorted(set(all_toks))
    print(f"Total tokens={len(all_toks)}, V={len(vocab)}: {vocab}")
    print("Frequencies:", Counter(all_toks).most_common())

    # Notice: Persian Romanized alphabet (French-style, no w/x/q or merged!)
    # Let's see which letters appear in the inline clear words of Wahid al-Molk!
    clear_chars = Counter()
    for mid, lines in MESSAGES.items():
        for line in lines:
            for w in line.split():
                if not w.isdigit():
                    for c in w.lower():
                        clear_chars[c] += 1
    print("Inline clear word chars:", sorted(clear_chars.items(), key=lambda x: -x[1]))

    # Candidate plaintext letters (26 letters a-z, sorted by Persian frequency; 23 cipher tokens -> subset of 26!)
    # Wait: in French-style Romanized Persian:
    # a, e, i, o, u, b, p, t, s, j/dj, ch/tch, h, kh, d, r, z, g/gh, f, q/k, l, m, n, v, y
    # Notice clear text uses: a, e, i, o, u, b, c, d, f, g, h, k, l, m, n, p, r, s, t, v, y, z (22 letters! + q/j/ch?)
    plain_pool = list("aeinrstdmhobukzgyvlfpqcjxw")

    # Convert spans to id lists
    v_idx = {t: i for i, t in enumerate(vocab)}
    span_ids = [[v_idx[t] for t in s[1]] for s in spans]

    # Also score word hits for img055 (where each cipher block is a single word!) and short <=6-char spans!
    short_spans = [idx for idx, s in enumerate(spans) if len(s[1]) <= 6 or s[0] == "paaa_rz201_19164_img055"]

    def eval_map(m: list[str]) -> float:
        tot = 0.0
        for s_idx, ids in enumerate(span_ids):
            w = "".join(m[i] for i in ids)
            L = len(w)
            if L >= 4:
                tot += sum(log4.get(w[i : i + 4], floor4) for i in range(L - 3))
            if L >= 3:
                tot += 0.5 * sum(log3.get(w[i : i + 3], floor3) for i in range(L - 2))
            if L >= 2:
                tot += 0.25 * sum(log2.get(w[i : i + 2], floor2) for i in range(L - 1))
            if s_idx in short_spans and w in top_words:
                tot += 2.5 * L
        return tot

    rng = random.Random(2026)
    best_sc = -1e18
    best_m = None
    freq_rank = [v_idx[t] for t, _ in Counter(all_toks).most_common()]

    for restart in range(30):
        pool = list(plain_pool)
        if restart == 0:
            m = [""] * len(vocab)
            for ci, ch in zip(freq_rank, pool):
                m[ci] = ch
        else:
            rng.shuffle(pool)
            m = pool[: len(vocab)]
        unused = [c for c in plain_pool if c not in m]

        cur = eval_map(m)
        steps = 15000
        for st in range(steps):
            temp = max(0.05, 5.0 * ((1.0 - st / steps) ** 1.5))
            if rng.random() < 0.8 or not unused:
                a, b = rng.sample(range(len(vocab)), 2)
                m[a], m[b] = m[b], m[a]
                ns = eval_map(m)
                if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                    cur = ns
                else:
                    m[a], m[b] = m[b], m[a]
            else:
                a = rng.randrange(len(vocab))
                u_i = rng.randrange(len(unused))
                old_c, new_c = m[a], unused[u_i]
                m[a], unused[u_i] = new_c, old_c
                ns = eval_map(m)
                if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                    cur = ns
                else:
                    m[a], unused[u_i] = old_c, new_c
        if cur > best_sc:
            best_sc = cur
            best_m = list(m)
        print(f"Restart {restart:2d}: sc={cur:.1f}")

    print("\n=== BEST KEY MAPPING ===")
    for tok, ch in sorted(zip(vocab, best_m)):
        print(f"  {tok} -> {ch}", end="  ")
        if int(tok) % 10 == 9:
            print()
    print("\n\n=== DECODED TEXTS ===")
    kmap = dict(zip(vocab, best_m))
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
