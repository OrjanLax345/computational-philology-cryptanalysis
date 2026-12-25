### Bonus Update: Resolution of Cat #4536 `p3` (`10430.089 p3`, 3 January 1935 — *"indecifrável"*)

Cracking companion Guinea-Bissau target **Cat #4532** (`10428.198`, 5 Sep 1934 — filed separately) also solves the exact mystery of why Bafatá wired back **`"Rogo repetir telegrama 9 por este ser indecifravel"`** (`10430.089 p1`, 4–5 Jan 1935) before Bolama resent it in plain `"impressa"` (`p4`):

- In **September 1934** (`#4532` and Bafatá's reply `10428.200 p3–p4`), Bolama and Bafatá used the 1890 *Diccionario Cryptographico* rule **`code = rev(row) || (rev(page) + 11)`** *(reverse page first, then add 11)*.
- On **3 January 1935 (`#4536 p3`)**, Bolama's clerk **inverted the order of operations**, computing **`code = rev(row) || rev(page + 11)`** *(add 11 first, then reverse)*! When Bafatá tried to decode `74861` and `91331s` under the 1934 rule (`rev(page) + 11`), they produced garbage (`p. 58` and `p. 23`), rendering telegram 9 literally *"indecifrável"*.

Under **`rev(row) || rev(page + 11)`**, **`6/7`** groups of `#4536 p3` decode verbatim to the exact parallel Corubal Bridge message resent on `p4` (with `66502` mapping literally to `p. 194, r. 66 = Sua.`, an apparent clerk encoding error in the verb slot):

| # | Group | `rev(p_coded) - 11`, `rev(r)` | NYPL PDF p. | 1890 Book Entry | Reading |
|---:|---|---:|---:|---|---|
| 1 | `79801` | p. 97, r. 97 | 114 | `Vossa excellencia.` | **Vossa Excellencia** |
| 2 | `66502` | p. 194, r. 66 | 211 | `Sua.` | *(literal lookup `Sua.`; apparent clerk encoding slip in verb slot)* |
| 3 | `6976` | p. 56, r. 96 | 73 | `Confiar. Confiança.` | **confiança** |
| 4 | `74861` | p. 157, r. 47 | 174 | `Pagamento.` | **pagamento** |
| 5 | `91331 s` | p. 122, r. 19 + `s` | 139 | `Indigena.` | **indígenas** |
| 6 | `6127 u` | p. 61, r. 16 + `u` | 78 | `cor (syllaba).` | **Coru-** |
| 7 | `2873` | p. 26, r. 82 | 43 | `bal (syllaba).` | **-bal** (*Corubal*) |

> **Portuguese (`p3`):** *"9. Lembro **Vossa Excellencia** pedido Director `[66502]` funcionário sua **confiança** assistir sempre **pagamento indígenas** Obras **Corubal** a fim evitar factos se deram ultimamente."*

**Verified Primary Sources (SHA-256):**
| File | Bytes | SHA-256 | Source |
| --- | ---: | --- | --- |
| `cat4532_10428_198_p1.jpg` | 161770 | `37266cd1e0f2b858c832d4f058f18058f989ecc1f977962272ac39dda68db50f` | https://casacomum.org/visualizador?cota=10428.198 |
| `uncat_10428_200_p1.jpg` | 183471 | `59adc803e66b19ae06d99a543ea6a7e44c38af24759eb380df39915deba13512` | https://casacomum.org/visualizador?cota=10428.200 |
| `uncat_10428_200_p3.jpg` | 276228 | `a61af0951fabe7910de94db4242321cbf1e0afa50bf195031aa977a684ae1455` | https://casacomum.org/visualizador?cota=10428.200 |
| `uncat_10428_200_p4.jpg` | 239604 | `d30619e2706eaf5099452fad56a97f5ad232a7aa7e7edf3f5ec209f005f3b0f9` | https://casacomum.org/visualizador?cota=10428.200 |
| `10430_089_sib4536_p3.jpg` | 153397 | `151714de44ba4c39bd96f172e471b0319063a13e9e7d3be956b4c1d220c60bb9` | https://casacomum.org/visualizador?cota=10430.089 |
| `uncat_10426_097_p1.jpg` | 156189 | `af04155dd7b6af0ef780d7d017fc67f8cfc59a9969411eec632a8431208cd3cf` | https://casacomum.org/visualizador?cota=10426.097 |
| `uncat_10426_098_p1.jpg` | 207256 | `0c13e2c2ac4c349f4c2cd08e40805e6831ff0ccb13fc1deac68260cf094298d6` | https://casacomum.org/visualizador?cota=10426.098 |
| `Diccionario_cryptographico_1890_NYPL.pdf` | 12152304 | `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57` | https://books.google.com/books?id=zNuWr_gIfCoC |

**Attribution:** Google Gemini (via Google Antigravity) — MIT License.
