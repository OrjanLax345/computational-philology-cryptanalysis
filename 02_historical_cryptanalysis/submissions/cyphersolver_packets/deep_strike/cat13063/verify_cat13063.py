#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #13063.

Target: CHL Salt Lake City, MS 1325 (b0015/f0009, b0016/f0003, b0016/f0012)
Cluster: May 1888 Oregon $5,500 Political Cash Telegrams (12, 28, and 29 May 1888)
System: Codebook A (fixed-offset Noah Webster dictionary shift, ct < pt, same
        initial letter) + numeric aliases + proper-noun covers + routing tag 'Sayer'.
        Codebook B ("Old Code") is strictly separated and excluded from active key.tsv.

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (asserting sibling key.tsv, tokens.tsv, cat13063_verified.json,
pure LF endings, and byte-identical inline <details> TSV blocks in
ISSUE_DRAFT_cat13063.md) and standalone in an empty temporary directory.
"""

from __future__ import annotations

import csv
import io
import json
import pathlib
import re
import sys

CATALOGUE_ID: int = 13063

KEY_DEFS: tuple[tuple[str, str, str, str, str], ...] = (('sayer', 'routing_alias', 'Joseph F. Smith [routing tag]', 'b0015/f0009 (_23,_36,_44,_69,_71,_79) + b0016/f0012 (_43,_57)', 'n/a'), ('odessa', 'proper_cover', 'Oregon', 'b0016/f0003 (_25,_30) + b0016/f0012 (_59) + b0015/f0009 (_23,_85)', 'ct<pt (proper)'), ('williams', 'proper_cover', 'Charles W. Penrose', "b0016/f0003 (_25,_30) + CHL b0015/f0019 ('alias C. Williams')", 'n/a'), ('eleven', 'numeric_alias', '11 (E. Curtis)', 'b0015/f0009 (_71,_85) + b0016/f0003 (_25,_30) + b0016/f0012 (_41,_57)', 'n/a'), ('fifteen', 'numeric_alias', '15 (George Q. Cannon)', 'CHL b0016/f0011 + b0015/f0009 (_71,_85) + b0016/f0012 (_41,_59)', 'n/a'), ('forty eight', 'numeric_alias', '48 (New York)', "b0015/f0009 (_71) + b0016/f0012 (_41: 'Kountz Bros. New York')", 'n/a'), ('fifty-four', 'numeric_alias', '54 [unidentified]', 'b0016/f0003 (_25,_30)', 'n/a'), ('sixty nine', 'numeric_alias', '69 (Wilford Woodruff)', 'CHL b0016/f0011 + b0015/f0009 (_71,_85) + b0016/f0012 (_41,_59)', 'n/a'), ('seventy five', 'numeric_alias', '75 (John W. Young)', 'b0016/f0003 (_25,_30) + b0016/f0012 (_57) + b0015/f0009 (_85)', 'n/a'), ('eighty seven', 'numeric_alias', '87 (John T. Caine)', "b0015/f0009 (_71) + b0016/f0012 (_41: 'to John T. Caine')", 'n/a'), ('abnormal', 'codebook_a', 'about', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('aggrieve', 'codebook_a', 'ago', "b0015/f0009 (_71: 'aggrive') + b0016/f0012 (_41)", 'ct<pt'), ('alike', 'codebook_a', 'all', 'b0016/f0003 (_25,_30) + b0016/f0012 (_57) + b0015/f0009 (_85)', 'ct<pt'), ('aloe', 'codebook_a', 'also', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('anatomy', 'codebook_a', 'and', 'b0015/f0009 (_71,_85) + b0016/f0003 (_25,_30) + b0016/f0012 (_41,_45,_57,_59)', 'ct<pt'), ('artichoke', 'codebook_a', 'as', 'b0016/f0012 (_43,_57) + b0015/f0009 (_85) + b0016/f0011 (_67)', 'ct<pt'), ('butter', 'codebook_a', 'by', "b0015/f0009 (_71,_85) + b0016/f0003 (_25,_30) + b0016/f0012 (_41,_43,_59: 'butler')", 'ct<pt'), ('cesural', 'codebook_a', 'chairman', 'b0016/f0012 (_57) + b0015/f0009 (_85)', 'ct<pt'), ('commentary', 'codebook_a', 'committee', 'b0016/f0012 (_57) + b0015/f0009 (_85) + b0016/f0011 (_63)', 'ct<pt'), ('contradiction', 'codebook_a', 'contributed', "b0016/f0012 (_59) + b0015/f0009 (_85) + b0016/f0011 (_63: clerk 'contractictions')", 'ct<pt'), ('dastards', 'codebook_a', 'days', 'b0015/f0009 (_71) + b0016/f0012 (_41); lemma dastard+s', 'ct<pt'), ('demagogue', 'codebook_a', 'democrat', "b0016/f0012 (_59: sg. for 'Democrats') + b0015/f0009 (_85)", 'ct<pt'), ('demagogues', 'codebook_a', 'democrats', "b0015/f0009 (_71: 'Demagogus') + b0016/f0012 (_41); lemma demagogue+s", 'ct<pt'), ('diarrhea', 'codebook_a', 'did', "b0016/f0012 (_57: 'diarohea') + b0015/f0009 (_85)", 'ct<pt'), ('divider', 'codebook_a', 'do', 'b0016/f0003 (_3,_5,_25,_30) + b0016/f0011 (_63) + b0016/f0012 (_45)', 'ct<pt'), ('dogmas', 'codebook_a', 'dollars', 'b0015/f0009 (_71,_85) + b0016/f0003 (_25,_30) + b0016/f0012 (_41,_57) + b0016/f0011 (_63,_67)', 'ct<pt'), ('expectant', 'codebook_a', 'expenses', 'b0015/f0009 (_71,_85) + b0016/f0012 (_41,_59)', 'ct<pt'), ('expenditure', 'codebook_a', 'explain', 'b0016/f0003 (_27,_30)', 'ct<pt'), ('fishing', 'codebook_a', 'five', 'b0015/f0009 (_71,_85) + b0016/f0003 (_25,_30) + b0016/f0012 (_41,_57,_59) + b0016/f0011 (_63)', 'ct<pt'), ('foolishness', 'codebook_a', 'for', 'b0015/f0009 (_71,_85) + b0016/f0012 (_41,_43,_57,_59)', 'ct<pt'), ('frippery', 'codebook_a', 'from', 'b0016/f0012 (_59) + b0015/f0009 (_85) + b0016/f0011 (_63)', 'ct<pt'), ('fuller', 'codebook_a', 'fund', 'b0016/f0012 (_59) + b0015/f0009 (_85)', 'ct<pt'), ('gasp', 'codebook_a', 'gave', 'b0015/f0009 (_71,_85) + b0016/f0012 (_41,_57)', 'ct<pt'), ('hallow', 'codebook_a', 'hand', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('haw', 'codebook_a', 'he', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('height', 'codebook_a', 'help', "b0015/f0009 (_71: 'Hight'->raw 'hinder') + b0016/f0012 (_41: '~~hinder~~ ^help')", 'ct<pt'), ('humid', 'codebook_a', 'hundred', 'b0015/f0009 (_71,_85) + b0016/f0012 (_41,_59) + b0016/f0011 (_63,_67)', 'ct<pt'), ('idiomatic', 'codebook_a', 'if', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('imitate', 'codebook_a', 'immediately', 'b0016/f0003 (_27,_30)', 'ct<pt'), ('imprudence', 'codebook_a', 'in', 'b0015/f0009 (_71,_85) + b0016/f0012 (_41,_59) + b0016/f0011 (_63)', 'ct<pt'), ('intoxication', 'codebook_a', 'introduce', 'b0016/f0012 (_57) + b0015/f0009 (_85)', 'ct<pt'), ('irreverence', 'codebook_a', 'is', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('leakage', 'codebook_a', 'leave', 'b0016/f0003 (_27,_30)', 'ct<pt'), ('maturate', 'codebook_a', 'may', 'b0016/f0003 (_27,_30)', 'ct<pt'), ('maw', 'codebook_a', 'me', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('merino', 'codebook_a', 'message', 'b0016/f0003 (_27,_30)', 'ct<pt'), ('momently', 'codebook_a', 'money', 'b0016/f0012 (_59) + b0015/f0009 (_85)', 'ct<pt'), ('nor', 'codebook_a', 'not', 'b0016/f0003 (_3,_5,_25,_30) + b0016/f0011 (_63,_67)', 'ct<pt'), ('octogenarian', 'codebook_a', 'of', 'b0016/f0003 (_3,_5,_27,_30) + b0016/f0012 (_43)', 'ct<pt'), ('perplex', 'codebook_a', 'personal', 'b0015/f0009 (_71,_85) + b0016/f0012 (_41,_59)', 'ct<pt'), ('plausible', 'codebook_a', 'please', 'b0016/f0003 (_27,_30)', 'ct<pt'), ('saltpetre', 'codebook_a', 'same', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('satin', 'codebook_a', 'saturday', 'b0016/f0003 (_27,_30)', 'ct<pt'), ('semicircling', 'codebook_a', 'sending', "b0016/f0003 (_25: 'semicircleing',_30); lemma semicircle+ing", 'ct<pt'), ('senna', 'codebook_a', 'sent', 'b0015/f0009 (_71) + b0016/f0012 (_41)', 'ct<pt'), ('technology', 'codebook_a', 'telegraph', 'b0015/f0009 (_71) + b0016/f0012 (_41)', 'ct<pt'), ('temperature', 'codebook_a', 'ten', 'b0015/f0009 (_71 x2) + b0016/f0012 (_41)', 'ct<pt'), ('terminology', 'codebook_a', 'territorial', 'b0016/f0012 (_57) + b0015/f0009 (_85)', 'ct<pt'), ('thigh', 'codebook_a', 'this', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('thole', 'codebook_a', 'thousand', 'b0015/f0009 (_71,_85) + b0016/f0003 (_25,_30) + b0016/f0012 (_41,_57)', 'ct<pt'), ('tiresomeness', 'codebook_a', 'to', 'b0015/f0009 (_71 x2,_85) + b0016/f0003 (_25,_30) + b0016/f0012 (_3,_41,_43,_45,_57) + b0016/f0011 (_63,_65,_67)', 'ct<pt'), ('title', 'codebook_a', 'today', 'b0015/f0009 (_71) + b0016/f0012 (_41)', 'ct<pt'), ('tobacco', 'codebook_a', 'told', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('underhanded', 'codebook_a', 'understand', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('warm', 'codebook_a', 'was', "b0016/f0012 (_57: 'worm[->warm]',_59) + b0015/f0009 (_85)", 'ct<pt'), ('wave', 'codebook_a', 'we', "b0015/f0009 (_71: 'Waive') + b0016/f0003 (_27,_30) + b0016/f0012 (_41); variant 'waveless' in _63/_65", 'ct<pt'), ('wretch', 'codebook_a', 'written', 'b0016/f0003 (_25,_30)', 'ct<pt'), ('yes', 'codebook_a', 'you', 'b0016/f0003 (_3,_5) + b0015/f0009 (_71) + b0016/f0012 (_41) + b0016/f0011 (_65,_67)', 'ct<pt'), ('yielding', 'codebook_a', 'your', 'b0016/f0003 (_3,_5,_25,_30)', 'ct<pt'))

TOKENS: tuple[tuple[str, int, int, int, str, str, str, str, str, str, str], ...] = (('msg1_may12', 1, 1, 1, 'routing_alias', 'Sayer', 'sayer', '[Sayer=JFS]', '[To Joseph F. Smith]', 'exact', "Routing alias for JFS on Jack->Caine cables (not 'Cayer'; matches _23,_36,_44,_69,_79)"), ('msg1_may12', 1, 1, 1, 'codebook_a', 'temperature', 'temperature', 'ten', 'Ten', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 1, 1, 'codebook_a', 'Dastards', 'dastards', 'days', 'days', 'exact', 'Codebook A lemma dastard + -s'), ('msg1_may12', 1, 1, 1, 'codebook_a', 'aggrive', 'aggrieve', 'aggrive[?]', 'ago', 'slip_spelling', "Bare ink 'aggrive' (dropped 'e' from 'aggrieve' -> ago)"), ('msg1_may12', 1, 1, 1, 'codebook_a', 'Waive', 'wave', 'Waive[!=wave]', 'we', 'slip_word', "Telegraph homophone slip 'Waive' for 'Wave' (-> we)"), ('msg1_may12', 1, 1, 1, 'codebook_a', 'Gasp', 'gasp', 'gave', 'gave', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 1, 1, 'numeric_alias', 'Eleven', 'eleven', '11', 'E. Curtis', 'exact', 'Numeric alias 11 = E. Curtis (confirmed by _41 and _85)'), ('msg1_may12', 1, 2, 1, 'codebook_a', 'fishing', 'fishing', 'five', 'five', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 2, 1, 'codebook_a', 'Thole', 'thole', 'thousand', 'thousand', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 2, 1, 'codebook_a', 'Dogmas', 'dogmas', 'dollars', 'dollars', 'exact', 'Codebook A lemma dogma + -s'), ('msg1_may12', 1, 2, 1, 'codebook_a', 'Tiresomness', 'tiresomeness', 'Tiresomness[?]', 'to', 'slip_spelling', "Bare ink 'Tiresomness' (dropped second 'e'; contrast L4 'tiresomeness')"), ('msg1_may12', 1, 2, 1, 'codebook_a', 'Hight', 'height', 'hinder', 'help', 'slip_word', "Telegraph slip 'Hight' for 'Height'; JFS initially decoded 'hinder' then struck it out for '^help' on _41!"), ('msg1_may12', 1, 2, 1, 'codebook_a', 'Demagogus', 'demagogues', 'Demagogus[?]', 'Democrats', 'slip_spelling', "Bare ink 'Demagogus' (dropped 'e' from 'Demagogues' -> Democrats)"), ('msg1_may12', 1, 2, 1, 'codebook_a', 'Imprudence', 'imprudence', 'in', 'in', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 3, 1, 'clear', 'Oregon', '', 'Oregon', 'Oregon', 'clear_exact', "Clear geographic name (contrast cover 'Odessa' in Msg 2 and Msg 3)"), ('msg1_may12', 1, 3, 1, 'codebook_a', 'Anatomy', 'anatomy', 'and', 'and', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 3, 1, 'codebook_a', 'fishing', 'fishing', 'five', 'five', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 3, 1, 'codebook_a', 'humid', 'humid', 'hundred', 'hundred', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 3, 1, 'codebook_a', 'foolishness', 'foolishness', 'for', 'for', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 3, 1, 'codebook_a', 'perplex', 'perplex', 'personal', 'personal', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 3, 1, 'codebook_a', 'Expectant', 'expectant', 'expenses', 'expenses', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 3, 1, 'codebook_a', 'Senna', 'senna', 'sent', 'Sent', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 4, 1, 'codebook_a', 'yes', 'yes', 'you', 'you', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 4, 1, 'codebook_a', 'butter', 'butter', 'by', 'by', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 4, 1, 'codebook_a', 'technology', 'technology', 'telegraph', 'telegraph', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 4, 1, 'codebook_a', 'tiresomeness', 'tiresomeness', 'to', 'to', 'exact', "Codebook A (-K shift; full spelling with 'e' on L4)"), ('msg1_may12', 1, 4, 2, 'numeric_alias', 'Eighty seven', 'eighty seven', '87', 'John T. Caine', 'exact', 'Numeric alias 87 = John T. Caine (confirmed by _41); 2 WU words'), ('msg1_may12', 1, 4, 1, 'codebook_a', 'temperature', 'temperature', 'ten', 'ten', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 4, 1, 'codebook_a', 'Thole', 'thole', 'thousand', 'thousand', 'exact', 'Codebook A (-K shift)'), ('msg1_may12', 1, 5, 1, 'codebook_a', 'dogmas', 'dogmas', 'dollars', 'dollars', 'exact', 'Codebook A lemma dogma + -s'), ('msg1_may12', 1, 5, 1, 'codebook_a', 'title', 'title', 'today', 'today', 'exact', 'Codebook A (-K shift; chains with tiresomeness->to, tobacco->told)'), ('msg1_may12', 1, 5, 1, 'clear', 'threw', '', 'threw', 'through', 'clear_slip', "Telegraph homophone slip 'threw' for clear 'through'"), ('msg1_may12', 1, 5, 1, 'clear', 'Kountze', '', 'Kountze', 'Kountze', 'clear_exact', "Clear banking house name (JFS wrote 'Kountz' on _41)"), ('msg1_may12', 1, 5, 1, 'clear', 'brothers', '', 'brothers', 'Bros.', 'clear_exact', "Clear ('Kountze brothers', NY correspondent bankers)"), ('msg1_may12', 1, 5, 2, 'numeric_alias', 'forty eight', 'forty eight', '48', 'New York', 'exact', 'Numeric alias 48 = New York (confirmed by _41); 2 WU words'), ('msg1_may12', 1, 5, 2, 'numeric_alias', 'sixty nine', 'sixty nine', '69', 'W. Woodruff', 'exact', 'Numeric alias 69 = Wilford Woodruff; 2 WU words'), ('msg1_may12', 1, 6, 1, 'numeric_alias', 'fifteen', 'fifteen', '15', 'Geo. Q. Cannon', 'exact', "Numeric alias 15 = George Q. Cannon; followed by clear sig 'Jas. Jack'"), ('msg2_may28', 1, 1, 2, 'numeric_alias', 'Seventy-five', 'seventy five', '75', '75 (John W. Young)', 'exact', 'Hyphenated numeric alias 75 = John W. Young (2 words if split)'), ('msg2_may28', 1, 1, 1, 'codebook_a', 'wretch', 'wretch', 'written', 'written', 'exact', "Codebook A (-K shift; _30 strikes out 'has' before 'written')"), ('msg2_may28', 1, 1, 2, 'numeric_alias', 'fifty-four', 'fifty-four', '54', '54 [unidentified]', 'exact', 'Hyphenated numeric alias 54 (unidentified correspondent; 2 words if split)'), ('msg2_may28', 1, 2, 1, 'codebook_a', 'alike', 'alike', 'all', 'all', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 2, 1, 'codebook_a', 'abnormal', 'abnormal', 'about', 'about', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 2, 1, 'codebook_a', 'semicircleing', 'semicircling', 'semicircleing[?]', 'sending', 'slip_spelling', "Bare ink 'semicircleing' (lemma semicircle + -ing retaining 'e')"), ('msg2_may28', 1, 3, 1, 'codebook_a', 'fishing', 'fishing', 'five', 'five [draft _30: 5500]', 'exact', "Exact Codebook A 'five'; JFS omitted 'fishing humid' (500) vs _30 '5500'"), ('msg2_may28', 1, 3, 1, 'codebook_a', 'thole', 'thole', 'thousand', 'thousand [draft _30: 5500]', 'exact', "Exact Codebook A 'thousand'"), ('msg2_may28', 1, 3, 1, 'codebook_a', 'dogmas', 'dogmas', 'dollars', 'dollars', 'exact', "Left unexpanded as 'dogmas' in _30"), ('msg2_may28', 1, 3, 1, 'codebook_a', 'tiresomness', 'tiresomeness', 'tiresomness[?]', 'to', 'slip_spelling', "Bare ink 'tiresomness' (dropped second 'e')"), ('msg2_may28', 1, 4, 1, 'proper_cover', 'Odessa', 'odessa', 'Oregon', 'Oregon', 'exact', "Proper-noun cover word (left unexpanded as 'Odessa' in _30)"), ('msg2_may28', 1, 4, 1, 'codebook_a', 'butter', 'butter', 'by', 'by', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 4, 1, 'codebook_a', 'hallow', 'hallow', 'hand', 'hand', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 4, 1, 'clear', 'of', '', 'of', 'of', 'clear_exact', "Clear preposition (contrast encoded 'octogenarian' on p. 2 L1)"), ('msg2_may28', 1, 4, 1, 'numeric_alias', 'eleven.', 'eleven', '11', '11 (E. Curtis).', 'exact', 'Numeric alias 11 = E. Curtis'), ('msg2_may28', 1, 5, 1, 'codebook_a', 'haw', 'haw', 'he', 'He', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 5, 1, 'codebook_a', 'aloe', 'aloe', 'also', 'also', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 5, 1, 'codebook_a', 'tobacco', 'tobacco', 'told', 'told', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 5, 1, 'proper_cover', 'williams', 'williams', 'Charles W. Penrose', 'Williams (Charles W. Penrose)', 'exact', "Lowercase 'w' in ink; alias confirmed by CHL b0015/f0019"), ('msg2_may28', 1, 6, 1, 'codebook_a', 'anatomy', 'anatomy', 'and', 'and', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 6, 1, 'codebook_a', 'maw', 'maw', 'me', 'me', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 6, 1, 'codebook_a', 'Saltpetre.', 'saltpetre', 'same', 'same.', 'exact', "Capital 'S' and '-re' spelling in ink"), ('msg2_may28', 1, 7, 1, 'codebook_a', 'irreverence', 'irreverence', 'is', 'Is', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 7, 1, 'codebook_a', 'thigh', 'thigh', 'this', 'this', 'exact', "Closely spaced before 'all' ('thighall') in ink"), ('msg2_may28', 1, 7, 1, 'clear', 'all', '', 'all', 'all', 'clear_exact', "Clear (contrast encoded 'alike' on L2)"), ('msg2_may28', 1, 7, 1, 'clear', 'right.', '', 'right.', 'right?', 'clear_exact', 'Period in draft ink; question mark in _30'), ('msg2_may28', 1, 8, 1, 'codebook_a', 'idiomatic', 'idiomatic', 'if', 'If', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 8, 1, 'clear', 'so', '', 'so', 'so', 'clear_exact', "Clear (contrast encoded 'snout' in _45)"), ('msg2_may28', 1, 8, 1, 'clear', 'I', '', 'I', 'I', 'clear_exact', 'Clear pronoun'), ('msg2_may28', 1, 8, 1, 'codebook_a', 'divider', 'divider', 'do', 'do', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 8, 1, 'codebook_a', 'nor', 'nor', 'not', 'not', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 9, 1, 'codebook_a', 'underhanded', 'underhanded', 'understand', 'understand', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 1, 9, 1, 'codebook_a', 'yielding', 'yielding', 'your', 'your', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 2, 1, 1, 'codebook_a', 'merino', 'merino', 'message', 'message', 'exact', 'Page 2 (_27) L1; Codebook A (-K shift)'), ('msg2_may28', 2, 1, 1, 'codebook_a', 'octogenarian', 'octogenarian', 'of', 'of', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 2, 1, 1, 'codebook_a', 'maturate', 'maturate', 'may', 'May', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 2, 2, 1, 'clear', 'twelfth.', '', 'twelfth.', '12th.', 'clear_exact', 'Clear ordinal referring to Msg 1 (_71)'), ('msg2_may28', 2, 2, 1, 'codebook_a', 'plausible', 'plausible', 'please', 'Please', 'exact', "Initial 'p' overwritten heavily in ink"), ('msg2_may28', 2, 2, 1, 'codebook_a', 'expenditure', 'expenditure', 'explain', 'explain', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 2, 3, 1, 'codebook_a', 'imitate.', 'imitate', 'immediately', 'immediately.', 'exact', "Preceded on L3 by struck-out plaintext slip 'immediately'"), ('msg2_may28', 2, 4, 1, 'codebook_a', 'Wave', 'wave', 'we', 'We', 'exact', "Capital 'W' in ink; Codebook A (-K shift)"), ('msg2_may28', 2, 4, 1, 'codebook_a', 'leakage', 'leakage', 'leave', 'leave', 'exact', 'Codebook A (-K shift)'), ('msg2_may28', 2, 4, 1, 'clear', 'here', '', 'here', 'here', 'clear_exact', "Clear (contrast encoded 'heptagonal' in _3/_5)"), ('msg2_may28', 2, 4, 1, 'codebook_a', 'Satin.', 'satin', 'saturday', 'Saturday.', 'exact', "Capital 'S' in ink; draft unsigned (signed 'Mack.' on _30)"), ('msg3_may29', 1, 1, 1, 'routing_alias', 'Sayer', 'sayer', '[Sayer=JFS]', '[To Joseph F. Smith]', 'exact', 'Routing alias for JFS (matches _71 and Jack->Caine series)'), ('msg3_may29', 1, 1, 1, 'codebook_a', 'alike', 'alike', 'all', 'All', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 1, 2, 'numeric_alias', 'seventy five', 'seventy five', '75', 'John W. Young', 'exact', 'Numeric alias 75 = John W. Young (confirmed by _85); 2 WU words'), ('msg3_may29', 1, 1, 1, 'codebook_a', 'diarohea', 'diarrhea', 'diarohea[?]', 'did', 'slip_spelling', "Bare ink 'diarohea' (spelling slip for 'diarrhea' -> did)"), ('msg3_may29', 1, 1, 1, 'codebook_a', 'worm[->warm]', 'warm', 'warm', 'was', 'slip_ink_corr', "Clerk wrote 'worm' then corrected 'o' with superscript 'a' -> 'warm' (= was; compare clean 'warm' on p. 2 L3)"), ('msg3_may29', 1, 2, 1, 'codebook_a', 'intoxication', 'intoxication', 'introduce', 'introduce', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 2, 1, 'clear', 'winder', '', 'winder', 'Winder', 'clear_exact', 'Clear surname (John R. Winder, Chairman Territorial Committee)'), ('msg3_may29', 1, 2, 1, 'codebook_a', 'tiresomeness', 'tiresomeness', 'to', 'to', 'exact', "Codebook A (-K shift; full spelling with 'e')"), ('msg3_may29', 1, 2, 1, 'numeric_alias', 'elven', 'eleven', 'elven[?]', 'Curtis', 'slip_spelling', "Bare ink 'elven' (dropped 'e' from 'eleven' = 11 = E. Curtis)"), ('msg3_may29', 1, 3, 1, 'codebook_a', 'anatomy', 'anatomy', 'and', 'and', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 3, 1, 'clear', 'wilder', '', 'wilder', 'Winder', 'clear_slip', "Telegraph slip 'wilder' for clear surname 'Winder'"), ('msg3_may29', 1, 3, 1, 'codebook_a', 'artichoke', 'artichoke', 'as', 'as', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 3, 1, 'codebook_a', 'Cesural', 'cesural', 'chairman', 'chairman', 'exact', "Codebook A (-K shift; Webster spelling 'cesural')"), ('msg3_may29', 1, 4, 1, 'codebook_a', 'terminology', 'terminology', 'territorial', 'Territorial', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 4, 1, 'codebook_a', 'Commentary', 'commentary', 'committee', 'Committee', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 4, 1, 'codebook_a', 'gasp', 'gasp', 'gave', 'gave', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 4, 1, 'numeric_alias', 'Eleven', 'eleven', '11', 'Curtis', 'exact', 'Numeric alias 11 = E. Curtis'), ('msg3_may29', 1, 5, 1, 'codebook_a', 'fishing', 'fishing', 'five', '5,000 [five]', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 5, 1, 'codebook_a', 'thole', 'thole', 'thousand', '[thousand]', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 1, 5, 1, 'codebook_a', 'dogmas', 'dogmas', 'dollars', '[$]', 'exact', 'Codebook A lemma dogma + -s'), ('msg3_may29', 1, 5, 1, 'codebook_a', 'foolishness', 'foolishness', 'for', 'for', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 1, 1, 'codebook_a', 'demagogue', 'demagogue', 'democrat', 'Democrats', 'exact', "Page 2 (_59) L1; exact dictionary singular headword used for plural 'Democrats'"), ('msg3_may29', 2, 1, 1, 'codebook_a', 'imprudence', 'imprudence', 'in', 'in', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 1, 1, 'proper_cover', 'odessa', 'odessa', 'Oregon', 'Oregon', 'exact', 'Proper-noun cover word (lowercase in ink)'), ('msg3_may29', 2, 2, 1, 'codebook_a', 'anatomy', 'anatomy', 'and', 'and', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 2, 1, 'codebook_a', 'fishing', 'fishing', 'five', '500 [five]', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 2, 1, 'codebook_a', 'humid', 'humid', 'hundred', '[hundred]', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 2, 1, 'codebook_a', 'foolishness', 'foolishness', 'for', 'for', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 3, 1, 'codebook_a', 'perplex', 'perplex', 'personal', 'personal', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 3, 1, 'codebook_a', 'expectant', 'expectant', 'expenses', 'expenses.', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 3, 1, 'codebook_a', 'momently', 'momently', 'money', 'Money', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 3, 1, 'codebook_a', 'warm', 'warm', 'was', 'was', 'exact', 'Codebook A (-K shift; clean spelling on p. 2)'), ('msg3_may29', 2, 4, 1, 'codebook_a', 'contradiction', 'contradiction', 'contributed', 'contributed', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 4, 1, 'codebook_a', 'frippery', 'frippery', 'from', 'from', 'exact', 'Codebook A (-K shift)'), ('msg3_may29', 2, 4, 1, 'codebook_a', 'fuller,', 'fuller', 'fund', 'fund.', 'exact', "Comma in ink after 'fuller,'"), ('msg3_may29', 2, 4, 1, 'codebook_a', 'butler', 'butter', 'butler[!=butter]', 'by', 'slip_word', "Telegraph slip 'butler' (t->l) for 'butter' (-> by)"), ('msg3_may29', 2, 5, 2, 'numeric_alias', 'Sixty nine,', 'sixty nine', '69', 'W. [Woodruff]', 'exact', 'Signature line (2 WU words); 69 = Wilford Woodruff'), ('msg3_may29', 2, 5, 1, 'clear', 'and', '', 'and', '&', 'clear_exact', "Clear conjunction in 4-word signature ('2 Ex words in signature')"), ('msg3_may29', 2, 5, 1, 'numeric_alias', 'fifteen', 'fifteen', '15', 'C. [Cannon]', 'exact', 'Signature line (1 WU word); 15 = George Q. Cannon'))

EXPECTED_SCAN_SHA256: dict[str, str] = {'MS1325_15_9_71.jpg': 'b6a27f9982d89a6f43979c7a4acfff964b6aa5f9cea7a926f38fda33cc8a09b4', 'MS1325_15_9_72.jpg': 'b01d69e2cd05631590421e866f8201e0f27a34f2ddff2cd0cb316a03bfd8632a', 'MS1325_16_12_41.jpg': 'ff2269524781aafe83e3a0b73efa10c7c6a5f6f855e588d8e34756b8716cceb3', 'MS_1325_16_3_25.jpg': '8cccdee9b1a6ac22821d0cab5d330f53549534e072fd76fbedfca99fcb552bb8', 'MS_1325_16_3_27.jpg': '3fed7122cad18a182a003f5f1c1e37f93cdbdac0b1dbcf85278ac3a99f02b0d2', 'MS_1325_16_3_30.jpg': 'abff9a10dbca24ea7341fc3e066cb6598ca481510b2ad2b46f8d1bca1a62ae06', 'MS1325_16_12_57.jpg': 'be3052b9c6dacd5e26c366406af506ced07f310e625515617d5b0527363ad7aa', 'MS1325_16_12_59.jpg': 'a8fadd605ad52f9080c82844da514ed519ef300ff46a89771b557266acdf34dd', 'MS1325_15_9_85.jpg': 'ee87c8d3734d1ae40adb8389683f6290a1b7b46b6c10e465a1ef7c1418b107ba'}


def build_canonical_key_tsv() -> str:
    occ: dict[str, int] = {k[0]: 0 for k in KEY_DEFS}
    msgs: dict[str, list[str]] = {k[0]: [] for k in KEY_DEFS}
    raws: dict[str, list[str]] = {k[0]: [] for k in KEY_DEFS}
    for t in TOKENS:
        mid, _, _, _, _, raw_ink, kct, _, _, _, _ = t
        if kct:
            occ[kct] += 1
            if mid not in msgs[kct]:
                msgs[kct].append(mid)
            if raw_ink not in raws[kct]:
                raws[kct].append(raw_ink)
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writerow([
        "canonical_ct", "layer", "canonical_pt", "occurrences",
        "attestation_tier", "messages", "raw_ink_forms",
        "dict_order_check", "provenance",
    ])
    for ct, layer, pt, prov, dchk in KEY_DEFS:
        c = occ[ct]
        tier = "attested_ge_2" if c >= 2 else "singleton_1x"
        w.writerow([ct, layer, pt, str(c), tier, ",".join(msgs[ct]), ",".join(raws[ct]), dchk, prov])
    return buf.getvalue()


def build_canonical_tokens_tsv() -> str:
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writerow([
        "seq", "message_id", "page", "line", "wu_words", "token_type",
        "raw_ink", "key_ct", "raw_decoded", "intended_reading", "status", "notes",
    ])
    for idx, t in enumerate(TOKENS, 1):
        w.writerow([str(idx), t[0], str(t[1]), str(t[2]), str(t[3]), t[4], t[5], t[6], t[7], t[8], t[9], t[10]])
    return buf.getvalue()


def verify_core() -> dict[str, object]:
    key_map = {k[0]: k for k in KEY_DEFS}
    assert len(key_map) == len(KEY_DEFS), "Duplicate canonical_ct in KEY_DEFS"

    # 1. Verify Codebook A strict initial-letter & alphabetical invariant (ct < pt)
    cb_a = [k for k in KEY_DEFS if k[1] == "codebook_a"]
    for ct, _, pt, _, _ in cb_a:
        assert ct[0] == pt[0], f"Initial-letter mismatch: {ct} -> {pt}"
        assert ct < pt, f"Alphabetical order violation: {ct} >= {pt}"

    # 2. Verify zero-occurrence hygiene & deterministic decoding of every exact token
    occ = {k[0]: 0 for k in KEY_DEFS}
    for t in TOKENS:
        mid, page, line, wu_w, ttype, raw_ink, kct, raw_dec, intend, status, _ = t
        assert wu_w in (1, 2), f"Unexpected wu_words={wu_w}"
        if ttype == "clear":
            assert kct == "", f"Clear token should not reference key_ct: {t}"
            assert raw_dec == raw_ink, f"Clear raw_decoded must preserve raw_ink: {t}"
        else:
            assert kct in key_map, f"Unknown key_ct {kct!r} in {t}"
            occ[kct] += 1
            _, klayer, kpt, _, _ = key_map[kct]
            assert klayer == ttype, f"Layer mismatch for {kct}: {klayer} vs {ttype}"
            if status == "exact" and ttype == "codebook_a":
                assert raw_dec == kpt, f"Exact decode mismatch for {raw_ink}: {raw_dec} != {kpt}"

    zero = [k for k, c in occ.items() if c == 0]
    assert not zero, f"Zero-occurrence keys present: {zero}"

    # 3. Verify Western Union word counts and per-message exactness metrics
    by_msg: dict[str, list[tuple]] = {}
    for t in TOKENS:
        by_msg.setdefault(t[0], []).append(t)

    assert sum(t[3] for t in by_msg["msg1_may12"]) == 40, "Msg 1 must match 40 pd nt"
    assert len(by_msg["msg2_may28"]) == 44, "Msg 2 must have 44 active units"
    assert sum(t[3] for t in by_msg["msg2_may28"]) == 46, "Msg 2 must have 46 hyphen-split words"
    assert sum(t[3] for t in by_msg["msg3_may29"]) == 41, "Msg 3 must match 41 pd nm (37 body + 4 sig)"

    summary: dict[str, object] = {
        "catalogue_id": CATALOGUE_ID,
        "active_keys": len(KEY_DEFS),
        "attested_ge_2": sum(1 for c in occ.values() if c >= 2),
        "singletons_1x": sum(1 for c in occ.values() if c == 1),
        "codebook_a_ct_lt_pt": f"{len(cb_a)}/{len(cb_a)}",
        "messages": {},
    }
    msgs_out: dict[str, dict[str, object]] = {}
    for mid in ("msg1_may12", "msg2_may28", "msg3_may29"):
        rows = by_msg[mid]
        coded = [r for r in rows if r[4] != "clear"]
        coded_exact = [r for r in coded if r[9] == "exact"]
        cb = [r for r in rows if r[4] == "codebook_a"]
        cb_exact = [r for r in cb if r[9] == "exact"]
        msgs_out[mid] = {
            "semantic_units": len(rows),
            "wu_words": sum(r[3] for r in rows),
            "coded_exact": f"{len(coded_exact)}/{len(coded)} ({100.0*len(coded_exact)/len(coded):.1f}%)",
            "codebook_a_exact": f"{len(cb_exact)}/{len(cb)} ({100.0*len(cb_exact)/len(cb):.1f}%)",
        }
    summary["messages"] = msgs_out
    return summary


def verify_sibling_files(here: pathlib.Path) -> list[str]:
    checked: list[str] = []
    key_path = here / "key.tsv"
    tok_path = here / "tokens.tsv"
    json_path = here / "cat13063_verified.json"
    issue_path = here / "ISSUE_DRAFT_cat13063.md"
    report_path = here / "REPORT_cat13063.md"
    lic_path = here / "LICENSE"

    if not any(p.exists() for p in (key_path, tok_path, json_path, issue_path)):
        return checked  # Standalone empty-%TEMP% mode

    # Enforce pure LF across all packet text files
    for p in (key_path, tok_path, json_path, issue_path, report_path, lic_path, pathlib.Path(__file__)):
        assert p.exists(), f"Missing packet file: {p.name}"
        raw_bytes = p.read_bytes()
        assert b"\r\n" not in raw_bytes, f"CRLF detected in {p.name}"

    canon_key = build_canonical_key_tsv()
    canon_tok = build_canonical_tokens_tsv()
    assert key_path.read_text(encoding="utf-8") == canon_key, "key.tsv byte mismatch"
    checked.append("key.tsv")
    assert tok_path.read_text(encoding="utf-8") == canon_tok, "tokens.tsv byte mismatch"
    checked.append("tokens.tsv")

    meta = json.loads(json_path.read_text(encoding="utf-8"))
    assert meta["catalogue_id"] == CATALOGUE_ID
    assert meta["active_key_summary"]["zero_occurrence_entries"] == 0
    assert meta["active_key_summary"]["total_active_entries"] == len(KEY_DEFS)
    json_hashes = {s["filename"]: s["sha256"] for s in meta["primary_scans"]}
    assert json_hashes == EXPECTED_SCAN_SHA256, "primary_scans SHA-256 mismatch in JSON"
    checked.append("cat13063_verified.json")

    issue_bytes = issue_path.read_bytes()
    assert len(issue_bytes) <= 65536, f"ISSUE_DRAFT exceeds 65,536 bytes: {len(issue_bytes)}"
    issue_text = issue_bytes.decode("utf-8")
    for fn, sha in EXPECTED_SCAN_SHA256.items():
        assert sha in issue_text, f"Missing primary scan SHA-256 for {fn} in ISSUE_DRAFT"

    tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_text, flags=re.S)
    assert len(tsv_blocks) == 2, f"Expected 2 inline ```tsv blocks, found {len(tsv_blocks)}"
    assert tsv_blocks[0] + "\n" == canon_key, "Inline key.tsv is not byte-identical to key.tsv"
    assert tsv_blocks[1] + "\n" == canon_tok, "Inline tokens.tsv is not byte-identical to tokens.tsv"
    checked.append("ISSUE_DRAFT_cat13063.md (inline TSV byte-parity + SHA-256 + <=65536 B)")

    lic_text = lic_path.read_text(encoding="utf-8")
    assert "Vincent Johansson, assisted by Google Gemini (via Google Antigravity)" in lic_text
    assert "not redistributed or relicensed" in lic_text
    checked.append("LICENSE")
    checked.append("REPORT_cat13063.md")
    return checked


def main() -> int:
    summary = verify_core()
    checked = verify_sibling_files(pathlib.Path(__file__).resolve().parent)
    mode = "in-place" if checked else "standalone"
    print(f"CAT13063 VERIFY PASS ({mode})")
    print(
        f"  Active keys: {summary['active_keys']} "
        f"({summary['attested_ge_2']} >=2x + {summary['singletons_1x']} 1x, 0 unused) | "
        f"Codebook A ct<pt: {summary['codebook_a_ct_lt_pt']}"
    )
    for mid, st in summary["messages"].items():
        print(
            f"  {mid}: units={st['semantic_units']}, wu_words={st['wu_words']}, "
            f"coded_exact={st['coded_exact']}, codebook_a_exact={st['codebook_a_exact']}"
        )
    if checked:
        print(f"  Sibling checks PASS: {', '.join(checked)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
