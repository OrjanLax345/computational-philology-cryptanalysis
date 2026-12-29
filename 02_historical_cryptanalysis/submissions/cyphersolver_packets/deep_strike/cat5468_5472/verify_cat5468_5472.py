#!/usr/bin/env python3
"""Standalone read-only stdlib verifier for Cat #5468-#5472 (bunkerhill1899).

MIT License: Copyright (c) 2026 Vincent Johansson, assisted by Google Gemini (via Google Antigravity).
Passes `python -W error -B` both in-place and when copied to an empty temp directory.
"""
from __future__ import annotations

import csv
import io
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

EMBEDDED_KEY_TSV = "code\tprinted_word\tcode_no\tbook_page\tpdf_page\tvalue\tsystem\tevidence_tier\toccurrences\tcat_ids\tsource\nabash\t-\tBHS_PRIV\t-\t-\tBeale\tbhs_private_addenda\tperiod_witnessed\t3\t5469,5470\tAbsent from McNeill 1895 p. 1; pencilled 'Beale' above 1st Abash on bunkerhill92 (#5469) and decoded 'Beale' x2 on bunkerhill93\naniaga\tAniaga\t02303\t39\t61\tAppeal to\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 39 (PDF p. 61), code 02303; page image visually verified\nannatestic\t-\tBHS_PRIV\t-\t-\tCarlin\tbhs_private_addenda\tbi_alphabetical_contextual\t1\t5468\tAbsent from McNeill 1895 pp. 32/35/40; contextually Mike Carlin (bunkerhill80/81/88); fits bi-alphabetical slot Alexander(Bradley)<Annatestic(Carlin)<Balac(Empire State); unglossed (strict bar=HOLE)\nanotar\tAnotar\t02417\t41\t63\tApplication\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 41 (PDF p. 63), code 02417; page image visually verified\natlantico\tAtlantico\t04024\t68\t90\tI have reason to believe\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 68 (PDF p. 90), code 04024; page image visually verified\nbalac\t-\tBHS_PRIV\t-\t-\tEmpire State-Idaho M. & D. Co.\tbhs_private_addenda\tperiod_witnessed\t2\t5471\tAbsent from McNeill 1895 p. 83; explicitly glossed 'Empire State-Idaho M. & D. Co.' / 'Empire State' on bunkerhill13\nbolsear\tBolsear\t06955\t117\t139\tHave communicated with\tmcneill1895\tperiod_witnessed\t1\t5468\tMcNeill 1895 (NY: American Code Co.), p. 117 (PDF p. 139), code 06955; page image visually verified\ncheppia\tCheppia\t10192\t171\t193\tHave been destroyed by\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 171 (PDF p. 193), code 10192; page image visually verified\nconsolations\t-\tBHS_PRIV\t-\t-\tHeyburn\tbhs_private_addenda\tbi_alphabetical_contextual\t2\t5470\tAbsent from McNeill 1895 p. 197; contextually W. B. Heyburn (bunkerhill94/106 + bh97 marginalia); fits bi-alphabetical slot Caleb(Governor)<Consolations(Heyburn)<Debir(Last Chance); unglossed (strict bar=HOLE)\ncrotalos\tCrotalos\t12647\t213\t235\tEstimated at about\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 213 (PDF p. 235), code 12647; page image visually verified\ndebir\t-\tBHS_PRIV\t-\t-\tLast Chance Mining Co.\tbhs_private_addenda\tperiod_witnessed\t1\t5468\tAbsent from McNeill 1895 p. 223; purple-pencil repair above 'billor' on bunkerhill72 (#5468); glossed 'Last Chance Mining Co' on bunkerhill122\ndecolleter\tDecolleter\t13381\t225\t247\tDynamite explosion\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 225 (PDF p. 247), code 13381; visually verified; confirmed verbatim on bunkerhill268\ndesposajas\tDesposajas\t14442\t243\t265\tFlume(s)\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 243 (PDF p. 265), code 14442; visually verified (cf. desposajai='flumes(?)' on bunkerhill13)\ndumah\t-\tBHS_PRIV\t-\t-\tMcBride\tbhs_private_addenda\tbi_alphabetical_contextual\t2\t5470\tAbsent from McNeill 1895 pp. 269-270; contextually John R. McBride (bunkerhill94/106 + bh97 marginalia); fits bi-alphabetical slot Dimon(Lindley)<Dumah(MacBride/McBride)<Edna(MacDonald); unglossed (strict bar=HOLE)\nedizione\tEdizione\t16317\t274\t296\tHas not been heard of since\tmcneill1895\tperiod_witnessed\t1\t5469\tMcNeill 1895 (NY: American Code Co.), p. 274 (PDF p. 296), code 16317; visually verified; confirmed on bunkerhill93\nedward\t-\tBHS_PRIV\t-\t-\tMiles\tbhs_private_addenda\tbi_alphabetical_contextual\t1\t5470\tAbsent from McNeill 1895 p. 274; contextually Miles claim patent application (bunkerhill58/94/106); fits bi-alphabetical slot Edna(MacDonald)<Edward(Miles)<Frank(P.D.); unglossed (strict bar=HOLE)\nerector\tErector\t18104\t304\t326\tInsurance policy\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 304 (PDF p. 326), code 18104; page image visually verified\nereigniss\tEreigniss\t18107\t304\t326\tCovered by insurance\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 304 (PDF p. 326), code 18107; page image visually verified\nerkundigen\tErkundigen\t18175\t305\t327\tInterest(s)\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 305 (PDF p. 327), code 18175; visually verified; confirmed by 'remaining interests' in bunkerhill284\nescaparate\tEscaparate\t18391\t309\t331\tTo investigate\tmcneill1895\tperiod_witnessed\t1\t5469\tMcNeill 1895 (NY: American Code Co.), p. 309 (PDF p. 331), code 18391; visually verified; confirmed on bunkerhill93\nestimateur\tEstimateur\t18905\t317\t339\tTo keep\tmcneill1895\tperiod_witnessed\t1\t5468\tMcNeill 1895 (NY: American Code Co.), p. 317 (PDF p. 339), code 18905; page image visually verified\neventaire\tEventaire\t19152\t322\t344\tLand\tmcneill1895\tperiod_witnessed\t2\t5471\tMcNeill 1895 (NY: American Code Co.), p. 322 (PDF p. 344), code 19152; page image visually verified\nfoliculo\tFoliculo\t20809\t349\t371\tTo be made\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 349 (PDF p. 371), code 20809; page image visually verified\nfriritus\tFriritus\t21352\t359\t381\tMay be able to\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 359 (PDF p. 381), code 21352; page image visually verified\nhannibal\t-\tBHS_PRIV\t-\t-\tShoshone\tbhs_private_addenda\tbi_alphabetical_contextual\t1\t5470\tAbsent from McNeill 1895 p. 397; Shoshone claim (bunkerhill94/106); ordered before Judah=Summit by glossed anchors Frank(P.D.)<Hannibal(Shoshone)<Hodius(Sinclair, bh14)<Hubert(Spokane, bh14)<Judah(Summit)<Justin(Sweeny, bh122); unglossed (strict bar=HOLE)\nhauteur\tHauteur\t23927\t399\t421\tTo notify\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 399 (PDF p. 421), code 23927; page image visually verified\nhazabra\tHazabra\t23938\t400\t422\tLast November\tmcneill1895\tperiod_witnessed\t1\t5469\tMcNeill 1895 (NY: American Code Co.), p. 400 (PDF p. 422), code 23938; visually verified; confirmed on bunkerhill93\nhuftbein\tHuftbein\t24580\t410\t432\tOmitted\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 410 (PDF p. 432), code 24580; page image visually verified\njudah\t-\tBHS_PRIV\t-\t-\tSummit\tbhs_private_addenda\tbi_alphabetical_contextual\t1\t5470\tAbsent from McNeill 1895 p. 441; Summit claim ('Shoshone and Summit', bunkerhill106); ordered after Hannibal=Shoshone by glossed anchors Hodius(Sinclair, bh14)<Hubert(Spokane, bh14)<Judah(Summit)<Justin(Sweeny, bh122); unglossed (strict bar=HOLE)\nlendinella\tLendinella\t27424\t457\t479\tPreparing for (to)\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 457 (PDF p. 479), code 27424; page image visually verified\nleniendus\tLeniendus\t27433\t457\t479\tAt present\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 457 (PDF p. 479), code 27433; page image visually verified\nleticoso\tLeticoso\t27499\t459\t481\tIn order to prevent\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 459 (PDF p. 481), code 27499; page image visually verified\nlilietum\tLilietum\t27656\t461\t483\tIt is very probable\tmcneill1895\tperiod_witnessed\t1\t5468\tMcNeill 1895 (NY: American Code Co.), p. 461 (PDF p. 483), code 27656; page image visually verified\nloquentia\tLoquentia\t27925\t466\t488\tProperty(ies)\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 466 (PDF p. 488), code 27925; page image visually verified\nmaimonetes\tMaimonetes\t28327\t473\t495\tProtest(s)\tmcneill1895\tperiod_witnessed\t1\t5469\tMcNeill 1895 (NY: American Code Co.), p. 473 (PDF p. 495), code 28327; visually verified; confirmed by 'Protest' on bunkerhill93\npasteboard\tPasteboard\t33131\t553\t575\tSell\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 553 (PDF p. 575), code 33131; page image visually verified\npasticcio\tPasticcio\t33134\t553\t575\tWill not sell\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 553 (PDF p. 575), code 33134; page image visually verified\npercurrens\tPercurrens\t33630\t561\t583\tIs set in\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 561 (PDF p. 583), code 33630; page image visually verified\npindaresco\tPindaresco\t34368\t574\t596\tShowing\tmcneill1895\tperiod_witnessed\t2\t5470\tMcNeill 1895 (NY: American Code Co.), p. 574 (PDF p. 596), code 34368; page image visually verified\nreviewed\tReviewed\t38242\t639\t661\tWill telegraph again as soon as possible as to\tmcneill1895\tperiod_witnessed\t1\t5469\tMcNeill 1895 (NY: American Code Co.), p. 639 (PDF p. 661), code 38242; visually verified; confirmed on bunkerhill93\nsaponify\tSaponify\t39597\t662\t684\tTouch\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 662 (PDF p. 684), code 39597; page image visually verified\nsarcoderm\tSarcoderm\t39629\t662\t684\tTrace(s)\tmcneill1895\tperiod_witnessed\t1\t5468\tMcNeill 1895 (NY: American Code Co.), p. 662 (PDF p. 684), code 39629; page image visually verified\nsquelette\tSquelette\t42510\t710\t732\tWant(s)\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 710 (PDF p. 732), code 42510; page image visually verified\nstorlomia\tStorlomia\t42865\t716\t738\tWater rights\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 716 (PDF p. 738), code 42865; page image visually verified\nsublapsus\tSublapsus\t43176\t722\t744\tWent to\tmcneill1895\tperiod_witnessed\t1\t5469\tMcNeill 1895 (NY: American Code Co.), p. 722 (PDF p. 744), code 43176; visually verified; confirmed on bunkerhill93\nsupersero\tSupersero\t43497\t727\t749\tI (we) will\tmcneill1895\tperiod_witnessed\t1\t5472\tMcNeill 1895 (NY: American Code Co.), p. 727 (PDF p. 749), code 43497; page image visually verified\nsupineness\tSupineness\t43505\t727\t749\tWill be\tmcneill1895\tperiod_witnessed\t1\t5468\tMcNeill 1895 (NY: American Code Co.), p. 727 (PDF p. 749), code 43505; page image visually verified\ntaffeta\tTaffeta\t43863\t733\t755\tWood\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), p. 733 (PDF p. 755), code 43863; page image visually verified\ntechado\tTechado\t44163\t738\t760\tDo you still think it is worth while\tmcneill1895\tperiod_witnessed\t1\t5468\tMcNeill 1895 (NY: American Code Co.), p. 738 (PDF p. 760), code 44163; page image visually verified\ntenasmone\tTenasmone\t44257\t740\t762\tWrite fully to — and inform him of all particulars\tmcneill1895\tperiod_witnessed\t1\t5470\tMcNeill 1895 (NY: American Code Co.), p. 740 (PDF p. 762), code 44257; page image visually verified\nunbutton\tUnbutton\tTABLE_NUM\t756\t778\t6,000\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), Numbers table p. 756 (PDF p. 778), Unbutton=6,000; page image visually verified\nvermifugal\tVermifugal\tTABLE_USD\t767\t789\t$10,000\tmcneill1895\tperiod_witnessed\t1\t5471\tMcNeill 1895 (NY: American Code Co.), Money—American table p. 767 (PDF p. 789), Vermifugal=$10,000; confirmed in bunkerhill284\n"

EMBEDDED_TOKENS_TSV = "cat_id\titem_id\tword_no\tline\traw_token\tcanonical_key\ttoken_class\tstrict_read_bar\tdecoded_strict\tdecoded_full\tnote\n5468\tbunkerhill72\t1\tL1\tAnnatestic\tannatestic\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[Annatestic]\tCarlin\tUnglossed BHS private addenda word; Mike Carlin via bh80/bh81/bh88 + bi-alphabetical slot\n5468\tbunkerhill72\t2\tL1\tkicking\t-\tCLEAR\tCLEAR\tkicking\tkicking\t\n5468\tbunkerhill72\t3\tL1\tover\t-\tCLEAR\tCLEAR\tover\tover\t\n5468\tbunkerhill72\t4\tL1\tsarcoderm\tsarcoderm\tMCNEILL_EXACT\tREAD\tTrace(s)\tTrace(s)\tMcNeill 39629 (p. 662); idiom 'kicking over the traces'\n5468\tbunkerhill72\t5\tL1\tbelieve\t-\tCLEAR\tCLEAR\tbelieve\tbelieve\t\n5468\tbunkerhill72\t6\tL1\tbillor\tdebir\tBHS_GLOSSED_PENCIL_REPAIR\tREAD\tLast Chance Mining Co.\tLast Chance Mining Co.\tContemporary purple-pencil repair 'debir' written directly above 'billor' on bh72; glossed 'Last Chance Mining Co' on bh122\n5468\tbunkerhill72\t7\tL1\tbolsear\tbolsear\tMCNEILL_EXACT\tREAD\tHave communicated with\tHave communicated with\tMcNeill 06955 (p. 117)\n5468\tbunkerhill72\t8\tL1\thim\t-\tCLEAR\tCLEAR\thim\thim\t\n5468\tbunkerhill72\t9\tL1\ttechado\ttechado\tMCNEILL_EXACT\tREAD\tDo you still think it is worth while\tDo you still think it is worth while\tMcNeill 44163 (p. 738); confirmed by bh80 'worth while'\n5468\tbunkerhill72\t10\tL2\testimateur\testimateur\tMCNEILL_EXACT\tREAD\tTo keep\tTo keep\tMcNeill 18905 (p. 317)\n5468\tbunkerhill72\t11\tL2\thim\t-\tCLEAR\tCLEAR\thim\thim\t\n5468\tbunkerhill72\t12\tL2\taway\t-\tCLEAR\tCLEAR\taway\taway\t\n5468\tbunkerhill72\t13\tL2\tLilietum\tlilietum\tMCNEILL_EXACT\tREAD\tIt is very probable\tIt is very probable\tMcNeill 27656 (p. 461)\n5468\tbunkerhill72\t14\tL2\tsupiness\tsupineness\tMCNEILL_SLIP\tHOLE\t[supiness]\tWill be\tMcNeill 43505 (p. 727); 2-letter telegraph omission 'supiness' for 'Supineness' (no period repair -> strict bar HOLE)\n5468\tbunkerhill72\t15\tL2\texpensive.\t-\tCLEAR\tCLEAR\texpensive.\texpensive.\t\n5469\tbunkerhill92\t1\tL1\tAbash\tabash\tBHS_GLOSSED\tREAD\tBeale\tBeale\tGraphite pencil 'Beale' above 1st Abash on bh92; confirmed on bh93\n5469\tbunkerhill92\t2\tL1\tFiled\t-\tCLEAR\tCLEAR\tFiled\tFiled\t\n5469\tbunkerhill92\t3\tL1\tNaimonetes\tmaimonetes\tMCNEILL_SLIP\tREAD\tProtest(s)\tProtest(s)\tMcNeill 28327 (p. 473); 1-letter M->N slip ('Naimonetes' for 'Maimonetes'); confirmed 'Protest' on contemporary decoding bh93\n5469\tbunkerhill92\t4\tL1\tHazabra\thazabra\tMCNEILL_EXACT\tREAD\tLast November\tLast November\tMcNeill 23938 (p. 400); confirmed 'last November' on bh93\n5469\tbunkerhill92\t5\tL1\tEdizione\tedizione\tMCNEILL_EXACT\tREAD\tHas not been heard of since\tHas not been heard of since\tMcNeill 16317 (p. 274); confirmed 'Has not heard of since' on bh93\n5469\tbunkerhill92\t6\tL1\tAbash\tabash\tBHS_GLOSSED\tREAD\tBeale\tBeale\tConfirmed 'Beale' on bh93\n5469\tbunkerhill92\t7\tL1\tSublapsus\tsublapsus\tMCNEILL_EXACT\tREAD\tWent to\tWent to\tMcNeill 43176 (p. 722); confirmed 'went to' on bh93\n5469\tbunkerhill92\t8\tL1\tCoeurD'Alene\t-\tCLEAR\tCLEAR\tCoeurD'Alene\tCoeurD'Alene\tOverstruck/hand-inked apostrophe in D'A\n5469\tbunkerhill92\t9\tL2\ttoday\t-\tCLEAR\tCLEAR\ttoday\ttoday\t\n5469\tbunkerhill92\t10\tL2\tescaparate\tescaparate\tMCNEILL_EXACT\tREAD\tTo investigate\tTo investigate\tMcNeill 18391 (p. 309); slight typewriter kerning 'escapara te'; confirmed 'to investigate' on bh93\n5469\tbunkerhill92\t11\tL2\treviewed\treviewed\tMCNEILL_EXACT\tREAD\tWill telegraph again as soon as possible as to\tWill telegraph again as soon as possible as to\tMcNeill 38242 (p. 639); confirmed verbatim 'Will telegraph again as soon as possible as to' on bh93\n5469\tbunkerhill92\t12\tL2\thear\t-\tCLEAR\tCLEAR\thear\thear\t\n5469\tbunkerhill92\t13\tL2\tfrom\t-\tCLEAR\tCLEAR\tfrom\tfrom\t\n5469\tbunkerhill92\t14\tL2\thim.\t-\tCLEAR\tCLEAR\thim.\thim.\t\n5470\tbunkerhill97\t1\tL1\tNo\t-\tCLEAR\tCLEAR\tNo\tNo\t\n5470\tbunkerhill97\t2\tL1\thearing\t-\tCLEAR\tCLEAR\thearing\thearing\t\n5470\tbunkerhill97\t3\tL1\tPercurrens\tpercurrens\tMCNEILL_EXACT\tREAD\tIs set in\tIs set in\tMcNeill 33630 (p. 561)\n5470\tbunkerhill97\t4\tL1\tHannibal\thannibal\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[Hannibal]\tShoshone\tUnglossed BHS private addenda; Shoshone claim (bh94/bh106); ordered <Hodius(Sinclair)<Hubert(Spokane)<Judah(Summit)\n5470\tbunkerhill97\t5\tL1\tJudah\tjudah\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[Judah]\tSummit\tUnglossed BHS private addenda; Summit claim ('Shoshone and Summit', bh106); ordered Hodius(Sinclair)<Hubert(Spokane)<Judah(Summit)<Justin(Sweeny)\n5470\tbunkerhill97\t6\tL1\tprotest\t-\tCLEAR\tCLEAR\tprotest\tprotest\t\n5470\tbunkerhill97\t7\tL1\tland\t-\tCLEAR\tCLEAR\tland\tland\t\n5470\tbunkerhill97\t8\tL1\toffice\t-\tCLEAR\tCLEAR\toffice\toffice\t\n5470\tbunkerhill97\t9\tL1\thuftbein\thuftbein\tMCNEILL_EXACT\tREAD\tOmitted\tOmitted\tMcNeill 24580 (p. 410)\n5470\tbunkerhill97\t10\tL2\thauteuer\thauteur\tMCNEILL_SLIP\tHOLE\t[hauteuer]\tTo notify\tMcNeill 23927 (p. 399); 1-letter e-insertion 'hauteuer' for 'Hauteur' (no period repair -> strict bar HOLE)\n5470\tbunkerhill97\t11\tL2\tof\t-\tCLEAR\tCLEAR\tof\tof\t\n5470\tbunkerhill97\t12\tL2\tfiling\t-\tCLEAR\tCLEAR\tfiling\tfiling\t\n5470\tbunkerhill97\t13\tL2\tconsolations\tconsolations\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[consolations]\tHeyburn\tUnglossed BHS private addenda; W. B. Heyburn (bh94/bh106 + bh97 marginalia); bi-alphabetical slot Caleb(Governor)<Consolations(Heyburn)<Debir(Last Chance)\n5470\tbunkerhill97\t14\tL2\tmotion\t-\tCLEAR\tCLEAR\tmotion\tmotion\t\n5470\tbunkerhill97\t15\tL2\tto\t-\tCLEAR\tCLEAR\tto\tto\t\n5470\tbunkerhill97\t16\tL2\tdisallow\t-\tCLEAR\tCLEAR\tdisallow\tdisallow\t\n5470\tbunkerhill97\t17\tL2\tour\t-\tCLEAR\tCLEAR\tour\tour\t\n5470\tbunkerhill97\t18\tL2\tanotar\tanotar\tMCNEILL_EXACT\tREAD\tApplication\tApplication\tMcNeill 02417 (p. 41)\n5470\tbunkerhill97\t19\tL2\tEdward\tedward\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[Edward]\tMiles\tUnglossed BHS private addenda; Miles claim patent application (bh58/bh94/bh106); bi-alphabetical slot Edna(MacDonald)<Edward(Miles)<Frank(P.D.)\n5470\tbunkerhill97\t20\tL3\tcopy\t-\tCLEAR\tCLEAR\tcopy\tcopy\t\n5470\tbunkerhill97\t21\tL3\tof\t-\tCLEAR\tCLEAR\tof\tof\t\n5470\tbunkerhill97\t22\tL3\tconsolations\tconsolations\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[consolations]\tHeyburn\tSame unglossed BHS private addenda word as token 13 (W. B. Heyburn)\n5470\tbunkerhill97\t23\tL3\taniaga\taniaga\tMCNEILL_EXACT\tREAD\tAppeal to\tAppeal to\tMcNeill 02303 (p. 39)\n5470\tbunkerhill97\t24\tL3\tcommissioner\t-\tCLEAR\tCLEAR\tcommissioner\tcommissioner\t\n5470\tbunkerhill97\t25\tL3\twas\t-\tCLEAR\tCLEAR\twas\twas\t\n5470\tbunkerhill97\t26\tL3\tfirst\t-\tCLEAR\tCLEAR\tfirst\tfirst\t\n5470\tbunkerhill97\t27\tL3\tinformation\t-\tCLEAR\tCLEAR\tinformation\tinformation\t\n5470\tbunkerhill97\t28\tL3\treceived\t-\tCLEAR\tCLEAR\treceived\treceived\t\n5470\tbunkerhill97\t29\tL4\tabash\tabash\tBHS_GLOSSED\tREAD\tBeale\tBeale\tGlossed 'Beale' on bh92 (#5469) & bh93\n5470\tbunkerhill97\t30\tL4\tdumah\tdumah\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[dumah]\tMcBride\tUnglossed BHS private addenda; John R. McBride (bh94/bh106 + bh97 marginalia); bi-alphabetical slot Dimon(Lindley)<Dumah(McBride)<Edna(MacDonald)\n5470\tbunkerhill97\t31\tL4\tlendinella\tlendinella\tMCNEILL_EXACT\tREAD\tPreparing for (to)\tPreparing for (to)\tMcNeill 27424 (p. 457)\n5470\tbunkerhill97\t32\tL4\tmake\t-\tCLEAR\tCLEAR\tmake\tmake\t\n5470\tbunkerhill97\t33\tL4\tpindaresco\tpindaresco\tMCNEILL_EXACT\tREAD\tShowing\tShowing\tMcNeill 34368 (p. 574)\n5470\tbunkerhill97\t34\tL4\tdumah\tdumah\tBHS_BI_ALPHA_CONTEXTUAL\tHOLE\t[dumah]\tMcBride\tSame unglossed BHS private addenda word as token 30 (John R. McBride)\n5470\tbunkerhill97\t35\tL4\ttenasmone\ttenasmone\tMCNEILL_EXACT\tREAD\tWrite fully to — and inform him of all particulars\tWrite fully to — and inform him of all particulars\tMcNeill 44257 (p. 740)\n5470\tbunkerhill97\t36\tL4\tcommissioner\t-\tCLEAR\tCLEAR\tcommissioner\tcommissioner\t\n5470\tbunkerhill97\t37\tL5\tHerman\t-\tCLEAR\tCLEAR\tHerman\tHerman\tClear-text surname: Binger Hermann, U.S. General Land Office Commissioner (1897-1903), underlined in pencil on bh97\n5470\tbunkerhill97\t38\tL5\tleticoso\tleticoso\tMCNEILL_EXACT\tREAD\tIn order to prevent\tIn order to prevent\tMcNeill 27499 (p. 459)\n5470\tbunkerhill97\t39\tL5\tuntil\t-\tCLEAR\tCLEAR\tuntil\tuntil\t\n5470\tbunkerhill97\t40\tL5\tpindaresco\tpindaresco\tMCNEILL_EXACT\tREAD\tShowing\tShowing\tMcNeill 34368 (p. 574)\n5470\tbunkerhill97\t41\tL5\treaches\t-\tCLEAR\tCLEAR\treaches\treaches\t\n5470\tbunkerhill97\t42\tL5\tWashington.\t-\tCLEAR\tCLEAR\tWashington.\tWashington.\t\n5471\tbunkerhill262\t1\tL1\tJacquot\t-\tCLEAR\tCLEAR\tJacquot\tJacquot\t\n5471\tbunkerhill262\t2\tL1\tsquelette\tsquelette\tMCNEILL_EXACT\tREAD\tWant(s)\tWant(s)\tMcNeill 42510 (p. 710)\n5471\tbunkerhill262\t3\tL1\tvermifugel\tvermifugal\tMCNEILL_SLIP\tREAD\t$10,000\t$10,000\tMcNeill Money—American table p. 767; 1-letter a->e slip ('vermifugel' for 'Vermifugal'); confirmed '$10,000' in bh284\n5471\tbunkerhill262\t4\tL1\tall\t-\tCLEAR\tCLEAR\tall\tall\t\n5471\tbunkerhill262\t5\tL1\tremaining\t-\tCLEAR\tCLEAR\tremaining\tremaining\t\n5471\tbunkerhill262\t6\tL1\terkundigem\terkundigen\tMCNEILL_SLIP\tREAD\tInterest(s)\tInterest(s)\tMcNeill 18175 (p. 305); 1-letter n->m slip ('erkundigem' for 'Erkundigen'); confirmed 'remaining interests' in bh284\n5471\tbunkerhill262\t7\tL1\tincluding\t-\tCLEAR\tCLEAR\tincluding\tincluding\t\n5471\tbunkerhill262\t8\tL2\tstorlomia\tstorlomia\tMCNEILL_EXACT\tREAD\tWater rights\tWater rights\tMcNeill 42865 (p. 716)\n5471\tbunkerhill262\t9\tL2\tand\t-\tCLEAR\tCLEAR\tand\tand\t\n5471\tbunkerhill262\t10\tL2\ttaffeta\ttaffeta\tMCNEILL_EXACT\tREAD\tWood\tWood\tMcNeill 43863 (p. 733)\n5471\tbunkerhill262\t11\tL2\tcrotalos\tcrotalos\tMCNEILL_EXACT\tREAD\tEstimated at about\tEstimated at about\tMcNeill 12647 (p. 213)\n5471\tbunkerhill262\t12\tL2\tunbutton\tunbutton\tMCNEILL_EXACT\tREAD\t6,000\t6,000\tMcNeill Numbers table p. 756\n5471\tbunkerhill262\t13\tL2\tcords\t-\tCLEAR\tCLEAR\tcords\tcords\tVerified absent from McNeill 1895 pp. 202-203\n5471\tbunkerhill262\t14\tL2\tby\t-\tCLEAR\tCLEAR\tby\tby\t\n5471\tbunkerhill262\t15\tL3\tJacquot\t-\tCLEAR\tCLEAR\tJacquot\tJacquot\t\n5471\tbunkerhill262\t16\tL3\tpasticcio\tpasticcio\tMCNEILL_EXACT\tREAD\tWill not sell\tWill not sell\tMcNeill 33134 (p. 553)\n5471\tbunkerhill262\t17\tL3\tpart\t-\tCLEAR\tCLEAR\tpart\tpart\t\n5471\tbunkerhill262\t18\tL3\the\t-\tCLEAR\tCLEAR\the\the\t\n5471\tbunkerhill262\t19\tL3\tbelieves\t-\tCLEAR\tCLEAR\tbelieves\tbelieves\t\n5471\tbunkerhill262\t20\tL3\tcan\t-\tCLEAR\tCLEAR\tcan\tcan\t\n5471\tbunkerhill262\t21\tL3\tpasteboard\tpasteboard\tMCNEILL_EXACT\tREAD\tSell\tSell\tMcNeill 33131 (p. 553)\n5471\tbunkerhill262\t22\tL4\tbalac\tbalac\tBHS_GLOSSED\tREAD\tEmpire State-Idaho M. & D. Co.\tEmpire State-Idaho M. & D. Co.\tGlossed 'Empire State-Idaho M. & D. Co.' on bh13\n5471\tbunkerhill262\t23\tL4\tatlantico\tatlantico\tMCNEILL_EXACT\tREAD\tI have reason to believe\tI have reason to believe\tMcNeill 04024 (p. 68)\n5471\tbunkerhill262\t24\tL4\tour\t-\tCLEAR\tCLEAR\tour\tour\t\n5471\tbunkerhill262\t25\tL4\tdespasajas\tdesposajas\tMCNEILL_SLIP\tHOLE\t[despasajas]\tFlume(s)\tMcNeill 14442 (p. 243); 1-letter o->a slip ('despasajas' for 'Desposajas'; cf. bh13 'desposajai'='flumes(?)'; bh284 writes 'grade line' -> strict bar HOLE)\n5471\tbunkerhill262\t26\tL4\twill\t-\tCLEAR\tCLEAR\twill\twill\t\n5471\tbunkerhill262\t27\tL4\tnot\t-\tCLEAR\tCLEAR\tnot\tnot\t\n5471\tbunkerhill262\t28\tL4\tsaponify\tsaponify\tMCNEILL_EXACT\tREAD\tTouch\tTouch\tMcNeill 39597 (p. 662)\n5471\tbunkerhill262\t29\tL4\tjacquots\t-\tCLEAR\tCLEAR\tjacquots\tjacquots\t\n5471\tbunkerhill262\t30\tL5\teventaire\teventaire\tMCNEILL_EXACT\tREAD\tLand\tLand\tMcNeill 19152 (p. 322)\n5471\tbunkerhill262\t31\tL5\tand\t-\tCLEAR\tCLEAR\tand\tand\t\n5471\tbunkerhill262\t32\tL5\tfriritus\tfriritus\tMCNEILL_EXACT\tREAD\tMay be able to\tMay be able to\tMcNeill 21352 (p. 359)\n5471\tbunkerhill262\t33\tL5\tMiss\t-\tCLEAR\tCLEAR\tMiss\tMiss\tVerified absent from McNeill 1895 p. 497\n5471\tbunkerhill262\t34\tL5\tbalac\tbalac\tBHS_GLOSSED\tREAD\tEmpire State-Idaho M. & D. Co.\tEmpire State-Idaho M. & D. Co.\tGlossed 'Empire State-Idaho M. & D. Co.' on bh13\n5471\tbunkerhill262\t35\tL5\teventaire.\teventaire\tMCNEILL_EXACT\tREAD\tLand\tLand\tMcNeill 19152 (p. 322)\n5472\tbunkerhill280\t1\tL1\tWant\t-\tCLEAR\tCLEAR\tWant\tWant\t\n5472\tbunkerhill280\t2\tL1\tall\t-\tCLEAR\tCLEAR\tall\tall\t\n5472\tbunkerhill280\t3\tL1\tour\t-\tCLEAR\tCLEAR\tour\tour\t\n5472\tbunkerhill280\t4\tL1\tloquentia\tloquentia\tMCNEILL_EXACT\tREAD\tProperty(ies)\tProperty(ies)\tMcNeill 27925 (p. 466)\n5472\tbunkerhill280\t5\tL1\tnot\t-\tCLEAR\tCLEAR\tnot\tnot\t\n5472\tbunkerhill280\t6\tL1\tdestroyed\t-\tCLEAR\tCLEAR\tdestroyed\tdestroyed\t\n5472\tbunkerhill280\t7\tL1\tby\t-\tCLEAR\tCLEAR\tby\tby\t\n5472\tbunkerhill280\t8\tL1\tdecolletea\tdecolleter\tMCNEILL_SLIP\tREAD\tDynamite explosion\tDynamite explosion\tMcNeill 13381 (p. 225); 1-letter r->a wire slip on bh280; confirmed verbatim 'Decolleter' in same-day letter witness bh268\n5472\tbunkerhill280\t9\tL1\tereigniss\tereigniss\tMCNEILL_EXACT\tREAD\tCovered by insurance\tCovered by insurance\tMcNeill 18107 (p. 304)\n5472\tbunkerhill280\t10\tL2\twith\t-\tCLEAR\tCLEAR\twith\twith\t\n5472\tbunkerhill280\t11\tL2\tadditions\t-\tCLEAR\tCLEAR\tadditions\tadditions\t\n5472\tbunkerhill280\t12\tL2\tfoliculo\tfoliculo\tMCNEILL_EXACT\tREAD\tTo be made\tTo be made\tMcNeill 20809 (p. 349)\n5472\tbunkerhill280\t13\tL2\tas\t-\tCLEAR\tCLEAR\tas\tas\t\n5472\tbunkerhill280\t14\tL2\treconstruction\t-\tCLEAR\tCLEAR\treconstruction\treconstruction\t\n5472\tbunkerhill280\t15\tL2\tprogresses.\t-\tCLEAR\tCLEAR\tprogresses.\tprogresses.\t\n5472\tbunkerhill280\t16\tL2\tWire\t-\tCLEAR\tCLEAR\tWire\tWire\t\n5472\tbunkerhill280\t17\tL3\texact\t-\tCLEAR\tCLEAR\texact\texact\t\n5472\tbunkerhill280\t18\tL3\tstatus\t-\tCLEAR\tCLEAR\tstatus\tstatus\t\n5472\tbunkerhill280\t19\tL3\tleniendus\tleniendus\tMCNEILL_EXACT\tREAD\tAt present\tAt present\tMcNeill 27433 (p. 457)\n5472\tbunkerhill280\t20\tL3\tsend\t-\tCLEAR\tCLEAR\tsend\tsend\t\n5472\tbunkerhill280\t21\tL3\tcopy\t-\tCLEAR\tCLEAR\tcopy\tcopy\t\n5472\tbunkerhill280\t22\tL3\terector\terector\tMCNEILL_EXACT\tREAD\tInsurance policy\tInsurance policy\tMcNeill 18104 (p. 304)\n5472\tbunkerhill280\t23\tL3\tand\t-\tCLEAR\tCLEAR\tand\tand\t\n5472\tbunkerhill280\t24\tL3\tsupersero\tsupersero\tMCNEILL_EXACT\tREAD\tI (we) will\tI (we) will\tMcNeill 43497 (p. 727)\n5472\tbunkerhill280\t25\tL4\tadvise\t-\tCLEAR\tCLEAR\tadvise\tadvise\t\n5472\tbunkerhill280\t26\tL4\twhat\t-\tCLEAR\tCLEAR\twhat\twhat\t\n5472\tbunkerhill280\t27\tL4\tportions\t-\tCLEAR\tCLEAR\tportions\tportions\t\n5472\tbunkerhill280\t28\tL4\tcheppia.\tcheppia\tMCNEILL_EXACT\tREAD\tHave been destroyed by\tHave been destroyed by\tMcNeill 10192 (p. 171)\n"

BI_ALPHA_TABLE = [
  [
    "Abash",
    "Beale",
    "beale",
    "period_glossed",
    "bunkerhill92 (#5469 pencil) & bunkerhill93 (decoding)"
  ],
  [
    "Albert",
    "Boise City",
    "boise city",
    "period_glossed",
    "bunkerhill267 (23 May 1899 pencil gloss)"
  ],
  [
    "Alexander",
    "Bradley, F. W.",
    "bradley",
    "period_glossed",
    "bunkerhill282 (4 Jun 1899 pencil gloss 'F. W. Bradley')"
  ],
  [
    "Annatestic",
    "Carlin, Mike",
    "carlin",
    "bi_alphabetical_contextual",
    "bunkerhill72 (#5468) + bunkerhill80/81/88"
  ],
  [
    "Balac",
    "Empire State-Idaho M. & D. Co.",
    "empire state",
    "period_glossed",
    "bunkerhill13 (26 Jun 1899 handwritten key)"
  ],
  [
    "Borith",
    "Frisco Mine",
    "frisco mine",
    "period_glossed",
    "bunkerhill270 (24 May 1899 pencil gloss)"
  ],
  [
    "Caleb",
    "Governor of Idaho",
    "governor of idaho",
    "period_glossed",
    "bunkerhill267 (23 May 1899 pencil gloss)"
  ],
  [
    "Consolations",
    "Heyburn, W. B.",
    "heyburn",
    "bi_alphabetical_contextual",
    "bunkerhill97 (#5470) + bunkerhill94/106 + bh97 marginalia"
  ],
  [
    "Debir",
    "Last Chance Mining Co.",
    "last chance",
    "period_glossed",
    "bunkerhill122 (3 Sep 1899 decoding); pencil repair on bh72 (#5468)"
  ],
  [
    "Dimon",
    "Lindley, Curtis H.",
    "lindley",
    "period_glossed",
    "bunkerhill79 (27 Jul 1899 pencil) & bunkerhill62 (28 Jul witness)"
  ],
  [
    "Dumah",
    "McBride, John R. (MacBride)",
    "macbride",
    "bi_alphabetical_contextual",
    "bunkerhill97 (#5470) + bunkerhill94/106 + bh97 marginalia"
  ],
  [
    "Edna",
    "MacDonald, Jos.",
    "macdonald",
    "period_glossed",
    "bunkerhill270 (24 May 1899 pencil gloss 'Jos MacDonald')"
  ],
  [
    "Edward",
    "Miles (mining claim)",
    "miles",
    "bi_alphabetical_contextual",
    "bunkerhill97 (#5470) + bunkerhill58/94/106"
  ],
  [
    "Frank",
    "P.D. (Pinkerton Detective)",
    "pinkerton",
    "period_glossed",
    "bunkerhill267 (23 May) & bunkerhill270 (24 May pencil 'P.D.')"
  ],
  [
    "Hannibal",
    "Shoshone (mining claim)",
    "shoshone",
    "bi_alphabetical_contextual",
    "bunkerhill97 (#5470) + bunkerhill94/106; bracketed before Hodius"
  ],
  [
    "Hodius",
    "Sinclair, M.",
    "sinclair",
    "period_glossed",
    "bunkerhill14 (27 Jun 1899 pencil gloss 'M. Sinclair')"
  ],
  [
    "Hubert",
    "Spokane",
    "spokane",
    "period_glossed",
    "bunkerhill14 (27 Jun 1899 pencil gloss 'Spokane'; listed in upstream KEY.md; visually absent from McNeill p. 410 / PDF p. 432 between 24565 Hubbub and 24566 Huchear)"
  ],
  [
    "Judah",
    "Summit (mining claim)",
    "summit",
    "bi_alphabetical_contextual",
    "bunkerhill97 (#5470) + bunkerhill106 ('Shoshone and Summit', cited in august_witnesses.md); bracketed Hodius<Hubert<Judah<Justin"
  ],
  [
    "Justin",
    "Sweeny, Chas.",
    "sweeny",
    "period_glossed",
    "bunkerhill122 (3 Sep 1899 decoding 'Chas Sweeny')"
  ]
]

EXPECTED_PAID = {5468: 15, 5469: 14, 5470: 42, 5471: 35, 5472: 28}
EXPECTED_STRICT = {5468: (6, 8), 5469: (8, 8), 5470: (10, 18), 5471: (16, 17), 5472: (8, 8)}


def parse_tsv(text: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(text), delimiter="\t"))


def extract_fenced_tsv_blocks(md_text: str) -> list[str]:
    blocks = re.findall(r"```tsv\n(.*?)\n```", md_text, flags=re.DOTALL)
    return [b + "\n" for b in blocks]


def verify_all() -> None:
    here = Path(__file__).resolve().parent
    key_path = here / "key.tsv"
    tok_path = here / "tokens.tsv"
    draft_path = here / "ISSUE_DRAFT_cat5468_5472.md"
    json_path = here / "cat5468_5472_verified.json"

    in_place = key_path.is_file() and tok_path.is_file()
    key_text = key_path.read_text(encoding="utf-8") if in_place else EMBEDDED_KEY_TSV
    tok_text = tok_path.read_text(encoding="utf-8") if in_place else EMBEDDED_TOKENS_TSV

    # 1. Embedded parity when run in-place
    if in_place:
        assert key_text == EMBEDDED_KEY_TSV, "Disk key.tsv diverges from embedded key.tsv"
        assert tok_text == EMBEDDED_TOKENS_TSV, "Disk tokens.tsv diverges from embedded tokens.tsv"
        assert "\r" not in key_text and "\r" not in tok_text, "CRLF found in TSV"

    key_rows = parse_tsv(key_text)
    tok_rows = parse_tsv(tok_text)

    # 2. Key hygiene: no duplicates, no zero-occurrence entries
    codes = [r["code"] for r in key_rows]
    assert len(codes) == len(set(codes)), "Duplicate keys in key.tsv"
    key_map = {r["code"]: r for r in key_rows}

    occ = Counter()
    cats_seen: dict[str, set[int]] = {}
    for r in tok_rows:
        ck = r["canonical_key"]
        cid = int(r["cat_id"])
        if ck != "-":
            assert ck in key_map, f"Unknown canonical_key {ck}"
            occ[ck] += 1
            cats_seen.setdefault(ck, set()).add(cid)

    for r in key_rows:
        c = r["code"]
        assert occ[c] >= 1, f"Zero-occurrence key in key.tsv: {c}"
        assert occ[c] == int(r["occurrences"]), f"Occurrence mismatch for {c}: {occ[c]} != {r['occurrences']}"
        expected_cats = ",".join(str(x) for x in sorted(cats_seen[c]))
        assert expected_cats == r["cat_ids"], f"cat_ids mismatch for {c}: {expected_cats} != {r['cat_ids']}"

    # 3. Token-level decode parity & Western Union paid word counts
    for cid, exp_words in EXPECTED_PAID.items():
        c_rows = [r for r in tok_rows if int(r["cat_id"]) == cid]
        assert len(c_rows) == exp_words, f"Cat #{cid} word count {len(c_rows)} != {exp_words}"
        cw_rows = [r for r in c_rows if r["canonical_key"] != "-"]
        strict_read = sum(1 for r in cw_rows if r["strict_read_bar"] == "READ")
        assert (strict_read, len(cw_rows)) == EXPECTED_STRICT[cid], (
            f"Cat #{cid} strict bar {(strict_read, len(cw_rows))} != {EXPECTED_STRICT[cid]}"
        )
        for r in c_rows:
            ck = r["canonical_key"]
            if ck == "-":
                assert r["decoded_full"] == r["raw_token"] and r["decoded_strict"] == r["raw_token"]
            else:
                val = key_map[ck]["value"]
                assert r["decoded_full"] == val, f"Full decode mismatch on {r}"
                if r["strict_read_bar"] == "READ":
                    assert r["decoded_strict"] == val, f"Strict decode mismatch on {r}"
                else:
                    assert r["decoded_strict"] == f"[{r['raw_token']}]", f"Hole format mismatch on {r}"

    # 4. Strictly bi-alphabetical BHS private addenda ordering check (13 anchors + 6 contextual = 19)
    anchors = [row for row in BI_ALPHA_TABLE if row[3] == "period_glossed"]
    assert len(anchors) == 13
    assert len(BI_ALPHA_TABLE) == 19
    assert [row[0].lower() for row in anchors] == sorted(row[0].lower() for row in anchors)
    assert [row[2] for row in anchors] == sorted(row[2] for row in anchors)
    assert [row[0].lower() for row in BI_ALPHA_TABLE] == sorted(row[0].lower() for row in BI_ALPHA_TABLE)
    assert [row[2] for row in BI_ALPHA_TABLE] == sorted(row[2] for row in BI_ALPHA_TABLE)
    p_val = 1.0 / math.factorial(len(anchors))

    # 5. In-place inline <details> byte-parity & JSON parity checks
    draft_checked = False
    json_checked = False
    if in_place and draft_path.is_file():
        md_text = draft_path.read_text(encoding="utf-8")
        assert "\r" not in md_text, "CRLF found in ISSUE_DRAFT"
        assert len(md_text) <= 65536, f"ISSUE_DRAFT exceeds 65536 chars ({len(md_text)})"
        blocks = extract_fenced_tsv_blocks(md_text)
        assert len(blocks) == 2, f"Expected 2 fenced tsv blocks in ISSUE_DRAFT, got {len(blocks)}"
        assert blocks[0] == key_text, "Inline key.tsv in ISSUE_DRAFT is not byte-identical to key.tsv"
        assert blocks[1] == tok_text, "Inline tokens.tsv in ISSUE_DRAFT is not byte-identical to tokens.tsv"
        draft_checked = True

    if in_place and json_path.is_file():
        vj = json.loads(json_path.read_text(encoding="utf-8"))
        agg = vj["aggregate_metrics"]
        assert agg["total_body_words"] == len(tok_rows) == 134
        assert agg["codeword_tokens"] == sum(occ.values()) == 59
        assert agg["strict_period_read_bar_tokens"] == 48
        assert vj["key_summary"]["active_entries_total"] == len(key_rows) == 52
        assert vj["key_summary"]["zero_occurrence_entries"] == 0
        assert "prior_work" in vj and "bi_alphabetical_addenda_structure" in vj
        assert vj["bi_alphabetical_addenda_structure"]["glossed_anchor_count"] == len(anchors) == 13
        assert vj["bi_alphabetical_addenda_structure"]["combined_entries_count"] == len(BI_ALPHA_TABLE) == 19
        json_checked = True

    mode = "in-place" if in_place else "standalone-embedded"
    print(
        f"VERIFIER PASS ({mode}): 5 targets (#5468-#5472), 134/134 paid words, "
        f"52 active keys (0 zero-occ), 48/59 (81.4%) strict read bar, 59/59 (100.0%) full resolved, "
        f"{len(anchors)}/{len(anchors)} bi-alphabetical anchors (p={p_val:.2e}), draft_parity={draft_checked}, json_parity={json_checked}"
    )


if __name__ == "__main__":
    verify_all()
