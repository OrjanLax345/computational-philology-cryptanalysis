"""Emit SPEC §6.1 solution artifacts for the 3 verified Wahid al-Molk targets and verify via acceptance_helpers."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
TESTS_DIR = ROOT / "tests"
sys.path.insert(0, str(TESTS_DIR))
import acceptance_helpers as ah  # noqa: E402

SHARED_KEY = {
    "21": ("d", "darinja ('here'), beresanid ('deliver'), nachedeand ('have not become')"),
    "22": ("c", "fechar ('pressure', Fr. ch=sh), chayad ('perhaps'), mochkel ('difficult'), chodeh ('become')"),
    "23": ("b", "ba ('with'), beresanid ('deliver'), be ('to'), berlin ('Berlin')"),
    "25": ("a", "ba ('with'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans')"),
    "26": ("e", "raje ('regarding'), ve ('and'), fechar ('pressure'), beresanid ('deliver'), seh ('three')"),
    "27": ("g", "eghdami ('step/action'), programi ('program'), gereftaiha ('difficulties'), taghzadh ('Taqizadeh')"),
    "28": ("j", "raje ('regarding'), darinja ('here'), vajh ('funds'), vojoude ('existence')"),
    "29": ("l", "mesaleh ('interests'), poul ('money'), almanha ('the Germans'), edval ('Edwall')"),
    "42": ("p", "poul/pul ('money'), programi ('program')"),
    "43": ("o", "khodam ('myself'), nomreh ('number'), no ('No.'), moaser ('effective'), vojoude ('existence')"),
    "44": ("n", "no ('No.'), nomreh ('number'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans')"),
    "45": ("f", "fechar ('pressure'), monafi ('contrary'), gereftaiha ('difficulties'), farmaiand ('please order')"),
    "46": ("h", "khodam ('myself'), nomreh ('number'), seh ('three'), ahdnamehast ('is a treaty')"),
    "47": ("i", "darinja ('here'), tazminat ('guarantees'), mirza ('Mirza'), beresanid ('deliver')"),
    "48": ("k", "khodam ('myself'), akhz ('obtaining'), mochkel ('difficult'), kuchidh ('striven')"),
    "49": ("m", "khodam ('myself'), nomreh ('number'), moaser ('effective'), tazminat ('guarantees')"),
    "61": ("r", "raje ('regarding'), nomreh ('number'), darinja ('here'), mirza ('Mirza')"),
    "62": ("t", "tazminat ('guarantees'), moasartarast ('is more effective'), taghzadh ('Taqizadeh')"),
    "63": ("s", "seh ('three'), mesaleh ('interests'), moaser ('effective'), nist ('is not')"),
    "64": ("v", "ve ('and'), vajh ('funds'), vojoude ('existence'), vosoul ('receipt')"),
    "65": ("u", "vojoude ('existence'), poul/pul ('money'), nauab ('Navvab'), kuchidh ('striven'), souedi ('Swedes')"),
    "66": ("y", "adamrezayet ('dissatisfaction'), chayad ('perhaps')"),
    "68": ("z", "akhz ('obtaining'), tazminat ('guarantees'), mirza ('Mirza'), azanja ('from there')"),
}

TARGETS = [
    {
        "slug": "paaa_rz201_19163_img082",
        "source_id": "PAAA_RZ201_19163_img082",
        "title": "Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — 4 December 1916",
        "archive": "Politisches Archiv des Auswärtigen Amts (PAAA), Berlin",
        "shelfmark": "RZ 201/19163 (Persien 23, Band 8), images 81–82, A 32814",
        "date": "1916-12-04",
        "url": "https://www.ww1ciphers.com/message/paaa-rz201-19163-img082-unidentified",
        "genuineness_citations": [
            {
                "url": "https://www.ww1ciphers.com/message/paaa-rz201-19163-img082-unidentified",
                "http_status": 200,
                "note": "Listed on ww1ciphers.com/messages/undeciphered; Code not identified (Persian figure code, two-figure groups for letters); no decipherment published.",
            }
        ],
        "raw_transcript": (
            "hazratachraf Nizamassalteneh Kermanschah1\n"
            "telegrafat 61 25 28 26 be 48 46 43 21 25 49 ziarat malumast 45 26 22 46 25 61 bandeh beraie 25 48 46 68 62 25 68 49 47 44 25 62 mures 25 21 25 49 61 26 68 25 66 26 62 gardideh 22 46 25 66 25 21 64 43 28 43 65 21 26 bandeh 21 25 61 47 44 28 25 veertibat mostaghim 23 25 hazratachraf\n"
            "49 43 44 25 45 47 49 26 63 25 29 26 46 matlebchaat 44 25 65 25 23 henuz 26 27 46 21 25 49 47 nekardeh vaghtiham 48 25 61 21 25 44 21 49 43 22 46 48 26 29 Khaili 49 43 25 63 26 61 bachad Khodetan 25 68 25 44 28 25 26 27 46 21 25 49 befarmaid 49 43 25 63 25 61 62 25 61 25 63 62 omdehbastan 25 46 21 44 25 49 26 46 25 63 62 vegereftan 62 25 68 49 47 44 25 62 25 63 62 mostadeist\n"
            "behartartibi 49 47 21 25 44 47 21 64 25 28 46 bebandeh 23 26 61 26 63 25 44 47 21 25 22 49 25 44 46 25 yag 42 43 65 29 behbandeh 44 26 21 25 21 26 46 25 44 21 gouya Khialedadanham 44 26 21 25 61 25 44 21 49 47 61 68 25 63 43 29 25 47 49 25 44 48 46 25 44 injastgouya 42 61 43 27 61 25 49 47 pichnehade 64 26 68 25 61 25 62 48 46 25 61 26 28 26 46 Kardehast 44 43 49 61 26 46 tchohar\n"
            "Wahidalmolk\n"
        ),
        "canonical_rule": "Extract all whitespace-delimited 2-digit cipher tokens (21..68) in order from raw_ciphertext.txt (ignoring inline Romanized Persian clear words, header line, and signature).",
        "prose_segmented": (
            "raje khodam fechar akhz tazminat adam rezayet chayad vojoude darinja ba "
            "monafi mesaleh nauab eghdami kardand mochkel moaser azanja eghdam moasartarast ahdnamehast tazminatast "
            "midanid vajh beresanid acmanha poul nedadehand nedarand mirza solaiman khan programi vezarat kharejeh nomreh"
        ),
        "english_translation": (
            "(Deciphered cipher segments in sequence:) Regarding myself / pressure / obtaining guarantees / "
            "dissatisfaction / perhaps existence / here / with / contrary to interests / Navvab / any step / "
            "they made difficult / effective / from there step / is more effective / is a treaty / is guarantees / "
            "you know, funds / you deliver, the Germans [written 'acmanha' for 'almanha'] / money / they have not given / "
            "they do not have, Mirza Soleiman Khan / a program / Ministry of Foreign Affairs / number."
        ),
        "mixed_dispatch": (
            "Hazrat-e Ashraf Nizam es-Saltaneh, Kermanshah:\n"
            "Telegrafat [raje] be [khodam] ziarat malum ast. [Fechar] bandeh beraie [akhz tazminat] moures [adam rezayet] gardideh. "
            "[Chayad vojoude] bandeh [darinja] ve ertibat mostaghim [ba] hazrat-e ashraf [monafi mesaleh] matleb-ha-at. "
            "[Nauab] henuz [eghdami] nekardeh; vaghti ham [kardand mochkel] khaili [moaser] bachad. Khodetan [azanja eghdam] befarmaid, "
            "[moasartar ast]. Omdeh bastan [ahdnameh ast] ve gereftan [tazminat ast]; mostade'ist behar tartibi [midanid vajh] be bandeh "
            "[beresanid; acmanha (=almanha)] yag [poul] beh bandeh [nedadehand], gouya khial-e dadan ham [nedarand. Mirza Solaiman Khan] injast; "
            "gouya [programi] pichnehade [vezarat kharejeh] kardeh ast. [Nomreh] tchohar. — Wahid al-Molk.\n\n"
            "**Full Dispatch English Translation**:\n"
            "\"To His Most Noble Excellency Nizam es-Saltaneh, Kermanshah:\n"
            "The telegrams regarding myself have been received. It is clear that my pressure to obtain guarantees has caused dissatisfaction; "
            "perhaps my presence here and direct communication with Your Excellency is contrary to [their] interests/matters. "
            "Navvab [the Persian envoy] has still taken no action, and even when they do act it is difficult and hardly effective. "
            "Please take action yourselves from there, which is more effective. The essential point is concluding a treaty and obtaining guarantees. "
            "I beseech you by whatever means you know to send funds to me; the Germans have given me no money and apparently have no intention of giving any. "
            "Mirza Soleiman Khan is here; apparently he has proposed a program to the Foreign Ministry. Number four. — Wahid al-Molk.\""
        ),
        "historical_context": (
            "Dispatched on 4 December 1916 (registered A 32814 in German Foreign Office records, PAAA RZ 201/19163, Persien 23, Band 8, images 81–82) "
            "by Wahid al-Molk (Sheibani), a prominent Persian Constitutionalist and nationalist working with the German Foreign Office in Berlin/Bern, "
            "to Nizam es-Saltaneh (Reza Qoli Khan Mafi), head of the German-backed Provisional Persian National Government in Kermanshah. "
            "Written in French-style Romanized Persian mixing cleartext words with a 23-symbol 2-digit monoalphabetic substitution (codes 21–68) "
            "to conceal politically sensitive terms (guarantees, treaty, German refusal of funds, Navvab, Mirza Soleiman Khan, Foreign Ministry). "
            "Note: the single cipher-clerk slip `25 22 49 25 44 46 25` ('acmanha') uses `22` ('c') in place of `29` ('l') for *almanha* ('the Germans', correctly spelled with `29` in `19162_img208`)."
        ),
    },
    {
        "slug": "paaa_rz201_19164_img055",
        "source_id": "PAAA_RZ201_19164_img055",
        "title": "Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — February 1917",
        "archive": "Politisches Archiv des Auswärtigen Amts (PAAA), Berlin",
        "shelfmark": "RZ 201/19164 (Persien 23, Band 9), image 55",
        "date": "1917-02",
        "url": "https://www.ww1ciphers.com/message/paaa-rz201-19164-img055-unidentified",
        "genuineness_citations": [
            {
                "url": "https://www.ww1ciphers.com/message/paaa-rz201-19164-img055-unidentified",
                "http_status": 200,
                "note": "Listed on ww1ciphers.com/messages/undeciphered; Code not identified (Persian figure code, two-figure groups for letters); no decipherment published.",
            }
        ],
        "raw_transcript": (
            "Hazratachraf Nizamassaltaneh Kermanschah1\n"
            "44439 6426 444310 ziarat 6225 2746 6825 2146\n"
            "6825 4625 6125 bahazratachraf hamrah 6426 2568\n"
            "6343 2943 6548 4425 2143 294447 moteasef\n"
            "machghoul 2527 2125 492562 4625 6362 2549\n"
            "machkel braye 6225 6849 4744 2562 assasihazer\n"
            "2246 2664 254421 4947 616825 6343 2925\n"
            "4749 2544 4846 2544 2325 2621 642529 6426\n"
            "tchandnefar 6343 6526 2147 2147 272561 2326\n"
            "6226 612545 Kermanschah 4625 6148 2562 hasabolamr\n"
            "2326 6129 4744 4943 6226 6425 2746 2645 6425\n"
            "2846 marhameti 6443 6343 6529 2246 4348 6126\n"
            "2743 6825 612549 mostadihastem 4943 2746 2561\n"
            "2561 4525 6149 2547 254421 2527 4663 2562\n"
            "2562 4726 monazzeman 2326 6126 6325 4425 4421\n"
            "44435\n"
            "Wahidalmolk\n"
        ),
        "canonical_rule": "Strip header 'Hazratachraf Nizamassaltaneh Kermanschah1' and signature 'Wahidalmolk'; split numeric cipher blocks into 2-digit tokens (21..68), stripping trailing clear message numerals '9', '10', '5' after '4443' in '44439', '444310', '44435' (193 tokens).",
        "prose_segmented": (
            "no ve no taghzadh zahara ve az solouk nadolni agdamat hastam tazminat chevand "
            "mirza solaiman khan ba edval ve souedi digar be teraf harkat berlin motevaghef "
            "va jh vosoul chokre gozaram mogharar farmaiand aghsat atie beresanand no"
        ),
        "english_translation": (
            "(Deciphered cipher segments in sequence:) No. / and / No. / Taqizadeh / apparently / "
            "and from the conduct of Nadolny / steps / I am / guarantees / may become / "
            "Mirza Soleiman Khan with Edwall and / Swedes other toward / departure / "
            "halted in Berlin and / funds / receipt gratitude I offer / "
            "please arrange that future installments / they deliver / No."
        ),
        "mixed_dispatch": (
            "Hazrat-e Ashraf Nizam es-Saltaneh, Kermanshah:\n"
            "[No] 9 [ve no] 10 ziarat. [Taghzadh zahara] ba hazrat-e ashraf hamrah, [ve az solouk Nadolni] moteasef. "
            "Machghoul [agdamat hastam]; machkel beraye [tazminat] assasi hazer [chevand. Mirza Solaiman Khan ba Edval ve] "
            "tchand nefar [souedi digar be teraf] Kermanschah [harkat]; hasab ol-amr [Berlin motevaghef. Vajh] marhameti [vosoul, chokre gozaram]. "
            "Mostade'i hastem [mogharar farmaiand aghsat atie] monazzeman [beresanand. No] 5. — Wahid al-Molk.\n\n"
            "**Full Dispatch English Translation**:\n"
            "\"To His Most Noble Excellency Nizam es-Saltaneh, Kermanshah:\n"
            "No. 9 and No. 10 received. Taqizadeh is apparently in agreement/company with Your Excellency, and is sorry about Nadolny's conduct. "
            "I am busy taking steps so that basic guarantees may be prepared. Mirza Soleiman Khan, with [Colonel] Edwall and several other Swedes, "
            "set out toward Kermanshah, [and] by order is detained in Berlin. The granted funds have been received; I offer thanks. "
            "I beg you to arrange that future installments be delivered regularly. No. 5. — Wahid al-Molk.\""
        ),
        "historical_context": (
            "Sent in February 1917 (PAAA RZ 201/19164, Persien 23, Band 9, image 55) from Wahid al-Molk to Nizam es-Saltaneh in Kermanshah, "
            "using the exact same shared 23-symbol 2-digit figure code as the late-1916 dispatches. "
            "Names Sayyed Hasan Taqizadeh (spelled `taghzadh`), German diplomat Rudolf Nadolny (head of the Foreign Office Persia section), "
            "Mirza Soleiman Khan, and Colonel Hjalmar Edwall (`edval`) with Swedish gendarmerie officers bound for Kermanshah who were halted in Berlin."
        ),
    },
    {
        "slug": "paaa_rz201_19162_img208",
        "source_id": "PAAA_RZ201_19162_img208",
        "title": "Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — October 1916",
        "archive": "Politisches Archiv des Auswärtigen Amts (PAAA), Berlin",
        "shelfmark": "RZ 201/19162 (Persien 23, Band 7), images 207–208, A 28727",
        "date": "1916-10",
        "url": "https://www.ww1ciphers.com/message/paaa-rz201-19162-img208-unidentified",
        "genuineness_citations": [
            {
                "url": "https://www.ww1ciphers.com/message/paaa-rz201-19162-img208-unidentified",
                "http_status": 200,
                "note": "Listed on ww1ciphers.com/messages/undeciphered; Code not identified (Persian figure code, two-figure groups for letters); no decipherment published.",
            }
        ],
        "raw_transcript": (
            "Hazratachraf Nizamassalteneh Kermanchah1\n"
            "telgrafat 68 47 61 25 62 bevasateh 27 26 61 26 45 62 25 47 46 25 vemalum nebudan 68 25 49 47 44 26 46 telgrafat arznachodeh yagmahnimast 23 26 29 44 hastam\n"
            "tabatabai 63 29 25 49 23 65 29 23 26 46 25 49 ertabatKatbi telgrafi 21 25 61 47 49 braie 62 25 68 49 47 44 bicharte 63 62 26 27 46 29 25 29 vechenakhtan 46 43 48 65 49 25 62 Hazratachraf vesaer\n"
            "misael 48 65 22 46 47 21 46 muteasafaneh 25 29 49 25 44 46 25 hazer 44 25 22 46 26 21 26 25 44 21 dafalvaght 49 49 48 43 44 25 44 21 ekhtar 61 25 49 47 Kebebandeh 48 25 62 25 23 48 25 61 21 25 44 21\n"
            "rezaiatbakhch 44 47 63 62 Khubast hazratachraf 21 25 61 25 44 28 25 45 26 22 46 25 61 biavarid bandeh vetabatabai 46 25 49 bevezifeh 25 49 25 29 balkeh 48 25 61 47 bechevad 25 29 49 25 44 46 25 mizuyand 42 65 29 beghadrlozum 49 47 61 26 61 25 44 47 49 braie 49 43 26 49 49 25 62 ham 26 27 21 25 49 22 46 43 21 26 46\n"
            "Wahidalmolk\n"
        ),
        "canonical_rule": "Extract all whitespace-delimited 2-digit cipher tokens (21..68) in order from raw_ciphertext.txt (ignoring inline Romanized Persian clear words, header line, and signature).",
        "prose_segmented": (
            "zirat gereftaiha zamineh beln slambul be ham darim tazmin steghlal hokumat "
            "kuchidh almanha nachedeand mmkonand rami katab kardand nist "
            "daranja fechar ham amal kari almanha pul mireranim moemmat egdam chodeh"
        ),
        "english_translation": (
            "(Deciphered cipher segments in sequence:) received [written 'zirat' for 'ziarat'] / difficulties / context [or ground] / "
            "Berlin [written 'beln'] / Istanbul also / we have / guarantee / independence / government / "
            "striven / the Germans / have not agreed / they stall / official [written 'rami' for 'rasmi'] / "
            "addressed / is not / pressure there / also / duty/action / something / the Germans / money / "
            "we will deliver [written 'mireranim' for 'miresanim'] / munitions / action has been taken."
        ),
        "mixed_dispatch": (
            "Hazrat-e Ashraf Nizam es-Saltaneh, Kermanshah:\n"
            "Telgrafat [zirat (=ziarat)]. Bevasateh [gereftaiha] ve malum nebudan [zamineh] telgrafat arz nachodeh. "
            "Yag mah nim ast [beln (=Berlin)] hastam. Tabatabai [slambul (=Stambul) be ham] ertabat katbi telgrafi [darim] "
            "beraie [tazmin] bi-chart-e [steghlal] ve chenakhtan [hokumat] Hazrat-e Ashraf ve saer misael [kuchidh]. "
            "Muteasafaneh [almanha] hazer [nachedeand], daf' al-vaght [mmkonand]. Ekhtar [rami (=rasmi)] ke be bandeh [katab kardand] "
            "rezaiat-bakhch [nist]. Khub ast Hazrat-e Ashraf [dar anja fechar] biavarid. Bandeh ve Tabatabai [ham] be vezifeh [amal], "
            "balkeh [kari] bechevad. [Almanha] miguyand [pul] be ghadr-e lozum [mireranim (=miresanim)]; beraie [moemmat] ham [egdam chodeh]. — Wahid al-Molk.\n\n"
            "**Full Dispatch English Translation**:\n"
            "\"To His Most Noble Excellency Nizam es-Saltaneh, Kermanshah:\n"
            "The telegrams have been received. Due to difficulties and uncertainty of the situation, telegrams had not been submitted. "
            "I have been in Berlin for a month and a half. Tabatabai [is in] Istanbul; we also maintain written and telegraphic contact, "
            "and have striven to secure an unconditional guarantee of independence, recognition of Your Excellency's government, and other matters. "
            "Unfortunately the Germans have not yet agreed and are stalling; the official communication they addressed to me is not satisfactory. "
            "It would be well if Your Excellency would apply pressure there. Tabatabai and I are also doing our duty so that something may be accomplished. "
            "The Germans say they will provide money as needed; action has also been taken regarding munitions. — Wahid al-Molk.\""
        ),
        "historical_context": (
            "Sent in October 1916 (forwarded by the German Foreign Office on 24 October 1916 via the Embassy in Constantinople, "
            "registered A 28727 in PAAA RZ 201/19162, Persien 23, Band 7, images 207–208) by Wahid al-Molk to Nizam es-Saltaneh in Kermanshah. "
            "Documents the diplomatic negotiations in Berlin and Istanbul (with Seyyed Zia / Tabatabai) seeking formal German guarantees "
            "of Persian independence, recognition of the Kermanshah provisional government, financial subsidies, and munitions supplies."
        ),
    },
]


def extract_tokens_by_rule(raw_text: str, slug: str) -> list[str]:
    lines = raw_text.splitlines()
    body = "\n".join(lines[1:-1])  # strip header and signature
    if slug == "paaa_rz201_19164_img055":
        toks: list[str] = []
        for word in body.split():
            if word.isdigit():
                if word in ("44439", "444310", "44435"):
                    toks.extend(["44", "43"])
                else:
                    assert len(word) % 2 == 0, f"Odd digit block: {word}"
                    toks.extend(word[i : i + 2] for i in range(0, len(word), 2))
        return toks
    return [w for w in body.split() if w.isdigit() and len(w) == 2]


def main() -> None:
    sol_root = ROOT / "solutions"
    sol_root.mkdir(parents=True, exist_ok=True)

    for t in TARGETS:
        slug = t["slug"]
        sdir = sol_root / slug
        sdir.mkdir(parents=True, exist_ok=True)

        raw_txt = t["raw_transcript"]
        tokens = extract_tokens_by_rule(raw_txt, slug)
        sha = hashlib.sha256(" ".join(tokens).encode("utf-8")).hexdigest()

        # 1. metadata.json
        meta = {
            "target_id": slug,
            "source_id": t["source_id"],
            "title": t["title"],
            "archive": t["archive"],
            "shelfmark": t["shelfmark"],
            "date": t["date"],
            "language": "fa_rom",
            "cipher_family": "monoalphabetic",
            "url": t["url"],
            "exclusion_checked": True,
            "genuineness_verified": True,
            "genuineness_citations": t["genuineness_citations"],
        }
        (sdir / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")

        # 2. raw_ciphertext.txt
        (sdir / "raw_ciphertext.txt").write_text(raw_txt, encoding="utf-8")

        # 3. canonical_tokens.json
        canon = {
            "canonical_rule": t["canonical_rule"],
            "mode": "token",
            "tokens": tokens,
            "damaged_indices": [],
            "normalized_stream_sha256": sha,
        }
        (sdir / "canonical_tokens.json").write_text(json.dumps(canon, indent=2, ensure_ascii=False), encoding="utf-8")

        # 4. key_table.json
        used = sorted(set(tokens))
        entries = {}
        for tok in used:
            pt_ch, ev = SHARED_KEY[tok]
            entries[tok] = {
                "plaintext": pt_ch,
                "entry_type": "letter",
                "evidence": ev,
            }
        kt = {
            "target_id": slug,
            "cipher_family": "monoalphabetic",
            "language": "fa_rom",
            "normalized_stream_sha256": sha,
            "key_parameters": {
                "key_structure": "2-digit coordinates (rows 2x, 4x, 6x; cols 1..9) mapping 1-to-1 to 23 French-style Romanized Persian letters",
                "shared_series": "wahid_al_molk_persian_1916_1917",
            },
            "entries": entries,
        }
        (sdir / "key_table.json").write_text(json.dumps(kt, indent=2, ensure_ascii=False), encoding="utf-8")

        # 5. aligned_tokens.json
        aligned = []
        for idx, tok in enumerate(tokens):
            aligned.append(
                {
                    "index": idx,
                    "raw_token": tok,
                    "plaintext": SHARED_KEY[tok][0],
                    "entry_type": "letter",
                    "homophone_index": 0,
                    "is_damaged": False,
                }
            )
        (sdir / "aligned_tokens.json").write_text(json.dumps(aligned, indent=2, ensure_ascii=False), encoding="utf-8")

        # 6. recovered_plaintext.txt
        rec_md = (
            f"## Original-Language Prose\n\n{t['prose_segmented']}\n\n"
            f"## Idiomatic English Translation\n\n{t['english_translation']}\n\n"
            f"## Full Reconstructed Dispatch (Inline Cleartext + Deciphered)\n\n{t['mixed_dispatch']}\n\n"
            f"## Historical Context\n\n{t['historical_context']}\n"
        )
        (sdir / "recovered_plaintext.txt").write_text(rec_md, encoding="utf-8")

        # Run independent verification checks via acceptance_helpers!
        indep_records, decoded_stream = ah.decode_tokens_independent(tokens, [], kt)
        prose_sec = ah.extract_markdown_section(rec_md, "Original-Language Prose")
        assert ah.norm_prose(decoded_stream) == ah.norm_prose(prose_sec), f"{slug}: Check B norm_prose mismatch!"
        sanitized = [{k: v for k, v in r.items() if k != "raw_token"} for r in aligned]
        reenc = ah.reencode_tokens_independent(sanitized, {}, kt)
        assert reenc == tokens, f"{slug}: Check C mismatch!"
        stats = ah.run_independent_permutation_control(tokens, [], kt, "fa_rom", num_shuffles=200, seed=20261214)
        print(f"VERIFIED {slug}: N={len(tokens)}, V={len(used)}, sha={sha[:12]}..., z={stats['z_score']:.2f}, p={stats['p_value']:.5f}")


if __name__ == "__main__":
    main()
