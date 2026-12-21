#!/usr/bin/env python3
"""Build nara_vb_verified.json deterministically from pixel-verified transcriptions and local SHA-256 hashes."""
import hashlib
import json
import random
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECON_IA = HERE.parent / "hunt31b_global_recon" / "_ia"
LOCAL_DIR = HERE / "_local_t1022"

# Pixel-verified transcriptions from NARA RG 242 T1022 master TIFFs
C3149_LINES = [
    ["78260", "38791", "59720", "07714", "53320"],
    ["07713", "01332", "90341", "01336", "28205", "09056", "28173"],
    ["53326", "09541", "02095", "09084", "28406"],
    ["29528", "09541", "02095"],
    ["40345", "79654", "28450", "09552", "76857", "06507", "06838"],
]
C3149_ACTIVE = [g for line in C3149_LINES for g in line]
C3149_STRUCK = ["09541"]

C3152_ACTIVE = ["97223", "71797", "87036", "53537", "87036", "53537"]

# Combined 32/32 unclipped groups across K.Z. 54795 (T1022-0708-00287) and repeat K.Z. 55844 (T1022-0708-00289)
C3153_LINES = [
    ["88763", "23467", "28791", "96869", "51324", "28529", "23663", "43580", "81732"],
    ["71521", "47810", "24436", "82211", "13123", "68769", "32512", "19466", "86583", "51613"],
    ["45180", "80331", "21122", "23678", "83023", "67423", "92532", "31213"],
    ["12944", "99213", "94429", "88277", "41030"],
]
C3153_ACTIVE = [g for line in C3153_LINES for g in line]

SLIDER_TABLE1 = [7, 0, 9, 2, 6, 3, 5, 8, 1, 4]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def chi2_uniform_digits(groups):
    n = len(groups)
    exp = n / 10.0
    out = {}
    for pos in range(5):
        c = Counter(g[pos] for g in groups)
        counts = {d: c[d] for d in "0123456789"}
        chi2 = sum((counts[d] - exp) ** 2 / exp for d in "0123456789")
        out[f"d{pos}"] = {"counts": counts, "chi2_df9": round(chi2, 4)}
    return out


def proximity_mc(groups, n_mc=10000, seed=3149):
    uniq_str = sorted(set(groups))
    uniq = sorted(int(g) for g in uniq_str)
    obs_g10 = sum(1 for a, b in zip(uniq, uniq[1:]) if b - a <= 10)
    obs_g100 = sum(1 for a, b in zip(uniq, uniq[1:]) if b - a <= 100)
    obs_g1000 = sum(1 for a, b in zip(uniq, uniq[1:]) if b - a <= 1000)
    obs_p2 = sum(v - 1 for v in Counter(x // 1000 for x in uniq).values() if v > 1)
    obs_p4 = sum(v - 1 for v in Counter(x // 10 for x in uniq).values() if v > 1)

    rng = random.Random(seed)
    m10 = m100 = m1000 = mp2 = mp4 = 0
    for _ in range(n_mc):
        s = sorted(rng.sample(range(100000), len(uniq)))
        if sum(1 for a, b in zip(s, s[1:]) if b - a <= 10) >= obs_g10:
            m10 += 1
        if sum(1 for a, b in zip(s, s[1:]) if b - a <= 100) >= obs_g100:
            m100 += 1
        if sum(1 for a, b in zip(s, s[1:]) if b - a <= 1000) >= obs_g1000:
            m1000 += 1
        if sum(v - 1 for v in Counter(x // 1000 for x in s).values() if v > 1) >= obs_p2:
            mp2 += 1
        if sum(v - 1 for v in Counter(x // 10 for x in s).values() if v > 1) >= obs_p4:
            mp4 += 1

    close_pairs = [
        {"a": f"{a:05d}", "b": f"{b:05d}", "diff": b - a}
        for a, b in zip(uniq, uniq[1:])
        if b - a <= 1000
    ]
    return {
        "n_active": len(groups),
        "n_unique": len(uniq),
        "n_mc": n_mc,
        "seed": seed,
        "gap_le_10": {"obs": obs_g10, "p_mc": round(m10 / n_mc, 5)},
        "gap_le_100": {"obs": obs_g100, "p_mc": round(m100 / n_mc, 5)},
        "gap_le_1000": {"obs": obs_g1000, "p_mc": round(m1000 / n_mc, 5)},
        "p2_col": {"obs": obs_p2, "p_mc": round(mp2 / n_mc, 5)},
        "p4_col": {"obs": obs_p4, "p_mc": round(mp4 / n_mc, 5)},
        "prefix2_repeats_active": [
            {"prefix": k, "count": v}
            for k, v in Counter(g[:2] for g in groups).most_common()
            if v >= 2
        ],
        "prefix3_repeats_active": [
            {"prefix": k, "count": v}
            for k, v in Counter(g[:3] for g in groups).most_common()
            if v >= 2
        ],
        "prefix4_repeats_active": [
            {"prefix": k, "count": v}
            for k, v in Counter(g[:4] for g in groups).most_common()
            if v >= 2
        ],
        "close_pairs_le_1000": close_pairs,
    }


def d3_perm_test(groups, n_mc=100000, seed=3149):
    """Hold d[0], d[1], d[2], d[4] fixed per unique group; randomly permute d[3] to test non-same-p4 locality."""
    uniq = sorted(set(groups))
    p2_vals = [int(g[:2]) for g in uniq]
    p3_vals = [int(g[2]) for g in uniq]
    p4_vals = [int(g[:4]) for g in uniq]
    d4_vals = [int(g[4]) for g in uniq]

    def count_sub_pairs(d3_seq):
        xs = sorted(
            (p2_vals[i] * 1000 + p3_vals[i] * 100 + d3_seq[i] * 10 + d4_vals[i],
             p2_vals[i] * 100 + p3_vals[i] * 10 + d3_seq[i])
            for i in range(len(uniq))
        )
        c50 = 0
        c100 = 0
        for (a, pa), (b, pb) in zip(xs, xs[1:]):
            if pa != pb:
                diff = b - a
                if diff <= 50:
                    c50 += 1
                if diff <= 100:
                    c100 += 1
        return c50, c100

    obs_orig_d3 = [int(g[3]) for g in uniq]
    obs_50, obs_100 = count_sub_pairs(obs_orig_d3)
    obs_diffs_50 = []
    xs_obs = sorted((int(g), g[:4]) for g in uniq)
    for (a, pa), (b, pb) in zip(xs_obs, xs_obs[1:]):
        if pa != pb and b - a <= 50:
            obs_diffs_50.append({"a": f"{a:05d}", "b": f"{b:05d}", "diff": b - a})

    # Random independent digit permutation of d[3] (10-digit bijection)
    rng = random.Random(seed)
    ge50 = ge100 = 0
    for _ in range(n_mc):
        perm = list(range(10))
        rng.shuffle(perm)
        mapped = [perm[d] for d in obs_orig_d3]
        c50, c100 = count_sub_pairs(mapped)
        if c50 >= obs_50:
            ge50 += 1
        if c100 >= obs_100:
            ge100 += 1

    # Also test random cyclic shift? No, 10! bijection is the exact 3-slider invariance class
    # preserving d[0], d[1], d[2], d[4] — wait: check exact 3-slider vs additive distinction:
    # Under a single slider on d[3] only, d[0..2] and d[4] are fixed; testing random bijection on d[3]
    # checks whether the 4 non-same-p4 pairs (11, 28, 32, 44) are tighter than expected by chance.
    return {
        "n_unique": len(uniq),
        "n_mc": n_mc,
        "seed": seed,
        "null_model": "uniform random 10-digit bijection applied to d[3], holding d[0], d[1], d[2], d[4] fixed",
        "non_same_p4_le_50": {"obs": obs_50, "pairs": obs_diffs_50, "hits": ge50, "p_mc": round(ge50 / n_mc, 5)},
        "non_same_p4_le_100": {"obs": obs_100, "hits": ge100, "p_mc": round(ge100 / n_mc, 5)},
    }


def apply_inv_slider(g, k0, k1, k2):
    def inv_one(d, k):
        return str((SLIDER_TABLE1.index(int(d)) - k) % 10)
    return g[0] + inv_one(g[1], k0) + inv_one(g[2], k1) + inv_one(g[3], k2) + g[4]


def check_gate1():
    dirs = json.loads((RECON_IA / "live_targets_dirs.json").read_text(encoding="utf-8"))
    dir_names = [d["name"] for d in dirs] if isinstance(dirs, list) else []
    solved_txt = (RECON_IA / "SOLVED_CATALOGUE.md").read_text(encoding="utf-8", errors="replace")
    checks = {}
    for pat in ["3149", "3152", "3153", "eisenkreuz", "00444", "00916", "00287", "54795", "55844"]:
        checks[pat] = {
            "live_targets_dirs_hits": [n for n in dir_names if pat in n.lower()],
            "solved_catalogue_hits": len(re.findall(re.escape(pat), solved_txt, re.I)),
        }
    related_vb = [
        line.strip()[:140]
        for line in solved_txt.splitlines()
        if "t1022" in line.lower()
    ]
    return {
        "status": "OPEN_NO_SOLUTIONS",
        "checked_patterns": checks,
        "unrelated_solved_t1022_entries": related_vb,
    }


def build_manifest():
    manifest = []
    recon_files = [
        "T1022-1109-00444.tif",
        "T1022-1109-00444_preview.png",
        "T1022-1109-00444_cipher_crop.png",
        "T1022-1109-00445.tif",
        "T1022-1109-00445_preview.png",
        "T1022-1109-00916.tif",
        "T1022-1109-00916_preview.png",
        "T1022-0708-00284.tif",
        "T1022-0708-00284_preview.png",
        "T1022-0708-00287.tif",
        "T1022-0708-00287_preview.png",
        "T1022-0708-00289.tif",
        "T1022-0708-00289_preview.png",
        "ww1_code_vb.html",
    ]
    for fn in recon_files:
        p = RECON_IA / fn
        manifest.append({
            "file": fn,
            "local_group": "hunt31b_global_recon/_ia",
            "bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        })
    local_files = [
        "lasry_histocrypt2018.pdf",
        "T1022-1109-00442_prev.png",
        "T1022-1109-00443_prev.png",
        "T1022-1109-00446_prev.png",
        "T1022-1109-00447_prev.png",
        "T1022-1109-00915_prev.png",
        "T1022-1109-00917_prev.png",
        "T1022-0708-00285_prev.png",
        "T1022-0708-00286_prev.png",
        "T1022-0708-00288_prev.png",
    ]
    for fn in local_files:
        p = LOCAL_DIR / fn
        manifest.append({
            "file": fn,
            "local_group": "hunt31b_nara_vb/_local_t1022",
            "bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        })
    return manifest


def main():
    c3149_uniq = sorted(set(C3149_ACTIVE))
    out_of_raw_active = [g for g in C3149_ACTIVE if int(g) < 10000 or int(g) > 72000]
    below_10k_active = [g for g in C3149_ACTIVE if int(g) < 10000]
    above_72k_active = [g for g in C3149_ACTIVE if int(g) > 72000]
    below_10k_uniq = [g for g in c3149_uniq if int(g) < 10000]
    above_72k_uniq = [g for g in c3149_uniq if int(g) > 72000]

    payload = {
        "sortie": "31B",
        "track": "hunt31b_nara_vb",
        "verdict": "TRAFFIC_CARD_ONLY",
        "blocker": (
            "No online public-domain copy of the 1908 German Imperial Navy Verkehrsbuch "
            "(TNA ADM 137/4374) or its supplement (ADM 137/4314) is available locally or in "
            "HTTP 200 public archives; Archive.org and dbourdeau/cyphersolver contain 0 VB "
            "codebook tables."
        ),
        "gate1": check_gate1(),
        "targets": {
            "3149": {
                "title": "Chef des Admiralstabes der Marine (Berlin) -> GHQ / Hochseestreitkraefte / Ostseestreitkraefte, Eisenkreuz",
                "date": "1915-09-13",
                "archival_ref": "NARA RG 242, T1022, roll 1109, frame 0444 (NAID 336860325)",
                "margin_note": "14.3.16 - ohne Rufnummer - an C. / Boy-Ed 15/3; signed I. A. [v.] Buelow",
                "classification": "Ganz geheim",
                "count_correction": "Exact active count = 27 (5+7+5+3+7), unique = 25, plus 1 struck group (09541); prior intake count was 26.",
                "pixel_ambiguity_resolved": "01332 and 01336 confirmed as digit '3' (flat top matching 53320/53326/38791/90341/40345/06838), not '5'.",
                "lines": C3149_LINES,
                "active_groups": C3149_ACTIVE,
                "struck_groups": C3149_STRUCK,
                "n_active": len(C3149_ACTIVE),
                "n_unique": len(c3149_uniq),
            },
            "3152": {
                "title": "Buelow (Grosses Hauptquartier) -> Admiralstab der Marine (Berlin)",
                "date": "1916-06-28",
                "archival_ref": "NARA RG 242, T1022, roll 1109, frame 0916",
                "indicator": "Wex (Wechselschluessel marker ordered by T1022-1109-00442 on 22 Sep 1915)",
                "active_groups": C3152_ACTIVE,
                "n_active": len(C3152_ACTIVE),
                "n_unique": len(set(C3152_ACTIVE)),
            },
            "3153": {
                "title": "Aus dem Felde (K.Z. 54795, 12 Aug 1918 + repeat K.Z. 55844, 16 Aug 1918) -> Admiral Berlin / Constantinople",
                "date": "1918-08-12",
                "archival_ref": "NARA RG 242, T1022, roll 0708, frames 0287 & 0289",
                "witness_merge_note": "Combined 32/32 unclipped groups across both witnesses (0287 clips 23663, 24436, 31213, 12944; 0289 clips 67423).",
                "lines": C3153_LINES,
                "active_groups": C3153_ACTIVE,
                "n_active": len(C3153_ACTIVE),
                "n_unique": len(set(C3153_ACTIVE)),
            },
        },
        "adjacent_frame_audit": {
            "T1022-1109-00442": {
                "date": "1915-09-22",
                "ref": "C 3668/15 (penciled 26.9.), Ganz geheim, signed In Vertretung",
                "finding": (
                    "Official Wechselschluessel circular citing C 3081 Ch. vom 25.XI.1914 and "
                    "C.2007 Ch. vom 12.VI.1915. Orders that the Wechselschluessel be used ONLY "
                    "for partially enciphered ('teilweise chiffrierte') telegrams and only with "
                    "the 20 listed commands, and introduces Kennwort 'Wex' at the start of the "
                    "text (9 days AFTER #3149, and visibly present on #3152 frame 0916)."
                ),
            },
            "T1022-1109-00443": {
                "date": "1915-08-14 / 1915-09-16",
                "ref": "Ganz geheim! Abschrift! (pencil 18/19), gez. Grancy, Mirbach (Athens)",
                "finding": (
                    "SEPARATE CLEAR SHEET — NOT the decrypt of 00444. Contains Telegram No. 6 "
                    "(14 Aug 1915, arr. 15 Aug) and No. 58 (16 Sep 1915, arr. 17 Sep, referencing "
                    "'Telegramm 6 vom 8. August') regarding Queen Sophia of Greece supplying "
                    "naval-attache intelligence ('aus sicherer Quelle'). The date 'Berlin, den "
                    "13. September 1915' and Eisenkreuz cipher lines visible through the paper "
                    "are bleed-through from frame 00444 directly behind it."
                ),
            },
            "T1022-1109-00445_to_00447": {
                "date": "1915-07-01",
                "ref": "Eingeg. 26/7 15, M. V. Bl. 1914 Seite 205",
                "finding": "Enclosed Schiffsneubauten list (shipyard, launch, completion data); NOT a cipher key.",
            },
            "T1022-1109-00915_and_00917": {
                "date": "1916-06-28",
                "ref": "Administrative transmittal notes",
                "finding": "No decrypt of #3152.",
            },
            "T1022-0708-00285_00286_00288": {
                "date": "1918-08",
                "ref": "Clear inquiry/garble/page-2 continuation sheets",
                "finding": "No decrypt of #3153 VB codegroups.",
            },
        },
        "superencipherment_proof": {
            "raw_vb_range_cited": "10,000-72,000 (TNA ADM 137/4374, per ww1_code_vb.html)",
            "c3149_below_10000_active": len(below_10k_active),
            "c3149_below_10000_active_pct": round(100.0 * len(below_10k_active) / len(C3149_ACTIVE), 1),
            "c3149_above_72000_active": len(above_72k_active),
            "c3149_below_10000_unique": len(below_10k_uniq),
            "c3149_above_72000_unique": len(above_72k_uniq),
            "c3149_above_72000_groups": above_72k_active,
            "c3149_out_of_raw_range_active": len(out_of_raw_active),
            "conclusion": (
                "#3149 MUST be superenciphered (not raw 1908 VB): 13/27 (48.1%) active groups "
                "(11/25 unique) fall below 10,000 (01332..09552) and 4/27 (4/25 unique) exceed "
                "72,000 (76857, 78260, 79654, 90341) — 17/27 (63.0%) outside 10,000-72,000."
            ),
        },
        "digit_chi2": {
            "c3149_active": chi2_uniform_digits(C3149_ACTIVE),
            "c3149_unique": chi2_uniform_digits(c3149_uniq),
            "c3153_unique": chi2_uniform_digits(sorted(set(C3153_ACTIVE))),
        },
        "proximity_mc": {
            "c3149": proximity_mc(C3149_ACTIVE, n_mc=10000, seed=3149),
            "c3153": proximity_mc(C3153_ACTIVE, n_mc=10000, seed=3149),
        },
        "d3_permutation_test_c3149": d3_perm_test(C3149_ACTIVE, n_mc=100000, seed=3149),
        "sample_table1_slider_inverses_first10": {
            "slider_table1": SLIDER_TABLE1,
            "note": "Reference Lasry (HistoCrypt 2018) Table 1 inverse outputs; unscorable without ADM 137/4374 codebook.",
            "raw": C3149_ACTIVE[:10],
            "key_469": [apply_inv_slider(g, 4, 6, 9) for g in C3149_ACTIVE[:10]],
            "key_718": [apply_inv_slider(g, 7, 1, 8) for g in C3149_ACTIVE[:10]],
            "key_000": [apply_inv_slider(g, 0, 0, 0) for g in C3149_ACTIVE[:10]],
        },
        "local_sha256_manifest": build_manifest(),
        "mirror_policy": {
            "include": [
                "HUNT31B_REPORT.md",
                "nara_vb_verified.json",
                "analyze_nara_vb.py",
                "build_hunt31b_deliverables.py",
                "verify_hunt31b.py",
            ],
            "exclude": ["_local_t1022/", "../hunt31b_global_recon/_ia/", "*.tif", "*.png", "*.pdf"],
        },
    }

    out_path = HERE / "nara_vb_verified.json"
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(f"Wrote {out_path.name} ({out_path.stat().st_size} bytes)")
    print(f"#3149 active={len(C3149_ACTIVE)} unique={len(c3149_uniq)} below10k={len(below_10k_active)} ({len(below_10k_uniq)} uniq) above72k={above_72k_active}")
    print(f"#3149 chi2 unique: " + ", ".join(f"{k}={v['chi2_df9']}" for k, v in payload["digit_chi2"]["c3149_unique"].items()))
    print(f"#3149 proximity: g10={payload['proximity_mc']['c3149']['gap_le_10']} g100={payload['proximity_mc']['c3149']['gap_le_100']} g1000={payload['proximity_mc']['c3149']['gap_le_1000']} p2={payload['proximity_mc']['c3149']['p2_col']} p4={payload['proximity_mc']['c3149']['p4_col']}")
    print(f"#3149 d3_perm (100k MC): {payload['d3_permutation_test_c3149']}")
    print(f"#3153 proximity: g10={payload['proximity_mc']['c3153']['gap_le_10']} g100={payload['proximity_mc']['c3153']['gap_le_100']} g1000={payload['proximity_mc']['c3153']['gap_le_1000']} p2={payload['proximity_mc']['c3153']['p2_col']} p4={payload['proximity_mc']['c3153']['p4_col']}")
    print(f"Manifest entries: {len(payload['local_sha256_manifest'])}")


if __name__ == "__main__":
    main()
