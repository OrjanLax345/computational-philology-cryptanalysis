#!/usr/bin/env python3
"""Standalone, mirror-safe, zero-dependency read-only verifier for Catalogue #12106.

Verifies:
1. Catalogue #12106 (CAW-WBH I.301.8.660 part 2, PDF p. 35; Polish Station 10,
   kpr. Kotowski) is a third witness of targets/oreol1920/no1 (29 May 1920,
   68 groups announced), aligned across 60 shared groups (+1 extra oidebe at #2,
   8 QRM-dropped groups g17..g24).
2. Full 17-hole collation of oreol1920/no1 against p. 35, including the direct
   mechanical resolution g66 = sähichu -> сту (filling ? in Ст[у]дени[ц]а ->
   Студени[ц]а), the 7-letter witness g61 = oravuhi, the g31 = bahore cavalry
   candidate, and 13/13 tie-breaker corroborations of the existing no1 edition.
3. Full bidirectional cross-target key audit between targets/station22no3
   (18 May 1920, I.301.8.646/2 p. 6) and targets/oreol1920 (20-30 May 1920,
   I.301.8.666): 19 exact agreements + 1 resolution (we: н/х -> х) + 1 single-use
   conflict (ga: х vs п), permutation test (N=100,000, seed=42) and exact
   analytical probability (P >= 20/21 = 9.734e-28), attestation splits, and
   cross-application across station22no3/pairs.txt and all 7 oreol1920 dispatches.
4. Optional live read-only parity check against a local git clone (--repo PATH)
   via `git show upstream/main:...`, and optional SHA-256 verification of raw
   archival JPEG p035.jpg (--jpeg PATH or auto-detected relative path). Exits 0
   cleanly even when neither raw JPEGs nor a git clone are present locally.

Attribution: Google Gemini (via Google Antigravity)
License: MIT (see LICENSE)
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import random
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "cat12106_verified.json"


def split_units(group: str) -> list[str]:
    """Split an Oreol cipher group into 2-sign syllables (treating 'ch' as 1 sign)."""
    signs = re.findall(r"ch|.", group.rstrip("?"))
    pairs = ["".join(signs[i : i + 2]) for i in range(0, len(signs), 2)]
    return pairs[:-1] if pairs[-1:] == ["o"] else pairs


def decode_group(group: str, key: dict[str, str], fold_u_umlaut: bool = False) -> str:
    """Decode a cipher group mechanically with the given syllable->Cyrillic table."""
    out: list[str] = []
    for u in split_units(group):
        if u == "oo":
            out.append("-")
        elif u in key:
            out.append(key[u])
        elif fold_u_umlaut and u.replace("u", "ü") in key:
            out.append(key[u.replace("u", "ü")])
        elif fold_u_umlaut and u.replace("ü", "u") in key:
            out.append(key[u.replace("ü", "u")])
        else:
            out.append("?")
    return "".join(out)


def norm_u(token: str) -> str:
    return token.rstrip("?").replace("ü", "u")


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r1, o1 = math.radians(lat1), math.radians(lon1)
    r2, o2 = math.radians(lat2), math.radians(lon2)
    a = (
        math.sin((r2 - r1) / 2.0) ** 2
        + math.cos(r1) * math.cos(r2) * math.sin((o2 - o1) / 2.0) ** 2
    )
    return 6371.0 * 2.0 * math.asin(math.sqrt(a))


def git_show(repo: Path, ref: str, rel_path: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{ref}:{rel_path}"],
        text=True,
        encoding="utf-8",
    )


def verify_repo_parity(data: dict, repo: Path, ref: str) -> None:
    """Verify exact verbatim parity between JSON snapshots and git ref."""
    snaps = data["verbatim_snapshots"]

    r21_raw = git_show(
        repo, ref, "research/hunt_2026-12-22/wbh_a/transcripts/r21.merged.txt"
    )
    r21_live = [
        line
        for line in r21_raw.splitlines()
        if line.strip() and not line.startswith("#")
    ][0].split()
    assert r21_live == snaps["r21_merged_groups"], "r21.merged.txt mismatch"

    for snap_key, rel_path in [
        ("oreol_no1_copies", "targets/oreol1920/no1/copies.tsv"),
        ("oreol_no1_words", "targets/oreol1920/no1/words.tsv"),
        ("oreol_key", "targets/oreol1920/key.tsv"),
        ("station22_key", "targets/station22no3/key.tsv"),
    ]:
        live_rows = list(
            csv.DictReader(io.StringIO(git_show(repo, ref, rel_path)), delimiter="\t")
        )
        assert live_rows == snaps[snap_key], f"Mismatch in {rel_path}"

    live_pairs = []
    for line in git_show(repo, ref, "targets/station22no3/pairs.txt").splitlines():
        if line.strip() and not line.startswith("#"):
            left, right = [p.strip() for p in line.split("|")]
            live_pairs.append({"syllables": left.split(), "red_gloss": right})
    assert live_pairs == snaps["station22_pairs"], "Mismatch in station22no3/pairs.txt"

    print(f"[PASS] Live read-only git parity verified against {ref} (6 upstream files).")


def verify_jpeg(data: dict, jpeg_arg: str | None) -> None:
    """Verify raw archival JPEG SHA-256 if present; skip cleanly if absent."""
    expected = data["archival_witness"]["p035_jpeg"]
    candidates: list[Path] = []
    if jpeg_arg:
        candidates.append(Path(jpeg_arg))
    else:
        candidates.extend([HERE / "p035.jpg", HERE / "pages" / "p035.jpg"])

    found = next((p for p in candidates if p.is_file()), None)
    if found is None:
        if jpeg_arg:
            raise FileNotFoundError(f"Requested JPEG not found: {jpeg_arg}")
        print(
            "[SKIP] Raw archival JPEG p035.jpg not present locally "
            "(mirror-safe mode; expected SHA-256 recorded in JSON)."
        )
        return

    raw = found.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert len(raw) == expected["bytes"], (
        f"p035.jpg size mismatch: {len(raw)} != {expected['bytes']}"
    )
    assert digest == expected["sha256"], (
        f"p035.jpg SHA-256 mismatch: {digest} != {expected['sha256']}"
    )
    print(f"[PASS] Archival JPEG SHA-256 verified ({len(raw)} bytes, {digest[:16]}...).")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only standalone verifier for Catalogue #12106."
    )
    parser.add_argument(
        "--repo",
        default=None,
        help="Optional local git clone path for live `git show` parity checks.",
    )
    parser.add_argument(
        "--ref",
        default="upstream/main",
        help="Git ref for --repo checks (default: upstream/main).",
    )
    parser.add_argument(
        "--jpeg",
        default=None,
        help="Optional path to raw archival p035.jpg for SHA-256 verification.",
    )
    args = parser.parse_args()

    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    snaps = data["verbatim_snapshots"]
    metrics = data["verified_metrics"]

    r21 = snaps["r21_merged_groups"]
    copies = snaps["oreol_no1_copies"]
    words = snaps["oreol_no1_words"]
    oreol_rows = snaps["oreol_key"]
    s22_rows = snaps["station22_key"]
    s22_pairs = snaps["station22_pairs"]

    oreol_key = {r["unit"]: r["primary"] for r in oreol_rows}
    s22_key = {r["syllable"]: r for r in s22_rows}

    # --- 1. Witness alignment & tie-breaker checks ---
    assert len(copies) == 68
    assert len(r21) == 61
    assert r21[1] == "oidebe"

    exact = 0
    noumlaut = 0
    umlaut_diffs = []
    non_umlaut_diffs = []
    tie_b129, tie_b139, tie_qmark, tie_neither = [], [], [], []

    for idx, c in enumerate(copies):
        gnum = idx + 1
        if gnum == 1:
            r_g = r21[0]
        elif 2 <= gnum <= 16:
            r_g = r21[gnum]
        elif 17 <= gnum <= 24:
            continue
        else:
            r_g = r21[gnum - 8]

        ed = c["edition"]
        if r_g == ed:
            exact += 1
            noumlaut += 1
        elif r_g.replace("u", "ü") == ed.replace("u", "ü"):
            noumlaut += 1
            umlaut_diffs.append(gnum)
        else:
            non_umlaut_diffs.append(gnum)

        if c["B129"] != c["B139"]:
            m129 = norm_u(r_g) == norm_u(c["B129"])
            m139 = norm_u(r_g) == norm_u(c["B139"])
            if m129 and not m139:
                tie_b129.append(gnum)
                assert norm_u(ed) == norm_u(c["B129"])
            elif m139 and not m129:
                tie_b139.append(gnum)
                assert norm_u(ed) == norm_u(c["B139"])
            elif m129 and m139:
                tie_qmark.append(gnum)
            else:
                tie_neither.append(gnum)

    assert exact == 39 and noumlaut == 43
    assert len(umlaut_diffs) == 4 and len(non_umlaut_diffs) == 17
    assert len(tie_b129) == 10 and len(tie_b139) == 1 and len(tie_qmark) == 2
    assert len(tie_neither) == 11
    assert metrics["no1_collation"]["exact_matches"] == exact
    assert metrics["no1_collation"]["matches_ignoring_u_umlaut"] == noumlaut
    assert metrics["no1_collation"]["tie_breakers"]["corroborates_B129"] == tie_b129
    assert metrics["no1_collation"]["tie_breakers"]["corroborates_B139"] == tie_b139
    assert metrics["no1_collation"]["tie_breakers"]["clears_B129_doubt_mark"] == tie_qmark

    print(
        f"[PASS] Cat #12106 <-> oreol1920/no1 alignment: {exact}/60 exact "
        f"({100*exact/60:.1f}%), {noumlaut}/60 excl. u/ü ({100*noumlaut/60:.1f}%), "
        f"+1 extra ({r21[1]}), 8 QRM-dropped, 13/13 tie-breakers corroborate edition."
    )

    # --- 2. Mechanical hole checks on oreol1920/no1 ---
    holes = [w for w in words if w["class"] == "hole"]
    sure = [w for w in words if w["class"] == "sure"]
    assert len(holes) == 17 and len(sure) == 16

    # g66 (r21#59): sähichu -> сту resolves ? in Ст[у]дени[ц]а
    assert copies[65]["B129"] == "sähimu?" and copies[65]["B139"] == "sähimu"
    assert decode_group(copies[65]["edition"], oreol_key) == "ст?"
    assert r21[58] == "sähichu"
    assert decode_group(r21[58], oreol_key) == "сту"
    assert words[-1]["output"] == "ст?дениша" and words[-1]["reading"] == "Ст[у]дени[ц]а."

    # g61 (r21#54): 7-letter oravuhi resolves B129 trailing ? as i
    assert copies[60]["B129"] == "oravih?" and copies[60]["B139"] == "oravuh"
    assert r21[53] == "oravuhi"

    # g31 (r21#24): bahore -> ика (cavalry candidate ка[в]ал)
    assert copies[30]["edition"] == "basore" and decode_group("basore", oreol_key) == "иба"
    assert r21[23] == "bahore" and decode_group("bahore", oreol_key) == "ика"

    print(
        "[PASS] oreol1920/no1 17-hole collation verified: g66 sähichu -> сту "
        "(Ст[у]дени[ц]а -> Студени[ц]а), g61 oravuhi, g31 bahore -> ика."
    )

    # --- 3. Bidirectional cross-target key audit (station22no3 <-> oreol1920) ---
    assert len(oreol_key) == 58 and len(s22_key) == 25

    # Rebuild station22no3 key directly from pairs.txt to verify internal consistency
    rebuilt: dict[str, Counter[str]] = defaultdict(Counter)
    total_s22_tokens = 0
    for run in s22_pairs:
        assert len(run["syllables"]) == len(run["red_gloss"])
        total_s22_tokens += len(run["syllables"])
        for syl, ch in zip(run["syllables"], run["red_gloss"]):
            rebuilt[syl][ch] += 1
    assert total_s22_tokens == 59 and len(rebuilt) == 25
    for syl, counts in rebuilt.items():
        expected_letters = "/".join(sorted(counts))
        expected_uses = "/".join(str(counts[k]) for k in sorted(counts))
        assert s22_key[syl]["letter"] == expected_letters
        assert s22_key[syl]["uses"] == expected_uses

    # Attestation splits
    s22_ge2 = sum(1 for r in s22_rows if sum(int(x) for x in r["uses"].split("/")) >= 2)
    s22_1x = sum(1 for r in s22_rows if sum(int(x) for x in r["uses"].split("/")) == 1)
    oreol_ge2 = sum(
        1 for r in oreol_rows if sum(int(m) for m in re.findall(r"\d+", r["gloss_votes"])) >= 2
    )
    oreol_1x = sum(
        1 for r in oreol_rows if sum(int(m) for m in re.findall(r"\d+", r["gloss_votes"])) == 1
    )
    assert (s22_ge2, s22_1x) == (16, 9)
    assert (oreol_ge2, oreol_1x) == (55, 3)

    ov = sorted(set(oreol_key) & set(s22_key))
    s22_only = sorted(set(s22_key) - set(oreol_key))
    assert len(ov) == 21 and s22_only == ["la", "no", "ta", "tu"]

    exact_k, resolved_k, conflict_k = [], [], []
    for u in ov:
        s_lets = s22_key[u]["letter"].split("/")
        if s22_key[u]["letter"] == oreol_key[u]:
            exact_k.append(u)
        elif oreol_key[u] in s_lets:
            resolved_k.append(u)
        else:
            conflict_k.append(u)

    assert len(exact_k) == 19
    assert resolved_k == ["we"]
    assert conflict_k == ["ga"]

    # Cross-application 1: oreol1920/key.tsv applied to station22no3/pairs.txt
    s22_decoded_runs = []
    for run in s22_pairs:
        dec = "".join(oreol_key.get(u, "?") for u in run["syllables"])
        s22_decoded_runs.append((run["red_gloss"], dec))
    assert s22_decoded_runs == [
        ("сообщегде", "сооб?егде"),
        ("дополучить", "допо?учить"),
        ("орех", "ореп"),
        ("вридначрадио", "?ридначрадио"),
        ("одиншесть", "один?есть"),
        ("военком", "?оех?ом"),
        ("петрухин", "петрухин"),
    ]

    # Cross-application 2: ga -> х dual resolution in oreol1920 (no1 & no4)
    key_ga_x = dict(oreol_key, ga="х")
    assert decode_group("gapalu", oreol_key) == "пов"
    assert decode_group("gapalu", key_ga_x) == "хов"  # Моповиче -> Моховиче
    assert decode_group("gabida", oreol_key) == "пои"
    assert decode_group("gabida", key_ga_x) == "хои"  # Глу[х]о[й]

    # Cross-application 3: la -> л and ta -> щ in oreol1920/no4 + a111.tsv
    key_la_ta = dict(oreol_key, la="л", ta="щ")
    assert decode_group("vubula", key_la_ta) == "едл"  # д[л]я in no4 R
    assert decode_group("tavupo", key_la_ta) == "щее"  # требую[щ]ее in no4 Q
    a111_la_hits = [
        h
        for h in snaps["oreol_a111_hits"]
        if "la" in h["A111_units"]
        and h["gloss"][h["A111_units"].index("la")] == "л"
    ]
    assert len(a111_la_hits) == 7

    # Exact permutation test (N=100,000, seed=42) & analytical DP probability
    o_vals = [oreol_key[u] for u in ov]
    s_vals = [s22_key[u]["letter"].split("/") for u in ov]
    rng = random.Random(42)
    perm_n = 100000
    perm_compat_ge = 0
    max_rand = 0
    for _ in range(perm_n):
        sh = o_vals[:]
        rng.shuffle(sh)
        co = sum(1 for o, s in zip(sh, s_vals) if o in s)
        if co >= 20:
            perm_compat_ge += 1
        if co > max_rand:
            max_rand = co
    assert perm_compat_ge == 0 and max_rand == 8

    let_freq = Counter(oreol_key.values())
    p_each = [sum(let_freq[ch] / len(oreol_key) for ch in s) for s in s_vals]
    dp: dict[int, float] = {0: 1.0}
    for p in p_each:
        ndp: dict[int, float] = defaultdict(float)
        for k, prob in dp.items():
            ndp[k] += prob * (1.0 - p)
            ndp[k + 1] += prob * p
        dp = ndp
    p_ge20 = sum(prob for k, prob in dp.items() if k >= 20)
    assert abs(p_ge20 - metrics["cross_target_key_audit"]["analytical_dp"]["p_ge_20_of_21"]) < 1e-32

    # Geographic distance Studenitsa <-> Mokhovichi
    dist_km = haversine_km(54.9077, 27.0289, 54.8774, 27.0505)
    assert abs(round(dist_km, 2) - 3.64) < 1e-9

    print(
        f"[PASS] station22no3 <-> oreol1920 cross-target audit: 19 exact + 1 resolved "
        f"(we: н/х -> х) + 1 conflict (ga: х vs п); perm max={max_rand}/21 "
        f"(p < 1e-5, analytical P={p_ge20:.3e}); Studenitsa-Mokhovichi={dist_km:.2f} km."
    )

    # --- 4. Optional live repo & raw JPEG checks ---
    if args.repo:
        verify_repo_parity(data, Path(args.repo), args.ref)
    verify_jpeg(data, args.jpeg)

    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
