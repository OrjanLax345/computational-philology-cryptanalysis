# Cryptanalysis Report: *Le Figaro* Personal Notice `Z.` (24 July 1890, Catalogue #8417)

**Verdict:** `FULL_BREAK`  
**Cipher system:** Shifted 25-letter French numeric substitution (`Z139`, *codes.php* row 2302, omitting `W`, shift `+11`: `1=l ... 14=z, 15=a ... 25=k`) with unenciphered lowercase plaintext letters embedded directly in the ciphertext.  
**License:** MIT License (see `LICENSE`)  
**AI Attribution:** Google Gemini (via Google Antigravity)

---

## 1. Plaintext Solution

**Raw ink transcription (`18900724-Z.jpg`, visually verified at 1×, 2×, and 4×):**

```text
Z. 5e 1012 5a8 1123v719. 8a 38 9 4 23. m.
```

**Decoded ciphertext body:**

```text
peux pas vivre. sans toi.
```

**Full notice (French):** `Z. peux pas vivre. sans toi. m.`  
**Normalized editorial French:** `[Ne] peux pas vivre sans toi. M.`  
**English translation:** *"Z. Cannot live without you. M."*

Every single digit group and embedded letter re-encodes identically to the printed ink with **0 clerk errors**.

---

## 2. Primary Source & Artifact Provenance

- **Publication:** *Le Figaro* (Paris), personal notices (*Petites annonces* / *Petite correspondance*), Thursday, 24 July 1890.
- **Archive identifier:** `18900724-Z` (Didier Müller archive, sourced from Gallica / Bibliothèque nationale de France).
- **Primary scan URL:** `https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900724-Z.jpg`
- **Archive index URL:** `https://www.apprendre-en-ligne.net/crypto/Figaro/index.php`
- **Archive status prior to this report:** Listed as a single isolated, unsolved occurrence under `auteur=Z` (1 occurrence across all years, no decryptor, no plaintext, no key table).
- **SHA-256 checksums of inspected local downloads (raw scans excluded from this packet):**
  - Primary target scan `18900724-Z.jpg` (36,839 bytes, 1518×96 px): `922d2e4d1b9841ce53bf9381c9c7a13705879b2cc3db6384473a591fe460b8a1`
  - Sibling reference `ref_18901005-Z.jpg` (50,580 bytes, `Z 139`, 1890-10-05): `a9068f18c12c79695e0ca9a000486cb3afac65fa708310e174309a0a839cba12`
  - Sibling reference `ref_18901011-Z.jpg` (20,929 bytes, `Z 139`, 1890-10-11): `b62f728c6603b4f86c5fad0e8d6925d18176905575716ef4de1e8ae7c2574508`

---

## 3. Token-by-Token Segmentation & Forward Re-encryption

| # | Raw Ink Token | Role | Segmentation (`|`-split) | Decoded | Re-encoded | Notes |
|---:|---|---|---|---|---|---|
| 1 | `Z.` | header | `Z` | `[addressee: Z]` | `Z.` | Matches `Z 139` addressee initial |
| 2 | `5e` | body | `5\|e` | `pe` | `5e` | `5=p`, literal `e` (starts `peux`) |
| 3 | `1012` | body | `10\|12` | `ux` | `1012` | `10=u`, `12=x` (completes `peux`) |
| 4 | `5a8` | body | `5\|a\|8` | `pas` | `5a8` | `5=p`, literal `a`, `8=s` |
| 5 | `1123v719.` | body | `11\|23\|v\|7\|19` | `vivre.` | `1123v719.` | `11=v`, `23=i`, literal `v`, `7=r`, `19=e` |
| 6 | `8a` | body | `8\|a` | `sa` | `8a` | `8=s`, literal `a` (starts `sans`) |
| 7 | `38` | body | `3\|8` | `ns` | `38` | `3=n`, `8=s` (completes `sans`) |
| 8 | `9` | body | `9` | `t` | `9` | `9=t` (starts `toi`) |
| 9 | `4` | body | `4` | `o` | `4` | `4=o` |
| 10 | `23.` | body | `23` | `i.` | `23.` | `23=i` (completes `toi.`) |
| 11 | `m.` | signature | `m` | `[sender: m]` | `m.` | Unenciphered lowercase signature (`M.`) |

Notice the characteristic mixed-mode habit of the sender: **`v` appears both enciphered (`11`) and unenciphered (`v`) inside the same word `vivre` (`1123v719.`)**, and **`e` appears both unenciphered (`5e`) and enciphered (`19` in `1123v719.`)**.

---

## 4. Cipher Key & Attestation Split

Formula over the 25-letter French alphabet `ALPHABET_25 = "abcdefghijklmnopqrstuvxyz"` (omitting `w`):

- **Decrypt:** `plaintext = ALPHABET_25[(code + 10) % 25]`
- **Encrypt:** `code = (ALPHABET_25.index(plaintext) - 11) % 25 + 1`

This is **identical** to published *Le Figaro* cipher key **`Z139`** (`codes.php`, row 2302):

| Code | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | `l` | `m` | `n` | `o` | `p` | `q` | `r` | `s` | `t` | `u` | `v` | `x` | `y` | `z` | `a` | `b` | `c` | `d` | `e` | `f` | `g` | `h` | `i` | `j` | `k` |

**Attestation strictly within catalogue #8417 (15 numeric cipher tokens, 11 distinct codes):**

- **`>=2x` attested (3 codes):** `5` (`p`, 2×), `8` (`s`, 3×), `23` (`i`, 2×)
- **`1x` attested (8 codes):** `3` (`n`), `4` (`o`), `7` (`r`), `9` (`t`), `10` (`u`), `11` (`v`), `12` (`x`), `19` (`e`)
- **`0` unattested in target**
- **Embedded unenciphered body letters (4 occurrences):** `a` (2×), `e` (1×), `v` (1×) — plus signature `m.`
- **Sibling-only codes (14 codes in `Z139`, absent from #8417 body):** `1, 2, 6, 13, 14, 15, 16, 17, 18, 20, 21, 22, 24, 25` (full mapping in `cat8417_key.tsv`)

---

## 5. Historical Linkage & Sibling Series (`Z 139`)

In the *Le Figaro* personal notice archive, **`Z 139`** comprises 11 solved notices dated **5 October 1890 through 8 November 1890**. Our notice (`1890-07-24`, `Z.`) **predates the earliest catalogued `Z 139` notice (`1890-10-05`) by 73 days** (10 weeks, 3 days) and establishes that the correspondent was already using this exact cipher prior to adding the `139` number to the header.

Visual comparison with `ref_18901011-Z.jpg` (11 October 1890) confirms identical mixed-mode encipherment:

- Ink: `Z 139. Vais bien. 915d47e1999423c22723e.`
- Segmentation: `9|15|d|4|7|e|19|9|9|4|23|c|22|7|23|e`
- Decoded: `t a d o r e  e t  t o i  c h [e] r i e` (`t'adore et toi ch[é]rie.`, with one dropped `19=e` between `22=h` and `7=r`)
- Literal plaintext letters `d`, `e`, `c`, `e` are embedded directly inside the unspaced digit string, matching `e`, `a`, `v` in #8417.

Similarly, `ref_18901005-Z.jpg` (5 October 1890) exhibits the exact same typography, framing rules, and mixed digit-plus-lowercase-letter style.

---

## 6. Verification & Reproducibility

### Reproduced in `replay_cat8417.py` (stdlib-only)
- Exact transcription and TSV/JSON parity across all 11 groups and 25 key rows.
- 11/11 deterministic forward re-encryption back to `Z. 5e 1012 5a8 1123v719. 8a 38 9 4 23. m.`.
- Exact attestation split (`>=2x`: `[5, 8, 23]`; `1x`: `[3, 4, 7, 9, 10, 11, 12, 19]`; `0` unattested).
- Exhaustive cyclic-shift and reversal sweep over both 25-letter (`no W`) and 26-letter alphabets: **`("25_no_w", "fwd", 11, "peuxpasvivresanstoi")` is the unique French match**.
- Direct decode verification of sibling notice `1890-10-11` (`915d47e1999423c22723e` → `tadoreettoichrie`).

### Additional Exploratory Sweeps (not required for replay)
- Full archive query of `auteur=Z` confirmed #8417 is the sole uncatalogued `Z.` entry across all years in the Didier Müller archive.
- Full scan of `codes.php` matched row 2302 (`Z139`) directly (and noted row 2313 `4747` as an unshifted `3=a..27=z` offset variant).
- Prior-work check on `dbourdeau/cyphersolver` issues returned `0` hits for `18900724` and `Z139`.

### Standalone Verification
Run `python -B verify_cat8417.py` (uses `packet_manifest.json` when present, or `STATIC_WHITELIST` fallback in standalone archive mirrors) and `python -B replay_cat8417.py`.
