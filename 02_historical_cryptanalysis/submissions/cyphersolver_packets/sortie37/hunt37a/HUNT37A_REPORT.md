# CEHM-Carso Mexican Arc: Olegario Molina → Limantour 1906 (`#11441–#11443` + Crib `100`) & Carranza 1913 (`#10743`)

**Verdict:** `PARTIAL_BREAK_MOLINA1906_SYLLABARY_PLUS_CARRANZA1913_RECON`
**License:** released under the **MIT License** (`LICENSE`).
**Image redistribution:** None. All scans are referenced strictly by public CEHM-Carso URLs and SHA-256 digests below.

## Summary

1. **Major Break — Olegario Molina → José Yves Limantour (Mar–Apr 1906, `CDLIV.2a.1906.3.98–101`, `Cat #11441–#11443` + unlisted crib `100`):**
   - Live Gate-1 check on `dbourdeau/cyphersolver`: `0` hits for `11441`, `11442`, `11443`, `Olegario Molina`, and `CDLIV.2a.1906.3`.
   - **`CDLIV.2a.1906.3.100` (`4 Apr 1906`)** carries an **unlisted contemporary typewritten plaintext** right below its cipher line (*"Refiérome á su telegrama de ayer. Deseo á Ud. un feliz viaje. Complaceráme saludarle París. Salud."*), directly locking **14 distinct codes (15/15 = 100.0% exact crib match)**.
   - The system is a **strictly alphabetical Spanish syllabary (`1..~332`)** plus a **suffix section** (`347 = cion`, `353 = ento`) and a **common-word/nomenclator section** (`500+`, e.g., `557 = Ud.`). Structurally analogous to `diaz1886`, but a completely different table (`21 = a` here vs `150 = a` in `diaz1886`; `0` overlap with `limantour1905` word-codes or `limantour1909` 2-digit codes).
   - Expanding strictly via `+1` consecutive syllable increments (`62–65`, `85–86`, `134–137`, `200–201`, `204–208`, `240–244`, `269–274`, `276–279`, `315–316`) and repeated cross-document phrases (`mil pesos` 3×, `veinte mil` 2×, `pagar` 2×, `dispuesto a vender`, `mi oferta`, `pagos`, `no tengo indicación`, `hacer`, `capital banco`) recovers **46 entries** (`14` crib-proven, `30` cross-doc verified, `2` tentative `41=au, 64=ci`) with **0 alphabetical monotonicity violations** across all 43 syllabary entries (`21..331`).
   - Strict deterministic coverage: **`112/138` (`81.2%`)** across all 4 Molina telegrams (`15/15 = 100.0%` crib, `24/26 = 92.3%` on `#11443`, `30/38 = 78.9%` on `#11442` p.1, `34/44 = 77.3%` on `#11441`, `9/15 = 60.0%` on `#11442` p.2).
   - 16 neighboring items in `CDLIV.2a.1906.3.{85..97, 102..104}` were inspected: **0** additional cipher telegrams.
   - **Pixel-fidelity notes:** Literal digits `130` (`M98_L1`, likely slip for `110=es` in *está*), `24` (`M98_L6`, cf. `204=n`), `88` (`M98_L7`), `40` (`M99_L6`, left unassigned rather than forced to `110=es`), and `35` (`M101_L4`, confirmed `35` on 2.5× crop; possibly clerk slip for `65=co` in *Yucateco*) are preserved verbatim in the TSV/JSON without silent edits.

2. **Unsolved Recon — Carranza 1913 (`Cat #10743`, `XXI.1.112.1`, 21 Apr 1913, *J. A. de la Garza* → Venustiano Carranza, 4 pp.):**
   - Live Gate-1 check: `0` hits for `10743` and `XXI.1.112.1`.
   - Transcribed 3 short 2-digit runs (`18` tokens, `14` distinct codes `51..99`) from pp. 1–2 (pp. 3–4 contain zero cipher tokens; signed *J. A. de la Garza*).
   - Cross-checked (column 0 only) against `carranza1914` (`Clave Extra 3`) and `gonzalez1913`: neither yields coherent Spanish.
   - 7 neighbor dossiers (`XXI.1.{109..111, 113..116}.1`) checked: **0** additional cipher letters. Recorded honestly as `unsolved_recon_only`.

## Molina 1906 Coverage by Document

| Shelfmark | Decoded / Total | Coverage |
|---|---:|---:|
| `CDLIV.2a.1906.3.98` | 34 / 44 | 77.3% |
| `CDLIV.2a.1906.3.99 p.1` | 30 / 38 | 78.9% |
| `CDLIV.2a.1906.3.99 p.2` | 9 / 15 | 60.0% |
| `CDLIV.2a.1906.3.100` | 15 / 15 | 100.0% |
| `CDLIV.2a.1906.3.101` | 24 / 26 | 92.3% |

## Molina 1906 Line-by-Line Strict Decode

| Line | Raw Cipher | Strict Deterministic Decode |
|---|---|---|
| `M98_L1` | `272.557.130.276.86.` | `si Ud. [130] ta di` |
| `M98_L2` | `269.244.110.279.21.315.204.` | `s pu es to a ve n` |
| `M98_L3` | `85.258.330.222.260.332.` | `de r [330] [222] [260] [332]` |
| `M98_L4` | `65.64.105.29.315.169.277.201.` | `co ci en [29] ve in te mi` |
| `M98_L5` | `186.515.240.134.258.86.116.` | `l [515] pa ga r di [116]` |
| `M98_L6` | `201.186.241.273.269.200.24.` | `mi l pe so s me [24]` |
| `M98_L7` | `274.21.88.269` | `su a [88] s` |
| `M99_L1` | `201.216.119.258.276.518.66.` | `mi o fe r ta [518] [66]` |
| `M99_L2` | `38.277.186.89.137.206.269` | `[38] te l [89] go [206] s` |
| `M99_L3` | `64.353.315.169.277.201.186.` | `ci ento ve in te mi l` |
| `M99_L4` | `241.273.269.515.240.134.258` | `pe so s [515] pa ga r` |
| `M99_L5` | `201.186.241.273.269.200.` | `mi l pe so s me` |
| `M99_L6` | `204.274.32.40` | `n su [32] [40]` |
| `M99_P2_L1` | `232.134.258.40.44.280.` | `[232] ga r [40] [44] [280]` |
| `M99_P2_L2` | `259.315.204.276.190.269.` | `[259] ve n ta [190] s` |
| `M99_P2_L3` | `240.137.269` | `pa go s` |
| `M100_L1` | `85.271.216.21.557.` | `de se o a Ud.` |
| `M100_L2` | `303.119.186.179.316.21.182` | `un fe l iz vi a je` |
| `M100_L3` | `240.261.269.` | `pa ri s` |
| `M101_L1` | `208-277-204-137-169-86-62-347` | `no te n go in di ca cion` |
| `M101_L2` | `152-63-258-543-41-198-353-62-` | `ha ce r [543] au m ento ca` |
| `M101_L3` | `242-276-186-46-204-65-331-62-` | `pi ta l ba n co yu ca` |
| `M101_L4` | `277-35` | `te [35]` |

## Carranza 1913 (`Cat #10743`) Cross-Check (Column 0 Only)

| Project Key | Col-0 Entries | Overlap (/14) | `P1_A` | `P1_B` | `P2_A` | Spanish? |
|---|---:|---:|---|---|---|---|
| `carranza1914 (Clave Extra 3)` | 60 | 7/14 | `mente-de-z-que` | `la-u-?-?-para` | `?-?-z-de-la-?-?-?-z` | No |
| `gonzalez1913` | 23 | 1/14 | `?-?-?-?` | `?-q-?-?-?` | `?-?-?-?-?-?-?-?-?` | No |

## Reproducible Verification

```bash
python replay_hunt37a.py
python verify_hunt37a.py
```

## Source Scan Inventory (SHA-256)

| File | Shelfmark | Role | Bytes | SHA-256 |
|---|---|---|---:|---|
| `002_mol_98_p1.jpg` | `CDLIV.2a.1906.3.98 p.1 (Cat #11441)` | `molina_primary_cipher` | 920495 | `870ff9832bc2b183224d4e0eb97a7f81f2ca22ca9c6ff86e124582c633d1a640` |
| `003_mol_99_p1.jpg` | `CDLIV.2a.1906.3.99 p.1 (Cat #11442)` | `molina_primary_cipher` | 754043 | `7b00035d8d27b5e94cbaf2d2e900111cd8cabe5fa3d4ab3dc6ed940630b5d35c` |
| `004_mol_99_p2.jpg` | `CDLIV.2a.1906.3.99 p.2 (Cat #11442)` | `molina_primary_cipher` | 702239 | `a74198dc54f1ddd8c5c2e876f69bf8f4e65df27650daf8734b0097da30e88700` |
| `005_mol_100_p1.jpg` | `CDLIV.2a.1906.3.100 p.1 (unlisted crib)` | `molina_plaintext_crib` | 735467 | `f5f413d8d9318694717f9ee2228492e536a961aafa47bccc05961a510e04a18d` |
| `006_mol_101_p1.jpg` | `CDLIV.2a.1906.3.101 p.1 (Cat #11443)` | `molina_primary_cipher` | 750348 | `b19f855dfc9d018ceebef86669380770fd6f95861b10a9966e94ad0128fac62e` |
| `001_mol_97_p1.jpg` | `CDLIV.2a.1906.3.97 p.1` | `molina_neighbor_clear` | 1324506 | `ad1651c19872352cce19837d7b89cea8d2880b604e48205b93bcd61247e56604` |
| `007_mol_102_p1.jpg` | `CDLIV.2a.1906.3.102 p.1` | `molina_neighbor_clear_cable` | 847515 | `661befb37746a3d449e9e5a1118e9782481334962ad50903e2e5977a38e3d9d5` |
| `008_mol_102_p2.jpg` | `CDLIV.2a.1906.3.102 p.2` | `molina_neighbor_clear` | 822892 | `37bbdadd7108756b14cb93ceee6b3f2c6cea488b463839c39a15fe1d43781712` |
| `001_112_1_p1.jpg` | `XXI.1.112.1 p.1 (Cat #10743)` | `carranza_primary_cipher` | 2359891 | `82138d11c0a9d18472b6b69438dceb1b41254518afa68887c24edd3da3d4a9ee` |
| `002_112_1_p2.jpg` | `XXI.1.112.1 p.2 (Cat #10743)` | `carranza_primary_cipher` | 2344900 | `6385903e52ba96db8580ac7e27b7f533b824918d43bbc097e61310411edf00b4` |
| `003_112_1_p3.jpg` | `XXI.1.112.1 p.3 (Cat #10743)` | `carranza_primary_clear` | 2252999 | `408e59b8cc46946d35e883245b1c404eaca28625b1c458b48b0e0c3a28dcf0e5` |
| `004_112_1_p4.jpg` | `XXI.1.112.1 p.4 (Cat #10743)` | `carranza_primary_clear_sig` | 2232989 | `0f7756f8d945125f9df9975e02d511a4dedbae7890f552a286b3df0944c9da5b` |
| `005_109_1_p1.jpg` | `XXI.1.109.1 p.1` | `carranza_neighbor_clear` | 1131322 | `419c4486d5f1875e36535859ab887c9a57a9c4a85d9b1c3f938203520eced2b3` |
| `006_110_1_p1.jpg` | `XXI.1.110.1 p.1` | `carranza_neighbor_clear` | 2594066 | `2a4bac02a2a0be5cf3b928b24c403ef365950c7372d0823894322fd0f8b36b12` |
| `007_111_1_p1.jpg` | `XXI.1.111.1 p.1` | `carranza_neighbor_clear` | 1870090 | `dd2c6b21cc7b03647fde02aba1424980a96851abb608cf3402ea5b4a3fb73b16` |
| `008_113_1_p1.jpg` | `XXI.1.113.1 p.1` | `carranza_neighbor_clear` | 2312268 | `2ffa7e76e741600e6ddaadd6129f048998bf3cad54d6a05d3a756064f495bf23` |
| `009_114_1_p1.jpg` | `XXI.1.114.1 p.1` | `carranza_neighbor_clear` | 2269055 | `27176158f9babe141d5f718e062c57b33b3111bbf56078f044539bd175409576` |
| `010_115_1_p1.jpg` | `XXI.1.115.1 p.1` | `carranza_neighbor_clear` | 2349112 | `e313cfffcfd649baf2bc83b93dfb5a5f364a81d245c96f4d4589fbdad48321dd` |
| `011_116_1_p1.jpg` | `XXI.1.116.1 p.1` | `carranza_neighbor_clear` | 2260950 | `b8c9819a1fd11bbf96e3139ef9b9abb2944704bd9d8f7255ccf2f05ae8d9bf67` |
| `mol_85_p1.jpg` | `CDLIV.2a.1906.3.85 p.1` | `molina_neighbor_clear` | 1362820 | `ccb05d8d3d258bb49298e05f5986c3e5031ee81a456272500b592beabf53a631` |
| `mol_86_p1.jpg` | `CDLIV.2a.1906.3.86 p.1` | `molina_neighbor_clear` | 1324632 | `760f97bc6d4f76b54e84b6226ae590aa9f80bfa8430f91bce91436bcaccfaa49` |
| `mol_87_p1.jpg` | `CDLIV.2a.1906.3.87 p.1` | `molina_neighbor_clear` | 767432 | `6a1ce45c2a95a5eece275305bac3a9c89655fddbb6e1b99549e291775d06302b` |
| `mol_88_p1.jpg` | `CDLIV.2a.1906.3.88 p.1` | `molina_neighbor_clear` | 1288344 | `688b547c52a5f6dc436a35223e754a02702b3b596b530719852b575a04b86276` |
| `mol_89_p1.jpg` | `CDLIV.2a.1906.3.89 p.1` | `molina_neighbor_clear` | 1277077 | `df9c924f5d6c7aee3f884413c78029a862fd989e62917e72e975872216d63255` |
| `mol_90_p1.jpg` | `CDLIV.2a.1906.3.90 p.1` | `molina_neighbor_clear` | 1004839 | `b50ea8641e9b6e5d9c5f8f34ff0272b485a88bc63b11695e75e7554d0a18e3c4` |
| `mol_91_p1.jpg` | `CDLIV.2a.1906.3.91 p.1` | `molina_neighbor_clear` | 1270573 | `44ae763125a47fa159a96a86cdc21d93b5d29c817961be6e2a0f1cf7da6b4a79` |
| `mol_92_p1.jpg` | `CDLIV.2a.1906.3.92 p.1` | `molina_neighbor_clear` | 708956 | `7d9e902142aebf57b19ab4a71d9ed06b2f17d70df69f9d8fc802a9ae831c4b2c` |
| `mol_93_p1.jpg` | `CDLIV.2a.1906.3.93 p.1` | `molina_neighbor_clear` | 1123711 | `d1fcfb7522e1c4b8dffee0310090c0beb092e24e120606513ca3ed7bc7c415bb` |
| `mol_94_p1.jpg` | `CDLIV.2a.1906.3.94 p.1` | `molina_neighbor_clear` | 1061119 | `0300744b2d84ffccf5d6b08c2538139ef42865e6cdd08139e2758cef296ff003` |
| `mol_95_p1.jpg` | `CDLIV.2a.1906.3.95 p.1` | `molina_neighbor_clear` | 1008329 | `c3c73746f5cd3deee7bb273703b777505055b6db9d040542e610d25a265321e2` |
| `mol_96_p1.jpg` | `CDLIV.2a.1906.3.96 p.1` | `molina_neighbor_clear` | 745039 | `6ec1da917cd5c422418e804739e85c0d26df87aefc69e5762355b1c850864c61` |
| `mol_103_p1.jpg` | `CDLIV.2a.1906.3.103 p.1` | `molina_neighbor_clear` | 183881 | `fc7158e95aea4f42460cbc83c877be17d5d2bd9706e2c12743746ccd57955dcd` |
| `mol_104_p1.jpg` | `CDLIV.2a.1906.3.104 p.1` | `molina_neighbor_clear` | 821802 | `6fe32b00abf8bc5bbb58062cc6d1d3eeb74ce1be7f087bdbfd2eb6fd56c32ff7` |
