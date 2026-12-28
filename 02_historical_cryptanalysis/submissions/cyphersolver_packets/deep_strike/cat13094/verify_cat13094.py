#!/usr/bin/env python3
"""Standalone and in-place read-only verifier for Catalogue #13094.

Runs under `python -W error -B verify_cat13094.py` with zero third-party
dependencies, writing no files. When companion packet files (key.tsv,
tokens.tsv, cat13094_verified.json, ISSUE_DRAFT_cat13094.md) exist in the same
directory, asserts exact byte-for-byte parity (including inline <details> TSV
blocks in ISSUE_DRAFT_cat13094.md), pure LF line endings, and zero forbidden
ASCII control characters. When copied alone into an empty temporary directory,
verifies all embedded canonical data, decodes, key hygiene, and Monte Carlo
out-of-sample statistics cleanly.
"""

from collections import Counter
import hashlib
import json
import os
import random
import re
import statistics
import sys

EMBEDDED_KEY_TSV = """code	value	scope	provenance	f14_count	f12_count	f26_count	target_count	total_count	target_tier	notes
00	З	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ЗЕРНОВО, ДИВИЗИИ)
01	Р	active_target	f14_crib_confirmed	3	1	3	4	7	>=2x	Attested by f.14/14v (СКОРЕЕ, КУРС, ПРОДЕРЖИТ); confirmed in f.12 and f.26
03	Ы	active_target	f12_only	0	1	0	1	1	1x	Deduced in f.12 (СОТВОРЕННЫ[Й]); singleton
05	Л	active_target	f14_crib_confirmed	3	1	0	1	4	1x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, ОСТАВИЛ); confirmed in f.12 (БЫЛЛИ)
07	,	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (скорее, ибо); confirmed in f.26 (дивизии, а)
08	<SPACE>	active_target	f14_crib_confirmed	6	3	17	20	26	>=2x	Word space across all 3 documents (26x total: 6x f.14, 3x f.12, 17x f.26)
09	О	active_target	f14_crib_confirmed	6	2	5	7	13	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, ГАЗЕТЧИКОВ, СКОРЕЕ, ИБО, ОСТАВИЛ, РАБОТУ); confirmed in f.12 and f.26
10	Е	active_target	f14_crib_confirmed	7	1	4	5	12	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, ЧЕМ, СКОРЕЕ, НЕПРОДЕРЖИТ, НЕОСТАВИЛ, ВХАРКОВЕ); confirmed in f.12 and f.26
11	З	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 (ЗДЕСЬ); singleton
12	Я	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 (Я ОСТАЮСЬ); singleton
13	А	active_target	f14_crib_confirmed	1	1	4	5	6	>=2x	Attested by f.14/14v (СПЕЦИАЛЬНЫХ); confirmed in f.12 (МАНД.) and f.26 (НА, ШТАБ, А; plus 1 slip in L1 СЕЙЧАС)
15	Б	active_target	f14_crib_confirmed	1	1	2	3	4	>=2x	Attested by f.14/14v (ИБО); confirmed in f.12 (БЫЛЛИ) and f.26 (БОЕВЫХ, ШТАБ)
16	С	active_target	f14_crib_confirmed	4	1	2	3	7	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, СКОРЕЕ, ОСТАВИЛ); confirmed in f.12 (ПОСЛАН) and f.26 (ОТСЮДА, ОСТАЮСЬ)
17	Н	active_target	f14_crib_confirmed	3	2	2	4	7	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, НЕПРОДЕРЖИТ); confirmed in f.12 and f.26
18	К	active_target	f14_crib_confirmed	3	0	1	1	4	1x	Attested by f.14/14v (ГАЗЕТЧИКОВ, СКОРЕЕ, КУРС); confirmed in f.26 (ПЕРЕГРУППИРОВКА)
19	В	active_target	f14_crib_confirmed	3	3	3	6	9	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, ВХАРКОВЕ x2); confirmed in f.12 and f.26
20	И	active_target	f14_crib_confirmed	5	1	3	4	9	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, ГАЗЕТЧИКОВ, ИБО, ОСТАВИЛ); confirmed in f.12 and f.26
21	Х	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПРОИСХОДИТ, БОЕВЫХ, УХОДИТ)
22	О	active_target	f12_confirmed_f26	0	3	3	6	6	>=2x	Deduced in f.12 (ТОВ., ПОЛОТ., ЛЬВОВ); confirmed 3x in f.26 (ПРОИСХОДИТ, ЗЕРНОВО, ОСТАЮСЬ)
23	Ч	active_target	f14_crib_confirmed	2	0	1	1	3	1x	Attested by f.14/14v (ГАЗЕТЧИКОВ, ЧЕМ); confirmed in f.26 (УЧАСТКАХ)
24	Ю	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ОТСЮДА, ОСТАЮСЬ)
25	Т	active_target	f14_crib_confirmed	1	2	4	6	7	>=2x	Attested by f.14/14v (ОСТАВИЛ); confirmed in f.12 (ТОВ., ПОЛОТ.) and f.26 (ПРОИСХОДИТ, УЧАСТКАХ, ПЕРЕХОДИТ, УХОДИТ)
29	Д	active_target	f14_crib_confirmed	1	1	5	6	7	>=2x	Attested by f.14/14v (ДОЛГО); confirmed in f.12 (МАНД.) and 5x in f.26
30	М	active_target	f14_crib_confirmed	1	1	0	1	2	1x	Attested by f.14/14v (ЧЕМ); confirmed in f.12 (МАНД.)
31	У	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (КУРС); confirmed in f.26 (УЧАСТКАХ)
34	П	active_target	f14_crib_confirmed	2	2	1	3	5	>=2x	Attested by f.14/14v (СПЕЦИАЛЬНЫХ, ПРОДЕРЖИТ); confirmed in f.12 (ПОСЛАН, ПОЛОТ.) and f.26 (ПЕРЕГРУППИРОВКА)
38	Л	active_target	f12_confirmed_f26	0	2	1	3	3	>=2x	Deduced 2x in f.12 (БЫЛЛИ, ПОЛОТ.); occurs in f.26 L7 as 9->8 slip for 39=И in ДИВИЗИИ
39	И	active_target	f14_crib_confirmed	2	0	4	4	6	>=2x	Attested by f.14/14v (ПРОДЕРЖИТ, НИЧЕГО); confirmed 4x in f.26
41	А	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (ОСТАВЛЕНИЕ); confirmed in f.26 L5 (ШТАБ)
43	К	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (ВХАРКОВЕ); confirmed in f.26 (УЧАСТКАХ)
44	Ь	active_target	f12_confirmed_f26	0	1	1	2	2	>=2x	Deduced in f.12 (ЛЬВОВ); confirmed in f.26 (ОСТАЮСЬ)
47	С	active_target	f12_confirmed_f26	0	1	2	3	3	>=2x	Deduced in f.12 (СОТВОРЕННЫ); confirmed 2x in f.26 (СЕЙЧАС, ЗДЕСЬ)
49	Р	active_target	f14_crib_confirmed	3	0	1	1	4	1x	Attested by f.14/14v (ПРОДЕРЖИТ, ВХАРКОВЕ, РАБОТУ); confirmed in f.26 (ПЕРЕХОДИТ)
50	Ш	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L4 (ШТАБ); singleton
51	Е	active_target	f14_crib_confirmed	4	0	1	1	5	1x	Attested 4x by f.14/14v (ОСТАВЛЕНИЕ, ГАЗЕТЧИКОВ, ПРОДЕРЖИТ, НИЧЕГО — bare ink 51, no crossbar); confirmed in f.26 (СЕЙЧАС)
52	Ы	active_target	f14_crib_confirmed	1	1	1	2	3	>=2x	Attested by f.14/14v (СПЕЦИАЛЬНЫХ); confirmed in f.12 (БЫЛЛИ) and f.26 (БОЕВЫХ)
54	Л	active_target	f12_only	0	2	0	2	2	>=2x	Deduced 2x in f.12 (ПОСЛАН, ЛЬВОВ)
56	Х	active_target	f14_crib_confirmed	2	0	1	1	3	1x	Attested 2x by f.14/14v (СПЕЦИАЛЬНЫХ, ВХАРКОВЕ); confirmed in f.26 (ПЕРЕХОДИТ)
58	Ч	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (НИЧЕГО); confirmed in f.26 (СЕЙЧАС)
59	А	active_target	f14_crib_confirmed	3	1	4	5	8	>=2x	Attested 3x by f.14/14v (ГАЗЕТЧИКОВ, ВХАРКОВЕ, АРАБОТУ); confirmed in f.12 (ПОСЛАН) and f.26 (СЕЙЧАС, УЧАСТКАХ, ОСТАЮСЬ; plus 1 slip in L3 УЧАСТКАА)
61	Д	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (ПРОДЕРЖИТ); confirmed in f.26 L7 (ДИВИЗИИ)
63	И	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПРОИСХОДИТ, ДИВИЗИИ x2)
65	П	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L2 (ПЕРЕГРУППИРОВКА); singleton
66	Е	active_target	f14_crib_confirmed	1	0	2	2	3	>=2x	Attested by f.14/14v (СКОРЕЕ); confirmed 2x in f.26 (ПЕРЕХОДИТ, ЗДЕСЬ)
67	Й	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L2 (ДИВИЗИЙ); singleton
68	Н	active_target	f14_crib_confirmed	2	2	0	2	4	>=2x	Attested 2x by f.14/14v (НИЧЕГО, НЕОСТАВИЛ); confirmed 2x in f.12 (СОТВОРЕННЫ, МАНД.)
70	З	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L7 (ДИВИЗИИ); singleton
72	О	active_target	f14_crib_confirmed	5	2	2	4	9	>=2x	Attested 5x by f.14/14v (ДОЛГО x2, ПРОДЕРЖИТ, НИЧЕГО, ВХАРКОВЕ); confirmed in f.12 and f.26
75	Ь	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L7 (ЗДЕСЬ); singleton
76	П	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПРОИСХОДИТ, ПРИ)
79	И	active_target	f26_only	0	0	5	5	5	>=2x	Confirmed 5x in f.26 (ПРОИСХОДИТ, ДИВИЗИЙ, ДИВИЗИИ x2, УХОДИТ)
80	Т	active_target	f14_crib_confirmed	1	1	4	5	6	>=2x	Attested by f.14/14v (РАБОТУ); confirmed in f.12 (СОТВОРЕННЫ) and 4x in f.26
82	Р	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПЕРЕГРУППИРОВКА x2)
83	В	active_target	f12_confirmed_f26	0	1	2	3	3	>=2x	Deduced in f.12 (ЛЬВОВ); confirmed 2x in f.26 (ДИВИЗИЙ, БОЕВЫХ)
85	У	active_target	f14_crib_confirmed	1	0	2	2	3	>=2x	Attested by f.14/14v (РАБОТУ); confirmed 2x in f.26 (ПЕРЕГРУППИРОВКА, УХОДИТ)
89	А	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПЕРЕГРУППИРОВКА, УЧАСТКАХ, ОТСЮДА)
90	С	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПРОИСХОДИТ, УЧАСТКАХ, ОСТАЮСЬ)
92	.	active_target	f14_crib_confirmed	3	3	3	6	9	>=2x	Period/abbreviation stop across all 3 documents (9x total: 3x f.14, 3x f.12, 3x f.26)
93	Ш	active_target	f26_only	0	0	2	2	2	>=2x	Deduced in f.26 L5 (ШТАБ, bounded by clerk slash); also occurs in f.26 L4 as 8->9 slip for 83=В in ЗЕРНОВО (1 semantic + 1 slip)
94	Д	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПРОИСХОДИТ, УХОДИТ)
96	Б	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L5 (ШТАБ, bounded by clerk slash); singleton
97	П	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПЕРЕГРУППИРОВКА, ПЕРЕХОДИТ)
06	предлагаем	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only single-group codeword matching f.14v pencil "предлагаем" between 92 and 23,10,30 (ЧЕМ)
26	З	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ГАЗЕТЧИКОВ)
27	Г	crib_only_f14	f14_crib_only	3	0	0	0	3	crib_only	Crib-only: attested 3x by f.14/14v (ГАЗЕТЧИКОВ, ДОЛГО, НИЧЕГО); garbled as 7, inside f.26 L2 637,01
36	Ц	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (СПЕЦИАЛЬНЫХ)
40	Л	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ДОЛГО)
42	Т	crib_only_f14	f14_crib_only	2	0	0	0	2	crib_only	Crib-only: attested 2x by f.14/14v (ОСТАВЛЕНИЕ, ГАЗЕТЧИКОВ)
45	В	crib_only_f14	f14_crib_only	2	0	0	0	2	crib_only	Crib-only: attested 2x by f.14/14v (ГАЗЕТЧИКОВ, ОСТАВИЛ)
46	Ь	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (СПЕЦИАЛЬНЫХ)
53	С	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (КУРС)
57	А	crib_only_f14	f14_crib_only	2	0	0	0	2	crib_only	Crib-only: attested 2x by f.14/14v (ОСТАВИЛ, РАБОТУ — bare ink 57 with bold crossbar on 7)
60	Ж	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ПРОДЕРЖИТ)
64	Т	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ПРОДЕРЖИТ)
69	Б	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (РАБОТУ)
"""

EMBEDDED_TOKENS_TSV = """doc_id	folio	block	line	pos	raw_ink	token_class	decoded_raw	editorial_note
f14_crib	spr.37 f.14	B1	1	1	09	cipher	О	
f14_crib	spr.37 f.14	B1	1	2	16	cipher	С	
f14_crib	spr.37 f.14	B1	1	3	42	cipher	Т	
f14_crib	spr.37 f.14	B1	1	4	41	cipher	А	
f14_crib	spr.37 f.14	B1	1	5	19	cipher	В	
f14_crib	spr.37 f.14	B1	1	6	05	cipher	Л	
f14_crib	spr.37 f.14	B1	1	7	51	cipher	Е	Bare ink 51 (no crossbar on 1; compare crossbarred 7 in adjacent 17)
f14_crib	spr.37 f.14	B1	1	8	17	cipher	Н	
f14_crib	spr.37 f.14	B1	1	9	20	cipher	И	
f14_crib	spr.37 f.14	B1	1	10	10	cipher	Е	
f14_crib	spr.37 f.14	B1	2	11	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	2	12	16	cipher	С	
f14_crib	spr.37 f.14	B1	2	13	34	cipher	П	
f14_crib	spr.37 f.14	B1	2	14	10	cipher	Е	
f14_crib	spr.37 f.14	B1	2	15	36	cipher	Ц	
f14_crib	spr.37 f.14	B1	2	16	20	cipher	И	
f14_crib	spr.37 f.14	B1	2	17	13	cipher	А	
f14_crib	spr.37 f.14	B1	2	18	05	cipher	Л	
f14_crib	spr.37 f.14	B1	2	19	46	cipher	Ь	
f14_crib	spr.37 f.14	B1	2	20	17	cipher	Н	
f14_crib	spr.37 f.14	B1	2	21	52	cipher	Ы	
f14_crib	spr.37 f.14	B1	2	22	56	cipher	Х	
f14_crib	spr.37 f.14	B1	2	23	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	2	24	27	cipher	Г	
f14_crib	spr.37 f.14	B1	2	25	59	cipher	А	
f14_crib	spr.37 f.14	B1	2	26	26	cipher	З	
f14_crib	spr.37 f.14	B1	2	27	51	cipher	Е	Bare ink 51 (no crossbar on 1)
f14_crib	spr.37 f.14	B1	2	28	42	cipher	Т	
f14_crib	spr.37 f.14	B1	2	29	23	cipher	Ч	
f14_crib	spr.37 f.14	B1	2	30	20	cipher	И	
f14_crib	spr.37 f.14	B1	2	31	18	cipher	К	
f14_crib	spr.37 f.14	B1	2	32	09	cipher	О	
f14_crib	spr.37 f.14	B1	2	33	45	cipher	В	
f14_crib	spr.37 f.14	B1	3	34	92	cipher	.	
f14_crib	spr.37 f.14	B1	3	35	06	cipher	предлагаем	Single-group codeword matching f.14v pencil "предлагаем"
f14_crib	spr.37 f.14	B1	3	36	23	cipher	Ч	
f14_crib	spr.37 f.14	B1	3	37	10	cipher	Е	
f14_crib	spr.37 f.14	B1	3	38	30	cipher	М	
f14_crib	spr.37 f.14	B1	3	39	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	3	40	16	cipher	С	
f14_crib	spr.37 f.14	B1	3	41	18	cipher	К	
f14_crib	spr.37 f.14	B1	3	42	09	cipher	О	
f14_crib	spr.37 f.14	B1	3	43	01	cipher	Р	
f14_crib	spr.37 f.14	B1	3	44	10	cipher	Е	
f14_crib	spr.37 f.14	B1	3	45	66	cipher	Е	
f14_crib	spr.37 f.14	B1	3	46	07	cipher	,	Comma separator matching f.14v "скорее," and f.26 "дивизии, а"
f14_crib	spr.37 f.14	B1	3	47	20	cipher	И	
f14_crib	spr.37 f.14	B1	3	48	15	cipher	Б	
f14_crib	spr.37 f.14	B1	3	49	09	cipher	О	
f14_crib	spr.37 f.14	B1	3	50	18	cipher	К	
f14_crib	spr.37 f.14	B1	3	51	31	cipher	У	
f14_crib	spr.37 f.14	B1	3	52	01	cipher	Р	
f14_crib	spr.37 f.14	B1	3	53	53	cipher	С	Sapozhnikov omitted final К of Курск before 29 (ДОЛГО) and omitted 08 space
f14_crib	spr.37 f.14	B1	3	54	29	cipher	Д	
f14_crib	spr.37 f.14	B1	3	55	72	cipher	О	
f14_crib	spr.37 f.14	B1	3	56	40	cipher	Л	
f14_crib	spr.37 f.14	B1	4	57	27	cipher	Г	
f14_crib	spr.37 f.14	B1	4	58	72	cipher	О	
f14_crib	spr.37 f.14	B1	4	59	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	4	60	17	cipher	Н	
f14_crib	spr.37 f.14	B1	4	61	10	cipher	Е	
f14_crib	spr.37 f.14	B1	4	62	34	cipher	П	
f14_crib	spr.37 f.14	B1	4	63	01	cipher	Р	
f14_crib	spr.37 f.14	B1	4	64	72	cipher	О	
f14_crib	spr.37 f.14	B1	4	65	61	cipher	Д	
f14_crib	spr.37 f.14	B1	4	66	51	cipher	Е	Bare ink 51 (no crossbar on 1; compare crossbarred 07 directly above)
f14_crib	spr.37 f.14	B1	4	67	49	cipher	Р	
f14_crib	spr.37 f.14	B1	4	68	60	cipher	Ж	
f14_crib	spr.37 f.14	B1	4	69	39	cipher	И	
f14_crib	spr.37 f.14	B1	4	70	64	cipher	Т	
f14_crib	spr.37 f.14	B1	4	71	92	cipher	.	Sapozhnikov omitted reflexive suffix -ся before period 92 (f.14v supplies "не продержится")
f14_crib	spr.37 f.14	B2	1	72	68	cipher	Н	
f14_crib	spr.37 f.14	B2	1	73	39	cipher	И	
f14_crib	spr.37 f.14	B2	1	74	58	cipher	Ч	
f14_crib	spr.37 f.14	B2	1	75	51	cipher	Е	Bare ink 51 (no crossbar on 1; contrast adjacent crossbarred 27)
f14_crib	spr.37 f.14	B2	1	76	27	cipher	Г	
f14_crib	spr.37 f.14	B2	1	77	72	cipher	О	
f14_crib	spr.37 f.14	B2	1	78	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B2	1	79	68	cipher	Н	
f14_crib	spr.37 f.14	B2	1	80	10	cipher	Е	
f14_crib	spr.37 f.14	B2	1	81	09	cipher	О	
f14_crib	spr.37 f.14	B2	1	82	16	cipher	С	
f14_crib	spr.37 f.14	B2	1	83	25	cipher	Т	
f14_crib	spr.37 f.14	B2	1	84	57	cipher	А	Bare ink 57 (bold horizontal crossbar on 7 = А in ОСТАВИЛ)
f14_crib	spr.37 f.14	B2	1	85	45	cipher	В	
f14_crib	spr.37 f.14	B2	1	86	20	cipher	И	
f14_crib	spr.37 f.14	B2	1	87	05	cipher	Л	
f14_crib	spr.37 f.14	B2	1	88	92	cipher	.	
f14_crib	spr.37 f.14	B3	1	89	19	cipher	В	
f14_crib	spr.37 f.14	B3	1	90	56	cipher	Х	Bare ink 56 (= Х in ВХАРКОВЕ, identical to 56 in СПЕЦИАЛЬНЫХ)
f14_crib	spr.37 f.14	B3	1	91	59	cipher	А	
f14_crib	spr.37 f.14	B3	1	92	49	cipher	Р	
f14_crib	spr.37 f.14	B3	1	93	43	cipher	К	
f14_crib	spr.37 f.14	B3	1	94	72	cipher	О	
f14_crib	spr.37 f.14	B3	1	95	19	cipher	В	
f14_crib	spr.37 f.14	B3	1	96	10	cipher	Е	
f14_crib	spr.37 f.14	B3	1	97	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B3	1	98	59	cipher	А	Sapozhnikov omitted initial Н of НА before 59 (АРАБОТУ; f.14v supplies "на работу")
f14_crib	spr.37 f.14	B3	1	99	49	cipher	Р	
f14_crib	spr.37 f.14	B3	1	100	57	cipher	А	Bare ink 57 (bold horizontal crossbar on 7 = А in РАБОТУ)
f14_crib	spr.37 f.14	B3	1	101	69	cipher	Б	
f14_crib	spr.37 f.14	B3	1	102	09	cipher	О	
f14_crib	spr.37 f.14	B3	1	103	80	cipher	Т	
f14_crib	spr.37 f.14	B3	1	104	85	cipher	У	
f12_target	spr.37 f.12	B1	1	1	15	cipher	Б	
f12_target	spr.37 f.12	B1	1	2	52	cipher	Ы	
f12_target	spr.37 f.12	B1	1	3	38	cipher	Л	
f12_target	spr.37 f.12	B1	1	4	05	cipher	Л	
f12_target	spr.37 f.12	B1	1	5	20	cipher	И	
f12_target	spr.37 f.12	B1	1	6	08	cipher	<SPACE>	
f12_target	spr.37 f.12	B1	1	7	34	cipher	П	
f12_target	spr.37 f.12	B1	1	8	09	cipher	О	
f12_target	spr.37 f.12	B1	1	9	16	cipher	С	
f12_target	spr.37 f.12	B1	1	10	54	cipher	Л	
f12_target	spr.37 f.12	B1	1	11	59	cipher	А	
f12_target	spr.37 f.12	B1	2	12	17	cipher	Н	
f12_target	spr.37 f.12	B1	2	13	08	cipher	<SPACE>	
f12_target	spr.37 f.12	B1	2	14	25	cipher	Т	
f12_target	spr.37 f.12	B1	2	15	22	cipher	О	
f12_target	spr.37 f.12	B1	2	16	19	cipher	В	
f12_target	spr.37 f.12	B1	2	17	92	cipher	.	
f12_target	spr.37 f.12	B1	2	18	47	cipher	С	
f12_target	spr.37 f.12	B1	2	19	72	cipher	О	
f12_target	spr.37 f.12	B1	2	20	80	cipher	Т	
f12_target	spr.37 f.12	B1	2	21	19	cipher	В	
f12_target	spr.37 f.12	B1	2	22	09	cipher	О	
f12_target	spr.37 f.12	B1	2	23	01	cipher	Р	
f12_target	spr.37 f.12	B1	2	24	10	cipher	Е	
f12_target	spr.37 f.12	B1	2	25	17	cipher	Н	
f12_target	spr.37 f.12	B1	2	26	68	cipher	Н	
f12_target	spr.37 f.12	B1	2	27	03	cipher	Ы	03=Ы; final Й of Сотворенный omitted (or short form Сотворенны)
f12_target	spr.37 f.12	B1	2	28	ПО	clear_inline	[CLEAR:ПО]	Inline clear-text Russian preposition ПО on telegraph tape
f12_target	spr.37 f.12	B1	2	29	34	cipher	П	
f12_target	spr.37 f.12	B1	2	30	22	cipher	О	
f12_target	spr.37 f.12	B1	2	31	38	cipher	Л	
f12_target	spr.37 f.12	B1	2	32	72	cipher	О	
f12_target	spr.37 f.12	B1	3	33	25	cipher	Т	Preceded on tape by line-wrap hyphen -,25,92 (continuation of ПОЛОТ.)
f12_target	spr.37 f.12	B1	3	34	92	cipher	.	
f12_target	spr.37 f.12	B1	3	35	30	cipher	М	
f12_target	spr.37 f.12	B1	3	36	13	cipher	А	
f12_target	spr.37 f.12	B1	3	37	68	cipher	Н	
f12_target	spr.37 f.12	B1	3	38	29	cipher	Д	
f12_target	spr.37 f.12	B1	3	39	92	cipher	.	
f12_target	spr.37 f.12	B1	3	40	54	cipher	Л	
f12_target	spr.37 f.12	B1	3	41	44	cipher	Ь	
f12_target	spr.37 f.12	B1	3	42	19	cipher	В	
f12_target	spr.37 f.12	B1	3	43	22	cipher	О	
f12_target	spr.37 f.12	B1	3	44	83	cipher	В	
f12_target	spr.37 f.12	B1	3	45	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	1	1	13	cipher_slip	А	Bare ink crisp 13 (=А); 1-digit slip for 16 or 53 (=С) in СЕЙЧАС
f26_target	spr.38 f.26	B1	1	2	51	cipher	Е	
f26_target	spr.38 f.26	B1	1	3	20	cipher	И	20=И used for Й in СЕЙЧАС (standard telegraph orthography)
f26_target	spr.38 f.26	B1	1	4	58	cipher	Ч	
f26_target	spr.38 f.26	B1	1	5	59	cipher	А	
f26_target	spr.38 f.26	B1	1	6	47	cipher	С	
f26_target	spr.38 f.26	B1	1	7	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	1	8	76	cipher	П	
f26_target	spr.38 f.26	B1	1	9	01	cipher	Р	
f26_target	spr.38 f.26	B1	1	10	09	cipher	О	
f26_target	spr.38 f.26	B1	1	11	63	cipher	И	
f26_target	spr.38 f.26	B1	1	12	90	cipher	С	
f26_target	spr.38 f.26	B1	1	13	21	cipher	Х	
f26_target	spr.38 f.26	B1	1	14	22	cipher	О	
f26_target	spr.38 f.26	B1	1	15	94	cipher	Д	
f26_target	spr.38 f.26	B1	1	16	79	cipher	И	
f26_target	spr.38 f.26	B1	1	17	25	cipher	Т	
f26_target	spr.38 f.26	B1	1	18	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	1	19	97	cipher	П	
f26_target	spr.38 f.26	B1	1	20	10	cipher	Е	
f26_target	spr.38 f.26	B1	1	21	82	cipher	Р	
f26_target	spr.38 f.26	B1	2	22	637,01	garble_unmapped	[637,01]	Raw Hughes cluster 637,01 for Е/И + Г(27) + Р(01) in ПЕРЕГРУППИРОВКА; И also omitted between 65(П) and 82(Р)
f26_target	spr.38 f.26	B1	2	23	85	cipher	У	
f26_target	spr.38 f.26	B1	2	24	34	cipher	П	
f26_target	spr.38 f.26	B1	2	25	65	cipher	П	
f26_target	spr.38 f.26	B1	2	26	82	cipher	Р	
f26_target	spr.38 f.26	B1	2	27	09	cipher	О	
f26_target	spr.38 f.26	B1	2	28	19	cipher	В	
f26_target	spr.38 f.26	B1	2	29	18	cipher	К	
f26_target	spr.38 f.26	B1	2	30	89	cipher	А	Contemporary clerk pen slash after 89
f26_target	spr.38 f.26	B1	2	31	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	2	32	29	cipher	Д	
f26_target	spr.38 f.26	B1	2	33	79	cipher	И	
f26_target	spr.38 f.26	B1	2	34	83	cipher	В	
f26_target	spr.38 f.26	B1	2	35	39	cipher	И	
f26_target	spr.38 f.26	B1	2	36	100	garble_unmapped	[100]	Raw 3-digit token 100 for З(00) + omitted И in ДИВИЗИЙ
f26_target	spr.38 f.26	B1	2	37	67	cipher	Й	Contemporary clerk pen slash after 67
f26_target	spr.38 f.26	B1	2	38	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	2	39	17	cipher	Н	
f26_target	spr.38 f.26	B1	2	40	13	cipher	А	
f26_target	spr.38 f.26	B1	2	41	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	3	42	15	cipher	Б	
f26_target	spr.38 f.26	B1	3	43	09	cipher	О	
f26_target	spr.38 f.26	B1	3	44	10	cipher	Е	
f26_target	spr.38 f.26	B1	3	45	83	cipher	В	
f26_target	spr.38 f.26	B1	3	46	52	cipher	Ы	
f26_target	spr.38 f.26	B1	3	47	21	cipher	Х	Contemporary clerk pen slash after 21
f26_target	spr.38 f.26	B1	3	48	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	3	49	31	cipher	У	
f26_target	spr.38 f.26	B1	3	50	23	cipher	Ч	
f26_target	spr.38 f.26	B1	3	51	59	cipher	А	
f26_target	spr.38 f.26	B1	3	52	90	cipher	С	
f26_target	spr.38 f.26	B1	3	53	25	cipher	Т	
f26_target	spr.38 f.26	B1	3	54	43	cipher	К	
f26_target	spr.38 f.26	B1	3	55	89	cipher	А	
f26_target	spr.38 f.26	B1	3	56	59	cipher_slip	А	Bare ink crisp 59 (=А); 1-digit 6->9 slip for 56 (=Х) in УЧАСТКАХ; clerk pen slash after 59
f26_target	spr.38 f.26	B1	3	57	92	cipher	.	
f26_target	spr.38 f.26	B1	3	58	19	cipher	В	Contemporary clerk pen slash after 19
f26_target	spr.38 f.26	B1	3	59	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	3	60	00	cipher	З	
f26_target	spr.38 f.26	B1	3	61	10	cipher	Е	
f26_target	spr.38 f.26	B1	3	62	01	cipher	Р	
f26_target	spr.38 f.26	B1	3	63	17	cipher	Н	
f26_target	spr.38 f.26	B1	4	64	09	cipher	О	
f26_target	spr.38 f.26	B1	4	65	93	cipher_slip	Ш	Bare ink crisp 93 (=Ш); 1-digit adjacent-digit 8->9 Hughes slip for 83 (=В) in ЗЕРНОВО
f26_target	spr.38 f.26	B1	4	66	22	cipher	О	Contemporary clerk pen slash after 22
f26_target	spr.38 f.26	B1	4	67	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	4	68	97	cipher	П	
f26_target	spr.38 f.26	B1	4	69	10	cipher	Е	
f26_target	spr.38 f.26	B1	4	70	49	cipher	Р	
f26_target	spr.38 f.26	B1	4	71	66	cipher	Е	
f26_target	spr.38 f.26	B1	4	72	56	cipher	Х	
f26_target	spr.38 f.26	B1	4	73	72	cipher	О	
f26_target	spr.38 f.26	B1	4	74	29	cipher	Д	
f26_target	spr.38 f.26	B1	4	75	39	cipher	И	
f26_target	spr.38 f.26	B1	4	76	25	cipher	Т	Contemporary clerk pen slash after 25
f26_target	spr.38 f.26	B1	4	77	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	4	78	50	cipher	Ш	
f26_target	spr.38 f.26	B1	4	79	80	cipher	Т	
f26_target	spr.38 f.26	B1	4	80	13	cipher	А	
f26_target	spr.38 f.26	B1	4	81	15	cipher	Б	
f26_target	spr.38 f.26	B1	4	82	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	4	83	A5	garble_unmapped	[A5]	Garbled Hughes letter-shift token A5 (clerk underlined 08 A5 55); historically 46th Division per spr.38 f.23, f.25, f.28
f26_target	spr.38 f.26	B1	4	84	55	garble_unmapped	[55]	Unused code 55 paired with A5 (clerk pen slash after 55); historically 46th Division per spr.38 f.23, f.25, f.28
f26_target	spr.38 f.26	B1	5	85	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	5	86	29	cipher	Д	
f26_target	spr.38 f.26	B1	5	87	20	cipher	И	
f26_target	spr.38 f.26	B1	5	88	19	cipher	В	
f26_target	spr.38 f.26	B1	5	89	63	cipher	И	
f26_target	spr.38 f.26	B1	5	90	00	cipher	З	
f26_target	spr.38 f.26	B1	5	91	39	cipher	И	
f26_target	spr.38 f.26	B1	5	92	79	cipher	И	
f26_target	spr.38 f.26	B1	5	93	07	cipher	,	
f26_target	spr.38 f.26	B1	5	94	13	cipher	А	
f26_target	spr.38 f.26	B1	5	95	08	cipher	<SPACE>	Contemporary clerk pen slash through 08
f26_target	spr.38 f.26	B1	5	96	93	cipher	Ш	93=Ш in ШТАБ (homophone rotation from L4 50 80 13 15 -> 93 80 41 96)
f26_target	spr.38 f.26	B1	5	97	80	cipher	Т	
f26_target	spr.38 f.26	B1	5	98	41	cipher	А	
f26_target	spr.38 f.26	B1	5	99	96	cipher	Б	96=Б in ШТАБ; contemporary clerk drew word-boundary pen slash between 96 and 3
f26_target	spr.38 f.26	B1	5	100	3	garble_unmapped	[3]	Truncated/garbled token 3 after clerk slash; with 0-65 historically 57th Division per spr.38 f.23 and f.25
f26_target	spr.38 f.26	B1	5	101	0-65	garble_unmapped	[0-65]	Raw tape 0-65 (worn right wall of 0 resembles C across tape); historically 57th Division per spr.38 f.23 and f.25
f26_target	spr.38 f.26	B1	5	102	09	cipher	О	
f26_target	spr.38 f.26	B1	5	103	80	cipher	Т	
f26_target	spr.38 f.26	B1	5	104	16	cipher	С	
f26_target	spr.38 f.26	B1	5	105	24	cipher	Ю	
f26_target	spr.38 f.26	B1	6	106	29	cipher	Д	
f26_target	spr.38 f.26	B1	6	107	89	cipher	А	
f26_target	spr.38 f.26	B1	6	108	08	cipher	<SPACE>	Contemporary clerk pen slash after 08
f26_target	spr.38 f.26	B1	6	109	85	cipher	У	
f26_target	spr.38 f.26	B1	6	110	21	cipher	Х	
f26_target	spr.38 f.26	B1	6	111	72	cipher	О	
f26_target	spr.38 f.26	B1	6	112	94	cipher	Д	
f26_target	spr.38 f.26	B1	6	113	79	cipher	И	
f26_target	spr.38 f.26	B1	6	114	25	cipher	Т	
f26_target	spr.38 f.26	B1	6	115	92	cipher	.	Contemporary clerk pen slash after 92
f26_target	spr.38 f.26	B1	6	116	12	cipher	Я	
f26_target	spr.38 f.26	B1	6	117	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	6	118	22	cipher	О	
f26_target	spr.38 f.26	B1	6	119	90	cipher	С	
f26_target	spr.38 f.26	B1	6	120	80	cipher	Т	
f26_target	spr.38 f.26	B1	6	121	59	cipher	А	
f26_target	spr.38 f.26	B1	6	122	24	cipher	Ю	
f26_target	spr.38 f.26	B1	6	123	16	cipher	С	
f26_target	spr.38 f.26	B1	6	124	44	cipher	Ь	Contemporary clerk pen slash after 44
f26_target	spr.38 f.26	B1	6	125	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	6	126	11	cipher	З	
f26_target	spr.38 f.26	B1	7	127	29	cipher	Д	
f26_target	spr.38 f.26	B1	7	128	66	cipher	Е	
f26_target	spr.38 f.26	B1	7	129	47	cipher	С	
f26_target	spr.38 f.26	B1	7	130	75	cipher	Ь	
f26_target	spr.38 f.26	B1	7	131	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	7	132	76	cipher	П	
f26_target	spr.38 f.26	B1	7	133	01	cipher	Р	Bare ink comma-delimited 01,20, (part of 76 01 20 = ПРИ)
f26_target	spr.38 f.26	B1	7	134	20	cipher	И	Bare ink comma-delimited 01,20, (part of 76 01 20 = ПРИ)
f26_target	spr.38 f.26	B1	7	135	701,20,	garble_unmapped	[701,20,]	Garbled Hughes repeat 701,20, echoing preceding 76 01,20, (missing 6 and space)
f26_target	spr.38 f.26	B1	7	136	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	7	137	61	cipher	Д	
f26_target	spr.38 f.26	B1	7	138	38	cipher_slip	Л	Bare ink crisp 38 (=Л); 1-digit adjacent-digit 9->8 Hughes slip for 39 (=И) in ДИВИЗИИ
f26_target	spr.38 f.26	B1	7	139	8	garble_unmapped	[8]	Single digit 8; truncated 83 (=В) in ДИВИЗИИ
f26_target	spr.38 f.26	B1	7	140	79	cipher	И	
f26_target	spr.38 f.26	B1	7	141	70	cipher	З	
f26_target	spr.38 f.26	B1	7	142	63	cipher	И	
f26_target	spr.38 f.26	B1	7	143	39	cipher	И	
f26_target	spr.38 f.26	B1	7	144	92	cipher	.	
"""

EXPECTED_RAW_DECODES = {
    "f14_crib_block1": "ОСТАВЛЕНИЕ СПЕЦИАЛЬНЫХ ГАЗЕТЧИКОВ.предлагаемЧЕМ СКОРЕЕ,ИБОКУРСДОЛГО НЕПРОДЕРЖИТ.",
    "f14_crib_block2": "НИЧЕГО НЕОСТАВИЛ.",
    "f14_crib_block3": "ВХАРКОВЕ АРАБОТУ",
    "f12_target": "БЫЛЛИ ПОСЛАН ТОВ.СОТВОРЕННЫ [ПО] ПОЛОТ.МАНД.ЛЬВОВ ",
    "f26_target": "АЕИЧАС ПРОИСХОДИТ ПЕР[637,01]УППРОВКА ДИВИ[100]Й НА БОЕВЫХ УЧАСТКАА.В ЗЕРНОШО ПЕРЕХОДИТ ШТАБ [A5][55] ДИВИЗИИ,А ШТАБ[3][0-65]ОТСЮДА УХОДИТ.Я ОСТАЮСЬ ЗДЕСЬ ПРИ[701,20,] ДЛ[8]ИЗИИ.",
}

STD_RU_BIGRAMS = frozenset(['АВ', 'АД', 'АЗ', 'АК', 'АЛ', 'АМ', 'АН', 'АП', 'АР', 'АС', 'АТ', 'АЯ', 'БА', 'БЕ', 'БО', 'ВА', 'ВЕ', 'ВИ', 'ВЛ', 'ВН', 'ВО', 'ГА', 'ГЕ', 'ГО', 'ГР', 'ДА', 'ДЕ', 'ДИ', 'ДЛ', 'ДН', 'ДО', 'ДС', 'ЕВ', 'ЕГ', 'ЕД', 'ЕЗ', 'ЕЙ', 'ЕК', 'ЕЛ', 'ЕМ', 'ЕН', 'ЕП', 'ЕР', 'ЕС', 'ЕТ', 'ЗА', 'ЗД', 'ЗЕ', 'ЗИ', 'ЗО', 'ИВ', 'ИД', 'ИЕ', 'ИЗ', 'ИИ', 'ИК', 'ИЛ', 'ИМ', 'ИН', 'ИП', 'ИР', 'ИС', 'ИТ', 'ИХ', 'ИЯ', 'КА', 'КЕ', 'КИ', 'КО', 'КР', 'ЛА', 'ЛЕ', 'ЛИ', 'ЛЛ', 'ЛН', 'ЛО', 'ЛЬ', 'МА', 'МЕ', 'МИ', 'МН', 'МО', 'НА', 'НЕ', 'НИ', 'НН', 'НО', 'НЬ', 'ОВ', 'ОГ', 'ОД', 'ОЕ', 'ОЗ', 'ОЙ', 'ОК', 'ОЛ', 'ОМ', 'ОН', 'ОП', 'ОР', 'ОС', 'ОТ', 'ПА', 'ПЕ', 'ПИ', 'ПЛ', 'ПО', 'ПП', 'ПР', 'РА', 'РЕ', 'РИ', 'РН', 'РО', 'СА', 'СД', 'СЕ', 'СИ', 'СК', 'СЛ', 'СН', 'СО', 'СС', 'СТ', 'СЬ', 'ТА', 'ТЕ', 'ТИ', 'ТК', 'ТН', 'ТО', 'ТР', 'ТС', 'ТТ', 'ТЬ', 'УЮ', 'ХА', 'ХО', 'ЧА', 'ЧЕ', 'ЧИ', 'ЧС', 'ЧТ', 'ЫЙ', 'ЫХ'])


def read_bytes(path: str) -> bytes:
    with open(path, "rb") as fh:
        return fh.read()


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_text_hygiene(name: str, raw: bytes) -> None:
    if b"\r" in raw:
        raise AssertionError(f"{name}: contains CR (must be pure LF)")
    text = raw.decode("utf-8")
    for idx, ch in enumerate(text):
        o = ord(ch)
        if o < 32 and ch not in ("\t", "\n"):
            raise AssertionError(f"{name}: ASCII control char 0x{o:02x} at offset {idx}")
        if o == 127:
            raise AssertionError(f"{name}: DEL char 0x7f at offset {idx}")


def parse_tsv(tsv_text: str):
    lines = tsv_text.splitlines()
    header = lines[0].split("\t")
    rows = []
    for ln in lines[1:]:
        parts = ln.split("\t")
        if len(parts) != len(header):
            raise AssertionError(f"TSV column mismatch: expected {len(header)}, got {len(parts)}")
        rows.append(dict(zip(header, parts)))
    return rows


def decode_char(val: str) -> str:
    return " " if val == "<SPACE>" else val


def run_mc(kmap, streams, seed=13094, n_trials=10000):
    codes = sorted(kmap.keys())
    vals = [kmap[c] for c in codes]

    def score(mp):
        hits = 0
        tot = 0
        for st in streams:
            for a, b in zip(st, st[1:]):
                if a in mp and b in mp:
                    va, vb = mp[a], mp[b]
                    if len(va) == 1 and len(vb) == 1 and "А" <= va <= "Я" and "А" <= vb <= "Я":
                        tot += 1
                        if (va + vb) in STD_RU_BIGRAMS:
                            hits += 1
        return hits, tot

    obs_h, obs_t = score(kmap)
    obs_r = obs_h / obs_t
    rng = random.Random(seed)
    nulls = []
    ge = 0
    for _ in range(n_trials):
        perm = vals[:]
        rng.shuffle(perm)
        pm = dict(zip(codes, perm))
        h, t = score(pm)
        r = h / t if t else 0.0
        nulls.append(r)
        if r >= obs_r:
            ge += 1
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (obs_r - mu) / sd
    return obs_h, obs_t, obs_r, mu, sd, z, ge


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    here = os.path.dirname(os.path.abspath(__file__))
    key_path = os.path.join(here, "key.tsv")
    tok_path = os.path.join(here, "tokens.tsv")
    json_path = os.path.join(here, "cat13094_verified.json")
    issue_path = os.path.join(here, "ISSUE_DRAFT_cat13094.md")
    report_path = os.path.join(here, "REPORT_cat13094.md")
    license_path = os.path.join(here, "LICENSE")

    in_place = all(os.path.isfile(p) for p in (key_path, tok_path, json_path, issue_path))
    mode = "in-place" if in_place else "standalone"

    emb_key_bytes = EMBEDDED_KEY_TSV.encode("utf-8")
    emb_tok_bytes = EMBEDDED_TOKENS_TSV.encode("utf-8")
    check_text_hygiene("embedded:key.tsv", emb_key_bytes)
    check_text_hygiene("embedded:tokens.tsv", emb_tok_bytes)

    if in_place:
        for fname in ("key.tsv", "tokens.tsv", "cat13094_verified.json",
                      "ISSUE_DRAFT_cat13094.md", "REPORT_cat13094.md",
                      "verify_cat13094.py", "LICENSE"):
            fpath = os.path.join(here, fname)
            if os.path.isfile(fpath):
                check_text_hygiene(fname, read_bytes(fpath))

        disk_key = read_bytes(key_path)
        disk_tok = read_bytes(tok_path)
        if disk_key != emb_key_bytes:
            raise AssertionError("key.tsv differs from embedded canonical KEY_TSV")
        if disk_tok != emb_tok_bytes:
            raise AssertionError("tokens.tsv differs from embedded canonical TOKENS_TSV")

        # Assert byte-identical inline <details> TSV blocks in ISSUE_DRAFT_cat13094.md
        issue_txt = read_text(issue_path)
        tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_txt, flags=re.DOTALL)
        if len(tsv_blocks) < 2:
            raise AssertionError(f"Expected >=2 inline ```tsv blocks in ISSUE_DRAFT, found {len(tsv_blocks)}")
        if (tsv_blocks[0] + "\n").encode("utf-8") != disk_key:
            raise AssertionError("Inline key.tsv block in ISSUE_DRAFT_cat13094.md is not byte-identical to key.tsv")
        if (tsv_blocks[1] + "\n").encode("utf-8") != disk_tok:
            raise AssertionError("Inline tokens.tsv block in ISSUE_DRAFT_cat13094.md is not byte-identical to tokens.tsv")

        key_tsv_text = disk_key.decode("utf-8")
        tok_tsv_text = disk_tok.decode("utf-8")
    else:
        key_tsv_text = EMBEDDED_KEY_TSV
        tok_tsv_text = EMBEDDED_TOKENS_TSV

    key_rows = parse_tsv(key_tsv_text)
    tok_rows = parse_tsv(tok_tsv_text)

    # 1. Verify determinism (no duplicate codes)
    key_map = {}
    key_scope = {}
    for row in key_rows:
        c = row["code"]
        if c in key_map:
            raise AssertionError(f"Duplicate code in key.tsv: {c}")
        key_map[c] = decode_char(row["value"])
        key_scope[c] = row["scope"]

    # 2. Verify token counts & key-table frequency parity
    c_f14 = Counter()
    c_f12 = Counter()
    c_f26 = Counter()
    c_f26_nonslip = Counter()
    for row in tok_rows:
        did = row["doc_id"]
        raw = row["raw_ink"]
        tcls = row["token_class"]
        if tcls == "clear_inline":
            continue
        if did == "f14_crib":
            c_f14[raw] += 1
        elif did == "f12_target":
            c_f12[raw] += 1
        elif did == "f26_target":
            c_f26[raw] += 1
            if tcls == "cipher":
                c_f26_nonslip[raw] += 1

    c_tgt = c_f12 + c_f26
    c_tgt_sem = c_f12 + c_f26_nonslip
    c_all = c_f14 + c_tgt

    active_codes = []
    crib_only_codes = []
    for row in key_rows:
        c = row["code"]
        assert int(row["f14_count"]) == c_f14[c], f"f14_count mismatch for {c}"
        assert int(row["f12_count"]) == c_f12[c], f"f12_count mismatch for {c}"
        assert int(row["f26_count"]) == c_f26[c], f"f26_count mismatch for {c}"
        assert int(row["target_count"]) == c_tgt[c], f"target_count mismatch for {c}"
        assert int(row["total_count"]) == c_all[c], f"total_count mismatch for {c}"
        assert c_all[c] >= 1, f"Zero-occurrence entry in key.tsv: {c}"
        if row["scope"] == "active_target":
            assert c_tgt[c] >= 1, f"Zero-occurrence active_target entry: {c}"
            active_codes.append(c)
        elif row["scope"] == "crib_only_f14":
            assert c_tgt[c] == 0 and c_f14[c] >= 1, f"Misclassified crib_only_f14 entry: {c}"
            crib_only_codes.append(c)
        else:
            raise AssertionError(f"Unknown scope: {row['scope']}")

    assert len(key_rows) == 75
    assert len(active_codes) == 62
    assert len(crib_only_codes) == 13
    active_ge2_raw = sum(1 for c in active_codes if c_tgt[c] >= 2)
    active_1x_raw = sum(1 for c in active_codes if c_tgt[c] == 1)
    active_ge2_sem = sum(1 for c in active_codes if c_tgt_sem[c] >= 2)
    active_1x_sem = sum(1 for c in active_codes if c_tgt_sem[c] == 1)
    assert (active_ge2_raw, active_1x_raw) == (40, 22)
    assert (active_ge2_sem, active_1x_sem) == (39, 23)

    # 3. Reconstruct raw unedited decodes directly from tokens.tsv + key.tsv
    def decode_doc(did, blk=None):
        out = []
        for row in tok_rows:
            if row["doc_id"] != did:
                continue
            if blk is not None and row["block"] != blk:
                continue
            tcls = row["token_class"]
            raw = row["raw_ink"]
            if tcls == "clear_inline":
                out.append(f" [{raw}] ")
            elif raw in key_map:
                out.append(key_map[raw])
            else:
                out.append(f"[{raw}]")
        return "".join(out)

    got_decodes = {
        "f14_crib_block1": decode_doc("f14_crib", "B1"),
        "f14_crib_block2": decode_doc("f14_crib", "B2"),
        "f14_crib_block3": decode_doc("f14_crib", "B3"),
        "f12_target": decode_doc("f12_target"),
        "f26_target": decode_doc("f26_target"),
    }
    for k, exp in EXPECTED_RAW_DECODES.items():
        if got_decodes[k] != exp:
            raise AssertionError(f"Decode mismatch for {k}:\n  got: {got_decodes[k]}\n  exp: {exp}")

    # 4. Out-of-sample crib transfer + Monte Carlo validation
    crib_key = {c: key_map[c] for c in key_map if c_f14[c] >= 1}
    active_key = {c: key_map[c] for c in active_codes}
    f12_toks = [r["raw_ink"] for r in tok_rows if r["doc_id"] == "f12_target" and r["token_class"] != "clear_inline"]
    f26_toks = [r["raw_ink"] for r in tok_rows if r["doc_id"] == "f26_target"]
    streams = [f12_toks[:27], f12_toks[27:], f26_toks]

    oos_f12_hits = sum(1 for t in f12_toks if t in crib_key)
    oos_f26_hits = sum(1 for t in f26_toks if t in crib_key)
    assert (oos_f12_hits, len(f12_toks)) == (33, 44)
    assert (oos_f26_hits, len(f26_toks)) == (88, 144)

    oos_h, oos_t, oos_r, oos_mu, oos_sd, oos_z, oos_ge = run_mc(crib_key, streams, seed=13094, n_trials=10000)
    act_h, act_t, act_r, act_mu, act_sd, act_z, act_ge = run_mc(active_key, streams, seed=13094, n_trials=10000)
    assert oos_ge == 0 and oos_z > 4.5
    assert act_ge == 0 and act_z > 7.5

    # 5. In-place JSON parity check
    if in_place:
        meta = json.loads(read_text(json_path))
        assert meta["catalogue_id"] == 13094
        assert meta["artifact_sha256"]["key.tsv"] == sha256_bytes(emb_key_bytes)
        assert meta["artifact_sha256"]["tokens.tsv"] == sha256_bytes(emb_tok_bytes)
        assert meta["raw_unedited_decodes"] == got_decodes
        assert meta["validation"]["out_of_sample_crib_transfer"]["monte_carlo_bigram_test"]["z_score"] == round(oos_z, 2)
        assert meta["validation"]["active_key_monte_carlo_bigram_test"]["z_score"] == round(act_z, 2)

    print(f"[OK] Cat #13094 verification passed ({mode} mode)")
    print(f"  Key table: 75 total = 62 active_target (40 >=2x + 22 1x raw; 39 >=2x + 23 1x non-slip) + 13 crib_only_f14")
    print(f"  Tokens:    f.14 crib=104/104, f.12 target=44/44, f.26 target=136/144 mapped (8 Hughes garbles raw)")
    print(f"  OOS crib->target: 121/188 (64.4%); MC bigram {oos_h}/{oos_t} ({100*oos_r:.1f}% vs {100*oos_mu:.1f}%+-{100*oos_sd:.1f}%, z={oos_z:+.2f}, ge={oos_ge}/10000)")
    print(f"  Active-key MC:    {act_h}/{act_t} ({100*act_r:.1f}% vs {100*act_mu:.1f}%+-{100*act_sd:.1f}%, z={act_z:+.2f}, ge={act_ge}/10000)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
