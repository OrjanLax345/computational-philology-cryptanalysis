# Sortie 02B Follow-Up Packet — `targets/tellez1913/` (PR #2700 Follow-Up)

Addresses all **3 items** requested by Daniel Bourdeau in PR `#2700` merge comment [`#7854515807`](https://github.com/dbourdeau/cyphersolver/pull/2700#issuecomment-7854515807). All files are new additions (zero edits to existing `targets/tellez1913/` files), and every count is verified programmatically by `verify_tellez_sortie02.py` (exit `0`).

## 1. Clave #10 Letter Block (`codes < 51`) + Paragraph 3 Raw Decode

- **`clave10_letter_block_johansson.tsv`** (`25` codes `< 51` = exact set occurring in merged `clave10_1-30-15-49.runs`; `0` zero-occurrence entries):
  - **`24` fitted letters** (`4, 6, 7, 9, 10, 11, 12, 13, 14, 16, 21, 23, 24, 25, 29, 30, 31, 34, 35, 36, 37, 38, 42, 49`), with exact programmatically computed counts across Paragraph 3 (`count_p3`), Paragraphs 1–2 (`count_p1p2`), and Sheet 2 (`count_sheet2`), unshifted Bravo comparison column, and exact P3 run locations.
  - **`1` tentative code** (`2` = `a?`, marked `tentative` and kept `<2>` in the raw decode; cf. `R12`, `P2.L2`, `P2.L3`, `P2.L11`, `P2.L12`, `p2.L6`).
  - Scope note: covers all **`25` codes `< 51`** occurring in P3 (`clave10_1-30-15-49.runs`). **`7` additional `< 51` codes** (`8, 15, 18, 19, 27, 28, 40`) appear in the newly added P1–P2/Sheet 2 runs and remain unfitted for now.
- **`clave10_1-30-15-49_p3_decode.md`** (`33/33` exact ciphertext strings matching merged `clave10_1-30-15-49.runs`):
  - **Raw mechanical decode** strictly separated from the **cleaned Spanish reading** (Gate 4), with all inline clear text reconciled verbatim against `DLXXIII.1.30.15-49.0001.jpg` (incl. `R20` `cada mes más de [251] t[145]{es}` and `R33` `Espero que al llegar a Rodríguez tendré el gusto de verlo y hablaremos.`).
  - Transparently flags **`14` Clave #10-only provisional `>= 51` values** in `{...}` (NOT added to `proposed_24_values_johansson.tsv`), **`13` unresolved `>= 51` codes** left raw as `[N]`, tentative `<2>`, and raw clerk slips **`R05` `158 = {tan}`** (for `157 = ta` in *comprometamos*) and **`R22` `24`** (pencil-underlined on scan).
  - Classified honestly as **decoded in part** (core sense clear, not claimed as a 100% reading).

## 2. Remainder of `DLXXIII.1.30.15-49` (Paragraphs 1–2 & Sheet 2)

Transcribed directly from local native CEHM scans (`DLXXIII.1.30.15-49.0001.jpg` `1957×2521` and `.0002.jpg` `1957×2555`), with stain/watermark/tear-occluded tokens marked `?` honestly (zero guessing):

- **`clave10_1-30-15-49_p1p2.runs`**: **`62` runs, `447` groups** (`3` `?` tokens under blue water stain in `p1 P1.L4`).
  - **Verifies `194` cited in `proposed_24_values_johansson.tsv`:** `p1 P2.L8a` = `68 158 137 62 194` (*con tan poca fuerza*, where `194 = 195 − 1`). *(Cross-file note: merged `proposed_24_values_johansson.tsv` row `195` cited `194 in P2 L6`; on the native scan `.0001.jpg`, it sits on **`p1 P2.L8a`**.)*
- **`clave10_1-30-15-49_sheet2.runs`**: **`14` runs, `124` groups** (`5` `?` tokens occluded by watermark/torn right margin).
  - **Verifies `137` cited in `proposed_24_values_johansson.tsv`:** `p2.L1` = `137 67 35 11 107 112 24 ? 35 71 34 142 56 104 ?` (*pocos elementos de trabajo*, where `137 = 138 − 1`).

Note: `P1`/`P2` and Sheet 2 are supplied as **unverified single-pass transcriptions** (contributor eye-checked on zoomed native crops; no second reader yet) so every code cited in `proposed_24_values_johansson.tsv` can be checked directly from the folder.

## 3. Native-Scan 6× Check on `8 Oct 1913` (`DLXXIII.1.32.3-41.0001.jpg`) Line 3 (`107  [9]2 55 119 67`)

- **Proof plate:** `fig_tellez_8oct_L3_crop.png` (`1336×1581`, SHA-256 `58444faf74753dc6...` — mirror to `OrjanLax345/computational-philology-cryptanalysis` and link via raw URL; do NOT commit binary image to `dbourdeau/cyphersolver`).
- **What the pixels show:**
  1. Immediately left of `2` in `107   2 55 119 67`, there is a **very faint, light-struck typed `9`** (upright closed oval + curved lower tail, aligned to the exact x-height and baseline of `107` and `2`, matching the same-page typed `9` on line 2 directly above — see Panels B, C, and D).
  2. **Monospace pitch check** on line 3 confirms a missing character slot:
     - `1`→`0` (`107`): `17.5 px`; `0`→`7` (`107`): `24.5 px`; `5`→`5` (`55`): `22.5 px` (step ~`22 px`),
     - `2`→`5` (`55`): **`46.0 px`** (~`2` steps = 1 space + `5`),
     - `7` (`107`)→`2`: **`68.5 px`** (~`3` steps = 1 space + **`9`** + `2`).
  3. Because the strike is genuinely very faint beneath the diagonal pencil gloss *que* above, **we present the 6× RGB + contrast-stretched grayscale + 4× side-by-side plate cleanly and leave to the maintainer whether to confirm `92` (*guarnición*) or keep it marked as a doubt.**

## 4. Files & Verification

| File | Contents | Verifier |
|---|---|---|
| `clave10_letter_block_johansson.tsv` | `25` codes `< 51` (`24` fitted, `1` tentative `<2>`), `0` zero-occ | `verify_tellez_sortie02.py` PASS |
| `clave10_1-30-15-49_p3_decode.md` | `33/33` raw decode rows + separate cleaned reading | `verify_tellez_sortie02.py` PASS |
| `clave10_1-30-15-49_p1p2.runs` | `62` runs, `447` groups (`3` `?`); confirms `194` in `P2.L8a` | `verify_tellez_sortie02.py` PASS |
| `clave10_1-30-15-49_sheet2.runs` | `14` runs, `124` groups (`5` `?`); confirms `137` in `p2.L1` | `verify_tellez_sortie02.py` PASS |
| `fig_tellez_8oct_L3_crop.png` | 4-panel native-res / 6× RGB / stretched proof plate (`58444faf74753dc6...`) | visually verified + SHA checked |
| `tellez_sortie02_stats.json` | Machine-readable counts & plate SHA-256 | generated by verifier |
