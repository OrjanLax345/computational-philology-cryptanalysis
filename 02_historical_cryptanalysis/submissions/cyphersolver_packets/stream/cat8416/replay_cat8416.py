#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for Le Figaro BMA notice #8416 (1890-05-07).

Reproduces every reported statistic across the visually inspected 1887-1890
MIG/BMA corpus subset (94 notices: 24 BMA, 11 pure-digit MIG, 59 mixed MIG),
including digit distributions, run-length grammars, transition counts,
pure-digit cipher negative checks, BMA 1889-1890 weekday cadence, and a seeded
50,000-trial Monte Carlo significance test of unimodality and 1...1 framing.

No plaintext break is claimed for the numeric payload {1, 5, 9}; verdict is
TRAFFIC_CARD_ONLY with structural characterization.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import collections
import datetime
import itertools
import json
import math
import random
import re
from typing import Any

TARGET_ID = 8416
TARGET_DATE = "1890-05-07"
TARGET_RAW_INK = "B. M. A. — 3.1111.99999.111.9999.1111. G."
TARGET_BODY = "3.1111.99999.111.9999.1111."
TARGET_GROUPS = ["1111", "99999", "111", "9999", "1111"]
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALPHA24 = "ABCDEFGHIKLMNOPQRSTUWXYZ"
MC_SEED = 20261224
MC_TRIALS = 50000

# French letter frequency reference (%) for exploratory chi-squared ranking.
FR_FREQ = {
    "E": 14.7, "A": 7.6, "I": 7.5, "S": 7.9, "N": 7.1, "R": 6.6, "T": 7.2,
    "O": 5.4, "L": 5.5, "U": 6.3, "D": 3.7, "C": 3.3, "M": 3.0, "P": 2.5,
    "V": 1.6, "Q": 1.4, "F": 1.1, "B": 0.9, "G": 0.9, "H": 0.7, "J": 0.5,
    "X": 0.4, "Y": 0.3, "Z": 0.1, "K": 0.05, "W": 0.05,
}

# Visually transcribed corpus subset from Didier Muller's Le Figaro archive scans.
# Format: (date, tag, header, raw_body, signature, subset)
CORPUS: list[tuple[str, str, str, str, str, str]] = [
    # All 24 catalogued BMA notices (1889-11-13 through 1890-05-07)
    ("1889-11-13", "bma01", "B. M. A.", "3. Parfait. 1111.55.1111.", "G.", "BMA_ALL"),
    ("1889-11-20", "bma02", "B. M. A.", "3.1111.555 1111. Illusion 11.", "G.", "BMA_ALL"),
    ("1889-11-28", "bma03", "B. M. A.", "3.1111 55 Vaillance 1111.", "G.", "BMA_ALL"),
    ("1889-12-04", "bma04", "B. M. A.", "3.1111 555 souvenirs, espoirs. 11.", "G.", "BMA_ALL"),
    ("1889-12-11", "bma05", "B. M. A.", "3.11155. Pensée constante. 11.", "G.", "BMA_ALL"),
    ("1889-12-18", "bma06", "B. M. A.", "3. oui. 111.55. Communion en tout.11.", "G.", "BMA_ALL"),
    ("1889-12-25", "bma07", "B. M. A.", "3.111551 souvenirs et pensées.111.", "G.", "BMA_ALL"),
    ("1889-12-31", "bma08", "B. M. A.", "Avant 3 j'envoie 1 p. nouv. an.", "G.", "BMA_ALL"),
    ("1890-01-02", "cat8401", "B. M. A.", "3111155 1 for ever 555111.", "G.", "BMA_ALL"),
    ("1890-01-09", "cat8402", "B. M. A.", "3. 11 compris 711551111555111.", "G.", "BMA_ALL"),
    ("1890-01-16", "cat8403", "B. M. A.", "3.111155 illusion 55 111111.", "G.", "BMA_ALL"),
    ("1890-01-22", "cat8404", "B. M. A.", "3.111 Inquiet santé 555 1111.1111.", "G.", "BMA_ALL"),
    ("1890-01-29", "cat8405", "B M A.", "311115 même soif 5551111.", "G.", "BMA_ALL"),
    ("1890-02-05", "cat8406", "B.M.A.", "3111155.oui 5 beaucoup 5 et beaucoup 111.", "G.", "BMA_ALL"),
    ("1890-02-20", "cat8407", "B. M. A.", "3.111,555 et même 9.55111111.", "G.", "BMA_ALL"),
    ("1890-02-26", "cat8408", "B.M.A.", "3,1115 oui 955.111. Illusion 11.", "G.", "BMA_ALL"),
    ("1890-03-05", "cat8409", "B. M. A.", "3.1111. Vraiment 9.551111111", "G.", "BMA_ALL"),
    ("1890-03-12", "cat8410", "B. M. A.", "3.11111.55 999.555.111111.", "G.", "BMA_ALL"),
    ("1890-03-19", "cat8411", "B. M. A.", "3.111 55 99999.555. 111111111,", "G.", "BMA_ALL"),
    ("1890-03-26", "cat8412", "B. M. A.", "S. 11111 99999 11111111111.", "G.", "BMA_ALL"),
    ("1890-04-02", "cat8413", "B. M. A.", "3.11. 9oui99 Communion 11199111:", "G.", "BMA_ALL"),
    ("1890-04-23", "cat8414", "B. M. A.", "3.111.55.999.5555. similitude. 1111.", "G.", "BMA_ALL"),
    ("1890-04-30", "cat8415", "B. M. A.", "3.1111. oui 99. 55. 1111. Illusion 1.", "G.", "BMA_ALL"),
    ("1890-05-07", "cat8416", "B. M. A.", "3.1111.99999.111.9999.1111.", "G.", "BMA_ALL"),
    # 11 pure-digit MIG notices (visually verified at 2x)
    ("1887-10-14", "mig_871014", "MIG.", "3.111111555511111111", "NO.", "MIG_PURE"),
    ("1887-12-01", "mig_871201", "MIG.", "3.11111.55.1111155111.", "NO.", "MIG_PURE"),
    ("1887-12-08", "mig_871208", "MIG.", "3.111111.555.111111111.", "NO.", "MIG_PURE"),
    ("1887-12-29", "mig_871229", "MIG.", "3.11111.555.99.555.1111.", "NO.", "MIG_PURE"),
    ("1888-01-05", "mig_880105", "MIG.", "3.11111.995555.11111111111.", "NO.", "MIG_PURE"),
    ("1888-03-19", "mig_880319", "MIG.", "3.1111.555.111.999.55.1111.", "NO.", "MIG_PURE"),
    ("1888-03-29", "mig_880329", "MIG.", "3.1111.9999.5555.111111111.", "NO.", "MIG_PURE"),
    ("1888-04-05", "mig_880405", "MIG.", "3.11111,999999,111111,", "NO.", "MIG_PURE"),
    ("1889-01-04", "mig_890104", "MIG.", "3.1111 55.9.555.1111.", "NO.", "MIG_PURE"),
    ("1889-01-11", "mig_890111", "MIG.", "3.111.55.9999.551111.", "NO.", "MIG_PURE"),
    ("1889-07-23", "mig_890723", "MIG.", "999 11111 99999 11111.", "NO.", "MIG_PURE"),
    # 59 key mixed MIG notices (transition from Reç. let. -> 3 and context diagnostics)
    ("1887-05-29", "mig_870529", "MIG.", "Nouveau merci pour lettre. 114511.", "NO.", "MIG_MIX"),
    ("1887-06-01", "mig_870601", "MIG.", "Reçu lettre. Courage! 1115111.", "NO.", "MIG_MIX"),
    ("1887-06-02", "mig_870602", "MIG.", "Reçu deux fois. 11145111.", "NO.", "MIG_MIX"),
    ("1887-06-06", "mig_870606", "MIG.", "Reç. lettre. Espoir confiance! 11.", "NO.", "MIG_MIX"),
    ("1887-06-09", "mig_870609", "MIG.", "Reçu lettre. Merci. Bientôt. 1151.", "NO.", "MIG_MIX"),
    ("1887-06-12", "mig_870612", "MIG.", "Reçu let. Merci, 111. Bientôt 5.", "NO.", "MIG_MIX"),
    ("1887-06-15", "mig_870615", "MIG.", "Reç. lettre. 951111. For ever.", "NO.", "MIG_MIX"),
    ("1887-06-18", "mig_870618", "MIG.", "Reçu let. Bientôt. 1115.", "NO.", "MIG_MIX"),
    ("1887-06-22", "mig_870622", "MIG.", "Merci pour tout. 111111.", "NO.", "MIG_MIX"),
    ("1887-06-23", "mig_870623", "MIG.", "Reçu let. grand merci. 1115111.", "NO.", "MIG_MIX"),
    ("1887-06-26", "mig_870626", "MIG.", "Reçu let. Merci! 11511 for ever.", "NO.", "MIG_MIX"),
    ("1887-06-28", "mig_870628", "MIG.", "Reçu let. 111 for ever. 5511.", "NO.", "MIG_MIX"),
    ("1887-07-01", "mig_870701", "MIG.", "Reç. let. grand merci. 1155111.", "NO.", "MIG_MIX"),
    ("1887-07-02", "mig_870702", "MIG.", "Lu après avis. Sois tranquille. 11151.", "NO.", "MIG_MIX"),
    ("1887-07-05", "mig_870705", "MIG.", "Rec. let. 111. Bientôt 555. for ever 111.", "NO.", "MIG_MIX"),
    ("1887-07-08", "mig_870708", "MIG.", "Rec. let. 1155511. Gaie 111.", "NO.", "MIG_MIX"),
    ("1887-07-10", "mig_870710", "MIG.", "Rec. let. 555. je le veux. 1111. Tien.", "NO.", "MIG_MIX"),
    ("1887-07-13", "mig_870713", "MIG.", "Req. let. 1111. Bientôt. 555. 11 for ever.", "NO.", "MIG_MIX"),
    ("1887-07-16", "mig_870716", "MIG.", "111. Reç. let. 11 555. 99 5111.", "NO.", "MIG_MIX"),
    ("1887-07-20", "mig_870720", "MIG.", "31111. 59955. 11111. for ever.", "NO.", "MIG_MIX"),
    ("1887-07-23", "mig_870723", "MIG.", "31111. 99555. 111. Illusion.", "NO.", "MIG_MIX"),
    ("1887-07-26", "mig_870726", "MIG.", "113 merci 1199. 11111551.", "NO.", "MIG_MIX"),
    ("1887-07-28", "mig_870728", "MIG.", "131. Aujourd'hui! 111111.", "NO.", "MIG_MIX"),
    ("1887-10-10", "mig_871010", "MIG.", "Rec. let. 1111115551111 Bientôt", "NO.", "MIG_MIX"),
    ("1887-10-18", "mig_871018", "MIG.", "3.11111.555.111. Revoir.", "NO.", "MIG_MIX"),
    ("1887-12-15", "mig_871215", "MIG.", "3.11111.5555.111111. for ever.", "NO.", "MIG_MIX"),
    ("1887-12-22", "mig_871222", "MIG.", "3.1111. Oui. merci. 11555.9.55111.", "NO.", "MIG_MIX"),
    ("1887-12-25", "mig_871225", "MIG.", "3.111. Tu comprendras musicien.55.111.", "NO.", "MIG_MIX"),
    ("1888-01-18", "mig_880118", "MIG.", "991111.guéris.11155599911111", "NO.", "MIG_MIX"),
    ("1888-01-28", "mig_880128", "MIG.", "Je souffre avec toi. 5555.1111.", "NO.", "MIG_MIX"),
    ("1888-02-02", "mig_880202", "MIG.", "Espacerai lettr. p. prudence.111.555111.", "NO.", "MIG_MIX"),
    ("1888-09-04", "mig_880904", "MIG.", "Reste d'âme avec toi. 111191.", "NO.", "MIG_MIX"),
    ("1888-09-11", "mig_880911", "MIG.", "Toujours gaie et heureuse. 111991.", "NO.", "MIG_MIX"),
    ("1888-09-19", "mig_880919", "MIG.", "Souvenirs, espoirs, devise.11119911111.", "NO.", "MIG_MIX"),
    ("1888-11-06", "mig_881106", "MIG.", "Tout moi dit 1. Pensée suit. Illusion. 1155.", "NO.", "MIG_MIX"),
    ("1888-11-26", "mig_881126", "MIG.", "Serai très calme. 5555 11111.555", "NO.", "MIG_MIX"),
    ("1888-11-30", "mig_881130", "MIG.", "3. J'obéirai. 16. Brûle tout. 11111.", "NO.", "MIG_MIX"),
    ("1888-12-02", "mig_881202", "MIG.", "3. Obéi. 1. fini. 5. Espace 2. 6. 111.", "NO.", "MIG_MIX"),
    ("1888-12-14", "mig_881214", "MIG.", "3 3.1.5 tout terminé. Souris. 5.11.", "NO.", "MIG_MIX"),
    ("1889-01-01", "mig_890101", "MIG.", "3.111.555.9.555. Similitude 1.", "NO.", "MIG_MIX"),
    ("1889-02-28", "mig_890228", "MIG.", "Oh! oui similit.11 Désirs.à toi for ev. 1751", "NO.", "MIG_MIX"),
    ("1889-03-02", "mig_890302", "MIG.", "1.9 possible n'est-ce pas? 15111.5591.", "NO.", "MIG_MIX"),
    ("1889-03-05", "mig_890305", "MIG.", "Pas enco. certitu. mais doux esp. 9.1151.", "NO.", "MIG_MIX"),
    ("1889-03-09", "mig_890309", "MIG.", "Esper 9 malgré tout. 551111991111.", "NO.", "MIG_MIX"),
    ("1889-03-28", "mig_890328", "MIG.", "4 pas te voir le 5.mais 5 11.tu auras lig.151", "NO.", "MIG_MIX"),
    ("1889-04-06", "mig_890406", "MIG.", "1 merci 1155 sourire constant 9111.", "NO.", "MIG_MIX"),
    ("1889-04-11", "mig_890411", "MIG.", "besoin envoyer 2. rien grave mais avis utile adresser où? sois pas inquiet 1151911", "NO.", "MIG_MIX"),
    ("1889-04-12", "mig_890412", "MIG.", "32 personnel double envelop. 1155991.", "NO.", "MIG_MIX"),
    ("1889-04-14", "mig_890414", "MIG.", "3. rien à redouter. 1155999.551.", "NO.", "MIG_MIX"),
    ("1889-04-18", "mig_890418", "MIG.", "1559999991111. Souris. 111.", "NO.", "MIG_MIX"),
    ("1889-04-25", "mig_890425", "MIG.", "Désirs espoirs 11511 99 11 55 111 911111", "NO.", "MIG_MIX"),
    ("1889-04-27", "mig_890427", "MIG.", "Suis toute près toi âme 11 9 réalité 1151", "NO.", "MIG_MIX"),
    ("1889-06-19", "mig_890619", "MIG.", "Provision reçue. 11111111.", "NO.", "MIG_MIX"),
    ("1889-07-06a", "mig_890706a", "MIG.", "11591 espoirs. 11911 communion 1191511.", "NO.", "MIG_MIX"),
    ("1889-07-06b", "mig_890706b", "MIG.", "113499 désespoir pari 11.", "NO.", "MIG_MIX"),
    ("1889-07-07", "mig_890707", "MIG.", "? se méfier de + 111155599111,", "NO.", "MIG_MIX"),
    ("1889-07-13", "mig_890713", "MIG.", "Pui je t'envo. 2? quel jour ? pa.grav.util.1159.", "No", "MIG_MIX"),
    ("1889-07-18", "mig_890718", "MIG.", "3.5.9.1. éviter + pour toi. Direct si néces. 11.", "NO.", "MIG_MIX"),
    ("1889-08-07", "mig_890807", "MIG.", "3. 1111. Je l'espérais, mais la certitude rend absolument heureux. 11599111", "NO.", "MIG_MIX"),
]

MORSE = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E", "..-.": "F",
    "--.": "G", "....": "H", "..": "I", ".---": "J", "-.-": "K", ".-..": "L",
    "--": "M", "-.": "N", "---": "O", ".--.": "P", "--.-": "Q", ".-.": "R",
    "...": "S", "-": "T", "..-": "U", "...-": "V", ".--": "W", "-..-": "X",
    "-.--": "Y", "--..": "Z",
}


def runs_of(s: str) -> list[tuple[str, int]]:
    return [(k, len(list(g))) for k, g in itertools.groupby(s)]


def digits_core(body: str) -> str:
    ds = "".join(ch for ch in body if ch.isdigit())
    return ds[1:] if ds.startswith("3") else ds


def is_unimodal(rks: list[int]) -> bool:
    pk = rks.index(max(rks))
    return all(rks[i] <= rks[i + 1] for i in range(pk)) and all(
        rks[i] >= rks[i + 1] for i in range(pk, len(rks) - 1)
    )


def fr_chi2(s: str) -> float:
    n = len(s)
    c = collections.Counter(s)
    return sum(((c[ch] - n * FR_FREQ[ch] / 100.0) ** 2) / (n * FR_FREQ[ch] / 100.0) for ch in ALPHA)


def run_replay() -> dict[str, Any]:
    # 1. Target #8416 exact checks
    core_8416 = digits_core(TARGET_BODY)
    assert core_8416 == "".join(TARGET_GROUPS)
    assert len(core_8416) == 20
    group_lengths = [len(g) for g in TARGET_GROUPS]
    group_sums = [sum(int(ch) for ch in g) for g in TARGET_GROUPS]
    assert group_lengths == [4, 5, 3, 4, 4]
    assert group_sums == [4, 45, 3, 36, 4]

    # 2. Corpus digit counts
    all_digits = collections.Counter()
    bma_digits = collections.Counter()
    for _, _, _, body, _, cat in CORPUS:
        ds = [ch for ch in body if ch.isdigit()]
        all_digits.update(ds)
        if cat == "BMA_ALL":
            bma_digits.update(ds)
    tot_digits = sum(all_digits.values())
    core_1359_share = round(
        sum(all_digits[d] for d in "1359") / tot_digits, 4
    )

    # 3. Pure-digit subcorpus (11 MIG_PURE + 4 pure BMA: cat8410, cat8411, cat8412, cat8416)
    pures = [
        x for x in CORPUS
        if x[5] == "MIG_PURE" or x[1] in ("cat8410", "cat8411", "cat8412", "cat8416")
    ]
    assert len(pures) == 15
    rank = {"1": 1, "5": 2, "9": 3}
    run_seqs = [[rank[d] for d, _ in runs_of(digits_core(b))] for _, _, _, b, _, _ in pures]
    pure_stream = "".join(digits_core(b) for _, _, _, b, _, _ in pures)
    c_stream = collections.Counter(pure_stream)
    n_s = len(pure_stream)
    entropy = round(-sum((v / n_s) * math.log2(v / n_s) for v in c_stream.values()), 4)
    ic_3sym = round(sum(v * (v - 1) for v in c_stream.values()) / (n_s * (n_s - 1)), 4)

    obs_uni = sum(1 for rks in run_seqs if is_unimodal(rks))
    obs_frame = sum(1 for rks in run_seqs if rks[0] == 1 and rks[-1] == 1)
    obs_rank_pal = sum(1 for rks in run_seqs if rks == rks[::-1])
    obs_len_pal = 0
    for (_, _, _, b, _, _), rks in zip(pures, run_seqs):
        lens = [l for _, l in runs_of(digits_core(b))]
        if rks == rks[::-1] and lens == lens[::-1]:
            obs_len_pal += 1

    # 4. Run-level transition matrix and notice framing across all contiguous {1,5,9} blocks
    trans = collections.Counter()
    max_run = collections.Counter()
    first_159 = collections.Counter()
    last_159 = collections.Counter()
    for _, _, _, body, _, _ in CORPUS:
        blocks = re.findall(r"[159]+", body)
        for blk in blocks:
            rs = runs_of(blk)
            for d, l in rs:
                if l > max_run[d]:
                    max_run[d] = l
            for (d1, _), (d2, _) in zip(rs, rs[1:]):
                trans[(d1, d2)] += 1
        if blocks:
            first_159[blocks[0][0]] += 1
            last_159[blocks[-1][-1]] += 1

    # 5. Seeded Monte Carlo significance test (multiset-preserving, no equal neighbors)
    rng = random.Random(MC_SEED)
    uni_ge = 0
    frame_ge = 0
    for _ in range(MC_TRIALS):
        tu = 0
        tf = 0
        for rks in run_seqs:
            pool = list(rks)
            while True:
                rng.shuffle(pool)
                if all(pool[i] != pool[i + 1] for i in range(len(pool) - 1)):
                    break
            if is_unimodal(pool):
                tu += 1
            if pool[0] == 1 and pool[-1] == 1:
                tf += 1
        if tu >= obs_uni:
            uni_ge += 1
        if tf >= obs_frame:
            frame_ge += 1
    mc_p_uni = round((uni_ge + 1) / (MC_TRIALS + 1), 6)
    mc_p_frame = round((frame_ge + 1) / (MC_TRIALS + 1), 6)

    # 6. BMA 1889-1890 weekday cadence and escalation arc
    bma_rows = [x for x in CORPUS if x[5] == "BMA_ALL"]
    wdays = collections.Counter(
        datetime.date.fromisoformat(dt).strftime("%A") for dt, *_ in bma_rows
    )
    bma_lead3 = sum(1 for _, _, _, b, _, _ in bma_rows if b.startswith("3") or b.startswith("S."))
    bma_end1 = sum(1 for _, _, _, b, _, _ in bma_rows if re.search(r"1+[.,:;]?\s*$", b))
    pre_feb20_nines = sum(b.count("9") for dt, _, _, b, _, _ in bma_rows if dt < "1890-02-20")
    cat8416_nines = TARGET_BODY.count("9")
    assert pre_feb20_nines == 0
    assert cat8416_nines == 9

    # 7. Deterministic negative cipher checks on cat8416
    morse_1_9 = "".join(
        MORSE.get(g.replace("1", ".").replace("9", "-"), "?") for g in TARGET_GROUPS
    )
    morse_9_1 = "".join(
        MORSE.get(g.replace("9", ".").replace("1", "-"), "?") for g in TARGET_GROUPS
    )
    a1z26_lens = "".join(ALPHA[(l - 1) % 26] for l in group_lengths)
    a1z26_sums = "".join(ALPHA[(v - 1) % 26] for v in group_sums)
    base3_vals = {
        f"1={mp['1']},5={mp['5']},9={mp['9']}": int("".join(mp[c] for c in core_8416), 3)
        for perm in itertools.permutations("012")
        for mp in [dict(zip("159", perm))]
    }

    # 8. Exploratory sweeps (kept cleanly separate from reproduced_in_replay core assertions)
    all_run_lens = [l for _, _, _, b, _, _ in pures for _, l in runs_of(digits_core(b))]
    caesar_best = min(
        ((fr_chi2("".join(ALPHA[(l - 1 + sh) % 26] for l in all_run_lens)), sh,
          "".join(ALPHA[(l - 1 + sh) % 26] for l in all_run_lens)[:30])
         for sh in range(26)),
        key=lambda t: t[0],
    )
    atbash_txt = "".join(ALPHA[25 - ((l - 1) % 26)] for l in all_run_lens)
    atbash_chi2 = round(fr_chi2(atbash_txt), 1)

    tern_candidates = []
    for perm in itertools.permutations("012"):
        mp = dict(zip("159", perm))
        trits = [int(mp[c]) for c in pure_stream]
        for off in range(3):
            letters = [
                ALPHA[v] if (v := trits[i] * 9 + trits[i + 1] * 3 + trits[i + 2]) < 26 else " "
                for i in range(off, len(trits) - 2, 3)
            ]
            s = "".join(letters)
            clean = s.replace(" ", "")
            tern_candidates.append((round(fr_chi2(clean), 1), "".join(perm), off, s[:30]))
    tern_best = min(tern_candidates, key=lambda t: t[0])

    bacon_candidates = []
    for grp_a in ("1", "5", "9"):
        for pol in (0, 1):
            bits = "".join(str(pol if c == grp_a else 1 - pol) for c in pure_stream)
            for off in range(5):
                for al_name, al in (("26", ALPHA), ("24", ALPHA24)):
                    out = [
                        al[v] if (v := int(bits[i:i + 5], 2)) < len(al) else "?"
                        for i in range(off, len(bits) - 4, 5)
                    ]
                    s = "".join(out)
                    clean = s.replace("?", "")
                    score = round(fr_chi2(clean) + 10.0 * s.count("?"), 1)
                    bacon_candidates.append((score, grp_a, pol, off, al_name, s[:30]))
    bacon_best = min(bacon_candidates, key=lambda t: t[0])

    return {
        "target_id": TARGET_ID,
        "target_date": TARGET_DATE,
        "raw_ink": TARGET_RAW_INK,
        "core_digits": core_8416,
        "core_length": len(core_8416),
        "groups": TARGET_GROUPS,
        "group_lengths": group_lengths,
        "group_sums": group_sums,
        "total_digit_sum": sum(group_sums),
        "corpus_notices": len(CORPUS),
        "corpus_digits_total": tot_digits,
        "digit_counts": {d: all_digits[d] for d in "0123456789"},
        "bma_digit_counts": {d: bma_digits[d] for d in "0123456789"},
        "core_1359_share": core_1359_share,
        "pure_notices": len(pures),
        "pure_stream_digits": n_s,
        "pure_stream_entropy_bits": entropy,
        "pure_stream_ic_3sym": ic_3sym,
        "unimodal_pure": obs_uni,
        "framed_1_to_1_pure": obs_frame,
        "rank_palindromic_pure": obs_rank_pal,
        "length_palindromic_pure": obs_len_pal,
        "mc_seed": MC_SEED,
        "mc_trials": MC_TRIALS,
        "mc_p_unimodal": mc_p_uni,
        "mc_p_frame_1_to_1": mc_p_frame,
        "transitions": {f"{d1}->{d2}": trans[(d1, d2)] for d1 in "159" for d2 in "159" if d1 != d2},
        "max_run_lengths": {d: max_run[d] for d in "159"},
        "first_159_digit_counts": dict(sorted(first_159.items())),
        "last_159_digit_counts": dict(sorted(last_159.items())),
        "bma_count": len(bma_rows),
        "bma_weekdays": dict(sorted(wdays.items())),
        "bma_leading_3_or_S": bma_lead3,
        "bma_ending_1_run": bma_end1,
        "bma_pre_18900220_nines": pre_feb20_nines,
        "cat8416_nine_count": cat8416_nines,
        "negative_checks_cat8416": {
            "morse_1dot_9dash": morse_1_9,
            "morse_9dot_1dash": morse_9_1,
            "a1z26_group_lengths": a1z26_lens,
            "a1z26_group_sums_mod26": a1z26_sums,
            "base3_interpretations": base3_vals,
        },
        "exploratory_sweeps": {
            "caesar_run_lengths_best": {
                "shift": caesar_best[1],
                "chi2_fr": round(caesar_best[0], 1),
                "sample": caesar_best[2],
            },
            "atbash_run_lengths": {
                "chi2_fr": atbash_chi2,
                "sample": atbash_txt[:30],
            },
            "ternary_3trit_best_of_18": {
                "perm_159_to_012": tern_best[1],
                "offset": tern_best[2],
                "chi2_fr": tern_best[0],
                "sample": tern_best[3],
            },
            "bacon_5bit_best_of_60": {
                "symbol_A": bacon_best[1],
                "polarity": bacon_best[2],
                "offset": bacon_best[3],
                "alphabet": bacon_best[4],
                "score": bacon_best[0],
                "sample": bacon_best[5],
            },
        },
    }


def main() -> int:
    res = run_replay()
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
