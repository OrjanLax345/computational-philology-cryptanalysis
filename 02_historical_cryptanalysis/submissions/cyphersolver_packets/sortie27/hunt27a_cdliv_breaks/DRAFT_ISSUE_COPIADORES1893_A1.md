# Mexican *Secretaría de Hacienda* 1893–1895 *Copiadores* (cat. #10820, #10823–#10825): 6-year earlier continuity of `targets/nunez1899/` + #2942

**Status:** **decoded in part, not read** (codebook continuity note; zero CEHM images attached).  
**License:** All transcripts, JSON data, and the replay script accompanying this note are released under the **MIT License**.  
**Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), open online viewer; reference keys from `targets/nunez1899/` (`key_frozen.tsv`, `key.tsv`) and `clave_hacienda_1899_1900.tsv` (`#2942`).

## 1. Key Finding & Statistical Evidence

Four outgoing press-copy telegrams in Limantour's *Copiadores* dated **11–15 Aug 1893** and **19 Nov 1895** match the combined `targets/nunez1899/` ∪ `clave_hacienda_1899_1900.tsv` vocabulary (`225` unique entries):

- **Combined key (`225` unique entries — `targets/nunez1899/` ∪ `#2942`):** **`7` exact occurrences (`6` unique exact types / `52` tested non-clear types) + `5` strict inflectional stems** → **`p_10k = 1.088e-03`, `p_50k = 1.416e-07`**.
- **Pre-existing `targets/nunez1899/`-only sensitivity (`130` unique entries, independent of `#2942`):** **`5` unique exact types / `52` tested** (`abrego`, `desvario`, `consulto`, `tornaguia`, `baba`; excludes `impulsar`, which is a stem in `nunez1899` via `impulsarlo`/`impulsese`/`impulsa`) → **`p_10k = 5.81e-04`, `p_50k = 2.79e-07`**.

These results support **8-year continuous use** of the same *Secretaría de Hacienda* private codebook (`1893 → 1895 → 1899 → 1900`).

## 2. Verbatim Transcripts & Per-Telegram Matches

| Cat # | Date | Shelfmark | Exact | Stems | Matches |
|---:|---|---|---:|---:|---|
| `10820` | 1893-08-11 | `CDLIV.Copiadores.Ministro-I.1.Libro2.387` | 2 (1 uniq) | 1 | `abrego = Ud.` (**2×**, `nunez1899` `9930`); `imprima ~ imprimen = hable` (`#2942` `10761`) |
| `10823` | 1893-08-14 | `CDLIV.Copiadores.Ministro-I.1.Libro2.427` | 3 (3 uniq) | 4 | `desvario = conducto` (`9922`), `consulto = asunto` (`9929`), `impulsar = hacer` (`#2942` `10763`, stem in `nunez1899`); stems `imprimale ~ imprimen = háblele`, `divaga ~ divagaria = conviene` (`9922`), `emaneme ~ emanarle = dígame` (`9922`), `cocen ~ cocer = aluden` (`9930`) |
| `10824` | 1893-08-15 | `CDLIV.Copiadores.Ministro-I.1.Libro2.441` | 1 (1 uniq) | 0 | `tornaguia = situacion` (`nunez1899/key.tsv` `9928`) |
| `10825` | 1895-11-19* | `CDLIV.Copiadores.Ministro-II.3.Libro5.516` | 1 (1 uniq) | 0 | `baba = a` (`9930`) — *series-mate caveat below* |

*\*Caveat on `#10825`:* The leaf reads `Noviembre 19.` (year `1895` from `Libro5`) and has only **1 short exact hit (`baba = a`)** plus the token `harvest` (cf. `harvest colonial = 5% anual` in `#10763`). It is included conservatively as a `Limantour → Camacho` series-mate rather than standalone proof of the 1895 codebook.

### Verbatim Spanish Ciphertexts

- **`#10820` (`CDLIV.Copiadores.Ministro-I.1.Libro2.387`, 11 Aug 1893):**
  > `Gastando aun procintos-omisiones embajadas imprima abrego con Crossing, y detengo en majestad de abrego para roturar ni nansa del desinfect ó el del disparity ó impedir tomador teoria convenga.`
- **`#10823` (`CDLIV.Copiadores.Ministro-I.1.Libro2.427`, 14 Aug 1893):**
  > `Si Crossing gasta coracha imprimale recreo desvario triaste tenso pues pendiendo consulto el Berlin divaga penar su pesario colo de impulsar ropilla. Emáneme si dibuja verdugos informe boomerang cravat cadet cocen pulgosos.`
- **`#10824` (`CDLIV.Copiadores.Ministro-I.1.Libro2.441`, 15 Aug 1893):**
  > `Suspenda ropilla nigua reconto en claro embreadura tornaguia. Puede Ud. obrar con nuevos dedicados de craunch como con anteriores.`
- **`#10825` (`CDLIV.Copiadores.Ministro-II.3.Libro5.516`, 19 Nov 1895):**
  > `Fattiness son diversos baba defensor estímulo relajo engraso harvest.`

## 3. Negative Commercial-Codebook Check (`#10821–#10822`, `#10828–#10829`)

*Caslob* (`#10821–#10822`, 12 & 14 Aug 1893) and *Borthwick* (`#10828–#10829`, 8 Aug 1893) were tested against *A.B.C. Universal Commercial Electric Telegraphic Code* 4th Ed. (1881) and 5th Ed. (1901) and *Western Union* (1901). Although dictionary words overlap, raw commercial meanings fail English grammar and London Stock Exchange context (e.g. `jaspear = "If you will not join"` inside `"friendly jaspear between you and cendre"`, `anthem = "Shall I (we) submit the matter to arbitration"` before `"to me a breach"`, `aloud = "I (we) will allow you"`). They appear to use private/custom codes over ABC/WU wordlists rather than raw commercial editions.

## 4. Source Image SHA-256 Hashes (Not Redistributed)

| Cat # | Leaf | SHA-256 |
|---:|---|---|
| `10820` | `CDLIV.Copiadores.Ministro-I.1.Libro2.387` | `e34606e5c1b97538903f075129180ebf011ef958b6783dc1a18d0158862810c2` |
| `10821` | `CDLIV.Copiadores.Ministro-I.1.Libro2.420` | `d365bc3101a8e362d49921cbac5c59bdd3ad2a79e08b26b8b1719f19170dca71` |
| `10822` | `CDLIV.Copiadores.Ministro-I.1.Libro2.426` | `4aa0afa9531557a98d29fd02ae8311987b15f4e69565ef1123788389c19c6ff4` |
| `10823` | `CDLIV.Copiadores.Ministro-I.1.Libro2.427` | `813f87a7f1fdcab92289eb0f5292ef7df0e9338be78542c9e783b80543c3bbaf` |
| `10824` | `CDLIV.Copiadores.Ministro-I.1.Libro2.441` | `8334f459180c901b389f4e7c1ff105f6e72cb0a8d21956e72f10d4cd19aba7da` |
| `10825` | `CDLIV.Copiadores.Ministro-II.3.Libro5.516` | `f8a9ec44012d7c817cee9a68404e62daa6363b283e4c4a921df02278138c7ab2` |
| `10828` | `CDLIV.Copiadores.Ministro-I.1.Libro2.342` | `454b97345f8289ae7e69d0ea1e8bbadd733e3675e9ea69b753d2816407222dc8` |
| `10829` | `CDLIV.Copiadores.Ministro-I.1.Libro2.343` | `eb7faade778174202ed775da8c19d1532f0ec386bd66423a7bd7360aece6f3e6` |
