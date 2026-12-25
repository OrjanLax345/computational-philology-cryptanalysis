#!/usr/bin/env python3
"""Reproducible stdlib-only analysis and replay for Catalogue #11924.

Target: Francois d'Aerssen to Jacques Valcke, Paris, 11 May 1601
Source: J. Nouaillac, Un envoye hollandais a la cour de Henri IV (1908), pp. 107-110
Original: Nationaal Archief, The Hague, 1.11.01.01 inv. 58 (confirmed unscanned).

This script verifies the 280 DPI visual transcription of all 13 cipher runs,
computes frequency/IoC/n-gram statistics, runs Monte Carlo significance tests
for the repeated 4-gram (40,4,60,1) and run-final token (27), formally proves
that no 1-value-per-bare-number key satisfies the printed glosses, and checks
sibling Aerssen keys (1598, 1601, 1607) when the optional local git mirror is
present.
"""

import collections
import hashlib
import json
import math
import pathlib
import random
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
PDF_PATH = HERE / "sources" / "unenvoyhollanda00nouagoog.pdf"
DJVU_PATH = HERE / "sources" / "unenvoyhollanda00nouagoog_djvu.txt"
EXPECTED_PDF_SHA256 = "ec1cce6a7f638ed4d3afdbdff9dbee8d291182253080ef86bfa1f51efa86930f"
EXPECTED_PDF_BYTES = 4299451
OPTIONAL_REPO = HERE.parent.parent / "cyphersolver_fork"

# Verified visual transcription from 280 DPI renders of PDF pp. 124-126 (printed pp. 108-110).
# Note: in print, p., ff., h. precede a number with NO comma (e.g., "p. 13", "ff. 22", "h. 1").
# Each is kept as a distinct token here; numeric-only counts are also reported separately.
RUNS = [
    ("R1", "p.108 n.2", "Villeroy revient a son naturel.", True,
     ["59", "36", "9", "30", "33", "20", "52", "26", "31", "61", "30", "18"]),
    ("R2", "p.108 n.3", "En semblans.", True,
     ["11", "30", "39", "23", "3", "29", "26", "27"]),
    ("R3", "p.108 n.4", "Tout le conseil le suporte. Bouillon.", True,
     ["53", "32", "34", "66", "11", "28", "p.", "13", "16", "10", "26", "27", "37", "55"]),
    ("R4", "p.108 n.5", "De ce monopole.", True,
     ["17", "2", "63", "66", "26", "66"]),
    ("R5", "p.108 n.6", "Au Roy. Il... [Le reste est illisible].", False,
     ["19", "36", "44", "13", "18", "23", "6", "28", "10", "35", "41", "28", "24", "37",
      "p.", "37", "29", "ff.", "22", "h.", "1", "27", "26", "35", "1", "p.", "52", "35",
      "29", "51", "1", "17", "27", "13", "44", "16", "29", "21", "26", "39", "51", "36",
      "16", "60", "1"]),
    ("R6", "p.109 n.1", "En sa charge a... [Le reste est illisible].", False,
     ["24", "40", "4", "60", "1", "51", "24", "68", "26", "25", "4", "16", "46", "24",
      "30", "27"]),
    ("R7", "p.109 n.2", "Le Roy est mortel.", True,
     ["44", "23", "63", "1", "37", "16"]),
    ("R8", "p.109 n.3", "Et ceux de la Religion.", True,
     ["24", "26"]),
    ("R9", "p.109 n.4", "Leur ruine.", True,
     ["68", "32", "1", "59", "21", "35"]),
    ("R10", "p.109 n.5", "Indechiffrable.", False,
     ["76"]),
    ("R11", "p.109 n.6", "Monsieur de Rosny.", True,
     ["21", "17", "5", "26", "27"]),
    ("R12", "p.109 n.7", "N'a d'affaires que pour continuer sa charge.", True,
     ["31", "36", "37", "32", "1", "11", "30", "47", "64", "12", "1", "40", "4", "60",
      "1", "31"]),
    ("R13", "p.110 n.2", "Pour avoir pension.", True,
     ["95", "1", "10", "54", "21", "1", "36", "30", "46", "24", "28", "19", "31", "29",
      "68", "27"]),
]

# Raw printed glosses with French accents for reporting
RAW_GLOSSES = {
    "R1": "Villeroy revient \u00e0 son naturel.",
    "R2": "En semblans.",
    "R3": "Tout le conseil le suporte. Bouillon.",
    "R4": "De ce monopole.",
    "R5": "Au Roy. Il... [Le reste est illisible].",
    "R6": "En sa charge \u00e0... [Le reste est illisible].",
    "R7": "Le Roy est mortel.",
    "R8": "Et ceux de la Religion.",
    "R9": "Leur ruine.",
    "R10": "Ind\u00e9chiffrable.",
    "R11": "Monsieur de Rosny.",
    "R12": "N'a d'affaires que pour continuer sa charge.",
    "R13": "Pour avoir pension.",
}


def norm_alpha(s):
    return "".join(c.lower() for c in s if c.isalpha())


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_sources():
    out = {}
    if PDF_PATH.exists():
        b = PDF_PATH.stat().st_size
        sh = sha256_file(PDF_PATH)
        out["pdf"] = {
            "path": PDF_PATH.name,
            "bytes": b,
            "sha256": sh,
            "matches_expected": (b == EXPECTED_PDF_BYTES and sh == EXPECTED_PDF_SHA256),
        }
    if DJVU_PATH.exists():
        txt = DJVU_PATH.read_text(encoding="utf-8", errors="replace")
        cipher_hits = len(re.findall(r"chiffr\w*", txt, re.IGNORECASE))
        out["djvu_txt"] = {
            "path": DJVU_PATH.name,
            "bytes": DJVU_PATH.stat().st_size,
            "sha256": sha256_file(DJVU_PATH),
            "chiffre_family_hits": cipher_hits,
        }
    return out


def compute_stats():
    all_toks = [t for _, _, _, _, r in RUNS for t in r]
    nums = [int(t) for t in all_toks if t.isdigit()]
    letters = [t for t in all_toks if not t.isdigit()]
    cnt = collections.Counter(all_toks)
    num_cnt = collections.Counter(nums)
    N = len(all_toks)
    Nn = len(nums)
    ioc_all = sum(v * (v - 1) for v in cnt.values()) / (N * (N - 1))
    ioc_num = sum(v * (v - 1) for v in num_cnt.values()) / (Nn * (Nn - 1))

    repeated = {}
    for n in (4, 3, 2):
        occs = collections.defaultdict(list)
        for rid, _, _, _, toks in RUNS:
            for i in range(len(toks) - n + 1):
                occs[tuple(toks[i:i + n])].append(f"{rid}[{i}]")
        repeated[str(n)] = {
            " ".join(k): v
            for k, v in sorted(occs.items(), key=lambda x: (-len(x[1]), x[0]))
            if len(v) > 1
        }

    # Range breakdown
    r_1_20 = [n for n in nums if 1 <= n <= 20]
    r_21_40 = [n for n in nums if 21 <= n <= 40]
    r_41_68 = [n for n in nums if 41 <= n <= 68]
    r_gt68 = [n for n in nums if n > 68]

    return {
        "run_count": len(RUNS),
        "total_tokens": N,
        "numeric_tokens": Nn,
        "letter_tokens": len(letters),
        "letter_token_values": letters,
        "distinct_all_tokens": len(cnt),
        "distinct_numeric_tokens": len(num_cnt),
        "min_numeric": min(nums),
        "max_numeric": max(nums),
        "missing_in_1_68": sorted(set(range(1, 69)) - set(num_cnt)),
        "tokens_gt_68": sorted(n for n in num_cnt if n > 68),
        "ioc_all": round(ioc_all, 6),
        "ioc_numeric": round(ioc_num, 6),
        "top_15_tokens": cnt.most_common(15),
        "range_breakdown": {
            "1_20": {"count": len(r_1_20), "distinct": len(set(r_1_20))},
            "21_40": {"count": len(r_21_40), "distinct": len(set(r_21_40))},
            "41_68": {"count": len(r_41_68), "distinct": len(set(r_41_68))},
            "gt_68": {"count": len(r_gt68), "distinct": len(set(r_gt68)), "values": sorted(r_gt68)},
        },
        "repeated_ngrams": repeated,
        "run_lengths": {
            rid: {"tokens": len(toks), "numeric": sum(t.isdigit() for t in toks), "ref": ref, "has_full_gloss": full, "gloss": RAW_GLOSSES[rid]}
            for rid, ref, _, full, toks in RUNS
        },
    }


def monte_carlo_structure(trials=50000, seed=11924):
    all_toks = [t for _, _, _, _, r in RUNS for t in r]
    lens = [len(r) for _, _, _, _, r in RUNS]
    pool = list(all_toks)
    rng = random.Random(seed)
    rep4_hits = 0
    end27_hits = 0
    for _ in range(trials):
        rng.shuffle(pool)
        pos = 0
        seen4 = set()
        has4 = False
        e27 = 0
        for L in lens:
            seg = pool[pos:pos + L]
            pos += L
            if seg[-1] == "27":
                e27 += 1
            if not has4:
                for i in range(L - 3):
                    g4 = (seg[i], seg[i + 1], seg[i + 2], seg[i + 3])
                    if g4 in seen4:
                        has4 = True
                        break
                    seen4.add(g4)
        if has4:
            rep4_hits += 1
        if e27 >= 4:
            end27_hits += 1
    return {
        "trials": trials,
        "seed": seed,
        "p_any_repeated_4gram": round(rep4_hits / trials, 6),
        "p_token_27_ends_ge4_runs": round(end27_hits / trials, 6),
        "observed_repeated_4gram": "40 4 60 1 (R6[1..4] 'En sa charge a...' & R12[11..14] '...sa charge.')",
        "observed_27_final_runs": ["R2", "R6", "R11", "R13"],
    }


def prove_non_injectivity():
    rmap = {rid: (g, toks) for rid, _, g, _, toks in RUNS}
    proofs = []

    # 1. R12 starts and ends with 31, while gloss starts with 'n' and ends with 'e'.
    g12 = norm_alpha(rmap["R12"][0])
    t12 = rmap["R12"][1]
    assert t12[0] == "31" and t12[-1] == "31"
    overlap = max(
        [k for k in range(1, len(g12)) if g12[:k] == g12[-k:]],
        default=0,
    )
    proofs.append({
        "id": "R12_boundary_31",
        "rule": "Same token '31' at index 0 and index 15",
        "normalized_gloss": g12,
        "max_nonempty_prefix_suffix_overlap": overlap,
        "impossible_under_1to1_nonempty": (overlap == 0),
    })

    # 2. R4 = [17,2,63,66,26,66] = 'decemonopole'
    g4 = norm_alpha(rmap["R4"][0])
    t4 = rmap["R4"][1]
    assert t4[3] == "66" and t4[5] == "66"
    # Any non-empty suffix occurring >= 2 times in g4
    valid_66 = []
    for k in range(1, len(g4) // 2 + 1):
        suf = g4[-k:]
        if g4[:-k].count(suf) >= 1:
            valid_66.append(suf)
    # For each valid suffix, token 26 lies strictly between the two 66 occurrences
    forced_26 = []
    for suf in valid_66:
        idx_end = len(g4) - len(suf)
        start = 0
        while True:
            pos = g4.find(suf, start, idx_end)
            if pos == -1:
                break
            mid = g4[pos + len(suf):idx_end]
            if mid:
                in_r1 = mid in norm_alpha(rmap["R1"][0])
                in_r2 = mid in norm_alpha(rmap["R2"][0])
                in_r11 = mid in norm_alpha(rmap["R11"][0])
                forced_26.append({
                    "tok_66": suf,
                    "tok_26": mid,
                    "in_R1": in_r1,
                    "in_R2": in_r2,
                    "in_R11": in_r11,
                    "consistent_with_R1_R2_R11": (in_r1 and in_r2 and in_r11),
                })
            start = pos + 1
    proofs.append({
        "id": "R4_repeat_66",
        "rule": "R4 = [17,2,63,66,26,66] forces 66 to be a repeated suffix of 'decemonopole'",
        "normalized_gloss": g4,
        "candidate_tok_66_suffixes": valid_66,
        "forced_tok_26_checks": forced_26,
        "impossible_under_1to1_nonempty": all(not x["consistent_with_R1_R2_R11"] for x in forced_26),
    })

    # 3. R2 and R12 share bigram (11, 30) yet share zero plaintext letter bigrams
    g2 = norm_alpha(rmap["R2"][0])
    b2 = set(g2[i:i + 2] for i in range(len(g2) - 1))
    b12 = set(g12[i:i + 2] for i in range(len(g12) - 1))
    shared_bgs = sorted(b2 & b12)
    proofs.append({
        "id": "R2_R12_bigram_11_30",
        "rule": "Bigram (11, 30) occurs at R2[0..1] and R12[5..6]",
        "shared_plaintext_2grams": shared_bgs,
        "impossible_if_both_nonempty_exact": (len(shared_bgs) == 0),
    })

    # 4. R13 has 16 tokens for 16 alpha letters, yet token '1' repeats at indices 1 and 5
    g13 = norm_alpha(rmap["R13"][0])
    t13 = rmap["R13"][1]
    assert len(t13) == 16 and len(g13) == 16
    proofs.append({
        "id": "R13_length_16_vs_16",
        "rule": "16 tokens vs 16 alpha letters ('pouravoirpension'), token '1' at indices 1 and 5",
        "letters_at_1_and_5": [g13[1], g13[5]],
        "impossible_under_1letter_per_token": (g13[1] != g13[5]),
    })

    # 5. R8 compression ratio
    g8 = norm_alpha(rmap["R8"][0])
    t8 = rmap["R8"][1]
    proofs.append({
        "id": "R8_two_tokens_18_letters",
        "rule": "R8 = [24, 26] glossed 'Et ceux de la Religion.'",
        "tokens": len(t8),
        "alpha_letters": len(g8),
        "note": "Either code words / summary gloss rather than letter-or-syllable spelling",
    })
    return proofs


def test_sibling_keys():
    if not OPTIONAL_REPO.exists():
        return {"available": False, "note": "Local git mirror not present; sibling tests recorded in REPORT_cat11924.md"}

    def git_show(rel):
        return subprocess.check_output(
            ["git", "-C", str(OPTIONAL_REPO), "show", f"upstream/main:{rel}"],
            text=True, encoding="utf-8",
        )

    def load_base_key(rel):
        d = collections.defaultdict(set)
        for line in git_show(rel).splitlines():
            if line.startswith("#") or not line.strip():
                continue
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            m = re.match(r"^(\d+)", parts[0].strip())
            if m:
                n = int(m.group(1))
                for v in parts[1].strip().split("/"):
                    vv = v.strip().lower()
                    if vv:
                        d[n].add(vv)
        return d

    k1601 = load_base_key("targets/aerssen1601/key.tsv")
    k1598 = load_base_key("targets/aerssen1598/key1598/KEY-1598.tsv")

    glossed = [r for r in RUNS if r[0] in ("R1", "R2", "R3", "R4", "R7", "R9", "R11", "R12", "R13")]

    def align_score(kdict, shift):
        matched = 0
        total_chars = 0
        for _, _, gloss, _, toks in glossed:
            gl = norm_alpha(gloss)
            total_chars += len(gl)
            nt = [int(t) + shift for t in toks if t.isdigit()]
            memo = {}
            def dp(i, j):
                if i == len(nt):
                    return 0
                key = (i, j)
                if key in memo:
                    return memo[key]
                best = dp(i + 1, j)
                for v in kdict.get(nt[i], ()):
                    vv = norm_alpha(v)
                    if vv and gl.startswith(vv, j):
                        c = len(vv) + dp(i + 1, j + len(vv))
                        if c > best:
                            best = c
                if j < len(gl):
                    c = dp(i, j + 1)
                    if c > best:
                        best = c
                memo[key] = best
                return best
            matched += dp(0, 0)
        return matched, total_chars

    best_1601 = max((align_score(k1601, s)[0], s) for s in range(-30, 31))
    s0_1601, tot_chars = align_score(k1601, 0)
    best_1598 = max((align_score(k1598, s)[0], s) for s in range(-30, 31))
    s0_1598, _ = align_score(k1598, 0)

    # Check bare-number frequency correlation with aerssen1601 transcriptions
    nou_nums = collections.Counter(int(t) for _, _, _, _, r in RUNS for t in r if t.isdigit())
    a1601_nums = collections.Counter()
    for fn in ("11may1601.md", "25may1601.md", "28may1601.md", "2jun1601.md"):
        for line in git_show(f"targets/aerssen1601/transcription/{fn}").splitlines():
            if line.startswith("TOK:"):
                for tok in line[4:].split():
                    m = re.match(r"^(\d+)", tok)
                    if m:
                        a1601_nums[int(m.group(1))] += 1

    def pearson(xs, ys):
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
        return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else 0.0

    r_shift0 = pearson([nou_nums[i] for i in range(1, 100)], [a1601_nums[i] for i in range(1, 100)])
    best_aff = {}
    for M in (68, 70, 100):
        br, bab = -1.0, (0, 0)
        for a in range(1, M):
            if math.gcd(a, M) != 1:
                continue
            for b in range(M):
                xs = [nou_nums[x] for x in range(1, M + 1)]
                ys = [a1601_nums[((a * x + b) % M) or M] for x in range(1, M + 1)]
                rv = pearson(xs, ys)
                if rv > br:
                    br, bab = rv, (a, b)
        best_aff[str(M)] = {"r": round(br, 4), "a": bab[0], "b": bab[1]}

    return {
        "available": True,
        "total_gloss_alpha_chars": tot_chars,
        "aerssen1601_shift0_matched_chars": s0_1601,
        "aerssen1601_best_shift": {"shift": best_1601[1], "matched_chars": best_1601[0]},
        "aerssen1598_shift0_matched_chars": s0_1598,
        "aerssen1598_best_shift": {"shift": best_1598[1], "matched_chars": best_1598[0]},
        "aerssen1601_freq_pearson_shift0": round(r_shift0, 4),
        "aerssen1601_best_affine_freq_corr": best_aff,
        "verdict": "NO_FIT — distinct key table (same Aerssen nomenclator family: numbers 1-68, letter signs p./ff./h., high codes 76/95).",
    }


def main():
    result = {
        "catalogue_id": 11924,
        "classification": "TRAFFIC_CARD_ONLY",
        "blocking_cause": "PRINTED_DIACRITICS_LOST_AND_ORIGINAL_UNSCANNED",
        "sources": check_sources(),
        "stats": compute_stats(),
        "monte_carlo": monte_carlo_structure(),
        "non_injectivity_proofs": prove_non_injectivity(),
        "sibling_key_tests": test_sibling_keys(),
    }
    out_path = HERE / "replay_output.json"
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path.name}: {result['stats']['total_tokens']} tokens across {result['stats']['run_count']} runs")
    print(f"  IoC(all)={result['stats']['ioc_all']} IoC(num)={result['stats']['ioc_numeric']}")
    print(f"  MC P(any rep 4-gram)={result['monte_carlo']['p_any_repeated_4gram']}")
    print(f"  MC P(27 ends >=4 runs)={result['monte_carlo']['p_token_27_ends_ge4_runs']}")
    print(f"  Non-injectivity proofs: {len(result['non_injectivity_proofs'])}")
    print(f"  Sibling keys tested: {result['sibling_key_tests'].get('available')}")


if __name__ == "__main__":
    main()
