# Catalogue `#7271` (+ 9 Siblings): Reconstruction of the British Colonial Office Telegraph Code (1888–1890)

> **STAGED ARCHIVE-ONLY** — Do not file on upstream until existing open issues have been reviewed.

**License:** MIT License (code and extracted data tables below). Public-domain source documents remain hosted by Library and Archives Canada (via Canadiana Héritage) and the Internet Archive; **no scan images are redistributed here**.

## Summary

Using **10 pixel-verified cipher telegrams** (9 fully paired with official plaintexts, 1 partial unpublished witness) from Library and Archives Canada `RG 7, G21, Vols. 49–50, File 158, Pts. 2b–2c` (Canadiana reel `oocihm.lac_reel_t201`) matched against *Canada Sessional Paper 8b* (`archive.org/details/cihm_14814`), contemporary inline decrypts, Downing Street interlinear glosses, and a same-file clear copy (`f0501`), we reconstruct **`90` unique codewords** of the **British Colonial Office dictionary-word telegraph code (1888–1890)** — including **Catalogue `#7271`** (`No. 175`, 12 February 1890, Lord Knutsford to Lord Stanley of Preston).

This system is distinct from the **Foreign Office / Washington Legation 6-digit numeric cipher** documented on `T-201 f0619` (`24 Feb 1890`: `306774 473557 858955 756050 291849 824681 428230 963544`) and from the 4-digit Washington wire in `#2747` (`Cat #5305`).

## Codebook Statistics & Structural Findings

- **Mapped unique entries:** **`90`** (`100.0%` `<= 10` characters — International Telegraph Convention limit)
  - `MULTI_WITNESS_VERIFIED` (`2×–4×` cross-locked): **`13`** (`pathos`, `shackling`, `chapelries`, `kettlepins`, `backbiting`, `brethren`, `heartiest`, `preferably`, `fishery`, `chlorates`, `associable`, `lepers`, `kindred`)
  - `CONTEMPORARY_GLOSS` (inline decrypt on `f0832` / Downing St interlinear gloss on `f0606`): **`9`**
  - `SINGLE_WITNESS_EXACT`: **`51`**
  - `AMBIGUOUS_SPAN` (boundary could shift by 1 adjacent word): **`17`**
- **Unpaired unpublished witness (`f0837`, 8 Aug 1888):** `5` words recorded without guessed glosses (`holograph`, `niobium`, `overflowed`, `somersault`, `ecthlipsis`).
- **Alphabetical calendar-date blocks (both `3/3` strictly monotonic):**
  - **August (`Ba*`):** `bacchanals` (Aug 2) < `backbiting` (Aug 4) < `backworm` (Aug 27)
  - **July (`Ho*`):** `hodograph` (Jul 11) < `hogcote` (Jul 15) < `hoisted` (Jul 31)
- **Prefix-clustered semantic families:** `Path*` (*Referring to telegram*), `Caus*` (*claim/summary/damages*), `Hard*` (*information*), `Over*` (*settlement/question*), `Chap*` (*Colonial Office / Secretary of State*).
- **Vocabulary pool overlap:** **`40/90` (`44.4%`)** appear in *Moreing & Neal* (1891) with unrelated mining meanings, pointing to a shared late-19th-century dictionary wordlist.

## Primary Witness — Catalogue `#7271` (`No. 175`, 12 February 1890, `f0612–f0613`)

- **Ciphertext:** `Kettlepins Anaclastic heartiest commence lepers close season and organic assessment Causeway also fieldworks chlorates you associable scapolite dewworm pitfalls beckon at Washington to atmometer him`
- **Plaintext (*Sessional Paper 8b*, `No. 175`):** *"Minister at United States received instructions commence negotiations for close season and provisionally for assessment claims for damages; also instructions will be given communicate with you as to fixing time for Dominion Government representative to be at Washington to give assistance to him."*
- **Cross-checked siblings:** `f0832` (`No. 96`, 7 Aug 1888, inline decrypt), `f0837` (8 Aug 1888, partial), `f0850` (`No. 100`, 27 Aug 1888), `f0489` (18 Aug 1889), `f0495/f0497` (`No. 137`, 6 Sep 1889), `f0504/f0505` + clear `f0501` (12 Sep 1889), `f0533/f0534` (`No. 150`, 9 Nov 1889), `f0601` (`No. 170`, 29 Jan 1890), `f0606/f0607` + clear `f0611` (`No. 172/191`, 3 Feb 1890, interlinear Downing Street glosses signed Robert G. W. Herbert).

## Reproduction

Run `python replay_colonial_office_1890.py` alongside `clave_colonial_office_1890.tsv` and `colonial_office_1890_verified.json` (`REPLAY_OK: 0 errors`).

## Source File SHA-256 Manifest

All primary scans are archived publicly at Canadiana Héritage (`https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/<frame>`) and Internet Archive (`https://archive.org/details/cihm_14814`, `newgeneralmining00morerich`).

| File | Bytes | SHA-256 | Source Ref / Role |
|---|---:|---|---|
| `t201_f0489.jpg` | 500,211 | `4a1a40aca479bac37760c557267c7d49ba7ee6d29fef50c1872a66e8506b8d19` | Canadiana T-201 frame 489 (18 Aug 1889, No. 144 Encl. 1) |
| `t201_f0495.jpg` | 360,484 | `e0d0f0fa362a1b236541732cc26f2314b0c733575fbaa0781ae63d23e8379d38` | Canadiana T-201 frame 495 (6 Sep 1889, No. 137 office copy) |
| `t201_f0497.jpg` | 334,592 | `e5271a491d9ae9d082ff6c52a0400876a7a265ca8ee1408de856f3bf83f0657c` | Canadiana T-201 frame 497 (6 Sep 1889, No. 137 cable form) |
| `t201_f0501.jpg` | 535,539 | `c0fd52ace6c9e1873bf9aae0935011b1b9cd309b546ce1f1270b5327bef811fb` | Canadiana T-201 frame 501 (12 Sep 1889, clear copy) |
| `t201_f0504.jpg` | 442,163 | `2776f8ffc50d1f7ba79c1a6a1a4a79bfe9f342765f9b6a06faa438f3afab1bd7` | Canadiana T-201 frame 504 (12 Sep 1889, cable sent) |
| `t201_f0505.jpg` | 418,785 | `eec5a4beeb71c4de50b6f64af4f51273db2f53a520f8ff0a6d286036050f99e1` | Canadiana T-201 frame 505 (13 Sep 1889, Downing St copy) |
| `t201_f0511.jpg` | 492,841 | `463a5686a8b8772b2bcf962ef4290480a05c716759b794bd24a2087068b6ce19` | Canadiana T-201 frame 511 (23 Sep 1889, Ritchie cover) |
| `t201_f0533.jpg` | 383,690 | `616891cfc09ce7568fe277b0b76ff3c3919da24091f9b95b1d1cd4c6f6c637eb` | Canadiana T-201 frame 533 (9 Nov 1889, No. 150 cipher) |
| `t201_f0534.jpg` | 423,927 | `dbc812180a988a2a610582e531a8d44669e7cbdd5bcf1e6add32c5cbd6867374` | Canadiana T-201 frame 534 (9 Nov 1889, Ritchie cover) |
| `t201_f0606.jpg` | 433,891 | `553669f83f3edfb7801c877072570a47ec8dc4799acfe566e831108857f94e9b` | Canadiana T-201 frame 606 (4 Feb 1890, Downing St glosses) |
| `t201_f0607.jpg` | 215,740 | `51429915787695b655b5ee8c9b599570b334a23294fd783887b3ae78768ddbd9` | Canadiana T-201 frame 607 (3 Feb 1890, cable sent) |
| `t201_f0611.jpg` | 523,944 | `907a3dc66e0ac8d4fee74dfd048a995f812ed57888f74c6abe88046a32bfff73` | Canadiana T-201 frame 611 (3 Feb 1890, clear copy No. 191) |
| `t201_f0619.jpg` | 297,544 | `259d21a9e27dd8611e61fb83eda83c16dac0fdfd89f477c3adf6c966e893b071` | Canadiana T-201 frame 619 (24 Feb 1890, FO 6-digit cipher) |
| `t201_f0830.jpg` | 337,191 | `3494cc599fa61131024dde03343854c15640e70873c385775dfa87a680c5518f` | Canadiana T-201 frame 830 (7 Aug 1888, context) |
| `t201_f0831.jpg` | 343,098 | `4abef3c3471a6e3db4b5bf3269519b23a3e3c2a43c08191a557b46cdd1813f07` | Canadiana T-201 frame 831 (7 Aug 1888, context) |
| `t201_f0832.jpg` | 272,924 | `fe2a4301bc37a3f1a06a8d3ccd1acb7284f8275d89bf1b92aa03d4ba6326f54a` | Canadiana T-201 frame 832 (7 Aug 1888, No. 96 inline decrypt) |
| `t201_f0837.jpg` | 389,374 | `8e7fa0a97459cced11707ce1e8e2cd954ee308a380fa04b70aac37696b268ae9` | Canadiana T-201 frame 837 (8 Aug 1888, No. 87 partial) |
| `t201_f0850.jpg` | 341,327 | `033dc6f89a58a2bfb574aa3f7320bf947e7e271652bfb8c9d8c2be1cdf072ea8` | Canadiana T-201 frame 850 (27 Aug 1888, No. 100 cable) |
| `t201_f0601.jpg` | 540,258 | `d1645b205cbe1f235b6900e6252770ccce6b5d1809d03b360d28ae529e1751a4` | Canadiana T-201 frame 601 (29 Jan 1890, No. 170 cable) |
| `t201_f0612.jpg` | 426,916 | `34521710d3ca578c767ac0eaf027cf12ae73cb61d76357654ec9f73c0eff0055` | Canadiana T-201 frame 612 (12 Feb 1890, Cat #7271 office copy) |
| `t201_f0613.jpg` | 685,896 | `ec70f2fb3971e5b6882048b846ab9a3ec9ba9928e01b6ca589e041a2197ee9fb` | Canadiana T-201 frame 613 (12 Feb 1890, Cat #7271 cable form) |
| `cihm_14814_djvu.txt` | 3,840,227 | `81f7da50694f63c600003dc476c2207dafdf266ef90f5b26ea04f5c39fd17195` | IA cihm_14814 (Canada Sessional Paper 8b OCR) |
| `newgeneralmining00morerich_djvu.txt` | 1,849,348 | `609d54c616dc64aa930428c3c2fcc128e40762ef31892ceab5484d095661a94f` | IA newgeneralmining00morerich (Moreing & Neal 1891) |
