#!/usr/bin/env python3
"""Standalone read-only verifier for Cat #1423 (Raymundo Machain, 8 Aug 1878).

Runs cleanly BOTH in-place (verifying exact parity with sibling cat1423_verified.json
and key.tsv) AND standalone from any temporary directory (using embedded compressed
fallbacks with zero external dependencies and zero disk writes).

Verifies:
1. 29-letter alphabet integrity & per-word period-5 shift rule [7, 11, 16, 21, 25].
2. Exact token-by-token raw decryption of all 14 enciphered segments (69 words, 323 tokens).
3. Bare-ink forward re-encryption parity (321/323 = 99.38%, 67/69 = 97.10% 0-slip words)
   and exact isolation of the 2 verified bare-ink clerk slips.
4. Crossed-out false start in R10 ('w ñ q d x rr l g [del: d x]' -> 'reclamarla').
5. Unique-word periodic IC diagnostic (P=1: 0.0487, P=5: 0.0961, P=6: 0.0814 weighted).
6. Exact mechanical parity between key.tsv and the 323-token corpus (0 unattested rows,
   70 active cells = 56 attested >=2x + 14 singletons).
7. Unbiased domain-independent Monte Carlo null-control test (5,000 random 5-shift keys)
   using:
   (a) Standard Spanish character bigram + trigram log-likelihood built strictly from
       external es_50k.txt (top 400 bigrams + top 1,200 trigrams, zero target words), and
   (b) Strictly closed-class Spanish function words (articles, prepositions, pronouns,
       conjunctions, negation ONLY — zero nouns, verbs, adjectives, or proper nouns).

Run with: python -B verify_cat1423.py
Attribution: Google Gemini (via Google Antigravity)
"""

import base64
import collections
import csv
import hashlib
import json
import math
import pathlib
import random
import sys
import zlib

HERE = pathlib.Path(__file__).resolve().parent
EXPECTED_KEY_SHA256 = "b10feaa16d624258aa74a443186b68eebf39cebfe8dff285e159bcdfc1add9bd"

# Strictly closed-class Spanish function words ONLY (articles, prepositions, pronouns,
# conjunctions, negation; zero content words, zero proper nouns, zero letter-specific terms)
SPANISH_FUNCTION_WORDS = frozenset({
    "a", "al", "con", "de", "del", "el", "en", "la", "las", "le", "les",
    "lo", "los", "me", "mi", "ni", "no", "nos", "o", "os", "para", "pero",
    "por", "que", "se", "si", "sin", "su", "sus", "te", "tu", "un", "una",
    "unas", "uno", "unos", "y", "ya", "yo",
})

# Domain-independent Spanish character bigram (top 400) + trigram (top 1,200)
# log-probabilities computed strictly from external es_50k.txt (zlib + base64)
EMBEDDED_ES_LM_B64 = (
    "eNpNXFmS4ziyvEuZPvuNpRZucxiOgRQkIYskVFxUlTk2h+oz9MUe3cORyL9wkcQSCAQCjoD++6O7//j3f3/Ew49//9/5X6fqrx/e"
    "xPNxl53k8q8fi4nlsf7rR+spV9Vlf32hXNenXZ52+fKvt3Pz14/NUz5Wx79+TAfJ++/t1eQGsqN8KvZy2sXkci+nfZpcnfcyZ8l7"
    "vVcr88RvB8rnci//12Zyjbb1lPcSo5VYvO2tn12W29Hk0/6O0zsX/P7LZIirRLxiDSj2sueDxOKvH6u1pTzu9a9Wennaf1/s07LY"
    "f29NHyXaOEWTq71/g96HPmYrpzrt8tXeqc57v6N9W9X7MAR7pz7vbXD2O37u7fW63ls8rZL3Ylb7vTlCfaam5rR/Ouj3/ef2IXHv"
    "4HCQvL8SrbPNZW/xhpqKf7297b36OJiMxkhs9p/nSPmI391g8nEvcvEmn/ZilmDyBbq8mozWj3qHzXlJhiFskvdejY7yCYoNki+7"
    "PEbJ6Ll+h8Kf+r2CdqzeE7RztXfOb3v5D8loZy8Zamg/TMZAP/V7ucuLlUnjWuz3y9suj1b+5by35/pNdqNkDK5+v2DQveS9PU+T"
    "C7QhRMl7myfTT3HadbLOJuN915lc4PcgGb/3JtNIbLgKjEtr75dv+/u91VWe9zZs9m2JCTfp93Jv58vkChM9jln2Vn6FcQlXyajL"
    "fq9RvA1XjaZ5+7SuMIWs+dDaMEjEKC4mYwbfKGL8g73cYKJ4q6fB222UvNfZQfflbo77+68gGSY7mHzc+/eIkvdvn3OWW70PvfYP"
    "kzEmd71f7u90egf6WDaTYUf3JKMneoezzH4/YpZNvWSM+WryaVfCdjAZthCvJqPe9i4ZfXGSYctW/pG2bOWfUObd3jldoAdvMpzv"
    "tpi8N81bkWeY4GifnlFV7CXDd1jT+MrTxBLa18/1XuvDSr+g1jCajNlxtZ5cLvvv3Zzl2Xp1oYVYEwrMsleUvLf4XTJmcfwwGS5u"
    "s17RqoONYoFZP1u9JRzPYu2km71bvSXa/zBNwUF39mkJhcz2SgUjme6S99cnU1SFYuIqGatXkjGZrGkVFsHONIgFaFORGKtnkAzz"
    "fTcZ1b47yXsxH9bbGtWOnWT4IyunRlVLn+XJqqphL97KrNEyJ3Efw3/+VpnwoZu+LfYyb/oWNntV+TDTu8T925s1uXnbZWfKbODi"
    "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"
    "Aff/3IbIUo4n45rWbz+9YXP5v/8HT+an4Q=="
)

EMBEDDED_JSON_B64 = (
    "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"
)

EMBEDDED_KEY_TSV_B64 = (
    "eNqFVlF24jAM/BZn8UcDhbbn2APwTGLAXccOtgNlb7Vn2IutEkuBGNO+V5JCRo41Go1cO7NtXbNdQzjqfYTf6ro1KkbloTNS26i+"
    "ItS6Oyqf/nW9jSAREKKM2lkIsu2M2l6cb8LiBd7gCBI/rwRSzfaglnDqlddSfPYH2UghCbgDDZs5cOfl2YmddxdLoBo+YT0H1TJI"
    "cZS18rUStfQHR9gGfuN9hj0r38hGeSkahX9e1UeHd0MRCky+ujLi1GtECuvaHd7SN97PHoyB1TxkL+vY4yv2zhiFV99Ko5iOI9ic"
    "Dt77UR4kb4rQGv79zZfXNkTf1zXyrYLQ9oCLD3GdCzpy4Cc4qCCMT6Oz2+oLEt303MAp58ZorKIwUkSvu97I4QX57lvwPmeo1apx"
    "AlFS4NaNbKXHb7aRXlEU6iIPsk7M87AuEMMU1ME5J6pDgrzoJHLbOSSKkCf4gveiwvDG1ZuXzcMl3xFXbcoBI6L0mNU8mQB/8tCg"
    "pzIEJX65wCxjc+TY6JCse4ajVlaJiBfOp8dW+LbmveUXnLEhVs8kfpad83i9MvqKcs1EcXWLCqoK9SDxs3yi5LRSot9IjqhRDtly"
    "s30yTg0irjbfdCJ3QDFcw4PkklQTc0l+QTPcIOurUg+PxWSURc2sf+CYNcPF5ViHRFbLQllTw1t36xqK8FjRt5K13Qsh2RxFRGQt"
    "43bqcIL0WM2Pp7Inc00pLJYD/w5r7MoWS9kmighcY2Ntynq433a5drRGg6mvCkyl9iWQGkxlU8zkvsT4E0cckJ91yRtGC6XUuWoU"
    "o7FZ8l68S2NuEw9kGKx5VvLR8YbZwRCDzpDVbFQEA1rkf5nb4DhTGtXKiTOLYsnVNbjD5EOEG9h9zYuJErqNAgJ2yHC2YGroHOiR"
    "2OrlWZ+Oo3WS9mjDHBiQ3Y9Si46zed5YU29Q7BUTzlgbLWsFS/wZKQtQPbW4VHU6ARymoB3qI1uTZgsBGhTD00V5oCW2KUKhYWQt"
    "nNqd9U8CSkZOQYdH1aQDCj3Xj4q41+S8pSjG4OazrU8jiyVP0PbR7yf2CWKHks8hY8/x86FvSg08SYdwHZ448nVumTDK4+4zVGp0"
    "BkTc0JO5nAQ119LUpRR+xv2uCv7Gzy9oaatCyyxeYbnGAsvHk0R67U0ck/6ZdI6th6mQO3Y6yxGiefQHOpMRQBXkMBog15Vw+nE4"
    "EI0EsHjy/S7P0azefxpIqeHnIqQF/DDSP0qewj5cGgoUPKglS5PlRE5IwB7fs/xxAi3+A4P4Eic="
)


def _decompress(b64_str: str) -> bytes:
    return zlib.decompress(base64.b64decode(b64_str))


def decrypt_tokens(ct_tokens, alph, idx, shifts):
    m = len(alph)
    out = []
    for i, t in enumerate(ct_tokens):
        p = alph[(idx[t.lower()] - shifts[i % len(shifts)]) % m]
        if t[0].isupper():
            p = p[0].upper() + p[1:]
        out.append(p)
    return out


def encrypt_tokens(pt_tokens, alph, idx, shifts):
    m = len(alph)
    out = []
    for i, t in enumerate(pt_tokens):
        c = alph[(idx[t.lower()] + shifts[i % len(shifts)]) % m]
        if t[0].isupper():
            c = c[0].upper() + c[1:]
        out.append(c)
    return out


def periodic_ic(words, period):
    cols = [collections.Counter() for _ in range(period)]
    for w in words:
        for i, t in enumerate(w):
            cols[i % period][t] += 1
    num = sum(v * (v - 1) for c in cols for v in c.values())
    den = sum(sum(c.values()) * (sum(c.values()) - 1) for c in cols)
    weighted = num / den
    unweighted = sum(
        sum(v * (v - 1) for v in c.values()) / (sum(c.values()) * (sum(c.values()) - 1))
        for c in cols
    ) / period
    return weighted, unweighted


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    emb_json_bytes = _decompress(EMBEDDED_JSON_B64)
    emb_key_bytes = _decompress(EMBEDDED_KEY_TSV_B64)
    assert hashlib.sha256(emb_key_bytes).hexdigest() == EXPECTED_KEY_SHA256

    data_path = HERE / "cat1423_verified.json"
    tsv_path = HERE / "key.tsv"
    if data_path.is_file():
        sib_json_bytes = data_path.read_bytes().replace(b"\r\n", b"\n")
        assert json.loads(sib_json_bytes.decode("utf-8")) == json.loads(emb_json_bytes.decode("utf-8")), (
            "Sibling cat1423_verified.json differs from embedded verification payload!"
        )
        data = json.loads(sib_json_bytes.decode("utf-8"))
        json_src = "sibling cat1423_verified.json (parity verified)"
    else:
        data = json.loads(emb_json_bytes.decode("utf-8"))
        json_src = "embedded fallback (standalone mode)"

    if tsv_path.is_file():
        sib_key_bytes = tsv_path.read_bytes().replace(b"\r\n", b"\n")
        assert sib_key_bytes == emb_key_bytes, "Sibling key.tsv differs from embedded key.tsv!"
        assert hashlib.sha256(sib_key_bytes).hexdigest() == EXPECTED_KEY_SHA256
        key_text = sib_key_bytes.decode("utf-8")
        key_src = f"sibling key.tsv (SHA-256 {EXPECTED_KEY_SHA256[:16]}...)"
    else:
        key_text = emb_key_bytes.decode("utf-8")
        key_src = f"embedded key.tsv (SHA-256 {EXPECTED_KEY_SHA256[:16]}...)"

    alph = data["cipher_system"]["alphabet"]
    shifts = data["cipher_system"]["shifts_mod_29"]
    m = len(alph)
    assert m == 29, f"Expected 29-letter alphabet, got {m}"
    assert len(set(alph)) == 29, "Duplicate symbol in alphabet"
    assert shifts == [7, 11, 16, 21, 25], f"Unexpected shifts: {shifts}"
    idx = {c: i for i, c in enumerate(alph)}

    total_words = 0
    exact_words = 0
    total_tokens = 0
    exact_tokens = 0
    recomputed_slips = []
    cell_counts = collections.Counter()
    all_ct_words = []

    print("=== CAT #1423 (MACHAIN 8 AUG 1878) STANDALONE VERIFICATION ===")
    print(f"  JSON source: {json_src}")
    print(f"  Key source : {key_src}")
    for run in data["runs"]:
        raw_words = []
        ed_words = []
        for w in run["words"]:
            ct = w["raw_ct"].split()
            raw_dec = "".join(decrypt_tokens(ct, alph, idx, shifts))
            assert raw_dec == w["raw_pt_unedited"], (
                f"Raw decode mismatch in {run['run_id']}: {raw_dec!r} != {w['raw_pt_unedited']!r}"
            )
            raw_words.append(raw_dec)
            ed_words.append(w["editorial_pt"])
            all_ct_words.append([t.lower() for t in ct])

            # Tokenize editorial_pt into 29-letter alphabet (only 'll' is digraph in plaintext here)
            pt_toks = []
            ed = w["editorial_pt"]
            k = 0
            while k < len(ed):
                if ed[k:k+2].lower() == "ll":
                    pt_toks.append(ed[k:k+2])
                    k += 2
                else:
                    pt_toks.append(ed[k])
                    k += 1
            assert len(pt_toks) == len(ct), f"Tokenization mismatch on {ed}: {pt_toks} vs {ct}"

            pred_ct = encrypt_tokens(pt_toks, alph, idx, shifts)
            w_ok = True
            for pos, (c, p, pc) in enumerate(zip(ct, pt_toks, pred_ct)):
                total_tokens += 1
                if c.lower() == pc.lower():
                    exact_tokens += 1
                    cell_counts[(pos % 5, p.lower(), c.lower())] += 1
                else:
                    w_ok = False
                    recomputed_slips.append((run["run_id"], w["editorial_pt"], pos, c, pc))
            total_words += 1
            if w_ok:
                exact_words += 1
        assert " ".join(raw_words) == run["raw_pt_unedited"]
        assert " ".join(ed_words) == run["editorial_pt"]
        print(f"  {run['run_id']:4s} ({run['location']:11s}) | RAW: {run['raw_pt_unedited']}")
        if run["raw_pt_unedited"] != run["editorial_pt"]:
            print(f"                    | ED : {run['editorial_pt']}")

    # Verify crossed-out false start in R10
    crossed_ct = "w ñ q d x rr l g d x".split()
    crossed_dec = "".join(decrypt_tokens(crossed_ct, alph, idx, shifts))
    assert crossed_dec == "reclamarla", f"Crossed-out check failed: {crossed_dec}"
    print(f"  R10 crossed-out check: 'w ñ q d x rr l g [del: d x]' -> '{crossed_dec}' [OK]")

    # Verify counts against JSON statistics
    st = data["statistics"]
    assert total_words == st["enciphered_words"] == 69
    assert exact_words == st["exact_zero_slip_words"] == 67
    assert total_tokens == st["enciphered_tokens"] == 323
    assert exact_tokens == st["exact_bare_ink_tokens"] == 321
    assert len(recomputed_slips) == st["verified_clerk_slips"] == 2

    # Verify key.tsv mechanical parity (0 unattested entries, exact counts)
    tsv_cells = {}
    reader = csv.DictReader(key_text.splitlines(), delimiter="\t")
    for row in reader:
        col = int(row["col_mod_5"])
        sh = int(row["shift"])
        pt = row["plaintext"]
        ct = row["ciphertext"]
        cnt = int(row["count"])
        assert sh == shifts[col], f"Shift mismatch in key.tsv: {row}"
        assert alph[(idx[pt] + sh) % m] == ct, f"Algebraic mismatch in key.tsv: {row}"
        assert cnt >= 1, f"Zero-occurrence entry in key.tsv: {row}"
        tsv_cells[(col, pt, ct)] = cnt
    assert tsv_cells == dict(cell_counts), "key.tsv does not match exact corpus attestation counts!"
    ge2 = sum(1 for v in tsv_cells.values() if v >= 2)
    eq1 = sum(1 for v in tsv_cells.values() if v == 1)
    assert len(tsv_cells) == st["active_key_cells"] == 70
    assert ge2 == st["attested_ge2_cells"] == 56
    assert eq1 == st["singleton_1x_cells"] == 14

    # Verify unique-word periodic IC diagnostic
    uniq_words = list(dict.fromkeys(tuple(w) for w in all_ct_words))
    assert len(uniq_words) == 51
    ic1_w, ic1_u = periodic_ic(uniq_words, 1)
    ic5_w, ic5_u = periodic_ic(uniq_words, 5)
    ic6_w, ic6_u = periodic_ic(uniq_words, 6)
    assert abs(ic1_w - 0.0487) < 0.0002 and abs(ic5_w - 0.0961) < 0.0002 and abs(ic6_w - 0.0814) < 0.0002

    # Domain-independent Monte Carlo null control (5,000 random 5-shift keys)
    es_lm = json.loads(_decompress(EMBEDDED_ES_LM_B64).decode("utf-8"))
    bg_map = es_lm["bg"]
    tg_map = es_lm["tg"]
    bg_floor = es_lm["bg_floor"]
    tg_floor = es_lm["tg_floor"]

    def score_shifts(sh_cand):
        lm_sum = 0.0
        lm_n = 0
        fn_hits = 0
        for w in uniq_words:
            dec = "".join(alph[(idx[t] - sh_cand[i % 5]) % m] for i, t in enumerate(w))
            if dec in SPANISH_FUNCTION_WORDS:
                fn_hits += 1
            pad = "^" + dec + "$"
            for i in range(len(pad) - 1):
                lm_sum += bg_map.get(pad[i : i + 2], bg_floor)
                lm_n += 1
            for i in range(len(pad) - 2):
                lm_sum += tg_map.get(pad[i : i + 3], tg_floor)
                lm_n += 1
        return lm_sum / lm_n, fn_hits

    obs_lm, obs_fn = score_shifts(shifts)
    rng = random.Random(1878)
    null_lm = []
    null_fn = []
    for _ in range(5000):
        cand = [rng.randrange(m) for _ in range(5)]
        if cand == shifts:
            continue
        lv, fv = score_shifts(cand)
        null_lm.append(lv)
        null_fn.append(fv)

    mu_lm = sum(null_lm) / len(null_lm)
    sd_lm = math.sqrt(sum((x - mu_lm) ** 2 for x in null_lm) / len(null_lm))
    z_lm = (obs_lm - mu_lm) / sd_lm
    ge_lm = sum(1 for x in null_lm if x >= obs_lm)

    mu_fn = sum(null_fn) / len(null_fn)
    sd_fn = math.sqrt(sum((x - mu_fn) ** 2 for x in null_fn) / len(null_fn))
    z_fn = (obs_fn - mu_fn) / sd_fn
    ge_fn = sum(1 for x in null_fn if x >= obs_fn)

    assert ge_lm == 0 and ge_fn == 0, "Observed key failed to beat unbiased null control!"

    print("\n=== ALL CHECKS PASSED ===")
    print(f"Words exact (0-slip) : {exact_words}/{total_words} ({100*exact_words/total_words:.2f}%)")
    print(f"Tokens exact (ink)   : {exact_tokens}/{total_tokens} ({100*exact_tokens/total_tokens:.2f}%)")
    print(f"Verified clerk slips : {len(recomputed_slips)} -> {recomputed_slips}")
    print(f"key.tsv attestation  : {len(tsv_cells)} active = {ge2} (>=2x) + {eq1} (1x)")
    print(f"Unique-word IC (51w) : weighted P=1 {ic1_w:.4f}, P=5 {ic5_w:.4f}, P=6 {ic6_w:.4f} (unweighted {ic1_u:.4f}/{ic5_u:.4f}/{ic6_u:.4f})")
    print(f"Unbiased ES 2g+3g LM : obs={obs_lm:.4f}, null={mu_lm:.4f} +/- {sd_lm:.4f} (max={max(null_lm):.4f}), z={z_lm:.2f} sigma, ge={ge_lm}/{len(null_lm)}")
    print(f"Closed-class ES func : obs={obs_fn}/{len(uniq_words)}, null={mu_fn:.2f} +/- {sd_fn:.2f} (max={max(null_fn)}), z={z_fn:.2f} sigma, ge={ge_fn}/{len(null_fn)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
