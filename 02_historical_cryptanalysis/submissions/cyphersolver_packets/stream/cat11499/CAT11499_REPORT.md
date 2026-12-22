# Catalogue #11499 — Partial Break: Abraham Plata Triple-Layer Cipher (Morelia, 13 February 1879)

**License:** MIT License (see `LICENSE`).
**Verdict:** `PARTIAL_BREAK` (method: **`key from adjacent plaintext`**).
**Source:** AHSEDENA, Fondo Operaciones Militares, exp. `XI/481.4/11959`, PDF p. 21 (fol. 19, pencil 37), *Duplicado*, Morelia 13 Feb 1879 (rec'd Palacio 14 Feb 1879), signed *Abraham Plata*. `sedena_11959.pdf` (`179` pp., `30,897,307` bytes, SHA-256 `d184b602a6804ac62b35de374f165eb12091eb53dc496e2ab98e240921925b48`).

## 1. Summary & Honest Extent
Abraham Plata's 1879 Morelia–Mexico City correspondence uses a **3-layer hybrid cipher** combining:
1. **Numeric letter substitution (`132–160`):** **17 letters** recovered from 5 sibling cipher/clear witnesses in `exp. 11959` (PDF pp. 53/55, 77/78, 100/101, 124/125, 144).
2. **Lowercase letter substitution (`a–z`, `ch`, `ll`, `ñ`):** **14 letters** recovered from pp. 53/55, 77/78, and 144.
3. **Codebook numbers & cover words** (Mexican War Ministry dictionary family): **`cimbra` = `Coronel`** confirmed by **two independent witnesses** (pp. 100/101 + p. 144).

On target `p. 21` (**`26` cipher elements**):
- **`17/26 (65.4%)` cipher tokens decoded** — including **`16/16 (100.0%)` of all numeric- and letter-layer tokens** (`REMITIO`, `-S`, `RECORRIO`) plus **`cimbra` = `Coronel`**.
- **`9/26 (34.6%)` codebook tokens honestly left unresolved** (`1706`, `1941`, `1568`, `15 centavos`, `aldama`, `quintar`, `801`, `linage`, `507`) — blocked on the un-digitized dictionary/codebook (`needs-codebook`).
- **Active target key attestation split:** `11` resolved symbols active in `p. 21` = `3` attested `>=2×` + `8` singletons (`1×`), `0` zero-occurrence entries in `cat11499_key.tsv` (full witness tables in `cat11499_witness_key.tsv`).

## 2. Verbatim Transcription & Partial Reading (PDF p. 21)
- **Header:** *Sr. Srio. de Guerra*
- **L1:** *Dignese U decirme* `1706. 1941. 1568. 15 centavos`
- **L2:** `aldama, quintar` `150. 160. 144. 139. 152. 139. 147.`
- **L3:** `cimbra 801.` *de hacer* `linage 507. 151.` *que* `ll.`
- **L4:** `ch. y, 147. 150. 150. 139. 147.`
- **Signed:** *Abraham Plata*

### Decoded Text (Strict vs. Open Codebook Slots)
> *Dígnese U. decirme* `[1706] [1941] [1568] [15 centavos] [aldama] [quintar]` **`REMITIO`** **`Coronel`** `[801]` *de hacer* `[linage] [507]`**`S`** *que* **`RECORRIO`**.

**4× blind ink verification (T12):** The 6th token of `150.160.144.139.152.139.147.` was checked side-by-side at 2×–4× zoom against T10 (`139`) and T25 (`139`); it is unambiguously **`139` (`I`)**, **not** `159` (`D`), giving exact **`REMITIO`** (Spanish *remitió*, "remitted/sent").

## 3. Sibling Witness Proofs (`exp. 11959`)
| Witness Pages | Date | Verified Sample Alignments |
|---|---|---|
| pp. 53 / 55 | 23 Apr 1879 | `142.134.151`=LAS, `159.160.142`=DEL, `151.147.145`=SON; `l.w.s.ch`=SALE, `ch.s`=EL, `y.w.z.ñ`=CABO, `c.ll.w.o.y.v.l.ñ`=FRANCISO, `ll.w.g.ñ.l`=RAXOS |
| pp. 77 / 78 | 29 May 1879 | `LEVANTADAS`, `HANSIDO`, `CAPTURADOS`, `ENTREGADOS`, `COMPLETO`, `LADO`, `PRISCILIANO` (`154=V`) |
| pp. 100 / 101 | 14 Aug 1879 | `AYER` (`154=Y`), `PARAESACAPITALEL`, `HOYLOHACEEL` (`154=Y`); **`cimbra, galon` = `Coronel Jesus Garibay`** |
| pp. 124 / 125 | 22 Sep 1879 | `RELEVO` (`154=V`), `RURALES` |
| p. 144 | 2 Oct 1879 | `ENTE`, `DE`, `LA`; **`cimbra, c,ch,ll,o,w,o,d,e` = `Coronel Fernandez`**; `en el 507, 159, 160` |

*Note on `154` (`V/Y`):* On pp. 77 and 124, `154` decodes as `V` (*LEVANTADAS*, *RELEVO*), while on p. 100 `154` appears twice for `Y` (*AYER*, *HOY*). `154` does **not** occur on target p. 21.

## 4. Cross-References for the 9 Unresolved Codebook Tokens
- **`quintar` + `linage`:** Co-occur on PDF p. 77 L6 (`del 1720. linage, quintar =`, corresponding to clear p. 78 *"del 6º los que han sido entregados a esta Prefectura"*); conservatively left un-assigned 1-to-1 rather than guessed.
- **`15 centavos`:** Exact same phrase appears on PDF p. 120 L1 (`370. 15 centavos azul`); cf. `6 centavos` (p. 121) and `3 centavos` (pp. 143, 144).
- **`507`:** Appears as a codebook noun on PDF p. 144 L2 (`en el 507, 159, 160;` = *"en el `[507]` de"*), consistent with the plural `-S` (`151`) attached directly after `507` on p. 21!
- **`1706, 1941, 1568, aldama, 801`:** No clear match found in `exp. 11959` slips.

## 5. Reproduction
- `python replay_cat11499.py` (`EXIT 0`)
- `python verify_cat11499.py` (`EXIT 0`)
