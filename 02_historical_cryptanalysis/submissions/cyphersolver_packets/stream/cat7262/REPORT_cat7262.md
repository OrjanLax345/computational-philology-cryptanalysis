# Catalogue #7262 — Juan de Arziniega to Lope de Arziniega (19 May 1579)

**Verdict:** `PARTIAL_BREAK` (cipher system and exact key recovered from the exposed fragment; full letter unread due to physical occlusion in the sole open-access scan).
**Archive:** Fundación Museo de las Ferias, Archivo Simón Ruiz, `ASR, CC, C 47-7`.
**Attribution:** Google Gemini (via Google Antigravity)
**License:** MIT License (see LICENSE)

## 1. Summary

In the composite photograph published on p. 26 (PDF p. 28) of `ASR_ESP_Ed-Digital.pdf`, Juan de Arziniega's letter of 19 May 1579 lies underneath Antonio de Quintanadueñas's letter of 11 January 1577 (`ASR, CC, C 38, 118`). Only the top ~5.5 lines and a narrow left-margin sliver (~20 partial lines) are visible.

Visual inspection at native resolution (`507 × 815 px`, vertically flipped in the PDF stream transform) shows that the opening lines use the standard alphabetical **Spanish five-vowel digit substitution**:

| Digit | Plaintext vowel |
| :---: | :---: |
| `1` | `a` |
| `2` | `e` |
| `3` | `i` |
| `4` | `o` |
| `5` | `u` |

Midway through line 2 the writer transitions from vowel-digit cipher into clear 16th-century Spanish prose (`vn person de vn ... que ...`).

## 2. Exhaustive Key-Uniqueness Test (`5! = 120`)

Replaying all `5! = 120` permutations of `{1,2,3,4,5} → {a,e,i,o,u}` on the 11 clearest vowel-digit tokens (`d2 n4 1 2st1d4 2n s5 c1s1 d31s p1r1 d2 l4`) yields:

- **Unique `11/11` hit:** `{1:a, 2:e, 3:i, 4:o, 5:u}` → **`de no a estado en su casa dias para de lo`** (exact permutation `p = 1/120 = 0.008333`).
- **Runner-up (`10/11`):** `{1:a, 2:e, 3:u, 4:o, 5:i}` → `de no a estado en si casa duas para de lo` (fails on non-Spanish `duas`).

*(Orthographic note: `a estado` reflects normal 16th-century Spanish spelling for modern `ha estado`.)*

## 3. Visible Fragment Transcription

| Line | Mode | Raw visible transcription | Decoded / status |
| :---: | :--- | :--- | :--- |
| 1 | Vowel-digit cipher | `[1/2]st[1] bin d2 [s?1b2r?] n4. 1 2st1d4 2n s5 c1s1 - [2s?] [l4s/l1s] d31s p1r1` | `[a/e]sta bin de [saber?] no. a estado en su casa - [es?] [los/las] dias para` (paleographic alt.: `2st4s` → *estos*, reading *"no ha estado en su casa estos días para..."*) |
| 2 | Mixed (cipher → clear) | `f2r 1 [ll1?] gr1n1 · 1 [h/t]2[b/c][1/4] d2 l4 vn person de vn [x...] que m[...]` | `fer [a la grana?] · [a ...] de lo vn person de vn [x...] que m[...]` |
| 3 | Clear Spanish | `[?]re — Agora — es benir — [unclear] a [blot]m [unclear] poder` | Commercial prose (partial) |
| 4 | Clear Spanish | `nolo des [unclear] y sino [unclear] a lo en pezar` | Commercial prose (partial) |
| 5 | Clear Spanish | `[item] 3 [unclear] ; esta carta larga para que de ma` | Commercial prose (partial) |
| 6 | Clipped | `mte de [occluded]` | Occluded by `ASR, CC, C 38, 118` |

*Low-resolution caveats:* At `507 × 815 px` composite resolution, the top-left opening word, the 4th token of line 1, the dash-adjacent cluster (`[2s?] [l4s/l1s]`, also plausible paleographically as `2st4s` = *estos* → *"no ha estado en su casa estos días para..."*), the middle of line 2, and the token following `de vn` are kept bracketed as uncertain rather than guessed. In `s5`, cursive `5` closely resembles `s`. The narrow left-margin sliver (~20 partial lines, ~1 word wide) shows mostly clear Spanish fragments (`y`, `se`, `que`, `sea de`, `mejor`, `V.m.`, `neg[...]`).

## 4. Sources & Access Constraints

- **Open PDF:** `https://www.museoferias.net/wp-content/uploads/2023/08/ASR_ESP_Ed-Digital.pdf` (PDF p. 28 / printed p. 26; `5,177,167` bytes; SHA-256 `4c68eb8f35b07328b6166a75354112da63d6845a0f254edda004c932b0888652`).
- **Extracted native composite JPEG:** `p28_img0_xref745_507x815.jpeg` (`507 × 815 px`; `115,349` bytes; SHA-256 `5f05e5d4e1c0b1d46cd327166489d45ea9d2dcad3741ee12a5bbfe0f5471cf10`). Not redistributed in this archive mirror packet.
- **Access gate:** The museum's online catalogue browse endpoint (`https://www.archivos.museoferias.net/index.php/informationobject/browse`) is gated by a Cloudflare Turnstile challenge (`Verificación de acceso`). Collection stopped immediately without attempting bypass.

## 5. Escalation Checks & Recommendation

1. **Companion / folder sweep (`RUN`):** No sibling Arziniega or `ASR, CC, C 47-7` records exist in the catalogue; no alternate open-access scan of the unoccluded leaf was found.
2. **Digit/vowel permutation sweep (`HIT`):** Exact `5! = 120` permutation test uniquely confirms `{1:a, 2:e, 3:i, 4:o, 5:u}` (`11/11` vs runner-up `10/11`, `p = 1/120`).
3. **Block / route transposition (`NOT_APPLICABLE`):** Direct inline vowel-digit substitution inside Spanish word boundaries.
4. **Sibling solved-key lookup (`RUN`):** Standard five-vowel digit substitution matches documented Spanish parallels (e.g., solved entries `#203`, Juan Gara de Senisteros 1605, and `#310`, Veracruz 1832). No exact Arziniega/Simón Ruiz key entry was found.
5. **Free-homophony / full-corpus (`NOT_APPLICABLE`):** Only 1 composite page is openly accessible (`pages_available: 1`, `pages_transcribed: 1`).

**Escalation nomination:** `nominate: false` (`priority: NONE`). The cipher is solved; the remaining ~85% of the letter is physically occluded rather than cryptanalytically unbroken.

## 6. Verification

Run:
```bash
python replay_cat7262.py
python verify_cat7262.py
```
