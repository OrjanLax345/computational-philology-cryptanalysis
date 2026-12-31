Thank you for merging the decoding into `targets/lutovinov1921no370`. Below is the standalone stdlib-only script for our three 5,000-trial controls (`order_perm`, `sub_perm`, `stream_perm`, run both unshifted and with `stray_figure_at=802`), written as a drop-in `targets/lutovinov1921no370/controls.py` that reads `key.json`, `key.tsv`, and `transcription.txt` from its own folder and builds the disjoint Russian 3-gram model from `../swet1921/texts/*/ru.txt` (MIT licensed, zero external dependencies, strictly read-only).

### Reproduced output on current `main` (`python -W error -B targets/lutovinov1921no370/controls.py`)

*(Note: `targets/swet1921/texts` has grown from 124 to 127 disjoint texts on `main` since the issue was filed, shifting the null means slightly while keeping all controls at `0/5000` exceedances.)*

```text
Disjoint Russian 3-gram LM: 127 docs, 53689 chars, 5921 unique 3-grams
=== lutovinov1921no370 (Order 015, unshifted) (n=901, w=23, trials=5000, seed=20261229) ===
  order_perm : real=-8.6367 vs null=-10.2103 +/- 0.1251, z=+12.58, exc=0/5000 (p <= 0.000200)
  sub_perm   : real=-8.6367 vs null=-10.1307 +/- 0.2385, z=+6.27, exc=0/5000 (p <= 0.000200)
  stream_perm: real=-8.6367 vs null=-10.2108 +/- 0.1246, z=+12.63, exc=0/5000 (p <= 0.000200)
=== lutovinov1921no370 (Order 015, stray_figure_at=802) (n=901, w=23, trials=5000, seed=20261229) ===
  order_perm : real=-8.4808 vs null=-10.2107 +/- 0.1256, z=+13.77, exc=0/5000 (p <= 0.000200)
  sub_perm   : real=-8.4808 vs null=-10.1315 +/- 0.2617, z=+6.31, exc=0/5000 (p <= 0.000200)
  stream_perm: real=-8.4808 vs null=-10.2115 +/- 0.1252, z=+13.83, exc=0/5000 (p <= 0.000200)
```

<details>
<summary><code>targets/lutovinov1921no370/controls.py</code> (MIT, stdlib-only)</summary>

```python
#!/usr/bin/env python3
"""Three permutation controls for Lutovinov to Chicherin, no. 370 (SWET, catalogue 6539).

Drop-in control script for targets/lutovinov1921no370/controls.py inside dbourdeau/cyphersolver.
Reads key.json, key.tsv, and transcription.txt from its own directory and builds a disjoint
Russian character 3-gram language model from ../swet1921/texts/*/ru.txt (which contains none
of the Lutovinov texts).

Runs three 5,000-trial Monte Carlo controls (fixed seed 20261229) both without the stray-figure
skip at index 802 and with the stray-figure skip at index 802:
  1. Order permutation control: shuffle the 23-column transposition order.
  2. Substitution-table permutation control: shuffle the 100 two-digit table values.
  3. Payload digit-stream permutation control: shuffle known payload digits (keeping '?' fixed).

Standard library only; strictly read-only.

License: MIT
Copyright (c) 2026 Vincent Johansson, assisted by Google Gemini (via Google Antigravity)
"""

from __future__ import annotations

from collections import Counter
import json
import math
import pathlib
import random
import sys

VALID_RU = set("абвгдежзийклмнопрстуфхцчшщъыьэюя")
ALPHA = 0.05
ALPHABET_V3 = 30 ** 3
TRIALS = 5000
SEED = 20261229


def load_target(target_dir: pathlib.Path) -> tuple[dict, dict[str, str], str]:
    meta = json.loads((target_dir / "key.json").read_text(encoding="utf-8"))
    sub: dict[str, str] = {}
    for line in (target_dir / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 2 and parts[0].strip():
            sub[parts[0].strip()] = parts[1].strip()

    groups = [
        g
        for line in (target_dir / "transcription.txt").read_text(encoding="utf-8").splitlines()
        if line and line[0] != "#"
        for g in line.split()
    ]
    gaps = meta.get("groups_missing_before", {})
    counters = set(meta.get("counters", []))
    body: list[str] = []
    for i, g in enumerate(groups):
        body += ["?????"] * int(gaps.get(str(i), 0))
        if i and i not in counters:
            body.append("".join(c if c.isdigit() else "?" for c in g).ljust(5, "?"))
    late = {len(body) - 3, len(body) - 2}
    stream = "".join(
        g[:2] + g[3:] if i < 10 else g
        for i, g in enumerate(body)
        if i not in late
    )
    filler = int(meta.get("filler", 0))
    if filler:
        stream = stream[:-filler]
    return meta, sub, stream


def build_disjoint_trigram_lm(swet_texts_dir: pathlib.Path) -> tuple[dict[str, float], float, int, int]:
    ru_files = sorted(swet_texts_dir.rglob("ru.txt"))
    if not ru_files:
        raise FileNotFoundError(f"No disjoint Russian reference texts found under {swet_texts_dir}")
    counts: Counter[str] = Counter()
    total_tri = 0
    total_chars = 0
    docs = 0
    for path in ru_files:
        raw = path.read_text(encoding="utf-8").lower().replace("ё", "е").replace("й", "и")
        cleaned = "".join(ch for ch in raw if ch in VALID_RU)
        if len(cleaned) >= 20:
            docs += 1
            total_chars += len(cleaned)
            for i in range(len(cleaned) - 2):
                counts[cleaned[i : i + 3]] += 1
                total_tri += 1
    denom = total_tri + ALPHA * ALPHABET_V3
    floor_log = math.log(ALPHA / denom)
    tri_log = {tg: math.log((cnt + ALPHA) / denom) for tg, cnt in counts.items()}
    return tri_log, floor_log, docs, total_chars


def score_ru(text: str, tri_log: dict[str, float], floor_log: float) -> float:
    letters: list[str] = []
    penalties = 0
    for ch in text.lower().replace("ё", "е").replace("й", "и"):
        if ch in VALID_RU:
            letters.append(ch)
        elif ch in (".", '"'):
            continue
        else:
            penalties += 1
    clean = "".join(letters)
    if len(clean) < 3:
        return floor_log
    total = sum(tri_log.get(clean[i : i + 3], floor_log) for i in range(len(clean) - 2))
    total += penalties * (floor_log - 1.0)
    return total / (len(clean) - 2 + penalties)


def decode_grid(
    stream: str,
    order: list[int],
    sub: dict[str, str],
    stray_figure_at: int | None = None,
) -> str:
    n = len(stream)
    w = len(order)
    row = ["?"] * n
    at = 0
    for col in order:
        for i in range(col, n, w):
            row[i] = stream[at]
            at += 1
    out: list[str] = []
    i = 0
    while i < n:
        if stray_figure_at is not None and i == stray_figure_at:
            i += 1
            continue
        if i + 1 < n:
            pair = row[i] + row[i + 1]
            out.append(sub.get(pair, "?") if "?" not in pair else "?")
        i += 2
    return "".join(out)


def summarize(real_sc: float, null_scores: list[float]) -> dict[str, float | int]:
    trials = len(null_scores)
    mean = sum(null_scores) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / trials)
    z = (real_sc - mean) / sd
    exc = sum(1 for x in null_scores if x >= real_sc)
    return {
        "real": round(real_sc, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "z": round(z, 2),
        "exceedances": exc,
        "p_upper": round((exc + 1) / (trials + 1), 6),
    }


def run_controls(
    label: str,
    stream: str,
    order: list[int],
    sub: dict[str, str],
    tri_log: dict[str, float],
    floor_log: float,
    stray_figure_at: int | None = None,
    trials: int = TRIALS,
    seed: int = SEED,
) -> dict[str, dict[str, float | int]]:
    rng = random.Random(seed)
    real_sc = score_ru(decode_grid(stream, order, sub, stray_figure_at), tri_log, floor_log)

    ord_scores: list[float] = []
    for _ in range(trials):
        p_rand = list(order)
        rng.shuffle(p_rand)
        ord_scores.append(score_ru(decode_grid(stream, p_rand, sub, stray_figure_at), tri_log, floor_log))

    keys100 = sorted(sub.keys())
    vals100 = [sub[k] for k in keys100]
    sub_scores: list[float] = []
    for _ in range(trials):
        v_rand = list(vals100)
        rng.shuffle(v_rand)
        s_rand = dict(zip(keys100, v_rand))
        sub_scores.append(score_ru(decode_grid(stream, order, s_rand, stray_figure_at), tri_log, floor_log))

    known_pos = [i for i, ch in enumerate(stream) if ch != "?"]
    known_vals = [stream[i] for i in known_pos]
    str_scores: list[float] = []
    for _ in range(trials):
        kv = list(known_vals)
        rng.shuffle(kv)
        arr = list(stream)
        for idx, ch in zip(known_pos, kv):
            arr[idx] = ch
        str_scores.append(score_ru(decode_grid("".join(arr), order, sub, stray_figure_at), tri_log, floor_log))

    res = {
        "order_perm": summarize(real_sc, ord_scores),
        "sub_perm": summarize(real_sc, sub_scores),
        "stream_perm": summarize(real_sc, str_scores),
    }
    print(f"=== {label} (n={len(stream)}, w={len(order)}, trials={trials}, seed={seed}) ===")
    for name, stats in res.items():
        print(
            f"  {name:11s}: real={stats['real']:.4f} vs null={stats['null_mean']:.4f} "
            f"+/- {stats['null_sd']:.4f}, z={stats['z']:+.2f}, "
            f"exc={stats['exceedances']}/{trials} (p <= {stats['p_upper']:.6f})"
        )
    return res


def main() -> int:
    target_dir = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
    swet_texts_dir = (
        pathlib.Path(sys.argv[2]).resolve()
        if len(sys.argv) > 2
        else target_dir.parent / "swet1921" / "texts"
    )
    meta, sub, stream = load_target(target_dir)
    tri_log, floor_log, docs, chars = build_disjoint_trigram_lm(swet_texts_dir)
    print(f"Disjoint Russian 3-gram LM: {docs} docs, {chars} chars, {len(tri_log)} unique 3-grams")
    run_controls(
        f"lutovinov1921no370 (Order {meta['order_code']}, unshifted)",
        stream,
        list(meta["order"]),
        sub,
        tri_log,
        floor_log,
        stray_figure_at=None,
    )
    if meta.get("stray_figure_at") is not None:
        run_controls(
            f"lutovinov1921no370 (Order {meta['order_code']}, stray_figure_at={meta['stray_figure_at']})",
            stream,
            list(meta["order"]),
            sub,
            tri_log,
            floor_log,
            stray_figure_at=int(meta["stray_figure_at"]),
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

</details>

*Prepared by Vincent Johansson, assisted by Google Gemini (via Google Antigravity).*
