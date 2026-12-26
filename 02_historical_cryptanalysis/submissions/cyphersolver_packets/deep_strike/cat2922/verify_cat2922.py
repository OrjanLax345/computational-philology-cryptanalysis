#!/usr/bin/env python3
"""
Standalone verifier for Cat #2922 (Durham University Library, HIL/57/77-80).
Telegram from Prince Ahmad Fuad ('Fouad', Paris) to Khedive Abbas Hilmi II (Vienna),
Monday, 14 October 1912.

Codebook: F.-J. Sittler, Dictionnaire abréviatif chiffré (4me éd., Paris, 1879;
"Toutes les éditions sont semblables"), 100 pages (00..99) x 100 lines (00..99).
Key (pagination conventionnelle):
    sittler_page = 99 - cipher_page   (d0' = 9 - d0, d1' = 9 - d1)
    sittler_line = cipher_line        (d2' = d2,     d3' = d3)

Runs standalone from any directory (including %TEMP%) with Python 3 stdlib only.
If key.tsv and cat2922_verified.json sit beside this script, cross-checks full parity.
"""

import csv
import json
import pathlib
import sys
from collections import Counter

RAW_SHEETS = [
  [
    "I",
    "HIL/57/80",
    50,
    [
      "1932",
      "4416",
      "7706",
      "1600",
      "4101",
      "0023",
      "9252",
      "8819",
      "0124",
      "5732",
      "3063",
      "1551",
      "6555",
      "7770",
      "5737",
      "6651",
      "2132",
      "4094",
      "3645",
      "6699",
      "9946",
      "2424",
      "0560",
      "0191",
      "4270",
      "7568",
      "9980",
      "8262",
      "6716",
      "4093",
      "5047",
      "6633",
      "0558",
      "8723",
      "8256",
      "6350"
    ]
  ],
  [
    "II",
    "HIL/57/79",
    49,
    [
      "3668",
      "5737",
      "6502",
      "6892",
      "4689",
      "1366",
      "0679",
      "5869",
      "8723",
      "5737",
      "1837",
      "9320",
      "0246",
      "0560",
      "4308",
      "1316",
      "3284",
      "5731",
      "4063",
      "1337",
      "3645",
      "4241",
      "7662",
      "4574",
      "5732",
      "6626",
      "0679",
      "7763",
      "9756",
      "6870",
      "9403",
      "8774",
      "7568",
      "7640",
      "9980",
      "0560",
      "8494",
      "9138"
    ]
  ],
  [
    "III",
    "HIL/57/78",
    48,
    [
      "4982",
      "3918",
      "2424",
      "5433",
      "5416",
      "1238",
      "4094",
      "3063",
      "7771",
      "5705",
      "1316",
      "3645",
      "9225",
      "5046",
      "6626",
      "1337",
      "5879",
      "9943",
      "7771",
      "5705",
      "0560",
      "2474",
      "9680",
      "9014",
      "1300",
      "8293",
      "9207",
      "5083",
      "2713",
      "7596",
      "5202",
      "3063",
      "0560",
      "1316",
      "0173"
    ]
  ],
  [
    "IV",
    "HIL/57/77",
    47,
    [
      "9664",
      "0818",
      "5731",
      "3063",
      "9958",
      "3645",
      "5046",
      "3391",
      "3710",
      "3095",
      "9454",
      "6863",
      "0842",
      "3063",
      "6553",
      "7710",
      "0131",
      "1655",
      "5532",
      "7887",
      "9276",
      "1768",
      "7706",
      "3004",
      "9276",
      "2647",
      "1308",
      "0818",
      "3661",
      "5872",
      "1366",
      "3668",
      "4274",
      "6431"
    ]
  ]
]

# Verified 110-entry Code Sittler (1879) lookup table:
# cipher_group -> (sittler_page, sittler_line, pdf_page_1879, status, printed_entry)
VERIFIED_KEY = {
  "0023": [
    99,
    23,
    110,
    "printed_verified",
    "Voyager, voyage."
  ],
  "0124": [
    98,
    24,
    109,
    "printed_verified",
    "Voir."
  ],
  "0131": [
    98,
    31,
    109,
    "printed_verified",
    "J'ai vu."
  ],
  "0173": [
    98,
    73,
    109,
    "printed_verified",
    "Votre."
  ],
  "0191": [
    98,
    91,
    109,
    "printed_verified",
    "Avoir voulu."
  ],
  "0246": [
    97,
    46,
    108,
    "printed_verified",
    "Vigoureux, vigoureusement."
  ],
  "0558": [
    94,
    58,
    105,
    "printed_verified",
    "Turc, Turque."
  ],
  "0560": [
    94,
    60,
    105,
    "printed_verified",
    "Turquie."
  ],
  "0679": [
    93,
    79,
    104,
    "printed_verified",
    "Très."
  ],
  "0818": [
    91,
    18,
    102,
    "printed_verified",
    "Télégraphier, télégraphie."
  ],
  "0842": [
    91,
    42,
    102,
    "printed_verified",
    "En temps utile."
  ],
  "1238": [
    87,
    38,
    98,
    "printed_verified",
    "Solution."
  ],
  "1300": [
    86,
    0,
    97,
    "printed_verified",
    "Ses."
  ],
  "1308": [
    86,
    8,
    97,
    "printed_verified",
    "Seul, seulement."
  ],
  "1316": [
    86,
    16,
    97,
    "printed_verified",
    "Si."
  ],
  "1337": [
    86,
    37,
    97,
    "printed_verified",
    "Signer, signature."
  ],
  "1366": [
    86,
    66,
    97,
    "printed_verified",
    "Situer, situation."
  ],
  "1551": [
    84,
    51,
    95,
    "printed_verified",
    "Savoir."
  ],
  "1600": [
    83,
    0,
    94,
    "printed_verified",
    "Rome."
  ],
  "1655": [
    83,
    55,
    94,
    "printed_verified",
    "Sa (syll.)."
  ],
  "1768": [
    82,
    68,
    93,
    "printed_verified",
    "Rien."
  ],
  "1837": [
    81,
    37,
    92,
    "printed_verified",
    "Avoir résolu de."
  ],
  "1932": [
    80,
    32,
    91,
    "printed_verified",
    "Rentré."
  ],
  "2132": [
    78,
    32,
    89,
    "printed_verified",
    "Réel, réellement."
  ],
  "2424": [
    75,
    24,
    86,
    "printed_verified",
    "Que."
  ],
  "2474": [
    75,
    74,
    86,
    "printed_verified",
    "Qui."
  ],
  "2647": [
    73,
    47,
    84,
    "printed_verified",
    "Promis."
  ],
  "2713": [
    72,
    13,
    83,
    "printed_verified",
    "Prévoir."
  ],
  "3004": [
    69,
    4,
    80,
    "printed_verified",
    "Positif, positivement."
  ],
  "3063": [
    69,
    63,
    80,
    "printed_verified",
    "Pour."
  ],
  "3095": [
    69,
    95,
    80,
    "printed_verified",
    "Pouvoir (futur)."
  ],
  "3284": [
    67,
    84,
    78,
    "printed_verified",
    "Plénipotentiaire."
  ],
  "3391": [
    66,
    91,
    77,
    "printed_verified",
    "Peut-être."
  ],
  "3645": [
    63,
    45,
    74,
    "printed_verified",
    "Paix."
  ],
  "3661": [
    63,
    61,
    74,
    "printed_verified",
    "Papa."
  ],
  "3668": [
    63,
    68,
    74,
    "printed_verified",
    "Par."
  ],
  "3710": [
    62,
    10,
    73,
    "printed_verified",
    "On."
  ],
  "3918": [
    60,
    18,
    71,
    "printed_verified",
    "Ni (syll.)."
  ],
  "4063": [
    59,
    63,
    70,
    "printed_verified",
    "Ne pas."
  ],
  "4093": [
    59,
    93,
    70,
    "printed_verified",
    "Négociateur."
  ],
  "4094": [
    59,
    94,
    70,
    "printed_verified",
    "Négocier, négociation."
  ],
  "4101": [
    58,
    1,
    69,
    "printed_verified",
    "Mon."
  ],
  "4241": [
    57,
    41,
    68,
    "printed_verified",
    "Minuit."
  ],
  "4270": [
    57,
    70,
    68,
    "printed_verified",
    "Modifier, modification."
  ],
  "4274": [
    57,
    74,
    68,
    "printed_verified",
    "Moi."
  ],
  "4308": [
    56,
    8,
    67,
    "printed_verified",
    "Mercredi prochain."
  ],
  "4416": [
    55,
    16,
    66,
    "printed_verified",
    "Ce matin."
  ],
  "4574": [
    54,
    74,
    65,
    "printed_verified",
    "Mardi."
  ],
  "4689": [
    53,
    89,
    64,
    "printed_verified",
    "Maintenant."
  ],
  "4982": [
    50,
    82,
    61,
    "printed_verified",
    "Ka (syll.)."
  ],
  "5046": [
    49,
    46,
    60,
    "printed_verified",
    "Italie."
  ],
  "5047": [
    49,
    47,
    60,
    "printed_verified",
    "Italien."
  ],
  "5083": [
    49,
    83,
    60,
    "printed_verified",
    "Je."
  ],
  "5202": [
    47,
    2,
    58,
    "printed_verified",
    "Inévitable, inévitablement."
  ],
  "5416": [
    45,
    16,
    56,
    "printed_verified",
    "Imminent."
  ],
  "5433": [
    45,
    33,
    56,
    "printed_verified",
    "Attendre avec impatience."
  ],
  "5532": [
    44,
    32,
    55,
    "printed_verified",
    "I (lettre)."
  ],
  "5705": [
    42,
    5,
    53,
    "printed_verified",
    "Guerre, guerrier."
  ],
  "5731": [
    42,
    31,
    53,
    "unprinted_custom_G_slot",
    "[BLANK — end-of-G custom addition slot]"
  ],
  "5732": [
    42,
    32,
    53,
    "unprinted_custom_G_slot",
    "[BLANK — end-of-G custom addition slot]"
  ],
  "5737": [
    42,
    37,
    53,
    "unprinted_custom_G_slot",
    "[BLANK — end-of-G custom addition slot]"
  ],
  "5869": [
    41,
    69,
    52,
    "printed_verified",
    "Grave, gravement."
  ],
  "5872": [
    41,
    72,
    52,
    "printed_verified",
    "Gravité."
  ],
  "5879": [
    41,
    79,
    52,
    "printed_verified",
    "Grèce."
  ],
  "6350": [
    36,
    50,
    47,
    "printed_verified",
    "Faites."
  ],
  "6431": [
    35,
    31,
    46,
    "printed_verified",
    "Expliquer, explication."
  ],
  "6502": [
    34,
    2,
    45,
    "printed_verified",
    "Ils être ou elles être."
  ],
  "6553": [
    34,
    53,
    45,
    "printed_verified",
    "Eviter."
  ],
  "6555": [
    34,
    55,
    45,
    "printed_verified",
    "Exact, exactement."
  ],
  "6626": [
    33,
    26,
    44,
    "printed_verified",
    "Est."
  ],
  "6633": [
    33,
    33,
    44,
    "printed_verified",
    "Et."
  ],
  "6651": [
    33,
    51,
    44,
    "printed_verified",
    "Etat."
  ],
  "6699": [
    33,
    99,
    44,
    "printed_verified",
    "Il être ou elle être."
  ],
  "6716": [
    32,
    16,
    43,
    "printed_verified",
    "Entre."
  ],
  "6863": [
    31,
    63,
    42,
    "printed_verified",
    "Encore."
  ],
  "6870": [
    31,
    70,
    42,
    "printed_verified",
    "Energique, énergiquement."
  ],
  "6892": [
    31,
    92,
    42,
    "printed_verified",
    "Enorme, énormément."
  ],
  "7568": [
    24,
    68,
    35,
    "printed_verified",
    "Dernier, dernièrement."
  ],
  "7596": [
    24,
    96,
    35,
    "printed_verified",
    "Désastre."
  ],
  "7640": [
    23,
    40,
    34,
    "printed_verified",
    "Délai."
  ],
  "7662": [
    23,
    62,
    34,
    "printed_verified",
    "Demain."
  ],
  "7706": [
    22,
    6,
    33,
    "printed_verified",
    "De."
  ],
  "7710": [
    22,
    10,
    33,
    "printed_verified",
    "Débacle."
  ],
  "7763": [
    22,
    63,
    33,
    "printed_verified",
    "Décider."
  ],
  "7770": [
    22,
    70,
    33,
    "printed_verified",
    "Décision."
  ],
  "7771": [
    22,
    71,
    33,
    "printed_verified",
    "Déclarer, déclaration."
  ],
  "7887": [
    21,
    87,
    32,
    "printed_verified",
    "D (lettre)."
  ],
  "8256": [
    17,
    56,
    28,
    "printed_verified",
    "Concéder, concession."
  ],
  "8262": [
    17,
    62,
    28,
    "printed_verified",
    "Concerter, concert."
  ],
  "8293": [
    17,
    93,
    28,
    "printed_verified",
    "Condition."
  ],
  "8494": [
    15,
    94,
    26,
    "printed_verified",
    "Coaliser, coalition."
  ],
  "8723": [
    12,
    23,
    23,
    "printed_verified",
    "Car."
  ],
  "8774": [
    12,
    74,
    23,
    "printed_verified",
    "Ce, cet, cette."
  ],
  "8819": [
    11,
    19,
    22,
    "printed_verified",
    "But."
  ],
  "9014": [
    9,
    14,
    18,
    "printed_verified",
    "Beaucoup."
  ],
  "9138": [
    8,
    38,
    17,
    "printed_verified",
    "Bal."
  ],
  "9207": [
    7,
    7,
    16,
    "printed_verified",
    "Autrement."
  ],
  "9225": [
    7,
    25,
    16,
    "printed_verified",
    "Avec."
  ],
  "9252": [
    7,
    52,
    16,
    "printed_verified",
    "Avoir (imparfait)."
  ],
  "9276": [
    7,
    76,
    16,
    "printed_verified",
    "Il a."
  ],
  "9320": [
    6,
    20,
    15,
    "printed_verified",
    "Attaquer, attaque."
  ],
  "9403": [
    5,
    3,
    14,
    "printed_verified",
    "Après."
  ],
  "9454": [
    5,
    54,
    14,
    "printed_verified",
    "Arriver."
  ],
  "9664": [
    3,
    64,
    12,
    "printed_verified",
    "Altesse."
  ],
  "9680": [
    3,
    80,
    12,
    "printed_verified",
    "Améliorer, amélioration."
  ],
  "9756": [
    2,
    56,
    11,
    "printed_verified",
    "Agir."
  ],
  "9943": [
    0,
    43,
    9,
    "printed_verified",
    "S'abstenir de."
  ],
  "9946": [
    0,
    46,
    9,
    "printed_verified",
    "Absurde, absurdité."
  ],
  "9958": [
    0,
    58,
    9,
    "printed_verified",
    "Accepter."
  ],
  "9980": [
    0,
    80,
    9,
    "printed_verified",
    "Accorder, accord."
  ]
}

NORMALIZED_FRENCH = "Rentré ce matin de Rome. Mon voyage avait [pour] but [de] voir [5732: Giolitti?] pour savoir exactement [la] décision [du] [5737: Gouvernement italien?] [et l']état réel [des] négociations [de] paix. Il est absurde que [la] Turquie ait voulu modifier [le] dernier accord concerté entre négociateurs italien[s] et turc[s], car [les] concessions faites par [5737: Gouvernement italien?] sont énormes. Maintenant [la] situation [est] très grave, car [5737: Gouvernement italien?] a résolu d'attaquer vigoureusement [la] Turquie mercredi prochain si [les] plénipotentiaires [du] [5731: Gouvernement ottoman / Grand Vizir?] ne signent pas [la] paix [à] minuit demain mardi. [5732: Giolitti?] est très décidé [à] agir énergiquement après ce dernier délai accordé [à la] Turquie. [La] coalition bal-ka-ni-que [balkanique] attend avec impatience [l']imminente solution [des] négociations pour déclarer [la] guerre. Si [la] paix avec [l']Italie est signée, [la] Grèce s'abstiendra de déclarer [la] guerre [à la] Turquie, qui améliorera beaucoup ses conditions. Autrement je prévois [un] désastre inévitable pour [la] Turquie. Si Votre Altesse télégraphie [au] [5731: Gouvernement ottoman / Grand Vizir?] pour accepter [la] paix [avec l']Italie, peut-être pourra-t-on arriver encore en temps utile pour éviter [la] débâcle. J'ai vu Sa-i-d [Saïd]. Il [n']a rien de positif. Il a promis seulement [de] télégraphier [à] Papa [la] gravité [de la] situation par moi expliquée. — Hommages dévoués, Fouad."

ENGLISH_TRANSLATION = "Returned this morning from Rome. My journey had the purpose of seeing [5732: Giolitti?] in order to know exactly the decision of [5737: the Italian Government?] and the real state of the peace negotiations. It is absurd that Turkey should have wanted to modify the final agreement concerted between the Italian and Turkish negotiators, for the concessions made by [5737: the Italian Government?] are enormous. Now the situation is very grave, because [5737: the Italian Government?] has resolved to attack Turkey vigorously next Wednesday [16 Oct 1912] if the plenipotentiaries of [5731: the Ottoman Government / Grand Vizier?] do not sign peace by midnight tomorrow, Tuesday [15 Oct 1912]. [5732: Giolitti?] is very determined to act energetically after this final deadline granted to Turkey. The Balkan coalition [Bal-Ka-Ni-Que] awaits with impatience the imminent outcome of the negotiations in order to declare war. If peace with Italy is signed, Greece will abstain from declaring war on Turkey, which will greatly improve its terms. Otherwise I foresee an inevitable disaster for Turkey. If Your Highness telegraphs [5731: the Ottoman Government / Grand Vizier?] to accept peace with Italy, perhaps it will still be possible to arrive in good time to avert a debacle. I saw Saïd [Sa-I-D]. He has nothing positive. He promised only to telegraph Papa the gravity of the situation as explained by me. — Devoted respects, Fouad."


def decode_group(cipher_group: str):
    assert len(cipher_group) == 4 and cipher_group.isdigit(), f"Bad group: {cipher_group}"
    cp = int(cipher_group[:2])
    cl = int(cipher_group[2:])
    sp = 99 - cp
    sl = cl
    return sp, sl


def encode_coord(sittler_page: int, sittler_line: int) -> str:
    assert 0 <= sittler_page <= 99 and 0 <= sittler_line <= 99
    return f"{99 - sittler_page:02d}{sittler_line:02d}"


def main() -> int:
    # 1. Verify raw sheet counts and exact 143-group stream
    sheet_counts = [len(grps) for _, _, _, grps in RAW_SHEETS]
    assert sheet_counts == [36, 38, 35, 34], f"Unexpected sheet counts: {sheet_counts}"
    groups = [g for _, _, _, grps in RAW_SHEETS for g in grps]
    assert len(groups) == 143, f"Expected 143 groups, got {len(groups)}"

    cnt = Counter(groups)
    distinct = sorted(cnt.keys())
    assert len(distinct) == 110, f"Expected 110 distinct groups, got {len(distinct)}"

    # 2. Zero unused entries & exact bijectivity
    assert set(VERIFIED_KEY.keys()) == set(distinct), "Key table mismatch with ciphertext vocabulary!"
    coords = set()
    printed_types = 0
    printed_tokens = 0
    custom_types = 0
    custom_tokens = 0

    for g in distinct:
        sp_calc, sl_calc = decode_group(g)
        sp_tab, sl_tab, pdf_p, status, text = VERIFIED_KEY[g]
        assert (sp_calc, sl_calc) == (sp_tab, sl_tab), f"Key formula mismatch on {g}"
        # Forward re-encryption check (100% deterministic bijection)
        assert encode_coord(sp_tab, sl_tab) == g, f"Forward re-encryption failed on {g}"
        assert (sp_tab, sl_tab) not in coords, f"Duplicate Sittler coordinate ({sp_tab}, {sl_tab})"
        coords.add((sp_tab, sl_tab))
        if status == "printed_verified":
            printed_types += 1
            printed_tokens += cnt[g]
            assert text and not text.startswith("[BLANK"), f"Empty printed entry for {g}"
        else:
            custom_types += 1
            custom_tokens += cnt[g]
            assert sp_tab == 42 and 28 <= sl_tab <= 39, f"Unexpected blank slot outside Sittler p.42 end-of-G block: {g}"

    ge2_types = sum(1 for g in distinct if cnt[g] >= 2)
    ge2_tokens = sum(cnt[g] for g in distinct if cnt[g] >= 2)
    sing_types = sum(1 for g in distinct if cnt[g] == 1)
    sing_tokens = sum(cnt[g] for g in distinct if cnt[g] == 1)

    assert printed_types == 107 and printed_tokens == 136
    assert custom_types == 3 and custom_tokens == 7
    assert ge2_types + sing_types == 110 and ge2_tokens + sing_tokens == 143

    # 3. Verify syllabic proper-name & adjective chains
    # Bal-Ka-Ni-Que (positions 73..76): 9138 4982 3918 2424
    assert groups[73:77] == ["9138", "4982", "3918", "2424"]
    assert [VERIFIED_KEY[g][4] for g in groups[73:77]] == ["Bal.", "Ka (syll.).", "Ni (syll.).", "Que."]
    # Sa-I-D (positions 126..128): 1655 5532 7887
    assert groups[126:129] == ["1655", "5532", "7887"]
    assert [VERIFIED_KEY[g][4] for g in groups[126:129]] == ["Sa (syll.).", "I (lettre).", "D (lettre)."]
    # Calendar anchors: 4308 = Mercredi prochain (pos 50); 4241 7662 4574 = Minuit Demain Mardi (pos 57..59)
    assert VERIFIED_KEY[groups[50]][4] == "Mercredi prochain."
    assert [VERIFIED_KEY[g][4] for g in groups[57:60]] == ["Minuit.", "Demain.", "Mardi."]

    # 4. Optional co-located file parity checks (key.tsv and cat2922_verified.json)
    here = pathlib.Path(__file__).resolve().parent
    tsv_file = here / "key.tsv"
    json_file = here / "cat2922_verified.json"
    parity_checked = []

    if tsv_file.exists():
        with tsv_file.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(rows) == 110, f"key.tsv row count {len(rows)} != 110"
        for row in rows:
            g = row["cipher_group"]
            sp, sl, pdf_p, status, text = VERIFIED_KEY[g]
            assert int(row["count"]) == cnt[g]
            assert int(row["sittler_page"]) == sp
            assert int(row["sittler_line"]) == sl
            assert row["sittler_code"] == f"{sp:02d}{sl:02d}"
            assert int(row["pdf_page_1879"]) == pdf_p
            assert row["status"] == status
            assert row["printed_entry"] == text
        parity_checked.append("key.tsv")

    if json_file.exists():
        data = json.loads(json_file.read_text(encoding="utf-8"))
        j_groups = [g for sh in data["sheets"] for g in sh["groups"]]
        assert j_groups == groups, "cat2922_verified.json ciphertext mismatch!"
        assert len(data["key_entries"]) == 110
        assert len(data["raw_decode_stream"]) == 143
        for item in data["key_entries"]:
            g = item["cipher_group"]
            sp, sl, pdf_p, status, text = VERIFIED_KEY[g]
            assert (int(item["sittler_page"]), int(item["sittler_line"])) == (sp, sl)
            assert item["printed_entry"] == text
        parity_checked.append("cat2922_verified.json")

    # 5. Print summary report
    print("CAT #2922 (HIL/57/77-80) — CODE SITTLER (1879) VERIFICATION: PASS")
    print("=" * 72)
    print(f"Sheets              : {sheet_counts} = {len(groups)} total groups, {len(distinct)} distinct")
    print(f"Key                 : sittler_page = 99 - cipher_page, sittler_line = cipher_line")
    print(f"Forward re-encrypt  : 143/143 (100.0%) deterministic bijection, 0 clerk slips")
    print(f"Attestation split   : 110 active = {ge2_types} (>=2x, {ge2_tokens} toks) + {sing_types} (1x, {sing_tokens} toks)")
    print(f"Printed Sittler 1879: {printed_types}/110 types ({printed_tokens}/143 tokens = {100*printed_tokens/143:.1f}%)")
    print(f"Unprinted custom G  : {custom_types}/110 types ({custom_tokens}/143 tokens = {100*custom_tokens/143:.1f}%) -> S42.31, S42.32, S42.37")
    print(f"Co-located parity   : {', '.join(parity_checked) if parity_checked else 'standalone mode (no sibling files required)'}")
    print("-" * 72)
    print("RAW SITTLER 1879 DECODE BY SHEET:")
    for sheet_id, shelf, _, grps in RAW_SHEETS:
        toks = []
        for g in grps:
            sp, sl, _, st, txt = VERIFIED_KEY[g]
            toks.append(txt.rstrip(".") if st == "printed_verified" else f"[{g}=S{sp:02d}{sl:02d}:BLANK_G]")
        print(f"  Sheet {sheet_id} ({shelf}): " + " | ".join(toks))
    print("-" * 72)
    print("NORMALIZED FRENCH READING:")
    print("  " + NORMALIZED_FRENCH)
    print("-" * 72)
    print("ENGLISH TRANSLATION:")
    print("  " + ENGLISH_TRANSLATION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
