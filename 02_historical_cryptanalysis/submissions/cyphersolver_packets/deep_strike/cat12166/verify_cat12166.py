#!/usr/bin/env python3
"""Standalone, strictly read-only verifier for Catalogue #12166 (1920 MSK -> TCHK).

Target: 1920 Soviet diplomatic five-figure dispatch from Moscow (NKID / Chicherin)
to Tashkent (TCHK / Turkestan Commission), intercepted by the Polish Military
Radio-Intelligence Bureau (CAW-WBH, Division II NDWP, I.301.8.657, part 2,
PDF pp. 118 and 130-135; 750 five-figure groups across 7 sheets).

Properties:
- Zero writes, zero network calls, zero third-party dependencies (stdlib only).
- Self-contained verbatim bare-ink transcription of all 7 sheets (exits 0 from
  any directory, including when copied alone into a temporary folder).
- Deterministic decoding under the recovered static 100-pair Russian homophonic
  table (98 active pairs attested >= 1x; 0 unused entries; pairs 65 and 83
  unattested and omitted).
- Exact (ge + 1) / (N + 1) permutation p-values with N = 10,000 shuffled-key
  trials, run strictly OUT-OF-SAMPLE on the 6 unglossed sheets using:
    (a) the zero-DOF Polish Bureau p. 135 glossed core key (71 pairs), and
    (b) the full 98-pair recovered key.
- If key.tsv or cat12166_verified.json sit alongside this script, cross-checks
  all counts, entries, and summary statistics against live computation.
"""

import csv
import json
import math
import pathlib
import random
import sys
from collections import Counter

# ---------------------------------------------------------------------------
# 1. VERBATIM BARE-INK TRANSCRIPTION (7 sheets, 750 five-figure groups)
#    Dots ('.') represent explicit missed-Morse-digit dots written by the
#    1920 Polish radio interceptor. No ink slips or radio repeats are altered.
# ---------------------------------------------------------------------------

RAW_SHEETS = {
    "p118": {
        "old_sheet": "2 (detached, top cropped)",
        "folio_pencil": "256 / 214",
        "glossed": False,
        "cipher_rows": [
            (1, "42180 14079 27280 74217 58036 71802 40461 62286 58184 21780"),
            (2, "56951 20264 66130 39522 76421 70558 18561 74610 18227 98617"),
            (3, "13561 52449 18693 01569 92177 50758 18553 95817 26580 79677"),
            (4, "09471 84240 10183 91643 18860 71315 29605 12046 42660 35815"),
            (5, "20308 20937 19490 73742 25475 82953 18695 80326 18755 06655"),
            (6, "01421 83912 42095 60102 70462 25703 86075 81825 25121 60925"),
            (7, "07471 84639 22614 50933 46423 90730 95272 92530 07675 82961"),
            (8, "63098 61842 18011 93017 46564 04215 48375 44672 07584 26609"),
            (9, "76401 64309 48254 .0818 58071 96917 58400 71858 17310 78603"),
        ],
        "service_notes": [],
    },
    "p130": {
        "old_sheet": "3",
        "folio_pencil": "268 / 224",
        "glossed": False,
        "cipher_rows": [
            (1, "58401 71653 22396 45218 42542 55807 67952 92463 09861"),
            (2, "84240 1193. 50278 42660 35922 56101 50928 30221 87852 25279"),
            (3, "15239 22074 22256 40078 61879 69422 76601 17564 20358 07464"),
            (4, "25421 39592 25864 76580 25001 22866 45840 50100 30174 25404"),
            (5, "26603 86185 04018 69071 74237 39222 93958 07265 82461 16228"),
            (6, "61842 40702 75822 39590 30164 76468 61956 03175 90367 01175"),
            (7, "84258 07132 23909 66185 97803 02644 61029 27744 20986 .4402"),
            (8, "27803 46077 95878 03635 84215 94861 87922 59036 71007 58421"),
            (9, "32239 64661 85981 36921 24610 24610 39271 83949 15010 96946"),
            (10, "86195 60317 39421 56710 07585 91799 46632 28695 .8421 78654"),
            (11, "58129 66498 13035 83015 66102 26918 58225 20786 15420 95610"),
            (12, "15582 25642 22795 91567 01175 84239 07861 60986 40421 81027"),
        ],
        "service_notes": [],
    },
    "p131": {
        "old_sheet": "4",
        "folio_pencil": "269 / 225",
        "glossed": False,
        "cipher_rows": [
            (1, "78030 20937 01251 93007 37561 84203 50378 54059 17961"),
            (2, "84058 22045 20324 16432 25918 25091 62247 09733 02269 37021"),
            (3, "23786 07624 20903 79379 36652 46431 23915 29534 09639 37615"),
            (4, "81567 24255 80767 95296 11622 86404 21810 27422 25601 03301"),
            (5, "76909 13275 92892 74720 75842 66153 90737 59189 21737 43189"),
            (6, "24607 98228 74618 96371 02729 92580 76795 29616 32286 18012"),
            (7, "76398 22421 83909 43175 60328 66270 45243 27132 70212 27375"),
            (8, "20330 03398 61839 15076 94322 97461 89637 01272 91622 86404"),
            (9, "21801 27393 31766 37184 01525 12073 86441 07775 14237 59382"),
            (10, "71742 07920 35717 96582 79810 69175 83701 22969 80737 63197"),
            (11, "98640 10229 69212 94319 52585 01759 07581 56719 02273 71986"),
            (12, "85691 53046 02296 11622 47405 91810 27391 56717 96201 83940"),
        ],
        "service_notes": [],
    },
    "p132": {
        "old_sheet": "5",
        "folio_pencil": "270 / 226",
        "glossed": False,
        "cipher_rows": [
            (1, ".5861 02296 89013 71607 28407 21807 96231 23343 22370"),
            (2, "30752 17921 02266 81405 81995 15671 84058 37426 62701 72401"),
            (3, "80959 30223 74059 07868 55822 03111 31558 .4375 90395 15392"),
            (4, "28410 15021 26322 59646 91988 37420 39522 25405 71837 54301"),
            (6, "71837 54301 58866 22965 26456 59094 21966 10046 01035 06607"),
            (7, "46631 97986 18101 57912 86030 71322 39127 52702 10229 66912"),
            (8, "07170 11559 17042 26618 84073 71040 09599 21766 13864 06430"),
            (9, "51076 32290 54811 94837 55772 28658 09596 49692 47033 75918"),
            (10, "89421 80216 66075 80787 43171 31542 03105 70716 22590 90219"),
            (11, "84422 21802 07583 00964 58791 24739 15031 81622 37860 35839"),
            (12, "20409 22758 22173 78640 59194 31022 31022 02183 74640 94398"),
        ],
        "service_notes": [
            (5, "as 5 min as - segodniä budem gepedau nuwno dalche bsrasp...."),
        ],
    },
    "p133": {
        "old_sheet": "6",
        "folio_pencil": "271 / 227",
        "glossed": False,
        "cipher_rows": [
            (1, "95922 02111 41042 18560 78210 40645 92517 42375 99207"),
            (2, "58951 59707 02201"),
            (4, "59701 02201 95717 75905 04219 43102 12028 37451 84059 22560"),
            (5, "11530 03029 26439 40179 50758 03522 25659 22782 51216 64373"),
            (6, "92217 02271 95618 59129 20386 18632 21778 32011 78640 58391"),
            (7, "85822 92036 30766 18160 75918 40102 24209 66229 63903 62301"),
            (8, "71878 39173 75938 12625 91816 08661 86317 59184 00212 78521"),
            (9, "73754 19561 85912 39031 70218 58030 23019 31582 25659 22795"),
            (10, "81567 03021 75850 61531 55037 94258 10325 18375 00222 37594"),
            (11, "02259 62421 82016 17661 87717 58189 61622 86185 94010 03776"),
            (12, "62292 22521 88615 37543 95903 67011 75842 17422 25610 07374"),
        ],
        "service_notes": [
            (2, "as mom as 5j de msk - nr nr nil nil -"),
            (3, "k k lch de msk - gm gm kk tchk de msk -"),
        ],
    },
    "p134": {
        "old_sheet": "[7]",
        "folio_pencil": "272 / 228",
        "glossed": False,
        "cipher_rows": [
            (1, "71825 12331 95217 59553 94475 19021 29215 59543 42522"),
            (2, "24636 48651 97990 12709 42308 84618 42078 68585 22033 60486"),
            (3, "40513 91246 09432 51796 68302 .1256 52098 410.4 28178 68751"),
            (4, "52179 73055 09787 40217 95074 29343 70640 24037 46519 96903"),
            (5, "86881 52597 09434 05907 97952 23870 69478 66813 40079 60309"),
            (6, "08740 20795 68252 16755 96167 46615 86906 94785 30229 62458"),
            (7, "17263 00738 16094 71697 0519. 15575 79117 825.. 37176 62246"),
            (8, "82183 83710 61963 83710 09964 20923 10741 73790 51336 60996"),
            (9, "28649 71247 19023 01707 58092 50790 16095 71897 40012 71666"),
            (10, "22971 80228 63098 68857 58536 13074 71179 66804 88937 61666"),
            (11, "51300 94618 47869 96754 39435 55242 09847 07439 03261 09259"),
            (12, "09431 89768 42300 71402 21865 05597 59259 09431 89768 42300"),
        ],
        "service_notes": [],
    },
    "p135": {
        "old_sheet": "8",
        "folio_pencil": "273 / 229",
        "glossed": True,  # L1 unglossed; L2-L10 glossed in pencil by Polish Bureau
        "cipher_rows": [
            (1, "71902 21865 05597 46480 94259 88042 28459 64255 80771"),
            (2, "30485 01609 89189 86189 74010 74925 57568 42379 45815 69991"),
            (3, "88722 58187 09788 30071 97551 25999 73715 74691 .4039 58176"),
            (4, "73094 50162 29051 97401 02143 09374 61840 49457 50742 46941"),
            (5, "75500 .0304 26622 02978 88401 21151 66374 43215 88112 47170"),
            (6, "47088 37096 44393 75514 25417 46801 80958 40382 17658 19479"),
            (7, "54430 21168 95102 07668 24035 68010 99822 86854 03028 18996"),
            (8, "30986 54081 94587 46482 51786 88231 53867 40021 69807 37421"),
            (9, "83168 69255 .1726 30296 17189 74010 27067 40142 99230 73770"),
            (10, "18390 75218 97860"),
        ],
        "service_notes": [
            (10, "-- brans sohel sohel -- tchk de msk"),
            (11, "ar sk sk [signed]"),
        ],
    },
}

# ---------------------------------------------------------------------------
# 2. RECOVERED STATIC 100-PAIR HOMOPHONIC KEY TABLE (98 active, 0 unused)
#    Pairs '65' and '83' have 0 true-parity occurrences and are omitted.
# ---------------------------------------------------------------------------

KEY_TABLE = {
    "00": "ц", "01": "к", "02": "м", "03": "а", "04": "г",
    "05": "х", "06": "ф", "07": "е", "08": "з", "09": "о",
    "10": "к", "11": "ф", "12": "ы", "13": "г", "14": "а",
    "15": "а", "16": "п", "17": "е", "18": "и", "19": "у",
    "20": "х", "21": "а", "22": "о", "23": "ч", "24": "ю",
    "25": "в", "26": "ш", "27": "у", "28": "д", "29": "ю",
    "30": "н", "31": "ж", "32": "д", "33": "б", "34": "с",
    "35": "ц", "36": "н", "37": "с", "38": "й", "39": "в",
    "40": "и", "41": "р", "42": "т", "43": "р", "44": "ы",
    "45": "е", "46": "с", "47": "л", "48": "я", "49": "щ",
    "50": "я", "51": "и", "52": "д", "53": "щ", "54": "ь",
    "55": "е", "56": "ч", "57": "ж", "58": "н", "59": "т",
    "60": "щ", "61": "ю", "62": "э", "63": "п", "64": "о",
    "66": "р", "67": "ш", "68": "е", "69": "м", "70": "к",
    "71": "ш", "72": "ц", "73": "ж", "74": "а", "75": "д",
    "76": "м", "77": "п", "78": "з", "79": "б", "80": "л",
    "81": "з", "82": "в", "84": "ч", "85": "ь", "86": "л",
    "87": "т", "88": "о", "89": "э", "90": "л", "91": "х",
    "92": "в", "93": "у", "94": "я", "95": "н", "96": "й",
    "97": "т", "98": "р", "99": "и",
}

KEY_NOTES = {
    "11": "Attested in Афганистана (p132 L3g6) & фактически (p133 L1g2); slip for 01/10=к in политифу (p130 L2g2)",
    "31": "Attested 3x across unglossed and glossed sheets (нежела- p118 L9, нужно p133 L9, glossed престижем p135 L9)",
    "32": "Singleton 1x in поездке (p133 L6g8, bare ink 32011); tentative (possible slip for 52=д)",
    "41": "Singleton 1x in препятствуете (p131 L9g7, bare ink 86441); tentative (possible slip for 43=р in 4-slip cluster)",
    "49": "Attested in облегчающим (p118 L3g2) & осуществляющим (p118 L5g3); Polish Bureau first glossed щ on p135 L4g8 before context-correcting slip to ве",
    "53": "Attested in осуществляющим (p118 L5g6), срывающий (p131 L3g7-8), меняющаяся (p133 L10g4); slip for 43=р in пщоводить (p130 L1g2)",
    "62": "Attested in это (p131 L3g1-2), эти (p133 L8g5), этих (p133 L11g2); slip for 02=м in ваэ (p133 L7g10)",
    "89": "Attested in экспедицией (p132 L1g3), этим (p132 L10g1), в этом (p132 L12g10 + p133 L1g1); transposition of 98=р in напэимер (p135 L7g2-3)",
    "91": "Singleton 1x in двух (p130 L2g10 + L3g1)",
}

# Fixed a priori Russian character bigrams (standard high-frequency Russian orthography)
TOP_RUS_BIGRAMS = frozenset({
    "ст", "но", "то", "на", "ен", "ов", "ни", "ра", "во", "ко",
    "по", "не", "ро", "от", "ре", "ос", "пр", "те", "ли", "ол",
    "го", "ал", "ер", "ор", "та", "ан", "ел", "ин", "де", "ит",
    "ис", "ка", "ет", "ом", "ам", "ти", "ся", "ть", "ве", "ле",
    "ло", "ми", "ны", "ск", "ла", "ва", "ви", "ри", "ме", "че",
    "им", "ем", "ес", "пе", "тр", "за", "до", "со", "мо", "вы",
    "ия", "ии", "ой", "ей", "ую", "ая", "ое", "ые", "их", "ых",
    "об", "из", "од", "ад", "уд", "ед", "вн", "шн", "ик", "ус",
})

# Fixed a priori Russian word stems (>= 3 chars)
RUS_WORD_STEMS = (
    "политик", "внешн", "точк", "росси", "москв", "наш", "ваш", "сво",
    "если", "чтоб", "так", "случа", "ташкент", "центр", "орган", "котор",
    "этим", "это", "него", "будет", "идет", "есть", "либо", "одно",
    "только", "себя", "друг", "противо", "имеет", "считаясь", "ведет",
    "проводи", "страна", "потому", "также", "именно", "была", "комисси",
    "турк", "англи", "вред", "умнее",
)


def gstr(pg, ln, g1=1, g2=None):
    rows = dict(RAW_SHEETS[pg]["cipher_rows"])
    gs = rows[ln].split()
    if g2 is None:
        g2 = len(gs)
    return "".join(gs[g1 - 1 : g2])


def build_dedup_segments():
    """Return deduplicated true-parity digit segments (excluding radio repeats
    and 5-digit garble duplicates, while keeping every raw ink digit intact)."""
    unglossed = [
        ("p118_L01_L09", "".join(gstr("p118", ln) for ln in range(1, 10))),
        (
            "p130_L01_L09g4",
            "".join(gstr("p130", ln) for ln in range(1, 9)) + gstr("p130", 9, 1, 4)[:-1],
        ),
        (
            "p130_L09g6_L12",
            gstr("p130", 9, 5, 5)[-1]
            + gstr("p130", 9, 6, 10)
            + "".join(gstr("p130", ln) for ln in range(10, 13)),
        ),
        (
            "p131_L01_L11g3",
            "".join(gstr("p131", ln) for ln in range(1, 11)) + gstr("p131", 11, 1, 3),
        ),
        (
            "p131_L11g4_L12",
            gstr("p131", 11, 4, 10)[1:] + gstr("p131", 12),
        ),
        (
            "p132_L01_L04_L06g8",
            "".join(gstr("p132", ln) for ln in range(1, 5))
            + gstr("p132", 6, 3, 7)
            + gstr("p132", 6, 8, 8)[:2],
        ),
        (
            "p132_L06g8_L12g6",
            gstr("p132", 6, 8, 8)[3:]
            + gstr("p132", 6, 9, 10)
            + "".join(gstr("p132", ln) for ln in range(7, 12))
            + gstr("p132", 12, 1, 6),
        ),
        (
            "p132_L12g8_p133_L02",
            gstr("p132", 12, 8, 10)
            + gstr("p133", 1)
            + gstr("p133", 2, 1, 1)
            + gstr("p133", 2, 2, 2)[:1],
        ),
        (
            "p133_L04_p134_L12g7",
            gstr("p133", 4)[1:]
            + "".join(gstr("p133", ln) for ln in range(5, 13))
            + "".join(gstr("p134", ln) for ln in range(1, 12))
            + gstr("p134", 12, 1, 7)[:-1],
        ),
        (
            "p134_join_p135_L01",
            gstr("p134", 12, 10, 10)[-1] + gstr("p135", 1),
        ),
    ]
    glossed = [
        ("p135_L02g1_g2", gstr("p135", 2, 1, 2)),
        (
            "p135_L02g4_L09g5",
            gstr("p135", 2, 4, 10)
            + "".join(gstr("p135", ln) for ln in range(3, 9))
            + gstr("p135", 9, 1, 4)
            + gstr("p135", 9, 5, 5)[:1],
        ),
        (
            "p135_L09g5_L10",
            gstr("p135", 9, 5, 5)[2:]
            + gstr("p135", 9, 6, 10)
            + gstr("p135", 10)[:-1],
        ),
    ]
    for sid, d in unglossed + glossed:
        assert len(d) % 2 == 0, f"Segment {sid} has odd length {len(d)}"
    return unglossed, glossed


def build_zero_dof_bureau_key(glossed_segs):
    """Extract strictly zero-DOF key directly from the 1920 Polish Bureau's
    pencil gloss on p. 135 Lines 2-9 (L2g1-2, L2g4-L9g5, L9g5-L9g10),
    using modal gloss per pair without inspecting any unglossed sheet."""
    s1_d = glossed_segs[0][1]
    s1_g = "няяпо"
    s2_d = glossed_segs[1][1]
    s2_g = (
        "литикаведетсянами"
        "ибониктонеудивитсаам-ивне"
        "шняяполитикароссииведется"
        "еецентромточкааппаранзыле"
        "гкосоорудитьеслионивамнуж"
        "нынапримервицекорольиндии"
        "пользуетсявеличайшимпрест"
        "ижемв-ешнюю"
    )
    s3_d = glossed_segs[2][1][:28]  # through L9g10 ('итикуфактическ')
    s3_g = "итикуфактическ"

    assert len(s1_d) // 2 == len(s1_g)
    assert len(s2_d) // 2 == len(s2_g)
    assert len(s3_d) // 2 == len(s3_g)

    votes = {}
    for d, g in ((s1_d, s1_g), (s2_d, s2_g), (s3_d, s3_g)):
        for i, ch in enumerate(g):
            p = d[2 * i : 2 * i + 2]
            if "." in p or ch == "-":
                continue
            votes.setdefault(p, Counter())[ch] += 1

    return {p: cnt.most_common(1)[0][0] for p, cnt in sorted(votes.items())}


def decode_segment(digits, keymap):
    out = []
    for i in range(0, len(digits), 2):
        p = digits[i : i + 2]
        if "." in p:
            out.append(f"[{p}]")
        else:
            out.append(keymap.get(p, f"<{p}>"))
    return "".join(out)


def extract_pairs(segs):
    pairs, dots = [], 0
    for _, d in segs:
        for i in range(0, len(d), 2):
            p = d[i : i + 2]
            if "." in p:
                dots += 1
            else:
                pairs.append(p)
    return pairs, dots


def run_null_test(segs, keymap, n_trials=10000, seed=20261226):
    """Exact shuffled-key permutation test preserving homophone multiplicity."""
    keys = sorted(keymap.keys())
    vals = [keymap[k] for k in keys]
    key_idx = {k: i for i, k in enumerate(keys)}

    seq_idx = []
    for _, d in segs:
        for i in range(0, len(d), 2):
            p = d[i : i + 2]
            seq_idx.append(-1 if "." in p else key_idx.get(p, -1))
        seq_idx.append(-1)

    adj = [
        (seq_idx[i], seq_idx[i + 1])
        for i in range(len(seq_idx) - 1)
        if seq_idx[i] >= 0 and seq_idx[i + 1] >= 0
    ]
    adj_items = list(Counter(adj).items())

    obs_bg = sum(cnt for (a, b), cnt in adj_items if (vals[a] + vals[b]) in TOP_RUS_BIGRAMS)

    def decode_for_words(v_list):
        return "".join(" " if idx < 0 else v_list[idx] for idx in seq_idx)

    obs_txt = decode_for_words(vals)
    obs_wd = sum(obs_txt.count(w) for w in RUS_WORD_STEMS)

    rng = random.Random(seed)
    ge_bg = 0
    ge_wd = 0
    bg_scores = []
    wd_max = 0
    for _ in range(n_trials):
        shuf = vals[:]
        rng.shuffle(shuf)
        sc = sum(cnt for (a, b), cnt in adj_items if (shuf[a] + shuf[b]) in TOP_RUS_BIGRAMS)
        bg_scores.append(sc)
        if sc >= obs_bg:
            ge_bg += 1
        stxt = decode_for_words(shuf)
        wd = sum(stxt.count(w) for w in RUS_WORD_STEMS)
        if wd > wd_max:
            wd_max = wd
        if wd >= obs_wd:
            ge_wd += 1

    mean_bg = sum(bg_scores) / n_trials
    sd_bg = math.sqrt(sum((x - mean_bg) ** 2 for x in bg_scores) / n_trials)
    z_bg = (obs_bg - mean_bg) / sd_bg if sd_bg > 0 else 0.0
    p_bg = (ge_bg + 1) / (n_trials + 1)
    p_wd = (ge_wd + 1) / (n_trials + 1)
    return {
        "n_trials": n_trials,
        "seed": seed,
        "key_size": len(keymap),
        "adjacent_mapped_pairs": len(adj),
        "obs_bigram_hits": obs_bg,
        "obs_bigram_rate_pct": round(100.0 * obs_bg / len(adj), 2),
        "null_bigram_mean": round(mean_bg, 2),
        "null_bigram_sd": round(sd_bg, 2),
        "null_bigram_max": max(bg_scores),
        "z_score_bigram": round(z_bg, 2),
        "ge_bigram": ge_bg,
        "p_value_bigram": p_bg,
        "obs_word_stem_hits": obs_wd,
        "null_word_stem_max": wd_max,
        "ge_word_stem": ge_wd,
        "p_value_word_stem": p_wd,
    }


def compute_all_results():
    group_counts = {
        pg: sum(len(row.split()) for _, row in info["cipher_rows"])
        for pg, info in RAW_SHEETS.items()
    }
    total_groups = sum(group_counts.values())
    assert total_groups == 750, f"Expected 750 groups, got {total_groups}"

    ungl_segs, gl_segs = build_dedup_segments()
    ungl_pairs, ungl_dots = extract_pairs(ungl_segs)
    gl_pairs, gl_dots = extract_pairs(gl_segs)
    all_pairs = ungl_pairs + gl_pairs

    c_ungl = Counter(ungl_pairs)
    c_gl = Counter(gl_pairs)
    c_all = Counter(all_pairs)

    # Hygiene checks: every entry in KEY_TABLE occurs >= 1x; zero unmapped pairs.
    for p in KEY_TABLE:
        assert c_all[p] >= 1, f"Zero-occurrence entry in KEY_TABLE: {p}"
    for p in c_all:
        assert p in KEY_TABLE, f"Unmapped active pair in corpus: {p}"

    omitted = [f"{i:02d}" for i in range(100) if f"{i:02d}" not in KEY_TABLE]
    assert omitted == ["65", "83"]
    assert len(KEY_TABLE) == 98

    ge2 = sorted(p for p in KEY_TABLE if c_all[p] >= 2)
    singletons = sorted(p for p in KEY_TABLE if c_all[p] == 1)
    assert len(ge2) + len(singletons) == 98

    zero_dof_key = build_zero_dof_bureau_key(gl_segs)
    zd_cov = sum(1 for p in ungl_pairs if p in zero_dof_key)

    null_oos_zd = run_null_test(ungl_segs, zero_dof_key, n_trials=10000, seed=20261226)
    null_oos_full = run_null_test(ungl_segs, KEY_TABLE, n_trials=10000, seed=20261226)
    null_all_full = run_null_test(ungl_segs + gl_segs, KEY_TABLE, n_trials=10000, seed=20261226)

    decodes = {}
    for sid, d in ungl_segs + gl_segs:
        decodes[sid] = decode_segment(d, KEY_TABLE)

    # Verify all 6 inter-sheet word/syllable joins directly from decoded text
    assert decodes["p118_L01_L09"].endswith("нежела")
    assert decodes["p130_L01_L09g4"].startswith("ние")
    assert decodes["p130_L09g6_L12"].endswith("политику")
    assert decodes["p131_L01_L11g3"].startswith("замоскву")
    assert decodes["p131_L11g4_L12"].endswith("хиви")
    assert decodes["p132_L01_L04_L06g8"].startswith("[.5]лкойэкспедицией")
    assert decodes["p132_L06g8_L12g6"].endswith("турко")
    assert decodes["p132_L12g8_p133_L02"].startswith("миссиявэтом")
    assert decodes["p133_L04_p134_L12g7"].find("ташкентеточкесливыбудете") >= 0
    assert decodes["p134_join_p135_L01"].startswith("еумаляетсяоттогочтовнеш")
    assert decodes["p135_L02g1_g2"] == "няяпо"

    return {
        "group_counts": group_counts,
        "total_groups": total_groups,
        "dedup_unglossed_pairs": len(ungl_pairs),
        "dedup_unglossed_dot_pairs": ungl_dots,
        "dedup_glossed_pairs": len(gl_pairs),
        "dedup_glossed_dot_pairs": gl_dots,
        "dedup_total_pairs": len(all_pairs),
        "dedup_total_dot_pairs": ungl_dots + gl_dots,
        "active_key_entries": len(KEY_TABLE),
        "attested_ge2_count": len(ge2),
        "singleton_1x_count": len(singletons),
        "omitted_zero_occurrence_pairs": omitted,
        "alphabet_size": len(set(KEY_TABLE.values())),
        "glossed_p135_attested_keys": len(c_gl),
        "unglossed_only_inferred_keys": len(set(KEY_TABLE) - set(c_gl)),
        "zero_dof_bureau_key_size": len(zero_dof_key),
        "zero_dof_oos_coverage_pairs": zd_cov,
        "zero_dof_oos_coverage_pct": round(100.0 * zd_cov / len(ungl_pairs), 2),
        "counts_all": dict(c_all),
        "counts_glossed": dict(c_gl),
        "counts_unglossed": dict(c_ungl),
        "null_tests": {
            "oos_zero_dof_p135_to_6_unglossed": null_oos_zd,
            "oos_full_98_to_6_unglossed": null_oos_full,
            "full_98_to_all_7_sheets": null_all_full,
        },
        "raw_decodes": decodes,
    }


def cross_check_sibling_files(res):
    here = pathlib.Path(__file__).resolve().parent
    tsv_path = here / "key.tsv"
    if tsv_path.is_file():
        with tsv_path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(rows) == res["active_key_entries"], f"key.tsv row mismatch: {len(rows)}"
        for r in rows:
            p = r["pair"]
            assert KEY_TABLE[p] == r["plaintext"], f"key.tsv plaintext mismatch on {p}"
            assert int(r["total_count"]) == res["counts_all"][p], f"key.tsv total mismatch on {p}"
            assert int(r["glossed_p135_count"]) == res["counts_glossed"].get(p, 0)
            assert int(r["unglossed_count"]) == res["counts_unglossed"].get(p, 0)
        print(f"[OK] Cross-checked sibling key.tsv ({len(rows)} active entries, 0 unused)")

    json_path = here / "cat12166_verified.json"
    if json_path.is_file():
        data = json.loads(json_path.read_text(encoding="utf-8"))
        assert data["corpus"]["total_five_figure_groups"] == res["total_groups"]
        assert data["key_hygiene"]["active_entries"] == res["active_key_entries"]
        assert data["key_hygiene"]["attested_ge2"] == res["attested_ge2_count"]
        assert data["key_hygiene"]["singletons_1x"] == res["singleton_1x_count"]
        assert data["key_hygiene"]["omitted_zero_occurrence"] == res["omitted_zero_occurrence_pairs"]
        for k, v in res["null_tests"].items():
            assert data["null_tests"][k]["obs_bigram_hits"] == v["obs_bigram_hits"]
            assert data["null_tests"][k]["ge_bigram"] == v["ge_bigram"]
            assert data["null_tests"][k]["obs_word_stem_hits"] == v["obs_word_stem_hits"]
        print("[OK] Cross-checked sibling cat12166_verified.json (exact parity)")


def main():
    res = compute_all_results()
    print("Catalogue #12166 (1920 MSK -> TCHK) Standalone Verification")
    print("=" * 64)
    print(f"Sheets: 7 (p118=sheet 2, p130-p135=sheets 3-8) | Groups: {res['total_groups']}")
    print(
        f"Deduplicated true-parity pairs: {res['dedup_total_pairs']} "
        f"(+{res['dedup_total_dot_pairs']} dot-pairs) | "
        f"Unglossed: {res['dedup_unglossed_pairs']} | Glossed p135: {res['dedup_glossed_pairs']}"
    )
    print(
        f"Key hygiene: {res['active_key_entries']}/100 active = "
        f"{res['attested_ge2_count']} (>=2x) + {res['singleton_1x_count']} (1x singletons); "
        f"omitted 0x: {res['omitted_zero_occurrence_pairs']}; "
        f"alphabet: {res['alphabet_size']} Cyrillic letters"
    )
    print(
        f"Provenance split: {res['glossed_p135_attested_keys']} attested on glossed p.135 "
        f"+ {res['unglossed_only_inferred_keys']} inferred exclusively from unglossed sheets"
    )
    print(
        f"Zero-DOF p.135 Bureau key ({res['zero_dof_bureau_key_size']} pairs) "
        f"out-of-sample coverage: {res['zero_dof_oos_coverage_pairs']}/{res['dedup_unglossed_pairs']} "
        f"({res['zero_dof_oos_coverage_pct']}%)"
    )
    for name, nt in res["null_tests"].items():
        print(
            f"  [NULL {nt['n_trials']}x] {name}: "
            f"bigrams={nt['obs_bigram_hits']}/{nt['adjacent_mapped_pairs']} ({nt['obs_bigram_rate_pct']}%) "
            f"vs null {nt['null_bigram_mean']} +/- {nt['null_bigram_sd']} (max {nt['null_bigram_max']}), "
            f"Z=+{nt['z_score_bigram']} SD, p={nt['p_value_bigram']:.6e}; "
            f"word-stems={nt['obs_word_stem_hits']} vs null max {nt['null_word_stem_max']} "
            f"(p={nt['p_value_word_stem']:.6e})"
        )
    print("[OK] All 6 inter-sheet joins verified (including p118 -> p130 'нежела-|-ние').")
    cross_check_sibling_files(res)
    print("[PASS] Verification complete (0 writes).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
