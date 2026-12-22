#!/usr/bin/env python3
"""Standalone MIT replay script for Catalogue #11826 (UNM FAPECFT item 5842, pp. 47-48).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def build_key() -> dict[str, str]:
    return {f"{(i % 3) + 1}{(i // 3) + 1}": chr(65 + i) for i in range(26)}


def index_of_coincidence(seq: list[str]) -> float:
    c = Counter(seq)
    n = len(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def main() -> int:
    data = json.loads((HERE / "cat11826_verified.json").read_text(encoding="utf-8"))
    key = build_key()
    assert key == data["cipher_system"]["key_table"], "Key table mismatch"
    assert len(key) == 26 and len(set(key.values())) == 26, "Key not bijective"

    slip_map = {(s["form"], s["global_idx"]): s for s in data["slips"]}
    all_raw: list[str] = []
    tot_exact = 0
    tot_incl_stop = 0

    for form_id in ("A", "B"):
        fobj = data["forms"][form_id]
        raw = [tok for ln in fobj["raw_lines"] for tok in ln]
        assert len(raw) == fobj["token_count"], f"Token count mismatch in {form_id}"
        all_raw.extend(raw)

        strict = "".join(key.get(t, f"[{t}]") for t in raw)
        assert strict == fobj["strict_decoded"], f"Strict decode mismatch in {form_id}"

        norm = "".join(
            key.get(slip_map[(form_id, i)]["expected_code"] if (form_id, i) in slip_map else t, f"[{t}]")
            for i, t in enumerate(raw)
        )
        assert norm == fobj["normalized_decoded"], f"Normalized decode mismatch in {form_id}"

        exact = sum(1 for i in range(len(raw)) if (form_id, i) not in slip_map)
        incl = sum(
            1 for i in range(len(raw))
            if (form_id, i) not in slip_map or slip_map[(form_id, i)]["category"] == "stop_marker"
        )
        assert exact == fobj["strict_exact_tokens"]
        assert incl == fobj["strict_incl_stop_tokens"]
        tot_exact += exact
        tot_incl_stop += incl
        ic = index_of_coincidence(raw)
        print(f"Form {form_id} (fol. {fobj['folio']}): {len(raw)} tokens, IC={ic:.4f}, strict={exact}/{len(raw)} ({100*exact/len(raw):.1f}%), incl_stop={incl}/{len(raw)} ({100*incl/len(raw):.1f}%)")
        print(f"  STRICT: {strict}")
        print(f"  NORM  : {norm}")

    ic_all = index_of_coincidence(all_raw)
    print(f"COMBINED: {len(all_raw)} tokens, IC={ic_all:.4f}, strict={tot_exact}/{len(all_raw)} ({100*tot_exact/len(all_raw):.1f}%), incl_stop={tot_incl_stop}/{len(all_raw)} ({100*tot_incl_stop/len(all_raw):.1f}%)")
    print("REPLAY_OK: 3x9 column-major A-Z key deterministically reproduces both forms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
