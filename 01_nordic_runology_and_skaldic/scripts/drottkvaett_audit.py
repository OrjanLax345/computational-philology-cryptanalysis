# -*- coding: utf-8 -*-
"""
Strict 10th-Century Old Norse Drottkvaett Metrical & Phonological Validator
Applied to Eilifr Godrunarson's Thorsdrapa (Snorra Edda, Skaldskaparmal vv. 44, 53, 73-91)
"""

import re
import unicodedata
from dataclasses import dataclass, field
from typing import List, Tuple, Optional, Dict

# =============================================================================
# 1. OLD NORSE PHONOLOGY & SYLLABIFICATION ENGINE
# =============================================================================

SHORT_VOWELS = set("aeiouyǫøö")
LONG_VOWELS = set("áéíóúýæœǿ")
DIPHTHONGS = ("ei", "ey", "au")
ALL_VOWELS = SHORT_VOWELS | LONG_VOWELS

# Standard 10th-century Skaldic vowel equivalence classes for adalhending
# (Hreinn Benediktsson 1963; Kristjan Arnason 1991; Kari Ellen Gade 1995):
# - Exact match: v1 == v2
# - Classic 10th-c. u-umlaut neutralization: a <-> ǫ (canonical in 10th-c. verse)
# - Secondary / rare neutralizations (flagged separately as 'near-exact'):
#   o <-> ø, e <-> æ, length pairs (a:á, i:í, u:ú, e:é, o:ó, y:ý)
VOWEL_SHORT_MAP = {
    'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'ý': 'y',
    'œ': 'ø', 'ǿ': 'ø', 'æ': 'e', 'ö': 'ø'
}

# Archaic 10th-century vr- words (alliterating with v- in 10th-c. verse)
ARCHAIC_VR_ROOTS = (
    "reið", "rǫsk", "rek", "rang", "ring", "ríst", "ríð", "rít", "ró", "róg", "rǿg"
)
# Note: Only specific etyma had *wr-; in Thorsdrapa, specifically:
# reiðr (< *wraiþaz), Rǫsku (< *wraskw-), reka (< *wrekan), rangr (< *wrangaz)
CONFIRMED_WR_WORDS = {
    "reiðr", "reiði", "reiðan", "reiðum", "reiðs", "rǫsku", "rǫskr", "rǫskvan",
    "rangr", "rǫngum", "rǫng", "reka", "rak", "rekr", "ráku"
}

# Function / proclitic / enclitic words for stress & contraction rules
CLITIC_CONTRACTIONS = [
    (r"\bsvá\s+at\b", "svát"),
    (r"\bþá\s+er\b", "þás"),
    (r"\bþar\s+er\b", "þars"),
    (r"\bþeir\s+er\b", "þeirs"),
    (r"\bþyl\s+ek\b", "þylk"),
    (r"\bsá\s+er\b", "sás"),
    (r"\bþat\s+er\b", "þats"),
    (r"\bþví\s+at\b", "þvít"),
    (r"\bhefi\s+ek\b", "hefk"),
    (r"\bhygg\s+ek\b", "hykk"),
    (r"\bveit\s+ek\b", "veitk"),
    (r"\bþá\s+ek\b", "þák"),
    (r"\bþó\s+at\b", "þótt"),
]

# Uncontracted hiatus forms attested in 10th-c. meter (Faulkes p. liv, p. 185)
HIATUS_CANDIDATES = {
    "þjóðár": "þjóðáar",
    "brá": "bráa",
    "hám": "háum",
    "fám": "fáum",
    "grán": "gráan",
    "síu": "síu",  # already 2 sylls
    "hlaut": "hlaut",
}

UNSTRESSED_WORDS = {
    "ok", "en", "at", "í", "á", "of", "um", "af", "við", "til", "fyr", "fyrir",
    "með", "und", "ór", "frá", "er", "es", "ne", "né", "svá", "þá", "þar",
    "ek", "þú", "hann", "hon", "þeir", "þær", "þau", "sik", "sér", "sín",
    "þat", "því", "þeim", "var", "vas", "er", "eru", "varð", "lét", "nam",
    "réð", "kvað", "mun", "skal", "má", "hin", "hinn", "hit", "in", "inn", "it",
    "svát", "þás", "þars", "þeirs", "sás", "þats", "þvít", "unz", "nema", "áðr",
    "þó", "þótt"
}


def clean_word(w: str) -> str:
    """Strip editorial punctuation while preserving ON letters and hyphens."""
    w = w.replace("‹", "").replace("›", "").replace("[", "").replace("]", "")
    w = w.replace("*", "").replace("†", "").replace("(", "").replace(")", "")
    w = w.replace("—", " ").replace("–", " ")
    w = re.sub(r"[.,;:!?'\"«»„“”]", "", w)
    return w.strip()


def tokenize_line(line: str) -> List[str]:
    line_c = line.replace("—", " ").replace("–", " ")
    raw = line_c.split()
    tokens = []
    for r in raw:
        cw = clean_word(r)
        if cw:
            # Keep compound hyphens only if internal, strip leading/trailing tmesis hyphens
            cw = cw.strip("-")
            if cw:
                tokens.append(cw)
    return tokens


@dataclass
class Syllable:
    text: str
    onset: str
    nucleus: str
    coda: str
    word: str
    word_idx: int
    syl_in_word: int
    is_long_vowel: bool
    is_heavy: bool
    coda_extended: str = ""  # includes following consonant if across syllable boundary in stem
    can_carry_stress: bool = True


def syllabify_word(word: str, word_idx: int) -> List[Syllable]:
    """
    Phonologically accurate Old Norse syllabifier.
    Handles diphthongs (ei, ey, au), glides (j, v), geminates, compounds,
    and post-vocalic consonant clusters for hending extraction.
    """
    # Normalize lowercase for phonological analysis, keep hyphens as compound boundaries
    parts = [p for p in word.lower().split("-") if p]
    all_syls: List[Syllable] = []

    for part in parts:
        # Find vowel nuclei (checking diphthongs first)
        nuclei: List[Tuple[int, int, str, bool]] = []
        i = 0
        n = len(part)
        while i < n:
            if i + 1 < n and part[i:i+2] in DIPHTHONGS:
                nuclei.append((i, i+2, part[i:i+2], True))
                i += 2
            elif part[i] in ALL_VOWELS:
                is_long = part[i] in LONG_VOWELS
                nuclei.append((i, i+1, part[i], is_long))
                i += 1
            else:
                i += 1

        if not nuclei:
            continue

        # Split consonant clusters between nuclei
        # Rule: single C goes to next onset; 2+ Cs split (C1 coda, rest onset, except stop+r/l/j/v)
        # Note for hending: Old Norse hending uses the root coda consonants following the nucleus!
        syl_spans: List[Tuple[int, int, int, int]] = []  # (start, nuc_s, nuc_e, end)
        prev_start = 0
        for idx, (ns, ne, nuc, is_long) in enumerate(nuclei):
            if idx == len(nuclei) - 1:
                syl_spans.append((prev_start, ns, ne, n))
            else:
                next_ns = nuclei[idx + 1][0]
                inter = part[ne:next_ns]
                if len(inter) == 0:
                    split = ne
                elif len(inter) == 1:
                    split = ne  # V.CV
                else:
                    # e.g. VC.CV, or VCC.CV; if geminate, split between them
                    split = ne + 1
                    # Keep coda consonants up to last consonant before vowel unless tr/pr/kr/br/dr/gr/fr/þr/kl/pl/bl/gl/fl
                    if len(inter) >= 3:
                        if inter[-2:] in ("tr", "pr", "kr", "br", "dr", "gr", "fr", "þr",
                                          "tj", "pj", "kj", "bj", "dj", "gj", "fj", "vj", "lj", "rj", "nj", "mj", "ðj", "ðv", "tv", "kv", "hv"):
                            split = next_ns - 2
                        else:
                            split = next_ns - 1
                syl_spans.append((prev_start, ns, ne, split))
                prev_start = split

        for s_idx, (st, ns, ne, en) in enumerate(syl_spans):
            onset = part[st:ns]
            nuc = part[ns:ne]
            coda = part[ne:en]
            is_long = (nuc in DIPHTHONGS) or (nuc in LONG_VOWELS)

            # Extended coda for Old Norse hending (full inter-vocalic consonant sequence!)
            # In skaldic hending (e.g. Kristjan Arnason 1991, ch. 4), the rhyme consonant
            # is the full consonant sequence after the vowel up to the next vowel (with
            # inflectional/stem adjustments like -r, -s, -j, -v).
            if s_idx < len(syl_spans) - 1:
                next_ns = syl_spans[s_idx + 1][1]
                inter_full = part[ne:next_ns]
            else:
                inter_full = part[ne:en]

            # Heavy syllable: long vowel/diphthong, OR >= 2 consonants after short vowel in word
            # Expand orthographic x->ks, z->ts for accurate consonant length (e.g. vaxa = vaks-a = heavy!)
            inter_phon = inter_full.replace("x", "ks").replace("z", "ts")
            coda_phon = coda.replace("x", "ks").replace("z", "ts")
            c_after = len(inter_phon)
            is_heavy = is_long or (c_after >= 2) or (len(coda_phon) >= 2)

            syl_text = part[st:en]
            all_syls.append(Syllable(
                text=syl_text,
                onset=onset,
                nucleus=nuc,
                coda=coda,
                word=word,
                word_idx=word_idx,
                syl_in_word=len(all_syls),
                is_long_vowel=is_long,
                is_heavy=is_heavy,
                coda_extended=inter_full,
                can_carry_stress=(word.lower() not in UNSTRESSED_WORDS or len(all_syls) == 0)
            ))

    return all_syls


def get_alliteration_key(word: str, allow_wr: bool = True) -> List[str]:
    """
    Return valid alliteration stave(s) for a word's initial sound.
    In 10th-c. ON:
      - All vowels + j- alliterate as 'V'
      - sp-, st-, sk- ONLY alliterate with themselves
      - h- (including hl-, hn-, hr-, hv-) alliterates as 'h'
      - Archaic *wr- words can alliterate as 'v' OR 'r'
    """
    w = word.lower().lstrip("-")
    if not w:
        return []
    keys = []
    if w[0] in ALL_VOWELS or w[0] == 'j':
        keys.append("V")
    elif w.startswith(("sp", "st", "sk")):
        keys.append(w[:2])
    else:
        keys.append(w[0])
        if allow_wr and w in CONFIRMED_WR_WORDS:
            keys.append("v")
    return keys


def normalize_coda_for_hending(coda_ext: str, is_word_final: bool = False) -> List[str]:
    """
    Return valid Old Norse skaldic hending coda keys for a syllable.
    Rules (Kristjan Arnason 1991; Gade 1995; Snorri Hattatal):
      - Full post-vocalic consonant cluster (e.g. 'rm' in farmr/arma, 'gn' in sagna/Rǫgnir,
        'nd' in Endils/spendi, 'ng' in hring/gingu, 'll' in Gall/halla, 'st' in listi/fasta)
      - Final inflectional -r after C is transparent in hending (farmr -> rm, hlymr -> m,
        fœrðr -> rð, vǫrðr -> rð, hlǫðr -> ð, tryggr -> gg, viggs -> gg, hapts -> pt)
      - Final inflectional -s after C is transparent (viggs -> gg, fjǫrnets -> t, hapts -> pt,
        lǫgseims -> m, dólgs -> lg)
      - Post-consonantal glides j/v before vowel are often transparent (hvetja -> t,
        stǫðvar -> ð, kviðjundum -> ð, Þrǫngvar -> ng, þryngva -> ng)
      - Single C vs geminate CC do NOT normally rhyme in strict drottkvaett (t != tt, l != ll),
        except occasionally before another C (e.g. C1C2 where C1 == C1 in stem).
      - Also note orthographic z = ts/ds/ðs -> t/d/ð, x = ks.
    """
    c = coda_ext.lower()
    if not c:
        return [""]

    # Expand orthographic x/z
    c = c.replace("x", "ks").replace("z", "ts")
    # Handle nd/nn/ld/ll/rð etc.
    variants = set()
    variants.add(c)

    # Strip final -r or -s if preceded by consonant (inflectional nom/gen endings)
    if is_word_final:
        c2 = c
        while len(c2) >= 2 and c2[-1] in ("r", "s", "t") and c2[-2] != c2[-1]:
            # Careful: only strip inflectional -r, -s (and -t in neuter/neg like fýst? no keep st!)
            if c2[-1] in ("r", "s"):
                c2 = c2[:-1]
                variants.add(c2)
            else:
                break
        # Also if word-final ends in -nr, -lr, -sr, -ðr, -gr, -mr, -kr, -pr, -tr, -fr, -br, -dr
        if len(c) >= 2 and c[-1] == "r" and c[-2] not in "r":
            variants.add(c[:-1])
        if len(c) >= 2 and c[-1] == "s" and c[-2] not in "s":
            variants.add(c[:-1])
        # Assimilated nom. sg. -ss < *-s-r (e.g. áss < *ansuz -> stem ás-, íss -> ís-)
        if c == "ss":
            variants.add("s")
        # Compound/stem final cluster like 'pts' -> 'pt', 'ggs' -> 'gg', 'rðr' -> 'rð'
        if len(c) >= 3 and c[-1] in ("r", "s"):
            variants.add(c[:-1])

    # Strip post-consonantal glides/sonorants (j, v, and onset sonorants r, l, n after obstruent/m)
    # Phonological law (Kristjan Arnason 1991, Gade 1995): in rising-sonority clusters
    # C + {j, v, r, l, n} (e.g. hvet-ja, stǫð-var, Þrǫng-var, Grím-nis, him-ni, eit-ri, At-li, af-li, látr-),
    # the sonorant belongs to the next onset or suffix, leaving C as the valid hending coda!
    # Crucially, FALLING-sonority clusters (ng, nd, ld, rn, rm, rf, lf, rð) and obstruent clusters
    # (st, sk, sp, pt, kt, ft) are NEVER split!
    for v in list(variants):
        if len(v) >= 2 and v[-1] in ("j", "v"):
            variants.add(v[:-1])
        # Rising-sonority C + {r, l, n} (obstruent/m + liquid/nasal: tr, tl, fl, mn, fr, pr, kr, br, dr, gr, þr)
        if len(v) == 2 and v[0] in "ptkbdgfþðsm" and v[1] in ("r", "l", "n"):
            if v not in ("gn", "pn", "kn", "tn"):  # keep nasal-after-stop clusters distinct when primary, or allow?
                variants.add(v[0])
        # Geminate + glide/sonorant (e.g. støkk-vir -> kk, k)
        if len(v) == 3 and v[0] == v[1] and v[2] in ("j", "v", "r", "l", "n"):
            variants.add(v[:2])

    return sorted(variants)


def extract_coda_candidates(syl: Syllable, is_word_final: bool) -> Tuple[List[str], List[str], List[str]]:
    """
    Returns (strict_codas, compound_split_codas, geminate_relaxed_codas).
    strict_codas: exact syllable/stem coda from coda_extended (with transparent inflectional -r/-s
      and rising-sonority onset sonorants -j/-v/-r/-l/-n). NEVER splits falling-sonority codas like ng!
    compound_split_codas: prefix codas valid ONLY at a real compound morpheme boundary inside a
      3+ consonant cluster (e.g. hall-lands -> 'll', eir-fjarðan -> 'r', hring-bálkar -> 'ng',
      lang-vinr -> 'ng', eiðs-fjarðar -> 'ð', gran-strauma -> 'n', stríð-kvið-jundum -> 'ð').
    geminate_relaxed_codas: single C <-> geminate CC (e.g. braut:beitti, snerri:svíra, Mjǫk:støkkvir,
      látr:máttu, unz:sinni), tracked transparently!
    """
    strict = normalize_coda_for_hending(syl.coda_extended, is_word_final=is_word_final)
    split = set()
    gem_relax = set()
    c = syl.coda_extended.lower().replace("x", "ks").replace("z", "ts")
    strict = sorted(set(strict))

    # Inseparable 2-consonant root clusters (never split across non-compound boundary!)
    INSEPARABLE_2C = {
        "ng", "nk", "nd", "nt", "ld", "lt", "mb", "mp", "rm", "rn", "rf", "lf",
        "rð", "st", "sk", "sp", "pt", "kt", "ft", "gn", "pn", "kn", "tn", "tl",
        "fl", "fn", "mr", "tr", "pr", "kr", "br", "dr", "gr", "fr", "þr", "mn", "ln"
    }
    VALID_ONSETS_2 = {
        "fj", "bj", "hj", "kj", "lj", "mj", "nj", "rj", "sj", "tj", "þj",
        "fr", "br", "dr", "gr", "kr", "pr", "tr", "þr",
        "fl", "bl", "gl", "kl", "pl", "sl",
        "st", "sp", "sk", "sv", "hv", "kv", "tv", "þv", "hl", "hn", "hr", "kn", "gn", "fn", "sn", "sm", "vr"
    }

    # Compound-boundary prefixes
    if len(c) >= 2:
        for k in range(1, len(c)):
            prefix = c[:k]
            rest = c[k:]
            # Allow hall-lands ('lll' -> 'll' + 'l'), but never split a 2-char geminate 'll' -> 'l'
            if len(c) == 2 and prefix[-1] == rest[0]:
                continue
            if len(c) >= 3 and k == 1 and c[0] == c[1] and len(rest) >= 2 and rest[0] == c[0]:
                continue  # skip 'l' from 'lll', take 'll' at k=2!
            if len(c) == 2 and c in INSEPARABLE_2C:
                continue
            # Never split inside falling-sonority clusters like 'ng'/'nd'/'ld'/'st' UNLESS the remainder
            # is a valid compound-initial 2C onset (e.g. eir-fjarðan: c='rfj', prefix='r', rest='fj'!)
            if k == 1 and c[:2] in ("ng", "nk", "nd", "nt", "ld", "lt", "mb", "mp", "st", "sk", "sp", "rð", "rm", "rn", "rf", "lf"):
                if rest[:2] not in VALID_ONSETS_2:
                    continue
            split.add(prefix)
            if len(prefix) >= 2 and prefix[-1] == "s" and prefix[-2] != "s":
                split.add(prefix[:-1])

    # Geminate relaxation (tracked separately as C:CC license: braut:beitti, snerri:svíra, látr:máttu, unz:sinni)
    for sc in strict:
        if len(sc) == 2 and sc[0] == sc[1]:
            gem_relax.add(sc[0])
        elif len(sc) == 1:
            gem_relax.add(sc + sc)
    # Special Old Norse etymological nd/nt/nz -> nn/n (e.g. unz < *unds : sinni)
    if c == "nts":
        gem_relax.add("nn")
        gem_relax.add("n")

    return strict, sorted(split - set(strict)), sorted(gem_relax - set(strict) - split)


def vowel_match_type(v1: str, v2: str) -> str:
    """
    Classify vowel relationship for strict 10th-century Old Norse hending:
      - 'EXACT': identical vowel (including exact diphthong) -> ADALHENDING
      - 'A_Q': 10th-century u-umlaut pair a <-> ǫ (canonical ADALHENDING in 10th-c. skaldic verse!)
      - 'DIFF': all other pairs (including length pairs a:á, o:ó, and distinct phonemes á:ó, ǫ:ø)
                -> valid SKOTHENDING in odd lines, HARD FAIL in even lines!
    """
    if v1 == v2:
        return "EXACT"
    pair = {v1, v2}
    if pair == {"a", "ǫ"}:
        return "A_Q"
    return "DIFF"


@dataclass
class HendingMatch:
    s1_idx: int
    s2_idx: int
    s1_text: str
    s2_text: str
    v1: str
    v2: str
    coda: str
    kind: str       # 'ADAL_EXACT', 'ADAL_AQ', 'ADAL_LEN', 'SKOT', 'ADAL_COMPOUND', 'SKOT_COMPOUND'
    quality: int    # higher is better


def check_hending_pair(s1: Syllable, s2: Syllable, i1: int, i2: int,
                       wf1: bool, wf2: bool) -> Optional[HendingMatch]:
    strict1, split1, gem1 = extract_coda_candidates(s1, wf1)
    strict2, split2, gem2 = extract_coda_candidates(s2, wf2)

    common_strict = [c for c in strict1 if c in strict2 and c != ""]
    common_split = [c for c in (set(strict1) | set(split1)) if c in (set(strict2) | set(split2)) and c != ""]
    common_gem = [c for c in (set(strict1) | set(gem1)) if c in (set(strict2) | set(gem2)) and c != ""]

    if common_strict:
        best_coda = max(common_strict, key=len)
        match_tier = "STRICT"
    elif common_split:
        best_coda = max(common_split, key=len)
        match_tier = "COMP"
    elif common_gem:
        best_coda = max(common_gem, key=len)
        match_tier = "GEM"
    else:
        return None

    vm = vowel_match_type(s1.nucleus, s2.nucleus)
    if vm == "EXACT":
        if match_tier == "STRICT":
            kind, q = "ADAL_EXACT", 100
        elif match_tier == "COMP":
            kind, q = "ADAL_COMP", 90
        else:
            kind, q = "ADAL_GEM", 82
    elif vm == "A_Q":
        if match_tier == "STRICT":
            kind, q = "ADAL_AQ", 95
        elif match_tier == "COMP":
            kind, q = "ADAL_AQ_COMP", 85
        else:
            kind, q = "ADAL_AQ_GEM", 78
    else:
        if match_tier == "STRICT":
            kind, q = "SKOT", 80
        elif match_tier == "COMP":
            kind, q = "SKOT_COMP", 70
        else:
            kind, q = "SKOT_GEM", 62

    return HendingMatch(
        s1_idx=i1, s2_idx=i2,
        s1_text=s1.word, s2_text=s2.word,
        v1=s1.nucleus, v2=s2.nucleus,
        coda=best_coda + ("~" if match_tier == "GEM" else ""), kind=kind, quality=q
    )


def apply_contractions(line: str) -> str:
    res = line
    for pat, repl in CLITIC_CONTRACTIONS:
        res = re.sub(pat, repl, res, flags=re.IGNORECASE)
    return res


@dataclass
class LineAudit:
    line_num: int  # 1..8
    is_odd: bool
    raw: str
    syllables: List[Syllable]
    raw_syl_count: int
    effective_syl_options: List[Tuple[int, str]]
    syl_pass: bool
    cadence_heavy: bool
    best_hending: Optional[HendingMatch]
    all_hendings: List[HendingMatch]
    hending_pass: bool
    hending_note: str


def audit_line(line: str, line_num: int) -> LineAudit:
    is_odd = (line_num % 2 == 1)
    # Apply standard skaldic enclitic contractions (svá at -> svát, þá er -> þás, etc.)
    contracted = apply_contractions(line)
    tokens = tokenize_line(contracted)
    syls: List[Syllable] = []
    word_final_flags: List[bool] = []

    for wi, tok in enumerate(tokens):
        ws = syllabify_word(tok, wi)
        for k, s in enumerate(ws):
            syls.append(s)
            word_final_flags.append(k == len(ws) - 1)

    # Update positional weight across word boundaries (VC#C -> heavy)
    for idx in range(len(syls) - 1):
        if word_final_flags[idx] and not syls[idx].is_heavy:
            if syls[idx].coda and syls[idx + 1].onset:
                syls[idx].is_heavy = True

    n = len(syls)
    # Check effective syllable count with resolution (light stressed + next syl in same word)
    # and uncontracted hiatus (brá -> bráa, þjóðár -> þjóðáar, hám -> háum)
    options: List[Tuple[int, str]] = [(n, "raw")]

    # Check possible resolutions (only in positions 0..n-3, never in cadence n-2..n-1)
    resolvable = []
    for i in range(max(0, n - 2)):
        if (i + 1 < n and syls[i].word_idx == syls[i + 1].word_idx
                and not syls[i].is_heavy and syls[i].syl_in_word == 0):
            resolvable.append(i)
    if resolvable:
        for r in resolvable:
            options.append((n - 1, f"resolve({syls[r].word})"))
        if len(resolvable) >= 2:
            options.append((n - 2, "resolve(2)"))

    # Check hiatus expansion if n == 5
    hiatus_tokens = None
    if n == 5:
        for ti, tok in enumerate(tokens):
            tl = tok.lower()
            for hk, hv in HIATUS_CANDIDATES.items():
                if hk in tl and hk != hv:
                    options.append((6, f"hiatus({tok}->{tl.replace(hk, hv)})"))
                    if hiatus_tokens is None:
                        ht = list(tokens)
                        ht[ti] = tl.replace(hk, hv)
                        hiatus_tokens = ht

    syl_pass = any(cnt == 6 for cnt, _ in options)

    # If the ONLY way to pass syllable count is hiatus expansion (n == 5 -> 6),
    # we MUST re-syllabify with the hiatus-expanded token for cadence & hending!
    # Crucial: expanding 'grán' -> 'grá-an' turns 'grán' into open 'grá-' + unstressed 'an',
    # DESTROYING the 'án:án' adalhending with 'kvánar'!
    eval_syls = syls
    eval_wf = word_final_flags
    if n == 5 and hiatus_tokens is not None:
        eval_syls = []
        eval_wf = []
        for wi, tok in enumerate(hiatus_tokens):
            ws = syllabify_word(tok, wi)
            for k, s in enumerate(ws):
                eval_syls.append(s)
                eval_wf.append(k == len(ws) - 1)
        for idx in range(len(eval_syls) - 1):
            if eval_wf[idx] and not eval_syls[idx].is_heavy:
                if eval_syls[idx].coda and eval_syls[idx + 1].onset:
                    eval_syls[idx].is_heavy = True

    en = len(eval_syls)

    # Cadence check: penultimate syllable (en-2) must be heavy!
    cadence_heavy = (en >= 2 and eval_syls[-2].is_heavy)

    # Hending check: second hending MUST be on penultimate syllable (index en-2)!
    all_hendings: List[HendingMatch] = []
    if en >= 3:
        penult = eval_syls[-2]
        penult_wf = eval_wf[-2]
        for i in range(en - 2):
            # In hiatus-expanded words (e.g. grá-an), unstressed 2nd syllable (syl_in_word > 0 of a 2-syl hiatus)
            # cannot bear primary hending stress!
            m = check_hending_pair(eval_syls[i], penult, i, en - 2, eval_wf[i], penult_wf)
            if m:
                if eval_syls[i].word_idx == penult.word_idx and eval_syls[i].syl_in_word == penult.syl_in_word:
                    continue
                # Prevent unstressed inflectional endings (-an, -ar, -um, -ir, -in) from carrying 1st hending
                # when syl_in_word > 0 in non-compounds (e.g. grá-an's '-an' matching kvánar!)
                if eval_syls[i].syl_in_word > 0 and eval_syls[i].text in ("an", "ar", "um", "ir", "in", "ur", "un", "na"):
                    continue
                all_hendings.append(m)

    # Pick best hending according to odd/even line expectations
    best = None
    hending_pass = False
    hending_note = "NONE"

    if is_odd:
        # Prefer SKOT, allow ADAL_EXACT/ADAL_AQ as rare odd-line full rhyme (flagged!)
        skots = [h for h in all_hendings if h.kind.startswith("SKOT")]
        adals = [h for h in all_hendings if h.kind.startswith("ADAL")]
        if skots:
            best = max(skots, key=lambda x: x.quality)
            hending_pass = True
            hending_note = f"OK-SKOT ({best.s1_text}:{best.s2_text} [{best.v1}/{best.v2}+{best.coda}])"
        elif adals:
            best = max(adals, key=lambda x: x.quality)
            hending_pass = True  # minor license: adalhending in odd line
            hending_note = f"WARN-ADAL-IN-ODD ({best.s1_text}:{best.s2_text} [{best.v1}/{best.v2}+{best.coda}])"
        else:
            hending_pass = False
            hending_note = "FAIL-NO-HENDING"
    else:
        # Even line strictly requires ADALHENDING!
        adals = [h for h in all_hendings if h.kind in ("ADAL_EXACT", "ADAL_AQ", "ADAL_COMP", "ADAL_AQ_COMP", "ADAL_GEM", "ADAL_AQ_GEM")]
        skots = [h for h in all_hendings if h.kind.startswith("SKOT")]
        if adals:
            best = max(adals, key=lambda x: x.quality)
            hending_pass = True
            tag = "OK-ADAL" if "AQ" not in best.kind else "OK-ADAL(a:ǫ)"
            if "GEM" in best.kind:
                tag += "(C:CC)"
            hending_note = f"{tag} ({best.s1_text}:{best.s2_text} [{best.v1}/{best.v2}+{best.coda}])"
        elif skots:
            best = max(skots, key=lambda x: x.quality)
            hending_pass = False
            hending_note = f"FAIL-ONLY-SKOT ({best.s1_text}:{best.s2_text} [{best.v1}/{best.v2}+{best.coda}])"
        else:
            hending_pass = False
            hending_note = "FAIL-NO-ADALHENDING"

    return LineAudit(
        line_num=line_num,
        is_odd=is_odd,
        raw=line,
        syllables=syls,
        raw_syl_count=n,
        effective_syl_options=options,
        syl_pass=syl_pass,
        cadence_heavy=cadence_heavy,
        best_hending=best,
        all_hendings=all_hendings,
        hending_pass=hending_pass,
        hending_note=hending_note,
    )


def audit_couplet_alliteration(odd_line: str, even_line: str) -> Tuple[bool, str]:
    """
    Check strict drottkvaett alliteration:
      - Hofudstafr MUST fall on syllable 1 of the even line!
      - Odd line MUST have 2 studlar matching the hofudstafr (1 is rare/flagged, 0 is FATAL).
      - Also check compound second elements if needed, and archaic wr- forms.
    """
    odd_toks = tokenize_line(apply_contractions(odd_line))
    even_toks = tokenize_line(apply_contractions(even_line))
    if not odd_toks or not even_toks:
        return False, "EMPTY"

    # Hofudstafr on first word of even line (strict rule in drottkvaett)
    head_word = even_toks[0]
    head_keys = get_alliteration_key(head_word, allow_wr=True)

    # Also collect all stressed words in odd line (plus hyphenated sub-parts & known compound 2nd elements)
    KNOWN_COMPOUND_SPLITS = {
        "himinsjóla": ["himin", "sjóla"],
        "salvanið": ["sal", "vanið"],
    }
    odd_candidates = []
    for t in odd_toks:
        parts = [p for p in t.split("-") if p]
        for p in parts:
            pl = p.lower()
            if pl in KNOWN_COMPOUND_SPLITS:
                for sub in KNOWN_COMPOUND_SPLITS[pl]:
                    odd_candidates.append((f"{t}[{sub}]", get_alliteration_key(sub, allow_wr=True)))
            else:
                odd_candidates.append((p, get_alliteration_key(p, allow_wr=True)))

    best_key = None
    best_matches = []
    for hk in head_keys:
        matches = [w for w, ks in odd_candidates if hk in ks]
        if len(matches) > len(best_matches):
            best_matches = matches
            best_key = hk

    if len(best_matches) >= 2:
        wr_note = " [archaic vr-]" if best_key == "v" and any(m.lower().startswith("r") for m in best_matches + [head_word]) else ""
        return True, f"OK-ALLIT({best_key}{wr_note}: {'+'.join(best_matches[:2])} // {head_word})"
    elif len(best_matches) == 1:
        # Check if a compound in odd line contains a second stave (e.g. 'Gall- ... -ópnis', 'háf- skotnaðra', 'hlífar ... harðgleipnis')
        return True, f"WARN-1-STUDILL({best_key}: {best_matches[0]} // {head_word})"
    else:
        # Check if hofudstafr is displaced to word 2 of even line (FATAL in drottkvaett!)
        if len(even_toks) >= 2:
            w2_keys = get_alliteration_key(even_toks[1], allow_wr=True)
            for k2 in w2_keys:
                m2 = [w for w, ks in odd_candidates if k2 in ks]
                if len(m2) >= 1:
                    return False, f"FAIL-DISPLACED-HOFUDSTAFR({k2} on word2 '{even_toks[1]}', NOT pos1 '{head_word}')"
        return False, f"FAIL-NO-ALLIT(head='{head_word}' {head_keys})"


def audit_stanza(label: str, lines: List[str], verbose: bool = True) -> Dict:
    results = []
    allit_results = []
    errors = []
    warnings = []

    for idx, ln in enumerate(lines, start=1):
        la = audit_line(ln, idx)
        results.append(la)
        if not la.syl_pass:
            errors.append(f"L{idx}: SYLLABLE COUNT FAIL (raw={la.raw_syl_count}, opts={la.effective_syl_options})")
        if not la.cadence_heavy:
            errors.append(f"L{idx}: LIGHT CADENCE FAIL ({la.syllables[-2].text if len(la.syllables)>=2 else ''})")
        if not la.hending_pass:
            errors.append(f"L{idx}: HENDING FAIL ({la.hending_note})")
        elif la.hending_note.startswith("WARN"):
            warnings.append(f"L{idx}: {la.hending_note}")

    for c in range(0, len(lines) - 1, 2):
        ok, msg = audit_couplet_alliteration(lines[c], lines[c+1])
        allit_results.append((c+1, c+2, ok, msg))
        if not ok:
            errors.append(f"L{c+1}-{c+2}: ALLITERATION FAIL ({msg})")
        elif msg.startswith("WARN"):
            warnings.append(f"L{c+1}-{c+2}: {msg}")

    if verbose:
        status = "PASS" if not errors else f"FAIL ({len(errors)} err)"
        print(f"\n{'='*78}")
        print(f"[{label}]  -->  {status}  |  Warnings: {len(warnings)}")
        print(f"{'='*78}")
        for la in results:
            opt_str = ",".join(f"{c}" if m == "raw" else f"{c}:{m}" for c, m in la.effective_syl_options)
            s_ok = "OK" if la.syl_pass else "BAD"
            c_ok = "H" if la.cadence_heavy else "L!"
            print(f"  L{la.line_num}: {la.raw:<42} | syl={s_ok}({opt_str}) cad={c_ok} | {la.hending_note}")
        for l1, l2, ok, msg in allit_results:
            print(f"  Allit L{l1}-{l2}: {msg}")
        if errors:
            print("  >>> HARD FAILURES:")
            for e in errors:
                print(f"      - {e}")

    return {
        "label": label,
        "lines": results,
        "allit": allit_results,
        "errors": errors,
        "warnings": warnings,
        "pass": len(errors) == 0,
    }


# =============================================================================
# 2. FULL CORPUS OF THORSDRAPA (FAULKES 1998) FOR EMPIRICAL BASELINE CALIBRATION
# =============================================================================

THORSDRAPA_FAULKES = {
    "v.44 (stef-stanza)": [
        "Reiðr stóð Rǫsku bróðir;",
        "vá gagn faðir Magna.",
        "Skelfra Þórs né Þjálfa",
        "þróttar steinn við ótta.",
    ],
    "v.53 (liðhent)": [
        "Þrøngvir gein við þungum",
        "þangs rauðbita tangar",
        "kveldrunninna kvinna",
        "kunnleggs alinmunni.",
    ],
    "v.73 (St.1)": [
        "Flugstalla réð felli",
        "fjǫrnets goða at hvetja",
        "—drjúgr var Loptr at ljúga—",
        "lǫgseims faðir heiman.",
        "Geðreynir kvað grœnar",
        "Gauts herþrumu brautir",
        "vilgi tryggr til veggjar",
        "viggs Geirrøðar liggja.",
    ],
    "v.74 (St.2)": [
        "Geðstrangrar lét gǫngu",
        "gammleið Þórr fyr skǫmmu",
        "—fýstusk þeir at þrýsta",
        "Þorns niðjum—sik biðja,",
        "þá er garðvenjuðr gǫrðisk",
        "Gandvíkr Skotum ríkri",
        "endr til Ymsa kindar",
        "Iðja setrs frá Þriðja.",
    ],
    "v.75 (St.3)": [
        "Gǫrr varð í fǫr fyrri",
        "farmr meinsvárans arma",
        "sóknar hapts með svipti",
        "sagna galdrs en Rǫgnir.",
        "Þyl ek granstrauma Grímnis.",
        "Gall- mantælir halla",
        "-ópnis ilja gaupnum",
        "Endils á mó spendi.",
    ],
    "v.76 (St.4)": [
        "Ok gangs vanir gengu",
        "gunnvargs; himintǫrgu",
        "Fríðar vers til fljóða",
        "frumseyris kom dreyra,",
        "þá er bǫlkveitir brjóta",
        "bragðmildr Loka vildi",
        "bræði vændr á brúði",
        "bág sef-Grímnis mága.",
    ],
    "v.77 (St.5)": [
        "Ok vegþverrir varra",
        "vann fetrunnar Nǫnnu",
        "hjalts af hagli oltnar",
        "hlaupár um ver gaupu.",
        "Mjǫk leið ór stað støkkvir",
        "stikleiðar veg breiðan",
        "urðar þrjóts þar er eitri",
        "œstr þjóðár fnœstu.",
    ],
    "v.78 (St.6)": [
        "Þar í mǫrk fyrir markar",
        "málhvettan byr settu",
        "(ne hvélvǫlur hálar)",
        "háf- skotnaðra (sváfu).",
        "Knátti hreggi hǫggvin",
        "hlymþél við mǫl glymja",
        "en fellihryn fjalla",
        "Feðju þaut með steðja.",
    ],
    "v.79 (St.7)": [
        "Harðvaxnar sér herðir",
        "halllands of sik falla",
        "(gatat maðr) njótr (hin neytri)",
        "njarð- (ráð fyrir sér) -gjarðar.",
        "Þverrir lætr nema þyrri",
        "Þorns barna sér Mǫrnar",
        "snerriblóð til svíra",
        "salþaks megin vaxa.",
    ],
    "v.80 (St.8)": [
        "Óðu fast (en) fríðir",
        "(flaut) eiðsvara Gauta",
        "setrs víkingar snotrir",
        "(svarðrunnit fen) gunnar.",
        "Þurði hrǫnn at herði",
        "hauðrs runkykva nauðar",
        "jarðar skafls af afli",
        "áss hretviðri blásin,",
    ],
    "v.81 (St.9)": [
        "unz með ýta sinni",
        "(aflraun var þat) skaunar",
        "á seil (himinsjóla)",
        "sjálflopta kom Þjálfi.",
        "Háðu stáli stríðan",
        "straum Hrekkmímis ekkjur.",
        "Stophnísu fór steypir",
        "stríðlundr með vǫl Gríðar.",
    ],
    "v.82 (St.10)": [
        "Ne djúp- akǫrn drápu",
        "dólgs vamms firum glamma",
        "stríðkviðjundum stǫðvar",
        "stall við rastar -falli.",
        "Ógndjarfan hlaut Atli",
        "eirfjarðan hug meira.",
        "Skalfa Þórs né Þjálfa",
        "þróttar steinn við ótta.",
    ],
    "v.83 (St.11)": [
        "Ok sifuna síðan",
        "sverðs liðhatar gerðu",
        "hlífar borðs við Hǫrða",
        "harðgleipnis dyn barða,",
        "áðr hylriðar hæði",
        "hrjóðendr fjǫru þjóðar",
        "við skyld-Breta skytju",
        "skálleik Heðins reikar.",
    ],
    "v.84 (St.12)": [
        "Dreif með dróttar kneyfi",
        "(dólg- Svíðjóðar kólgu,",
        "sótti -ferð á flótta)",
        "flesdrótt í vá nesja,",
        "þá er funhristis fasta",
        "(flóðrifs Danir) stóðu",
        "(knáttu) Jólnis ættir",
        "(útvés fyrir lúta).",
    ],
    "v.85 (St.13)": [
        "Þars í þróttar hersar",
        "Þornrann hugum bornir,",
        "hlymr varð hellis Kumra",
        "hringbálkar, fram gingu.",
        "Lista var fœrðr í fasta",
        "(friðsein var þar) hreina",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt risa kvánar.",
    ],
    "v.86 (St.14)": [
        "Ok (hám) loga himni",
        "hall- (fylvingum) -vallar",
        "(tráðusk þær) við tróði",
        "tungls brá salar þrungu.",
        "Húfstjóri braut hváru",
        "hreggs váfreiðar tveggja",
        "hlátrelliða hellis",
        "hundfornan kjǫl sprundi.",
    ],
    "v.87 (St.15)": [
        "Fátíða nam frœði",
        "(fjarðeplis) kon Jarðar",
        "(Mœrar legs ne mýgðu",
        "menn ǫlteiti) kenna.",
        "Álmtaugar laust œgir",
        "angrþjóf sega tangar",
        "Óðins afli soðnum",
        "áttruðr í gin Suðra.",
    ],
    "v.88 (St.16/17)": [
        "Svá at hraðskyndir handa",
        "hrapmunnum svalg gunnar",
        "lyptisylg á lopti",
        "langvinr síu Þrǫngvar,",
        "þá er ǫrþrasis eisa",
        "ós Hrímnis fló drósar",
        "til þrámóðnis Þrúðar",
        "þjóst af greipar brjósti.",
    ],
    "v.89 (St.18)": [
        "Bifðisk hǫll þá er hǫfði",
        "Heiðreks of kom breiðu",
        "und fletbjarnar fornan",
        "fótlegg Þurnis veggjar.",
        "Ítr gulli laust Ullar",
        "jótrs vegtaugar þrjóti",
        "meina niðr í miðjan",
        "mest bígyrðil nestu.",
    ],
    "v.90 (St.19)": [
        "Glaums niðjum fór gǫrva",
        "gramr með dreyrgum hamri;",
        "of salvanið-Synjar",
        "sigr hlaut arinbauti.",
        "Komat tvíviðar tývi",
        "tollur karms sá er harmi",
        "brautarliðs of beitti",
        "bekk- fall jǫtuns -rekka.",
    ],
    "v.91 (St.20)": [
        "Herblótinn vá hneitir",
        "hógbrotningi skógar",
        "undirfjálfrs af afli",
        "álfheims bliku kálfa.",
        "Ne liðfǫstum Lista",
        "látrval-Rygjar máttu",
        "aldrminkanda aldar",
        "Ellu steins of bella.",
    ],
}


# =============================================================================
# 3. COMPETITIVE VARIANT & EMENDATION MATRIX FOR THE 5 PRIME CRUXES + BONUS
# =============================================================================

CRUX_TESTS = {
    # --- CRUX 1: v.73 (St. 1) ---
    "CRUX 1 (v.73) — Raw R (fellir + fjǫrnjóts + hverja + greinar)": [
        "Flugstalla réð fellir",
        "fjǫrnjóts goða at hverja",
        "—drjúgr var Loptr at ljúga—",
        "lǫgseims faðir heiman.",
        "Geðreynir kvað greinar",
        "Gauts herþrumu brautir",
        "vilgi tryggr til veggjar",
        "viggs Geirrøðar liggja.",
    ],
    "CRUX 1 (v.73) — Raw T (fellir + fjǫrnjóts + hvetja + grœnar)": [
        "Flugstalla réð fellir",
        "fjǫrnjóts goða at hvetja",
        "—drjúgr var Loptr at ljúga—",
        "lǫgseims faðir heiman.",
        "Geðreynir kvað grœnar",
        "Gauts herþrumu brautir",
        "vilgi tryggr til veggjar",
        "viggs Geirrøðar liggja.",
    ],
    "CRUX 1 (v.73) — Raw W (fellir + fjǫrnats + hvetja + grœnar)": [
        "Flugstalla réð fellir",
        "fjǫrnats goða at hvetja",
        "—drjúgr var Loptr at ljúga—",
        "lǫgseims faðir heiman.",
        "Geðreynir kvað grœnar",
        "Gauts herþrumu brautir",
        "vilgi tryggr til veggjar",
        "viggs Geirrøðar liggja.",
    ],
    "CRUX 1 (v.73) — DD (keep MS fellir + emend fjǫrnets)": [
        "Flugstalla réð fellir",
        "fjǫrnets goða at hvetja",
        "—drjúgr var Loptr at ljúga—",
        "lǫgseims faðir heiman.",
        "Geðreynir kvað grœnar",
        "Gauts herþrumu brautir",
        "vilgi tryggr til veggjar",
        "viggs Geirrøðar liggja.",
    ],
    "CRUX 1 (v.73) — FJ/Faulkes/Marold (felli + fjǫrnets)": [
        "Flugstalla réð felli",
        "fjǫrnets goða at hvetja",
        "—drjúgr var Loptr at ljúga—",
        "lǫgseims faðir heiman.",
        "Geðreynir kvað grœnar",
        "Gauts herþrumu brautir",
        "vilgi tryggr til veggjar",
        "viggs Geirrøðar liggja.",
    ],

    # --- CRUX 2: v.75 (St. 3) ---
    "CRUX 2 (v.75) — Raw R (farms + tǫgnir + grunnstrauma + spendu)": [
        "Gǫrr varð í fǫr fyrri",
        "farms meinsvárans arma",
        "sóknar hapts með svipti",
        "sagna galdrs en tǫgnir.",
        "Þyl ek grunnstrauma Grímnis.",
        "Gall- mantælir halla",
        "-ópnis ilja gaupnum",
        "Endils á mó spendu.",
    ],
    "CRUX 2 (v.75) — Raw W (farmr + Rǫgnir + granstrauma + spendu)": [
        "Gǫrr varð í fǫr fyrri",
        "farmr meinsvárans arma",
        "sóknar hapts með svipti",
        "sagna galdrs en Rǫgnir.",
        "Þyl ek granstrauma Grímnis.",
        "Gall- mantælir halla",
        "-ópnis ilja gaupnum",
        "Endils á mó spendu.",
    ],
    "CRUX 2 (v.75) — Raw T (farmr + Rǫgnir + gramstrauma + spendu)": [
        "Gǫrr varð í fǫr fyrri",
        "farmr meinsvárans arma",
        "sóknar hapts með svipti",
        "sagna galdrs en Rǫgnir.",
        "Þyl ek gramstrauma Grímnis.",
        "Gall- mantælir halla",
        "-ópnis ilja gaupnum",
        "Endils á mó spendu.",
    ],
    "CRUX 2 (v.75) — Kock NN 2106/1080 (meinsvarrans + mantælendr + MS spendu)": [
        "Gǫrr varð í fǫr fyrri",
        "farmr meinsvarrans arma",
        "sóknar hapts með svipti",
        "sagna galdrs en Rǫgnir.",
        "Þyl ek granstrauma Grímnis.",
        "Gall- mantælendr halla",
        "-ópnis ilja gaupnum",
        "Endils á mó spendu.",
    ],
    "CRUX 2 (v.75) — DD (farms + mein-Svárangs + Hapt=Þjálfi + spendi)": [
        "Gǫrr varð í fǫr fyrri",
        "farms mein-Svárangs arma",
        "sóknar hapts með svipti",
        "sagna galdrs en Rǫgnir.",
        "Þyl ek granstrauma Grímnis.",
        "Gall- mantælir halla",
        "-ópnis ilja gaupnum",
        "Endils á mó spendi.",
    ],

    # --- CRUX 3: v.82 (St. 10) ---
    "CRUX 3 (v.82) — Raw RT (akarn + palli + arfi + eiðsfjarðar)": [
        "Ne djúp- akarn drápu",
        "dólgs vamms firum glamma",
        "stríðkviðjundum stǫðvar",
        "stall við rastar -palli.",
        "Ógndjarfan hlaut arfi",
        "eiðsfjarðar hug meira.",
        "Skalfa Þórs né Þjálfa",
        "þróttar steinn við ótta.",
    ],
    "CRUX 3 (v.82) — Raw W (akarn + falli + arfi + eiðsfjarðar)": [
        "Ne djúp- akarn drápu",
        "dólgs vamms firum glamma",
        "stríðkviðjundum stǫðvar",
        "stall við rastar -falli.",
        "Ógndjarfan hlaut arfi",
        "eiðsfjarðar hug meira.",
        "Skalfa Þórs né Þjálfa",
        "þróttar steinn við ótta.",
    ],
    "CRUX 3 (v.82) — FJ/Faulkes (akǫrn + falli + Atli + eirfjarðan)": [
        "Ne djúp- akǫrn drápu",
        "dólgs vamms firum glamma",
        "stríðkviðjundum stǫðvar",
        "stall við rastar -falli.",
        "Ógndjarfan hlaut Atli",
        "eirfjarðan hug meira.",
        "Skalfa Þórs né Þjálfa",
        "þróttar steinn við ótta.",
    ],
    "CRUX 3 (v.82) — Minimal-Emend Hypothesis A (keep MS arfi + eirfjarðar)": [
        "Ne djúp- akarn drápu",
        "dólgs vamms firum glamma",
        "stríðkviðjundum stǫðvar",
        "stall við rastar -falli.",
        "Ógndjarfan hlaut arfi",
        "eirfjarðar hug meira.",
        "Skalfa Þórs né Þjálfa",
        "þróttar steinn við ótta.",
    ],
    "CRUX 3 (v.82) — Minimal-Emend Hypothesis B (arfi + Eirfjarðar / eiðs -> eirs)": [
        "Ne djúp- akarn drápu",
        "dólgs vamms firum glamma",
        "stríðkviðjundum stǫðvar",
        "stall við rastar -falli.",
        "Ógndjarfan hlaut arfi",
        "eirs fjarðar hug meira.",
        "Skalfa Þórs né Þjálfa",
        "þróttar steinn við ótta.",
    ],

    # --- CRUX 4: v.85 (St. 13) ---
    "CRUX 4 (v.85) — Raw RT (Þeirs + hersa + Þornranns + hellir + hrin + Listi NO var + hreini + res)": [
        "Þeirs í þróttar hersa",
        "Þornranns hugum bornir,",
        "hlymr varð hellir Kumra",
        "hrinbálkar, fram gingu.",
        "Listi fœrðr í fasta",
        "(friðsein var þar) hreini",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt res kvánar.",
    ],
    "CRUX 4 (v.85) — Raw W (Þeirs + bersa + Þornranns + hellis + hrin + Listi NO var + hreini + res)": [
        "Þeirs í þróttar bersa",
        "Þornranns hugum bornir,",
        "hlymr varð hellis Kumra",
        "hrinbálkar, fram gingu.",
        "Listi fœrðr í fasta",
        "(friðsein var þar) hreini",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt res kvánar.",
    ],
    "CRUX 4 (v.85) — Faulkes (Þars + hersar + Þornrann + hellis + hring + Lista var + hreina + risa)": [
        "Þars í þróttar hersar",
        "Þornrann hugum bornir,",
        "hlymr varð hellis Kumra",
        "hringbálkar, fram gingu.",
        "Lista var fœrðr í fasta",
        "(friðsein var þar) hreina",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt risa kvánar.",
    ],
    "CRUX 4 (v.85) — Kock NN 460-61 (keep Þornranns + hersa + í; hringbálkar; Lista var; risa)": [
        "Þars í þróttar hersa",
        "Þornranns hugum bornir,",
        "hlymr varð hellis Kumra",
        "hringbálkar, fram gingu.",
        "Lista var fœrðr í fasta",
        "(friðsein var þar) hreina",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt risa kvánar.",
    ],
    "CRUX 4 (v.85) — Minimal-Emend L5+L8 Test (Listi fœrðisk / Lista fœrðr NO var + risa vs ræsis)": [
        "Þars í þróttar hersa",
        "Þornranns hugum bornir,",
        "hlymr varð hellis Kumra",
        "hringbálkar, fram gingu.",
        "Listi fœrðisk í fasta",
        "(friðsein var þar) hreina",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt ræsis kvánar.",
    ],
    "CRUX 4 (v.85) — Raw T (Þeirs + hersa + Þornranns + hellir + hrim- + Listi NO var + hreini + res)": [
        "Þeirs í þróttar hersa",
        "Þornranns hugum bornir,",
        "hlymr varð hellir Kumra",
        "hrimbálkar, fram gingu.",
        "Listi fœrðr í fasta",
        "(friðsein var þar) hreini",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt res kvánar.",
    ],
    "CRUX 4 (v.85) — Pure 6-Syllable L5 Test (Lista's [=Lista es] fœrðr í fasta + risa)": [
        "Þars í þróttar hersar",
        "Þornrann hugum bornir,",
        "hlymr varð hellis Kumra",
        "hringbálkar, fram gingu.",
        "Listas fœrðr í fasta",
        "(friðsein var þar) hreina",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt risa kvánar.",
    ],
    "CRUX 4 (v.85) — Pure 6-Syllable L5 Test (Lista fœrðr í fasta [var omitted/ellipted] + risa)": [
        "Þars í þróttar hersar",
        "Þornrann hugum bornir,",
        "hlymr varð hellis Kumra",
        "hringbálkar, fram gingu.",
        "Lista fœrðr í fasta",
        "(friðsein var þar) hreina",
        "gnípu hlǫðr á greypan",
        "(grán) hǫtt risa kvánar.",
    ],

    # --- CRUX 5: v.88 (St. 16/17) ---
    "CRUX 5 (v.88) — Raw R (syptisylg + síu langvinr firungvar + aurþursis eisu + ás)": [
        "Svá at hraðskyndir handa",
        "hrapmunnum svalg gunnar",
        "syptisylg á lopti",
        "síu langvinr firungvar,",
        "þá er aurþursis eisu",
        "ás Hrímnis fló drósar",
        "til þrámóðnis Þrúðar",
        "þjóst af greipar brjósti.",
    ],
    "CRUX 5 (v.88) — Raw T (lyptisylg + langvinr síu Þrǫngvar + aurþrasir eisu + os)": [
        "Svá at hraðskyndir handa",
        "hrapmunnum svalg gunnar",
        "lyptisylg á lopti",
        "langvinr síu Þrǫngvar,",
        "þá er aurþrasir eisu",
        "ós Hrímnis fló drósar",
        "til þrámóðnis Þrúðar",
        "þjóst af greipar brjósti.",
    ],
    "CRUX 5 (v.88) — Raw W (lyptisylg + langvinr síu Þrǫngvar + aurþrasir esju + ás)": [
        "Svá at hraðskyndir handa",
        "hrapmunnum svalg gunnar",
        "lyptisylg á lopti",
        "langvinr síu Þrǫngvar,",
        "þá er aurþrasir esju",
        "ás Hrímnis fló drósar",
        "til þrámóðnis Þrúðar",
        "þjóst af greipar brjósti.",
    ],
    "CRUX 5 (v.88) — Faulkes/FJ (ǫrþrasis eisa + ós)": [
        "Svá at hraðskyndir handa",
        "hrapmunnum svalg gunnar",
        "lyptisylg á lopti",
        "langvinr síu Þrǫngvar,",
        "þá er ǫrþrasis eisa",
        "ós Hrímnis fló drósar",
        "til þrámóðnis Þrúðar",
        "þjóst af greipar brjósti.",
    ],
    "CRUX 5 (v.88) — R-hybrid (aurþursis eisa + ós vs ás)": [
        "Svá at hraðskyndir handa",
        "hrapmunnum svalg gunnar",
        "lyptisylg á lopti",
        "langvinr síu Þrǫngvar,",
        "þá er aurþursis eisa",
        "ós Hrímnis fló drósar",
        "til þrámóðnis Þrúðar",
        "þjóst af greipar brjósti.",
    ],
}


def main():
    print("#" * 78)
    print("PART 1: FULL 160-LINE EMPIRICAL BASELINE OF EILIFR'S THORSDRAPA (FAULKES 1998)")
    print("#" * 78)

    total_lines = 0
    syl_ok = 0
    cad_ok = 0
    odd_skot = 0
    odd_adal = 0
    odd_none = 0
    even_adal = 0
    even_aq = 0
    even_weak = 0
    even_fail = 0
    allit_ok = 0
    allit_total = 0

    anomalies = []

    for label, lines in THORSDRAPA_FAULKES.items():
        res = audit_stanza(label, lines, verbose=False)
        for la in res["lines"]:
            total_lines += 1
            if la.syl_pass:
                syl_ok += 1
            else:
                anomalies.append(f"{label} L{la.line_num} SYL: {la.raw} (raw={la.raw_syl_count}, opts={la.effective_syl_options})")
            if la.cadence_heavy:
                cad_ok += 1
            else:
                anomalies.append(f"{label} L{la.line_num} CAD: {la.raw}")
            if la.is_odd:
                if la.hending_note.startswith("OK-SKOT"):
                    odd_skot += 1
                elif la.hending_note.startswith("WARN-ADAL"):
                    odd_adal += 1
                    anomalies.append(f"{label} L{la.line_num} ODD-ADAL: {la.raw} -> {la.hending_note}")
                else:
                    odd_none += 1
                    anomalies.append(f"{label} L{la.line_num} ODD-NONE: {la.raw}")
            else:
                if la.hending_note.startswith("OK-ADAL(a:ǫ)"):
                    even_adal += 1
                    even_aq += 1
                elif la.hending_note.startswith("OK-ADAL"):
                    even_adal += 1
                elif la.hending_note.startswith("WARN-WEAK"):
                    even_weak += 1
                    anomalies.append(f"{label} L{la.line_num} EVEN-WEAK: {la.raw} -> {la.hending_note}")
                else:
                    even_fail += 1
                    anomalies.append(f"{label} L{la.line_num} EVEN-FAIL: {la.raw} -> {la.hending_note}")
        for l1, l2, ok, msg in res["allit"]:
            allit_total += 1
            if ok:
                allit_ok += 1
            else:
                anomalies.append(f"{label} L{l1}-{l2} ALLIT: {msg}")
            if msg.startswith("WARN"):
                anomalies.append(f"{label} L{l1}-{l2} ALLIT-WARN: {msg}")

    print(f"Total lines audited      : {total_lines}")
    print(f"6-syllable pass          : {syl_ok}/{total_lines} ({100*syl_ok/total_lines:.1f}%)")
    print(f"Heavy cadence pass       : {cad_ok}/{total_lines} ({100*cad_ok/total_lines:.1f}%)")
    print(f"Alliteration couplets ok : {allit_ok}/{allit_total} ({100*allit_ok/allit_total:.1f}%)")
    print(f"Odd lines  (80 total)    : SKOT={odd_skot}, ADAL-in-odd={odd_adal}, NONE={odd_none}")
    print(f"Even lines (80 total)    : ADAL={even_adal} (incl. a:ǫ={even_aq}), WEAK={even_weak}, FAIL={even_fail}")
    print("\n--- All Flagged Lines / Anomalies Across Entire Poem ---")
    for a in anomalies:
        print("  *", a)

    print("\n" + "#" * 78)
    print("PART 2: COMPETITIVE CRYPTANALYTIC AUDIT OF THE 5 PRIME CRUXES")
    print("#" * 78)
    for label, lines in CRUX_TESTS.items():
        audit_stanza(label, lines, verbose=True)


if __name__ == "__main__":
    main()
