"""Shared constants, R2 exclusion helpers, deterministic normalizers, and independent verifiers."""

from __future__ import annotations

import hashlib
import json
import math
import random
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

TESTS_DIR = Path(__file__).resolve().parent
WORK_ROOT = TESTS_DIR.parent
OVERNIGHT_DIR = WORK_ROOT.parent
BRAIN_ROOT = OVERNIGHT_DIR.parent.parent
REPO_ROOT = Path(__file__).resolve().parent.parent / "data"
REPORT_PATH = BRAIN_ROOT / "unlocked_plaintexts_report.md"

BASELINE_GIT_STATUS_SHA256 = (
    "d475ec1b2585feb563c46747e82a21b17edcdd0b0af65178f58cfc7083dfc115"
)

# Exact baseline top-level entries observed in scratch/overnight_ciphers/ prior to Stage 2
BASELINE_OVERNIGHT_ENTRIES = {
    "phase2_archive_cache",
    "probe",
    "probe_mtc3",
    "sweet_spot_cracks",
    "targets",
    "__pycache__",
    "aaymeloglu_CATALOGUE.md",
    "aaymeloglu_TARGETS.md",
    "baner_deep_inspect.py",
    "briefing_verification.json",
    "candidates.json",
    "check_decrypt_access.py",
    "check_mtc3_media.py",
    "check_public_records.py",
    "check_public_transc.py",
    "clean_transc_list.txt",
    "cryptiana_unsolved.txt",
    "decrypt_transc_all.json",
    "decrypt_transc_clean.json",
    "decrypt_unsolved_all.json",
    "download_mtc3_probes.py",
    "fetch_blencowe_manchester.py",
    "fetch_blume_birago.py",
    "fetch_finalist_pages.py",
    "fetch_manchester_vg.py",
    "fetch_more_3.py",
    "fetch_nomenclator_links.py",
    "fetch_vg_and_github.py",
    "find_crackable_gems.py",
    "fix_birago.py",
    "inspect_clean_pool.py",
    "inspect_mtc3.py",
    "list_clean.py",
    "list_cryptiana_top50.py",
    "manchester_page.txt",
    "parse_cryptiana_and_top50.py",
    "parse_mtc3_levelx.py",
    "phase2_gate1_audit.json",
    "phase2_rubric_audit.json",
    "phase2_sibling_search.json",
    "phase2_sibling_search.py",
    "prepare_targets.py",
    "probe_5th_target.py",
    "probe_baner1640.txt",
    "probe_baner_and_others.py",
    "probe_blencowe2.txt",
    "probe_blume.html",
    "probe_blume.txt",
    "probe_bnf4715.txt",
    "probe_catalogues.py",
    "probe_charlesii.txt",
    "probe_cryptiana_files.py",
    "probe_louisxiv0.txt",
    "probe_luderitz.txt",
    "probe_manchester_2014.html",
    "probe_manchester_2014.txt",
    "probe_mary3.txt",
    "probe_mlh.txt",
    "probe_more_targets.py",
    "probe_nevers.txt",
    "probe_pollaky_1871.txt",
    "probe_texts.py",
    "probe_thouless.txt",
    "probe_top50_29.txt",
    "probe_top50_34.txt",
    "probe_wenmi_1917.txt",
    "record_4332.html",
    "record_6.html",
    "scan_sweet_spot.py",
    "scan_transc.py",
    "scout_all_records.py",
    "scout_api.py",
    "scout_decrypt_pool.py",
    "scout_external.py",
    "scout_mtc3.py",
    "scout_status_map.py",
    "scout_urls.py",
    "search_siblings.py",
    "summarize_unsolved.py",
    "test_filesrv.py",
    "transc_candidates_1.json",
    "van_gelder_page.txt",
    "verification_phase2_summary.json",
    "verification_summary.json",
    "verify_all.py",
    "verify_phase2.py",
    "verify_raw_counts.py",
}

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

REQUIRED_CORPUS_LANGS = {"en", "fr", "it", "es", "la", "de", "nl"}

LANG_ALIASES = {
    "english": "en",
    "french": "fr",
    "italian": "it",
    "spanish": "es",
    "latin": "la",
    "german": "de",
    "dutch": "nl",
    "en": "en",
    "fr": "fr",
    "it": "it",
    "es": "es",
    "la": "la",
    "de": "de",
    "nl": "nl",
}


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
        norm = normalize_numeric_id(cid)
        if norm in EXCLUDED_NUMERIC_IDS:
            return True
        if cid and EXCLUDED_MULTI_OR_R_RE.search(str(cid)):
            return True

    if url and EXCLUDED_URL_RE.search(str(url)):
        return True

    combined = " ".join(
        x for x in (candidate_id, source_id, title, url) if x
    ).lower()
    for slug in EXCLUDED_SLUGS:
        if slug in combined:
            return True

    if re.search(r"sp[\s_/-]*53[\s_/-]*16[\s_/-]*(?:nos?\.?[\s_]*)?78[\s_/-]*79", combined):
        return True

    if title and EXCLUDED_MULTI_OR_R_RE.search(str(title)):
        return True

    return False


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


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
    """Extract body under `## <heading>` up to next `## ` heading or EOF."""
    pattern = re.compile(
        rf"^##\s+{re.escape(heading)}\s*$\r?\n(.*?)(?=^##\s+|\Z)",
        flags=re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(md_text)
    return m.group(1).strip() if m else ""


def get_solution_dirs() -> list[Path]:
    sol_root = WORK_ROOT / "solutions"
    if not sol_root.is_dir():
        return []
    return sorted(
        p
        for p in sol_root.iterdir()
        if p.is_dir() and not p.name.startswith((".", "_"))
    )


def _poly_decrypt_char(
    tok: str,
    shift: int,
    cipher_family: str,
    alphabet: str,
) -> str:
    idx_map = {ch: i for i, ch in enumerate(alphabet)}
    A = len(alphabet)
    up = tok.upper() if alphabet.isupper() else tok
    if up not in idx_map:
        raise KeyError(f"Token {tok!r} not in polyalphabetic alphabet")
    c = idx_map[up]
    if cipher_family == "vigenere":
        p = (c - shift) % A
    elif cipher_family == "beaufort":
        p = (shift - c) % A
    elif cipher_family == "porta":
        half = A // 2
        k = shift // 2
        if c < half:
            p = half + ((c + k) % half)
        else:
            p = (c - half - k) % half
    else:
        raise ValueError(f"Unsupported polyalphabetic family: {cipher_family}")
    ch = alphabet[p]
    return ch.lower() if tok.islower() and alphabet.isupper() else ch


def _poly_encrypt_char(
    pt: str,
    shift: int,
    cipher_family: str,
    alphabet: str,
) -> str:
    idx_map = {ch: i for i, ch in enumerate(alphabet)}
    A = len(alphabet)
    up = pt.upper() if alphabet.isupper() else pt
    if up not in idx_map:
        raise KeyError(f"Plaintext {pt!r} not in polyalphabetic alphabet")
    p = idx_map[up]
    if cipher_family == "vigenere":
        c = (p + shift) % A
    elif cipher_family == "beaufort":
        c = (shift - p) % A
    elif cipher_family == "porta":
        half = A // 2
        k = shift // 2
        if p < half:
            c = half + ((p + k) % half)
        else:
            c = (p - half - k) % half
    else:
        raise ValueError(f"Unsupported polyalphabetic family: {cipher_family}")
    ch = alphabet[c]
    return ch.lower() if pt.islower() and alphabet.isupper() else ch


def transposition_cipher_to_plain_map(
    n_tokens: int,
    width: int,
    permutation: list[int],
    read_order: str,
) -> list[int]:
    """Return cipher_to_plain[ci] = pi for transposition."""
    if sorted(permutation) != list(range(len(permutation))):
        raise ValueError(f"Invalid permutation: {permutation}")
    if len(permutation) != width:
        raise ValueError(f"Permutation len {len(permutation)} != width {width}")
    if width <= 0 or n_tokens <= 0:
        raise ValueError("Invalid dimensions")

    nrows = math.ceil(n_tokens / width)
    cipher_to_plain: list[int] = []

    if read_order in ("row_in_col_out", "irregular_columnar"):
        for col in permutation:
            for row in range(nrows):
                pi = row * width + col
                if pi < n_tokens:
                    cipher_to_plain.append(pi)
    elif read_order == "col_in_row_out":
        grid: list[list[int | None]] = [[None] * width for _ in range(nrows)]
        pi = 0
        for col in range(width):
            for row in range(nrows):
                if pi < n_tokens:
                    grid[row][col] = pi
                    pi += 1
        for row in range(nrows):
            for col in permutation:
                val = grid[row][col]
                if val is not None:
                    cipher_to_plain.append(val)
    else:
        raise ValueError(f"Unsupported read_order: {read_order}")

    if len(cipher_to_plain) != n_tokens or sorted(cipher_to_plain) != list(range(n_tokens)):
        raise ValueError("Transposition mapping is not a bijection")
    return cipher_to_plain


def decode_tokens_independent(
    tokens: list[str],
    damaged_indices: list[int],
    key_table: dict[str, Any],
) -> tuple[list[dict[str, Any]], str]:
    """
    Independently decode canonical tokens using ONLY key_table.json.
    Returns (decoded_records_in_ciphertext_order, decoded_prose_stream_for_norm).
    """
    family = key_table["cipher_family"]
    damaged_set = set(damaged_indices)
    entries = key_table.get("entries", {})
    kp = key_table.get("key_parameters", {})

    if family in ("monoalphabetic", "homophonic"):
        grouped: dict[tuple[str, str], list[str]] = {}
        for k, v in entries.items():
            gk = (v["entry_type"], v["plaintext"])
            grouped.setdefault(gk, []).append(k)
        for gk in grouped:
            grouped[gk].sort()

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
                    raise KeyError(
                        f"Non-damaged token {tok!r} missing from key_table.entries"
                    )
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

    if family in ("vigenere", "beaufort", "porta"):
        alphabet = kp["alphabet"]
        shifts = kp["shifts"]
        period = kp["period"]
        non_alpha_policy = kp["non_alpha_policy"]
        damaged_advances = bool(kp["damaged_advances_key"])
        alpha_set = set(alphabet)

        records = []
        prose_parts = []
        key_pos = 0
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
                if damaged_advances:
                    key_pos = (key_pos + 1) % period
                continue

            check_tok = tok.upper() if alphabet.isupper() else tok
            if len(tok) == 1 and check_tok in alpha_set:
                pt = _poly_decrypt_char(tok, shifts[key_pos], family, alphabet)
                key_pos = (key_pos + 1) % period
                et = "letter"
            elif non_alpha_policy == "encrypt_from_table" and tok in entries:
                pt = entries[tok]["plaintext"]
                et = entries[tok]["entry_type"]
            elif non_alpha_policy == "passthrough":
                pt = tok
                et = "space" if tok.isspace() else "punctuation"
            elif non_alpha_policy == "strip":
                pt = ""
                et = "null"
            else:
                raise KeyError(
                    f"Unhandled token {tok!r} under policy {non_alpha_policy}"
                )

            records.append(
                {
                    "index": i,
                    "plaintext": pt,
                    "entry_type": et,
                    "homophone_index": 0,
                    "is_damaged": False,
                }
            )
            if et not in ("null", "space"):
                prose_parts.append(pt)
        return records, "".join(prose_parts)

    if family == "transposition":
        width = kp["width"]
        perm = kp["permutation"]
        read_order = kp["read_order"]
        pad_count = int(kp.get("pad_count", 0))
        c2p = transposition_cipher_to_plain_map(len(tokens), width, perm, read_order)
        plain_chars: list[str] = [""] * len(tokens)
        records = []
        for ci, tok in enumerate(tokens):
            pi = c2p[ci]
            is_dmg = ci in damaged_set
            pt = "[DAMAGED]" if is_dmg else tok
            et = (
                "damaged"
                if is_dmg
                else ("null" if pi >= len(tokens) - pad_count else "letter")
            )
            plain_chars[pi] = "[DAMAGED]" if is_dmg else ("" if et == "null" else tok)
            records.append(
                {
                    "index": ci,
                    "plaintext": pt,
                    "entry_type": et,
                    "homophone_index": 0,
                    "is_damaged": is_dmg,
                    "plaintext_index": pi,
                }
            )
        return records, "".join(plain_chars)

    raise ValueError(f"Unsupported cipher_family: {family}")


def reencode_tokens_independent(
    aligned_tokens: list[dict[str, Any]],
    damaged_source_tokens: dict[int, str],
    key_table: dict[str, Any],
) -> list[str]:
    """
    SPEC §6.2.3 Check C: Independently re-encode WITHOUT reading aligned_tokens[i]['raw_token'].
    """
    family = key_table["cipher_family"]
    entries = key_table.get("entries", {})
    kp = key_table.get("key_parameters", {})

    if family in ("monoalphabetic", "homophonic"):
        grouped: dict[tuple[str, str], list[str]] = {}
        for k, v in entries.items():
            gk = (v["entry_type"], v["plaintext"])
            grouped.setdefault(gk, []).append(k)
        for gk in grouped:
            grouped[gk].sort()

        out: list[str] = []
        for rec in aligned_tokens:
            i = rec["index"]
            if rec["is_damaged"]:
                out.append(damaged_source_tokens[i])
            else:
                gk = (rec["entry_type"], rec["plaintext"])
                out.append(grouped[gk][rec["homophone_index"]])
        return out

    if family in ("vigenere", "beaufort", "porta"):
        alphabet = kp["alphabet"]
        shifts = kp["shifts"]
        period = kp["period"]
        non_alpha_policy = kp["non_alpha_policy"]
        damaged_advances = bool(kp["damaged_advances_key"])
        alpha_set = set(alphabet)

        rev_entries: dict[tuple[str, str], list[str]] = {}
        for k, v in entries.items():
            rev_entries.setdefault((v["entry_type"], v["plaintext"]), []).append(k)
        for gk in rev_entries:
            rev_entries[gk].sort()

        out = []
        key_pos = 0
        for rec in aligned_tokens:
            i = rec["index"]
            if rec["is_damaged"]:
                out.append(damaged_source_tokens[i])
                if damaged_advances:
                    key_pos = (key_pos + 1) % period
                continue
            pt = rec["plaintext"]
            check_pt = pt.upper() if alphabet.isupper() else pt
            if rec["entry_type"] == "letter" and len(pt) == 1 and check_pt in alpha_set:
                out.append(_poly_encrypt_char(pt, shifts[key_pos], family, alphabet))
                key_pos = (key_pos + 1) % period
            elif non_alpha_policy == "encrypt_from_table":
                out.append(
                    rev_entries[(rec["entry_type"], pt)][rec.get("homophone_index", 0)]
                )
            elif non_alpha_policy == "passthrough":
                out.append(pt)
            else:
                raise ValueError(
                    f"Cannot re-encode {rec} under policy {non_alpha_policy}"
                )
        return out

    if family == "transposition":
        width = kp["width"]
        perm = kp["permutation"]
        read_order = kp["read_order"]
        n_tokens = len(aligned_tokens)
        c2p = transposition_cipher_to_plain_map(n_tokens, width, perm, read_order)
        plain_seq: list[str] = [""] * n_tokens
        for rec in aligned_tokens:
            ci = rec["index"]
            pi = rec.get("plaintext_index", c2p[ci])
            if rec["is_damaged"]:
                plain_seq[pi] = damaged_source_tokens[ci]
            else:
                plain_seq[pi] = rec["plaintext"]
        return [plain_seq[c2p[ci]] for ci in range(n_tokens)]

    raise ValueError(f"Unsupported cipher_family: {family}")


def _clean_alpha_stream(text: str) -> str:
    text = re.sub(r"\[DAMAGED\]", "", text, flags=re.IGNORECASE)
    decomposed = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]", "", stripped.lower())


def load_corpus_4gram_scorer(language: str) -> dict[str, float]:
    """
    Build an independent character 4-gram log-probability table strictly from
    sweet_spot_cracks/cache/corpora/ for `language`.
    """
    corpora_dir = WORK_ROOT / "cache" / "corpora"
    manifest_path = corpora_dir / "corpora_manifest.json"
    manifest = load_json(manifest_path)

    raw_lang = language.strip().lower()
    lang_key = LANG_ALIASES.get(raw_lang, raw_lang)

    entry = None
    if isinstance(manifest, dict):
        for candidate_key in (lang_key, raw_lang):
            if candidate_key in manifest:
                entry = manifest[candidate_key]
                break
            if "languages" in manifest and candidate_key in manifest["languages"]:
                entry = manifest["languages"][candidate_key]
                break
            if "corpora" in manifest and candidate_key in manifest["corpora"]:
                entry = manifest["corpora"][candidate_key]
                break

    corpus_texts: list[str] = []
    precomputed_4grams: dict[str, float] | None = None

    def _collect_from_path(p: Path) -> None:
        nonlocal precomputed_4grams
        if not p.exists():
            return
        if p.suffix.lower() == ".json":
            data = load_json(p)
            if isinstance(data, dict):
                for key in (
                    "quadgrams",
                    "4grams",
                    "char_4grams",
                    "ngrams_4",
                    "4gram_log_probs",
                    "log_probs",
                ):
                    if key in data and isinstance(data[key], dict) and data[key]:
                        vals = list(data[key].values())
                        if all(float(v) <= 0.0 for v in vals):
                            precomputed_4grams = {
                                str(k).lower(): float(v)
                                for k, v in data[key].items()
                            }
                            return
                        total = sum(float(v) for v in vals)
                        if total > 0:
                            tbl = {
                                str(k).lower(): math.log10(float(v) / total)
                                for k, v in data[key].items()
                                if float(v) > 0
                            }
                            tbl["__FLOOR__"] = math.log10(0.01 / total)
                            precomputed_4grams = tbl
                            return
                for key in ("words", "wordlist", "tokens", "texts", "corpus"):
                    if key in data:
                        val = data[key]
                        if isinstance(val, list):
                            corpus_texts.append(" ".join(str(x) for x in val))
                            return
                        if isinstance(val, str):
                            corpus_texts.append(val)
                            return
            elif isinstance(data, list):
                corpus_texts.append(" ".join(str(x) for x in data))
        else:
            corpus_texts.append(p.read_text(encoding="utf-8", errors="ignore"))

    def _resolve_and_collect(val: str) -> None:
        p = Path(val)
        if not p.is_absolute():
            if (corpora_dir / p).exists():
                p = corpora_dir / p
            elif (WORK_ROOT / p).exists():
                p = WORK_ROOT / p
            elif (BRAIN_ROOT / p).exists():
                p = BRAIN_ROOT / p
        _collect_from_path(p)

    if isinstance(entry, str):
        _resolve_and_collect(entry)
    elif isinstance(entry, dict):
        for k, v in entry.items():
            if isinstance(v, str) and (
                "path" in k
                or "file" in k
                or "corpus" in k
                or "wordlist" in k
                or "ngram" in k
            ):
                _resolve_and_collect(v)
            elif isinstance(v, list) and all(isinstance(x, str) for x in v):
                if "word" in k or "text" in k:
                    corpus_texts.append(" ".join(v))
                elif "file" in k or "path" in k:
                    for x in v:
                        _resolve_and_collect(x)

    if not precomputed_4grams and not corpus_texts:
        for p in sorted(corpora_dir.iterdir()):
            if p.is_file() and p.name != "corpora_manifest.json" and (
                p.name.lower().startswith(f"{lang_key}_")
                or p.name.lower().startswith(f"{lang_key}.")
                or p.name.lower() == lang_key
            ):
                _collect_from_path(p)

    if precomputed_4grams:
        return precomputed_4grams

    combined = _clean_alpha_stream(" ".join(corpus_texts))
    if len(combined) < 50:
        raise AssertionError(
            f"Corpus for language {language!r} in {corpora_dir} is missing or too small ({len(combined)} chars)"
        )

    counts: Counter[str] = Counter(
        combined[i : i + 4] for i in range(len(combined) - 3)
    )
    total = sum(counts.values())
    floor_logp = math.log10(0.01 / total)
    table: dict[str, float] = {"__FLOOR__": floor_logp}
    for gram, cnt in counts.items():
        table[gram] = math.log10(cnt / total)
    return table


def score_stream_4gram(raw_decoded_stream: str, table: dict[str, float]) -> float:
    stream = _clean_alpha_stream(raw_decoded_stream)
    if len(stream) < 4:
        return -1000.0
    floor = table.get("__FLOOR__", min(table.values()) if table else -8.0)
    total = 0.0
    for i in range(len(stream) - 3):
        total += table.get(stream[i : i + 4], floor)
    return total / (len(stream) - 3)


def run_independent_permutation_control(
    tokens: list[str],
    damaged_indices: list[int],
    key_table: dict[str, Any],
    language: str,
    num_shuffles: int = 200,
    seed: int = 20261214,
) -> dict[str, float]:
    table = load_corpus_4gram_scorer(language)
    _, obs_stream = decode_tokens_independent(tokens, damaged_indices, key_table)
    s_obs = score_stream_4gram(obs_stream, table)

    rng = random.Random(seed)
    family = key_table["cipher_family"]
    null_scores: list[float] = []

    if family in ("monoalphabetic", "homophonic"):
        entries = key_table["entries"]
        keys = sorted(entries.keys())
        vals = [entries[k] for k in keys]
        for _ in range(num_shuffles):
            perm_vals = list(vals)
            rng.shuffle(perm_vals)
            shuffled_kt = {
                **key_table,
                "entries": dict(zip(keys, perm_vals)),
            }
            _, stream = decode_tokens_independent(tokens, damaged_indices, shuffled_kt)
            null_scores.append(score_stream_4gram(stream, table))

    elif family in ("vigenere", "beaufort", "porta"):
        kp = key_table["key_parameters"]
        A = len(kp["alphabet"])
        period = kp["period"]
        for _ in range(num_shuffles):
            rand_shifts = [rng.randrange(A) for _ in range(period)]
            shuffled_kt = {
                **key_table,
                "key_parameters": {**kp, "shifts": rand_shifts},
            }
            _, stream = decode_tokens_independent(tokens, damaged_indices, shuffled_kt)
            null_scores.append(score_stream_4gram(stream, table))

    elif family == "transposition":
        kp = key_table["key_parameters"]
        base_perm = list(kp["permutation"])
        for _ in range(num_shuffles):
            rand_perm = list(base_perm)
            rng.shuffle(rand_perm)
            shuffled_kt = {
                **key_table,
                "key_parameters": {**kp, "permutation": rand_perm},
            }
            _, stream = decode_tokens_independent(tokens, damaged_indices, shuffled_kt)
            null_scores.append(score_stream_4gram(stream, table))
    else:
        raise ValueError(f"Unsupported family: {family}")

    mu_0 = sum(null_scores) / len(null_scores)
    sigma_0 = math.sqrt(
        sum((s - mu_0) ** 2 for s in null_scores) / (len(null_scores) - 1)
    )
    z_score = (s_obs - mu_0) / sigma_0 if sigma_0 > 0 else 0.0
    p_value = (1 + sum(1 for s in null_scores if s >= s_obs)) / (len(null_scores) + 1)
    return {
        "num_shuffles": float(num_shuffles),
        "s_obs": s_obs,
        "mu_0": mu_0,
        "sigma_0": sigma_0,
        "z_score": z_score,
        "p_value": p_value,
    }
