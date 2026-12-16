# WWI Undeciphered Ciphers — Wave 5 Complete Vault Sweep (`330` Untouched Intercepts)

A 4-agent parallel Wave 5 cryptanalysis campaign auditing the remaining **`330` untouched `ww1ciphers.com` intercepts** (`975 / 977` cumulative catalog coverage across Waves 1–5), verified via an independent raw-HTML Coordinator gate (`verify_wave5.py`) and zero-dependency portable verifier (`verify_standalone.py`).

## Quick Standalone Verification
```bash
python verify_standalone.py
```

## Main Report
- **[wwi_wave5_campaign_report.md](wwi_wave5_campaign_report.md)** — Full independently verified dossier unlocking **`9` brand-new WWI full plaintexts** (plus **`1` newly upgraded Wave-0 holdback `ID 7437`** and **`3` independently re-verified prior cracks `IDs 7436, 7438, 7439`** from [`../paaa_rz201_persian/`](../paaa_rz201_persian/)), **`17` packing/layer/transposition breaks**, **`10` new Hintze Code 27 glosses** + 3 re-datings, **June 1918 AFB 16-letter collapse (`ID 3204`)**, **Soviet Berlin `ID 3584` `PPP-LL`**, and exact catalog duplicates.

## Headline Brand-New Verified Results
- **`ID 7452` — Enver Pasha's Lost 24 Dec 1914 Telegram to Sheikh Senussi (`PAAA RZ 201/21289 img217`):** Upper-triangular 2-digit Ottoman Turkish (Arabic script) substitution reading **left-to-right** (`288/288 = 100.0%`, `z = +6.38σ`; only the trailing Rumi date `30 10 11` = `11/10/1330` reads RTL — resolving the 1916 stalemate of Sebastian Beck & Prof. Mittwoch, and conquering a pre-Wave-1 failure!).
- **`ID 7434` — Akaki Chkhenkeli, Georgian Delegation Berlin → Tiflis (18 Jun 1918, `PAAA RZ 201/7309 img289`):** `5×5` Polybius square `S-O-D-E-T × G-A-N-Z-I` (`155/155 = 100.0%`, `z = +6.27σ`).
- **`IDs 7330, 7334, 7338, 7339, 7341, 7347` — Six Ottoman Covert-Ops Cables (Hakki Pasha Berlin → Madrid, Oct 1915 – Apr 1916):** 34-entry odd-ending 2-digit Ottoman Arabic spelling cipher (`11=ي .. 71=و`, `z = +45.9σ..+60.4σ`), unlocking *Teşkilât-ı Mahsusa* Morocco (*Fâs*) operations, secret payments to exiled ex-Sultan Moulay Hafid, and Imperial Decree promotions for Lts. İsmet, Nuri, and Remzi.
- **`ID 3643` — FBI `NARA RG 65` WWI Spy-Archive Booklet:** Exact initial-letter mnemonic of the **Independent Order of Odd Fellows (I.O.O.F.)** (`26/26` letters + `7/7` commas = `100.0%`).
- **`ID 7437` (Newly Upgraded from Pre-Wave-1 Holdback):** Wahid al-Molk Nov 1916 Persian cable (`153/153 = 100.0%`, upgraded from `z = 4.95σ` in [`../unlocked_plaintexts_report.md`](../unlocked_plaintexts_report.md) to `z = +8.69σ` on `fa_rom_4gram.json`, alongside independent re-verification of its 3 previously solved siblings `IDs 7436, 7438, 7439`).
- **17 Packing/Layer/Transposition Breaks & Major Proofs:** TNA ADM 223/781 4-in-5 (`3366, 3504, 3505, 3512, 3513`, refuting Room 40, shared `6055 9341 9607`, `z = +18.55σ`); Ottoman 1918 4-in-5 (`4129–4134`); Swedish Berlin 1918 4-in-5 (`3600–3601`); Persian Moscow 1922 3-in-5 (`3628–3629`, `z = +10.37σ`); Bulgarian Washington Oct 1915 transposition + additive (`3613–3615`, `p = 1.69×10⁻²¹`); Soviet Berlin `ID 3584` `PPP-LL` (`93/93`, `p = 4.97×10⁻⁴⁸`); 10 new Hintze Code 27 glosses + 3 re-datings; June 1918 AFB 16-letter collapse (`ID 3204`, `z = -8.38σ`); and exact catalog duplicates (`3577==4146`, `3578==4147`, `3036==3037==3052`, `3038==3053`, `3041==3042==3043`).

## Contents
- `verify_standalone.py` — Zero-dependency standalone cryptographic verifier
- `scripts/` — [wave5_fetch_and_triage.py](scripts/wave5_fetch_and_triage.py), [wave5_fetch_remaining.py](scripts/wave5_fetch_remaining.py), [verify_wave5.py](scripts/verify_wave5.py)
- `data/` — [independent_wave5_verification.json](data/independent_wave5_verification.json), [results_w5_paaa_7430.json](data/results_w5_paaa_7430.json), [results_w5_ottoman_french.json](data/results_w5_ottoman_french.json), [results_w5_wireless_royal.json](data/results_w5_wireless_royal.json), [results_w5_hintze_admiralstab.json](data/results_w5_hintze_admiralstab.json), [wave5_corpus.json](data/wave5_corpus.json)
