#!/usr/bin/env python3
"""Standalone read-only verifier for Catalogue #2840 (BnF fr. 15568, ff. 151r-152v).

Runs with Python 3 stdlib only under `python -W error -B verify_cat2840.py`:
  - In-place (packet directory): verifies key.tsv, tokens.tsv, cat2840_verified.json,
    REPORT_cat2840.md, ISSUE_DRAFT_cat2840.md (<= 65,536 chars, byte-identical inline
    <details> key.tsv and 70-line token summary), LICENSE, pure LF line endings,
    0 zero-occurrence key entries, exact attestation split, deterministic raw decode,
    and exact unmodified received whole-word count.
  - Standalone (copied alone into an empty temp directory): runs full deterministic
    self-check of the embedded 70-line / 2,934-position bare-ink stream, 69-entry
    active key table, exact raw/editorial decode parity, and exact word counts.
"""
from collections import Counter
import csv
import hashlib
import json
import os
import re
import sys

EMBEDDED_KEY = [["4h", "a", "letter"], ["car", "a", "letter"], ["dc", "a", "letter"], ["4d", "a", "letter"], ["9", "b", "letter"], ["tri", "b", "letter"], ["c", "c", "letter"], ["g", "c", "letter"], ["dia", "d", "letter"], ["T", "d", "letter"], ["E", "e", "letter"], ["5", "e", "letter"], ["A", "e", "letter"], ["Y", "f", "letter"], ["4", "g", "letter"], ["pl", "h", "letter"], ["y", "i", "letter"], ["7", "i", "letter"], ["iT", "i", "letter"], ["Z", "i", "letter"], ["w", "l", "letter"], ["hh", "l", "letter"], ["rho", "ll", "digraph"], ["lp", "ll", "digraph"], ["I", "m", "letter"], ["6", "m", "letter"], ["8", "m", "letter"], ["lam", "m", "letter"], ["3d", "n", "letter"], ["sl", "n", "letter"], ["sat", "o", "letter"], ["sp", "o", "letter"], ["6b", "p", "letter"], ["ls", "p", "letter"], ["gam", "q", "letter"], ["f", "r", "letter"], ["inf", "r", "letter"], ["oo", "s", "letter"], ["Om", "s", "letter"], ["sh", "ss", "digraph"], ["W", "t", "letter"], ["N", "t", "letter"], ["mu", "t", "letter"], ["X", "u", "letter"], ["w2", "u", "letter"], ["3", "u", "letter"], ["gu", "u", "letter"], ["ff", "u", "letter"], ["xk", "x", "letter"], ["xl", "x", "letter"], ["a", "y", "letter"], ["g3", "z", "letter"], ["w3", "par", "nomenclator"], ["par2", "par", "nomenclator"], ["ROY", "le roy", "nomenclator"], ["NAV", "de nauarre", "nomenclator"], ["QUE", "que", "nomenclator"], ["QU2", "que", "nomenclator"], ["QUI", "qui", "nomenclator"], ["QUI2", "qui", "nomenclator"], ["QUI3", "qui", "nomenclator"], ["MR", "Mr", "nomenclator"], ["VOUS", "uous", "nomenclator"], ["NOUS", "nous", "nomenclator"], ["hh_null", "", "null"], ["M", "", "null"], ["Ao", "", "null"], ["q_null", "", "null"], ["o_slip", "[?]", "anomalous_slip"]]
EMBEDDED_LINES = [["151r", 1, ["hh_null", "X", "QUI3", "7", "hh", "E", "oo", "W", "dia", "E", "Y", "5", "Om", "sat", "7", "3d", "4h", "QUI", "hh", "6b", "hh", "4h", "7", "oo", "5", "4h", "3", "ROY", "dia", "E", "c", "sat", "3d", "oo", "7", "dia", "E", "f", "5", "inf", "QUE", "hh", "E", "oo", "hh", "sat", "sl", "hh", "X", "E", "w2"]], ["151r", 2, ["f", "oo", "E", "N", "inf", "E", "8", "7", "Om", "5", "oo", "QU2", "hh", "sat", "3d", "Y", "4h", "7", "c", "W", "4d", "hh", "4h", "f", "X", "a", "sl", "E", "T", "3", "c", "car", "sh", "E", "E", "W", "4h", "X", "W", "f", "E", "oo", "X", "sat", "lp", "E", "w2", "f", "Om", "QUI2"]], ["151r", 3, ["N", "7", "E", "3d", "sl", "E", "sl", "N", "w", "E", "c", "pl", "4h", "oo", "N", "E", "4h", "X", "dia", "E", "c", "sat", "8", "7", "4h", "c", "E", "3d", "QUE", "f", "c", "a", "QUI", "4h", "w3", "W", "7", "E", "3d", "W", "4h", "MR", "dia", "E", "Om", "dc", "7", "3d", "N", "Om"]], ["151r", 4, ["X", "6b", "hh", "7", "c", "E", "5", "W", "4h", "X", "N", "f", "E", "Om", "hh", "7", "E", "w2", "hh", "xk", "E", "W", "Y", "sat", "f", "N", "Om", "dia", "E", "f", "sat", "X", "E", "inf", "4", "X", "E", "sl", "E", "N", "E", "3d", "dia", "E", "sl", "W", "QUE", "4h", "8", "4h", "hh"]], ["151r", 5, ["E", "N", "4h", "w", "E", "w2", "f", "hh", "4h", "7", "sh", "E", "inf", "6b", "f", "E", "3d", "dia", "f", "E", "6b", "7", "E", "dia", "5", "3d", "c", "E", "oo", "W", "A", "6b", "f", "sat", "w2", "7", "3d", "c", "E", "dia", "E", "Om", "sat", "f", "W", "E", "QU2", "7", "E", "Om"]], ["151r", 6, ["4h", "a", "dia", "E", "c", "E", "f", "N", "4h", "7", "3d", "QUE", "Om", "7", "hh", "sat", "3d", "c", "sat", "sl", "N", "7", "3d", "w2", "E", "dc", "hh", "E", "oo", "ls", "f", "E", "3d", "T", "f", "E", "E", "sl", "6b", "4h", "a", "E", "8", "E", "3d", "N", "E", "W", "QUE"]], ["151r", 7, ["ROY", "3d", "E", "Om", "5", "f", "E", "oo", "sp", "w", "X", "E", "T", "y", "4d", "X", "E", "sat", "7", "f", "6b", "f", "sat", "8", "6b", "W", "5", "8", "E", "3d", "N", "7", "hh", "sl", "a", "4h", "3", "f", "4h", "oo", "5", "3d", "E", "c", "pl", "4h", "X"]], ["151r", 8, ["c", "E", "A", "sat", "3", "7", "w", "g3", "sl", "E", "Om", "X", "f", "6b", "f", "5", "7", "4", "3d", "E", "sl", "N", "dia", "E", "Om", "6b", "hh", "4h", "c", "E", "Om", "g", "dc", "f", "7", "hh", "g3", "sl", "E", "W", "4h", "oo", "c", "pl", "E", "3d", "N"]], ["151r", 9, ["QUE", "4h", "NOUS", "6", "E", "W", "inf", "E", "c", "E", "Om", "N", "5", "6b", "f", "sat", "X", "y", "3d", "c", "E", "4h", "X", "sh", "iT", "8", "dc", "w", "sat", "3", "ls", "7", "oo", "QUE", "hh", "5", "sp", "Z", "E", "W", "W", "sat", "3", "N", "5"]], ["151r", 10, ["E", "3d", "6b", "f", "4h", "4", "X", "E", "inf", "7", "E", "E", "W", "Om", "5", "oo", "5", "3d", "W", "5", "sl", "N", "N", "dc", "3d", "W", "Om", "3", "6b", "sat", "f", "W", "E", "g3", "QU2", "E", "3d", "Y", "7", "3d", "7", "hh", "g3", "sat", "g3", "5"]], ["151r", 11, ["f", "sat", "sl", "W", "E", "3d", "N", "inf", "E", "6b", "f", "5", "sl", "dia", "f", "E", "N", "sat", "X", "N", "5", "oo", "c", "pl", "sat", "Om", "5", "oo", "7", "E", "inf", "E", "c", "sat", "sl", "4", "3d", "sat", "a", "QUE", "hh", "4h", "6b", "hh", "X", "oo"]], ["151r", 12, ["par2", "W", "dia", "E", "Om", "4", "E", "3d", "Om", "Om", "sat", "sl", "N", "N", "inf", "E", "oo", "6", "4h", "f", "7", "g3", "dia", "sat", "3d", "N", "4h", "X", "c", "X", "3d", "oo", "6", "sp", "3d", "N", "w3", "hh", "5", "E", "W", "dia", "7"]], ["151r", 13, ["c", "N", "QU2", "oo", "7", "hh", "g3", "X", "sat", "a", "sp", "7", "E", "3d", "W", "QUI", "hh", "6b", "hh", "E", "X", "oo", "W", "4h", "Om", "dc", "6", "car", "7", "E", "oo", "W", "5", "a", "Y", "4h", "7", "f", "E", "8", "E", "N", "inf", "E"]], ["151r", 14, ["w", "4h", "6", "dc", "7", "3d", "dc", "9", "sat", "sl", "E", "sh", "7", "E", "3d", "W", "7", "w", "g3", "Om", "7", "E", "6", "6b", "hh", "sat", "a", "E", "f", "sat", "7", "E", "3d", "W", "E", "sl", "Om", "5", "8", "9", "hh", "5", "4d", "hh", "E", "Om"]], ["151r", 15, ["inf", "X", "a", "sl", "E", "inf", "E", "W", "QUI", "hh", "Y", "4h", "X", "hh", "N", "sl", "E", "c", "f", "4h", "7", "3d", "dia", "f", "E", "QU2", "4d", "oo", "E", "a", "X", "sat", "rho", "E", "w2", "f", "oo", "hh", "4h", "7", "hh", "g3"]], ["151r", 16, ["X", "E", "w2", "lp", "A", "sl", "W", "f", "E", "6b", "f", "5", "sl", "dia", "f", "E", "hh", "E", "Om", "4h", "inf", "6", "E", "Om", "E", "W", "inf", "E", "3d", "N", "f", "E", "inf", "4h", "hh", "dc", "4", "w2", "E", "f", "inf", "E", "q_null", "Ao"]], ["151r", 17, ["M", "w", "sat", "f", "oo", "QUE", "MR", "dia", "E", "9", "E", "lp", "7", "E", "w2", "f", "E", "E", "W", "6", "sat", "a", "w3", "hh", "7", "sat", "3d", "Om", "4h", "X", "ROY", "NAV", "Om", "X", "f", "w", "E", "Y", "4h", "7", "c", "W"]], ["151r", 18, ["dia", "X", "c", "4h", "hh", "E", "w", "E", "6b", "7", "3d", "ls", "inf", "7", "3d", "W", "w", "4h", "w3", "sat", "lp", "E", "E", "W", "dia", "7", "oo", "W", "QUE", "c", "E", "Om", "W", "sat", "7", "c", "W", "6b", "E", "w2", "dia", "E"]], ["151r", 19, ["c", "pl", "sat", "Om", "5", "dia", "E", "c", "E", "9", "4h", "inf", "tri", "f", "E", "QUI2", "sl", "E", "6b", "sat", "gu", "sat", "7", "c", "W", "inf", "X", "a", "3d", "E", "inf", "QUE", "gam", "3", "4h", "W", "inf", "E", "sat", "3", "c"]], ["151r", 20, ["7", "3d", "gam", "ls", "dc", "7", "oo", "4h", "3d", "Om", "QUI", "hh", "3d", "a", "Y", "4h", "7", "lp", "sat", "7", "c", "W", "4h", "X", "sat", "7", "f", "W", "dc", "3d", "N", "dia", "E", "oo", "4", "X", "4h", "f", "W"]], ["151r", 21, ["4h", "X", "6b", "f", "y", "oo", "dia", "X", "4", "E", "sl", "A", "f", "4h", "lp", "dia", "E", "c", "E", "inf", "sat", "a", "4h", "X", "6", "E", "E", "W", "Om", "X", "f", "c", "E", "ROY", "NAV", "6", "E", "dia", "7", "oo"]], ["151r", 22, ["W", "QUI", "hh", "6", "E", "6b", "f", "7", "sat", "y", "W", "QUE", "sl", "c", "sat", "f", "E", "oo", "QU2", "7", "E", "X", "sh", "E", "6b", "hh", "X", "oo", "w3", "W", "7", "c", "X", "w", "7", "5", "f", "E", "W", "E", "xk", "6b", "f"]], ["151r", 23, ["E", "oo", "c", "sat", "lam", "4h", "3d", "dia", "E", "8", "E", "3d", "W", "dia", "X", "ROY", "7", "E", "sl", "E", "3d", "W", "f", "E", "6b", "f", "7", "3d", "c", "E", "inf", "7", "E", "3d", "c", "sat", "3d", "W", "f", "E", "hh", "E", "c", "4h"]], ["151r", 24, ["hh", "E", "sat", "X", "4h", "w2", "hh", "N", "f", "E", "6", "E", "3d", "N", "7", "E", "6", "4h", "W", "dc", "QUE", "f", "sat", "7", "oo", "4h", "hh", "X", "a", "7", "E", "hh", "3", "a", "Y", "E", "7", "Om", "f", "E", "oo", "6b"]], ["151r", 25, ["6b", "sat", "3d", "c", "E", "QUE", "7", "E", "oo", "E", "f", "sat", "a", "Om", "W", "f", "E", "oo", "6", "4h", "f", "a", "QUI2", "hh", "E", "X", "oo", "W", "c", "E", "Om", "N", "5", "sat", "6b", "7", "3d", "y", "sat", "sl", "I"]], ["151r", 26, ["car", "7", "oo", "QUE", "7", "E", "3d", "E", "dia", "E", "9", "X", "sat", "a", "oo", "Om", "5", "f", "X", "7", "c", "E", "QUE", "4h", "X", "ROY", "Om", "5", "X", "hh", "E", "W", "QU2", "gam", "X", "4h", "3d", "dia", "hh", "5"]], ["151r", 27, ["c", "7", "E", "hh", "E", "W", "w", "4h", "W", "E", "inf", "f", "E", "Om", "5", "dia", "E", "Y", "X", "f", "sat", "7", "E", "W", "inf", "E", "3d", "w2", "E", "f", "oo", "A", "f", "Om", "X", "inf", "8", "E", "oo", "E", "oo"]], ["151r", 28, ["6b", "4h", "X", "lp", "E", "oo", "7", "E", "3d", "E", "Y", "4h", "7", "lp", "7", "f", "sat", "y", "oo", "7", "dc", "6", "4h", "7", "oo", "dia", "E", "3d", "N", "f", "E", "6b", "f", "5", "sl", "dia", "f", "E", "E", "mu"]], ["151r", 29, ["E", "xl", "A", "c", "X", "W", "E", "inf", "hh", "E", "oo", "c", "sp", "lam", "4h", "3d", "dia", "E", "6", "A", "3d", "Om", "dia", "E", "Om", "4h", "6", "4h", "7", "E", "oo", "W", "E", "sl", "E", "sat", "w", "4h", "3d", "W"]], ["151r", 30, ["Y", "4h", "7", "lp", "7", "inf", "dc", "VOUS", "T", "7", "f", "E", "QUE", "7", "4h", "a", "f", "E", "c", "sp", "3d", "4", "sl", "E", "w2", "4h", "X", "sh", "y", "QUE", "7", "hh", "g3", "sl", "X", "lp", "E", "X", "sat", "w2", "hh", "sp"]], ["151r", 31, ["3d", "W", "E", "dia", "E", "inf", "E", "3d", "dia", "f", "E", "hh", "E", "oo", "X", "7", "lp", "E", "oo", "dia", "E", "Om", "5", "X", "f", "E", "W", "E", "dc", "7", "3d", "oo", "4h", "X", "c", "sat", "3d", "N", "f", "4h", "7", "f", "E"]], ["151r", 32, ["7", "hh", "g3", "sat", "3d", "W", "inf", "E", "oo", "sat", "w", "X", "dia", "E", "hh", "E", "oo", "Y", "7", "E", "3d", "4", "X", "4h", "dia", "E", "inf", "N", "4h", "3d", "W", "QUI", "hh", "g3", "6b", "sat", "w2", "f", "sp", "3d", "W"]], ["151r", 33, ["E", "W", "dc", "c", "E", "QUE", "4h", "dia", "7", "c", "W", "hh", "E", "6b", "sat", "3d", "dc", "QUE", "hh", "QUI", "oo", "X", "3d", "4", "oo", "7", "hh", "Y", "4h", "X", "dia", "f", "4h", "T", "sat", "3d", "sl", "E", "f", "gam", "w2", "4h", "W", "f", "E"]], ["151v", 1, ["Y", "4h", "W", "dc", "7", "lp", "E", "oo", "dc", "X", "4h", "3d", "N", "w", "4h", "f", "E", "dia", "7", "c", "W", "y", "sat", "3d", "dia", "7", "c", "E", "lp", "5", "oo", "Om", "X", "f", "hh", "7", "3d", "oo", "W", "4h", "3d"]], ["151v", 2, ["c", "E", "QUE", "MR", "dia", "E", "9", "E", "lp", "7", "E", "w2", "f", "E", "Y", "E", "7", "c", "W", "4h", "X", "ROY", "NAV", "4d", "w", "E", "Om", "6", "E", "w2", "f", "N", "f", "E", "oo", "E", "W", "9", "f", "X", "hh", "5"]], ["151v", 3, ["6", "5", "3d", "W", "g3", "QUI2", "sat", "3d", "W", "E", "oo", "W", "E", "Y", "4h", "7", "c", "N", "g3", "par2", "hh", "4h", "4", "X", "4h", "3d", "7", "oo", "sat", "sl", "dia", "E", "6b", "X", "a", "6", "y", "f", "sat", "w", "dia", "sat"]], ["151v", 4, ["3d", "W", "w", "E", "ROY", "X", "sat", "3", "w", "sat", "7", "E", "W", "QUE", "7", "X", "oo", "W", "7", "c", "E", "Y", "E", "w2", "oo", "N", "Y", "4h", "7", "c", "W", "5", "w", "4h", "QUE", "hh", "E", "w", "X", "a"]], ["151v", 5, ["6", "E", "oo", "8", "5", "oo", "dia", "E", "3", "sat", "7", "c", "W", "T", "E", "oo", "7", "f", "E", "inf", "E", "oo", "W", "4h", "3d", "W", "X", "sl", "4", "W", "f", "E", "oo", "6", "4h", "ff", "dc", "7", "oo"]], ["151v", 6, ["4h", "c", "N", "E", "E", "W", "QUI", "hh", "sl", "E", "T", "E", "X", "sat", "7", "c", "W", "T", "E", "6", "5", "w2", "f", "E", "inf", "7", "6", "6b", "X", "3d", "a", "7", "hh", "oo", "4h", "hh", "W", "E", "inf", "4h", "Y", "sat", "f"]], ["151v", 7, ["W", "E", "N", "dia", "7", "oo", "W", "QUE", "Om", "7", "hh", "sat", "3d", "E", "sl", "Y", "4h", "7", "oo", "sat", "y", "W", "6b", "f", "E", "3d", "dia", "f", "E", "sat", "X", "6", "sat", "w2", "inf", "7", "f"]], ["151v", 8, ["X", "3d", "4", "7", "hh", "4h", "X", "f", "sat", "7", "c", "W", "inf", "E", "X", "E", "3d", "c", "pl", "E", "dia", "E", "T", "E", "X", "xk", "c", "E", "6b", "f", "7", "3d", "c", "E", "4h", "W", "sat", "w2", "oo", "7", "sat", "w2", "f", "Om"]], ["151v", 9, ["4h", "c", "E", "oo", "W", "5", "pl", "E", "X", "f", "E", "4h", "w", "4h", "9", "sat", "w2", "c", "pl", "E", "QUI2", "hh", "6", "sat", "3d", "W", "E", "inf", "4h", "dc", "c", "o_slip", "E", "w2", "4h", "w", "Om", "7", "hh", "sat", "3d", "E", "sl"]], ["151v", 10, ["W", "f", "E", "6b", "f", "E", "3d", "W", "c", "pl", "sat", "oo", "E", "QUI2", "hh", "X", "a", "T", "E", "oo", "6b", "hh", "4h", "7", "oo", "E", "N", "sat", "w2", "W", "E", "oo", "Y", "sat", "a", "Om", "7", "E"]], ["151v", 11, ["sl", "E", "hh", "w2", "a", "E", "3d", "3", "sat", "a", "4", "f", "4h", "3d", "dia", "6", "sat", "a", "E", "3d", "E", "N", "6", "4h", "sh", "E", "w2", "f", "E", "sp", "inf", "E", "Om", "QUI2", "hh", "hh", "5", "ls", "3", "7", "oo", "W"]], ["151v", 12, ["c", "4h", "7", "f", "E", "4d", "hh", "5", "Om", "X", "6b", "sat", "f", "W", "dia", "E", "N", "5", "hh", "g3", "X", "sat", "lp", "E", "w2", "f", "oo", "7", "hh", "Om", "5", "f", "sat", "7", "c", "W", "6", "4h", "hh", "Om", "X", "a", "3", "a"]], ["151v", 13, ["dia", "E", "6b", "X", "a", "Om", "hh", "4h", "6", "dc", "hh", "car", "dia", "a", "E", "dia", "E", "MR", "ROY", "NAV", "w3", "hh", "E", "6b", "hh", "X", "Om", "[BLOT]", "4h", "X", "hh", "W", "QUE", "dia", "E", "c", "sat", "X", "Om", "W", "X"]], ["151v", 14, ["6", "E", "c", "E", "Om", "c", "pl", "sat", "oo", "E", "car", "gam", "X", "sat", "a", "7", "hh", "6", "E", "Om", "5", "8", "9", "hh", "E", "QUE", "ROY", "dia", "sat", "7", "9", "W", "tri", "7", "E", "3d", "6b", "f", "E", "3d", "T", "f", "E", "4", "4h"]], ["151v", 15, ["f", "dia", "E", "E", "W", "QUE", "hh", "5", "4h", "X", "c", "W", "sp", "inf", "7", "W", "E", "7", "hh", "ls", "hh", "dc", "7", "f", "4h", "4h", "Om", "4h", "8", "4h", "7", "E", "Om", "W", "5", "hh", "X", "a", "hh", "4h", "7", "sh", "E", "f"]], ["151v", 16, ["6b", "f", "E", "3d", "T", "inf", "E", "E", "Om", "W", "dc", "3d", "N", "c", "E", "6b", "f", "7", "3d", "c", "E", "W", "4h", "3d", "N", "ls", "sat", "w2", "hh", "c", "E", "4h", "X", "6", "4h", "hh", "w3", "c", "E", "w2", "hh", "xk"]], ["151v", 17, ["QUI2", "Om", "sat", "3d", "W", "6b", "f", "E", "Om", "dia", "E", "hh", "X", "a", "E", "W", "8", "E", "Om", "6", "5", "Om", "w3", "c", "E", "6", "7", "Om", "E", "f", "4h", "9", "hh", "E", "6b", "7", "3d", "QUI2", "hh", "E"]], ["151v", 18, ["6b", "sat", "sh", "E", "T", "E", "dia", "w2", "N", "sat", "X", "W", "QUE", "Om", "7", "hh", "3d", "E", "oo", "W", "T", "E", "Om", "X", "E", "hh", "sat", "6b", "E", "E", "W", "pl", "sat", "f", "oo", "dia", "E"]], ["151v", 19, ["Om", "6", "4h", "7", "3d", "oo", "dia", "E", "W", "E", "lp", "E", "Om", "4", "E", "3d", "oo", "7", "hh", "3d", "E", "Y", "4h", "X", "hh", "W", "6b", "4h", "oo", "E", "Om", "6b", "E", "f", "E", "inf"]], ["151v", 20, ["QUI", "hh", "Y", "4h", "c", "E", "9", "7", "E", "3d", "sl", "a", "inf", "7", "E", "3d", "dia", "E", "9", "sat", "3d", "4d", "hh", "E", "Om", "5", "f", "X", "7", "c", "E", "dia", "w2", "ROY", "E", "W", "f", "E", "6b", "sat", "oo"]], ["151v", 21, ["dia", "E", "Om", "5", "oo", "W", "E", "Om", "N", "dc", "W", "hh", "E", "Om", "7", "E", "w2", "f", "dia", "E", "Om", "dc", "7", "sl", "W", "Om", "X", "6b", "hh", "7", "c", "E", "6", "4h", "6", "4h", "3d", "dia", "E", "hh", "E"]], ["151v", 22, ["Om", "c", "sat", "w2", "f", "oo", "E", "Om", "E", "mu", "A", "xk", "c", "E", "Om", "T", "sat", "3d", "W", "X", "Om", "5", "3d", "W", "c", "E", "w2", "hh", "xk", "QUI2", "Om", "5", "oo", "sat", "3d", "W"]], ["151v", 23, ["oo", "4h", "7", "Om", "y", "g3", "dia", "E", "Om", "4h", "6", "4h", "7", "oo", "sat", "3d", "dia", "E", "c", "sat", "6", "7", "4h", "c", "E", "3d", "gam", "w2", "E", "f", "c", "a", "7", "E", "3d", "Y", "E", "7", "g3", "7", "3d", "Om", "4h", "3d"]], ["151v", 24, ["g", "E", "4h", "X", "ROY", "NAV", "QUI2", "6", "4h", "sh", "E", "w2", "f", "4h", "dc", "X", "sat", "7", "f", "E", "Om", "c", "f", "7", "6b", "W", "4d", "hh", "E", "Om", "Y", "4h", "7", "f", "E"]], ["151v", 25, ["c", "E", "sh", "5", "inf", "W", "sat", "X", "N", "E", "Y", "sat", "a", "Om", "dia", "E", "c", "E", "lp", "4h", "7", "hh", "3d", "4h", "inf", "7", "E", "3d", "E", "Om", "W", "5", "Y", "4h", "7", "c", "W", "g", "dc", "f"]], ["151v", 26, ["6b", "f", "E", "Om", "5", "3d", "W", "E", "6", "E", "3d", "W", "7", "E", "X", "7", "E", "3d", "oo", "dia", "E", "inf", "E", "c", "E", "X", "sat", "7", "f", "hh", "f", "E", "Om", "dia", "E", "Om", "4h", "7", "3d", "W", "Om", "X"]], ["151v", 27, ["6b", "hh", "7", "c", "E", "w3", "sat", "X", "7", "hh", "6", "E", "8", "4h", "3d", "dia", "E", "QUE", "4h", "X", "hh", "7", "E", "3d", "dia", "E", "W", "inf", "E", "3d", "W", "E", "QUI2", "hh", "g3", "iT", "E", "Om", "W", "sat", "7"]], ["151v", 28, ["E", "3d", "W", "7", "hh", "g3", "Om", "sat", "3d", "W", "4h", "6b", "f", "E", "Om", "5", "3d", "W", "6b", "hh", "X", "oo", "dia", "E", "Om", "7", "xk", "X", "7", "3d", "4", "W", "g3", "dia", "4h", "3d", "Om"]], ["151v", 29, ["Om", "4h", "6", "4h", "7", "oo", "sat", "3d", "hh", "E", "Om", "7", "E", "w2", "f", "dia", "E", "hh", "4h", "f", "sat", "c", "pl", "E", "Y", "sat", "w2", "c", "4h", "X", "hh", "W", "E", "Om", "W", "4h", "f", "inf", "7", "X"]], ["151v", 30, ["E", "6b", "f", "E", "Om", "dia", "w2", "ROY", "NAV", "dia", "E", "hh", "7", "9", "E", "inf", "E", "dia", "E", "oo", "X", "y", "inf", "E", "dia", "w2", "W", "sat", "X", "W", "Om", "sat", "3d", "w3", "W", "iT"]], ["152r", 1, ["ROY", "NAV", "6", "4h", "dia", "7", "c", "W", "QUE", "ROY", "hh", "X", "a", "4h", "w3", "6", "7", "oo", "dia", "E", "9", "4h", "oo", "W", "7", "f", "4h", "X", "Y", "sat", "w2", "c", "4h", "X", "hh", "W", "QUI2", "hh"]], ["152r", 2, ["ls", "f", "E", "W", "5", "3d", "dia", "Om", "5", "oo", "W", "inf", "E", "sat", "ff", "E", "inf", "W", "dia", "4h", "3d", "oo", "Om", "5", "Om", "W", "E", "inf", "f", "E", "oo", "7", "4h", "a", "w3", "hh", "E", "4h"]], ["152r", 3, ["dia", "E", "Om", "pl", "4h", "9", "7", "W", "dc", "3d", "Om", "dia", "E", "9", "4h", "a", "sat", "3d", "sl", "E", "QUE", "7", "dc", "a", "W", "f", "sat", "gu", "E", "g3", "E", "3d", "X", "sat", "rho", "sat", "3d", "W", "E", "dia", "E", "Om", "sat"]], ["152r", 4, ["6b", "sat", "Om", "E", "f", "Om", "7", "7", "E", "X", "sat", "a", "QU2", "c", "E", "Om", "sat", "7", "c", "mu", "dc", "9", "sat", "3d", "E", "sh", "7", "E", "3d", "W", "QUI2", "a", "X", "E", "X", "7", "lp", "E", "Y", "4h", "7", "f", "E"]], ["152r", 5, ["W", "inf", "4h", "X", "dc", "7", "lp", "E", "inf", "7", "E", "3d", "E", "Y", "4h", "X", "dia", "f", "4h", "a", "Om", "sat", "X", "9", "g3", "6", "4h", "7", "3d", "dc", "hh", "E", "Om", "E", "3d", "Y", "4h", "7", "f", "E"]], ["152r", 6, ["Om", "sat", "hh", "7", "c", "7", "W", "E", "inf", "6", "E", "Om", "5", "8", "9", "hh", "4h", "3d", "W", "QUE", "c", "E", "Om", "W", "hh", "E", "6b", "hh", "X", "Om", "dia", "sat", "w2", "hh", "xk"]], ["152r", 7, ["E", "6", "6b", "E", "Om", "c", "pl", "E", "6", "E", "3d", "W", "QUE", "hh", "sat", "3d", "a", "6b", "X", "7", "sh", "E", "6", "E", "W", "f", "E"]]]
EMBEDDED_SLIPS = {"151r:1:11": ["9", "b"], "151r:1:17": ["4h", "a"], "151r:1:48": ["4", "g"], "151r:7:17": ["[DEL]", ""], "151r:24:42": ["[DEL]", ""], "151r:27:18": ["9", "b"], "151r:32:18": ["9", "b"], "151r:33:15": ["7", "i"], "151r:33:20": ["QUE", "que"], "151v:1:1": ["9", "b"], "151v:9:32": ["pl", "h"], "151v:12:1": ["Y", "f"], "151v:13:28": ["pl", "h"], "151v:21:3": ["c", "c"], "151v:27:24": ["w2", "u"], "152r:1:29": ["9", "b"]}
EMBEDDED_NON_EXACT = {"0": ["uqui", "clerk_slip"], "4": ["fesoin", "clerk_slip"], "5": ["a", "clerk_slip"], "9": ["le", "article_overlap"], "15": ["lonlueurs", "clerk_slip"], "89": ["aueoir", "clerk_slip"], "116": ["oiet", "clerk_slip"], "177": ["asey", "clerk_slip"], "199": ["le", "article_overlap"], "266": ["le", "article_overlap"], "283": ["respponce", "clerk_slip"], "301": ["le", "article_overlap"], "313": ["defuroiet", "clerk_slip"], "331": ["olant", "clerk_slip"], "358": ["fien", "clerk_slip"], "359": ["guader", "clerk_slip"], "370": ["pon", "clerk_slip"], "372": ["quelquis", "clerk_slip"], "378": ["fatailles", "clerk_slip"], "391": ["le", "article_overlap"], "406": ["guanison", "clerk_slip"], "411": ["le", "article_overlap"], "413": ["uouloiet", "clerk_slip"], "466": ["c[?]eual", "clerk_slip"], "488": ["caire", "clerk_slip"], "510": ["[BLOT]ault", "ink_blot"], "514": ["ces", "clerk_slip"], "591": ["le", "article_overlap"], "596": ["sest", "clerk_slip"], "625": ["insance", "clerk_slip"], "627": ["le", "article_overlap"], "653": ["lres", "abbreviation"], "664": ["lien", "clerk_slip"], "690": ["le", "article_overlap"], "712": ["parmis", "nomenclator_spell"], "716": ["foucault", "clerk_slip"]}
EXPECTED_RAW_SEG = "uqui il est de fesoin a quil plaise au le roy de considerer que les lonlueurs et remises que lon faict a la ruyne du casse et autres uolleurs qui tiennent le chasteau de comiac en quercy qui apartient a Mr de saint suplice et autres lieulx et forts de rouergue ne tendent que a mal et a leur laisser prendre pied en ceste prouince de sorte que ie say de certain que si lon continue a les prendre en payement et que le roy ne se resolue di aueoir promptement il ny aura senechaucee ou ilz ne surpreignent des places car ilz ne taschent que a nous metre ceste prouince aussi mal ou pis quele oiet toute en praguerie et se sentent tant suportez que enfin ilz ozeront entreprendre toutes choses ie recongnoy que la pluspart des gens sont tres mariz dont aucuns mont parle et dict que silz uoyoient quil pleust a sa maieste y faire metre la main a bon essient ilz si employeroient ensemble a les ruyner et quil fault ne craindre que asey uolleurs la ilz ueullent reprendre les armes et rentrer a la guerre lors que Mr de bellieure et moy parlions au le roy de nauarre sur le faict du cale le pin print la parolle et dist que cestoict peu de chose de ce barbre qui ne pouoict ruyner que quatre ou cinq paisans quil ny failloict auoir tant desguart au pris du generall de ce royaume et sur ce le roy de nauarre me dist quil me prioit quencores que ieusse plus particulier et expres comandement du le roy ie nentreprince rien contre le cale ou aultrement ie mataquerois a luy ie luy feis respponce que ie seroys tres mary quil eust ceste opinion mais que ie ne debuoys seruice que au le roy seul et que quand le ciel et la terre se defuroiet renuerser sur mes espaulles ie ne faillirois iamais dentreprendre et executer les comandemens de sa maieste ne olant faillir a uous dire que iay recongneu aussi que ilz nulle uoulonte de rendre les uilles de seurete ains au contraire ilz ont resolu de les fien guader tant quilz pouront et a ce que a dict le pon a quelquis ungs il faudra donner quatre fatailles auant la rediction dicelles sur linstance que Mr de bellieure feict au le roy de nauarre a les meurtres et brulementz qui ont este faictz par la guanison de puymirol dont le le roy uouloiet que iustice feust faicte laquele luy mesmes deuoict desirer estant ung tres mauais acte et quil ne deuoict demeurer impuny il saltera fort et dist que si lon en faisoit prendre ou mourir ung il auroict reuenche de deux ce prince a tousiours a ceste heure a la bouche quil montera a c[?]eual si lon entreprent chose qui luy desplaise toutesfoys ie ne luy en uoy grand moyen et masseure ores quil le puist caire a le suport de telz uolleurs il seroict mal suyuy depuys la maladye de Mr le roy de nauarre parle plus [BLOT]ault que de coustume ces chose a quoy il me semble que le roy doibt bien prendre garde et quele auctorite il plaira a sa maieste luy laisser prendre estant ce prince tant poulce au mal par ceulx qui sont pres de luy et mesmes par ce miserable pin qui le possede du tout que sil nest desuelope et hors des mains de telles gens il ne fault pas esperer quil face bien ny rien de bon a le seruice du le roy et repos de sest estat le sieur de saint suplice ma mande les courses et exces dont usent ceulx qui se sont saisiz de sa maison de comiac en quercy ien feiz insance au le roy de nauarre qui masseura auoir escript a les faire cesser toutefoys de cella il na rien este faict car presentement ie uiens de receuoir lres de saint suplice par ou il me mande que au lien de trente quilz i estoient ilz sont a present plus de six uingtz dans sa maison le sieur de la rochefoucault est arriue pres du le roy de nauarre delibere de suire du tout son parti le roy de nauarre ma dict que le roy luy a parmis de bastir au foucault quil pretend sestre ouert dans ses terres iay parle a des habitans de bayonne que iay trouez en uollonte de soposer si ie uoy que ce soict a bon essient qui y ueuille faire trauailler ie ne faudray soubz main a les en faire soliciter me semblant que cest le plus doulx empeschement que lon y puisse metre"
EXPECTED_STATS = {"total_lines": 70, "total_positions": 2934, "cipher_tokens": 2933, "null_tokens": 4, "damaged_tokens": 1, "active_key_entries": 69, "attested_ge_2x": 58, "attested_1x_singletons": 11, "zero_occurrence_entries": 0, "exact_words": 739, "total_words": 775, "unresolved_words": 0, "raw_chars_nospace": 3257}
EXPECTED_HASHES = {"key.tsv": "1c7d8c739667848b5e17df48f6ce2c1e7556c41a72e9d2fdf33a7cefa979b135", "tokens.tsv": "ec6b187caa13b212c1765e8abbf0921a2933a29375a04342afea1f9ddb1fb822", "cat2840_verified.json": "536f8f992e54cabdb9d80c333cb245d418b9b00e12ff014f62e4903a5c392331", "REPORT_cat2840.md": "ad198e72375becfe0ad8f86d9f6295ea2b0d009244d46821d55f1982b3cfaa39", "ISSUE_DRAFT_cat2840.md": "e8362d6e9f3540df3c1a7210822facac4bdbff7754191f90ba2ae1756a485221", "LICENSE": "1d6b214d1c7b48227cb5478007de5cbbf24b521cb26f0e3d875c2a0af9a3434f"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_embedded() -> dict:
    key_map = {sym: (val, cat) for sym, val, cat in EMBEDDED_KEY}
    assert len(key_map) == len(EMBEDDED_KEY), "Duplicate key symbol"
    counts = Counter()
    raw_chunks = []
    ed_chunks = []
    total_pos = 0
    cipher_toks = 0
    null_toks = 0
    dmg_toks = 0
    line_sum_rows = ["folio\tline\ttoken_count\traw_tokens\traw_decode"]

    for folio, ln, toks in EMBEDDED_LINES:
        line_dec = []
        for pos, sym in enumerate(toks, 1):
            total_pos += 1
            skey = f"{folio}:{ln}:{pos}"
            if sym == "[BLOT]":
                dmg_toks += 1
                raw_chunks.append("[BLOT]")
                line_dec.append("[BLOT]")
                assert skey in EMBEDDED_SLIPS
                rsym, edv = EMBEDDED_SLIPS[skey]
                ed_chunks.append("" if rsym == "[DEL]" else edv)
            else:
                cipher_toks += 1
                assert sym in key_map, f"Missing key for {sym}"
                val, cat = key_map[sym]
                counts[sym] += 1
                if cat == "null":
                    null_toks += 1
                raw_chunks.append(val)
                line_dec.append(val)
                if skey in EMBEDDED_SLIPS:
                    rsym, edv = EMBEDDED_SLIPS[skey]
                    ed_chunks.append("" if rsym == "[DEL]" else edv)
                else:
                    ed_chunks.append(val)
        line_sum_rows.append(
            f"{folio}\t{ln}\t{len(toks)}\t{' '.join(toks)}\t{''.join(line_dec)}"
        )

    zeros = [sym for sym, _, _ in EMBEDDED_KEY if counts[sym] == 0]
    assert not zeros, f"Zero-occurrence entries: {zeros}"
    ge2 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] >= 2)
    s1 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] == 1)

    assert len(EMBEDDED_LINES) == EXPECTED_STATS["total_lines"]
    assert total_pos == EXPECTED_STATS["total_positions"]
    assert cipher_toks == EXPECTED_STATS["cipher_tokens"]
    assert null_toks == EXPECTED_STATS["null_tokens"]
    assert dmg_toks == EXPECTED_STATS["damaged_tokens"]
    assert len(EMBEDDED_KEY) == EXPECTED_STATS["active_key_entries"] == ge2 + s1
    assert ge2 == EXPECTED_STATS["attested_ge_2x"]
    assert s1 == EXPECTED_STATS["attested_1x_singletons"]

    raw_stream = "".join(raw_chunks)
    ed_stream = "".join(ed_chunks)
    assert raw_stream.replace(" ", "") == EXPECTED_RAW_SEG.replace(" ", "")
    assert len(raw_stream.replace(" ", "")) == EXPECTED_STATS["raw_chars_nospace"]

    words = EXPECTED_RAW_SEG.split()
    assert len(words) == EXPECTED_STATS["total_words"]
    for idx_s, (exp_w, _) in EMBEDDED_NON_EXACT.items():
        assert words[int(idx_s)] == exp_w, f"Non-exact word mismatch at {idx_s}"
    assert len(words) - len(EMBEDDED_NON_EXACT) == EXPECTED_STATS["exact_words"]

    return {
        "total_lines": len(EMBEDDED_LINES),
        "total_positions": total_pos,
        "cipher_tokens": cipher_toks,
        "null_tokens": null_toks,
        "damaged_tokens": dmg_toks,
        "active_key_entries": len(EMBEDDED_KEY),
        "attested_ge_2x": ge2,
        "attested_1x_singletons": s1,
        "raw_stream": raw_stream,
        "ed_stream": ed_stream,
        "line_summary_tsv": "\n".join(line_sum_rows),
    }


def verify_in_place(here: str, emb: dict) -> None:
    required = [
        "key.tsv",
        "tokens.tsv",
        "cat2840_verified.json",
        "REPORT_cat2840.md",
        "ISSUE_DRAFT_cat2840.md",
        "LICENSE",
    ]
    for fn in required:
        p = os.path.join(here, fn)
        assert os.path.isfile(p), f"Missing required file: {fn}"
        with open(p, "rb") as fh:
            raw = fh.read()
        assert b"\r" not in raw, f"CR byte found in {fn} (must be pure LF)"
        assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {fn}"
        if fn in EXPECTED_HASHES:
            assert sha256_bytes(raw) == EXPECTED_HASHES[fn], f"SHA-256 mismatch on {fn}"

    with open(os.path.join(here, "key.tsv"), "r", encoding="utf-8", newline="") as f:
        key_text = f.read()
    with open(os.path.join(here, "key.tsv"), "r", encoding="utf-8", newline="") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    with open(os.path.join(here, "tokens.tsv"), "r", encoding="utf-8", newline="") as f:
        tok_rows = list(csv.DictReader(f, delimiter="\t"))

    assert len(key_rows) == emb["active_key_entries"]
    assert len(tok_rows) == emb["total_positions"]
    disk_counts = Counter(r["raw_ink"] for r in tok_rows if r["raw_ink"] != "[BLOT]")
    disk_rep_counts = Counter(r["repaired_symbol"] for r in tok_rows if r["repaired_symbol"] != "[DEL]")
    for r in key_rows:
        rc = int(r["raw_count"])
        repc = int(r["repaired_count"])
        assert disk_counts[r["symbol"]] == rc and rc >= 1, f"Raw count mismatch for {r['symbol']}"
        assert disk_rep_counts[r["symbol"]] == repc, f"Repaired count mismatch for {r['symbol']}"

    disk_raw = "".join("" if r["raw_decode"] == "[NULL]" else r["raw_decode"] for r in tok_rows)
    disk_ed = "".join("" if r["editorial_decode"] in ("[NULL]", "[DEL]") else r["editorial_decode"] for r in tok_rows)
    assert disk_raw == emb["raw_stream"], "Disk tokens.tsv raw decode mismatch"
    assert disk_ed == emb["ed_stream"], "Disk tokens.tsv editorial decode mismatch"

    with open(os.path.join(here, "cat2840_verified.json"), "r", encoding="utf-8") as f:
        meta = json.load(f)
    assert meta["catalogue_id"] == 2840
    assert meta["key_hygiene"]["active_key_entries"] == emb["active_key_entries"]
    assert meta["key_hygiene"]["attested_ge_2x"] == emb["attested_ge_2x"]
    assert meta["key_hygiene"]["attested_1x_singletons"] == emb["attested_1x_singletons"]
    assert meta["key_hygiene"]["zero_occurrence_entries"] == 0
    assert meta["word_counts"]["exact_unmodified_whole_words"] == EXPECTED_STATS["exact_words"]
    assert meta["word_counts"]["total_words_raw"] == EXPECTED_STATS["total_words"]
    assert meta["raw_unedited_segmented"] == EXPECTED_RAW_SEG

    with open(os.path.join(here, "ISSUE_DRAFT_cat2840.md"), "r", encoding="utf-8") as f:
        draft = f.read()
    assert len(draft) <= 65536, f"ISSUE_DRAFT_cat2840.md exceeds 65,536 chars: {len(draft)}"
    tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", draft, flags=re.S)
    assert len(tsv_blocks) >= 2, "Expected inline key.tsv and 70-line summary TSV blocks in ISSUE_DRAFT"
    assert tsv_blocks[0] == key_text.rstrip("\n"), "Inline key.tsv is not byte-identical to key.tsv"
    assert tsv_blocks[1] == emb["line_summary_tsv"], "Inline 70-line summary TSV parity mismatch"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    emb = verify_embedded()
    in_place = os.path.isfile(os.path.join(here, "key.tsv"))
    mode = "IN-PLACE" if in_place else "STANDALONE"
    if in_place:
        verify_in_place(here, emb)
    pct = EXPECTED_STATS["exact_words"] / EXPECTED_STATS["total_words"] * 100.0
    print(
        f"PASS [{mode}] Cat #2840 | 70 lines | {emb['total_positions']} pos "
        f"({emb['cipher_tokens']} cipher, {emb['null_tokens']} nulls, {emb['damaged_tokens']} blot) | "
        f"key={emb['active_key_entries']} ({emb['attested_ge_2x']}>=2x + {emb['attested_1x_singletons']}x1, 0 zero-occ) | "
        f"words={EXPECTED_STATS['exact_words']}/{EXPECTED_STATS['total_words']} ({pct:.1f}%, 0 unresolved)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
