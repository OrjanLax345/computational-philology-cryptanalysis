#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for S.M.S. Posen γα wireless (cat12003).

Reproduces all exact transcriptions, alphabet exclusions, IC/entropy statistics,
positional clustering, and cross-message repeat/suffix families across:
- Target msg 0113 (frame 706, p. 93->94, 1:15 am, wc -> ua, 14 x 4-letter groups)
- Target msg 0227 (frame 708, p. 95, 2:50 am, wc -> ua, 19 x 4-letter groups)
- Context 3-letter γα msgs 0049 (7), 0103 (1), and 0302 (3 visible on p. 96)

MIT License: Copyright (c) 2026 Historical Cryptanalysis Contributors.
"""
from __future__ import annotations

import collections
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

M1_0113 = [
    "oölv", "ügje", "cwls", "üvdl", "svbl", "λcwh", "efäü",
    "üyöb", "ceco", "λptl", "üiäz", "εögp", "üzsj", "öhpw",
]
M2_0227 = [
    "hbäl", "βhzs", "sdλd", "iuxb", "üiγb", "εejd", "vdüg",
    "zöλd", "wtbl", "öhpw", "ljyb", "βhzö", "pixs", "üowe",
    "iüuo", "söλd", "izrε", "zöλd", "buxb",
]
CTX_0049 = ["αiε", "kvü", "kdf", "oür", "dos", "εüz", "koü"]
CTX_0103 = ["his"]
CTX_0302 = ["αis", "kvh", "koe"]

ALL_ORDERED = (
    [("0113", 706, "target_4letter", i, g) for i, g in enumerate(M1_0113, 1)]
    + [("0227", 708, "target_4letter", i, g) for i, g in enumerate(M2_0227, 1)]
    + [("0049", 706, "context_3letter", i, g) for i, g in enumerate(CTX_0049, 1)]
    + [("0103", 706, "context_3letter", i, g) for i, g in enumerate(CTX_0103, 1)]
    + [("0302", 708, "context_3letter", i, g) for i, g in enumerate(CTX_0302, 1)]
)


def calc_ic(seq: str) -> float:
    n = len(seq)
    c = collections.Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def main() -> int:
    all4 = M1_0113 + M2_0227
    all3 = CTX_0049 + CTX_0103 + CTX_0302
    assert len(M1_0113) == 14 and all(len(g) == 4 for g in M1_0113)
    assert len(M2_0227) == 19 and all(len(g) == 4 for g in M2_0227)
    assert len(all3) == 11 and all(len(g) == 3 for g in all3)

    # TSV parity
    with (HERE / "cat12003_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 44
    for r, (mid, frm, role, gidx, raw) in zip(rows, ALL_ORDERED):
        assert r["msg_id"] == mid
        assert int(r["frame"]) == frm
        assert r["role"] == role
        assert int(r["group_idx"]) == gidx
        assert r["raw_ink_group"] == raw
        assert int(r["group_len"]) == len(raw)

    chars4 = "".join(all4)
    cnt4 = collections.Counter(chars4)
    ic4 = calc_ic(chars4)
    ent4 = -sum((v / len(chars4)) * math.log2(v / len(chars4)) for v in cnt4.values())
    ref34 = set("abcdefghijklmnopqrstuvwxyzäöüαβγελ")
    miss4 = sorted(ref34 - set(cnt4.keys()))
    assert len(cnt4) == 28
    assert miss4 == ["a", "k", "m", "n", "q", "α"]
    p_miss4 = (28 / 34) ** len(chars4)

    chars_union = chars4 + "".join(all3)
    cnt_union = collections.Counter(chars_union)
    miss_union = sorted(ref34 - set(cnt_union.keys()))
    assert len(cnt_union) == 30
    assert miss_union == ["a", "m", "n", "q"]
    p_miss_union = (30 / 34) ** len(chars_union)

    # Exact repeats & suffix/prefix families
    exact_reps = {k: v for k, v in collections.Counter(all4).items() if v > 1}
    assert exact_reps == {"öhpw": 2, "zöλd": 2}
    assert "öhpw" in M1_0113 and "öhpw" in M2_0227
    assert M2_0227.count("zöλd") == 2
    assert sum(1 for g in M2_0227 if g.endswith("λd")) == 4
    assert sum(1 for g in M2_0227 if g.endswith("öλd")) == 3
    assert sum(1 for g in M2_0227 if g.endswith("uxb")) == 2
    assert sum(1 for g in M2_0227 if g.startswith("βhz")) == 2
    assert sum(1 for g in all4 if g.endswith("bl")) == 2

    # Positional IC & clustering
    pos0_ic = calc_ic("".join(g[0] for g in all4))
    pos3_ic = calc_ic("".join(g[3] for g in all4))
    pos0_ue = sum(1 for g in all4 if g[0] == "ü")
    pos0_ue_m1 = sum(1 for g in M1_0113 if g[0] == "ü")
    pos3_dbl = sum(1 for g in all4 if g[3] in {"d", "b", "l"})
    assert pos0_ue == 7 and pos0_ue_m1 == 5 and pos3_dbl == 15

    # JSON parity
    vj = json.loads((HERE / "cat12003_verified.json").read_text(encoding="utf-8"))
    st = vj["statistics_4letter"]
    assert vj["verdict"] == "TRAFFIC_CARD_ONLY"
    assert st["total_groups"] == 33
    assert st["unique_groups"] == 31
    assert st["distinct_symbols"] == 28
    assert st["missing_from_34_symbol_set"] == miss4
    assert st["union_missing_from_34_symbol_set"] == miss_union
    assert abs(st["ic"] - round(ic4, 5)) < 1e-5
    assert abs(st["entropy_bits_per_char"] - round(ent4, 4)) < 1e-4

    print("REPLAY OK: cat12003 (S.M.S. Posen, 5 Nov 1916, T1022 roll 411 frames 706 & 708)")
    print(f"  4-LETTER     : 33 groups (14 in 0113 + 19 in 0227), 31 unique, 132 chars, 28 symbols")
    print(f"  IC / ENTROPY : IC={ic4:.5f} (m1={calc_ic(''.join(M1_0113)):.5f}, m2={calc_ic(''.join(M2_0227)):.5f}), H={ent4:.4f} bits")
    print(f"  ABSENT SYMS  : 4-letter missing {miss4} (p={p_miss4:.2e}); union missing {miss_union} (p={p_miss_union:.2e})")
    print(f"  REPEATS      : {exact_reps} (öhpw spans 0113 #14 & 0227 #10)")
    print(f"  CLUSTERS     : m2 -λd=4/19, -öλd=3/19, -uxb=2/19, βhz-=2/19; pos0 IC={pos0_ic:.4f} (ü=7/33), pos3 IC={pos3_ic:.4f} (d/b/l=15/33)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
