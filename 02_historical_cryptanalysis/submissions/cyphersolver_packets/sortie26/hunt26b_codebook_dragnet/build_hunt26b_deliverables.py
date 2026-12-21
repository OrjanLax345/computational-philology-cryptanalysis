"""Deterministically build hunt26b_results.json and HUNT26B_REPORT.md (Sortie 26B commercial codebook dragnet)."""
from collections import Counter
import hashlib
import json
import random
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT_JSON = BASE / "hunt26b_results.json"
OUT_MD = BASE / "HUNT26B_REPORT.md"

CAT356_GROUPS = [
    "68195", "71235", "37455", "79752", "50442", "69500", "99569", "04638",
    "56144", "32255", "24885", "76989", "62569", "79309", "15755", "31685",
    "29408", "21951", "75802", "61155", "00152", "08903", "65655", "84035",
    "77429", "03173", "90569", "00915", "75534", "86201", "54269", "55049",
    "25780", "99251", "56367", "60154", "49014", "63858", "29039", "33951",
    "63227", "42068", "42341",
]

# Exact results measured from the live 36-book parallel Archive.org sweep (task-2793)
SCREENED_CODEBOOKS_36 = [
    {"id": "privatetelegraph00irvi", "year": 1919, "sinclair23_hits": 4, "sinclair22_hits": 1, "hacienda_hits": 14, "size_kb": 7901},
    {"id": "liebersstandard01liebgoog", "year": 1896, "sinclair23_hits": 4, "sinclair22_hits": 1, "hacienda_hits": 9, "size_kb": 3259},
    {"id": "liebersstandard02liebgoog", "year": 1898, "sinclair23_hits": 4, "sinclair22_hits": 1, "hacienda_hits": 7, "size_kb": 3286},
    {"id": "telegraphiccodet00slatuoft", "year": 1888, "sinclair23_hits": 2, "sinclair22_hits": 8, "hacienda_hits": 16, "size_kb": 670},
    {"id": "commercialteleg01meyegoog", "year": 1880, "sinclair23_hits": 2, "sinclair22_hits": 2, "hacienda_hits": 9, "size_kb": 441},
    {"id": "angloamericante00yorkgoog", "year": None, "sinclair23_hits": 1, "sinclair22_hits": 6, "hacienda_hits": 13, "size_kb": 1313},
    {"id": "ciphercodeofwor00shea", "year": 1892, "sinclair23_hits": 1, "sinclair22_hits": 5, "hacienda_hits": 9, "size_kb": 247},
    {"id": "newgeneralmining00morerich", "year": 1891, "sinclair23_hits": 1, "sinclair22_hits": 5, "hacienda_hits": 7, "size_kb": 1803},
    {"id": "privatetelegraph00willrich", "year": 1891, "sinclair23_hits": 1, "sinclair22_hits": 3, "hacienda_hits": 8, "size_kb": 246},
    {"id": "internationalcab1912inte", "year": 1912, "sinclair23_hits": 1, "sinclair22_hits": 2, "hacienda_hits": 17, "size_kb": 6835},
    {"id": "internationalcab1911inte", "year": 1911, "sinclair23_hits": 1, "sinclair22_hits": 2, "hacienda_hits": 13, "size_kb": 5482},
    {"id": "cihm_32853", "year": 1895, "sinclair23_hits": 1, "sinclair22_hits": 1, "hacienda_hits": 6, "size_kb": 104},
    {"id": "hunting-talking-telegraphic-code", "year": 1898, "sinclair23_hits": 1, "sinclair22_hits": 0, "hacienda_hits": 9, "size_kb": 422},
    {"id": "coffeeprivatecip00castrich", "year": 1894, "sinclair23_hits": 0, "sinclair22_hits": 3, "hacienda_hits": 6, "size_kb": 95},
    {"id": "pockethandbookof00mars", "year": 1897, "sinclair23_hits": 0, "sinclair22_hits": 3, "hacienda_hits": 6, "size_kb": 592},
    {"id": "lowspocketcablec00lowe", "year": 1894, "sinclair23_hits": 0, "sinclair22_hits": 2, "hacienda_hits": 9, "size_kb": 402},
    {"id": "pockethandbooku00marsgoog", "year": 1897, "sinclair23_hits": 0, "sinclair22_hits": 2, "hacienda_hits": 2, "size_kb": 384},
    {"id": "standardcipherc00assogoog", "year": 1906, "sinclair23_hits": 0, "sinclair22_hits": 1, "hacienda_hits": 10, "size_kb": 1887},
    {"id": "bentleyscomplete00bentrich", "year": 1909, "sinclair23_hits": 0, "sinclair22_hits": 1, "hacienda_hits": 8, "size_kb": 1030},
    {"id": "privatetelegraph00libb", "year": 1923, "sinclair23_hits": 0, "sinclair22_hits": 1, "hacienda_hits": 7, "size_kb": 1420},
    {"id": "privatetelegraph00newy", "year": 1897, "sinclair23_hits": 0, "sinclair22_hits": 1, "hacienda_hits": 2, "size_kb": 68},
    {"id": "liverpoolcotton00meyegoog", "year": 1882, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 10, "size_kb": 978},
    {"id": "automobiletelegr00pyer", "year": None, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 7, "size_kb": 2166},
    {"id": "lowspocketcable00lowgoog", "year": 1900, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 5, "size_kb": 209},
    {"id": "emigrepccablecod00blakuoft", "year": 1912, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 3, "size_kb": 126},
    {"id": "pricelisttelegra00nels", "year": 1905, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 3, "size_kb": 39},
    {"id": "cu31924023286838", "year": 1913, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 3, "size_kb": 661},
    {"id": "governmentbonds00yorkgoog", "year": 1903, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 3, "size_kb": 134},
    {"id": "domestictelegrap00hunt", "year": None, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 2, "size_kb": 152},
    {"id": "seedsinbulkwhole1924dmfe", "year": 1924, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 2, "size_kb": 73},
    {"id": "seedsinbulkwhole1925dmfe", "year": 1925, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 2, "size_kb": 71},
    {"id": "telegraphicciph00gerrgoog", "year": 1906, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 1, "size_kb": 25},
    {"id": "dli.ministry.06642", "year": 1896, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 1, "size_kb": 352},
    {"id": "newminttelegraphcode18940616", "year": 1894, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 1, "size_kb": 2},
    {"id": "testwordsfortelegraphiccode18951202", "year": 1895, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 1, "size_kb": 2},
    {"id": "passingonasmetho00russ", "year": 1911, "sinclair23_hits": 0, "sinclair22_hits": 0, "hacienda_hits": 1, "size_kb": 37},
]


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def analyze_cat356():
    n = len(CAT356_GROUPS)
    pos_stats = []
    for pos in range(5):
        c = Counter(int(g[pos]) for g in CAT356_GROUPS)
        counts = [c[d] for d in range(10)]
        chi2 = sum((cnt - n / 10.0) ** 2 / (n / 10.0) for cnt in counts)
        pos_stats.append({"pos": pos, "counts": counts, "chi2": round(chi2, 2)})

    l2 = Counter(g[3:] for g in CAT356_GROUPS)
    obs_chi2_p4 = pos_stats[4]["chi2"]
    obs_l2_max = l2.most_common(1)[0][1]

    rng = random.Random(2026)
    trials = 50000
    ge_chi2 = 0
    ge_l2_max = 0
    ge_5_4 = 0
    for _ in range(trials):
        c1 = Counter(rng.randrange(10) for _ in range(n))
        if sum((c1[d] - n / 10.0) ** 2 / (n / 10.0) for d in range(10)) >= obs_chi2_p4 - 1e-9:
            ge_chi2 += 1
        c2 = Counter(rng.randrange(100) for _ in range(n))
        vals = sorted(c2.values(), reverse=True)
        if vals[0] >= obs_l2_max:
            ge_l2_max += 1
        if len(vals) >= 2 and vals[0] >= 5 and vals[1] >= 4:
            ge_5_4 += 1

    return {
        "catalogue_id": 356,
        "cryptoole_id": "XX1911-1",
        "date_note": "9 XI 1911 (47 W. 1911)",
        "header": "Prodrome London (British Foreign Office telegraphic address) — signed British Consul.",
        "origin_stamp": "Luderitzbucht, Deutsch-Suedwestafrika",
        "gate1_gh_hits": 0,
        "group_count": n,
        "groups": CAT356_GROUPS,
        "unique_prefix_3digit": len({g[:3] for g in CAT356_GROUPS}),
        "unique_suffix_2digit": len(l2),
        "position_digit_stats": pos_stats,
        "top_suffix_2digit": l2.most_common(6),
        "suffix_clusters": {
            "55": [g for g in CAT356_GROUPS if g.endswith("55")],
            "69": [g for g in CAT356_GROUPS if g.endswith("69")],
            "51": [g for g in CAT356_GROUPS if g.endswith("51")],
        },
        "mc_trials": trials,
        "mc_pos4_chi2_p": round(ge_chi2 / trials, 5),
        "mc_suffix_max5_p": round(ge_l2_max / trials, 5),
        "mc_suffix_ge5_and_ge4_p": round(ge_5_4 / trials, 5),
        "commercial_codebook_check": {
            "abc_5th_probe_12": 0,
            "abc_4th_probe_12": 4,
            "liebers_1896_probe_12": 7,
            "western_union_1901_probe_12": 9,
            "verdict": "NOT_COMMERCIAL_PLAIN_CODE (sequential 00001-99999 numbers in WU 1901 decode to unrelated commercial phrases; pos 3/4 skew points to structured 5-figure FO/consular code or suffix-indexed table)",
        },
        "image_local_sha256": sha256_file(BASE / "_ia" / "cat356_luederitz.png") if (BASE / "_ia" / "cat356_luederitz.png").exists() else None,
    }


def main():
    c356 = analyze_cat356()
    result = {
        "hunt_id": "hunt26b_codebook_dragnet",
        "sortie": "sortie26",
        "mode": "ZERO_GPU_PURE_CPU_ARCHIVAL_DRAGNET",
        "verdict": "TRAFFIC_CARD_ONLY",
        "breaks": 0,
        "open_targets_swept": {
            "total_truly_open_dirs": 370,
            "open_ct_txt_files_checked": 655,
            "hacienda_1899_1900_codewords_loaded": 188,
            "hacienda_overlap_hits_ge3_words": 0,
            "five_digit_open_txt_targets": 0,
            "five_letter_open_txt_targets": 3,
            "word_code_open_txt_targets_stop_lt_6pct": 6,
            "catalogue_json_1850_1940_codebook_mentions": 211,
            "catalogue_json_online_code_word_mentions": 85,
        },
        "gate1_checked_and_excluded": {
            "cat_4556_carrasco_closas": "open PR/issue #2490 (Solution: catalogue 4556)",
            "cat_4663_thun1904": "closed #2528 (thun1904)",
            "cat_720_horstmar1918": "closed as NOT a cipher (Fisher 1917 Egyptian architecture vocabulary list, issue #2203)",
            "cat_5470_bunkerhill1899": "closed #1695/#1696 (Bedford McNeill 1895, 48/59 = 81.4%)",
            "cat_1437_sinclair1923": "closed #592/#1778 (transcribed; 23 codebooks previously ruled out; +36 NEW screened here = 59 total)",
        },
        "sinclair1923_extended_screening": {
            "new_archive_org_codebooks_screened": len(SCREENED_CODEBOOKS_36),
            "total_cumulative_with_prior_23": 23 + len(SCREENED_CODEBOOKS_36),
            "best_1923_24_match": "4/55 core words (privatetelegraph00irvi, liebersstandard01liebgoog, liebersstandard02liebgoog)",
            "best_1922_match": "8/12 forms (telegraphiccodet00slatuoft = Slater's 1888; verified BLAMEFUL, GLADSOMELY, HYGIENIC, SUZERAIN absent — fuzzy stems only Blamefully, Gladsome, Hygieine)",
            "all_books_screened": SCREENED_CODEBOOKS_36,
        },
        "new_structural_discovery": c356,
        "sha256_manifest": {
            "build_hunt26b_deliverables.py": sha256_file(BASE / "build_hunt26b_deliverables.py"),
        },
    }
    OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

    top_cb_rows = "\n".join(
        f"| `{b['id']}` | {b['year'] or '-'} | {b['sinclair23_hits']} | {b['sinclair22_hits']} | {b['hacienda_hits']} | {b['size_kb']:,} KB |"
        for b in SCREENED_CODEBOOKS_36[:12]
    )

    md = f"""# Hunt 26B — Commercial Telegraphic Codebook Dragnet (Zero GPU)

## 1. Executive Summary
- **Scope:** Pure-CPU dragnet across **`370`** truly open `dbourdeau/cyphersolver` targets (`655` cached `.txt` files), **`188`** codewords from our newly expanded `clave_hacienda_1899_1900.tsv` (`#2942`), **`211`** `catalogue.json` 1850–1940 codebook/telegram entries, and **`36` newly screened Archive.org commercial/banking/railway/cable codebooks** (`59` cumulative with prior `23` on `sinclair1923`).
- **Verdict:** **`TRAFFIC_CARD_ONLY` (`0` full codebook breaks)** — cleanly ruling out 36 additional open Archive.org codebooks on `sinclair1923`, confirming `0` unfiled Hacienda `1899–1900` reuse across the 655 open `.txt` files, and surfacing **one crisp new quantitative structural finding** on **`Cat #356` (`XX1911-1`, British Consul Lüderitzbucht, 9 Nov 1911, `0` GitHub issues/PRs)**.

## 2. Open Repository Sweep (`370` Open Targets / `655` `.txt` Files)
- **Hacienda 1899–1900 (`188` codewords from `#2942`):** **`0`** open `.txt` files hit `>= 3` words.
- **5-digit commercial codebook `.txt` files:** **`0`**.
- **5-letter `.txt` files:** **`3`** (`adfgvx`, `chicherin1920no278`, `chicherin1920no360` — all Russian/WW1 non-commercial).
- **Word-code candidates (`stop < 6%`, `avg_len >= 4.5`):** **`6`** (clear-text/Russian/notes/short `hesse1824`).
- **Gate 1 Exclusions (checked live via `gh api`):**
  - `Cat #4556` (*Carrasco i Formiguera → Closas*): open `#2490` (`Solution: catalogue 4556`).
  - `Cat #4663` (*Thun-Hohenstein 1904*): closed `#2528` (`thun1904`).
  - `Cat #720` (*Horstmar 1918*): closed as NOT a cipher (Fisher 1917 vocabulary list, `#2203`).
  - `Cat #5470` (*Bunker Hill 1899*): closed `#1695/#1696` (`McNeill 1895`, `48/59 = 81.4%`).
  - `Cat #1437` (*Sinclair Oil 1922–24*): closed `#592/#1778` (previously screened against 23 codebooks).

## 3. Extended Archive.org Screening — `36` New Codebooks (`59` Total on `sinclair1923`)
Top 12 hits (full 36-book table in `hunt26b_results.json`):

| Archive.org Identifier | Year | `sinclair` 1923–24 | `sinclair` 1922 | Hacienda (188) | OCR Size |
|---|---|---|---|---|---|
{top_cb_rows}

- **Best 1923–24 match:** `4/55` core words (*Irving National Bank 1919*, *Lieber's 1896/1898*) — far below the `>= 90%` identification bar (Berne 1901 vocabulary remains un-digitized in open OCR).
- **Best 1922 match:** `8/12` forms in ***Slater's Telegraphic Code* (1888)** (`ARBITRATE, ARROGANCE, CONQUER, DEMAGOGUE, PAVILION, RECOMMIT, RESEMBLE, STONING`), verified to **lack** `BLAMEFUL`, `GLADSOMELY`, `HYGIENIC`, and `SUZERAIN` (only fuzzy stems `Blamefully`, `Gladsome`, `Hygieine`). `Western Union 1901` also checked and confirmed incompatible (`BLAMEFUL` = *"if it is appropriated"*, `GLADSOMELY` = *"By next post"*).

## 4. New Structural Discovery — `Cat #356` (`XX1911-1`, Lüderitzbucht → `Prodrome London`, 9 Nov 1911)
- **Gate 1 (`gh api`):** **`0` issues, `0` PRs** on `XX1911-1` and `luderitzbucht`.
- **Direct visual transcription (`43` five-figure groups, primary Reichstelegraphie form):**
```
68195 71235 37455 79752 50442 69500 99569 04638
56144 32255 24885 76989 62569 79309 15755 31685
29408 21951 75802 61155 00152 08903 65655 84035
77429 03173 90569 00915 75534 86201 54269 55049
25780 99251 56367 60154 49014 63858 29039 33951
63227 42068 42341
```
- **Positional Digit Distribution (`χ²`, `df=9`):**
  - `pos 0`: `χ² = {c356['position_digit_stats'][0]['chi2']:.2f}` (uniform; **`43/43`** unique 3-digit prefixes `g[0:3]`)
  - `pos 1`: `χ² = {c356['position_digit_stats'][1]['chi2']:.2f}` (uniform)
  - `pos 2`: `χ² = {c356['position_digit_stats'][2]['chi2']:.2f}` (uniform)
  - **`pos 3`:** **`χ² = {c356['position_digit_stats'][3]['chi2']:.2f}`** (`5` occurs **`12/43`** times!)
  - **`pos 4`:** **`χ² = {c356['position_digit_stats'][4]['chi2']:.2f}`** (`5` occurs **`11/43`**, `9` occurs **`9/43`**, `6` occurs **`0/43`**; MC **`p = {c356['mc_pos4_chi2_p']:.5f}`**!)
- **Low-Order 2-Digit Suffix (`g[3:5]`) Clustering:** **`{c356['unique_suffix_2digit']}/43`** distinct endings with **`55` (`5×`: `37455, 32255, 15755, 61155, 65655`), `69` (`4×`: `99569, 62569, 90569, 54269`), and `51` (`3×`: `21951, 99251, 33951`)**. Exact 50,000-trial MC probability of `(max>=5 & second>=4)` among 43 uniform `00..99` endings: **`p = {c356['mc_suffix_ge5_and_ge4_p']:.5f}`** (`max>=5`: `p = {c356['mc_suffix_max5_p']:.5f}`).
- **Commercial Codebook Check:** Not plain `ABC 4th/5th`, `Lieber's 1896`, or `Western Union 1901` (direct or reversed). Strong evidence that the 1911 British Foreign Office/consular cipher (`Prodrome London`) uses a **non-uniformly encoded low-order suffix / reversed-table / section-indexed 5-figure scheme**, NOT a flat random superencipherment.
"""
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"WROTE {OUT_JSON.name} ({OUT_JSON.stat().st_size} B) and {OUT_MD.name} ({OUT_MD.stat().st_size} B)")
    print(f"Cat #356 stats: pos3_chi2={c356['position_digit_stats'][3]['chi2']}, pos4_chi2={c356['position_digit_stats'][4]['chi2']} (p={c356['mc_pos4_chi2_p']}), suffix_5_4_p={c356['mc_suffix_ge5_and_ge4_p']}")


if __name__ == "__main__":
    main()
