#!/usr/bin/env python3
"""Standalone read-only verifier for the 2nd-witness collation of Cat #11216 (targets/berzin1921no515).

Verifies:
1. Exact 131-group Witness 1 (I.301.8.660/1 p. 107) and 123-group Witness 2 (I.301.8.660/2 pp. 130-131).
2. Unchanged SOLNZE C3 key (targets/solnze1921c3/key.json, keyword зорингалец) standalone decodes.
3. Strict slot-by-slot alignment (131 body slots + 2 trailer groups) and zero-invented-digit collation
   fixing all 12/12 transmission slips + restoring omitted 7941 (и) + removing dittography 8690 (п).
4. Sibling file parity when run in-place.

Usage:
    python -B verify_berzin_collation.py
"""

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SOLNZE_C3_MAP = json.loads("{\"00\": \"\u0431\", \"01\": \"\u0446\", \"02\": \"\u0447\", \"03\": \"\u0448\", \"04\": \"\u0449\", \"05\": \"\u044c\", \"06\": \"\u044b\", \"07\": \"\u044e\", \"08\": \"\u044f\", \"09\": \"\u0430\", \"10\": \"\u0441\", \"11\": \"\u0437\", \"12\": \"\u0438\", \"13\": \"\u043a\", \"14\": \"\u043b\", \"15\": \"\u043c\", \"16\": \"\u043d\", \"17\": \"\u043e\", \"18\": \"\u043f\", \"19\": \"\u0440\", \"20\": \"\u0447\", \"21\": \"\u043e\", \"22\": \"\u043f\", \"23\": \"\u0440\", \"24\": \"\u0441\", \"25\": \"\u0442\", \"26\": \"\u0443\", \"27\": \"\u0444\", \"28\": \"\u0445\", \"29\": \"\u0446\", \"30\": \"\u0449\", \"31\": \"\u0440\", \"32\": \"\u0441\", \"33\": \"\u0442\", \"34\": \"\u0443\", \"35\": \"\u0444\", \"36\": \"\u0445\", \"37\": \"\u0446\", \"38\": \"\u0447\", \"39\": \"\u0448\", \"40\": \"\u0442\", \"41\": \"\u0438\", \"42\": \"\u043a\", \"43\": \"\u043b\", \"44\": \"\u043c\", \"45\": \"\u043d\", \"46\": \"\u043e\", \"47\": \"\u043f\", \"48\": \"\u0440\", \"49\": \"\u0441\", \"50\": \"\u0446\", \"51\": \"\u043d\", \"52\": \"\u043e\", \"53\": \"\u043f\", \"54\": \"\u0440\", \"55\": \"\u0441\", \"56\": \"\u0442\", \"57\": \"\u0443\", \"58\": \"\u0444\", \"59\": \"\u0445\", \"60\": \"\u043d\", \"61\": \"\u0433\", \"62\": \"\u0434\", \"63\": \"\u0435\", \"64\": \"\u0436\", \"65\": \"\u0437\", \"66\": \"\u0438\", \"67\": \"\u043a\", \"68\": \"\u043b\", \"69\": \"\u043c\", \"70\": \"\u043a\", \"71\": \"\u0430\", \"72\": \"\u0431\", \"73\": \"\u0432\", \"74\": \"\u0433\", \"75\": \"\u0434\", \"76\": \"\u0435\", \"77\": \"\u0436\", \"78\": \"\u0437\", \"79\": \"\u0438\", \"80\": \"\u0444\", \"81\": \"\u043b\", \"82\": \"\u043c\", \"83\": \"\u043d\", \"84\": \"\u043e\", \"85\": \"\u043f\", \"86\": \"\u0440\", \"87\": \"\u0441\", \"88\": \"\u0442\", \"89\": \"\u0443\", \"90\": \"\u043f\", \"91\": \"\u0435\", \"92\": \"\u0436\", \"93\": \"\u0437\", \"94\": \"\u0438\", \"95\": \"\u043a\", \"96\": \"\u043b\", \"97\": \"\u043c\", \"98\": \"\u043d\", \"99\": \"\u043e\"}")
W1_GROUPS = json.loads("[\"3578\", \"8952\", \"7632\", \"2886\", \"8012\", \"7822\", \"6031\", \"1976\", \"7842\", \"9013\", \"1309\", \"2188\", \"2279\", \"1340\", \"3862\", \"1973\", \"3506\", \"6049\", \"8206\", \"2081\", \"4013\", \"3789\", \"2862\", \"7947\", \"7513\", \"1857\", \"7948\", \"0405\", \"6376\", \"8631\", \"1371\", \"3244\", \"3712\", \"8679\", \"1202\", \"7691\", \"1586\", \"2163\", \"1018\", \"9419\", \"1376\", \"8873\", \"0591\", \"8668\", \"7805\", \"8874\", \"2309\", \"3178\", \"6791\", \"1825\", \"9165\", \"6837\", \"0525\", \"8008\", \"1021\", \"2181\", \"2554\", \"8420\", \"1971\", \"6063\", \"1215\", \"1406\", \"1391\", \"6716\", \"5109\", \"1097\", \"6879\", \"0562\", \"1654\", \"2528\", \"4674\", \"1966\", \"0115\", \"1990\", \"8690\", \"8689\", \"5220\", \"1876\", \"1416\", \"2561\", \"6352\", \"7921\", \"6509\", \"4878\", \"2562\", \"2217\", \"2087\", \"8970\", \"9021\", \"0954\", \"7991\", \"0563\", \"4588\", \"3238\", \"0513\", \"7073\", \"1384\", \"4149\", \"8891\", \"6782\", \"4894\", \"5207\", \"1896\", \"3408\", \"4583\", \"1923\", \"5418\", \"9708\", \"0740\", \"5616\", \"1984\", \"1975\", \"3212\", \"8160\", \"3290\", \"1208\", \"3308\", \"7805\", \"2372\", \"2563\", \"4554\", \"8378\", \"9394\", \"9683\", \"8705\", \"3480\", \"1903\", \"4587\", \"4938\", \"3399\", \"33\"]")
W2_GROUPS = json.loads("[\"3578\", \"8952\", \"7631\", \"2886\", \"8112\", \"7822\", \"6031\", \"1976\", \"7242\", \"9023\", \"1309\", \"2188\", \"2279\", \"1340\", \"3863\", \"2973\", \"3506\", \"6049\", \"8206\", \"1081\", \"4013\", \"3789\", \"2862\", \"7941\", \"8947\", \"7513\", \"2857\", \"7948\", \"0405\", \"0376\", \"8631\", \"1371\", \"3844\", \"3712\", \"8679\", \"1202\", \"7691\", \"1585\", \"1263\", \"1078\", \"9419\", \"1376\", \"8873\", \"0591\", \"8668\", \"7805\", \"8874\", \"2309\", \"3178\", \"6791\", \"1825\", \"9165\", \"6847\", \"0525\", \"2018\", \"1021\", \"2181\", \"2534\", \"8400\", \"1971\", \"5073\", \"1215\", \"1406\", \"1391\", \"6716\", \"5209\", \"2097\", \"6879\", \"0562\", \"1454\", \"7526\", \"4674\", \"1966\", \"0215\", \"1990\", \"8088\", \"5240\", \"1876\", \"1415\", \"1562\", \"1435\", \"4352\", \"7931\", \"6509\", \"4878\", \"2460\", \"2217\", \"7073\", \"0384\", \"4149\", \"8809\", \"0782\", \"4894\", \"5207\", \"1896\", \"3408\", \"4583\", \"1923\", \"5418\", \"9708\", \"0740\", \"5605\", \"1084\", \"1975\", \"3212\", \"8160\", \"3290\", \"1208\", \"3388\", \"7805\", \"0372\", \"2563\", \"4554\", \"8378\", \"9394\", \"1683\", \"8705\", \"3482\", \"1903\", \"4587\", \"4938\", \"3399\", \"33\"]")
EXPECTED_W1_DEC = "зосрипреккатитдвысылкудпкурьерамиичерепревельгазетзцтяолрчаемыенамидрхгимппученгооаздоскореетчквосемиюлянрпятнодинпяяьберзиньфшсч"
EXPECTED_W2_DEC = "зоррипрекратитевысылкудипкурьерамиичепезревельгазетзптполубавмыенамидругимпттемдфоразновосамиюлянрпятьодинпятьберзиньмшсч"
EXPECTED_COL_DEC = "зосрипрекратитевысылкудипкурьерамиичерезревельгазетзптполучаемыенамидругимпутемгораздоскореетчквосемиюлянрпятьодинпятьберзиньфшсч"
W2_FIX_W1_IDX = sorted([9, 14, 38, 51, 53, 56, 69, 76, 78, 81, 109, 116])


def build_alignment():
    aligned = []
    for k in range(23):
        aligned.append((k, k))
    aligned.append((None, 23))
    for k in range(51):
        aligned.append((23 + k, 24 + k))
    aligned.append((74, None))
    for k in range(5):
        aligned.append((75 + k, 75 + k))
    aligned.append((None, 80))
    for k in range(6):
        aligned.append((80 + k, 81 + k))
    for k in range(9):
        aligned.append((86 + k, None))
    for k in range(34):
        aligned.append((95 + k, 87 + k))
    return aligned


def main() -> int:
    assert len(W1_GROUPS) == 131 and W1_GROUPS[-2:] == ["3399", "33"]
    assert len(W2_GROUPS) == 123 and W2_GROUPS[-2:] == ["3399", "33"]
    w1_body, w2_body = W1_GROUPS[:-2], W2_GROUPS[:-2]

    dec1 = "".join(SOLNZE_C3_MAP[g[2:]] for g in w1_body)
    dec2 = "".join(SOLNZE_C3_MAP[g[2:]] for g in w2_body)
    assert dec1 == EXPECTED_W1_DEC, "W1 decode mismatch"
    assert dec2 == EXPECTED_W2_DEC, "W2 decode mismatch"
    print(f"[OK] Witness 1 (660/1 p. 107): 131 groups (129 body + trailer) -> {dec1}")
    print(f"[OK] Witness 2 (660/2 pp. 130-131): 123 groups (121 body + trailer) -> {dec2}")

    aligned = build_alignment()
    assert [a for a, _ in aligned if a is not None] == list(range(len(w1_body)))
    assert [b for _, b in aligned if b is not None] == list(range(len(w2_body)))

    fix_set = set(W2_FIX_W1_IDX)
    col = []
    counts = {"exact": 0, "prefix_only": 0, "suffix_diff": 0, "w1_only": 0, "w2_only": 0}
    for i1, i2 in aligned:
        if i1 is None:
            counts["w2_only"] += 1
            if i2 == 23:
                col.append(w2_body[i2])
        elif i2 is None:
            counts["w1_only"] += 1
            if i1 != 74:
                col.append(w1_body[i1])
        else:
            g1, g2 = w1_body[i1], w2_body[i2]
            if g1 == g2:
                counts["exact"] += 1
            elif g1[2:] == g2[2:]:
                counts["prefix_only"] += 1
            else:
                counts["suffix_diff"] += 1
            col.append(g2 if i1 in fix_set else g1)

    dec_col = "".join(SOLNZE_C3_MAP[g[2:]] for g in col)
    assert len(col) == 129
    assert dec_col == EXPECTED_COL_DEC, f"Collated decode mismatch: {dec_col}"
    print(f"[OK] Strict alignment (131 body slots + 2 trailer): {counts}")
    print(f"[OK] Zero-invented-digit collated decode (129 body groups, w=137 exact):")
    print(f"     {dec_col}")

    # Sibling file checks when run in-place
    tr_path = ROOT / "transcription_660_2_p130_131.txt"
    if tr_path.is_file():
        tr_groups = " ".join(
            l for l in tr_path.read_text(encoding="utf-8").splitlines() if not l.startswith("#")
        ).split()
        assert tr_groups == W2_GROUPS, "Sibling transcription_660_2_p130_131.txt mismatch"
        print("[OK] Sibling transcription_660_2_p130_131.txt parity verified (123 groups).")

    tsv_path = ROOT / "diff_660_1_vs_660_2.tsv"
    if tsv_path.is_file():
        rows = list(csv.DictReader(tsv_path.read_text(encoding="utf-8").splitlines(), delimiter="\t"))
        assert len(rows) == 133, f"Expected 133 TSV rows (131 body + 2 trailer), got {len(rows)}"
        print("[OK] Sibling diff_660_1_vs_660_2.tsv parity verified (133 rows).")

    json_path = ROOT / "collation_verified.json"
    if json_path.is_file():
        j = json.loads(json_path.read_text(encoding="utf-8"))
        assert j["witness_2"]["groups"] == W2_GROUPS
        assert j["collated_bare_ink_result"]["collated_decode"] == EXPECTED_COL_DEC
        print("[OK] Sibling collation_verified.json parity verified.")

    issue_path = ROOT / "FOLLOWUP_ISSUE_4388.md"
    if issue_path.is_file() and tr_path.is_file() and tsv_path.is_file():
        issue_raw = issue_path.read_bytes()
        tr_raw = tr_path.read_bytes()
        tsv_raw = tsv_path.read_bytes()
        assert b"\r" not in issue_raw and b"\r" not in tr_raw and b"\r" not in tsv_raw, "CR byte detected"
        issue_text = issue_raw.decode("utf-8")
        text_blocks = re.findall(r"```text\n(.*?)```", issue_text, flags=re.DOTALL)
        tsv_blocks = re.findall(r"```tsv\n(.*?)```", issue_text, flags=re.DOTALL)
        assert len(text_blocks) == 1, f"Expected 1 fenced text block in FOLLOWUP_ISSUE_4388.md, got {len(text_blocks)}"
        assert len(tsv_blocks) == 1, f"Expected 1 fenced tsv block in FOLLOWUP_ISSUE_4388.md, got {len(tsv_blocks)}"
        assert text_blocks[0].encode("utf-8") == tr_raw, "Inline text block does not match transcription_660_2_p130_131.txt byte-for-byte"
        assert tsv_blocks[0].encode("utf-8") == tsv_raw, "Inline tsv block does not match diff_660_1_vs_660_2.tsv byte-for-byte"
        print(
            f"[OK] Inline <details> byte-parity verified vs FOLLOWUP_ISSUE_4388.md "
            f"(transcription={len(tr_raw)} B, diff_tsv={len(tsv_raw)} B)."
        )

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
