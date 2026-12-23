# Catalogue 12015: Traffic Card — *Bismarck* Five-Letter Wireless with Greek Letters (20–21 Dec 1915)

## Summary

**Verdict: `TRAFFIC_CARD_ONLY`** — No codebook, key, or clear-text copy was found on `NARA RG 242, T1022, roll 240, ff. 545–556` or in online references. We completed full-resolution blind ink verification of both target messages (`nara242-060`, `nara242-061`), documented four concrete ink/context findings missed by the initial record, and quantified a strong positional-slot signature (`p = 0.00005`).

## Prior Art

- Initial record and transcriptions originate in `dbourdeau/cyphersolver` (`research/hunt_2026-12-22/nara_242/`, record `bismarck_5`). No codebook or decipherment was located.

## Primary NARA Scans Inspected (SHA-256)

| File | Frame | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `T1022-0240-00551.tif` | Roll 240 f. 551 (1915-12-20) | `49870902` | `b39dcbd65c9746faf902200c5bb98ff3f147041329c96604467c833475aac21f` |
| `T1022-0240-00552.tif` | Roll 240 f. 552 (1915-12-20) | `49870902` | `a35816b14b30838232961d275ac8d429c47c832836917e32ac90a38488b9b8f5` |
| `T1022-0240-00553.tif` | Roll 240 f. 553 (1915-12-21) | `49767222` | `a8293eee6fd910d613758828b1c272095c5765917af6440c9c854f83d1191024` |
| `T1022-0240-00554.tif` | Roll 240 f. 554 (1915-12-21..22) | `48781102` | `34bd03269e11da8def3102a8547505a6cfd72f1170de07059a8f562a3b6a7d91` |

## Corrections & Additions vs. Initial Record

- nara242-061 closing group (f.553R bottom): reads aεprl (matching opening aεprl), not aεpvl.
- nara242-060 (f.552R): includes end-of-message prosign γB after fbtmz (omitted upstream); opening '...' is specifically reception-gap annotation 've i ?' + blank '?'.
- Undocumented 12:50 pm partial repeat on f.554L (dbnt->dapn): tzεiq γp nzvfε pfrlz kitdl γp jdina, confirming nzvfε pfrlz kitdl and recording variant tzεiq vs f.553L tzviq.
- War diary f.549 (22 Dec 1915): notes no orders on the new wireless cipher system arrived by post ('Da mit Post keine Befehle über neues Chiffriersystem eingegangen sind').

## Verbatim Transcriptions (Ink-Verified)

- **`nara242-060` (`f.552R`, 20 Dec 1915, 6.42 pm, `1820`, `dbnt -> dapn`):**
  `ylpü jpkε [ve_i_?] [?] lbtmd mdybk vztgq pxhfp γp εdgmα shnüb fbtmz γB`
- **`nara242-061` (`f.553L–R`, 21 Dec 1915, 12.41 pm, `1120`, `dbnt -> dapn`):**
  `aεprl bzfqt adyεf pdbmw fnlqp vqbnt vεdnü mptif uzfvm vdüwy γp dεuzq mnyif kvεyi yqεzw lnpme kvεyi zdmtg vεgqm fqvim tzviq γp nzvfε pfrlz kitdl γp jdinα γk jpyiü dαnyt γp sεpvg vεdnü mnyif mptif azfvm vdüpy γp vεgqm jdfna γp lbrja dikyf kitvg γk dikyf mizvd nibvm obzdg fεpbq γp aεprl`
- **12:50 pm partial repeat (`f.554L`, 21 Dec 1915, `dbnt -> dapn`):**
  `tzεiq γp nzvfε pfrlz kitdl γp jdina`

## Structural Diagnostics (`nara242-061`, 43 five-letter groups, 36 unique)

- Global IC: **`0.0497`** (alphabet size `26` in `m61`, `28` combined with `m60`).
- Exact repeats: **`7`** instances across `7` types (`{'aεprl': 2, 'dikyf': 2, 'kvεyi': 2, 'mnyif': 2, 'mptif': 2, 'vεdnü': 2, 'vεgqm': 2}`), column-shuffled Monte Carlo (`20000` trials, seed `20261223`): **`p = 0.00005`**.
- Hamming-1 pairs: **`2`** (`[['azfvm', 'uzfvm'], ['vdüpy', 'vdüwy']]`), **`p = 0.00405`** (parallel clauses `vεdnü mptif uzfvm vdüwy` vs `vεdnü mnyif mptif azfvm vdüpy`).
- Positional inequality (`pos 1` IC = `0.1063`, only `11` unique chars; `ε` = `9/43`): **`p(IC[1]) = 0.00005`**, **`p(max IC) = 0.00005`**.
- Cross-message exact 5-letter overlap (`m60` vs `m61`): `0`.

| Position | IC | Unique chars | Top chars |
| --- | ---: | ---: | --- |
| pos 0 | `0.0642` | `17` | `v:7, m:5, a:4, d:4, k:4, f:3` |
| pos 1 | `0.1063` | `11` | `ε:9, d:7, i:6, z:5, n:4, q:3` |
| pos 2 | `0.0476` | `18` | `p:5, f:4, y:4, t:4, b:3, ε:3` |
| pos 3 | `0.0731` | `17` | `i:7, v:6, n:5, y:5, q:4, r:2` |
| pos 4 | `0.0642` | `17` | `f:7, m:6, g:4, l:3, t:3, ü:3` |

## Interpretation & Next Archival Lead

The sharp `pos 1` concentration (`ε, d, i, z, n` = 31/43), `7` exact repeats, and two parallel Hamming-1 phrase pairs point to a **position-structured five-letter naval codebook** (or statically substituted five-letter book) rather than a running-key or columnar transposition across groups. Check **BA-MA RM 5 / RM 65** (*Nordseevorpostenflottille* cipher orders referenced on `f.549`) and British **Room 40 / ADM 137** intercepts for 20–21 Dec 1915 (`dbnt -> dapn`, `1820` / `1120`).

## License

MIT License — Copyright (c) 2026. Free to use, modify, and distribute with attribution.
