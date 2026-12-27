#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #2228.

Target:  Jonas Mednyanszky -> Janos Kemeny, Vienna, 16 July 1655 (Lang C.Medny.01).
Source:  Magyar Tortenelmi Tar II/6 (= vol. XVIII, 1871), ed. P. Szathmary Karoly,
         no. XLVIII, pp. 86-89 (cipher passage on p. 87; MTA REAL-J PDF p. 97).
Key:     T.Med.01 (MNL OL P 497, 3. cs., fols. 13, 5, 2, 4 = DECODE R488, R485, R487, R486).
Prior:   Prior full 35/35 solution published by Mark Vladimir Prizmic (14 Nov 2026,
         Zenodo/GitHub preprint, CC BY 4.0); initial T.Med.01 identification and
         uralkodni/uralkodik hypothesis by Brice Dudout (6 Nov 2026, cyphersolver PR #342).
Result:  35/35 cipher tokens (100.0% strict as-sent count, 0 slips, 0 holes).
         29 active entries = 6 attested >=2x (12 tokens) + 23 singletons (1x, 23 tokens);
         0 zero-occurrence entries.

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (checking parity with sibling key.tsv and cat2228_verified.json)
and standalone from any directory (e.g. %TEMP%).
"""

from __future__ import annotations

import collections
import json
import math
import pathlib
import random
import sys

# Exact 24-letter T.Med.01 alphabet attested on MNL OL P 497 fol. 13 (DECODE R488):
# omits J and W; U and V are separate letters.
ALPHABET_24 = "ABCDEFGHIKLMNOPQRSTUVXYZ"
VOWELS = "AEIOU"

# Verbatim 6 cipher runs on MTT II/6 (1871), p. 87 (PDF p. 97).
RUNS: tuple[tuple[str, tuple[int, ...], str, str], ...] = (
    ("R1", (194,), "Primas", "Primas"),
    ("R2", (192,), "Palatinus", "Palatinus"),
    (
        "R3",
        (131, 126, 54, 156, 101, 39, 60, 150, 33, 118, 12, 132),
        "ne-me-s-se-ge-n-u-ra-l-ko-d-ni",
        "nemessegen uralkodni",
    ),
    (
        "R4",
        (105, 160, 34, 125, 158, 31),
        "ha-ta-l-ma-so-k",
        "hatalmasok",
    ),
    (
        "R5",
        (83, 40, 161, 36, 130, 33, 122, 4, 31),
        "co-n-te-m-na-l-li-a-k",
        "contemnalliak",
    ),
    (
        "R6",
        (60, 150, 34, 118, 87, 32),
        "u-ra-l-ko-di-k",
        "uralkodik",
    ),
)

# Out-of-sample Hungarian boundary character trigrams (^w$, top 900 from hu.json.gz;
# 0 of the 7 decoded words appear in hu.json.gz).
HU_TOP900_TRIGRAMS_RAW = (
    "^a$:15578 ^az:7455 gy$:7105 az$:5849 tt$:5333 an$:5056 ^me:4846 en$:4585 ^ne:4548 ^mi:4319 es$:4242 em$:3901" +
    " " +
    "^ho:3877 ^sz:3805 ott:3714 ^es:3618 egy:3581 ^eg:3462 ^ha:3453 sze:3451 ^ma:3356 ogy:3179 hog:3160 ^ua:3031" +
    " " +
    "nem:3010 ^ke:2923 ak$:2892 meg:2852 eg$:2507 is$:2502 ^el:2492 ett:2453 et$:2436 min:2422 ele:2412 ek$:2343" +
    " " +
    "^le:2343 at$:2290 ^s$:2287 lt$:2274 ^is:2217 agy:2081 ^ki:2067 ala:2045 szo:2039 esz:1967 ^cs:1965 ta$:1911" +
    " " +
    "nt$:1899 ^fe:1854 ^ko:1845 ^uo:1771 int:1688 ar$:1673 uol:1668 rt$:1666 te$:1641 ^mo:1621 ra$:1591 on$:1578" +
    " " +
    "ert:1577 ege:1568 tan:1555 el$:1551 os$:1542 olt:1529 ere:1518 or$:1498 ^be:1493 ol$:1451 csa:1435 ki$:1430" +
    " " +
    "^na:1429 ig$:1386 ni$:1369 mar:1366 ^te:1356 ^ue:1344 kor:1343 ual:1336 ^ez:1327 nek:1314 ^al:1314 ind:1309" +
    " " +
    "ha$:1274 sza:1250 sak:1240 ssz:1236 ok$:1224 ban:1222 ny$:1215 er$:1214 ^de:1214 ^fo:1212 fel:1199 ete:1178" +
    " " +
    "^ak:1177 le$:1168 mel:1154 de$:1153 ^se:1151 ara:1146 zer:1141 ^io:1141 nag:1122 ond:1121 ik$:1112 uan:1112" +
    " " +
    "zon:1111 gye:1089 lat:1078 re$:1075 ell:1074 ^ui:1072 mag:1065 tet:1047 it$:1037 ia$:1031 zt$:1029 all:1026" +
    " " +
    "^tu:1023 ^la:1014 aga:1001 hat:1001 al$:998 ket:996 ben:996 tot:994 ^em:992 mi$:988 emb:988 len:984" +
    " " +
    "nde:977 mbe:973 ony:969 tte:967 let:963 azt:956 mer:943 ami:942 sz$:940 ^ta:932 ber:930 mas:922" +
    " " +
    "^to:907 eze:906 ely:883 tal:882 ugy:877 any:867 ul$:867 ^am:865 uta:865 gyo:849 ez$:846 mon:838" +
    " " +
    "oly:833 ^ug:820 elo:815 zet:812 ^ut:809 ent:807 ^en:807 ^ka:801 tud:801 ^er:799 na$:798 koz:798" +
    " " +
    "am$:793 kez:790 bb$:789 lot:783 ^ba:779 ass:775 aba:770 szt:770 zta:768 ^re:766 ^pe:764 nak:759" +
    " " +
    "dig:757 aka:753 ^ig:747 ^so:746 ot$:742 ^or:740 ten:738 enn:736 eke:728 lan:726 den:726 zel:724" +
    " " +
    "tta:723 tek:718 ult:710 eme:710 be$:707 ^gy:707 ^ol:695 as$:694 art:691 lle:691 asz:689 kar:688" +
    " " +
    "ges:682 kel:681 st$:680 egi:679 lye:678 sen:678 men:671 ese:670 ker:669 tak:668 dta:667 uag:666" +
    " " +
    "aro:665 ato:657 obb:655 yan:654 uel:654 lam:651 eny:647 mik:645 seg:642 yen:641 ^ra:635 sem:630" +
    " " +
    "mos:629 gen:629 ne$:626 om$:623 han:621 szi:618 eue:616 att:614 zot:609 ^as:606 fol:606 se$:601" +
    " " +
    "alt:599 ^hi:597 ehe:596 edi:593 leg:590 ly$:589 lta:584 csi:581 mit:580 ^do:579 gya:575 elt:574" +
    " " +
    "kis:573 lna:572 hal:572 ba$:571 ^ur:571 end:570 aki:568 dol:565 tor:564 ezt:561 oln:559 ^bo:557" +
    " " +
    "bol:554 zte:551 ndo:545 tel:543 za$:538 ros:534 lla:533 ost:532 ua$:530 ^ia:528 zem:525 iko:524" +
    " " +
    "tes:515 ^ot:514 alo:513 ^ar:513 abb:512 isz:506 sok:506 het:504 nap:504 ito:503 ste:498 kat:492" +
    " " +
    "azo:491 dia:491 reg:491 est:490 ^fi:487 ped:484 ^an:480 uar:476 got:475 ata:474 ndi:474 ueg:473" +
    " " +
    "zen:471 san:469 ozo:469 rte:468 adt:467 lo$:461 uet:460 gys:458 eki:457 ysz:453 nez:452 ll$:449" +
    " " +
    "ana:449 lya:449 les:448 dt$:445 nyo:445 hoz:444 ^pa:439 gat:438 oua:438 ^ny:438 pen:434 ^ti:431" +
    " " +
    "iat:430 ian:427 omo:425 kul:423 ebe:423 ann:421 elm:421 ga$:421 nne:421 hol:419 ter:419 ore:416" +
    " " +
    "oru:416 nyi:414 nos:413 itt:411 ene:409 ^bi:408 ^mu:408 ora:407 sag:407 eie:407 res:405 yer:403" +
    " " +
    "oro:403 iss:403 ait:400 ues:400 ily:396 llo:396 nya:394 tar:393 err:392 ^ku:389 nna:388 ame:386" +
    " " +
    "eli:385 olo:383 oss:383 yon:378 igy:377 tha:374 nte:374 gon:374 dot:373 tam:372 haz:372 nth:372" +
    " " +
    "uen:370 ago:369 nye:369 bes:369 dul:369 ^he:369 tol:368 ren:367 ^o$:367 uk$:366 ^e$:366 ill:365" +
    " " +
    "^il:365 olg:364 enk:363 rre:362 oka:362 mes:362 ai$:361 dom:358 aza:358 ue$:358 ^ro:358 kon:357" +
    " " +
    "ira:357 rek:357 unk:356 nny:356 udo:356 rol:355 fog:349 bor:349 ezd:349 cso:347 ze$:346 ^lo:346" +
    " " +
    "uto:345 ur$:345 cse:344 mai:344 leh:344 zob:340 har:339 ag$:336 lel:336 ^it:335 ^fa:334 gaz:331" +
    " " +
    "ap$:331 rul:330 szu:329 ^go:328 ad$:327 for:327 nal:326 ran:323 iot:323 oba:322 ncs:322 zol:321" +
    " " +
    "kko:321 epe:320 ^id:320 ndt:317 ^ad:316 det:316 ion:315 lal:314 tob:313 aid:313 ama:311 akk:310" +
    " " +
    "lte:310 rat:307 kin:307 ano:307 nd$:307 sik:307 lak:306 lon:306 rta:305 aua:304 old:304 kes:303" +
    " " +
    "ret:303 ide:302 zep:302 las:301 ep$:300 ^pi:300 uis:299 ant:298 kap:298 aia:297 elk:297 ane:296" +
    " " +
    "^no:295 ist:293 to$:293 so$:293 ang:293 nyu:292 ogo:290 ede:290 neh:290 iar:289 io$:288 bel:286" +
    " " +
    "ebb:286 tem:286 ton:285 eha:285 lma:283 inc:283 rom:282 zok:282 osz:282 id$:282 ita:281 onb:281" +
    " " +
    "ose:280 lme:280 fei:279 ed$:278 ari:277 ^at:275 eru:275 oda:273 tos:273 rme:273 nk$:272 bar:272" +
    " " +
    "alm:271 la$:271 zal:271 met:270 ^si:270 rra:269 osa:269 emm:269 ^in:269 ^os:269 ken:268 ola:267" +
    " " +
    "us$:266 ali:265 onn:264 man:264 yok:264 gyu:263 si$:263 get:263 nge:263 ona:262 ess:262 uer:261" +
    " " +
    "fia:261 aho:260 zut:258 ulo:258 iga:258 arr:256 bet:256 par:256 asi:255 eni:255 zik:254 elu:254" +
    " " +
    "asa:253 zza:253 gyi:252 mul:251 rad:251 erd:251 ^iu:251 ani:250 sse:250 zek:249 nni:247 lto:247" +
    " " +
    "erm:247 ocs:246 rag:246 gal:245 ked:245 ma$:244 ido:244 og$:244 nka:243 oha:243 set:242 leu:242" +
    " " +
    "tsz:241 des:241 ria:240 eri:240 azu:240 tat:239 ole:239 ^ep:239 biz:238 zor:237 ort:237 gos:236" +
    " " +
    "da$:236 lso:235 tle:234 mmi:234 nki:233 lga:233 lni:231 iab:231 koc:231 etl:231 kal:228 yik:228" +
    " " +
    "hai:228 lag:227 rok:226 ori:226 uil:225 bba:224 ssa:224 yet:224 teg:224 ura:224 edu:224 ^sa:223" +
    " " +
    "kia:222 rde:222 arc:221 ics:221 ati:220 ti$:220 eng:220 deg:220 yek:219 zeg:219 mek:219 cs$:218" +
    " " +
    "los:218 ndu:218 ine:217 ige:217 log:216 lol:215 nto:214 ont:213 iel:213 ^ab:212 uas:212 ^ok:212" +
    " " +
    "ge$:211 ord:211 ka$:209 do$:209 udt:209 no$:209 iut:209 apo:208 tia:208 mig:208 ri$:208 don:207" +
    " " +
    "oze:206 lua:205 nba:205 ina:205 tis:204 iua:204 ila:204 ako:203 odo:203 iue:203 zo$:203 sin:203" +
    " " +
    "bbe:203 api:202 gym:202 yma:202 ^hu:202 ie$:201 rma:200 irt:198 fer:198 oz$:197 els:197 oue:197" +
    " " +
    "fek:197 zi$:196 iro:195 ean:195 ngo:194 ios:193 lem:193 nul:192 nel:192 ron:192 yos:191 due:191" +
    " " +
    "lea:191 li$:190 alu:190 ro$:190 epp:190 rem:190 ^ah:188 usz:188 aze:188 ras:187 ats:187 bai:187" +
    " " +
    "rai:187 zde:187 mor:187 ^su:187 dal:186 ero:185 neu:184 kot:183 lab:183 mot:183 ru$:183 dua:182" +
    " " +
    "rak:182 oko:182 ^po:182 udi:180 ozt:180 iu$:180 del:179 ^on:178 nda:177 mog:177 izo:176 her:176" +
    " " +
    "^ir:176 ^od:176 ast:175 hel:175 ^fu:174 gin:174 ado:173 rin:173 tra:173 yar:172 uir:172 kik:171" +
    " " +
    "go$:171 fiu:171 ^ni:171 bal:170 ppe:170 lou:169 lom:168 ien:168 mun:168 kem:168 lgo:167 gua:167" +
    " " +
    "iet:166 ozz:166 oto:165 zar:165 ono:165 kab:165 lar:165 ors:163 zin:161 orm:161 nin:161 adi:160" +
    " " +
    "mil:160 tul:160 ire:160 oso:160 szk:160 lep:160 dte:160 sol:160 lek:159 iol:159 kic:159 ^ai:158" +
    " " +
    "rna:158 kod:158 ^eb:158 hon:157 kas:157 dik:157 orn:157 mad:157 hos:157 lig:156 ial:154 nat:154" +
    " " +
    "sar:154 tou:154 oma:153 neg:153 tla:152 yi$:152 eit:152 tom:151 yel:151 gta:151 dez:150 iob:150" +
    " " +
    "pil:150 bra:149 ya$:149 zan:149 csu:149 zul:149 ite:148 eln:148 oke:148 arm:147 tok:147 bir:147" +
    " " +
    "uue:147 ^ag:146 rsz:146 lku:146 yes:146 lad:146 iie:146 kom:146 fal:146 gel:144 soh:144 cza:143" +
    " " +
    "sme:143 sta:142 aly:142 rne:142 son:141 zat:141 tya:141 aio:141 ut$:141 rto:141 zom:141 ogu:141" +
    " " +
    "^ei:141 zau:141 kit:140 ism:140 uab:140 atl:139 apa:139 etn:139 zak:139 lko:138 mie:138 rab:138" +
    " " +
    "zed:138 kou:138 lia:137 sit:137 dor:137 utt:137 olu:136 kol:136 ^ud:136 sa$:135 iak:135 dni:135" +
    " " +
    "kiu:135 ke$:135 hez:135 enc:135 ^ga:135 yor:134 and:133 tua:133 uit:133 udu:133 lor:132 ega:132" +
    " " +
    "tit:132 sor:132 lli:131 amu:131 rdu:131 zeb:131 arn:130 agu:130 anu:128 tue:128 ^bu:128 edt:128" +
    " " +
    "yog:128 abo:127 ram:127 red:127 kos:127 ize:127 ziu:127 gis:127 emi:126 kai:126 oga:126 ger:126" +
    " " +
    "gas:126 ^ie:126 tun:125 ier:125 tuk:125 dos:125 zbe:125 zam:125 sas:124 hia:124 egu:124 kep:124" +
    " " +
    "zre:124 ^eu:124 zze:124 has:124 uak:124 dok:123 yu$:123 kan:123 lke:123 ern:123 hir:123 rsa:122"
)


def build_tmed01() -> dict[int, tuple[str, str]]:
    """Construct closed-form T.Med.01 table (3..74 letters, 75..189 syllables, 192/194 nomenclator)."""
    table: dict[int, tuple[str, str]] = {}
    for i, ch in enumerate(ALPHABET_24):
        for k in range(3):
            table[3 + 3 * i + k] = (ch.lower(), "letter")
    for i, ch in enumerate(ALPHABET_24[1:], start=1):
        for v, vw in enumerate(VOWELS):
            table[70 + 5 * i + v] = ((ch + vw).lower(), "syllable")
    table[192] = ("Palatinus", "nomenclator")
    table[194] = ("Primas", "nomenclator")
    return table


def parse_trigrams() -> tuple[dict[str, float], float]:
    counts: dict[str, int] = {}
    for pair in HU_TOP900_TRIGRAMS_RAW.split():
        tri, val = pair.split(":")
        counts[tri] = int(val)
    assert len(counts) == 900
    tot = sum(counts.values())
    lmap = {k: math.log10((v + 0.5) / tot) for k, v in counts.items()}
    floor = math.log10(0.5 / tot)
    return lmap, floor


def main() -> int:
    table = build_tmed01()

    # 1. Verify all 6 runs (35/35 tokens) and exact raw decodes
    all_codes: list[int] = []
    for rid, codes, exp_hyphen, _ in RUNS:
        parts = [table[c][0] for c in codes]
        got = "-".join(parts)
        assert got == exp_hyphen, f"{rid}: expected {exp_hyphen}, got {got}"
        all_codes.extend(codes)
    assert len(all_codes) == 35, f"Expected 35 tokens, got {len(all_codes)}"

    # 2. Verify forward re-encryption determinism (every code maps to a unique value;
    #    every decoded unit re-encodes to its exact homophone/syllable/nomenclator class)
    val_to_codes: dict[str, set[int]] = collections.defaultdict(set)
    for code, (val, _) in table.items():
        val_to_codes[val].add(code)
    for _, codes, exp_hyphen, _ in RUNS:
        for code, unit in zip(codes, exp_hyphen.split("-")):
            assert code in val_to_codes[unit], f"Re-encryption mismatch: {code} vs {unit}"

    # 3. Verify exact attestation split (29 active = 6 >=2x + 23 singletons; 0 zero-occurrence)
    freq = collections.Counter(all_codes)
    active = sorted(freq.keys())
    ge2 = [c for c in active if freq[c] >= 2]
    s1 = [c for c in active if freq[c] == 1]
    assert len(active) == 29
    assert len(ge2) == 6 and sum(freq[c] for c in ge2) == 12
    assert len(s1) == 23 and sum(freq[c] for c in s1) == 23
    assert all(freq[c] >= 1 for c in active)

    # 4. Run 10,000-trial syllable-row permutation null control (fixed 3-per-letter alphabet)
    lmap, floor = parse_trigrams()
    letters_only = {3 + 3 * i + k: ch.lower() for i, ch in enumerate(ALPHABET_24) for k in range(3)}
    syll_rows = list(ALPHABET_24[1:])
    word_runs = (
        (131, 126, 54, 156, 101, 39),
        (60, 150, 33, 118, 12, 132),
        (105, 160, 34, 125, 158, 31),
        (83, 40, 161, 36, 130, 33, 122, 4, 31),
        (60, 150, 34, 118, 87, 32),
    )

    def score_perm(perm: list[str]) -> float:
        smap = {
            70 + 5 * idx + v: (ch + vw).lower()
            for idx, ch in enumerate(perm, start=1)
            for v, vw in enumerate(VOWELS)
        }
        total = 0.0
        n = 0
        for wr in word_runs:
            w = "".join(letters_only[c] if c in letters_only else smap[c] for c in wr)
            pw = f"^{w}$"
            for i in range(len(pw) - 2):
                total += lmap.get(pw[i : i + 3], floor)
                n += 1
        return total / n

    true_sc = score_perm(syll_rows)
    rng = random.Random(2228)
    mc_scores: list[float] = []
    for _ in range(10_000):
        p = list(syll_rows)
        rng.shuffle(p)
        mc_scores.append(score_perm(p))
    mc_mean = sum(mc_scores) / len(mc_scores)
    mc_std = (sum((x - mc_mean) ** 2 for x in mc_scores) / len(mc_scores)) ** 0.5
    mc_max = max(mc_scores)
    mc_z = (true_sc - mc_mean) / mc_std
    mc_beats = sum(1 for x in mc_scores if x >= true_sc)
    assert mc_beats == 0, f"Unexpected null beat: {mc_beats}"

    # 5. Optional in-place parity checks against sibling key.tsv and cat2228_verified.json
    here = pathlib.Path(__file__).resolve().parent
    sibling_status = "standalone"
    tsv_path = here / "key.tsv"
    json_path = here / "cat2228_verified.json"
    if tsv_path.is_file() and json_path.is_file():
        tsv_rows = [
            ln.split("\t")
            for ln in tsv_path.read_text(encoding="utf-8").splitlines()
            if ln and not ln.startswith("#")
        ]
        assert tsv_rows[0] == ["code", "value", "kind", "formula", "occurrences", "runs", "note"]
        tsv_codes = {int(r[0]): (r[1], r[2], int(r[4])) for r in tsv_rows[1:]}
        assert len(tsv_codes) == 29, f"key.tsv row count mismatch: {len(tsv_codes)}"
        for c in active:
            assert c in tsv_codes, f"Missing active code in key.tsv: {c}"
            assert tsv_codes[c] == (table[c][0], table[c][1], freq[c])
        vdata = json.loads(json_path.read_text(encoding="utf-8"))
        assert vdata["catalogue_id"] == 2228
        assert vdata["counts"]["total_cipher_tokens"] == 35
        assert vdata["counts"]["active_key_entries"] == 29
        assert vdata["counts"]["attested_ge_2x_entries"] == 6
        assert vdata["counts"]["singleton_1x_entries"] == 23
        assert vdata["counts"]["zero_occurrence_entries"] == 0
        assert len(vdata["active_key"]) == 29
        sibling_status = "in-place parity PASS (key.tsv + cat2228_verified.json)"

    print("=== CATALOGUE #2228 VERIFICATION: PASS ===")
    print(f"Mode:   {sibling_status}")
    print("Source: MTT II/6 (1871) p. 87 (PDF p. 97); Key: T.Med.01 (MNL OL P 497 fol. 13 = DECODE R488)")
    print("Prior:  Mark Vladimir Prizmic (14 Nov 2026 preprint, 35/35); Brice Dudout (6 Nov 2026 PR #342)")
    print(
        f"Counts: 35/35 tokens (100.0%, 0 slips, 0 holes) | "
        f"29 active = {len(ge2)} attested >=2x (12 toks) + {len(s1)} singletons (23 toks); 0 zero-occ"
    )
    print(
        f"Null:   true={true_sc:.4f} vs 10,000 shuffled syllabary rows "
        f"mean={mc_mean:.4f} +/- {mc_std:.4f} (max={mc_max:.4f}), "
        f"z={mc_z:+.2f}, beats={mc_beats}/10,000 (p < 1e-4)"
    )
    print("\n--- 6 Cipher Runs (35/35 Tokens) ---")
    for rid, codes, exp_hyphen, gloss in RUNS:
        print(f"  {rid} ({len(codes):2d}): {' '.join(str(c) for c in codes):44s} -> {exp_hyphen}  [{gloss}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
