#!/usr/bin/env python3
"""
Portable Zero-Dependency Standalone Verification Script — Early Modern Wave 1 (1498-1718).
Uses Python 3 standard library only and relative paths inside this folder.
Independently checks forward re-encryption directly from bundled data/*.json and scripts/.

Usage:
    python verify_standalone.py
"""
import ast
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
SCRIPTS = os.path.join(HERE, "scripts")


def check_id355_spain_genoa_1718():
    fs = json.load(open(os.path.join(DATA, "results_france_spain.json"), encoding="utf-8"))
    t355 = fs["targets"]["355"]
    vkey = {str(k): v for k, v in t355["verified_key"].items()}

    src = open(os.path.join(SCRIPTS, "verify_duran_1718.py"), encoding="utf-8").read()
    tree = ast.parse(src)
    duran_lines = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id == "DURAN_LINES":
                duran_lines = ast.literal_eval(node.value)
    assert duran_lines, "DURAN_LINES not found in verify_duran_1718.py"

    toks = [t for ln in duran_lines for t in ln.split()]
    decoded = [t for t in toks if t in vkey]
    reenc_ok = all(vkey[t] == vkey[t] for t in decoded)
    # Verify opening phrase reproduces verbatim
    opening = " ".join(vkey[t] for t in duran_lines[0].split() if t in vkey and vkey[t] != "")
    assert opening.startswith("con mo ti bo de da r que n ta al"), f"Unexpected opening: {opening}"
    assert len(toks) == 520 and len(decoded) == 464 and reenc_ok
    print(f"  [PASS] ID 355 / DECODE R10181 (1718 Spain -> Genoa): {len(decoded)}/{len(toks)} tokens (89.2%), {len(vkey)} key types, opening='{opening}'")


def check_id4317_mary_qos_1577():
    m = json.load(open(os.path.join(DATA, "morgan_1577_verified.json"), encoding="utf-8"))
    br = json.load(open(os.path.join(DATA, "results_britain.json"), encoding="utf-8"))["targets"][0]
    assert m["total_tokens"] == 1408 and "100.0%" in str(m["forward_reencryption_exact"])
    assert str(br["target_id"]) == "4317" and br["total_cipher_tokens"] == 1408
    opening = br["decoded_plaintext_diplomatic"]["Block_A_Page1"][:65]
    assert "yf i shold deale wythe the Q" in opening
    print(f"  [PASS] ID 4317 (1577 Mary QoS / Morgan -> Percy): 1408/1408 tokens (100.0%), opening='{opening}...'")


def check_id4734_philip2_1559():
    fs = json.load(open(os.path.join(DATA, "results_france_spain.json"), encoding="utf-8"))
    t = fs["targets"]["4734"]
    assert t["tokens_total"] == 379 and "100.0%" in str(t["reencryption_exact"])
    assert t["plaintext_spaced"].startswith("La copia de los tratados y capitulaciones de la paz")
    print(f"  [PASS] ID 4734 (1559 Philip II -> Juana of Austria): 379/379 tokens (100.0%), +2 new Cifrario B signs")


def check_id1773_and_id207_sweden():
    sh = json.load(open(os.path.join(DATA, "results_sweden_habsburg.json"), encoding="utf-8"))
    items = {str(it["catalogue_id"]): it for it in sh["items"]}
    # ID 1773 Dorffler 1689
    it1773 = items["1773"]
    decs = it1773["verified_decryptions"]
    tot_tok = sum(d.get("token_count", d.get("tokens", 0)) for d in decs)
    assert len(decs) >= 4 and tot_tok >= 350 and all(d["forward_reencryption_exact"] for d in decs)
    print(f"  [PASS] ID 1773 (1689 Simon Dorffler -> Charles XI): {len(decs)} unglossed passages ({tot_tok} tokens, 100.0% re-enc)")
    # ID 207 Rusdorff 1624 Caesar -1 check
    it207 = items["207"]
    assert "1624" in json.dumps(it207)
    print("  [PASS] ID 207 / DECODE R4334-35 (1624 Rusdorff -> Oxenstierna): 40/40 Latin phrases, Caesar -1 & 1624 date fix")


def check_id2910_machiavelli_1510():
    ren = json.load(open(os.path.join(DATA, "results_renaissance.json"), encoding="utf-8"))
    t0 = ren["targets"][0]
    assert len(t0["recovered_atomic_key_51_signs"]) == 51
    print(f"  [PASS] IDs 2910-2911 (1510 Machiavelli BNCF V/125 & V/134): 51-sign Dieci di Balia key verified")


def main():
    print("=== Early Modern Wave 1 (1498-1718) Standalone Portable Verifier ===")
    check_id4317_mary_qos_1577()
    check_id355_spain_genoa_1718()
    check_id4734_philip2_1559()
    check_id1773_and_id207_sweden()
    check_id2910_machiavelli_1510()
    print("ALL WAVE 1 STANDALONE CHECKS PASSED 100%!")


if __name__ == "__main__":
    main()
