# Catalogue #11664 — Cape Verde Coded Telegram No. 99 (7 July 1916)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken codebook — **no plaintext break**)  
**License:** MIT License (see `LICENSE`)  
**Source:** Museu da Presidência da República, Arquivo António José de Almeida, `PT/MPR/AAJA/CX232/0077` (Archeevo ID `168666`, Representation `182677`, 2 leaves).  
**Sender / Recipient:** Abel Fontoura da Costa, Governor of Cape Verde (Praia) → Minister of the Colonies, Lisbon (António José de Almeida).  
**Header:** `Modêlo n.º 72 | Est. C. dos Tel. de Lisboa -7. JUL 16 | N.º 299 | Palavras 70/68 em 7 às 19 h | de Praia | Via govt sw`.

## 1. Summary

High-resolution dissemination JPEGs of both leaves of `doc077` (`mpr_apaja_cx_232_doc077_001.tif` and `002.tif`) were retrieved via Archeevo's public REST API and transcribed alongside an 11-record neighbor sweep (`PT/MPR/AAJA/CX232/0072–0082`, IDs `168661–168671`).

The telegram mixes cleartext Portuguese concerning food-supply difficulties in Cape Verde (`condições alimentação provincia dificílimas`) and shipping/transit via São Vicente (`tocando aqui sem passagens`, `avisaria Vexca Sanvicente`) with **4- and 5-digit numeric codebook groups** (`21` coded slots: **`18` clear occurrences / `15` unique clear groups**, range **`1050–41761`**, `1` partially occluded behind watermark bars `[8870?]`, `2` fully occluded behind the `"da República"` watermark `[wm-1]`, `[wm-2]`). Two groups carry an explicit plural **`-S` suffix** (`40362S`, `34755S`).

No codebook key is recovered; all numeric code groups remain strictly **`UNDECODED`** pending recovery of the 1916 Portuguese *Ministério das Colónias* codebook.

## 2. Transcription of `PT/MPR/AAJA/CX232/0077`

### Leaf 1 (`doc077_574236.jpg`)

```text
Ministro Colonias Lisboa
Urgente 99  8534  784. em 10 abril telegrafei
Vexca 10699  18890  2040  [wm-occluded]  Vexca
15635 comigo ponto condições alimentação provin-
cia dificílimas autoridades  40362S  34755S
sempre  6421  15856  1050  5889  tocando aqui sem
```

### Leaf 2 (`doc077_574235.jpg`)

```text
passagens aproveitai 8164 e quando tivesse 1906 po-
der  41761  1050  avisaria  Vexca  Sanvicente  assim
ficariamos  [8870?]  1050  e  [wm-1]  [wm-2]  deixaria ser
aqui preciso  41761  14737  tambem aguardo
ordens urgentes Vexca
Governador
```

- Repeated groups in `doc077`: **`1050` (`3×`)**, **`41761` (`2×`)**.
- `99` is the originating telegram number; `784.` is a plaintext reference telegram number (distinct from codebook groups).
- Watermark-occluded text on leaf 1 line 3 and leaf 2 line 3 (`[wm-1]`, `[wm-2]`) is withheld honestly without fabrication.

## 3. `CX232` Same-Day Neighbor Sweep (`11` records, `4` fully inspected)

| Ref | ID | Date | Origin | Inspected | Status |
|---|---:|---|---|---|---|
| `CX232/0076` | `168665` | 1916-07-07 | Portuguese Guinea (Bolama) | Full 2 leaves | Same codebook family (`11` slots, **`10` clear**, range **`1531–46222`**, `10963` `2×`, `1` partial `[35478?]`) |
| `CX232/0077` | `168666` | 1916-07-07 | Cape Verde (Praia) | Full 2 leaves | Target (`21` slots, **`18` clear**, range **`1050–41761`**, `1050` `3×`, `41761` `2×`) |
| `CX232/0078` | `168667` | 1916-07-07 | Portuguese Guinea (Bolama) | Full 1 leaf | Cleartext (ref `784`, *capitão Pizarro residir Guiné*) |
| `CX232/0079` | `168668` | 1916-07-07 | Mozambique | Full 1 leaf | Cleartext (ref `908` / `782`, export value request) |
| `CX232/0072–0075, 0080–0082` | `168661–168671` | 1916-07-04 to 07-10 | Angola, India, Niassa, Mozambique | Metadata only | Cataloged in `cat11664_neighbors.tsv` |

**Cross-colony codebook link:** Both `0077` (Cape Verde) and `0076` (Portuguese Guinea) were received in Lisbon on `7 July 1916` on `Modêlo n.º 72` forms and use 4- and 5-digit groups bounded below `50,000` (`1050–41761` and `1531–46222`, respectively; `0` exact group overlaps between the two short messages, consistent with distinct subjects). Note `40362S` (`0077`) and `40394` (`0076`) sit near each other in the `403xx` block.

## 4. Reproduction & Local Source Digests

Run `python -B replay_cat11664.py` (read-only by default; pass `--write` to regenerate JSON/TSVs) and `python -B verify_cat11664.py`. Raw scans remain local only and are not bundled.

| Local Source File | Bytes | SHA-256 |
|---|---:|---|
| `doc077_574236.jpg` | 601534 | `0d58b538aea9f1556f3f7fb6e72a041d458be972c4d4103bfd7596e55b108760` |
| `doc077_574235.jpg` | 608554 | `ada8c5b99bea12edd58c06da58d9763f65b8f66f22c6b86217ac773a5a757fee` |
| `sib_0076_574294.jpg` | 575994 | `81357dfc081565eb7df8e366bec818b6fb26bc2a8e3696f5a15b31c6660ad5c8` |
| `sib_0076_574295.jpg` | 556113 | `bda0c7bf231c8577bb07661a022bb2fa2a7aec84fa19e07104c0506d4446a72d` |
| `sib_0078_574260.jpg` | 600753 | `5df0f6713ab19533fed832258523bd03f488c7d1638fc0fb1b6a64a9c063eeba` |
| `sib_0079_574188.jpg` | 673882 | `b698b03dfbd55d855e7613698bbcd718d7bf7961f1db47f93cba5a93e324a3e6` |
| `desc_168666.json` | 5608 | `55e6215ee78d828e795401daf934188d63008a6a22b911d8ffb15df8044b9d22` |
| `cx232_neighbors.json` | 3669 | `8ca9de80b5709f0c448f8dd272905cde3afe2b4012f4395bf2280fa435b10bb6` |
