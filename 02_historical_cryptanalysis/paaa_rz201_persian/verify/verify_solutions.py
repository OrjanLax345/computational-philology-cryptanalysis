"""Independent verification suite for sweet_spot_cracks/solutions/<slug>/ (M3).

Executes without importing solvers/, triage/, or tests/:
- R2 Exclusion & Genuineness cross-check against triage/triage_log.json
- Check A: Canonical stream re-parse from raw_ciphertext.txt & SHA-256 integrity
- Check B: Independent forward decode via key_table.json, aligned_tokens match,
           100% non-damaged coverage, and deterministic norm_prose equality
- Check C: Non-circular reverse re-encode without reading raw_token
- 200-shuffle Monte Carlo permutation control (seed=20261214) using external
  zero-leakage corpora in cache/corpora/ with strict scorer parity
- Workspace hygiene check on <local_scratch_dir>

Writes full results to sweet_spot_cracks/verify/verification_summary.json.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import math
import random
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

VERIFY_DIR = Path(__file__).resolve().parent
WORK_ROOT = VERIFY_DIR.parent
SOLUTIONS_DIR = WORK_ROOT / "solutions"
TRIAGE_LOG_PATH = WORK_ROOT / "triage" / "triage_log.json"
CORPORA_DIR = WORK_ROOT / "cache" / "corpora"
MANIFEST_PATH = CORPORA_DIR / "corpora_manifest.json"
SUMMARY_OUT_PATH = VERIFY_DIR / "verification_summary.json"
REPO_ROOT = Path(__file__).resolve().parent.parent / "data"
BASELINE_GIT_STATUS_SHA256 = (
    "d475ec1b2585feb563c46747e82a21b17edcdd0b0af65178f58cfc7083dfc115"
)

SEED = 20261214
NUM_SHUFFLES = 200

EXCLUDED_NUMERIC_IDS = {
    "5005",
    "9586",
    "9588",
    "4486",
    "4487",
    "4488",
    "4489",
    "4332",
    "6",
    "1469",
    "1470",
}
EXCLUDED_MULTI_OR_R_RE = re.compile(
    r"(?<![0-9])(?:[Rr]?(?:5005|9586|9588|4486|4487|4488|4489|4332|1469|1470)|[Rr]6)(?![0-9])"
)
EXCLUDED_URL_RE = re.compile(
    r"(?:RecordsView/|/record/|(?<![0-9])[Rr])(?:5005|9586|9588|4486|4487|4488|4489|4332|6|1469|1470)(?![0-9])"
)
EXCLUDED_SLUGS = [
    "sforza 1597",
    "casimir 1618",
    "lope hurtado 1524",
    "lope hurtado",
    "wilkinson",
    "agent 13",
    "caulaincourt 1814 n131",
    "caulaincourt",
    "reede 1796",
    "fleury 1585",
    "willem lodewijk",
    "rålamb 1657",
    "ralamb 1657",
    "hildegard lingua ignota",
    "hildegard",
    "liber linteus",
    "baner_1640",
    "baner 1640",
    "birago_1571",
    "birago 1571",
    "sp53_16_78_79",
    "sp53 16 78 79",
    "manchester_1783",
    "manchester 1783",
    "van_gelder_1809",
    "van gelder 1809",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_numeric_id(raw_id: str | None) -> str:
    if not raw_id:
        return ""
    s = str(raw_id).strip()
    if s.startswith(("R", "r")) and s[1:].isdigit():
        return s[1:]
    return s


def is_r2_excluded(
    candidate_id: str | None = None,
    source_id: str | None = None,
    title: str | None = None,
    url: str | None = None,
) -> bool:
    for cid in (candidate_id, source_id):
        if normalize_numeric_id(cid) in EXCLUDED_NUMERIC_IDS:
            return True
        if cid and EXCLUDED_MULTI_OR_R_RE.search(str(cid)):
            return True
    if url and EXCLUDED_URL_RE.search(str(url)):
        return True
    combined = " ".join(x for x in (candidate_id, source_id, title, url) if x).lower()
    for slug in EXCLUDED_SLUGS:
        if slug in combined:
            return True
    if re.search(r"sp[\s_/-]*53[\s_/-]*16[\s_/-]*(?:nos?\.?[\s_]*)?78[\s_/-]*79", combined):
        return True
    if title and EXCLUDED_MULTI_OR_R_RE.search(str(title)):
        return True
    return False


def compute_stream_sha256(tokens: list[str], mode: str) -> str:
    joined = " ".join(tokens) if mode == "token" else "".join(tokens)
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()


def norm_prose(text: str) -> str:
    """SPEC §6.2.2 deterministic prose normalization."""
    parts = re.split(r"(\[DAMAGED\])", text, flags=re.IGNORECASE)
    out: list[str] = []
    for part in parts:
        if part.upper() == "[DAMAGED]":
            out.append("[DAMAGED]")
        else:
            decomposed = unicodedata.normalize("NFKD", part)
            stripped = "".join(
                ch for ch in decomposed if not unicodedata.combining(ch)
            )
            cleaned = re.sub(r"[^a-z0-9]", "", stripped.lower())
            out.append(cleaned)
    return "".join(out)


def extract_markdown_section(md_text: str, heading: str) -> str:
    pattern = re.compile(
        rf"^##\s+{re.escape(heading)}\s*$\r?\n(.*?)(?=^##\s+|\Z)",
        flags=re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(md_text)
    return m.group(1).strip() if m else ""


def reparse_raw_ciphertext(raw_text: str, slug: str, canon_rule: str) -> list[str]:
    """Deterministically extract canonical tokens from raw_ciphertext.txt."""
    lines = [ln.strip() for ln in raw_text.splitlines() if ln.strip()]
    if len(lines) >= 3 and "kerman" in lines[0].lower() and "wahid" in lines[-1].lower():
        body = " ".join(lines[1:-1])
    else:
        body = " ".join(lines)

    tokens: list[str] = []
    for word in body.split():
        if not word.isdigit():
            continue
        if len(word) == 2:
            tokens.append(word)
        elif word.startswith("4443") and len(word) > 4 and "4443" in canon_rule:
            tokens.extend(["44", "43"])
        elif len(word) % 2 == 0:
            tokens.extend(word[i : i + 2] for i in range(0, len(word), 2))
        else:
            raise ValueError(f"{slug}: unexpected odd-length digit block {word!r}")
    return tokens


def build_homophone_groups(entries: dict[str, dict[str, Any]]) -> dict[tuple[str, str], list[str]]:
    grouped: dict[tuple[str, str], list[str]] = {}
    for k, v in entries.items():
        gk = (v["entry_type"], v["plaintext"])
        grouped.setdefault(gk, []).append(k)
    for gk in grouped:
        grouped[gk].sort()
    return grouped


def decode_independent(
    tokens: list[str],
    damaged_indices: list[int],
    key_table: dict[str, Any],
) -> tuple[list[dict[str, Any]], str]:
    family = key_table["cipher_family"]
    if family not in ("monoalphabetic", "homophonic"):
        raise ValueError(f"Unsupported cipher_family in verify_solutions: {family}")

    damaged_set = set(damaged_indices)
    entries = key_table["entries"]
    grouped = build_homophone_groups(entries)

    records: list[dict[str, Any]] = []
    prose_parts: list[str] = []
    for i, tok in enumerate(tokens):
        if i in damaged_set:
            records.append(
                {
                    "index": i,
                    "plaintext": "[DAMAGED]",
                    "entry_type": "damaged",
                    "homophone_index": 0,
                    "is_damaged": True,
                }
            )
            prose_parts.append("[DAMAGED]")
        else:
            if tok not in entries:
                raise KeyError(f"Non-damaged token {tok!r} missing from key_table.entries")
            ent = entries[tok]
            et = ent["entry_type"]
            pt = ent["plaintext"]
            h_idx = grouped[(et, pt)].index(tok)
            records.append(
                {
                    "index": i,
                    "plaintext": pt,
                    "entry_type": et,
                    "homophone_index": h_idx,
                    "is_damaged": False,
                }
            )
            if et not in ("null", "space"):
                prose_parts.append(pt)
    return records, "".join(prose_parts)


def reencode_non_circular(
    sanitized_aligned: list[dict[str, Any]],
    damaged_source_tokens: dict[int, str],
    key_table: dict[str, Any],
) -> list[str]:
    family = key_table["cipher_family"]
    if family not in ("monoalphabetic", "homophonic"):
        raise ValueError(f"Unsupported cipher_family in reencode: {family}")

    grouped = build_homophone_groups(key_table["entries"])
    out: list[str] = []
    for rec in sanitized_aligned:
        if "raw_token" in rec:
            raise AssertionError("Non-circularity violation: raw_token present")
        i = rec["index"]
        if rec["is_damaged"]:
            out.append(damaged_source_tokens[i])
        else:
            gk = (rec["entry_type"], rec["plaintext"])
            out.append(grouped[gk][rec["homophone_index"]])
    return out


def clean_alpha_stream(text: str) -> str:
    text = re.sub(r"\[DAMAGED\]", "", text, flags=re.IGNORECASE)
    decomposed = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]", "", stripped.lower())


def load_wordlist_4gram_table(language: str) -> tuple[dict[str, float], str]:
    manifest = load_json(MANIFEST_PATH)
    entry = manifest["languages"][language]
    wl_path = Path(entry["wordlist_path"])
    if not wl_path.is_absolute():
        wl_path = CORPORA_DIR / wl_path
    raw_text = wl_path.read_text(encoding="utf-8", errors="ignore")
    combined = clean_alpha_stream(raw_text)
    counts: Counter[str] = Counter(
        combined[i : i + 4] for i in range(len(combined) - 3)
    )
    total = sum(counts.values())
    table: dict[str, float] = {"__FLOOR__": math.log10(0.01 / total)}
    for gram, cnt in counts.items():
        table[gram] = math.log10(cnt / total)
    return table, str(wl_path)


def load_weighted_4gram_table(language: str) -> tuple[dict[str, float], str]:
    manifest = load_json(MANIFEST_PATH)
    entry = manifest["languages"][language]
    ng_path = Path(entry["ngrams_4_path"])
    if not ng_path.is_absolute():
        ng_path = CORPORA_DIR / ng_path
    data = load_json(ng_path)
    table = {str(k).lower(): float(v) for k, v in data["probs"].items()}
    table["__FLOOR__"] = float(data["floor_log10"])
    return table, str(ng_path)


def score_stream_4gram(raw_decoded_stream: str, table: dict[str, float]) -> float:
    stream = clean_alpha_stream(raw_decoded_stream)
    if len(stream) < 4:
        return -1000.0
    floor = table["__FLOOR__"]
    total = 0.0
    for i in range(len(stream) - 3):
        total += table.get(stream[i : i + 4], floor)
    return total / (len(stream) - 3)


def run_permutation_control(
    tokens: list[str],
    damaged_indices: list[int],
    key_table: dict[str, Any],
    table: dict[str, float],
    corpus_source: str,
    num_shuffles: int = NUM_SHUFFLES,
    seed: int = SEED,
) -> dict[str, Any]:
    _, obs_stream = decode_independent(tokens, damaged_indices, key_table)
    s_obs = score_stream_4gram(obs_stream, table)

    rng = random.Random(seed)
    entries = key_table["entries"]
    keys = sorted(entries.keys())
    vals = [entries[k] for k in keys]
    null_scores: list[float] = []
    for _ in range(num_shuffles):
        perm_vals = list(vals)
        rng.shuffle(perm_vals)
        shuffled_kt = {**key_table, "entries": dict(zip(keys, perm_vals))}
        _, stream = decode_independent(tokens, damaged_indices, shuffled_kt)
        null_scores.append(score_stream_4gram(stream, table))

    mu_0 = sum(null_scores) / len(null_scores)
    var = sum((x - mu_0) ** 2 for x in null_scores) / (len(null_scores) - 1)
    sigma_0 = math.sqrt(var)
    z_score = (s_obs - mu_0) / sigma_0
    p_value = (1 + sum(1 for x in null_scores if x >= s_obs)) / (len(null_scores) + 1)

    passed = (
        num_shuffles >= 200
        and sigma_0 > 0.0
        and z_score >= 5.0
        and p_value < 0.01
    )
    return {
        "num_shuffles": num_shuffles,
        "seed": seed,
        "s_obs": round(s_obs, 6),
        "mu_0": round(mu_0, 6),
        "sigma_0": round(sigma_0, 6),
        "z_score": round(z_score, 4),
        "p_value": round(p_value, 6),
        "corpus_source": corpus_source,
        "passed": passed,
    }


def check_repo_hygiene() -> tuple[str, bool]:
    res = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "status", "--porcelain"],
        capture_output=True,
        check=True,
    )
    actual_sha = hashlib.sha256(res.stdout).hexdigest()
    return actual_sha, actual_sha == BASELINE_GIT_STATUS_SHA256


def verify_all() -> dict[str, Any]:
    triage_log = load_json(TRIAGE_LOG_PATH)
    triage_by_id = {c["candidate_id"]: c for c in triage_log["candidates"]}

    sol_dirs = sorted(
        p for p in SOLUTIONS_DIR.iterdir()
        if p.is_dir() and not p.name.startswith((".", "_"))
    )
    assert sol_dirs, "No solution directories found under solutions/"

    repo_sha, repo_untouched = check_repo_hygiene()
    assert repo_untouched, f"Repo modified! Expected {BASELINE_GIT_STATUS_SHA256}, got {repo_sha}"

    wl_tables: dict[str, tuple[dict[str, float], str]] = {}
    wt_tables: dict[str, tuple[dict[str, float], str]] = {}

    target_results: dict[str, Any] = {}
    all_passed = True

    for sol_dir in sol_dirs:
        slug = sol_dir.name
        meta = load_json(sol_dir / "metadata.json")
        raw_text = (sol_dir / "raw_ciphertext.txt").read_text(encoding="utf-8")
        canon = load_json(sol_dir / "canonical_tokens.json")
        key_table = load_json(sol_dir / "key_table.json")
        aligned = load_json(sol_dir / "aligned_tokens.json")
        recovered_md = (sol_dir / "recovered_plaintext.txt").read_text(encoding="utf-8")

        r2_excl = is_r2_excluded(
            candidate_id=meta.get("target_id"),
            source_id=meta.get("source_id"),
            title=meta.get("title"),
            url=meta.get("url"),
        )
        triage_cand = triage_by_id.get(slug)
        triage_ok = (
            triage_cand is not None
            and triage_cand["decision"] == "SHORTLISTED_SWEET_SPOT"
            and triage_cand["genuineness_check"]["r2_excluded"] is False
            and triage_cand["genuineness_check"]["decrypt_has_dec"] is False
            and triage_cand["genuineness_check"]["decrypt_has_key"] is False
            and triage_cand["genuineness_check"]["web_solution_found"] is False
        )
        meta_ok = (
            meta.get("exclusion_checked") is True
            and meta.get("genuineness_verified") is True
            and isinstance(meta.get("genuineness_citations"), list)
            and len(meta["genuineness_citations"]) > 0
        )
        r2_gen_passed = (not r2_excl) and triage_ok and meta_ok

        tokens = canon["tokens"]
        mode = canon["mode"]
        damaged_indices = canon["damaged_indices"]
        reparsed = reparse_raw_ciphertext(raw_text, slug, canon["canonical_rule"])
        reparse_ok = reparsed == tokens
        expected_sha = compute_stream_sha256(tokens, mode)
        sha_ok = (
            canon["normalized_stream_sha256"] == expected_sha
            and key_table["normalized_stream_sha256"] == expected_sha
        )
        raw_lower = raw_text.lower()
        damaged_set = set(damaged_indices)
        pos = 0
        in_order_ok = True
        for i, tok in enumerate(tokens):
            if i in damaged_set:
                continue
            found = raw_lower.find(tok.lower(), pos)
            if found == -1:
                in_order_ok = False
                break
            pos = found + len(tok)
        check_a_passed = reparse_ok and sha_ok and in_order_ok

        indep_records, decoded_stream = decode_independent(tokens, damaged_indices, key_table)
        aligned_match = len(aligned) == len(tokens)
        non_damaged_covered = True
        if aligned_match:
            for i, rec in enumerate(aligned):
                indep = indep_records[i]
                if (
                    rec["index"] != i
                    or rec["raw_token"] != tokens[i]
                    or rec["is_damaged"] != (i in damaged_set)
                    or rec["plaintext"] != indep["plaintext"]
                    or rec["entry_type"] != indep["entry_type"]
                    or rec["homophone_index"] != indep["homophone_index"]
                ):
                    aligned_match = False
                    break
                if not rec["is_damaged"] and (
                    "[?unresolved]" in rec["plaintext"] or rec["plaintext"] == ""
                ):
                    non_damaged_covered = False
                    break

        prose_sec = extract_markdown_section(recovered_md, "Original-Language Prose")
        trans_sec = extract_markdown_section(recovered_md, "Idiomatic English Translation")
        norm_decoded = norm_prose(decoded_stream)
        norm_section = norm_prose(prose_sec)
        prose_norm_ok = bool(prose_sec) and bool(trans_sec) and (norm_decoded == norm_section)
        check_b_passed = aligned_match and non_damaged_covered and prose_norm_ok

        damaged_source_tokens = {idx: tokens[idx] for idx in damaged_indices}
        sanitized_aligned = [
            {k: v for k, v in rec.items() if k != "raw_token"} for rec in aligned
        ]
        reencoded = reencode_non_circular(sanitized_aligned, damaged_source_tokens, key_table)
        check_c_passed = reencoded == tokens

        lang = key_table.get("language") or meta["language"]
        if lang not in wl_tables:
            wl_tables[lang] = load_wordlist_4gram_table(lang)
        if lang not in wt_tables:
            wt_tables[lang] = load_weighted_4gram_table(lang)

        wl_tbl, wl_src = wl_tables[lang]
        wt_tbl, wt_src = wt_tables[lang]

        perm_wl = run_permutation_control(
            tokens, damaged_indices, key_table, wl_tbl, wl_src, NUM_SHUFFLES, SEED
        )
        perm_wt = run_permutation_control(
            tokens, damaged_indices, key_table, wt_tbl, wt_src, NUM_SHUFFLES, SEED
        )

        target_passed = (
            r2_gen_passed
            and check_a_passed
            and check_b_passed
            and check_c_passed
            and perm_wl["passed"]
            and perm_wt["passed"]
        )
        all_passed = all_passed and target_passed

        target_results[slug] = {
            "target_id": meta["target_id"],
            "source_id": meta["source_id"],
            "language": lang,
            "cipher_family": key_table["cipher_family"],
            "num_tokens": len(tokens),
            "vocab_size": len(set(tokens)),
            "damaged_count": len(damaged_indices),
            "normalized_stream_sha256": expected_sha,
            "r2_exclusion_and_genuineness": {
                "passed": r2_gen_passed,
                "r2_excluded": r2_excl,
                "triage_shortlisted": triage_ok,
                "metadata_verified": meta_ok,
            },
            "check_a": {
                "passed": check_a_passed,
                "reparse_exact_match": reparse_ok,
                "sha256_match": sha_ok,
                "in_order_subsequence": in_order_ok,
            },
            "check_b": {
                "passed": check_b_passed,
                "aligned_tokens_exact_match": aligned_match,
                "non_damaged_coverage_pct": 100.0 if non_damaged_covered else 0.0,
                "norm_prose_exact_match": prose_norm_ok,
                "norm_stream_len": len(norm_decoded),
            },
            "check_c": {
                "passed": check_c_passed,
                "non_circular_reencode_exact_match": check_c_passed,
            },
            "check_a_passed": check_a_passed,
            "check_b_passed": check_b_passed,
            "check_c_passed": check_c_passed,
            "permutation_control": perm_wl,
            "weighted_4gram_control": perm_wt,
            "all_passed": target_passed,
        }

        assert target_passed, f"Verification failed for {slug}: {target_results[slug]}"

    summary = {
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "seed": SEED,
        "num_shuffles": NUM_SHUFFLES,
        "corpus_manifest_path": str(MANIFEST_PATH),
        "repo_root": str(REPO_ROOT),
        "repo_git_status_sha256": repo_sha,
        "repo_untouched": repo_untouched,
        "target_count": len(target_results),
        "all_passed": all_passed,
        "targets": target_results,
    }
    SUMMARY_OUT_PATH.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return summary


if __name__ == "__main__":
    res = verify_all()
    print(f"Verified {res['target_count']} targets. all_passed={res['all_passed']}")
    for slug, info in res["targets"].items():
        pc = info["permutation_control"]
        wc = info["weighted_4gram_control"]
        print(
            f"  {slug}: Check A/B/C=PASS, "
            f"wordlist-4g z={pc['z_score']:.2f} (p={pc['p_value']:.5f}), "
            f"weighted-4g z={wc['z_score']:.2f} (p={wc['p_value']:.5f})"
        )
    sys.exit(0 if res["all_passed"] else 1)