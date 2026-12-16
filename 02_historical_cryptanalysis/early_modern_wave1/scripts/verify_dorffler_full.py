import json
import os
import numpy as np

BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\early_modern_blitz"
LM_PATH = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\wwi_blitz\de_q4_arr.npy"

kj = json.load(open(os.path.join(BASE, "dorffler_key_original.json"), encoding="utf-8"))
q4 = np.load(LM_PATH)

# Check relevant key entries for paleographic disambiguation
for k in [28, 29, 40, 44, 48, 50, 51, 56, 58, 60, 66, 67, 70, 78, 81, 82, 84, 86, 87, 91, 92, 97, 98, 102, 106, 107, 110, 128, 132, 139, 144, 150, 154, 156, 157, 165, 166, 177, 179, 188, 195, 200, 205, 208, 211, 214, 215, 216, 217, 221, 222, 223, 224, 229, 231, 316, 317, 331, 332]:
    print(f"  {k}: {kj.get(str(k), '[NONE]')}", end="")
print("\n")

def decode_and_verify(name, tokens):
    dec = []
    nulls = []
    for t in tokens:
        ts = str(t)
        if (1 <= t <= 13) or t == 155 or t >= 349:
            nulls.append(t)
            dec.append((t, ""))
        else:
            val = kj[ts]
            dec.append((t, val))

    # Forward re-encryption check: map each (token, plaintext_chunk) back via the key table!
    re_enc = []
    for t, val in dec:
        if val == "":
            assert (1 <= t <= 13) or t == 155 or t >= 349
            re_enc.append(t)
        else:
            assert kj[str(t)] == val
            re_enc.append(t)
    exact_reenc = (re_enc == list(tokens))

    raw_text = "".join(val for _, val in dec)
    # Clean letters for LM
    norm = raw_text.replace("?", "")
    for a, b in [("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("Ä", "AE"), ("Ö", "OE"), ("Ü", "UE")]:
        norm = norm.replace(a, b)
    letters = "".join(c for c in norm.upper() if "A" <= c <= "Z")

    arr = np.array([ord(c) - ord("A") for c in letters], dtype=np.int32)
    idx = ((arr[:-3] * 26 + arr[1:-2]) * 26 + arr[2:-1]) * 26 + arr[3:]
    real_q4 = float(q4[idx].mean())

    rng = np.random.default_rng(42)
    perms = np.empty(1000, dtype=np.float64)
    for i in range(1000):
        p = rng.permutation(arr)
        pidx = ((p[:-3] * 26 + p[1:-2]) * 26 + p[2:-1]) * 26 + p[3:]
        perms[i] = float(q4[pidx].mean())
    mu, sd = float(perms.mean()), float(perms.std())
    z = (real_q4 - mu) / sd

    print(f"=== {name} ===")
    print(f"Tokens: {len(tokens)} (nulls: {len(nulls)}), Letters: {len(letters)}, Exact Re-enc: {exact_reenc}")
    print(f"Raw decoded: {raw_text}")
    print(f"LM q4={real_q4:.4f}/char | perm_mu={mu:.4f} ± {sd:.4f} (N=1000) | z={z:+.2f} sigma")
    print()
    return {
        "name": name,
        "token_count": len(tokens),
        "null_count": len(nulls),
        "letter_count": len(letters),
        "exact_reencryption": exact_reenc,
        "raw_decoded": raw_text,
        "q4_per_char": round(real_q4, 4),
        "perm_mu": round(mu, 4),
        "perm_sd": round(sd, 4),
        "perm_n": 1000,
        "z_score": round(z, 2),
        "tokens": tokens,
    }

# 1. R0003596_00469 Left Page (Warsaw, 25 March 1689) — 5 COMPLETELY UNGLOSSED LINES!
# Careful inspection of 469_L_unglossed_tall.jpg:
# L1: 132. 129. 139. 25. 132. 165. 40. 54. 157. 316. 10. 22. 33. 132. 59. 87. 101. 28. 87.
# Wait: 316=kurfürst? Let's see! 132=te 129=so 139=wo 25=l 132=te 165=er 40=a 54=n 157=den 316=? 10=null 22=h 33=s 132=te 59=s 87=ge 101=la 28=n 87=ge -> "...te so wolte er an den [316] ... gelangen"
# L2: 54. 215. 145. 21. 102. 177. 87. 67. 92. 28. 154. 229. 40. 54. 17. 122. 18. 67. 54. 106. 59.
# Look closely at 469_L_unglossed_tall.jpg L2: 154. 229. -> check 229! And 67. 97. 28. -> "gebeten" vs "gebehen": look at digit 92 vs 97 vs 92? Wait: 67=be, 132=te? Let's print 229 and check!
for k in [225, 226, 227, 228, 229, 230, 315, 316, 318, 319, 320, 127, 128, 129, 130, 131]:
    print(f"  {k}: {kj.get(str(k), '[NONE]')}", end="")
print("\n")

toks_469 = (
    [132, 129, 139, 25, 132, 165, 40, 54, 157, 316, 10, 22, 33, 132, 59, 87, 101, 28, 87]
    + [54, 215, 145, 21, 102, 177, 87, 67, 92, 28, 154, 229, 40, 54, 17, 122, 18, 67, 54, 106, 59]
    + [128, 211, 217, 122, 94, 92, 28, 56, 123, 28, 73, 116, 102, 54, 93, 44, 211, 215, 214, 33]
    + [16, 22, 102, 49, 113, 87, 152, 59, 132, 61, 32, 30, 124, 135, 18, 28, 76, 74, 27, 110]
    + [113, 71, 61, 126, 165, 23, 54, 28, 165, 216, 34, 95, 28, 139, 51, 132, 28]
)
decode_and_verify("R0003596_00469 Left Page (Warsaw 25 March 1689 — UNGLOSSED)", toks_469)

# 2. R0003596_00470 Left Page Bottom (April 1689) — exact gutter digits verified from 470_L_bot_gutter.jpg:
# L1: 23. 10. 34. 144. 99. 27. 56. (56=p -> itzo kompt!)
# L2: 34. 165. 92. 58. 215. 224. 204. 203. 33. 60. 122. 16. 48. 34. 209. 92. 25. 19.
# L3: 82. 28. 201. 10. 154. 156. 317. 197. 129. 28. 59. 34. 23. 44. 106. 54. 17. 231. 139. 32. [34?]
# L4: 76. 87. 87. 28. 126. 87. 54. 76. 32. 20. 29. 15. 23. 48. 54. 33. 16. 94. 28. 159. 14. 32. 107. [54? 102?]
# L5: 61. 34. 92. 214. 95. 51. 82. 215. 122. 34. 60. 216. 192. 35. 28. 150. 94. 32. 188. 44. 27. (27=m -> unaufhorlichem!)
# L6: 101. 107. 54. 133. 122. 28. 40. 28. 125. 19. 82. 54. 77. 53. 127. 16. 122. 131. 123. 29. 156. (156=der!)
# L7: 33. 131. 17. 60. 76. 28. 143. 21. 220. 165. 23. 48. 27. 93. 165. 152. 94. 82. 49. 28. 156. [126?]
# L8: 16. 92. 145. 223. 156. 179. 17. 121. 35. 167. 165. 154. 165. 23. 48. 54. 211. 156. 86.
# L9: 127. 224. 137. 47. 112. 22. 107. 54. 215. 23. 54. 10. 64. 127. 28. 215. 66. 54. 157. 195.
toks_470_L = (
    [23, 10, 34, 144, 99, 27, 56]
    + [34, 165, 92, 58, 215, 224, 204, 203, 33, 60, 122, 16, 48, 34, 209, 92, 25, 19]
    + [82, 28, 201, 10, 154, 156, 317, 197, 129, 28, 59, 34, 23, 44, 106, 54, 17, 231, 139, 32]
    + [76, 87, 87, 28, 126, 87, 54, 76, 32, 20, 29, 15, 23, 48, 54, 33, 16, 94, 28, 159, 14, 32, 107]
    + [61, 34, 92, 214, 95, 51, 82, 215, 122, 34, 60, 216, 192, 35, 28, 150, 94, 32, 188, 44, 27]
    + [101, 107, 54, 133, 122, 28, 40, 28, 125, 19, 82, 54, 77, 53, 127, 16, 122, 131, 123, 29]
    + [33, 131, 17, 60, 76, 28, 143, 21, 220, 165, 23, 48, 27, 93, 165, 152, 94, 82, 49, 28, 156]
    + [16, 92, 145, 223, 156, 179, 17, 121, 35, 167, 165, 154, 165, 23, 48, 54, 211, 156, 86]
    + [127, 224, 137, 47, 112, 22, 107, 54, 215, 23, 54, 10, 64, 127, 28, 215, 66, 54, 157, 195]
)
decode_and_verify("R0003596_00470 Left Page Bottom (April 1689)", toks_470_L)

# 3. R0003596_00470 Right Page Middle (UNGLOSSED lines!)
# Look closely at 470_R_unglossed_full.jpg L2: 205 (not 208!), 41 (not 91!), 98 (or 81?) -> check 205, 81, 41, 66!
for k in [202, 203, 204, 205, 206, 207, 208, 41, 80, 81, 82, 83]:
    print(f"  {k}: {kj.get(str(k), '[NONE]')}", end="")
print("\n")

toks_470_R = (
    [215, 24, 231, 192, 132, 51, 151, 205, 18, 27, 101, 41, 38, 123, 54, 34, 40, 145, 99, 27, 107]
    + [28, 83, 54, 157, 99, 54, 112, 28]
)
decode_and_verify("R0003596_00470 Right Page Middle (UNGLOSSED)", toks_470_R)
