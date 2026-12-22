#!/usr/bin/env python3
"""Standalone MIT replay script for catalogue 11828 (Clave Relaciones: BURLA -> LUCIR).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent

P18_LINES = [
    ("burlaburlaburlaburlaburlaburla", "suplicoleinformarmefechasaldra", "dvarvgddcvqumdnuczcaohwicueqdb"),
    ("burlaburlaburlaburlaburlaburl",  "primernumerorevistadequehabla",  "tcgtrstctrsdkceeguigoxccjuidi"),
    ("aburlaburlaburlaburlaburlaburl", "sucartaprimerojunioyarreglosha", "cihodwuwkonocmplqrmbbscjmicgwi"),
    ("aburlaburlaburlaburlaburlaburl", "yahechoconsudirectordebiendous", "zumjjjchmwcijgdrgymdgoigcphdch"),
    ("aburlaburlaburlaburlab",         "tedusarclaverelaciones",         "wojchbshdieocjrbgrmwrd"),
]
EXPECTED_P20 = (
    "PRIMERNUMEROREVISTASALDRAAGOSTOVEINTEAYUDAOTORGADACINCOMILPESETASY"
    "COMPRARLEMILEJEMPLARESMENSUALESADOSPESETASCADAUNOPORUNANOMICARTAQU"
    "INCEACTUALCONDETALLESENCAMINO"
)


def load_tsv(name: str) -> list[dict[str, str]]:
    lines = [
        ln for ln in (BASE / name).read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def ic(s: str) -> float:
    n = len(s)
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def replay() -> dict:
    arows = load_tsv("alphabet_11828.tsv")
    arows.sort(key=lambda r: int(r["idx"]))
    alpha = "".join(r["letter"] for r in arows)
    assert len(alpha) == 26 and len(set(alpha)) == 26
    idx = {ch: i for i, ch in enumerate(alpha)}

    # 1. Re-encrypt p18 (BURLA)
    K18 = "".join(k for k, _, _ in P18_LINES).upper()
    P18 = "".join(p for _, p, _ in P18_LINES).upper()
    C18 = "".join(c for _, _, c in P18_LINES).upper()
    re18 = "".join(alpha[(idx[p] + idx[k]) % 26] for k, p in zip(K18, P18))
    p18_matches = sum(a == b for a, b in zip(re18, C18))

    # 2. Decrypt p20 (LUCIR) from alignment_11828.tsv
    align = load_tsv("alignment_11828.tsv")
    C20 = "".join(r["cipher_group"] for r in align)
    K20 = "".join(r["key_group"] for r in align)
    P20_check = "".join(r["strict_plain_group"] for r in align)
    P20 = "".join(alpha[(idx[c] - idx[k]) % 26] for c, k in zip(C20, K20))
    assert P20 == P20_check, "alignment_11828.tsv strict_plain_group drift!"

    p20_matches = sum(a == b for a, b in zip(P20, EXPECTED_P20))
    ic_p1 = round(ic(C20), 4)
    ic_p5_cols = [round(ic(C20[i::5]), 4) for i in range(5)]

    return {
        "alphabet": alpha,
        "p18_length": len(C18),
        "p18_exact_reenc": p18_matches,
        "p18_exact_pct": round(100.0 * p18_matches / len(C18), 1),
        "p20_groups": len(align),
        "p20_length": len(C20),
        "p20_exact_letters": p20_matches,
        "p20_exact_pct": round(100.0 * p20_matches / len(C20), 1),
        "p20_clerk_slips": len(C20) - p20_matches,
        "p20_ic_period1": ic_p1,
        "p20_ic_period5_mean": round(sum(ic_p5_cols) / 5, 4),
        "p20_ic_period5_cols": ic_p5_cols,
        "p20_ciphertext_raw": C20,
        "p20_plaintext_strict": P20,
    }


def main() -> int:
    res = replay()
    print(f"REPLAY_11828: alpha={res['alphabet']}")
    print(f"  p18 (BURLA/UNO): {res['p18_exact_reenc']}/{res['p18_length']} ({res['p18_exact_pct']}%)")
    print(f"  p20 (LUCIR/DOCE): {res['p20_exact_letters']}/{res['p20_length']} ({res['p20_exact_pct']}%, {res['p20_clerk_slips']} clerk slips)")
    print(f"  STRICT_PLAIN: {res['p20_plaintext_strict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
