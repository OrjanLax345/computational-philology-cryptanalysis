# CDLIV Libro 4 (14 August 1895): Limantour to Luis Camacho (`#11427`) — Full Transcription & Traffic Card

**Verdict:** `TRAFFIC_CARD_ONLY` (external-key sub-partial match: `2/16` unique codewords decoded, `0` new key entries recovered; archive-only; MIT License)  
**Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), *Copiadores Ministro-II.2, Libro 4* (14 August 1895), record `254132`. Zero copyrighted scan images are redistributed; SHA-256 digests are listed inline below.  
**Prior Project References:** `docs/solve/11427.html` (previewed only the first 9 words: *"Sirvase emanar Marcador en esa sabio igualo no castra"*); `targets/nunez1899/key_frozen.tsv` (`90` entries), `targets/nunez1899/key.tsv` (`130` entries), and `clave_hacienda_1899_1900.tsv` (`225` combined unique entries).

## 1. Executive Summary

1. **Live Gate-1 Check (`dbourdeau/cyphersolver`):** Query `11427` returned **`0` hits** (`clean`).
2. **Full Pixel-Verified Transcription (`30` body tokens, `+21` newly transcribed words beyond `docs/solve/11427.html`):** Leaf `CDLIV.Copiadores.Ministro-II.2.Libro4.244.0001.jpg` is a clear single-sided wet-transfer press copy (`.0002.jpg` returned `HTTP 404`).
3. **Strict Programmatic Decode (`targets/nunez1899/key_frozen.tsv`, zero guesses):**
   - **`sabio = que`** (**2×**, lines 2 and 4; attested in `9922, 9929, 9930`).
   - **`igualo = Gobierno`** (**1×**, line 2; attested in `9922, 9930`).
   - **Strict totals:** `13` clear Spanish/proper-name tokens + `3` exact key-table code occurrences (`2` unique types) = **`16/30` (`53.3%`)** body tokens; **`3/17` (`17.6%`)** code occurrences (`2/16` = **`12.5%`** unique code types).
   - **Syntax corroboration:** Line 2 reads *"en esa **que** **Gobierno** no [castra]"* and line 4 reads *"mas [polemista] **que** [saltadora] parte"* — grammatically seamless Spanish clause structure.
4. **Statistical Significance (exact binomial upper tail vs `225`-entry combined Hacienda key):**
   - `3/17` occurrences: `p_10k = 6.115e-03`, `p_20k = 8.603e-04`, `p_50k = 5.910e-05`.
   - `2/16` unique types: `p_10k = 4.930e-02`, `p_20k = 1.368e-02`, `p_50k = 2.330e-03`.
5. **Separate Stem Candidates (NOT counted in strict decode totals):**
   - `emanar` (L1) is adjacent to `emanarle = decirle` (`targets/nunez1899/key_frozen.tsv`, `9922`); *"Sírvase [emanar~decir] Marcador"*.
   - `insudo` (L5) is adjacent to `insuden = importen` (`clave_hacienda_1899_1900.tsv`, `10763`); verified pixel-by-pixel on `crop_insudo.png`.
   - `teoria` (L6) sits next to `teorico = Segundo` (`10763`), kept strictly open because part of speech differs.
6. **Neighbor Sweep (`Libro4.240–243, 245, 247–248`; `246` HTTP 404):** All 7 accessible leaves are routine clear-Spanish correspondence (Aug 13–14, 1895; leaf `241` is a very faint press copy). Zero additional cipher leaves or clear parallels found.

## 2. Verbatim Transcript & Strict Programmatic Decode

**Header:** `Agosto 14.` | **Addressee:** `Camacho` / `Londres.` | **Signature:** `Limantour`

| Line | Verbatim Transcription | Strict Decode (clear + exact key only; open in `[brackets]`) |
|---:|---|---|
| 1 | `Sírvase emanar Marcador` | Sírvase [emanar] [Marcador] |
| 2 | `en esa sabio igualo no castra` | en esa **que** **Gobierno** no [castra] |
| 3 | `emplaza de James Ford sino peinándole` | [emplaza] de James Ford sino [peinándole] |
| 4 | `mas polemista sabio saltadora parte` | mas [polemista] **que** [saltadora] parte |
| 5 | `tose insudo proceres al hacerse efectivas` | [tose] [insudo] [proceres] al hacerse efectivas |
| 6 | `teoria prescribe picaporte catarros` | [teoria] [prescribe] [picaporte] [catarros] |

## 3. Token-by-Token Table & Alphabetical Brackets (225-Entry Hacienda Key)

Full TSV: `cat11427_tokens.tsv`. Bracket bounds are strictly unverified alphabetical neighbors from the 225-entry Hacienda codebook.

| # | Line | Token | Class | Strict Decode | Bracket Lo | Bracket Hi |
|---:|---:|---|---|---|---|---|
| 1 | L1 | `Sírvase` | `clear_spanish_or_name` | Sírvase | — | — |
| 2 | L1 | `emanar` | `open_codeword` | — | eligira=deberá | emanarle=decirle |
| 3 | L1 | `Marcador` | `open_codeword` | — | litiandose=interesandose | mason=Ley |
| 4 | L2 | `en` | `clear_spanish_or_name` | en | — | — |
| 5 | L2 | `esa` | `clear_spanish_or_name` | esa | — | — |
| 6 | L2 | `sabio` | `exact_key_decode` | que | — | — |
| 7 | L2 | `igualo` | `exact_key_decode` | Gobierno | — | — |
| 8 | L2 | `no` | `clear_spanish_or_name` | no | — | — |
| 9 | L2 | `castra` | `open_codeword` | — | cardo=adelanto | cebador=Agente |
| 10 | L3 | `emplaza` | `open_codeword` | — | embojo=definitivo | emulsion=deposito |
| 11 | L3 | `de` | `clear_spanish_or_name` | de | — | — |
| 12 | L3 | `James` | `clear_spanish_or_name` | James | — | — |
| 13 | L3 | `Ford` | `clear_spanish_or_name` | Ford | — | — |
| 14 | L3 | `sino` | `clear_spanish_or_name` | sino | — | — |
| 15 | L3 | `peinándole` | `open_codeword` | — | pareciendo..=ocasionandonos | pinche=origine |
| 16 | L4 | `mas` | `clear_spanish_or_name` | mas | — | — |
| 17 | L4 | `polemista` | `open_codeword` | — | pleno=para | portado=Pasado |
| 18 | L4 | `sabio` | `exact_key_decode` | que | — | — |
| 19 | L4 | `saltadora` | `open_codeword` | — | sabio=que | saquee=ratifique |
| 20 | L4 | `parte` | `clear_spanish_or_name` | parte | — | — |
| 21 | L5 | `tose` | `open_codeword` | — | torrejones=sobrantes | transitos=sorteos |
| 22 | L5 | `insudo` | `open_codeword` | — | insuden=importen | interino=imposible |
| 23 | L5 | `proceres` | `open_codeword` | — | presta=pide | pulsome sepultable=Me permito recordarle |
| 24 | L5 | `al` | `clear_spanish_or_name` | al | — | — |
| 25 | L5 | `hacerse` | `clear_spanish_or_name` | hacerse | — | — |
| 26 | L5 | `efectivas` | `clear_spanish_or_name` | efectivas | — | — |
| 27 | L6 | `teoria` | `open_codeword` | — | sustento=responsabilidad | teorico=Segundo |
| 28 | L6 | `prescribe` | `open_codeword` | — | portado=Pasado | presta=pide |
| 29 | L6 | `picaporte` | `open_codeword` | — | pareciendo..=ocasionandonos | pinche=origine |
| 30 | L6 | `catarros` | `open_codeword` | — | cardo=adelanto | cebador=Agente |

## 4. Source Image SHA-256 Digests (Not Redistributed)

| File | Shelfmark | Date | Role | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| `CDLIV.Copiadores.Ministro-II.2.Libro4.244.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.244` | 1895-08-14 | primary_cipher_telegram | 1,975,116 | `98a16c9aafd5cee405276a2a1196797310920aa06adcc551973af291b3fb0b44` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.240.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.240` | 1895-08-13 | clear_spanish_letter | 1,954,473 | `5eb541e5ab8bb0375fa737bec5bbd903cedc98bc440e23862b038ce620ed44c7` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.241.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.241` | — | faded_copy_leaf | 2,367,468 | `8c065890d20fa8418c65a8650ad2afaa4cd7a5483ba99a66ce57bc02bc0c4bbc` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.242.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.242` | 1895-08-13 | clear_spanish_letter | 1,805,126 | `6a4c2e307e17e914ec04adb81b00e9b1d6de9b48cea72a46cd09bc182517bf2f` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.243.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.243` | 1895-08-13 | clear_spanish_letter | 1,935,044 | `81e38d971350dbe4d235125c0e643887281560bea91162a85d08c8797794fcb7` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.245.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.245` | 1895-08-14 | clear_spanish_letter | 2,078,627 | `b12e5130c72b1fa7df88f3293ab854b04a9f0763783e54325eb23485703c597f` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.247.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.247` | 1895-08-13 | clear_spanish_letter | 1,852,270 | `d8d8faa808668563419a2d6a9ae4b68989588dd67b93866bff44c2ed982b6fcf` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.248.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.248` | 1895-08-14 | clear_spanish_letter | 2,084,778 | `f6d1b502dc7b2d43792f1d7af4e8e26a8795a58e8520aad8ccb38ec7f1a85610` |

## 5. Reproducibility

- `python -B replay_cat11427.py` (stdlib only, read-only by default; expects `REPLAY_OK: 0 errors`)
- `python -B verify_cat11427.py` (standalone mirror-safe verifier; expects `VERIFY_OK: 0 errors`)
