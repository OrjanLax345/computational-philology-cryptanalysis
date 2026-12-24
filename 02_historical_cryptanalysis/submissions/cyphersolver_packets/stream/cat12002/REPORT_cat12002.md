# Cat #12002 — German Naval Wireless Marked "chif" (S.M.S. Posen Log, 5 November 1916)

**Verdict:** `TRAFFIC_CARD_ONLY` (escalated nomination: `MEDIUM` / `companion_archive`)  
**Archive Citation:** NARA, RG 242, T1022, roll 411, frames 707, 720, 722, 731 (`NAID 336180363`; log pages 95, 108, 110, 119)  
**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (see `LICENSE`)

## Identification

The four `"chif"`-prefixed messages in the *S.M.S. Posen* wireless logbook of 5 November 1916 are **1916 German Navy *Funkspruchverkehrsbuch* (FVB)** four-letter codebook signals enciphered under the **`CHIF` *Geheim-Umsetztafel*** (separate substitution table for position 0 and shared table for positions 1–3 over the 30-symbol German alphabet `a–z, ä, ö, ü, β/ß`). Surrounding log entries without `"chif"` are three-letter *Signalbuch der Kaiserlichen Marine* (SKM) tactical signals.

- **HVB ruled out:** The 1913 *Handelsverkehrsbuch* forbids repeated letters inside a 4-letter wireless group and omits `ä, ö, ü, e, h, i, j, q, x, y`. Here, **5/49 clean groups** repeat a letter (`eqäe, öggy, gtug, kirk, rckr`), and all 30 symbols appear.
- **Plaintext transposition / Vigenère ruled out:** Overall index of coincidence is **`0.03789`** (`N=196` letters, `31` raw distinct symbols (`30` if `β` and `ß` are merged as one glyph)), matching random/codebook traffic over ~30 symbols (`0.0333`) rather than German prose (`0.0762`). Periodic IC sweep across periods 1–12 shows no plaintext spike.
- **Position-2 codebook signature:** Position 2 yields **`chi2 = 67.94`** (`df=29`, `IC = 0.06037`, `20/30` distinct), far more concentrated than positions 0, 1, and 3 (`44.67`, `22.63`, `39.78`).

## Messages Transcribed (50 Groups: 49 Clean + 1 Overstruck)

| ID | Frame | Log p. | Time (PM) | From → To | Time Group | Address | Indicator | Closing | Groups |
| --- | ---: | ---: | --- | --- | --- | --- | --- | --- | ---: |
| `cat12002-01` | 707 | 95 | 2:16 | `vå` → `wi` | `0155` | `βmf βpv βll` | `chif o` | `β βkf` | 11 |
| `cat12002-02` | 720 | 108 | 2:53 | `pl` → `sk` | `1210` | `βgm βna βgl` | `chif` | `β βsp` | 17 |
| `cat12002-03` | 722 | 110 | 3:21 | `pl` → `sk` | `1444` | `βna βll` | `chif` | `β βwk` | 8 |
| `cat12002-04` | 731 | 119 | 11:10 | `pl` → `sk` | `2151` | `βgü βwm βgm` | `chif` | `β βsp` | 14 |

Detailed verbatim transcriptions and paleographic flags (Kurrent `u`-breve vs. umlaut `ü`, `β`/`ß` vs. `p`, and the overstruck 5-character line `sβlgü` on frame 720) are recorded in `cat12002_groups.tsv`.

## Why Unsolved / Escalation Hook

With **49 clean groups** and **0 exact repeats**, this four-message sample sits far below unicity for a four-letter codebook under an unrecovered November 1916 `CHIF` *Geheim-Umsetztafel*. Only two published FVB intercepts exist on `ww1ciphers.com` (`T1022 r1249 ff.0334, 0336`, September 1916 keys *Signal* / *Sehrohr*), without a machine-readable FVB vocabulary. Escalating to mine additional `chif` messages from the remaining **753 frames** of NARA `T1022 roll 411`—or consulting the surviving FVB codebook (`TNA ADM 137/4387`)—provides a clear path to recovery.

## Primary Source Provenance (Local NARA Scans, Not Mirrored)

| Frame | Filename | NARA Object ID | Bytes | SHA-256 |
| ---: | --- | --- | ---: | --- |
| `707` | `T1022-0411-00707.tif` | `336181070` | `44,211,982` | `4381de16c8b0dbb34d55f98aec5a63157d8bbc81cd34da3c6a92d2f3bcd63a7c` |
| `720` | `T1022-0411-00720.tif` | `336181083` | `44,324,622` | `45320c80144d52f819f81e07df5ebe3a9f76390830c3bfe7a9736ef6eaed58dc` |
| `722` | `T1022-0411-00722.tif` | `336181085` | `44,324,622` | `c49d51c7bd3a7d6b379044b59b5b564aa49347ef8468325d3d2e81badaf7f4ce` |
| `731` | `T1022-0411-00731.tif` | `336181094` | `43,231,494` | `5453221d54e0d7fe2077f5a227fe9ca2074355c1c1908d24614120286e0c51b8` |

## Reproducibility

```text
python -B verify_cat12002.py
```
