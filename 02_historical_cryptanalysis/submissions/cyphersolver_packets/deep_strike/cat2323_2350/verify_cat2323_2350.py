#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Cat #2323 & Cat #2350
(ASF MAP LXXII docs. 196, 200, 202, 206, 211 — Bernardo Rucellai 1482 HP cipher).

Builds directly on dbourdeau/cyphersolver targets/rucellai1482/ (which stalled under K_HP_v1
at 0.5088 on doc. 201, 0.6018 on 204/205, 0.8093 on 207/208, and 0.374 lexical
coverage on bare letters 200-211) by replacing K_HP_v1's 13 ad-hoc pair/context
rules with a clean 48-token 1-to-1 bare-ink glyph inventory (K_HP_v3) derived
strictly from contemporary clear-backed witnesses (MAP LXXII 201, 204/205, 207/208).

Read-only: performs zero filesystem writes (unless --emit-json is passed) and uses
Python standard library only.
"""

from __future__ import annotations

import base64
import collections
import json
import math
import pathlib
import random
import re
import sys
import zlib

# =============================================================================
# 1. CLEAN v3 BARE-INK KEY TABLE (48 active tokens; 0 pair hacks; 0 context rules)
# Tuple: (plaintext_value, kind, provenance, bare_ink_shape, attestation_note)
#   provenance = "clear" (directly attested in MAP LXXII 201, 204/205, or 207/208)
#              | "bare"  (absent from 201/204/207; attested >=2x across bare letters)
# =============================================================================
KEY_V3: dict[str, tuple[str, str, str, str, str]] = {
    "6":  ("a",       "letter",      "clear", "curved-top b / figure-6",                         "201, 204/205, 207/208"),
    "L":  ("a",       "letter",      "clear", "two short parallel vertical strokes (||)",        "201, 204/205, 207/208"),
    "oa": ("a",       "letter",      "clear", "small circle with right-extending horizontal tail (o-)", "201, 204/205, 207/208"),
    "e":  ("b",       "letter",      "clear", "small cursive e-loop",                            "201, 204/205, 207/208"),
    "f":  ("c",       "letter",      "clear", "script f with crossbar",                          "201, 204/205, 207/208"),
    "h":  ("d",       "letter",      "clear", "tall stem with right-curving bottom hook",        "201, 204/205, 207/208"),
    "7":  ("e",       "letter",      "clear", "right-pointing chevron > / 7",                    "201, 204/205, 207/208"),
    "Q":  ("e",       "letter",      "clear", "small circle with left-extending lead-in dash (-o)", "201, 204/205, 207/208"),
    "g":  ("e",       "letter",      "clear", "upright closed-bowl g / figure-8",                "201 (apertamente, parole), 204/205, 207/208"),
    "m":  ("f",       "letter",      "clear", "script m",                                        "201, 204/205, 207/208"),
    "n":  ("g",       "letter",      "clear", "tall curved n/j stem",                            "201, 204/205, 207/208"),
    "gP": ("g",       "letter",      "clear", "composite g/q joined to rho",                     "201 (segni), 204/205 (giustizia), 207/208 (allegro, segni)"),
    "q":  ("h",       "letter",      "clear", "plain unbarred q (no crossbar on descender)",     "201 (rocha, chonsentito), 204/205 (qualche, chomincia), 207/208 (che, ha)"),
    "b":  ("i",       "letter",      "clear", "straight vertical stem b (no top curve, no descender)", "201, 204/205, 207/208"),
    "oo": ("i",       "letter",      "clear", "double-circle ligature (oo)",                     "201, 204/205, 207/208"),
    "a":  ("l",       "letter",      "clear", "cursive a",                                       "201, 204/205, 207/208"),
    "y":  ("m",       "letter",      "clear", "tailed y / gamma",                                "201, 204/205, 207/208"),
    "d":  ("n",       "letter",      "clear", "round bowl with high curved/looped ascender",     "201, 204/205, 207/208"),
    "=":  ("n",       "letter",      "clear", "equals sign (=)",                                 "201, 204/205, 207/208"),
    "G":  ("o",       "letter",      "clear", "q with horizontal crossbar on descender (q-bar, bowl left)", "201, 204/205, 207/208"),
    "T":  ("o",       "letter",      "clear", "Greek pi",                                        "201, 204/205, 207/208"),
    "P":  ("p",       "letter",      "clear", "rho with horizontal crossbar on descender (rho-bar, bowl right)", "201, 204/205, 207/208"),
    "rP": ("p",       "letter",      "clear", "r + unbarred rho ligature",                       "201 (paolo, parole, opinione), 204/205, 207/208"),
    "s":  ("q",       "letter",      "clear", "small s/5-like glyph",                            "201, 204/205, 207/208"),
    "X":  ("r",       "letter",      "clear", "capital R with diagonal slash across leg",        "201, 204/205, 207/208"),
    "t":  ("s",       "letter",      "clear", "vertical stem with SINGLE horizontal crossbar",   "201, 204/205, 207/208"),
    "S":  ("s",       "letter",      "clear", "tilted open-top / sweeping-up-right &/S-loop",    "201 (san, chonsentito, segni), 204/205 (palese, disposizione), 207/208 (mostro)"),
    "c":  ("t",       "letter",      "clear", "cedilla-z / Greek xi",                            "201, 204/205, 207/208"),
    "1":  ("u",       "letter",      "clear", "single short vertical stroke (u/v)",              "201, 204/205, 207/208"),
    "%":  ("u",       "letter",      "clear", "looped x / % (u/v)",                              "201, 204/205, 207/208"),
    "C":  ("x",       "letter",      "clear", "crescent c-like sign",                            "204/205 (expedire); 196 L03"),
    "o":  ("z",       "letter",      "clear", "plain isolated small circle without tail",        "204/205 (disposizione, inposizione, mutazione, giustizia, contenteza, udienze), 207/208 (inanzi, alterazione)"),
    "LL": ("ll",      "double",      "clear", "vertical stem with DOUBLE horizontal crossbar",   "201 (quelli, quella), 204/205 (cappellari, alle), 207/208 (allegro, della, quelli)"),
    "PP": ("pp",      "double",      "clear", "capital E / epsilon",                             "204/205 (cappellari); confirmed in 211 (troppo)"),
    "SS": ("ss",      "double",      "clear", "tall diagonal slash (/)",                         "201 (mirassi), 204/205 (fussi, d'assai, essere), 207/208 (dispiacessi); confirmed in 211 (essere)"),
    "TT": ("tt",      "double",      "clear", "filled dot / small circle with horizontal bar (-o-)", "207/208 (detto L08, fatti L09); confirmed in 211 (fatto, lettere, sospettoso), 206 (sfatto), 202 (sospetto)"),
    "RR": ("rr",      "double",      "bare",  "serifed capital I",                               "bare-attested 8x across all 5 bare letters (211 errore; 196/202/206 Monferrato; 206 Ferrarese; 200 guerriero; 202 radurre)"),
    "Lo": ("che",     "nomenclator", "clear", "script l with superscript o",                     "201 (3x), 204/205 (7x)"),
    "B":  ("S.Lo",    "nomenclator", "clear", "capital B (Il Signor Lodovico Sforza)",           "204/205 (1x), 207/208 (1x)"),
    "O":  ("Signori", "nomenclator", "bare",  "dotted circle (circle with center dot)",          "bare-attested 3x across 2 bare letters (211 L02, 211 L06, 196 L12)"),
    "HP": ("",        "null",        "clear", "barred H + rho",                                  "201, 204/205, 207/208"),
    "1F": ("",        "null",        "clear", "1 + barred circle phi",                           "201, 204/205, 207/208"),
    "oP": ("",        "null",        "clear", "o + slash/rho",                                   "201, 204/205, 207/208"),
    "9":  ("",        "null",        "clear", "curved 9",                                        "201, 204/205, 207/208"),
    "V":  ("",        "null",        "clear", "inverted triangle",                               "201, 204/205, 207/208"),
    "D":  ("",        "null",        "clear", "capital D",                                       "201, 204/205, 207/208"),
    "J":  ("",        "null",        "clear", "tall sweeping descending J-hook run-boundary null", "204/205 (L16a); 20x across bare letters"),
    "F":  ("",        "null",        "bare",  "standalone barred-circle/T null",                 "bare-attested 2x (196 L12, 211 L07)"),
}

# =============================================================================
# 2. CONTEMPORARY CLEAR WITNESSES (KEY-EXTRACTION / TRAINING BENCHMARK)
# =============================================================================
CLEAR_WITNESSES: dict[str, list[tuple[str, str, str]]] = {
    "MAP_LXXII_201": [
        ("L05",  "s % Q LL b h oo X G f q L",          "quellidirocha"),
        ("L06",  "f q T = S 7 d c b c G",              "chonsentito"),
        ("L08",  "6 S f oa = b T V",                   "ascanio"),
        ("L11",  "f X Q S f g = h G P b 1",            "crescendopiu"),
        ("L12",  "s 1 7 LL 6 G rP oo = b T d 7",       "quellaopinione"),
        ("L14a", "V oP S g gP = b Lo",                 "segniche"),
        ("L14b", "d G c L X 7 Lo",                     "notareche"),
        ("L15",  "oa d G = P oa X g X 7 Lo",           "anonparereche"),
        ("L16a", "y b X 6 SS oo a T t c L c G",        "mirassilostato"),
        ("L16b", "t P oo X b c T",                     "spirito"),
        ("L16c", "S 6 = rP L G a T",                   "sanpaolo"),
        ("L18",  "V L P 7 X c 6 y g = c Q 9",          "apertamente"),
        ("L19a", "a 7 rP 6 X G a g V",                 "leparole"),
        ("L19b", "oo a y T h G h 7 a h oo X a g V 9",  "ilmododeldirle"),
    ],
    "MAP_LXXII_204_205": [
        ("L02a", "oP d G b h 1 e oo c 6 y T Lo s % oo", "noidubitamochequi"),
        ("L02b", "s 1 oa a f q 7 9", "qualche"),
        ("L03a", "y L a 6 h b S P T t oo o b G = Q", "maladisposizione"),
        ("L04a", "h L SS oa b 9 e 1 G = a % T n G Lo", "dassaibuonluogoche"),
        ("L05a", "f T d c g = c G 9", "contento"),
        ("L06a", "9 h oo rP L X y b n oa d 6 HP", "diparmigiana"),
        ("L07a", "D V 9 L a d G = P T c 7 X g", "alnonpotere"),
        ("L07b", "1F f oa PP 7 LL L X oo V", "cappellari"),
        ("L07c", "y oa a L f G = c 7 d c g o 6 Lo", "malacontentezache"),
        ("L08b", "1F Lo t 7 m 1 SS b P 6 a Q S g V", "chesefussipalese"),
        ("L10a", "n X oa V 1 6 c b", "grauati"),
        ("L11a", "h % d oa oo = P T t b o oo G d 7", "dunainposizione"),
        ("L11b", "Lo rP X 7 t c G = T", "cheprestono"),
        ("L12a", "7 a d G = f 1F b t b m L X g gP oo 1 S c b o b 6 = 7 Q C P 7 h b X g f L % t 7", "elnonsifaregiustizianeexpedirecause"),
        ("L13a", "oP B y T a c G a L X n G = 7 LL Q 1 h b 7 d o 7", "slomoltolargoalleudienze"),
        ("L13b", "V a oo e 7 X D 6 a 7 1F", "liberale"),
        ("L15a", "1F h 7 a h 1 f 6 m X L = f 7 t f G", "delducafrancesco"),
        ("L16a", "J V Lo a G h T d G b = t 7 f X g c G oo d rP L a Q S 7 6 t f oa d b T h L = b y G 7 a b e 7 X L a oo c 6 V", "chelodonoinsecretoinpaleseascaniodeanimoliberalita"),
        ("L17a", "s 1 6 a f q 7 f G = c T g Lo", "qualchecontoche"),
        ("L18a", "oP f q G y b = f oo L oa 7 SS g X 7 G rP b d b T = 7 h b y % c 6 o b T d 7 = Q a n G 1 7 X d T V oP 1F", "chominciaaessereopinionedimutazionenelgouerno"),
    ],
    "MAP_LXXII_207_208": [
        ("L00", "HP V 9 B h L D oP", "sloda"),
        ("L01", "1F rP X oo = 9 f b P T t V b y G S c X G 9 y HP T a c G 6 LL g gP X G HP 9 h 7 LL oa c V T X HP = 6 1F", "principosimostromoltoallegrodellatorna"),
        ("L02", "c L h oo oa t f 6 d b G HP 9 Q c m g X y G oP 9 V s 1 Q LL oo S g gP HP d b oo = L d o b f q 7 m V 9 % SS b L c X", "tadiascanioetfermoquellisegniinanzichefussiatr"),
        ("L03", "Q SS T f HP D q g 1 oo SS b y T HP 9 rP T oo 1F D % 7 h Q = HP h G f D q g = T d % 7 d HP b 1 oa a oo e", "essocheuscissimopoiuedendochenonuenualib"),
        ("L04", "Q X L y 7 HP = c g c D f 1F oP q Q d G 9 V = 7 X 6 f T a X G y P Q HP X t oo 9 h oa y 1 c G % b t T g c", "eramenteetchenoneracolrompersidamutouisoet"),
        ("L05", "HP m 7 f Q T n d oo V S g gP d T HP 9 f q 7 a b h b S rP 9 oo 6 f 7 SS b Q c oP D h oa HP h 1 7 h oo b d s % HP L", "feceognisegnochelidispiacessietdaduediinqua"),
        ("L06", "= D G d t b S Q = c HP b c T e Q d g f X 7 h b 6 y G rP s HP 9 1 g t c L oa a c 7 X 6 o oo T = Q a oa s", "nonsiesentitobenecrediamochequestaalterazione"),
        ("L07", "HP D 6 a 7 f T y g HP = T d q L t oa rP 1 c G S oo HP 9 V y 1 a oa X g b = n Q t c b h HP 1F f T t oo = G d", "laqualecomenonhasaputosimulareingesticosinon"),
        ("L08", "q L c oa f b 1 c HP 6 f G d a 7 P oa X HP G a Q g c V 9 9 q G oP oo 9 q oa h g TT HP 9 G L y g e Q X 9 V = L X h T 9", "hataciutaconleparoleethoggihadettoamebernardo"),
        ("L09", "a oa X gP 6 y Q = c g f q 7 a oo f G d HP V 1 b g = 7 rP Q d V D S L X g 7 L m 6 TT b t 1 6 g c f HP q Q oP 9 D", "largamentecheliconuiienepensareafattisuaetche"),
        ("L10", "= HP G d oo HP d c Q = D h g t c oa X g HP oP b = s 1 g t c L n V 7 a G t HP 9 oo 6 y T S c X L d h G h oo c Q 1F", "nonintendestareinquestagelosiamostrandodite"),
        ("L11", "y g X Q h 7 LL oa HP oa = oo y T S b c 6 h HP D b L t f HP 9 oa = oo G rP oa X S b b = HP t T y L % Q h 7 X g D 9", "meredellaanimositadiascanioparsiinsomauedere"),
        ("L12", "s HP 1 L a f D 9 q Q n 6 X e % n a HP G D 9 Q c f q 7 y b f HP T y 1 = V 9 b f q g X L G n d oo HP f T 9 t 6", "qualchegarbuglioetchemicomunicheraognicosa"),
    ],
}

# =============================================================================
# 3. FIVE BARE TARGET LETTERS (STRICTLY ZERO-DOF HELD-OUT)
# Cat #2323: MAP LXXII 211 (3 June 1482)
# Cat #2350: MAP LXXII 196 (3 July), 202 (11 July), 200 (19 July), 206 (4 Sept 1482)
# Scribal cancellations/expunctions visible at 5x are tagged [del:...] and produce
# no letters; rare unresolved glyph A in 196 L14a is preserved verbatim as [unk:A].
# =============================================================================
BARE_DOCS: dict[str, dict] = {
    "211": {
        "catalogue_id": 2323,
        "shelfmark": "ASF MAP LXXII, doc. 211 (image ids 79616 r, 79617 v)",
        "date": "3 June 1482 (verso endorsement: '.1482. / da Bernardo rucellaj / adi .iij. di giugno.')",
        "runs": [
            ("L00a", "oP V 7 y oa P L X g f G = rP Q d h 7 X g V"),
            ("L00b", "D t Q n d oo"),
            ("L00c", "HP y Q gP a T 9"),
            ("L01a", "d G c 6 X 7 1F"),
            ("L01b", "Lo S f X oo 1 Q X 7 Lo J"),
            ("L01c", "V t % c b f G = S f oo b 9"),
            ("L02a", "h b s 1 oa d c T 6 m L TT G O D"),
            ("L02b", "oP h b 6 rP T = f b oa X 7 9 s % g t c L V"),
            ("L03a", "oP rP Q X"),
            ("L03b", "J V a 7 TT g X Q P 6 X 7 Lo L X gP 1 oo S f Q 9"),
            ("L04a", "HP V rP G f T Lo"),
            ("L05a", "1F Lo P X 7 S 1 rP G t c T"),
            ("L05b", "h oa a f L = c G d T t c X G V"),
            ("L06a", "oP 6 n X L c % m b f oa X S b f G d s 1 7 t c oo O V"),
            ("L06b", "1F f G = P b 6 f 7 X 7 9"),
            ("L07a", "J L s 1 g t c 6 oo y rP X 7 S oa D h b F HP"),
            ("L07b", "oP 7 SS g X Q oo d 7 RR G X 7"),
            ("L08a", "J P 1 X 7 G % T a 1 c G h b X c oo h oo d [del:b] 6 G rP oa X 7 X g"),
            ("L09a", "oP f G = c Q f T b d G rP b = b [del:=] T = Q h oo c X G PP T t G S P g TT T t G 9"),
        ],
    },
    "206": {
        "catalogue_id": 2350,
        "shelfmark": "ASF MAP LXXII, doc. 206 (image ids 79606 r, 79607 v)",
        "date": "4 September 1482 (verso endorsement: '1482 / Da bernardo rucellaj ... / adi 4 di sette[m]bre.')",
        "runs": [
            ("L00a", "oP h 6 n oo 7 = G 1 6 d T = t b m L P g X = G d V 1F"),
            ("L01a", "J D HP Q a c 7 X oa b n T 9 V"),
            ("L01b", "h g 9 a c Q V S G X 9 T Lo"),
            ("L02a", "y % t f 6 L h oo X 7 Lo = G d oa 1 7 t oa L d G rP b 1 d Q Lo = T d"),
            ("L03a", "9 1F rP 7 X a G X T X Q P 1 c oa o b G = g V"),
            ("L04a", "HP 9 oP a 6 a 7 = c Q o L h g LL 7 n Q d c b h oo y G = m 7 RR L c T"),
            ("L05a", "f q G t c T X G S T = G y 6 a 7 f q G d c Q d c b 1F D J"),
            ("L06a", "V J 9 B t b c oo Q = g d 6 a 7 S L c G t m oa TT G h 7 a S = 7 LL g f q T S Q h b m g RR L X 7 t Q V 1F"),
        ],
    },
    "202": {
        "catalogue_id": 2350,
        "shelfmark": "ASF MAP LXXII, doc. 202 (image ids 79598 r, 79599 v)",
        "date": "11 July 1482 (verso endorsement: '1482 / Da Milano da Bernardo rucellaj / adi .xj. di luglio / Rta adi 17 detto')",
        "runs": [
            ("L00a", "V y G = m 7 RR 6 c T 9"),
            ("L00b", "J f L d f Q LL b 7 X g"),
            ("L01a", "D h oo f = t c T X G 1F"),
            ("L03a", "D V B 1F 9"),
            ("L05a", "V f G S c T X = J"),
            ("L05b", "a L P X 7 t c 6 d oo"),
            ("L06a", "h b h oo G"),
            ("L06b", "f T = c g d c b"),
            ("L07a", "B oP D V 9 1F Q c S rP b 6 = L n T G c 6 a 7 d c oo V"),
            ("L08a", "9 oP y G = m Q RR L c G"),
            ("L09a", "V B HP J 9"),
            ("L09b", "X 6 h 1 RR 7 V 9"),
            ("L10a", "9 6 G t rP g TT Q oo"),
            ("L10b", "HP 9 J X 7 q m X V 6 = f b oa"),
            ("L12a", "J S 9 1F 6 t f oa d oo T 9"),
            ("L12b", "B V oP 1F HP"),
        ],
    },
    "200": {
        "catalogue_id": 2350,
        "shelfmark": "ASF MAP LXXII, doc. 200 (image ids 79594 r, 79595 v)",
        "date": "19 July 1482 (verso endorsement: '.1482. / da Bernardo rucellaj / adi .19. di luglio. / Rta adi detto')",
        "runs": [
            ("L00a", "V a 1 b n oo q % G y T h 7 a h 1 f 6 h b f L a oa e X oo 6"),
            ("L01a", "J % g = 1 c G P Q X 6 a c X L"),
            ("L01b", "Lo s 1 7 LL oa"),
            ("L02a", "h b y G = S oo gP d T X 7 L t f 6 = b G"),
            ("L02b", "HP 9 t oo y G = 7 n 1 Q RR b 7 X T V"),
            ("L03a", "V Lo a % b n oo"),
            ("L03b", "B V J 9 V"),
            ("L04a", "D V Lo h 1 f 6 h b f L a oa e X b 6"),
            ("L04b", "S G X L"),
            ("L05a", "V 9 s % 7 t c T a 1 oo gP b"),
            ("L06a", "rP 7 X a G 6 rP T X d G f T a e"),
            ("L07a", "oP V J 9 HP"),
            ("L07b", "t 7 = G d P g X m T X o 6 T rP 7 X"),
            ("L08a", "V Q d HP"),
            ("L09a", "B V oP D 9"),
            ("L11a", "f 6 t c 7 LL 1 rP %"),
        ],
    },
    "196": {
        "catalogue_id": 2350,
        "shelfmark": "ASF MAP LXXII, doc. 196 (image ids 79582 r, 79583 v)",
        "date": "3 July 1482 (verso endorsement: '1482 / Da Milano / adi .iij. di luglio / Rta adi viij detto')",
        "runs": [
            ("L00a", "f G t c T X G V 6 ="),
            ("L00b", "D f 6 S G h oo L t f oa d b T V"),
            ("L01a", "a g f T d h oo o b G = 7 t 1 Q V"),
            ("L02a", "D a 7 f G = h b c oo T d g h Q a B V"),
            ("L03a", "HP h 6 n X 6 d h 7 L = oo y T 9"),
            ("L03b", "S a d P 7 c C P"),
            ("L04a", "oa S f 6 = oo G m % f T = m b d L c G HP"),
            ("L05a", "J n q b e 7 LL oo = b V 9"),
            ("L05b", "Q f T d m b = oo t b G"),
            ("L07a", "V f q Q a 1 b s 1 6 = h T S X L oa f 6 t c 7 a d % G 1 T V"),
            ("L08a", "f G = 9 rP 7 X b d c X G h 1 X a oo = P oa % b L 6 f q Q V J"),
            ("L09a", "% oa d T g a f G = c 7 n oo G 1 6 HP b e T a G gP = d b 6 Q a y 6 X f q 7 S h oo y G d m g"),
            ("L10a", "RR L c T V"),
            ("L10b", "h g d c X G Q h b"),
            ("L11a", "m % G X 6"),
            ("L12a", "J V f G = L t f q oa d b T F gP g = G 1 6 O"),
            ("L13a", "y T X e G h b % 7 c c oo f q T Lo"),
            ("L13b", "rP X Q t % P G d 7 V"),
            ("L14a", "J h 1 e oo c 6 y G = T d f oa o [unk:A] oo"),
            ("L14b", "h L X 6 X g"),
            ("L15a", "V Lo m X b a g 7 c 1 rP Q = S b L c S h g X d"),
            ("L16a", "y Q h oo 6 e % G = T X L 7 J"),
        ],
    },
}

# Embedded authentic Renaissance Italian quadgram log10*1000 model (top 3,000 quadgrams
# derived from dbourdeau/cyphersolver lang/lexicons/it.json.gz)
FLOOR_LP = -9.125
QUAD_B64 = (
    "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"
)
LEX_B64 = (
    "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"
)

QLOG: dict[str, float] = {
    k: v / 1000.0
    for k, v in json.loads(zlib.decompress(base64.b64decode(QUAD_B64)).decode("ascii")).items()
}
IT_WORDS4: set[str] = set(
    zlib.decompress(base64.b64decode(LEX_B64)).decode("ascii").splitlines()
)


def norm_it(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u").replace("j", "i")


def decode_tokens(tokens: list[str], strict_clear_only: bool = False) -> str:
    out: list[str] = []
    for t in tokens:
        if t.startswith("[del:") and t.endswith("]"):
            continue
        if t.startswith("[unk:") and t.endswith("]"):
            out.append("?")
            continue
        val, _kind, prov, _shape, _note = KEY_V3[t]
        if strict_clear_only and prov != "clear":
            out.append("?")
        else:
            out.append(val)
    return "".join(out)


def levenshtein(a: str, b: str) -> int:
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + (0 if ca == cb else 1))
        prev = curr
    return prev[-1]


def quad_score(text: str) -> float:
    s = norm_it(text)
    if len(s) < 4:
        return 0.0
    return sum(QLOG.get(s[i : i + 4], FLOOR_LP) for i in range(len(s) - 3)) / (len(s) - 3)


def lex_coverage(text: str, min_len: int = 4) -> float:
    s = norm_it(text)
    n = len(s)
    if n == 0:
        return 0.0
    covered = [False] * n
    for i in range(n):
        for L in range(min(16, n - i), min_len - 1, -1):
            if s[i : i + L] in IT_WORDS4:
                for k in range(i, i + L):
                    covered[k] = True
                break
    return sum(covered) / n


def shuffled_quad_null(
    runs: list[tuple[str, str]],
    strict_clear_only: bool,
    n_trials: int = 10000,
    seed: int = 20261226,
) -> dict:
    toks: list[str] = []
    for _lid, ct in runs:
        toks.extend(ct.split())
    raw_dec = decode_tokens(toks, strict_clear_only=strict_clear_only)
    q_real = quad_score(raw_dec)
    cov_real = lex_coverage(raw_dec, 4)
    n_letters = len(norm_it(raw_dec))

    letter_syms = sorted(k for k, v in KEY_V3.items() if v[1] == "letter")
    letter_vals = [KEY_V3[k][0] for k in letter_syms]
    sym_to_idx = {s: i for i, s in enumerate(letter_syms)}
    stream: list[int | str] = []
    for t in toks:
        if t.startswith("["):
            continue
        if t in sym_to_idx:
            stream.append(sym_to_idx[t])
        else:
            val, _kind, prov, _shape, _note = KEY_V3[t]
            if not (strict_clear_only and prov != "clear") and val:
                stream.append(norm_it(val))

    rng = random.Random(seed)
    shuf_qs: list[float] = []
    exceed = 0
    for _ in range(n_trials):
        pv = letter_vals[:]
        rng.shuffle(pv)
        s = "".join(pv[item] if isinstance(item, int) else item for item in stream)
        qs = sum(QLOG.get(s[i : i + 4], FLOOR_LP) for i in range(len(s) - 3)) / (len(s) - 3)
        shuf_qs.append(qs)
        if qs >= q_real:
            exceed += 1

    mean_q = sum(shuf_qs) / n_trials
    sd_q = math.sqrt(sum((x - mean_q) ** 2 for x in shuf_qs) / n_trials)
    z = (q_real - mean_q) / sd_q if sd_q > 0 else 0.0
    p_upper = (exceed + 1) / (n_trials + 1)
    return {
        "decoded_letters": n_letters,
        "lex4_coverage": round(cov_real, 4),
        "quad_real": round(q_real, 4),
        "quad_shuf_mean": round(mean_q, 4),
        "quad_shuf_sd": round(sd_q, 4),
        "quad_shuf_max": round(max(shuf_qs), 4),
        "z_score": round(z, 2),
        "exceed_count": exceed,
        "n_trials": n_trials,
        "p_value_upper": p_upper,
    }


def main() -> int:
    emit_json = "--emit-json" in sys.argv

    # 1. Verify key hygiene & attestation across clear witnesses and bare corpus
    clear_cnt: collections.Counter[str] = collections.Counter()
    for _wname, pairs in CLEAR_WITNESSES.items():
        for _lid, ct, _ref in pairs:
            for t in ct.split():
                if not t.startswith("["):
                    assert t in KEY_V3, f"Unmapped token {t} in {_wname}"
                    clear_cnt[t] += 1

    bare_cnt: collections.Counter[str] = collections.Counter()
    for _did, meta in BARE_DOCS.items():
        for _lid, ct in meta["runs"]:
            for t in ct.split():
                if not t.startswith("["):
                    assert t in KEY_V3, f"Unmapped token {t} in bare doc {_did}"
                    bare_cnt[t] += 1

    zero_total = [k for k in KEY_V3 if clear_cnt[k] + bare_cnt[k] == 0]
    zero_bare = [k for k in KEY_V3 if bare_cnt[k] == 0]
    assert not zero_total, f"Zero-occurrence key entries: {zero_total}"
    assert not zero_bare, f"Entries absent from bare corpus: {zero_bare}"

    # Verify provenance honesty: every "clear" entry must occur >=1x in CLEAR_WITNESSES
    for k, (_v, _kind, prov, _sh, _nt) in KEY_V3.items():
        if prov == "clear":
            assert clear_cnt[k] >= 1, f"Key {k} marked clear but clear_cnt=0"

    # 2. Contemporary clear-witness benchmarks
    clear_results: dict[str, dict] = {}
    for wname, pairs in CLEAR_WITNESSES.items():
        tot_l, tot_e = 0, 0
        for _lid, ct, ref in pairs:
            dec = norm_it(decode_tokens(ct.split(), strict_clear_only=True))
            refn = norm_it(ref)
            tot_l += len(refn)
            tot_e += levenshtein(dec, refn)
        acc = 1.0 - tot_e / tot_l
        assert acc >= 0.95, f"Clear witness {wname} below 0.95: {acc}"
        clear_results[wname] = {
            "ref_letters": tot_l,
            "edit_distance": tot_e,
            "agreement": round(acc, 4),
        }

    # 3. Strict zero-DOF (clear-only) and full-v3 10,000-trial shuffled-key null tests
    bare_results: dict[str, dict] = {}
    pooled_runs: list[tuple[str, str]] = []
    for did in ("211", "206", "202", "200", "196"):
        meta = BARE_DOCS[did]
        runs = meta["runs"]
        pooled_runs.extend(runs)
        res_0dof = shuffled_quad_null(runs, strict_clear_only=True, n_trials=10000, seed=20261226)
        res_full = shuffled_quad_null(runs, strict_clear_only=False, n_trials=10000, seed=20261226)
        assert res_0dof["exceed_count"] == 0 and res_0dof["z_score"] >= 14.0
        assert res_full["exceed_count"] == 0 and res_full["z_score"] >= 16.0
        bare_results[did] = {
            "catalogue_id": meta["catalogue_id"],
            "shelfmark": meta["shelfmark"],
            "date": meta["date"],
            "token_count": sum(len([t for t in ct.split() if not t.startswith("[del:")]) for _, ct in runs),
            "clear_only_0dof": res_0dof,
            "full_v3": res_full,
            "raw_runs": [
                {
                    "line": lid,
                    "tokens": ct,
                    "raw_decode_0dof": decode_tokens(ct.split(), strict_clear_only=True),
                    "raw_decode_full": decode_tokens(ct.split(), strict_clear_only=False),
                }
                for lid, ct in runs
            ],
        }

    pooled_0dof = shuffled_quad_null(pooled_runs, strict_clear_only=True, n_trials=10000, seed=20261226)
    pooled_full = shuffled_quad_null(pooled_runs, strict_clear_only=False, n_trials=10000, seed=20261226)
    assert pooled_0dof["exceed_count"] == 0 and pooled_0dof["z_score"] >= 28.0
    assert pooled_full["exceed_count"] == 0 and pooled_full["z_score"] >= 28.0

    ge2_total = sum(1 for k in KEY_V3 if clear_cnt[k] + bare_cnt[k] >= 2)
    eq1_total = sum(1 for k in KEY_V3 if clear_cnt[k] + bare_cnt[k] == 1)
    ge2_bare = sum(1 for k in KEY_V3 if bare_cnt[k] >= 2)
    eq1_bare = [k for k in sorted(KEY_V3) if bare_cnt[k] == 1]
    clear_prov = sum(1 for v in KEY_V3.values() if v[2] == "clear")
    bare_prov = [k for k in sorted(KEY_V3) if KEY_V3[k][2] == "bare"]

    summary = {
        "catalogue_ids": [2323, 2350],
        "target": "targets/rucellai1482 (ASF MAP LXXII 196, 200, 202, 206, 211)",
        "key_version": "K_HP_v3",
        "key_stats": {
            "active_entries": len(KEY_V3),
            "clear_witness_provenance": clear_prov,
            "bare_corpus_provenance": len(bare_prov),
            "bare_only_tokens": bare_prov,
            "total_corpus_ge2": ge2_total,
            "total_corpus_singletons": eq1_total,
            "bare_corpus_ge2": ge2_bare,
            "bare_corpus_singletons": len(eq1_bare),
            "bare_corpus_singleton_tokens": eq1_bare,
            "zero_occurrence_entries": 0,
            "pair_hacks": 0,
            "context_rules": 0,
        },
        "clear_witness_benchmarks": clear_results,
        "bare_documents": bare_results,
        "pooled_bare_5docs": {
            "clear_only_0dof": pooled_0dof,
            "full_v3": pooled_full,
        },
        "attestation_table": [
            {
                "sign": k,
                "value": KEY_V3[k][0],
                "kind": KEY_V3[k][1],
                "provenance": KEY_V3[k][2],
                "clear_count": clear_cnt[k],
                "bare_count": bare_cnt[k],
                "total_count": clear_cnt[k] + bare_cnt[k],
                "bare_ink_shape": KEY_V3[k][3],
                "note": KEY_V3[k][4],
            }
            for k in sorted(KEY_V3)
        ],
    }

    if emit_json:
        print(json.dumps(summary, indent=2, ensure_ascii=True))
        return 0

    # Optional in-place sibling parity check (skipped cleanly when run standalone from %TEMP%)
    here = pathlib.Path(__file__).resolve().parent
    sib_json = here / "cat2323_2350_verified.json"
    sib_tsv = here / "key.tsv"
    sibling_status = "standalone (no sibling files)"
    if sib_json.is_file() or sib_tsv.is_file():
        checked = []
        if sib_json.is_file():
            loaded = json.loads(sib_json.read_text(encoding="utf-8"))
            assert loaded == summary, "Mismatch between computed summary and sibling cat2323_2350_verified.json"
            checked.append("cat2323_2350_verified.json")
        if sib_tsv.is_file():
            tsv_rows = [
                ln.split("\t")
                for ln in sib_tsv.read_text(encoding="utf-8").splitlines()
                if ln and not ln.startswith("#")
            ]
            assert tsv_rows[0] == [
                "sign", "value", "kind", "provenance",
                "clear_count", "bare_count", "total_count", "bare_ink_shape", "note",
            ], "Unexpected key.tsv header"
            expected_rows = [
                [
                    r["sign"], r["value"] if r["value"] else "(null)", r["kind"], r["provenance"],
                    str(r["clear_count"]), str(r["bare_count"]), str(r["total_count"]),
                    r["bare_ink_shape"], r["note"],
                ]
                for r in summary["attestation_table"]
            ]
            assert tsv_rows[1:] == expected_rows, "Mismatch between computed attestation_table and sibling key.tsv"
            checked.append("key.tsv")
        sibling_status = "in-place parity PASS (" + ", ".join(checked) + ")"

    print("CAT #2323 & #2350 (ASF MAP LXXII 196/200/202/206/211) — K_HP_v3 VERIFICATION")
    print("=" * 78)
    print(f"Key hygiene: {len(KEY_V3)} active entries ({clear_prov} clear-witness + {len(bare_prov)} bare-attested {bare_prov})")
    print(f"  Full corpus : {ge2_total} attested >=2x + {eq1_total} singletons + 0 zero-occ")
    print(f"  Bare corpus : {ge2_bare} attested >=2x + {len(eq1_bare)} singletons {eq1_bare} + 0 zero-occ")
    print("\nContemporary clear witnesses (0 pair hacks, 0 context rules):")
    for wname, r in clear_results.items():
        print(f"  {wname:20s}: acc={r['agreement']:.4f} ({r['ref_letters']-r['edit_distance']}/{r['ref_letters']}, ed={r['edit_distance']})")
    print("\nStrict ZERO-DOF (45 clear-witness entries only) vs FULL K_HP_v3 (10,000 shuffled trials):")
    for did in ("211", "206", "202", "200", "196"):
        r0 = bare_results[did]["clear_only_0dof"]
        rf = bare_results[did]["full_v3"]
        print(
            f"  LXXII {did} (Cat #{bare_results[did]['catalogue_id']}): "
            f"0DOF lex4={r0['lex4_coverage']:.3f} quad={r0['quad_real']:.4f} z={r0['z_score']:+6.2f} (0/10k) | "
            f"FULL lex4={rf['lex4_coverage']:.3f} quad={rf['quad_real']:.4f} z={rf['z_score']:+6.2f} (0/10k)"
        )
    print(
        f"  POOLED 5 BARE DOCS : "
        f"0DOF lex4={pooled_0dof['lex4_coverage']:.3f} quad={pooled_0dof['quad_real']:.4f} z={pooled_0dof['z_score']:+6.2f} (0/10k) | "
        f"FULL lex4={pooled_full['lex4_coverage']:.3f} quad={pooled_full['quad_real']:.4f} z={pooled_full['z_score']:+6.2f} (0/10k)"
    )
    print(f"\nSibling check: {sibling_status}")
    print("ALL CHECKS PASSED (exit 0).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
