"""Reproducible stdlib-only replay of HStA Darmstadt, D 4 Nr. 376/4 key sheet.

Catalogue #1637 ("Geheimalphabet und Personenverschlüsselung", images 100-101,
camera frames 0251-0252). Encodes the complete reciprocal AMORE alphabet,
numeral table, 15-person nomenclator, and 5-place table transcribed directly
from high-resolution Arcinsys Hessen scans, and verifies both worked examples
on image 100 (including the previously unread final token 'fqxpqzbqo.').
"""

import json
import pathlib
import sys

TOP_ROW = "amorebcdfghi"
BOT_ROW = "klnpqstuwxyz"

assert len(TOP_ROW) == 12 and len(BOT_ROW) == 12

ALPHABET_MAP = {}
for t, b in zip(TOP_ROW, BOT_ROW):
    ALPHABET_MAP[t] = b
    ALPHABET_MAP[b] = t

# Numeral substitutions transcribed from image 100 (frame 0251), p100_nums_zoom.png.
# 'x' serves as the trailing zero digit for 10 ('fx') and 20 ('bx').
NUMERAL_MAP = {
    "1": "f",
    "2": "b",
    "3": "p",
    "4": "c",
    "5": "n",
    "6": "o",
    "7": "s",
    "8": "q",
    "9": "m",
    "10": "fx",
    "20": "bx",
}

# 15-person nomenclator transcribed from image 101 (frame 0252).
# Reading notes:
#   - row 6: Kurrent 'h' in 'Anhalt' (some readers might glance 'Anbalt').
#   - row 7: 'Foca' (clear 'c').
#   - row 8: 'Pelimene' (initial capital 'P', matching 'Philis').
#   - row 9: 'H. Andrein' (two-post capital 'H' with dot).
PEOPLE_TABLE = [
    {"row": 1, "label": "Regierender Herzog", "letter": "L", "number": 24, "pseudonyms": ["Lisander", "Lycaon", "Leontes"]},
    {"row": 2, "label": "Herzog F. Carl.", "letter": "A", "number": 12, "pseudonyms": ["Apollo", "Arideno", "Atreus"]},
    {"row": 3, "label": "Verwittibte Herzogin", "letter": "D", "number": 10, "pseudonyms": ["Diana", "Denira"]},
    {"row": 4, "label": "Regierende Herzogin", "letter": "M", "number": 13, "pseudonyms": ["Medea", "Melinda"]},
    {"row": 5, "label": "Prinzessin", "letter": "I", "number": 9, "pseudonyms": ["Irene", "Juno"]},
    {"row": 6, "label": "Prinz v. Anhalt.", "letter": "C", "number": 15, "pseudonyms": ["Cadmus", "Carion"]},
    {"row": 7, "label": "deß Prinz Hoffmeister", "letter": "F", "number": 18, "pseudonyms": ["Foca", "Florindo"]},
    {"row": 8, "label": "Fräulein v. Menzingen", "letter": "P", "number": 20, "pseudonyms": ["Philis", "Pelimene"]},
    {"row": 9, "label": "H. Andrein", "letter": "E", "number": 16, "pseudonyms": ["Eris", "Eromena"]},
    {"row": 10, "label": "Oberjägermeisterin", "letter": "B", "number": 7, "pseudonyms": ["Bellona", "Belinda"]},
    {"row": 11, "label": "Geismarin", "letter": "O", "number": 3, "pseudonyms": ["Orelia", "Ortensia"]},
    {"row": 12, "label": "General Lieutenant", "letter": "N", "number": 40, "pseudonyms": ["Ninius", "Nero"]},
    {"row": 13, "label": "Fürst v. Zollern", "letter": "H", "number": 30, "pseudonyms": ["Hector", "Heron"]},
    {"row": 14, "label": "Fürstin v. Zollern", "letter": "S", "number": 19, "pseudonyms": ["Silmene", "Selinda"]},
    {"row": 15, "label": "Stafort", "letter": "V", "number": 2, "pseudonyms": ["Ulysses", "Ursino"]},
]

# 5-place table transcribed from image 101 (frame 0252), bottom.
# Reading notes:
#   - row 2: 'Waldeburg' (likely Waldenburg/Waldburg); 'Saim' (sic, likely Siam;
#     could also be read paleographically as 'Caim'/'Kaim' though initial stroke
#     resembles 'S').
PLACES_TABLE = [
    {"row": 1, "label": "Stutgard", "pseudonyms": ["Tunis", "Tripoli"]},
    {"row": 2, "label": "Waldeburg", "pseudonyms": ["Memphis", "Saim"]},
    {"row": 3, "label": "Stetten", "pseudonyms": ["Mecca", "Agra"]},
    {"row": 4, "label": "Winnethal", "pseudonyms": ["Goa", "Canada"]},
    {"row": 5, "label": "Durlach", "pseudonyms": ["Roma", "Athen"]},
]

# Worked examples on image 100 (frame 0251)
WORKED_EXAMPLES = [
    {
        "id": "example_1",
        "plaintext_prompt": "Gnad",
        "ciphertext_ms": "xoku",
        "expected_decoded": "gnad",
        "note": "Explained letter-by-letter in German prose on image 100 (g->x, n->o, a->k, d->u).",
    },
    {
        "id": "example_2_numeral",
        "plaintext_prompt": "3",
        "ciphertext_ms": "p",
        "expected_decoded": "3",
        "kind": "numeral",
        "note": "From 'in 3. Tagen' -> 'in p. ckxqo'.",
    },
    {
        "id": "example_2_word_tagen",
        "plaintext_prompt": "Tagen",
        "ciphertext_ms": "ckxqo",
        "expected_decoded": "tagen",
        "note": "From 'in 3. Tagen' -> 'in p. ckxqo'.",
    },
    {
        "id": "example_2_person",
        "plaintext_prompt": "Fürst v. Zollern",
        "ciphertext_ms": "Hector",
        "expected_decoded": "Fürst v. Zollern",
        "kind": "person_pseudonym",
        "note": "Matches row 13 of image 101.",
    },
    {
        "id": "example_2_place",
        "plaintext_prompt": "Stutgard",
        "ciphertext_ms": "Tripoli",
        "expected_decoded": "Stutgard",
        "kind": "place_pseudonym",
        "note": "Matches row 1 of image 101 place table.",
    },
    {
        "id": "example_2_final_verb",
        "plaintext_prompt": "weg gehen",
        "ciphertext_ms": "fqxpqzbqo",
        "expected_decoded": "wegreisen",
        "note": (
            "Previously unread final word on image 100 (issue #2329). "
            "Exact 9/9 reciprocal decode yields 'wegreisen' ('weg reisen'): "
            "the writer wrote 'weg gehen.' in the plaintext prompt above and "
            "enciphered its synonym 'wegreisen' below."
        ),
    },
]


def amore_transform(text: str) -> str:
    """Apply the reciprocal 24-letter AMORE substitution (I/J and U/V merged)."""
    out = []
    for ch in text.lower():
        if ch == "j":
            ch = "i"
        elif ch == "v":
            ch = "u"
        out.append(ALPHABET_MAP.get(ch, ch))
    return "".join(out)


def run_replay() -> dict:
    inv_num = {v: k for k, v in NUMERAL_MAP.items()}
    inv_people = {p: r["label"] for r in PEOPLE_TABLE for p in r["pseudonyms"]}
    inv_places = {p: r["label"] for r in PLACES_TABLE for p in r["pseudonyms"]}

    # Verify involutive property across all 24 letters
    assert len(ALPHABET_MAP) == 24
    for ch in TOP_ROW + BOT_ROW:
        assert amore_transform(amore_transform(ch)) == ch, f"Not involutive at {ch}"
        assert ALPHABET_MAP[ch] != ch, f"Fixed point at {ch}"

    # Replay every worked example
    results = []
    all_ok = True
    for ex in WORKED_EXAMPLES:
        kind = ex.get("kind", "amore")
        ct = ex["ciphertext_ms"]
        if kind == "amore":
            decoded = amore_transform(ct)
            roundtrip = amore_transform(decoded)
            ok = decoded == ex["expected_decoded"] and roundtrip == ct
        elif kind == "numeral":
            decoded = inv_num.get(ct)
            roundtrip = NUMERAL_MAP.get(decoded) if decoded else None
            ok = decoded == ex["expected_decoded"] and roundtrip == ct
        elif kind == "person_pseudonym":
            decoded = inv_people.get(ct)
            roundtrip = ct if decoded == ex["expected_decoded"] else None
            ok = decoded == ex["expected_decoded"]
        elif kind == "place_pseudonym":
            decoded = inv_places.get(ct)
            roundtrip = ct if decoded == ex["expected_decoded"] else None
            ok = decoded == ex["expected_decoded"]
        else:
            decoded = None
            roundtrip = None
            ok = False
        all_ok = all_ok and ok
        results.append(
            {
                "id": ex["id"],
                "kind": kind,
                "plaintext_prompt": ex["plaintext_prompt"],
                "ciphertext_ms": ct,
                "decoded": decoded,
                "expected_decoded": ex["expected_decoded"],
                "re_encoded": roundtrip,
                "match": ok,
                "note": ex["note"],
            }
        )

    # Full sentence reconstruction for worked example #2
    ex2_ct = "der Hector wird in p. ckxqo von Tripoli fqxpqzbqo."
    ex2_pt = (
        f"der {inv_people['Hector']} wird in {inv_num['p']}. "
        f"{amore_transform('ckxqo')} von {inv_places['Tripoli']} "
        f"{amore_transform('fqxpqzbqo')}."
    )

    # Structural uniqueness checks on tables
    all_person_codes = [p for r in PEOPLE_TABLE for p in r["pseudonyms"]]
    all_person_letters = [r["letter"] for r in PEOPLE_TABLE]
    all_person_nums = [r["number"] for r in PEOPLE_TABLE]
    all_place_codes = [p for r in PLACES_TABLE for p in r["pseudonyms"]]

    payload = {
        "catalogue_id": 1637,
        "shelfmark": "HStA Darmstadt, D 4 Nr. 376/4",
        "key_images": ["hstad_d_4_nr_376--4_100.jpg", "hstad_d_4_nr_376--4_101.jpg"],
        "key_frames": ["0251", "0252"],
        "alphabet": {"top_row": TOP_ROW, "bottom_row": BOT_ROW, "size": len(ALPHABET_MAP)},
        "numeral_map": NUMERAL_MAP,
        "people_count": len(PEOPLE_TABLE),
        "people_pseudonym_count": len(all_person_codes),
        "unique_person_pseudonyms": len(set(all_person_codes)) == len(all_person_codes),
        "unique_person_letters": len(set(all_person_letters)) == len(all_person_letters),
        "unique_person_numbers": len(set(all_person_nums)) == len(all_person_nums),
        "places_count": len(PLACES_TABLE),
        "places_pseudonym_count": len(all_place_codes),
        "unique_place_pseudonyms": len(set(all_place_codes)) == len(all_place_codes),
        "people_table": PEOPLE_TABLE,
        "places_table": PLACES_TABLE,
        "worked_examples": results,
        "worked_example_2_ciphertext": ex2_ct,
        "worked_example_2_decoded": ex2_pt,
        "all_worked_examples_verified": all_ok,
    }
    return payload


def main() -> int:
    payload = run_replay()
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload["all_worked_examples_verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
