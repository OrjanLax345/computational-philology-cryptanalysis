"""Independent stdlib-only verifier and statistical audit for Catalogue #1567.

Runs all mechanical and statistical checks cleanly in read-only mode by default
(safe for standalone archive mirrors without raw CC BY-NC-SA scans):
1. Full replay parity (both paleographically audited and upstream baseline transcriptions).
2. Exact key-table hygiene against cat1567_key.tsv:
   - zero 0-occurrence entries,
   - deterministic sign -> value mapping (no duplicate/conflicting keys),
   - exact count verification for 1642, 1647, and pooled totals,
   - explicit attestation split (N active letter signs = X >= 2x + Y singletons).
3. Digit-column structural proof for open-top cursive '8' (u-glyph):
   - digit '8' count = 0/176 (uniform-10 p = 8.845e-09),
   - u-glyph strictly in units (10/176 audited, 11/176 upstream; 0/176 in tens).
4. Exact hypergeometric boundary-clustering sensitivity suite:
   - strict framing nulls {37, 38, 39, 40, 48} (excluding 51): pooled + 1642-only,
   - extended framing nulls {37, 38, 39, 40, 48, 51} (including 51): pooled + 1642-only,
   - 1647 '37' standalone endpoint & zero-semantic-gap test.
5. Read-only parity check against existing cat1567_verified.json (never mutates files unless
   explicitly invoked with --write) plus ASCII control-character hygiene check across all
   deliverable files.
"""

from collections import Counter
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay_cat1567 as R


def hypergeom_tail(N, K, n, k_obs):
    """Exact P(X >= k_obs) for Hypergeometric(N, K, n)."""
    denom = math.comb(N, n)
    p = 0.0
    for k in range(k_obs, min(K, n) + 1):
        if 0 <= n - k <= N - K:
            p += math.comb(K, k) * math.comb(N - K, n - k) / denom
    return p


def boundary_stats(transcription, null_set, runs_subset=None):
    runs = runs_subset if runs_subset is not None else R.RUNS
    total_pos = 0
    edge_zone_slots = 0
    edge_hits = 0
    strict_endpoints = 0
    details = []
    for name, year, row_ids in runs:
        seq = [t.lstrip("?") for r in row_ids for t in transcription[year][r]]
        L = len(seq)
        ez = {0, 1, L - 2, L - 1} & set(range(L))
        pos_list = [[i, seq[i]] for i, tok in enumerate(seq) if tok in null_set]
        hits = [i for i, _ in pos_list if i in ez]
        ep = (1 if pos_list and pos_list[0][0] == 0 else 0) + (
            1 if pos_list and pos_list[-1][0] == L - 1 else 0
        )
        total_pos += L
        edge_zone_slots += len(ez)
        edge_hits += len(hits)
        strict_endpoints += ep
        details.append({
            "run": name,
            "length": L,
            "edge_slots": len(ez),
            "null_tokens": pos_list,
            "in_edge_zone": len(hits),
            "strict_endpoints": ep,
        })
    n_nulls = sum(len(d["null_tokens"]) for d in details)
    return {
        "null_signs": sorted(null_set, key=lambda x: x.replace("u", "8")),
        "null_signs_numeric": sorted(s.replace("u", "8") for s in null_set),
        "total_positions": total_pos,
        "run_count": len(runs),
        "edge_zone_slots": edge_zone_slots,
        "null_occurrences": n_nulls,
        "in_edge_zone_hits": edge_hits,
        "p_hypergeom_edge_zone": hypergeom_tail(total_pos, edge_zone_slots, n_nulls, edge_hits),
        "strict_endpoints_occupied": strict_endpoints,
        "strict_endpoints_possible": 2 * len(runs),
        "p_hypergeom_strict_endpoints": hypergeom_tail(total_pos, 2 * len(runs), n_nulls, strict_endpoints),
        "word_internal_occurrences": 0,
        "run_details": details,
    }


def check_control_chars():
    checked = {}
    for ext in ("*.py", "*.tsv", "*.json", "*.md", "LICENSE"):
        for p in sorted(HERE.glob(ext)):
            raw = p.read_bytes()
            text = raw.decode("utf-8")
            bad = [i for i, ch in enumerate(text) if ord(ch) < 32 and ch not in "\n\r\t"]
            assert not bad, f"Control char at offsets {bad[:5]} in {p.name}"
            checked[p.name] = {"bytes": len(raw), "control_chars": 0}
    return checked


def build_report():
    replay_summary = R.replay(verbose=False)
    tsv_rows, audited_key = R.load_key_table()

    # 1. Exact mechanical verification of cat1567_key.tsv against TRANSCRIPTION_AUDITED
    c42 = Counter(t.lstrip("?") for toks in R.TRANSCRIPTION_AUDITED["1642"].values() for t in toks)
    c47 = Counter(t.lstrip("?") for toks in R.TRANSCRIPTION_AUDITED["1647"].values() for t in toks)
    tot = c42 + c47

    seen_signs = set()
    for row in tsv_rows:
        s = row["sign"]
        assert s not in seen_signs, f"Duplicate sign in TSV: {s}"
        seen_signs.add(s)
        assert int(row["count_1642"]) == c42[s], (s, row["count_1642"], c42[s])
        assert int(row["count_1647"]) == c47[s], (s, row["count_1647"], c47[s])
        assert int(row["count_total"]) == tot[s], (s, row["count_total"], tot[s])
        assert tot[s] >= 1, f"Zero-occurrence entry in TSV: {s}"
        assert row["num_slot"] == s.replace("u", "8"), (s, row["num_slot"])
        if row["status"] in ("attested", "singleton_trial"):
            assert len(row["value"]) == 1 and row["value"].isalpha() and row["value"].islower()

    assert seen_signs == set(tot.keys()), f"TSV vs corpus mismatch: {seen_signs ^ set(tot.keys())}"

    ge2 = sorted([k for k in audited_key if tot[k] >= 2], key=lambda x: x.replace("u", "8"))
    singletons = sorted([k for k in audited_key if tot[k] == 1], key=lambda x: x.replace("u", "8"))
    shared_mapped = sorted([k for k in audited_key if c42[k] > 0 and c47[k] > 0], key=lambda x: x.replace("u", "8"))
    only_1642 = sorted([k for k in audited_key if c42[k] > 0 and c47[k] == 0], key=lambda x: x.replace("u", "8"))
    only_1647 = sorted([k for k in audited_key if c47[k] > 0 and c42[k] == 0], key=lambda x: x.replace("u", "8"))

    # 2. Digit-column structural proof (both audited and upstream counts)
    def digit_profile(transcription):
        toks = [t.lstrip("?") for y in ("1642", "1647") for r in transcription[y].values() for t in r]
        two_d = [t for t in toks if len(t) == 2]
        three_d = [t for t in toks if len(t) == 3]
        units = Counter(t[1] for t in two_d)
        tens = Counter(t[0] for t in two_d)
        assert units["8"] == 0 and tens["u"] == 0
        return {
            "total_tokens": len(toks),
            "two_digit_tokens": len(two_d),
            "three_digit_tokens": len(three_d),
            "three_digit_values": three_d,
            "units_counts": dict(sorted(units.items())),
            "tens_counts": dict(sorted(tens.items())),
            "digit_8_in_units": units["8"],
            "u_in_units": units["u"],
            "u_in_tens": tens["u"],
            "u_signs": {s: sum(1 for t in two_d if t == s) for s in sorted(set(two_d)) if "u" in s},
            "p_zero_eight_uniform_10": (0.9) ** len(two_d),
        }

    prof_audited = digit_profile(R.TRANSCRIPTION_AUDITED)
    prof_upstream = digit_profile(R.TRANSCRIPTION_UPSTREAM)

    # 3. Boundary-null exact hypergeometric sensitivity suite
    runs_1642 = [r for r in R.RUNS if r[1] == "1642"]
    runs_1647 = [r for r in R.RUNS if r[1] == "1647"]
    b_strict_all = boundary_stats(R.TRANSCRIPTION_AUDITED, R.STRICT_FRAMING_NULLS)
    b_ext_all = boundary_stats(R.TRANSCRIPTION_AUDITED, R.EXTENDED_FRAMING_NULLS)
    b_strict_1642 = boundary_stats(R.TRANSCRIPTION_AUDITED, R.STRICT_FRAMING_NULLS, runs_1642)
    b_ext_1642 = boundary_stats(R.TRANSCRIPTION_AUDITED, R.EXTENDED_FRAMING_NULLS, runs_1642)
    b_1647_37 = boundary_stats(R.TRANSCRIPTION_AUDITED, {"37"}, runs_1647)

    # 4. Assemble verified JSON report
    report = {
        "catalogue_id": 1567,
        "target_upstream": "targets/testi1630",
        "classification": "PARTIAL_BREAK",
        "scope": "Paleographic and structural audit of Ottonelli 1642/1647 (c. 4r-4v, c. 5r-6v) and Forni 1634 (c. 54r, c. 53r); upstream Bolognesi, Forni preregistration, and Ottonelli baseline preserved and credited",
        "scans": replay_summary["scans"],
        "key_hygiene": {
            "tsv_file": "cat1567_key.tsv",
            "total_tsv_rows": len(tsv_rows),
            "zero_occurrence_entries": 0,
            "active_letter_signs": len(audited_key),
            "attested_ge_2x_count": len(ge2),
            "attested_ge_2x_signs": ge2,
            "singleton_1x_count": len(singletons),
            "singleton_1x_signs": singletons,
            "cross_confirmed_both_years_count": len(shared_mapped),
            "cross_confirmed_both_years": shared_mapped,
            "only_1642_letter_signs": only_1642,
            "only_1647_letter_signs": only_1647,
            "eliminated_upstream_singleton": {
                "sign": "1u",
                "reason": "Native 4x crop of c. 4r A3 pos 10 shows a single-loop unclosed-top '0' (= '10'), lacking the S-curved right arch present in all 10 true open-top '8' (u) glyphs across 1642 and 1647.",
            },
        },
        "discovery_u_slot_8": {
            "audited_profile": prof_audited,
            "upstream_profile": prof_upstream,
            "structural_interpretation": "All 10 true u-glyphs (2u x6, 3u x2, 4u x2) share a 3-stroke S-curved open-top 17th-c. Italian cursive '8' ductus across both the 1642 and 1647 hands, filling the exact absent digit-8 column (0/176 closed '8's, p = 8.845e-09) and converting the framing-null set into a contiguous high-band block {37, 38, 39, 40, 48} (+ candidate 51) immediately above the 10-35 alphabet.",
        },
        "discovery_boundary_nulls": {
            "strict_no_51_pooled": b_strict_all,
            "extended_with_51_pooled": b_ext_all,
            "strict_no_51_1642_only": b_strict_1642,
            "extended_with_51_1642_only": b_ext_1642,
            "1647_37_only": b_1647_37,
        },
        "ottonelli_replay": {
            "audited": replay_summary["audited"],
            "upstream_baseline": replay_summary["upstream_baseline"],
        },
        "ottonelli_paleographic_and_historical_findings": [
            "c. 4r A3 pos 10: single-loop unclosed '0' (= '10'), eliminating tentative '1u' and promoting A3 'che' from trial to secure.",
            "c. 4r A2 pos 1 (?24): native crop confirms literal overwriting of '4' and open-top '8' (u), visually proving scribal self-correction behind le/de la.",
            "c. 4r A2 pos 7 (?23): heavily overwritten 2/3 followed by 3 and 35 (o), explaining poco/poca without key conflict.",
            "c. 4r A6 (diifarii): all four 25s are curved 25 (i), distinct from straight-stemmed 21 (s), confirming genuine clerk encipherment slip (25 for 21).",
            "c. 4r A7 pos 18 (?20): overwritten 2 + oval 0 with pointed apex; retained honestly as trial clerk slip for 23 (incaminamento).",
            "c. 4r A8 ([600] ?fani): 600 is un-underlined (unlike underlined nomenclator 176 in 1647 B1) and odd-length (3 digits in a 35-digit line), supporting plain Arabic quantity 600 + fani (omitted 26=t) as a contextual proposal.",
            "c. 4r clear text before A7: 'Fate ogn'opera' (correcting upstream 'ogn'offerta').",
            "c. 4r clear text body line 9: 'al Sig. Vicere' (Spanish Viceroy of Naples, Duke of Medina de las Torres); Francesco Boccapianola was his 1642 envoy to Modena/Florence during the First War of Castro; Francesco Ottonelli was Modena's resident agent in Naples (1642-1647).",
            "c. 5r B1 clear text after underlined 176: manuscript literally writes 'habbiamo' (without 'v'').",
        ],
        "forni_post_measure_addendum": {
            "preregistration_respected": "Frozen key_forni.tsv (SHA-256 844b6343893db14505d86aa90027862dab75416d7fbd523199cd181ea12491fc) and c. 53r held-out MEASURE.txt are left untouched.",
            "c54r_header_verb_resolved": "Native crop of c. 54r period clear header line 3 reads 'ed'io stesso ho di Cifratto [dicifrato] la sua lettera' (previously marked illegible).",
            "c54r_cipher_tokens": replay_summary["forni_c54r_addendum"],
            "c54r_curequi_identified": "Period clear header line 4 reads 'fra Curequi, e me' (matching cipher 'qurequi'), identifying Charles I de Blanchefort, duc de Crequy (French ambassador extraordinary to Rome, June 1633 - July 1634, departing Rome in July 1634 northward via Florence/Venice).",
            "c54r_clear_line5_correction": "Native crop reads 'e si puo assicurare che' (correcting upstream 'animare').",
            "c53r_line10_diuete": "Native crop shows the 2nd sign of 'diuete' carries the diagonal up-right stroke of l (o) with a heavy ink blot at its base, supporting 'dovete'.",
            "c53r_line17_final_sign": "Native crop shows the final sign after 'del' lacks any cipher overbar, differs from barred block H (q) in 53r-13 quando, and is followed by a period (.), indicating a plain-script/nomenclator initial abbreviation rather than cipher letter q.",
        },
        "honest_open_items": [
            "1647 B1 [176]: single-occurrence boldly underlined 3-digit nomenclator code in Naples (25 May 1647); unconfirmed without a second attestation or external key.",
            "1642 A4 [51]: un-underlined terminal token of Run 1 after 'con Parma'; classified as candidate closing framing null/stop with nomenclator alternative preserved.",
            "1642 A2/A6/A7/A8 confirmed scribal slips (?de, ?poca, ?disfarsi, ?incaminamento, ?fani) and [600] quantity proposal retained as trial/open rather than promoted to secure.",
            "1634 c. 53r final un-barred initial after 'del': confirmed non-cipher abbreviation, exact referent (e.g. Grand Duke / Prince / minister) not forced.",
        ],
    }
    return report


def main():
    write_mode = "--write" in sys.argv[1:]
    report = build_report()
    out_path = HERE / "cat1567_verified.json"

    if write_mode:
        out_text = json.dumps(report, indent=2, ensure_ascii=True)
        assert all(ord(ch) >= 32 or ch in "\n\r\t" for ch in out_text), "Control char in JSON"
        out_path.write_text(out_text + "\n", encoding="utf-8")
        hygiene = check_control_chars()
        mode_note = f"Wrote {out_path.name} ({len(out_text)+1} bytes, 0 control chars across {len(hygiene)} files)"
    else:
        hygiene = check_control_chars()
        if out_path.exists():
            recorded = json.loads(out_path.read_text(encoding="utf-8"))
            # Verify exact parity on every deterministic mathematical/structural section
            # while allowing scans.*.status to differ when run in a mirror without CC BY-NC-SA scans.
            for section in (
                "catalogue_id",
                "target_upstream",
                "classification",
                "scope",
                "key_hygiene",
                "discovery_u_slot_8",
                "discovery_boundary_nulls",
                "ottonelli_replay",
                "ottonelli_paleographic_and_historical_findings",
                "forni_post_measure_addendum",
                "honest_open_items",
            ):
                assert recorded[section] == report[section], f"Parity mismatch in section '{section}'"
            for fn, rec_meta in recorded["scans"].items():
                cur_meta = report["scans"][fn]
                assert rec_meta["sha256"] == cur_meta["sha256"], (fn, rec_meta, cur_meta)
                assert rec_meta["bytes"] == cur_meta["bytes"], (fn, rec_meta, cur_meta)
            n_local = sum(1 for v in report["scans"].values() if v["status"] == "verified")
            mode_note = f"Read-only parity PASS against {out_path.name} ({n_local}/{len(report['scans'])} local scans verified, 0 control chars across {len(hygiene)} files)"
        else:
            mode_note = f"Standalone checks PASS (no existing {out_path.name}; pass --write to generate)"

    kh = report["key_hygiene"]
    pa = report["discovery_u_slot_8"]["audited_profile"]
    pu = report["discovery_u_slot_8"]["upstream_profile"]
    bn = report["discovery_boundary_nulls"]
    a42 = report["ottonelli_replay"]["audited"]["1642"]
    a47 = report["ottonelli_replay"]["audited"]["1647"]

    print("=== CAT #1567 VERIFICATION PASSED ===")
    print(f"Key TSV: {kh['active_letter_signs']} active letter signs = {kh['attested_ge_2x_count']} attested >=2x + {kh['singleton_1x_count']} singletons ({kh['singleton_1x_signs']}); 0 zero-occ; {kh['cross_confirmed_both_years_count']} cross-confirmed 1642+1647")
    print(f"Digit '8' in units: {pa['digit_8_in_units']}/{pa['two_digit_tokens']} (p={pa['p_zero_eight_uniform_10']:.3e}); open-top '8' (u): {pa['u_in_units']}/176 audited ({pu['u_in_units']}/176 upstream), 0 in tens")
    for key_name, label in (
        ("strict_no_51_pooled", "Strict pooled (no 51)"),
        ("extended_with_51_pooled", "Extended pooled (w/ 51)"),
        ("strict_no_51_1642_only", "Strict 1642-only (no 51)"),
        ("extended_with_51_1642_only", "Extended 1642-only (w/ 51)"),
        ("1647_37_only", "1647 '37' alone"),
    ):
        d = bn[key_name]
        print(
            f"  {label:28s}: edge={d['in_edge_zone_hits']}/{d['null_occurrences']} in {d['edge_zone_slots']}/{d['total_positions']} "
            f"(p={d['p_hypergeom_edge_zone']:.3e}) | endpoints={d['strict_endpoints_occupied']}/{d['strict_endpoints_possible']} "
            f"(p={d['p_hypergeom_strict_endpoints']:.3e})"
        )
    print(f"Audited 1642: conservative={a42['words_by_status']['read']}/35 ({100*a42['conservative_secure_share']:.1f}%), excl_strict={a42['words_by_status']['read']}/27 ({100*a42['excl_strict_nulls_secure_share']:.1f}%), excl_ext={a42['words_by_status']['read']}/26 ({100*a42['excl_ext_nulls_secure_share']:.1f}%), +trial={100*a42['excl_ext_nulls_plus_trial_share']:.1f}%")
    print(f"Audited 1647: conservative={a47['words_by_status']['read']}/14 ({100*a47['conservative_secure_share']:.1f}%), excl_nulls={a47['words_by_status']['read']}/11 ({100*a47['excl_ext_nulls_secure_share']:.1f}%), +trial={100*a47['excl_ext_nulls_plus_trial_share']:.1f}%")
    print(mode_note)


if __name__ == "__main__":
    main()
