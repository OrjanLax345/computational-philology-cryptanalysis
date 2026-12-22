#!/usr/bin/env python3
"""Reproducible analysis of Cat #11831 (UNM FAPECFT 7084, p.21, TOKAXI)
and its 4 paired sibling CLAVE RELACIONES telegrams (p.34/35, p.36/42, p.37/38, p.43/44).

MIT License. Standalone: requires only Python 3 standard library.
"""
import argparse
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROW0 = "AUECFGJPWYRXM"
ROW1 = "ZTKBDHNSVQOIL"
CRT_ALPHA = "".join((ROW0 if k % 2 == 0 else ROW1)[k % 13] for k in range(26))
C2I = {ch: i for i, ch in enumerate(CRT_ALPHA)}
POS2X13 = {ROW0[c]: (0, c) for c in range(13)}
POS2X13.update({ROW1[c]: (1, c) for c in range(13)})

P21_GROUPS = [
    "MTPWT", "PHAMT", "MLSJK", "YEFLG", "KCHRW", "VFHZW", "PSSJT", "LGEKD",
    "DFUAA", "PGFWE", "GLSRF", "GFTHO", "TFIHJ", "XENHJ", "VENQX", "RLWML",
    "PZAIL", "YJAZY", "WFRYR", "NEQRW", "YEJWS", "DEJKX", "HCDWL", "YQHJR",
    "PXXXX",
]
P21_CT = "".join(P21_GROUPS)[:-4]

SIBLINGS = [
    {
        "id": "p34_p35",
        "indicator": "LIROKE",
        "date": "1927-01-31",
        "direction": "Elias->Calles",
        "mode_ks": [21, 24, 14, 22, 12],
        "pairs": [(
            "YMUOUULIMOLWUZQVDKSUHEXRU"
            "VMGANVOCWMUXSYXVWKXNDAVOMHXVYP"
            "LWUKEJHFNUPUEYZHVCKIVDIMDO",
            "TUATENTOCIFRADOANTIERFRUEAUFFSALEMANANAMARTESYESTARASANFRANCISCOELCUATROENLANOCHE",
        )],
        "note": "Exact 81/81 alignment: 6th letter O in final group VDIMDO validly encrypts p.35 pos=80 E (CRT[2]+21=23=O).",
    },
    {
        "id": "p36_p42",
        "indicator": "RALITO",
        "date": "1927-02-01",
        "direction": "Elias->Calles",
        "mode_ks": [25, 2, 23, 22, 16],
        "pairs": [(
            "JFCHABMIRCZJTQKTPOJCJECAALVZSOKLFYNLNPMTGGPRQXEQYQLVOCFTQCHRZNPBCXZSBTGLEYOAEEHMTVYYDLMURU"[:89],
            "SENORFRUEAUFFLLEGARASANFRANCISCOSABADOCINCOENLAMANANAPUESNOPUDOSALIRSINOHASTAHOYENLATARDE",
        )],
        "note": "89 natural plaintext chars aligned; 90th CT letter U (CRT[14]) at col=4 (mode_k=16) decrypts to X (14-16 mod 26 = 24), a standard trailing X pad filling the 18th 5-letter group.",
    },
    {
        "id": "p37_p38",
        "indicator": "RELOXI",
        "date": "1927-02-01",
        "direction": "Calles->Elias",
        "mode_ks": [14, 2, 16, 4, 23],
        "pairs": [
            ("UHZYOHLPUICHFWTVEKVSUSZADUMCIOSJAFCFZOPP", "ABOGADOFRUEAUFFSALDRAHOYPARASANFRANCISCO"),
            ("VCSKSCGJKPSFQIOSJAFCFZOPP", "SUDIRECCIONENSANFRANCISCO"),
            ("FLQJY", "CONEL"),
        ],
        "note": "Three encrypted spans embedded in plain Spanish; c1..c4 shifts are literally dc=[1,2,3,4].",
    },
    {
        "id": "p43_p44",
        "indicator": "ARLETO",
        "date": "1927-02-02",
        "direction": "Elias->Calles",
        "mode_ks": [1, 3, 15, 23, 17],
        "pairs": [(
            "HUVIIBYMSWIDDOHGLPWIWHNOTTODEUEHUFGGZKCSMOIZUZDWPSTZKFNNHWITTEMATBVMCSXYNLSEAHWRVDUKNPHLOC",
            "DIJESENORFRUEAUFFHOSPEDARASEHOTELSTFRANCISYCOMUNICARASEGENERALOBREGONCONDUCTOCONSULGENERAL",
        )],
        "note": "Exact 90/90 alignment; 12 exceptions are F<->D, P<->S (delta_dr=1), 6 are c4 E<->U, O<->I (delta_dc=+-1), 1 is pos=16 F->L.",
    },
]

ES_FREQ = {
    "E": 13.7, "A": 12.5, "O": 8.7, "S": 8.0, "R": 6.9, "N": 6.7, "I": 6.2, "D": 5.9,
    "L": 5.0, "C": 4.7, "T": 4.6, "U": 3.9, "M": 3.2, "P": 2.5, "B": 1.4, "G": 1.0,
    "V": 0.9, "Y": 0.9, "Q": 0.9, "H": 0.7, "F": 0.7, "Z": 0.5, "J": 0.4, "X": 0.2,
    "K": 0.02, "W": 0.02,
}


def ic(s: str) -> float:
    n = len(s)
    if n < 2:
        return 0.0
    return sum(v * (v - 1) for v in Counter(s).values()) / (n * (n - 1))


def avg_ic_period(s: str, p: int) -> float:
    return sum(ic(s[c::p]) for c in range(p)) / p


def chi_es(s: str) -> float:
    n = len(s)
    cnt = Counter(s)
    return sum((cnt.get(ch, 0) - n * ES_FREQ[ch] / 100.0) ** 2 / (n * ES_FREQ[ch] / 100.0) for ch in ES_FREQ)


def min_chi_crt(col: str) -> tuple[float, int, str]:
    best = (1e18, 0, "")
    for k in range(26):
        dec = "".join(CRT_ALPHA[(C2I[ch] - k) % 26] for ch in col)
        sc = chi_es(dec)
        if sc < best[0]:
            best = (sc, k, dec)
    return best


def classify_anomaly(msg_id: str, col: int, pos: int, pt: str, ct: str, d_dr: int, d_dc: int) -> str:
    if msg_id == "p43_p44" and d_dr == 1 and d_dc == 0 and pt in "FDPS":
        return "row_swap_FDPS"
    if msg_id == "p43_p44" and col == 4 and pt in "EUOI" and d_dr == 0 and d_dc in (1, 12):
        return "col4_swap_EUOI"
    if msg_id == "p36_p42" and col == 4 and pt in "EOL" and d_dr == 0 and d_dc in (1, 12):
        return "col4_shift_EOL"
    return "isolated_slip_or_unexplained"


def compute_all() -> dict:
    total_pairs = 0
    exact_matches = 0
    anomalies = []
    sibling_summaries = []

    for sib in SIBLINGS:
        s_tot = 0
        s_ok = 0
        for ct, pt in sib["pairs"]:
            assert len(ct) == len(pt), f"Length mismatch in {sib['id']}"
            for i, (cch, pch) in enumerate(zip(ct, pt)):
                s_tot += 1
                col = i % 5
                mk = sib["mode_ks"][col]
                got_k = (C2I[cch] - C2I[pch]) % 26
                if got_k == mk:
                    s_ok += 1
                else:
                    delta = (got_k - mk) % 26
                    d_dr = delta % 2
                    d_dc = delta % 13
                    anomalies.append({
                        "msg_id": sib["id"],
                        "indicator": sib["indicator"],
                        "col": col + 1,
                        "pos": i,
                        "mode_k": mk,
                        "pt": pch,
                        "ct": cch,
                        "expected_ct": CRT_ALPHA[(C2I[pch] + mk) % 26],
                        "got_k": got_k,
                        "delta_mod26": delta,
                        "delta_dr": d_dr,
                        "delta_dc": d_dc,
                        "classification": classify_anomaly(sib["id"], col + 1, i, pch, cch, d_dr, d_dc),
                    })
        total_pairs += s_tot
        exact_matches += s_ok
        sibling_summaries.append({
            "id": sib["id"],
            "indicator": sib["indicator"],
            "date": sib["date"],
            "direction": sib["direction"],
            "mode_ks": sib["mode_ks"],
            "mode_key_letters": "".join(CRT_ALPHA[k] for k in sib["mode_ks"]),
            "mode_dr_dc": [[k % 2, k % 13] for k in sib["mode_ks"]],
            "exact_matches": s_ok,
            "total_pairs": s_tot,
            "match_rate": round(s_ok / s_tot, 4),
            "exceptions": s_tot - s_ok,
            "p5_ic": round(avg_ic_period("".join(ct for ct, _ in sib["pairs"]), 5), 4),
            "note": sib["note"],
        })

    # Target p21 statistical tests (deterministic seed 42)
    p21_ic_p1 = round(ic(P21_CT), 4)
    p21_ic_p5_cols = [round(ic(P21_CT[c::5]), 4) for c in range(5)]
    p21_ic_p5 = round(sum(p21_ic_p5_cols) / 5, 4)
    p21_ic_p10 = round(avg_ic_period(P21_CT, 10), 4)
    p21_ic_p15 = round(avg_ic_period(P21_CT, 15), 4)

    # Exact Monte Carlo null for p=5 IC on 121-char random uniform strings
    rng = random.Random(42)
    trials = 2000
    raw_p5 = avg_ic_period(P21_CT, 5)
    ge_count = 0
    rnd_max = 0.0
    for _ in range(trials):
        s = "".join(chr(65 + rng.randrange(26)) for _ in range(len(P21_CT)))
        val = avg_ic_period(s, 5)
        if val > rnd_max:
            rnd_max = val
        if val >= raw_p5:
            ge_count += 1

    # Kasiski bigram repeats
    seen = {}
    reps_total = 0
    reps_mod5 = 0
    mod5_list = []
    for i in range(len(P21_CT) - 1):
        bg = P21_CT[i:i + 2]
        if bg in seen:
            for prev in seen[bg]:
                reps_total += 1
                if (i - prev) % 5 == 0:
                    reps_mod5 += 1
                    mod5_list.append([bg, prev, i, i - prev])
        seen.setdefault(bg, []).append(i)

    # p21 c2 best CRT chi2 + Monte Carlo null
    c2_chi, c2_k, c2_dec = min_chi_crt(P21_CT[1::5])
    c2_vowels = sum(1 for ch in c2_dec if ch in "AEIOU")
    c2_ge = 0
    for _ in range(trials):
        s = "".join(chr(65 + rng.randrange(26)) for _ in range(len(P21_CT[1::5])))
        if min_chi_crt(s)[0] <= c2_chi:
            c2_ge += 1

    class_counts = dict(sorted(Counter(a["classification"] for a in anomalies).items()))

    return {
        "schema_version": 1,
        "catalog_id": 11831,
        "verdict": "TRAFFIC_CARD_ONLY",
        "upstream_action": "archive_mirror_only",
        "source_archive": {
            "repository": "UNM Digital Repository, FAPECFT, Archivo Fernando Torreblanca",
            "item_id": "7084",
            "filename": "unm_fapecft_7084.pdf",
            "pages": 66,
            "bytes": 13385763,
            "sha256": "6a8c511165e97d61962549dcb48e6fd3bda5d8a445333c6157d48c2becdbc754",
            "target_page": 21,
            "target_folio": "11732 (overwritten 1732), pencil 32, (MINUTA)",
            "target_date": "1927-01-29",
            "target_ref": "SPA-1027",
            "cipher_label": "CLAVE RELACIONES",
            "indicator": "TOKAXI",
        },
        "target_p21_stats": {
            "groups_count": len(P21_GROUPS),
            "ct_length_no_pad": len(P21_CT),
            "trailing_pad": "XXXX",
            "decoded_words": 0,
            "ic_p1": p21_ic_p1,
            "ic_p5": p21_ic_p5,
            "ic_p5_by_col": p21_ic_p5_cols,
            "ic_p10": p21_ic_p10,
            "ic_p15": p21_ic_p15,
            "mc_trials": trials,
            "mc_seed": 42,
            "mc_p5_ic_ge_count": ge_count,
            "mc_p5_ic_pvalue": round(ge_count / trials, 5),
            "mc_p5_ic_max_random": round(rnd_max, 4),
            "kasiski_bigram_repeats": reps_total,
            "kasiski_bigram_mod5": reps_mod5,
            "kasiski_bigram_expected_mod5": round(reps_total / 5.0, 1),
            "kasiski_mod5_list": mod5_list,
            "col2_best_crt_k": c2_k,
            "col2_best_crt_chi2": round(c2_chi, 1),
            "col2_best_crt_vowels": c2_vowels,
            "col2_best_crt_len": len(c2_dec),
            "col2_best_crt_dec": c2_dec,
            "col2_mc_chi2_le_count": c2_ge,
            "col2_mc_chi2_pvalue": round(c2_ge / trials, 5),
        },
        "clave_relaciones_system": {
            "structure": "Z/2 x Z/13 isomorphic to Z/26 via CRT (gcd(2,13)=1)",
            "row0": ROW0,
            "row1": ROW1,
            "crt_alpha": CRT_ALPHA,
            "sibling_total_pairs": total_pairs,
            "sibling_exact_matches": exact_matches,
            "sibling_match_rate": round(exact_matches / total_pairs, 4),
            "sibling_exceptions": len(anomalies),
            "anomaly_class_counts": class_counts,
            "siblings": sibling_summaries,
        },
        "negative_tests_on_p21": [
            {"family": "CRT Z/26 sub (exhaustive top-10^5 bigram->quadgram beam)", "best_es_quadgram": -6.856, "note": "Rejected; Spanish clear p34=-4.649, p36=-4.389, raw p43=-5.636."},
            {"family": "CRT Z/26 beau (exhaustive top-10^5 beam)", "best_es_quadgram": -7.085, "note": "Rejected."},
            {"family": "CRT + p43 swap variants (FDPS, EUOI, BOTH, col4-mix)", "best_es_quadgram": -6.905, "note": "Rejected (-6.905 to -7.213)."},
            {"family": "CRT affine multipliers a in {1,3,5,7,9,11,15,17,19,21,23,25}", "best_es_quadgram": -6.932, "note": "Rejected; A-Z affine best -6.951."},
            {"family": "CRT mixed sub/beau per column (all 32 masks)", "best_es_quadgram": -6.777, "note": "Rejected."},
            {"family": "CRT all 13 relative ROW1 rotations", "best_es_quadgram": -6.919, "note": "Rejected."},
            {"family": "CRT all 120 width-5 column permutations", "best_es_quadgram": -6.694, "note": "Rejected."},
            {"family": "CRT boustrophedon, reverse, row-swap, alt_13, progressive", "best_es_quadgram": -6.921, "note": "Rejected (-6.921 to -7.325)."},
            {"family": "CRT Quagmire I/II (A-Z <-> CRT, sub & beau)", "best_es_quadgram": -7.047, "note": "Rejected."},
            {"family": "CRT period-10 beam (10 free shifts)", "best_es_quadgram": -6.576, "note": "Overfitted noise; p=10 IC (0.0597) < p=5 IC (0.0655)."},
            {"family": "Standard A-Z Vig/Beau (exhaustive top-10^5 beam)", "best_es_quadgram": -7.149, "note": "Rejected."},
            {"family": "1-letter drop/insert IC scan (pos 5..115, shifts 1..4)", "best_es_quadgram": None, "note": "Max p=5 IC=0.0682 vs unshifted 0.0655; no phase-shift jump."},
            {"family": "English plaintext (CRT & A-Z unigram chi2/LL)", "best_es_quadgram": None, "note": "Rejected; only c2 matches (k=2), c1/c3/c4/c5 fail."},
            {"family": "Crib-drag (72 diplomatic Spanish words, CRT/mod13/A-Z)", "best_es_quadgram": None, "note": "0 hits."},
            {"family": "Indicator/keyword tests (TOKAXI, RELACIONES, CALLES, ELIAS, etc.)", "best_es_quadgram": None, "note": "0 hits."},
        ],
        "prior_art": {
            "upstream_issues_prs_decode": "0 matches reported in vetting notes; TOKAXI previously tested plain Vig/Beau/Var with no hit.",
            "new_contribution": "First structural recovery of CLAVE RELACIONES Z/2 x Z/13 (Z/26 CRT) ring and 4-telegram paired witness corpus (330 pairs, 302 exact matches, 28 classified exceptions) inside UNM FAPECFT 7084.",
        },
        "blocker": "Target p.21 (TOKAXI) remains unsolved despite confirmed p=5 IC (0.0655, p<0.0005) and col2 CRT k=2 signal (chi2=24.7, p=0.002). Exact per-message alphabet/table perturbation rule (cf. p.36 c4 E/O/L and p.43 F<->D, P<->S, c4 E<->U, O<->I) is not yet recoverable from 121 characters alone without a clear copy or 1927 Relaciones cipher manual.",
        "anomalies": anomalies,
    }


def write_tsvs(data: dict, out_dir: Path) -> None:
    lines = ["crt_index\trow\tcol\tletter\trow0_partner\trow1_partner"]
    for k in range(26):
        r, c = k % 2, k % 13
        ch = (ROW0 if r == 0 else ROW1)[c]
        lines.append(f"{k}\t{r}\t{c}\t{ch}\t{ROW0[c]}\t{ROW1[c]}")
    (out_dir / "clave_relaciones_table.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    alines = ["anomaly_id\tmsg_id\tindicator\tcol\tpos\tmode_k\tpt\tct\texpected_ct\tgot_k\tdelta_mod26\tdelta_dr\tdelta_dc\tclassification"]
    for a in data["anomalies"]:
        aid = f"{a['msg_id']}:{a['pos']}"
        alines.append(
            f"{aid}\t{a['msg_id']}\t{a['indicator']}\t{a['col']}\t{a['pos']}\t{a['mode_k']}\t"
            f"{a['pt']}\t{a['ct']}\t{a['expected_ct']}\t{a['got_k']}\t{a['delta_mod26']}\t"
            f"{a['delta_dr']}\t{a['delta_dc']}\t{a['classification']}"
        )
    (out_dir / "clave_relaciones_anomalies.tsv").write_text("\n".join(alines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write verified_11831.json and TSVs")
    args = ap.parse_args()
    out_dir = Path(__file__).resolve().parent
    data = compute_all()

    if args.write:
        write_tsvs(data, out_dir)
        json_obj = {k: v for k, v in data.items() if k != "anomalies"}
        (out_dir / "verified_11831.json").write_text(json.dumps(json_obj, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote verified_11831.json and TSVs: {data['clave_relaciones_system']['sibling_exact_matches']}/{data['clave_relaciones_system']['sibling_total_pairs']} exact CRT matches.")
        return 0

    vj_path = out_dir / "verified_11831.json"
    if not vj_path.exists():
        print("FAIL: verified_11831.json missing", file=sys.stderr)
        return 1
    expected = json.loads(vj_path.read_text(encoding="utf-8"))
    actual = {k: v for k, v in data.items() if k != "anomalies"}
    if actual != expected:
        print("FAIL: recomputed data differs from verified_11831.json", file=sys.stderr)
        return 1

    # Also verify TSV row counts and content parity
    t_lines = (out_dir / "clave_relaciones_table.tsv").read_text(encoding="utf-8").strip().splitlines()
    a_lines = (out_dir / "clave_relaciones_anomalies.tsv").read_text(encoding="utf-8").strip().splitlines()
    if len(t_lines) != 27:
        print(f"FAIL: table TSV expected 27 lines, got {len(t_lines)}", file=sys.stderr)
        return 1
    if len(a_lines) != len(data["anomalies"]) + 1:
        print(f"FAIL: anomalies TSV expected {len(data['anomalies'])+1} lines, got {len(a_lines)}", file=sys.stderr)
        return 1

    cr = data["clave_relaciones_system"]
    tp = data["target_p21_stats"]
    print(f"REPLAY OK: CRT={CRT_ALPHA}")
    print(f"  Siblings: {cr['sibling_exact_matches']}/{cr['sibling_total_pairs']} ({cr['sibling_match_rate']*100:.1f}%) exact, {cr['sibling_exceptions']} classified exceptions {cr['anomaly_class_counts']}")
    print(f"  Target p.21: len={tp['ct_length_no_pad']}, p=5 IC={tp['ic_p5']} (MC p={tp['mc_p5_ic_pvalue']:.5f}), Kasiski mod5={tp['kasiski_bigram_mod5']}/{tp['kasiski_bigram_repeats']}, col2 k={tp['col2_best_crt_k']} chi2={tp['col2_best_crt_chi2']} (MC p={tp['col2_mc_chi2_pvalue']:.5f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
