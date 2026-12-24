#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for Le Figaro B4 notice #5960 (1890-09-28).

Reproduces every quantitative count and negative cipher sweep across the 16
visually transcribed 1889-1892 B4 notices (part of the 52-notice catalogued
B4 series, 1888-05-02 to 1892-06-14), separating letter+digit codes (Layer 1)
from CVC-dominant 3-letter code tokens introduced in October 1889 (Layer 2).

No plaintext decryption is claimed for the coded tokens; verdict is
TRAFFIC_CARD_ONLY with multi-message structural characterization.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import collections
import json
import re
from typing import Any

TARGET_ID = 5960
TARGET_DATE = "1890-09-28"
TARGET_RAW_INK = "B4 g2, g3 depuis ton dép., à toi avec D tout est sous ta gar. mer col lor n8, lux M1."
TARGET_TOKENS = [
    "B4", "g2", "g3", "depuis", "ton", "dép.", "à", "toi", "avec", "D", "tout", "est",
    "sous", "ta", "gar.", "mer", "col", "lor", "n8", "lux", "M1",
]
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALPHA25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
VOWELS = set("aeiou")

# All 16 catalogued 1889-1892 B4 notices (visually inspected from contact sheet)
B4_1889_1892: list[tuple[str, str]] = [
    ("1889-10-03", "B4, g2, aaa, adncb, ame, mar, var, var, att. ta dép. av. imp., pl. que jam. n8 en toi foi et en D, n8 Lux M1."),
    ("1889-10-24", "B4, m9, tes 2 chér. let. cons. af. doul. var ame enf. Paris moc 26N m8 lor car oui mer, à t. av. D, n8 n6 M1"),
    ("1890-09-28", "B4 g2, g3 depuis ton dép., à toi avec D tout est sous ta gar. mer col lor n8, lux M1."),
    ("1890-09-30", "B4. g2, a8, sens ta ch. pens. veil. sur n. deux sout cour pend. h. trist de l'ab. M2 lor mer mil n6 M 1."),
    ("1890-10-01", "B4 g2 g3 l. de toi los n2 m2 tout stg mes. n6 M1."),
    ("1890-10-02", "B4, r. let. de médail. merci car suis si tris. dis moi que m8, vis seul av. ta pens. lor mer n8 n6 M1."),
    ("1890-10-03", "B4 m3, g6 ma meil. pens. en toi foi esp. mer Lux M I."),
    ("1890-10-04", "B4 g2 r let, conf en toi pr q.t se réal. com. dit. aaa. g3 ldt, af. c. q. j'end. t. ma pens. à toi mer n8 n6 M1."),
    ("1890-10-05", "B4, g2, trist. indic. écris le pl. pos. pr sout. cour, et B2, vis seul av. D. et ta pens. cq mil Lux M1."),
    ("1890-10-06", "B4, g2, tris. av. r. let. sans auc. s. att. dem. imp. aaa. adncb. garde nous deux, mar, lor, sim, mil, Lux M1"),
    ("1890-10-07", "B4, merc. pr ch. pens. tt est ta gar. foi. esp. Lux M1."),
    ("1890-10-08", "B4 g4 l et Mq, g5 ret. adncb. n2. c6 suc lor n6 M1."),
    ("1890-10-09", "B4, g2 sol enf. Paris ai tant souf av. q. bonh. ce mes. te dit sic lor mer, g9, n8 n8 n6 far Lux M1."),
    ("1892-06-09", "B 4. Prof. tri. inq. adncb. qDng. mer Lux M 1."),
    ("1892-06-11", "B 4. rl. gr. chag. abs. adnd. ser. si h. t. rev. tj ff. M 1."),
    ("1892-06-14", "B 4. r. l. ver. ta m. ce s., si tris. att. ret. mer n6. M 1."),
]

MYSTERY_TRIS = [
    "mer", "col", "lor", "mil", "sim", "mar", "var", "far",
    "los", "stg", "suc", "sic", "sol", "moc", "ldt",
]

FR_3 = {
    "les", "des", "est", "une", "que", "qui", "pas", "par", "sur", "mon", "ton", "son",
    "mes", "tes", "ses", "nos", "vos", "oui", "non", "moi", "toi", "lui", "eux", "car",
    "mas", "bon", "ame", "ami", "vie", "mal", "peu", "ete", "fin", "tot", "dit", "vis",
    "sou", "fou", "feu", "eau", "air", "mer", "col", "lor", "mil", "sol", "mar", "far",
    "sim", "sic", "los", "suc", "vue", "rue", "cel", "cet", "ces", "aux", "dan", "pou",
    "vou", "fau", "sai", "vai", "fai", "jeu", "rie", "tre", "tro", "vra", "dou", "cou",
    "jou", "tou", "bel", "tel", "nel", "gel", "sel",
}


def is_cvc(w: str) -> bool:
    return len(w) == 3 and (w[0] not in VOWELS) and (w[1] in VOWELS) and (w[2] not in VOWELS)


def run_replay() -> dict[str, Any]:
    codes_ld: collections.Counter[str] = collections.Counter()
    tri_counts: collections.Counter[str] = collections.Counter()
    mer_and_merci_dates: list[str] = []
    for dt, txt in B4_1889_1892:
        for m in re.findall(r"\b[a-zA-Z]\s?[0-9]\b", txt):
            codes_ld[m.replace(" ", "")] += 1
        words = re.findall(r"\b[a-zA-Z]{3}\b", txt.lower())
        for w in words:
            if w in MYSTERY_TRIS:
                tri_counts[w] += 1
        if re.search(r"\bmer\b", txt.lower()) and "merci" in txt.lower():
            mer_and_merci_dates.append(dt)

    # Check CVC structure across the 15 mystery 3-letter tokens
    cvc_tokens = [w for w in MYSTERY_TRIS if is_cvc(w)]
    non_cvc_tokens = [w for w in MYSTERY_TRIS if not is_cvc(w)]

    # Negative Caesar (26 and 25 no-W), Atbash, and Reverse checks
    caesar_hits: dict[str, list[dict[str, Any]]] = {}
    for al_name, al in (("26", ALPHA), ("25_noW", ALPHA25)):
        best = []
        for sh in range(1, len(al)):
            hits = 0
            for w in MYSTERY_TRIS:
                wu = w.upper()
                if all(c in al for c in wu):
                    dw = "".join(al[(al.index(c) + sh) % len(al)] for c in wu).lower()
                    if dw in FR_3:
                        hits += 1
            if hits >= 3:
                best.append({"shift": sh, "fr3_hits": hits})
        caesar_hits[al_name] = best

    atbash_sample = {
        w: "".join(ALPHA[25 - ALPHA.index(c)] for c in w.upper()).lower()
        for w in ("mer", "col", "lor")
    }
    reverse_sample = {w: w[::-1] for w in ("mer", "col", "lor")}

    # Check cat5960 'mer col lor' shifts (non-lexical)
    s9 = "MERCOLLOR"
    mercollor_shift1 = "".join(ALPHA[(ALPHA.index(c) + 1) % 26] for c in s9)
    mercollor_shift13 = "".join(ALPHA[(ALPHA.index(c) + 13) % 26] for c in s9)

    return {
        "target_id": TARGET_ID,
        "target_date": TARGET_DATE,
        "raw_ink": TARGET_RAW_INK,
        "target_token_count": len(TARGET_TOKENS),
        "target_tokens": TARGET_TOKENS,
        "catalogue_total_b4_notices": 52,
        "catalogue_year_counts": {"1888": 36, "1889": 2, "1890": 11, "1892": 3},
        "transcribed_1889_1892_count": len(B4_1889_1892),
        "layer1_ld_counts": dict(sorted(codes_ld.items())),
        "layer2_trigram_counts": dict(tri_counts.most_common()),
        "layer2_distinct_trigrams": len(MYSTERY_TRIS),
        "layer2_cvc_count": len(cvc_tokens),
        "layer2_cvc_tokens": cvc_tokens,
        "layer2_non_cvc_tokens": non_cvc_tokens,
        "mer_and_merci_cooccurrence_dates": mer_and_merci_dates,
        "negative_checks": {
            "caesar_shifts_ge3_fr3_hits": caesar_hits,
            "atbash_mer_col_lor": atbash_sample,
            "reverse_mer_col_lor": reverse_sample,
            "mercollor_rot1": mercollor_shift1,
            "mercollor_rot13": mercollor_shift13,
        },
    }


def main() -> int:
    print(json.dumps(run_replay(), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
