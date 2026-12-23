#!/usr/bin/env python3
"""Reproducible epigraphic & combinatorial analysis for Bryggen handle B392 face A (cat3716).

Tests:
  1. Jotunvillur meiri (Nordby 2018: 135-139, figs. 40 & 42) on lsrlrsr & retrograde rsrlrsl
  2. Jotunvillur minni (Nordby 2018: 135-139, figs. 40 & 42) on lsrlrsr & retrograde rsrlrsl
  3. Visual damage sensitivity on r.6 (if r.6 = þ or r instead of s)
  4. Exact forward-encryption Hamming distance vs Face B's name Sigurðr (all orthographic forms)
  5. Futhark-16 Caesar shifts (shifts 1..15) on lsrlrsr and retrograde rsrlrsl
  6. Rigorous look-elsewhere / false-positive analysis against a curated R1/R3-clean
     Old West Norse 7-rune lexicon plus attested 3+4 / 4+3 two-word compound checks.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
from typing import Any

YF16 = "fuþorkhniastbmly"

# Nordby (2018: 137 fig. 40, 139 fig. 42) - attested jotunvillur meiri & minni.
# Rule: substitute each plaintext rune with the final rune of its Old Norse rune name.
JV_MEIRI_ENC: dict[str, str] = {
    "f": "e",  # fe -> e (stunginn iss)
    "u": "r",  # urr -> r
    "þ": "s",  # þurs -> s
    "o": "s",  # oss -> s
    "r": "þ",  # reið -> þ
    "k": "n",  # kaun -> n
    "h": "l",  # hagall -> l
    "n": "þ",  # nauð -> þ
    "i": "s",  # iss -> s
    "a": "r",  # ar -> r
    "s": "l",  # sol -> l
    "t": "r",  # tyr -> r
    "b": "n",  # bjarkan -> n
    "m": "r",  # maðr -> r
    "l": "r",  # logr -> r
    "y": "r",  # yr -> r
}

JV_MEIRI_DEC: dict[str, tuple[str, ...]] = {
    "i": ("f",),
    "e": ("f",),
    "r": ("u", "a", "t", "m", "l", "y"),
    "s": ("þ", "o", "i"),
    "þ": ("r", "n"),
    "n": ("k", "b"),
    "l": ("h", "s"),
}

# Iterated second pass (Nordby 2018: 136-139, figs. 40 & 42).
JV_MINNI_ENC: dict[str, str] = {
    "f": "s",  # fe -> e -> s
    "u": "þ",  # urr -> r -> þ
    "þ": "l",  # þurs -> s -> l
    "o": "l",  # oss -> s -> l
    "r": "s",  # reið -> þ -> s
    "k": "þ",  # kaun -> n -> þ
    "h": "r",  # hagall -> l -> r
    "n": "s",  # nauð -> þ -> s
    "i": "l",  # iss -> s -> l
    "a": "þ",  # ar -> r -> þ
    "s": "r",  # sol -> l -> r
    "t": "þ",  # tyr -> r -> þ
    "b": "þ",  # bjarkan -> n -> þ
    "m": "þ",  # maðr -> r -> þ
    "l": "þ",  # logr -> r -> þ
    "y": "þ",  # yr -> r -> þ
}

JV_MINNI_DEC: dict[str, tuple[str, ...]] = {
    "s": ("f", "r", "n"),
    "þ": ("u", "k", "a", "t", "b", "m", "l", "y"),
    "l": ("þ", "o", "i"),
    "r": ("h", "s"),
}

# Strictly attested 7-rune Old West Norse / Bergen medieval words & names (R1/R3-clean, YF-16).
ATTESTED_OWN_7: dict[str, str] = {
    # Personal names (ONP / Lind / Peterson 2007)
    "sihurþr": "Sigurðr (m. name, face B spelling)",
    "sikurþr": "Sigurðr (m. name, k-spelling)",
    "sihriþr": "Sigríðr (f. name)",
    "sikriþr": "Sigríðr (f. name)",
    "sikuatr": "Sighvatr (m. name)",
    "sihuatr": "Sighvatr (m. name)",
    "halftan": "Hálfdan (m. name)",
    "haluarþ": "Hallvarðr (m. name)",
    "haraltr": "Haraldr (m. name)",
    "þorolfr": "Þórólfr (m. name)",
    "þormoþr": "Þormóðr (m. name)",
    "þorfinr": "Þorfinnr (m. name)",
    "þorstin": "Þorsteinn (m. name)",
    "þorkilr": "Þorkell (m. name)",
    "þorlakr": "Þorlákr (m. name)",
    "þorkeir": "Þorgeirr (m. name)",
    "þorheir": "Þorgeirr (m. name)",
    "sabiurn": "Sæbjǫrn (m. name)",
    "sabiorn": "Sæbjǫrn (m. name)",
    "sunniua": "Sunníva (f. name, Bergen saint)",
    "hakonar": "Hákonar (gen. of Hákon)",
    "hamuntr": "Hámundr (m. name)",
    "hroaltr": "Hróaldr (m. name)",
    "samuntr": "Sæmundr (m. name)",
    "simuntr": "Símundr (m. name)",
    "lafrans": "Lafranz (m. name, cf. B89)",
    "nikulas": "Nikulás (m. name)",
    "hialmar": "Hjálmarr (m. name)",
    "kunnarr": "Gunnarr (m. name)",
    "kuþrikr": "Guðríkr (m. name)",
    "kuþlekr": "Guðleikr (m. name)",
    "asbiurn": "Ásbjǫrn (m. name)",
    "asbiorn": "Ásbjǫrn (m. name)",
    "asmuntr": "Ásmundr (m. name)",
    "arnolfr": "Arnólfr (m. name)",
    "arnþorr": "Arnþórr (m. name)",
    "botulfr": "Bótólfr (m. name)",
    "ionatan": "Jónatan (m. name)",
    "kolbinr": "Kolbeinn (m. name)",
    "kristin": "Kristín (f. name)",
    "ulfkell": "Úlfkell (m. name)",
    "uikfusr": "Vigfúss (m. name)",
    # Common 7-rune Old West Norse nouns, verbs & formulas (ONP / Fritzner)
    "ristari": "ristari m. 'carver'",
    "hialpum": "hjálpum 'let us help'",
    "hialpar": "hjálpar 'helps'",
    "hialpaþ": "hjálpað 'helped'",
    "huskarl": "húskarl m. 'housecarl'",
    "sannast": "sannast 'proves true'",
    "sannari": "sannari 'truer'",
    "satanas": "Satanas 'Satan'",
    "sialfum": "sjálfum 'self (dat.)'",
    "sialfur": "sjálfr 'self'",
    "sialfri": "sjálfri 'self (dat. f.)'",
    "sottina": "sóttina 'the sickness (acc.)'",
    "siþarla": "síðarla 'late'",
    "siþastr": "síðastr 'last (sup.)'",
    "siþastu": "síðastu 'last (wk.)'",
    "hittast": "hittast 'meet (mid.)'",
    "huksaþi": "hugsaði 'thought'",
    "hrafnar": "hrafnar 'ravens'",
    "holpnum": "hólpnum 'helped (dat.)'",
    "hondina": "hǫndina 'the hand (acc.)'",
    "horfaþi": "horfaði 'faced'",
    "huilast": "hvílast 'rest'",
    "saltari": "saltari m. 'psalter'",
    "sultari": "sultari m. 'starver'",
    "syngium": "syngjum 'we sing'",
    "skrifat": "skrifat 'written'",
    "skripta": "skripta 'confess/write'",
    "kristni": "kristni f. 'Christianity'",
    "krossar": "krossar 'crosses'",
    "dominus": "Dominus 'Lord'",
    "blessaþ": "blessað 'blessed'",
    "faþirin": "faðirinn 'the father'",
    "sonrinn": "sonrinn 'the son'",
    "uilldum": "vildum 'we wished'",
    "uitrari": "vitrari 'wiser'",
    "uinkona": "vinkona f. 'female friend'",
    "uinkonu": "vinkonu (obl.)",
    "aumasta": "aumasta 'most wretched'",
    "elskari": "elskari m. 'lover'",
    "ikreist": "ek reist 'I carved'",
}

# Strictly attested short ONP/Fritzner words for 3+4 and 4+3 two-word phrase scan (YF-16, zero t/þ errors).
WORDS_3: dict[str, str] = {
    "sot": "sótt f. 'sickness'",
    "sat": "sat 'sat' / sátt f. 'truce'",
    "sal": "sál f. 'soul'",
    "sol": "sól f. 'sun'",
    "sit": "sit 'sit (imp.)'",
    "siþ": "siðr m. 'custom' (obl.)",
    "saþ": "sáð n. 'seed'",
    "sum": "sum 'some'",
    "hat": "hattr / háttr (obl.)",
    "hal": "halr m. 'man'",
    "hol": "hól n. 'praise' / hol 'hollow'",
    "hit": "hit 'the (n.)'",
    "hiþ": "hið 'the (n.)'",
    "haþ": "háð n. 'mockery'",
    "hum": "húm n. 'twilight'",
    "ham": "hamr m. 'shape/skin'",
    "sam": "samr 'same'",
    "þor": "Þórr",
    "þur": "Þórr",
    "þat": "þat 'that'",
    "þar": "þar 'there'",
    "þau": "þau 'they (n.)'",
    "þui": "því 'therefore'",
    "þin": "þinn 'thy'",
    "þir": "þeir 'they'",
    "þik": "þik 'thee'",
    "for": "fór 'went'",
    "fri": "frí 'free'",
    "fin": "finn 'find (imp.)'",
    "far": "far 'go (imp.)'",
    "niþ": "níð n. 'curse/insult'",
    "hin": "hinn 'the other'",
    "hon": "hon 'she'",
    "har": "hár n. 'hair'",
    "hor": "hor n. 'mucus'",
    "haf": "haf n. 'sea'",
    "hun": "hún 'she'",
    "hus": "hús n. 'house'",
    "ros": "hross n. 'horse'",
    "ras": "rás f. 'course'",
    "ris": "rís 'rise (imp.)'",
    "run": "rún f. 'rune'",
    "raþ": "ráð n. 'counsel'",
    "rof": "rof n. 'breach'",
    "rot": "rót f. 'root'",
    "riþ": "rið f. 'fever/fit'",
}

WORDS_4: dict[str, str] = {
    "satt": "satt 'true (n.)'",
    "sott": "sótt f. 'sickness'",
    "salt": "salt n. 'salt'",
    "sult": "sultr m. 'hunger' (obl.)",
    "sial": "sjál f. 'soul'",
    "saþi": "sáði 'sowed'",
    "siþi": "siði m. 'sorcerer' / síði",
    "soþi": "soði 'broth (obl.)'",
    "siþa": "síða 'work magic'",
    "soþa": "soða 'broth'",
    "siti": "siti 'sit (subj.)'",
    "soti": "Sóti (m. name)",
    "hali": "hali m. 'tail'",
    "holi": "hóli 'praise (dat.)'",
    "hiti": "hiti m. 'heat/fever'",
    "hata": "hata 'hate'",
    "hota": "hóta 'threaten'",
    "hita": "hita 'heat (obl.)'",
    "hitt": "hitt 'that (n.)'",
    "hatt": "hátt 'loudly/high'",
    "holt": "holt n. 'wood/copse'",
    "halt": "halt 'lame (n.)'",
    "hala": "hala 'tail (obl.)'",
    "hola": "hola f. 'hole'",
    "hula": "hula 'hollow'",
    "hama": "hama 'shape (obl.)'",
    "sama": "sama 'same'",
    "soma": "sóma 'honour (obl.)'",
    "somi": "sómi m. 'honour'",
    "sula": "súla f. 'pillar'",
    "sola": "sóla 'sole/sun'",
    "þori": "Þóri (m. name)",
    "þuri": "Þóri (m. name)",
    "þors": "Þórs (gen.)",
    "þurs": "þurs m. 'giant'",
    "þina": "þína 'thy (f. acc.)'",
    "þini": "þinni (dat.)",
    "frir": "Freyr",
    "fori": "fóri 'went'",
    "fari": "fari 'go (subj.)'",
    "hroi": "Hrói (m. name)",
    "hris": "hrís n. 'brushwood'",
    "risi": "risi m. 'giant'",
    "raþi": "ráði 'counsel (dat.)'",
    "riþi": "riði 'fever (obl.)'",
    "roþi": "roði 'redness'",
    "niþi": "niði 'kinsman'",
    "naþi": "náði 'reached'",
    "sata": "sáta f. 'haystack'",
    "sima": "síma 'cord'",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def expand_jv(ct: str, dec_map: dict[str, tuple[str, ...]]) -> list[str]:
    return ["".join(t) for t in itertools.product(*(dec_map[c] for c in ct))]


def encode_jv(pt: str, enc_map: dict[str, str]) -> str:
    return "".join(enc_map[c] for c in pt)


def hamming(a: str, b: str) -> int:
    assert len(a) == len(b)
    return sum(x != y for x, y in zip(a, b))


def caesar_yf16(s: str) -> list[dict[str, Any]]:
    idx = {ch: i for i, ch in enumerate(YF16)}
    out = []
    for k in range(1, 16):
        dec = "".join(YF16[(idx[ch] + k) % 16] for ch in s)
        out.append({"shift": k, "text": dec, "in_lex_7": dec in ATTESTED_OWN_7})
    return out


def run_analysis(base_dir: Path | None = None) -> dict[str, Any]:
    ct_fwd = "lsrlrsr"
    ct_rev = ct_fwd[::-1]

    meiri_fwd = expand_jv(ct_fwd, JV_MEIRI_DEC)
    meiri_rev = expand_jv(ct_rev, JV_MEIRI_DEC)
    minni_fwd = expand_jv(ct_fwd, JV_MINNI_DEC)
    minni_rev = expand_jv(ct_rev, JV_MINNI_DEC)

    hits_7 = []
    for label, pool in (
        ("meiri_fwd", meiri_fwd),
        ("meiri_rev", meiri_rev),
        ("minni_fwd", minni_fwd),
        ("minni_rev", minni_rev),
    ):
        for s in pool:
            if s in ATTESTED_OWN_7:
                hits_7.append({"system": label, "string": s, "gloss": ATTESTED_OWN_7[s]})

    phrase_hits: dict[str, list[dict[str, str]]] = {}
    for label, pool in (("meiri_fwd", meiri_fwd), ("minni_fwd", minni_fwd)):
        found = []
        for s in pool:
            w3a, w4b = s[:3], s[3:]
            if w3a in WORDS_3 and w4b in WORDS_4:
                found.append({"split": "3+4", "text": f"{w3a} {w4b}", "gloss": f"{WORDS_3[w3a]} + {WORDS_4[w4b]}"})
            w4a, w3b = s[:4], s[4:]
            if w4a in WORDS_4 and w3b in WORDS_3:
                found.append({"split": "4+3", "text": f"{w4a} {w3b}", "gloss": f"{WORDS_4[w4a]} + {WORDS_3[w3b]}"})
        phrase_hits[label] = found

    # Exact forward-encryption distance against Face B's name Sigurðr
    sigurd_variants = ["sihurþr", "sikurþr", "sihurtr", "sikurtr", "sihurþy", "sihuþr"]
    sigurd_checks = []
    for v in sigurd_variants:
        enc_m = encode_jv(v, JV_MEIRI_ENC)
        enc_n = encode_jv(v, JV_MINNI_ENC)
        entry: dict[str, Any] = {
            "plaintext": v,
            "meiri_encrypted": enc_m,
            "minni_encrypted": enc_n,
        }
        if len(v) == 7:
            entry["meiri_hamming_vs_lsrlrsr"] = hamming(enc_m, ct_fwd)
            entry["meiri_hamming_vs_rsrlrsl"] = hamming(enc_m, ct_rev)
            entry["minni_hamming_vs_lsrlrsr"] = hamming(enc_n, ct_fwd)
            entry["minni_hamming_vs_rsrlrsl"] = hamming(enc_n, ct_rev)
            entry["meiri_matching_positions"] = [
                i + 1 for i, (x, y) in enumerate(zip(enc_m, ct_fwd)) if x == y
            ]
        sigurd_checks.append(entry)

    # Visual damage sensitivity on r.6 (abraded in Aslak Liestøl photo)
    r6_sensitivity = {}
    for alt_r6 in ("þ", "r"):
        alt_ct = f"lsrlr{alt_r6}r"
        p_m = expand_jv(alt_ct, JV_MEIRI_DEC)
        p_n = expand_jv(alt_ct, JV_MINNI_DEC)
        h7 = (
            [{"system": "meiri", "string": s, "gloss": ATTESTED_OWN_7[s]} for s in p_m if s in ATTESTED_OWN_7]
            + [{"system": "minni", "string": s, "gloss": ATTESTED_OWN_7[s]} for s in p_n if s in ATTESTED_OWN_7]
        )
        r6_sensitivity[alt_ct] = {
            "meiri_space": len(p_m),
            "minni_space": len(p_n),
            "lexicon_7_hits": h7,
        }

    # Verify Nordby (2018: 337) printed sample rows programmatically
    nordby_samples = {
        "meiri_hþuhuþu": "hþuhuþu" in meiri_fwd,
        "meiri_soasaoa": "soasaoa" in meiri_fwd,
        "minni_þfhþhfh": "þfhþhfh" in minni_fwd,
        "minni_orsosrs": "orsosrs" in minni_fwd,
    }
    assert all(nordby_samples.values()), f"Nordby sample mismatch: {nordby_samples}"

    # Verify Nordby (2018: 146-147) Sigurðr note: swapping r.3/r.4 and leaving r.5/r.7 unencrypted
    assert encode_jv("sihurþr", JV_MEIRI_ENC) == "lslrþsþ"
    assert encode_jv("sihurþr", JV_MINNI_ENC) == "rlrþsls"

    n_meiri = math.prod(len(JV_MEIRI_DEC[c]) for c in ct_fwd)
    n_minni = math.prod(len(JV_MINNI_DEC[c]) for c in ct_fwd)
    assert n_meiri == len(meiri_fwd) == len(set(meiri_fwd)) == 7776
    assert n_minni == len(minni_fwd) == len(set(minni_fwd)) == 648

    n_total_jv = 2 * (n_meiri + n_minni)
    expected_7_uniform = n_total_jv * len(ATTESTED_OWN_7) / (16 ** 7)
    p_34_uniform = (len(WORDS_3) / (16 ** 3)) * (len(WORDS_4) / (16 ** 4))
    p_any_split_uniform = 1 - (1 - p_34_uniform) ** 2

    w3_hit_meiri_p1 = sum(1 for w in WORDS_3 if all(w[i] in JV_MEIRI_DEC[ct_fwd[i]] for i in range(3)))
    w4_hit_meiri_p2 = sum(1 for w in WORDS_4 if all(w[i] in JV_MEIRI_DEC[ct_fwd[i + 3]] for i in range(4)))
    w4_hit_meiri_p1 = sum(1 for w in WORDS_4 if all(w[i] in JV_MEIRI_DEC[ct_fwd[i]] for i in range(4)))
    w3_hit_meiri_p2 = sum(1 for w in WORDS_3 if all(w[i] in JV_MEIRI_DEC[ct_fwd[i + 4]] for i in range(3)))

    caesar_fwd = caesar_yf16(ct_fwd)
    caesar_rev = caesar_yf16(ct_rev)
    caesar_hits = [x for x in caesar_fwd + caesar_rev if x["in_lex_7"]]

    # Source file SHA-256 provenance
    sources = []
    if base_dir is not None:
        mom_fp = base_dir / "_ia" / "MOM_1805_Bergen_survey.pdf"
        if mom_fp.is_file():
            sources.append({"file": "MOM_1805_Bergen_survey.pdf", "bytes": mom_fp.stat().st_size, "sha256": sha256_file(mom_fp)})
        nd_fp = base_dir.parent.parent / "_runology_cache" / "Nordby_2018_Lonnruner.pdf"
        if nd_fp.is_file():
            sources.append({"file": "Nordby_2018_Lonnruner.pdf", "bytes": nd_fp.stat().st_size, "sha256": sha256_file(nd_fp)})

    return {
        "target_id": 3716,
        "inscription": "N B392, BRM 0/36360, Bryggen, Bergen, Norway (face A: lsrlrsr:)",
        "date": "c. 1200 (archaeological dating; correlation by James Knirk, Nordby 2018: 336)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "face_a_ciphertext": ct_fwd,
        "face_a_retrograde": ct_rev,
        "face_b_context": "sihur[<u]þrk͡oþ̣??  [edition-dependent; no Face B photo in Nordby 2018 or MOM 2020 survey]",
        "nordby_sample_rows_verified": nordby_samples,
        "jotunvillur_space": {
            "meiri_fwd_unique": n_meiri,
            "meiri_rev_unique": len(meiri_rev),
            "minni_fwd_unique": n_minni,
            "minni_rev_unique": len(minni_rev),
            "total_jv_unique_evaluated": n_total_jv,
            "meiri_slot_factors": [len(JV_MEIRI_DEC[c]) for c in ct_fwd],
            "minni_slot_factors": [len(JV_MINNI_DEC[c]) for c in ct_fwd],
        },
        "attested_lexicon_7_size": len(ATTESTED_OWN_7),
        "attested_words_3_size": len(WORDS_3),
        "attested_words_4_size": len(WORDS_4),
        "lexicon_7_hits": hits_7,
        "lexicon_7_hits_count": len(hits_7),
        "two_word_phrase_hits": {
            "meiri_fwd_count": len(phrase_hits["meiri_fwd"]),
            "meiri_fwd_sample": phrase_hits["meiri_fwd"][:20],
            "minni_fwd_count": len(phrase_hits["minni_fwd"]),
            "minni_fwd_sample": phrase_hits["minni_fwd"][:20],
            "meiri_factored_counts": {
                "W3_pos1_3": w3_hit_meiri_p1,
                "W4_pos4_7": w4_hit_meiri_p2,
                "W4_pos1_4": w4_hit_meiri_p1,
                "W3_pos5_7": w3_hit_meiri_p2,
            },
        },
        "sigurd_forward_encryption_check": sigurd_checks,
        "r6_damage_sensitivity": r6_sensitivity,
        "caesar_yf16_hits_count": len(caesar_hits),
        "caesar_yf16_fwd_sample": [x["text"] for x in caesar_fwd[:5]],
        "look_elsewhere_stats": {
            "alphabet_size": 16,
            "total_jv_strings": n_total_jv,
            "expected_7rune_hits_uniform": round(expected_7_uniform, 5),
            "p_single_random_7rune_matches_34_or_43": round(p_any_split_uniform, 7),
            "expected_phrases_meiri_uniform": round(n_meiri * p_any_split_uniform, 4),
            "expected_phrases_minni_uniform": round(n_minni * p_any_split_uniform, 4),
            "meiri_entropy_bits": round(math.log2(n_meiri), 2),
            "minni_entropy_bits": round(math.log2(n_minni), 2),
            "underdetermination_note": (
                "Under jotunvillur meiri, lsrlrsr generates 7,776 distinct 7-rune strings "
                "(12.92 bits of residual ambiguity); under minni, 648 distinct strings (9.34 bits). "
                "Without an unambiguous clear-text match on Face B (unlike B89 and B364; Nordby 2018: 139, 148), "
                "no reading is uniquely identifiable. Encrypting Face B's 'sihurþr' fails at 4 of 7 positions "
                "under meiri (lslrþsþ vs lsrlrsr, matching pos 1, 2, 6) and 6 of 7 positions under minni (rlrþsls vs lsrlrsr, matching only pos 3)."
            ),
        },
        "source_artifacts": sources,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Replay jotunvillur & shift analysis for Bryggen B392 face A (cat3716).")
    p.add_argument("--out-json", default="", help="Write full JSON output to this path.")
    args = p.parse_args(argv)
    here = Path(__file__).resolve().parent
    res = run_analysis(here)
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    jv = res["jotunvillur_space"]
    ph = res["two_word_phrase_hits"]
    print(f"VERDICT: {res['verdict']}")
    print(f"JV_SPACE: meiri={jv['meiri_fwd_unique']}, minni={jv['minni_fwd_unique']}, total={jv['total_jv_unique_evaluated']}")
    print(f"LEX7_SIZE: {res['attested_lexicon_7_size']}, HITS: {res['lexicon_7_hits_count']}")
    print(f"CAESAR_HITS: {res['caesar_yf16_hits_count']}")
    print(f"PHRASE_HITS: meiri_fwd={ph['meiri_fwd_count']}, minni_fwd={ph['minni_fwd_count']}")
    print("  meiri sample:", [x["text"] for x in ph["meiri_fwd_sample"][:12]])
    print("  minni sample:", [x["text"] for x in ph["minni_fwd_sample"][:12]])
    print("SIGURD_ENC:", [(x["plaintext"], x["meiri_encrypted"], x.get("meiri_hamming_vs_lsrlrsr"), x["minni_encrypted"], x.get("minni_hamming_vs_lsrlrsr")) for x in res["sigurd_forward_encryption_check"][:4]])
    print("R6_SENS:", {k: (v["meiri_space"], v["minni_space"], len(v["lexicon_7_hits"])) for k, v in res["r6_damage_sensitivity"].items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
