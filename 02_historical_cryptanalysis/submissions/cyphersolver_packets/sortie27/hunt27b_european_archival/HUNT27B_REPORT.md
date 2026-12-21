# Hunt 27B — 1500–1850 European Archival Audit & Browser-Assist Queue

## 1. Executive Summary
- **Scope:** Zero-GPU archival sweep of **`867`** open/attempted 1500–1850 European `catalogue.json` entries (including **`10`** printed-edition/key-series targets) and **`15`** cached 1640–1720 British state-paper volumes (`Thurloe 1–7`, `Clarendon 1 & 4`, `Nicholas 1–4`, `Stuart Papers`, `HMC`).
- **Verdict:** **`ARCHIVAL_AUDIT_TRAFFIC_CARD` (`0` full breaks)** — zero false claims, live `gh api` Gate 1 verified across all leads, **1 museum-grade primary-scan editorial finding on `Cat #4725` (`15 April 1659`, `0` GitHub issues/PRs)**, and **3 exact clickable public Browser-Assist URLs** in `BROWSER_ASSIST_LINKS.md`.

## 2. Gate 1 Live Exclusions & Open Winner
- **Excluded (already claimed/solved or geo-locked):** `#4724` (*Maynard*, open `#2713`), `#10725` (*Lockhart*, closed `#2739`), `#1169` (*Hacki*, closed `#1645/#1646`), `#2840` (*Matignon*, closed `#1721`), `#2841` (*Hautefort*, open `#2496`), `#1902/#1903/#1905` (*Károlyi P 396*, closed `#1100` Hungary-only host).
- **Verified Open (`0` PRs, `0` issues):** **`Cat #4725`** (*Unknown correspondent [possibly Silius Titus] → John Viscount Mordaunt, 15 April 1659*).

## 3. Primary-Scan Audit — `Cat #4725` (`15 April 1659`) & `Thurloe VII pp. 854–856`
- **Cipher text (`HMC 10th Rep. App. VI`, p. 192; `Coate 1945`, pp. 6–7 no. 13):**
  - *"tho' `120` tells mee you have writt others to mee... `120` (to whom I give this) is so fully instructed... sorry not to have been `582. 147.` when you and `95. 365.` were there."*
- **Key check:** `targets/hyde/barwick_key.py` has **`0/6`** hits on `95, 120, 147, 356, 365, 582`. `Coate p. 55` (18 Oct 1659) contains `120` inside `522.120.533.204.250` (*"proposition was made"*), a separate Nicholas cipher.
- **Direct visual audit of *Thurloe State Papers* vol. VII pp. 854–856 (`collectionofstat07thur`, leaves `n861–n863`):**

| Page | Location | Printed Cipher Sequence | Printed Gloss | Audit Note |
|---|---|---|---|---|
| p. 854 (`n861`) | Massey letter opening | `782 456 203 446 474` | *My lord, Massey* | 474 = Massey |
| p. 855 (`n862`) | line 18 | `542 356 559 687 443` | *letter of so long time* | 356 is a common English word, not Sir W. Waller |
| p. 855 (`n862`) | line 22 | `120 599 354` | *and ... his majesty's cause* | 120 aligns directly under 'and' |
| p. 855 (`n862`) | bottom line | `721 726 120 474` | *to Tytus and Massey* | 726 = Tytus, 120 = and, 474 = Massey |
| p. 856 (`n863`) | line 11 | `831 377 120 726 137 497` | *Massey and Tytus, and other friends* | 120 printed under 'Massey' (discrepancy vs p. 855 and p. 856 signature) |
| p. 856 (`n863`) | line 14 | `113 474 137 726` | *Massey and Titus* | 474 = Massey, 137 = and, 726 = Titus |
| p. 856 (`n863`) | signature | `779 253 474 732` | *Massey.* | 474 = Massey in signature block |

- **Editorial clarification on `Coate (1945) p. 7 n. 1`:** Coate cites *Thurloe S.P. vii. 856* to argue `120 = Massey`. Direct inspection of the 1742 print shows **`474`** (not `120`) is Massey's primary recurring number and signature (`779 253 474 732`), whereas **`120`** aligns directly with **`"and"`** twice on p. 855 (notably `721 726 120 474` = *"to Tytus and Massey"*) and appears under *"Massey"* only once on p. 856 line 11 (`831 377 120 726 137 497`), showing an internal 1742 printing/alignment discrepancy rather than a clean `120 = Massey` key. Thus `Thurloe VII pp. 854–856` does **not** supply a usable key for `Cat #4725`.

## 4. Browser-Assist Queue (`3` Verified Public Pages)
See `BROWSER_ASSIST_LINKS.md` for exact clickable URLs covering **`Cat #352`** (*Hyde → Mr Milles*, 1 Nov 1659, BHO + `DECODE R4886`), **`Cat #3995`** (*Badalocchio → Nevers*, 1593, Gallica `f97.item`), and **`Cat #1572`** (*Cardinal Luigi d'Este*, 1575, Gallica `btv1b10033937d`).
