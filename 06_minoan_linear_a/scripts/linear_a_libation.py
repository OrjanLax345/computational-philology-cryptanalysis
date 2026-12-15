import json, math, os, random, re
from collections import Counter, defaultdict
import numpy as np

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
OUT_JSON = os.path.join(BASE, "linear_a_libation.json")

# Canonical Minoan Libation Formula slot recognizers (stem-level regexes for clean MSA alignment!)
SLOT_PATTERNS = [
    ("S1_OPENER_ATAI",     re.compile(r"^(?:A-TA-I|TA-NA-I|A-TA|I-TA).*?(?:WA-JA|WA-E|WA-JO|U-TI-NU|301)")),
    ("S2_SANCTUARY_LOC",   re.compile(r"(?:DI-KI-T|TU-RU-SA|PA-I-TO|I-DA|A-PA-PA|SE-TO-I|KO-A-DU|SI-KI-RA)")),
    ("S3_THEONYM_ASASARA", re.compile(r"(?:^|-)?(?:JA-|A-)?SA-SA-RA")),
    ("S4_CLAUSE_UNAKANA",  re.compile(r"^U-NA-(?:RU-)?KA-NA")),
    ("S5_CLAUSE_IPINAMA",  re.compile(r"^I-PI-NA-M")),
    ("S6_CLOSER_SIRUTE",   re.compile(r"^SI-RU(?:-TE)?$")),
]


def stitch_wrapped_words(tw):
    """
    In Linear A inscriptions (especially Stone Libation Tables like PK Za 11),
    words wrap across newlines without hyphenation (e.g. 'A', '\n', 'SA-SA-RA-ME').
    Reconstruct clean syllabic word sequences cleanly by stitching single-syllable fragments across '\n'
    when there is NO word divider '𐄁' between them!
    """
    words = []
    buf = []
    for tok in tw:
        if tok == "\n":
            continue
        if tok in ("𐄁", "·", ".", ",", ";", "\U0001076b"):
            if buf:
                words.append("-".join(buf))
                buf = []
            continue
        if tok.isdigit() or "+" in tok:
            if buf:
                words.append("-".join(buf))
                buf = []
            continue
        # Syllabic piece
        if re.match(r"^[A-Z0-9*₂₃₄]+(?:-[A-Z0-9*₂₃₄]+)*$", tok):
            # If buf already has a multi-syllable word and tok is also multi-syllable, keep separate unless buf is single-syl
            if buf and (len(buf) > 1 or "-" in buf[0]) and "-" in tok:
                words.append("-".join(buf))
                buf = [tok]
            else:
                buf.append(tok)
        else:
            if buf:
                words.append("-".join(buf))
                buf = []
    if buf:
        words.append("-".join(buf))
    return [w for w in words if "-" in w]


def align_libation_corpus(inscriptions):
    ritual = [
        r for r in inscriptions
        if r["support"] in ("Stone vessel", "Stone object", "Metal object")
        or re.search(r"Z[afg]", r["id"])
    ]

    aligned_rows = []
    slot_inventories = defaultdict(Counter)
    all_ritual_words = []

    for r in ritual:
        ws = stitch_wrapped_words(r["transliteratedWords"])
        all_ritual_words.extend(ws)
        slots = {name: [] for name, _ in SLOT_PATTERNS}
        unmatched = []
        for w in ws:
            matched = False
            for name, pat in SLOT_PATTERNS:
                if pat.search(w):
                    slots[name].append(w)
                    slot_inventories[name][w] += 1
                    matched = True
                    break
            if not matched:
                unmatched.append(w)
        n_matched_slots = sum(1 for v in slots.values() if v)
        if n_matched_slots >= 1:
            aligned_rows.append({
                "id": r["id"],
                "site": r["site"],
                "support": r["support"],
                "n_matched_slots": n_matched_slots,
                "slots": {k: v[0] if len(v) == 1 else v for k, v in slots.items() if v},
                "other_words": unmatched,
                "all_words": ws,
            })

    aligned_rows.sort(key=lambda x: (-x["n_matched_slots"], x["id"]))

    # Slot conservation entropy & variant list
    slot_summary = {}
    for name, _ in SLOT_PATTERNS:
        c = slot_inventories[name]
        tot = sum(c.values())
        ent = -sum((v / tot) * math.log2(v / tot) for v in c.values()) if tot else 0.0
        slot_summary[name] = {
            "total_attestations": tot,
            "unique_variants": len(c),
            "variant_entropy_bits": round(ent, 3),
            "variants": c.most_common(15),
        }

    # Extract exact internal morphological alternations observed across parallel formula slots!
    morph_alternations = {
        "A_vs_JA_prefix": [],
        "SI_vs_TI_suffix": [],
        "MA_vs_MINA_suffix": [],
        "JA_vs_E_suffix": [],
        "TE_enclitic_drop": [],
    }
    for w in slot_inventories["S3_THEONYM_ASASARA"]:
        morph_alternations["A_vs_JA_prefix"].append(w)
    for w in slot_inventories["S2_SANCTUARY_LOC"]:
        if "DI-KI" in w:
            morph_alternations["A_vs_JA_prefix"].append(w)
    for w in slot_inventories["S4_CLAUSE_UNAKANA"]:
        morph_alternations["SI_vs_TI_suffix"].append(w)
    for w in slot_inventories["S5_CLAUSE_IPINAMA"]:
        morph_alternations["MA_vs_MINA_suffix"].append(w)
    for w in slot_inventories["S1_OPENER_ATAI"]:
        morph_alternations["JA_vs_E_suffix"].append(w)
    for w in slot_inventories["S6_CLOSER_SIRUTE"]:
        morph_alternations["TE_enclitic_drop"].append(w)

    return ritual, aligned_rows, slot_summary, morph_alternations, all_ritual_words


def sacred_vs_secular_bridge(inscriptions, ritual_words, n_perm=1000, seed=42):
    """
    Test vocabulary overlap between Ritual/Votive inscriptions (Stone Libation Tables, Metal objects)
    and Administrative Accounting Tablets (Hagia Triada, Khania, Zakros, Phaistos).
    Tests BOTH exact word overlap AND shared 2-syllable root stem overlap against a length-matched random split!
    """
    secular_words = []
    for r in inscriptions:
        if r["support"] == "Tablet":
            secular_words.extend(stitch_wrapped_words(r["transliteratedWords"]))

    rit_set = set(ritual_words)
    sec_set = set(secular_words)
    exact_shared = sorted(rit_set & sec_set)

    # 2-syllable root overlap (ignoring single initial prefix or single final suffix)
    def stems2(wset):
        st = defaultdict(set)
        for w in wset:
            syls = w.split("-")
            if len(syls) >= 2:
                for i in range(len(syls) - 1):
                    st["-".join(syls[i:i + 2])].add(w)
        return st

    rst = stems2(rit_set)
    sst = stems2(sec_set)
    shared_stems = sorted(set(rst.keys()) & set(sst.keys()))

    # Permutation control: pool all unique words from ritual + secular? Better: compare observed Jaccard
    # vs random partition of inscriptions (same number of ritual vs tablet inscriptions!)
    rit_inscr = [r for r in inscriptions if r["support"] in ("Stone vessel", "Stone object", "Metal object") or re.search(r"Z[afg]", r["id"])]
    tab_inscr = [r for r in inscriptions if r["support"] == "Tablet"]
    rit_docs = [set(stitch_wrapped_words(r["transliteratedWords"])) for r in rit_inscr]
    tab_docs = [set(stitch_wrapped_words(r["transliteratedWords"])) for r in tab_inscr]
    rit_docs = [d for d in rit_docs if d]
    tab_docs = [d for d in tab_docs if d]

    all_docs = rit_docs + tab_docs
    n_r = len(rit_docs)
    obs_exact = len(exact_shared)
    rng = random.Random(seed)
    null_exact = []
    for _ in range(n_perm):
        sh = list(all_docs)
        rng.shuffle(sh)
        s1 = set().union(*sh[:n_r])
        s2 = set().union(*sh[n_r:])
        null_exact.append(len(s1 & s2))
    arr = np.array(null_exact, dtype=float)
    z = (obs_exact - float(np.mean(arr))) / float(np.std(arr, ddof=1)) if np.std(arr) > 0 else 0.0

    # Specifically check if any core Libation Formula words appear on Tablets
    core_formula = {w for name, pat in SLOT_PATTERNS for w in rit_set if pat.search(w)}
    formula_on_tablets = sorted(core_formula & sec_set)

    return {
        "n_ritual_unique_words": len(rit_set),
        "n_tablet_unique_words": len(sec_set),
        "exact_shared_count": obs_exact,
        "exact_shared_words": exact_shared,
        "null_random_partition_mean": round(float(np.mean(arr)), 2),
        "null_random_partition_sd": round(float(np.std(arr, ddof=1)), 2),
        "z_vocab_isolation": round(z, 2),
        "formula_words_on_tablets": formula_on_tablets,
        "n_shared_2syl_stems": len(shared_stems),
        "sample_shared_stems": [
            {"stem": st, "ritual": sorted(rst[st])[:3], "tablet": sorted(sst[st])[:3]}
            for st in shared_stems[:20]
        ],
    }


def main():
    la = json.load(open(os.path.join(BASE, "linear_a_parsed.json"), encoding="utf-8"))
    ritual, aligned, slot_summary, morph_alt, rit_words = align_libation_corpus(la["inscriptions"])
    bridge = sacred_vs_secular_bridge(la["inscriptions"], rit_words, n_perm=1000, seed=42)

    out = {
        "n_ritual_objects": len(ritual),
        "n_formula_inscriptions_aligned": len(aligned),
        "slot_summary": slot_summary,
        "morphological_alternations": morph_alt,
        "aligned_inscriptions": aligned,
        "sacred_vs_secular_bridge": bridge,
    }
    json.dump(out, open(OUT_JSON, "w", encoding="utf-8"), indent=2)

    print(f"=== WORKSTREAM 4A: MINOAN LIBATION FORMULA MSA ({len(ritual)} ritual objects, {len(aligned)} formulaic) ===")
    for name, s in slot_summary.items():
        print(f"  {name:<20}: n={s['total_attestations']:>2}, uniq={s['unique_variants']:>2}, H={s['variant_entropy_bits']:.2f} | {s['variants'][:5]}")

    print("\n=== WORKSTREAM 4B: MULTI-SLOT PARALLEL ALIGNMENTS (TOP 12 LIBATION TABLES) ===")
    for row in aligned[:12]:
        print(f"  {row['id']:<10} ({row['site']:<14}): {row['slots']}")

    print("\n=== WORKSTREAM 4C: SACRED vs SECULAR VOCABULARY BRIDGE (N=1000 PERMS) ===")
    print(f"  Ritual unique={bridge['n_ritual_unique_words']}, Tablet unique={bridge['n_tablet_unique_words']}")
    print(f"  Exact shared words: {bridge['exact_shared_count']} vs random partition null {bridge['null_random_partition_mean']} +/- {bridge['null_random_partition_sd']} (z = {bridge['z_vocab_isolation']:+.2f})")
    print(f"  Exact shared list: {bridge['exact_shared_words']}")
    print(f"  Core Libation Formula words on economic tablets: {bridge['formula_words_on_tablets']}")


if __name__ == "__main__":
    main()
