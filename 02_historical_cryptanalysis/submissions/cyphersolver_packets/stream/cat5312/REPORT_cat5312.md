# Cat #5312 — Hamburg to Dulken Cipher Postcard (HCPortal 1099, May 1905)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken short symbol cryptogram; full high-res paleographic record)
**License:** MIT License

## Summary

Full unconverted 3468x2298 high-res paleographic transcription and statistical audit complete (32 symbol tokens, 21 strict distinct glyphs, 13 singletons, 0 repeated bigrams). Cryptogram remains unbroken; low IC strongly rejects simple German monoalphabetic substitution.

## Postal Metadata (Verified on Unconverted `3468x2298` Scans)

- **Plaintext header:** `Hamburg ab. 10. 30.`
- **Departure postmark:** `1905-05-19 (HAMBURG 19.5.05. 11-12V., green 5 Pf. Deutsches Reich stamp)`
- **Arrival postmark:** `1905-05-21 (DULKEN 21.5.05. 8-9V. * * C)` (catalogue date)
- **Recipient:** `Fraulein Hilda Brand, Dulken [Rhld / alt: Krefeld], Langestr.`

## Transcribed Cipher Lines

| Line | Count | Tokens | Punct | Notes |
|---|---:|---|---:|---|
| L1 | 12 | `J_hook X V_plain e_dot_below v_hook H + eta Z_bar + pi S_open` | 0 | Follows plaintext header 'Hamburg ab. 10. 30.'. L1#4 has a sharp detached dot directly below lowercase e (kept separate from L2#13 e_dot_above). L1#5 v_hook has a curved top-right flourish (kept separate from L1#3 V_plain). |
| L2 | 15 | `C v_hook corner_TR y_tail X + mu_2 perp X arc_R u_sharp w_3 e_dot_above corner_TL +` | 0 | L2#3 corner_TR (top bar left, stem right) and L2#14 corner_TL (top bar right, stem left) are opposite orientations and kept separate from L2#8 perp. L2#7 mu_2 (2 downstrokes) vs L2#12 w_3 (3 strokes) kept distinct. L2#13 has a clear detached dot directly above lowercase e. |
| L3 | 5 | `V_plain pi arc_R perp S_open` | 2 | Mid-height dot sits left of L3#2 pi (absent on L1#11 pi); baseline period follows L3#5 S_open. Large visual spacing separates V_plain, dot+pi, and arc_R+perp+S_open. |

## Paleographic Observations (Zero Silent Merges)

- Catalogue date 21 May 1905 matches the Dulken arrival postmark (21.5.05. 8-9V.); departure postmark on the green 5 Pf. stamp reads Hamburg 19.5.05. 11-12V.
- Two visually distinct V forms kept unmerged: V_plain (L1#3, L3#1) vs v_hook with curved right-top flourish (L1#5, L2#2).
- Two distinct dotted-e forms kept unmerged: e_dot_below (L1#4, sharp dark dot directly underneath) vs e_dot_above (L2#13, sharp dark dot directly above).
- Three distinct corner/T orientations kept unmerged: corner_TR (L2#3, ┐), corner_TL (L2#14, Γ), and perp (L2#8, L3#4, ⊥).
- Two opposite arcs kept unmerged: C (L2#1, open right) vs arc_R (L2#10, L3#3, open left).
- L2#7 mu_2 (2 downstrokes) vs L2#12 w_3 (3 strokes) and L2#4 y_tail vs L2#11 u_sharp kept distinct pending key recovery.
- L3 exhibits a mid-height dot immediately left of L3#2 pi (absent on L1#11 pi) and a baseline period following L3#5 S_open.
- api.hcportal.eu/api/v1/cryptograms/1099 returned HTTP 404; unconverted 3468x2298 media originals and 1024x679 large conversions downloaded cleanly.

## Glyph Inventory & Statistical Profile

- **Total cipher tokens:** `32` (`12 + 15 + 5`, plus `2` dots on L3)
- **Distinct glyphs (strict):** `21` (`13` singletons, `0` repeated bigrams)
- **Index of Coincidence (strict):** `0.0302`
- **IoC if `V/v` and `e_dot` variants merged (`19` glyphs):** `0.0403`
- **IoC if corner/mu/w/u/y variants also merged (`16` glyphs):** `0.0464`

**Monte Carlo comparison vs. German monoalphabetic (`N=32`, `10000` trials, seed `19050519`):**
- Mean German monoalphabetic IoC: `0.0763` (mean distinct glyphs: `14.30`)
- Strict: `P(IoC <= 0.0302) = 0.0000`, `P(distinct >= 21) = 0.0000`
- Merged `V/v + e_dot`: `P(IoC <= 0.0403) = 0.0045`, `P(distinct >= 19) = 0.0030`
- Uniform-26 expected IoC: `0.0385`

Observed IC (0.0302 strict, 0.0403 with V/v and e_dot variants merged) sits near uniform-26 random (0.0385) and far below German monoalphabetic (0.0763, p=0.0000 strict / p=0.0045 merged), consistent with polyalphabetic, homophonic, or abbreviated encoding rather than simple German monoalphabetic substitution.

| Glyph | Value | Count | Pct | Category | Note |
|---|---|---:|---:|---|---|
| `+` | [undeciphered] | 4 | 12.50% | geometric | Orthogonal plus/cross stroke (L1#7, L1#10, L2#6, L2#15). |
| `C` | [undeciphered] | 1 | 3.12% | arc | Right-open curved arc (L2#1; opposite orientation to arc_R). |
| `H` | [undeciphered] | 1 | 3.12% | letter | Uppercase H with horizontal crossbar (L1#6). |
| `J_hook` | [undeciphered] | 1 | 3.12% | stylized_letter | Top bar sloping down-right, descending stem ending in bottom-left loop (L1#1). |
| `S_open` | [undeciphered] | 2 | 6.25% | letter_or_greek | Curved S / final-sigma-like glyph (L1#12, L3#5 followed by baseline period). |
| `V_plain` | [undeciphered] | 2 | 6.25% | letter_variant | Sharp bottom V without right-top tail (L1#3, L3#1; kept separate from v_hook). |
| `X` | [undeciphered] | 3 | 9.38% | geometric_or_letter | Two crossing diagonal strokes (L1#2, L2#5, L2#9). |
| `Z_bar` | [undeciphered] | 1 | 3.12% | letter | German crossbarred uppercase Z (L1#9). |
| `arc_R` | [undeciphered] | 2 | 6.25% | arc | Left-open curved arc / superset-like curve (L2#10, L3#3; opposite orientation to C). |
| `corner_TL` | [undeciphered] | 1 | 3.12% | corner_rotated | Top horizontal bar extending right with left vertical stem, Γ (L2#14). |
| `corner_TR` | [undeciphered] | 1 | 3.12% | corner_rotated | Top horizontal bar extending left with right vertical stem, ┐ (L2#3). |
| `e_dot_above` | [undeciphered] | 1 | 3.12% | dotted_letter | Cursive lowercase e with detached dark dot directly above (L2#13). |
| `e_dot_below` | [undeciphered] | 1 | 3.12% | dotted_letter | Cursive lowercase e with detached dark dot directly below (L1#4). |
| `eta` | [undeciphered] | 1 | 3.12% | greek_or_hook | Arched top with long right stem hooking upward (L1#8). |
| `mu_2` | [undeciphered] | 1 | 3.12% | greek_or_multi | Two-downstroke arch glyph resembling mu/n (L2#7; kept separate from w_3). |
| `perp` | [undeciphered] | 2 | 6.25% | corner_rotated | Inverted T with horizontal base and upward stem, ⊥ (L2#8, L3#4). |
| `pi` | [undeciphered] | 2 | 6.25% | greek | Top horizontal bar with two slanted downstrokes (L1#11 bare, L3#2 preceded by mid-height dot). |
| `u_sharp` | [undeciphered] | 1 | 3.12% | letter_variant | Sharp-angled U/4-like glyph with straight right leg (L2#11; kept separate from y_tail). |
| `v_hook` | [undeciphered] | 2 | 6.25% | letter_variant | Sharp bottom V with curved right-top flourish (L1#5, L2#2; kept separate from V_plain). |
| `w_3` | [undeciphered] | 1 | 3.12% | letter_or_multi | Three-stroke cursive wave resembling w/m (L2#12; kept separate from mu_2). |
| `y_tail` | [undeciphered] | 1 | 3.12% | letter_variant | Curved cup with left-slanting descender tail (L2#4; kept separate from u_sharp). |

## Archive Provenance (No Raw Scans Embedded)

| File | Side | Size | Bytes | SHA-256 |
|---|---|---|---:|---|
| `pic_orig.jpg` | picture (unconverted original) | 3468x2298 | 1914174 | `6fa2c0d0da558b093f3bf2a152e240c3f27344f6961f284b59102043171c2644` |
| `adr_orig.jpg` | address (unconverted original) | 3468x2298 | 743039 | `9fc5f2e6e08d896e1f991859a2516f6e87fb8df4900513d22108c9a23b0a0cf7` |
| `pic_large.jpg` | picture (large conversion) | 1024x679 | 172322 | `7006b820a92e80d2817b0e234c7650857840938cbe21d705d3e5ad10e87c50ab` |
| `adr_large.jpg` | address (large conversion) | 1024x679 | 104374 | `83269323fab10b88de54317617ff63ae47cd0513a1d447f98d376d512b29981e` |

## Open Lead

Because the low IoC and high distinct-glyph count strongly reject simple German monoalphabetic substitution on a 32-token sample, locating additional correspondence addressed to Fraulein Hilda Brand (Dulken) or matching the mixed geometric/Greek/dotted-Latin symbol alphabet is likely required to break this card.
