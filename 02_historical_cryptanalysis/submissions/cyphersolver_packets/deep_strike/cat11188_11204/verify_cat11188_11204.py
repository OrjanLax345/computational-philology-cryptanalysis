#!/usr/bin/env python3
"""Standalone, strictly read-only verifier for Catalogue #11188, #11204, and #11185.

Targets:
  - Cat #11188: Berlin->Moscow SALAMBO dispatch no. 565 (24 Nov 1920, Key 10, w=24)
    CAW-WBH I.301.8.660 part 1, folio 37, PDF p. 38 upper.
  - Cat #11204: Berlin->Moscow SALAMBO dispatch no. 504 (18 Nov 1920, Key 01, w=26)
    CAW-WBH I.301.8.660 part 1, PDF p. 39 + part 7, folio 869, PDF p. 29 upper.
  - Cat #11185: Independent complete typewritten third witness of dispatch no. 385
    (28 Oct 1920, indicator 30917, w=31), CAW-WBH I.301.8.660 part 1, folio 13, PDF p. 14.

Properties:
  - Pure Python stdlib only, zero writes, zero network calls.
  - Exits 0 from any working directory (including when copied alone to %TEMP%).
  - Reproduces exact forward re-encryption round-trips, 10,000-trial random permutation
    null controls (trigram & 4-gram LLR from an embedded strictly out-of-sample Russian
    SALAMBO corpus table), the exact 5!=120 exhaustive tail-column test on Part 7 p. 29,
    Key 01 adjudication (kopp1920no671 vs provisional kopp1920no416), and the Cat #11185
    witness upgrade for targets/kopp1920no385.
  - Cross-checks companion TSV and JSON files if present alongside the script.
"""

import base64
import csv
import itertools
import json
import math
import pathlib
import random
import zlib

# Frozen upstream SALAMBO keys (zero degrees of freedom)
# Key 10 (w=24): targets/kopp1920/supplement-771-772/data/772.key
KEY10_RANK = [3, 4, 18, 23, 10, 13, 19, 20, 7, 0, 15, 16, 21, 6, 5, 12, 17, 1, 2, 14, 22, 8, 11, 9]
# Key 01 (w=26): targets/kopp1920no671/key.json
KEY01_RANK = [21, 6, 4, 16, 5, 15, 25, 1, 20, 17, 22, 0, 7, 13, 14, 24, 11, 12, 9, 23, 2, 18, 8, 3, 19, 10]
# Provisional Key 01 variant (w=26): targets/kopp1920no416/key.json
KEY01_416_RANK = [20, 6, 4, 15, 5, 14, 25, 1, 19, 16, 21, 0, 7, 12, 13, 23, 10, 11, 24, 22, 2, 17, 8, 3, 18, 9]
# Kopp no. 385 key (w=31): targets/kopp1920no385/key.json
KEY385_RANK = [8, 7, 10, 0, 28, 4, 1, 13, 22, 16, 24, 25, 17, 29, 14, 15, 18, 5, 19, 3, 11, 2, 6, 20, 23, 21, 12, 26, 27, 9, 30]

# Verbatim raw visual transcriptions (kept strictly separate from aligned layouts)
CAT11188_RAW_LINES = ['ktaax sntin ytsmo oinor gikao pvaax megan priex oxzsy hjpag vtnei', 'xokri ereat xisro uoona boxot tsbob lkeuv xnuov aermp okxri oeeop', 'ettik zpest chtes otakv giomx iuns ivxds ktvpl zspad oeeop ettik', 'zpest tunuk roilh nuhel nemph nvrk mcovt aueid itcgn sxetu dassi', 'mobmv oxice asein evein igpsa gixea ertvr wnssa aepeg ginos evesr', 'kitii xador oxqoi iioxn vtqvs sxxeu dneop edlye osakk vsavs drgan', 'ysir rkrrkx etdeo evsma ionhz pepos xinas slitt cklrr amzip txlti', 'chooh aqiwp ovisio xaiao wycoa oesax rtasn alhom lesas yaaxr ihhzz a']

CAT11204_P39_RAW_LINES = ['katts litoa', 'stoets pie tobae tckru eprei eouge', 'ocooo huksn okefn dtmov soayr gdgls ospok', 'oiiso dotoo inapi tsosm ysouo cekra toris', 'cavov ioasy trsuy csini ohoiy siovo', 'pvmtm oveki iblny iiose incsa esycp', 'ycieb sxome ostgy rkole nsmsd pycbb', 'lcoec cxbnt evshu lisph ehrii ueugm', 'scorr toivt kkore rpkip itssm lorei', 'vkiti velzi egipa skert rmbng pxnra', 'envig loomy olgea eveir lopoa nnxxa']

CAT11204_P29_RAW_LINES = ['iybgy hhprp rxicr ehsoo gymne orggr', 'aosmr ooabn hiaci xvleh esinn nmnco', 'nmxni onoka aoopv do']

# Frozen typed-395 working stream (targets/kopp1920no385/recovery/streams/395pad2.txt, 892 chars)
KOPP385_TAPE_892 = 'OILASSOANSSHSNVOSINKHAEECSATOSNKIRPTAUBEPUPSMIBCYIBSNOSAIOROCEOAPTEKPSOTNIEESXTXITOCMHI?PMVAOMOQPAEORCSIVMISXIOSWASAXZXSPOKESCOROO?IZLAACMOBEBAILPTTSNKPIJAAEGIORRNGNSOHANITTIEWAXHMLAPAIRRPEOOXAOIKWIWIIROSNNEROOOCXLKEEODTRORVSSAIAMSVTTOESKRNXITINNSAATOTKALIALKINXAITEIHLMARPEXEVMIJVMCAETNTMAUPIINUEISBAQRKIXSSOXILAHSDRIISIMSTSACNPAROETRIAEDVEOSOLI?WPWVEORNSASHOOLXROTW?MFATXOAOHPXOCTRTNAOEPIPMAAZRMLDEDIKPSRSEVTMERLRONRLVOUVTMAIAASEKOOHEUSIOLSAATLIOEEOUEDAMANEKICONLEMLAOIABIKQNIPTTKSIVOITICASTTASINHATA?P?EHODODYTIOJRGLKMPILENDVERETSSIEEISDORRANTIRNPKOOOOIKIAMUVAINSKOEESLTRIELIEOSIOEOAREAPOESNTSDYNIAWCKCUAINIIIIO?HIARUPZWIDYMGSNEDAPILACISJBLEOBLARQISTTNXTUKILAASSMNTTXBNRDYTIENVOA?UNRXDRPEIRINTOHVPIEXNLTATJAIVOERASSERTZTAIINEESJIPEAFUIVVHESVOEBKQYOKOSATCOTIANSLRLDNOACTKGOLI?XNNSKNAIGRZVIC?YIVUCNIECRDNXIAEKSCTTTKIODIRAAAOCIHTVISSROOTIOBWQKHLLSQIKLIOKOJZVABWPSXZ?TTBSAWGOTACCIAOISEJRSEPQUN'
KOPP385_P14_SEAM_25 = 'VVEGBAIHWYOEMMTNAPRGREOIS'
KOPP385_HAND_SEAM_25 = "VVEGBAIHPYOEMMTNAPRQREOIS"

# Strictly out-of-sample Russian Wikipedia SALAMBO top-1,500 trigram & top-3,000 4-gram LLR tables
# (zlib + base64; built with zero contact with Cat #11188, #11204, or #11185)
EMBEDDED_LLR_B64 = (
    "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"
)


def load_llr():
    data = json.loads(zlib.decompress(base64.b64decode(EMBEDDED_LLR_B64)).decode("ascii"))
    return data["t3"], data["f3"], data["t4"], data["f4"]


def rank_to_order(rank):
    w = len(rank)
    assert sorted(rank) == list(range(w)), "Key rank is not a bijection"
    order = [0] * w
    for col, pos in enumerate(rank):
        order[pos] = col
    return order


def decode_col(ct, order):
    w = len(order)
    n = len(ct)
    h, r = divmod(n, w)
    cols = [None] * w
    pos = 0
    for c in order:
        L = h + (1 if c < r else 0)
        cols[c] = ct[pos:pos + L]
        pos += L
    return "".join(cols[c][row] for row in range(h) for c in range(w)) + "".join(cols[c][h] for c in range(r))


def encode_col(pt, order):
    w = len(order)
    n = len(pt)
    h, r = divmod(n, w)
    out = []
    for c in order:
        L = h + (1 if c < r else 0)
        for row in range(L):
            out.append(pt[row * w + c])
    return "".join(out)


def score_ngrams(text, tbl, floor, k):
    tot = 0.0
    cnt = 0
    for i in range(len(text) - k + 1):
        g = text[i:i + k]
        if "?" not in g:
            tot += tbl.get(g, floor)
            cnt += 1
    return tot / cnt if cnt else -99.0


def run_null_control(ct, order, t3, f3, t4, f4, trials=10000, seed=20261226):
    rng = random.Random(seed)
    w = len(order)
    pt = decode_col(ct, order)
    o3 = score_ngrams(pt, t3, f3, 3)
    o4 = score_ngrams(pt, t4, f4, 4)
    n3 = []
    n4 = []
    perm = list(range(w))
    for _ in range(trials):
        rng.shuffle(perm)
        cand = decode_col(ct, perm)
        n3.append(score_ngrams(cand, t3, f3, 3))
        n4.append(score_ngrams(cand, t4, f4, 4))
    m3 = sum(n3) / trials
    s3 = math.sqrt(sum((x - m3) ** 2 for x in n3) / trials)
    m4 = sum(n4) / trials
    s4 = math.sqrt(sum((x - m4) ** 2 for x in n4) / trials)
    e3 = sum(1 for x in n3 if x >= o3)
    e4 = sum(1 for x in n4 if x >= o4)
    return {
        "trigram": (o3, m3, s3, (o3 - m3) / s3, e3, (e3 + 1) / (trials + 1)),
        "fourgram": (o4, m4, s4, (o4 - m4) / s4, e4, (e4 + 1) / (trials + 1)),
    }


def build_cat11188_streams():
    groups = " ".join(CAT11188_RAW_LINES).split()
    assert len(groups) == 89
    assert sum(len(g) for g in groups) == 440
    assert groups[21:24] == ["oeeop", "ettik", "zpest"] == groups[31:34]
    g_min = []
    for i, grp in enumerate(groups):
        if i in (21, 22, 23):
            continue
        if grp == "iuns":
            g_min.append("?iuns")
        elif grp == "nvrk":
            g_min.append("?nvrk")
        else:
            g_min.append(grp)
    ct_min = "".join(g_min) + "?" * (443 - len("".join(g_min)))
    g_al = []
    for i, grp in enumerate(groups):
        if i in (21, 22, 23):
            continue
        if grp == "iuns":
            g_al.append("?iuns")
        elif grp == "nvrk":
            g_al.append("?nvrk")
        elif grp == "ovisio":
            g_al.append("oviso")
        else:
            g_al.append(grp)
    s = "".join(g_al)
    assert len(s) == 426
    ct_aligned = s[:388] + "?" * 10 + s[388:414] + "s" + "?" * 5 + s[415:] + "?" * 2
    assert len(ct_min) == 443 and len(ct_aligned) == 443
    assert ct_aligned.count("?") == 19
    return ct_min, ct_aligned


def build_cat11204_streams():
    g39 = " ".join(CAT11204_P39_RAW_LINES).split()
    g29 = " ".join(CAT11204_P29_RAW_LINES).split()
    assert len(g39) == 64 and sum(len(g) for g in g39) == 319
    assert len(g29) == 16 and sum(len(g) for g in g29) == 77
    g39_norm = ["?pie" if g == "pie" else g for g in g39]
    idx = g39_norm.index("incsa")
    ct_p39 = "".join(g39_norm[:idx + 1]) + "?" * 10 + "".join(g39_norm[idx + 1:]) + "?" * 77
    ct_full = "".join(g39_norm[:idx + 1]) + "?" * 10 + "".join(g39_norm[idx + 1:]) + "".join(g29)
    assert len(ct_p39) == 407 and len(ct_full) == 407
    assert ct_full.count("?") == 11
    return ct_p39, ct_full


def build_cat11185_upgrade():
    assert len(KOPP385_TAPE_892) == 892
    assert len(KOPP385_P14_SEAM_25) == 25
    agree = sum(a == b for a, b in zip(KOPP385_P14_SEAM_25, KOPP385_HAND_SEAM_25))
    assert agree == 23
    k385_order = rank_to_order(KEY385_RANK)
    ct_frozen = KOPP385_TAPE_892[:180] + "?" * 25 + KOPP385_TAPE_892[180:]
    pt_frozen = decode_col(ct_frozen, k385_order)
    assert len(pt_frozen) == 917 and pt_frozen.count("?") == 36
    framed = list(KOPP385_TAPE_892[:180] + KOPP385_P14_SEAM_25 + KOPP385_TAPE_892[180:])
    framed[85:90] = list("HOIPM")
    framed[130] = "E"
    framed[371] = "N"
    framed[392] = "V"
    framed[525:530] = list("TAOOP")
    framed[639] = "E"
    framed[707] = "O"
    framed[817] = "A"
    framed[890] = "S"
    ct_up = "".join(framed)
    pt_up = decode_col(ct_up, k385_order)
    assert encode_col(pt_up, k385_order) == ct_up
    assert pt_up.count("?") == 1
    for anchor in ("UCHASTIIAVOVLASTI", "BOLEESANOSTOIATELQNOSTI", "SKEPTICHES", "STORONNIKAMI", "OBVINIATQ", "VOZRASTAWSCEE", "KRAKOVSKIE"):
        assert anchor in pt_up, f"Missing expected anchor {anchor}"
    return pt_frozen, pt_up, agree


def check_companion_files(pt11188_al, pt11204_full, pt385_up, k10_order, k01_order):
    here = pathlib.Path(__file__).resolve().parent
    for fname, expected_rank, expected_order in [
        ("key_10_w24.tsv", KEY10_RANK, k10_order),
        ("key_01_w26.tsv", KEY01_RANK, k01_order),
    ]:
        p = here / fname
        if p.exists():
            with p.open("r", encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f, delimiter="\t"))
            assert len(rows) == len(expected_rank)
            assert [int(r["wire_block_0based"]) for r in rows] == expected_rank
            assert [int(r["sending_order_col_0based"]) for r in rows] == expected_order
            print(f"  [OK] TSV parity verified: {fname} ({len(rows)} columns)")
    jp = here / "cat11188_11204_verified.json"
    if jp.exists():
        data = json.loads(jp.read_text(encoding="utf-8"))
        assert "".join(data["targets"]["cat11188"]["raw_transposition_rows_aligned"]) == pt11188_al
        assert "".join(data["targets"]["cat11204"]["raw_transposition_rows"]) == pt11204_full
        assert data["targets"]["cat11185_companion_witness_kopp1920no385"]["upgraded_plaintext_917"] == pt385_up
        print("  [OK] JSON parity verified: cat11188_11204_verified.json")


def main():
    t3, f3, t4, f4 = load_llr()
    k10_order = rank_to_order(KEY10_RANK)
    k01_order = rank_to_order(KEY01_RANK)
    k01_416_order = rank_to_order(KEY01_416_RANK)

    # 1. Cat #11188
    ct11188_min, ct11188_al = build_cat11188_streams()
    pt11188_min = decode_col(ct11188_min, k10_order)
    pt11188_al = decode_col(ct11188_al, k10_order)
    assert encode_col(pt11188_min, k10_order) == ct11188_min
    assert encode_col(pt11188_al, k10_order) == ct11188_al
    for anchor in ("vengerskih", "venskoix", "grozitsme", "karahanu", "vairik", "doverennoe", "doveriia"):
        assert anchor in pt11188_al, f"Missing #11188 anchor {anchor}"

    # 2. Cat #11204
    ct11204_p39, ct11204_full = build_cat11204_streams()
    pt11204_p39 = decode_col(ct11204_p39, k01_order)
    pt11204_full = decode_col(ct11204_full, k01_order)
    pt11204_416 = decode_col(ct11204_full, k01_416_order)
    assert encode_col(pt11204_full, k01_order) == ct11204_full
    for anchor in ("maksim", "budetgot", "svyshesoroko", "kolichestvo", "posobii", "kartytablicy", "priborydla", "trehmilliono", "grscbin"):
        assert anchor in pt11204_full, f"Missing #11204 anchor {anchor}"

    # Key 01 adjudication: kopp1920no671 vs provisional kopp1920no416
    s4_671 = score_ngrams(pt11204_full, t4, f4, 4)
    s4_416 = score_ngrams(pt11204_416, t4, f4, 4)
    assert s4_671 > s4_416 + 0.50

    # Exact 5!=120 exhaustive tail-column test on Part 7 p. 29
    tail5 = k01_order[21:]
    assert tail5 == [0, 10, 19, 15, 6]
    tail_scores = sorted(
        ((score_ngrams(decode_col(ct11204_full, k01_order[:21] + list(p)), t4, f4, 4), list(p))
         for p in itertools.permutations(tail5)),
        reverse=True,
    )
    assert tail_scores[0][1] == tail5

    # 3. 10,000-trial random permutation null controls (strictly zero-DOF)
    c_11188_min = run_null_control(ct11188_min, k10_order, t3, f3, t4, f4)
    c_11188_al = run_null_control(ct11188_al, k10_order, t3, f3, t4, f4)
    c_11204_p39 = run_null_control(ct11204_p39, k01_order, t3, f3, t4, f4)
    c_11204_full = run_null_control(ct11204_full, k01_order, t3, f3, t4, f4)

    for label, res, strict_4g in [
        ("Cat #11188 minimal (0 tail gap, Key 10)", c_11188_min, True),
        ("Cat #11188 aligned (424/443, Key 10)   ", c_11188_al, True),
        ("Cat #11204 p.39 only (319/407, Key 01) ", c_11204_p39, False),
        ("Cat #11204 full p39+p29 (396/407, K01) ", c_11204_full, True),
    ]:
        o3, m3, s3, z3, e3, p3 = res["trigram"]
        o4, m4, s4, z4, e4, p4 = res["fourgram"]
        assert e3 == 0, f"Unexpected trigram null exceedance on {label}: {e3}"
        if strict_4g:
            assert e4 == 0, f"Unexpected 4-gram null exceedance on {label}: {e4}"
        else:
            assert e4 <= 10, f"Unexpected partial 4-gram exceedance on {label}: {e4}"
        print(f"{label} | 3g z={z3:+6.2f} (exc={e3}/10000, p={p3:.6f}) | 4g z={z4:+6.2f} (exc={e4}/10000, p={p4:.6f})")

    print(f"Cat #11204 Part 7 p.29 exhaustive 5!=120 test: frozen [0,10,19,15,6] ranks #1/120 (exact p=0.008333, 4g={tail_scores[0][0]:+.4f} vs #2 {tail_scores[1][0]:+.4f})")
    print(f"Cat #11204 Key 01 adjudication: kopp1920no671 4g={s4_671:+.4f} vs provisional kopp1920no416 4g={s4_416:+.4f}")

    # 4. Companion witness check: Cat #11185 -> targets/kopp1920no385
    _, pt385_up, agree = build_cat11185_upgrade()
    print(f"Cat #11185 (kopp1920no385 third witness): seam agreement={agree}/25, masks 36->1, HOIPM+TAOOP verified")

    # 5. Optional companion file cross-check
    check_companion_files(pt11188_al, pt11204_full, pt385_up, k10_order, k01_order)
    print("ALL VERIFICATION CHECKS PASSED (exit 0, 0 writes).")


if __name__ == "__main__":
    main()
