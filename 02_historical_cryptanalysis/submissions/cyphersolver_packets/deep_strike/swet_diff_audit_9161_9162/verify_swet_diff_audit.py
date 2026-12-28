"""Standalone read-only verifier for the SWET bare-ink scan-diff audit
(targets/swet1921no612 cat. 9161 and targets/swet1921no616 cat. 9162).

Standard library only. Performs zero file writes. Exits 0 both in-place
(asserting exact byte parity of sibling TSV/Markdown/JSON files) and when
copied alone into an empty temporary directory.

Usage:
    python -B verify_swet_diff_audit.py
"""
import hashlib
import json
import pathlib
import re
import sys

FROZEN_KEY_TSV_SHA256 = '7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423'

KEY_TSV = 'pair\ttext\ttrain_N\n00\t?\t1\n01\tи\t198\n02\tны\t22\n03\tр\t108\n04\tся\t20\n05\tвы\t11\n06\tте\t33\n07\tл\t46\n08\tни\t50\n09\tх\t43\n10\tме\t25\n11\tу\t78\n12\tс\t148\n13\tоб\t10\n14\tт\t83\n15\tз\t47\n16\tра\t63\n17\tла\t20\n18\tиз\t7\n19\tса\t9\n20\tми\t42\n21\tц\t40\n22\tво\t46\n23\tн\t89\n24\tм\t69\n25\tно\t77\n26\tза\t20\n27\tос\t6\n28\tбо\t4\n29\tти\t21\n30\tет\t19\n31\tсо\t28\n32\tин\t16\n33\tпо\t71\n34\tб\t12\n35\tне\t37\n36\tко\t49\n37\tже\t17\n38\tро\t36\n39\tдо\t18\n40\tе\t125\n41\tша\t4\n42\tия\t3\n43\tбе\t8\n44\tча\t10\n45\tг\t39\n46\tо\t50\n47\tв\t85\n48\tна\t32\n49\tви\t15\n50\tре\t46\n51\tа\t58\n52\tмы\t8\n53\tма\t15\n54\tф\t20\n55\tго\t36\n56\tси\t21\n57\tмо\t20\n58\tва\t24\n59\tть\t27\n60\tло\t26\n61\t?\t1\n62\tму\t3\n63\tче\t19\n64\tле\t28\n65\tта\t23\n66\tот\t17\n67\tан\t14\n68\tщ\t5\n69\tк\t53\n70\tпе\t13\n71\tбу\t6\n72\tль\t50\n73\tж\t17\n74\tш\t40\n75\tба\t2\n76\tю\t32\n77\tде\t41\n78\tь\t30\n79\tпи\t4\n80\tки\t30\n81\tще\t10\n82\tя\t93\n83\tга\t9\n84\t"\t51\n85\tст\t50\n86\tы\t32\n87\tсе\t16\n88\tбы\t12\n89\tхо\t8\n90\t.\t60\n91\tд\t78\n92\tч\t22\n93\tп\t94\n94\tли\t21\n95\tши\t9\n96\tве\t20\n97\tто\t36\n98\tка\t13\n99\tда\t13\n'

K612 = {"order_name": "002", "order": [13, 24, 0, 21, 5, 2, 1, 7, 10, 15, 25, 20, 28, 18, 26, 14, 6, 12, 23, 16, 19, 27, 8, 11, 4, 9, 3, 22, 17], "width": 29, "source": "found by the contributor on this message; key.tsv is a copy of targets/swet1921/key.tsv (Craig Vander Galien)", "frame": {"counters": ["00025", "00050", "00075", "00100"], "spurious": [], "replace": {"1511?": "1511?"}, "groups_for_dots": 1, "inserted": [[3, "??9??"]], "fill": 3, "digits": 492}}

K616 = {"order_name": "028", "order": [12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 5, 2], "width": 29, "source": "targets/brodowski1921no582/key.json (Vincent Johansson), unchanged; David Oranchak published the order on 21 December 2026 with the last two columns the other way round; key.tsv is a copy of targets/swet1921/key.tsv (Craig Vander Galien)", "frame": {"counters": ["00025", "00050", "0007", "00110", "00125"], "spurious": [], "replace": {}, "groups_for_dots": 1, "inserted": [], "fill": 0, "digits": 690}}

TX612_BEFORE = '# SWET radiogram no. 612, 7 July 1921 (catalogue 9161). CAW-WBH, NDWP Division II, I.301.8.660, part 2, PDF pp. 133-134.\n# Copied by Vincent Johansson (OrjanLax345) with Google Gemini, issue #4564, MIT licence. ? or . = a figure not read. First group = opener.\n# Counters, not text: 00025 00050 00075 00100. What the decoder does with the frame is in key.json.\n08204 50110 11504 68177 53286 14045\n71287 87072 46391 86281 59205 88904\n77947 73228 27877 82229 41313 19923\n55109 05504 89613 63024 05196 56452\n00025 36132 93904 53715 09058 56217\n06126 47242 79324 70588 22181 15599\n64241 26368 65214 84086 02433 48381\n37870 1511? 48405 98654 59301 ?????\n63372 29794 00050 14531 39054 96975\n20395 77101 08222 63588 06701 12712\n17848 03306 11954 54711 80454 75804\n77897 47201 16429 32574 46566 65606\n08229 30382 51010 75141 00075 25573\n81102 30075 02710 30914 54240 17396\n42244 31347 87821 32239 75118 19393\n01424 36771 27734 47802 08961 20960\n62090 78288 26425 86533 12183 56072\n00100 93759 22082 27372 94000\n'

TX612_AFTER = '# SWET radiogram no. 612, 7 July 1921 (catalogue 9161). CAW-WBH, NDWP Division II, I.301.8.660, part 2, PDF pp. 133-134.\n# Copied by Vincent Johansson (OrjanLax345) with Google Gemini, issue #4564, MIT licence. ? or . = a figure not read. First group = opener.\n# Counters, not text: 00025 00050 00075 00100. What the decoder does with the frame is in key.json.\n08204 50110 11504 68177 53286 14045\n71287 87072 46391 86281 59205 88904\n77947 73228 27877 82229 41313 19923\n55109 05504 89613 63024 05196 56452\n00025 36132 93904 53715 09058 56217\n06126 47242 79324 70588 22181 15599\n64241 86368 65214 84086 02433 48381\n37870 1511? 48405 98654 59301 ?????\n63372 29794 00050 14531 39054 96975\n20395 77101 08222 63588 06701 12712\n17848 03306 11954 54711 80454 75804\n77897 47201 16429 32574 46566 65606\n08229 30382 51010 75141 00075 25573\n81102 30075 02710 30914 54240 17396\n42244 31347 87821 32239 75118 19393\n01424 36771 27734 47802 08961 20960\n62090 78288 26425 86533 12183 56072\n00100 93759 22082 27372 94000\n'

TX616 = '# SWET radiogram no. 616, 7 July 1921 (catalogue 9162). CAW-WBH, NDWP Division II, I.301.8.660, part 2, PDF pp. 134-135.\n# Copied by Vincent Johansson (OrjanLax345) with Google Gemini, issue #4572, MIT licence. ? or . = a figure not read. First group = opener.\n# Counters, not text: 00025 00050 0007 00110 00125. What the decoder does with the frame is in key.json.\n40284 44116 81534 55144 83813 69807\n09104 81442 11317 26286 73875 12699\n34970 17037 55546 31857 91533 20439\n43074 54914 19420 35223 28493 00090\n40301 00025 05031 03843 31011 40093\n40950 18200 12948 48446 52326 18401\n20332 82595 40130 39605 56045 04595\n99945 83195 01641 49150 78285 83549\n94205 25099 22190 00050 05114 61022\n89157 83328 52662 12611 69716 51329\n50014 81804 41924 06529 09665\n42802 41873 82642 40688 61210 01401\n83209 11240 92814 94020 53106 37353\n0007 77010 20161 99419 87063 83649\n72960 32090 55220 48275 98317 41299\n03917 15528 19724 04904 51370 89088\n29705 85128 34103 39761 67202 00027\n02524 53332 00110 07251 33881\n26166 63108 53169 44985 41108\n22296 18813 60403 92197 88515\n14700 15242 42020 58165 64054\n24241 90899 21658 19704 51588\n21185 15711 61362 00125 00529\n20048 43701 68360 60997 29485\n58218 81579 84603 15342 71576\n40143 56552 58141 41103 24880\n65686 69512\n'

EXPECTED_DEC612_BEFORE = 'длялеж?вываша?втоинго?шиятогоиюля?р.вачетыретринульд?бьчетыренульодин?мьичетыенульодин?семначинаясавгустсипрошлогогодапопервоеиюпоясегогодазакупленонатривосемьнупимилмоновжрокуплоченодтьдевясивосемьосталосьуплатитьвосемьднаподрофнуюведомостьвзятестомон?коанбуляпередачивамше?отьиюлянродинде?ятьшаваазарся.нршест?одинтрипередаетсямогисявскому.'
EXPECTED_DEC612_AFTER = 'длялеж?вываша?второго?шиятогоиюля?р.вачетыретринульд?бьчетыренульодин?мьичетыенульодин?семначинаясавгустсипрошлогогодапопервоеиюпоясегогодазакупленонатривосемьнупимилмоновжрокуплоченодтьдевясивосемьосталосьуплатитьвосемьднаподрофнуюведомостьвзятестомон?коанбуляпередачивамше?отьиюлянродинде?ятьшаваазарся.нршест?одинтрипередаетсямогисявскому.'
EXPECTED_DEC616 = 'для"литвинова"копия"курскому"зптцентроеваку"уношлихту"зпт"наркомвнудел".сегодняв"реихстегегаратифицирумесяпараграфвлроидопоинительногодогововеопленныпи.выдальуамнистированныхпредполоненоначатьнемедленно.спискизаключающиеоколоодноиобысячичеловеку"гермпра"готовы.необходитьускоритьсоставлениенашихсписковивыяснитьусетвияпригодности"трамсбалта"дляперевозкиамнивотированныхворедикоторыхимеютсятяжелыеуголовные.реступники.выяснитетаксосрочновоггожностьсопромыждения"трансбалта"нашинминоносцемло"копп".'

W612_BEFORE = [["для", "для"], ["леж?вы", "лежавы"], ["ваша", "ваша"], ["?", "от"], ["втоинго", "второго"], ["?", "и"], ["шиятого", "пятого"], ["июля", "июля"], ["?р", "нр"], [".", "."], ["ва", "два"], ["четыре", "четыре"], ["три", "три"], ["нуль", "нуль"], ["д?бь", "дробь"], ["четыре", "четыре"], ["нуль", "нуль"], ["один", "один"], ["?мь", "семь"], ["и", "и"], ["четые", "четыре"], ["нуль", "нуль"], ["один", "один"], ["?сем", "восемь"], ["начиная", "начиная"], ["с", "с"], ["августси", "августа"], ["прошлого", "прошлого"], ["года", "года"], ["по", "по"], ["первое", "первое"], ["июпоя", "июня"], ["сего", "сего"], ["года", "года"], ["закуплено", "закуплено"], ["на", "на"], ["три", "три"], ["восемь", "восемь"], ["нупи", "нуль"], ["милмонов", "миллионов"], ["жрок", "марок"], ["уплочено", "уплочено"], ["дть", "два"], ["девяси", "девять"], ["восемь", "восемь"], ["осталось", "осталось"], ["уплатить", "уплатить"], ["восемь", "восемь"], ["дна", "два"], ["подрофную", "подробную"], ["ведомость", "ведомость"], ["взяте", "взял"], ["стомон?коан", "стомоняков"], ["буля", "для"], ["передачи", "передачи"], ["вам", "вам"], ["ше?оть", "шестого"], ["июля", "июля"], ["нр", "нр"], ["один", "один"], ["де?ять", "девять"], ["шава", "два"], ["а", "а"], ["зарся", "зарх"], [".", "."], ["нр", "нр"], ["шест?", "шесть"], ["один", "один"], ["три", "три"], ["передается", "передается"], ["могисявскому", "могилевскому"], [".", "."]]
W612_AFTER = [["для", "для"], ["леж?вы", "лежавы"], ["ваша", "ваша"], ["?", "от"], ["второго", "второго"], ["?", "и"], ["шиятого", "пятого"], ["июля", "июля"], ["?р", "нр"], [".", "."], ["ва", "два"], ["четыре", "четыре"], ["три", "три"], ["нуль", "нуль"], ["д?бь", "дробь"], ["четыре", "четыре"], ["нуль", "нуль"], ["один", "один"], ["?мь", "семь"], ["и", "и"], ["четые", "четыре"], ["нуль", "нуль"], ["один", "один"], ["?сем", "восемь"], ["начиная", "начиная"], ["с", "с"], ["августси", "августа"], ["прошлого", "прошлого"], ["года", "года"], ["по", "по"], ["первое", "первое"], ["июпоя", "июня"], ["сего", "сего"], ["года", "года"], ["закуплено", "закуплено"], ["на", "на"], ["три", "три"], ["восемь", "восемь"], ["нупи", "нуль"], ["милмонов", "миллионов"], ["жрок", "марок"], ["уплочено", "уплочено"], ["дть", "два"], ["девяси", "девять"], ["восемь", "восемь"], ["осталось", "осталось"], ["уплатить", "уплатить"], ["восемь", "восемь"], ["дна", "два"], ["подрофную", "подробную"], ["ведомость", "ведомость"], ["взяте", "взял"], ["стомон?коан", "стомоняков"], ["буля", "для"], ["передачи", "передачи"], ["вам", "вам"], ["ше?оть", "шестого"], ["июля", "июля"], ["нр", "нр"], ["один", "один"], ["де?ять", "девять"], ["шава", "два"], ["а", "а"], ["зарся", "зарх"], [".", "."], ["нр", "нр"], ["шест?", "шесть"], ["один", "один"], ["три", "три"], ["передается", "передается"], ["могисявскому", "могилевскому"], [".", "."]]
W616 = [["для", "для"], ["\"", "\""], ["литвинова", "литвинова"], ["\"", "\""], ["копия", "копия"], ["\"", "\""], ["курскому", "курскому"], ["\"", "\""], ["зпт", "зпт"], ["центроеваку", "центроеваку"], ["\"", "\""], ["уношлихту", "уншлихту"], ["\"", "\""], ["зпт", "зпт"], ["\"", "\""], ["наркомвнудел", "наркомвнудел"], ["\"", "\""], [".", "."], ["сегодня", "сегодня"], ["в", "в"], ["\"", "\""], ["реихстегега", "реихстаге"], ["ратифицирумеся", "ратифицируется"], ["параграф", "параграф"], ["влрои", "второи"], ["допоинительного", "дополнительного"], ["договове", "договора"], ["о", "о"], ["пленныпи", "пленных"], [".", "."], ["выдальу", "выдачу"], ["амнистированных", "амнистированных"], ["предполонено", "предположено"], ["начать", "начать"], ["немедленно", "немедленно"], [".", "."], ["списки", "списки"], ["заключающие", "заключающие"], ["около", "около"], ["однои", "однои"], ["обысячи", "тысячи"], ["человек", "человек"], ["у", "у"], ["\"", "\""], ["гермпра", "гермпра"], ["\"", "\""], ["готовы", "готовы"], [".", "."], ["необходить", "необходимо"], ["ускорить", "ускорить"], ["составление", "составление"], ["наших", "наших"], ["списков", "списков"], ["и", "и"], ["выяснить", "выяснить"], ["усетвия", "условия"], ["пригодности", "пригодности"], ["\"", "\""], ["трамсбалта", "трансбалта"], ["\"", "\""], ["для", "для"], ["перевозки", "перевозки"], ["амнивотированных", "амнистированных"], ["вореди", "среди"], ["которых", "которых"], ["имеются", "имеются"], ["тяжелые", "тяжелые"], ["уголовные", "уголовные"], [".", "."], ["реступники", "преступники"], [".", "."], ["выясните", "выясните"], ["таксо", "также"], ["срочно", "срочно"], ["воггожность", "возможность"], ["сопромыждения", "сопровождения"], ["\"", "\""], ["трансбалта", "трансбалта"], ["\"", "\""], ["нашин", "нашим"], ["миноносцемло", "миноносцем"], ["\"", "\""], ["копп", "копп"], ["\"", "\""], [".", "."]]

CANONICAL_TSV_9161 = 'idx\tpage\tline\tcol\tmerged_ours\toranchak\tverdict\taudited_group\tbare_ink_evidence\tplaintext_effect\n1\tp133\tL02\t6\t88904\t88907\tconfirmed_ours\t88904\td5 is textbook open-cup 4 (identical to L01g1 08204 and L08g4 98654); lacks horizontal crossbar and bottom bar of Wierzcholski barred-Z 7\tpair 217: 04(ся)->07(л); зарся vs зарл (both garbled; target зарх)\n2\tp133\tL03\t6\t19923\t19?23\tgenuinely_ambiguous\t19923\td3 is heavily overwritten in dark ink (overlapping 2 and 9 strokes); bare ink cannot isolate a single final layer; left unchanged\tpair 133: 91(д)->?1(?); preserves д in дть (target два)\n3\tp133\tL04\t6\t56452\t56462\tconfirmed_ours\t56452\td4 is crisp open-left 5 with right-sweeping roof (matches d1 5 in same group, distinct from closed lower loop of d2 6)\tpair 87: 55(го)->56(си); preserves exact года vs broken сида\n4\tp133\tL06\t2\t47242\t4724?\tgenuinely_ambiguous\t47242\td5 is heavily overwritten dark (looped top plus thick dark horizontal baseline bar typical of 2 over 9 or 9 over 2); bare ink cannot override 2; left unchanged\tpair 121: 24(м)->?4(?); note 94 would yield ли (миллионов), but ink overwrite does not cleanly resolve to 9\n5\tp133\tL06\t5\t22181\t22187\tconfirmed_ours\t22181\td5 is textbook group-final top-flagged 1 (matches 12 agreed final 1s across pp. 133-135, e.g. 46391, 86281, 59301); lacks crossbar/base of barred-Z 7\tpair 94: 01(и)->07(л); preserves и in июпоя vs broken люпоя\n6\tp133\tL07\t1\t64241\t64247\tconfirmed_ours\t64241\td5 is textbook group-final top-flagged 1 (same-page final-1 ductus); lacks crossbar and wavy base of barred-Z 7\tpair 239: 01(и)->07(л); preserves и in могисявскому vs broken моглсявскому\n7\tp133\tL07\t2\t26368\t86368\tadopted_oranchak\t86368\td1 at 15x unclipped is a slanted closed figure-8: closed tilted upper oval, closed bottom-left teardrop loop, continuous up-right closing stroke into waist (matches agreed 8s in L02g2, L03g4, L07g2 d5), and zero downward-right exit tail (present on all 7 agreed p.133 2s)\tpair 12: 32(ин)->38(ро); repairs втоинго -> второго (+1 exact whole word: 40/69 -> 41/69)\n8\tp133\tL07\t6\t48381\t48?87\tconfirmed_ours\t48381\td3 is crisp open-left 3 (no vertical left spine of 5); d5 is textbook group-final top-flagged 1 (not barred-Z 7)\tpair 82: 93(п)->9?(?) and pair 111: 01(и)->07(л); preserves прошлого and три\n9\tp133\tL08\t1\t37870\t87870\tconfirmed_ours\t37870\td1 is open-top 3 whose lower curl terminates at the waist (lacks closed upper loop and bottom-to-top-right upstroke of same-group d3 8)\tpair 126: 38(ро)->88(бы); preserves ро in жрок (target марок) vs broken жбык\n10\tp133\tL08\t5\t59301\t52301\tgenuinely_ambiguous\t59301\td2 has a closed oval with rightward bottom hook entering d3 (parallels rightward-hooking 9 in immediately preceding L08g4 98654, yet sits at baseline height resembling looped-top 2); visually borderline, left unchanged\tpair 188: 99(да)->29(ти); keeping 59301 preserves exact передачи vs broken перетичи\n11\tp133\tL09\t1\t63372\t63872\tconfirmed_ours\t63372\td3 is crisp open-left 3, twin of immediately adjacent d2 3; zero closing left stroke of 8\tpair 110: 03(р)->08(ни); preserves exact три vs broken тнии\n12\tp133\tL09\t5\t39054\t59054\tconfirmed_ours\t39054\td1 is curved open-left 3; lacks vertical left spine and horizontal top roof bar of same-group d4 5\tpair 56: 63(че)->65(та); preserves че in четые vs broken татые\n13\tp133\tL09\t6\t96975\t96?75\tconfirmed_ours\t96975\td3 has closed oval and sub-baseline descender curling slightly right, matching same-group d1 9 (distinct from baseline-footed 2 and barred-Z 7)\tpair 158: 91(д)->?1(?); preserves д in дна (target два)\n14\tp133\tL12\t6\t65606\t05606\tgenuinely_ambiguous\t65606\td1 is heavily double-retraced in dark ink with both a full outer oval (0) and dark inner lower loop (6); bare ink cannot decide layer order; left unchanged\tpair 196: 46(о)->40(е); keeping 65606 preserves о in ше?оть (target шестого)\n15\tp133\tL13\t2\t30382\t30?82\tgenuinely_ambiguous\t30382\td3 lower two-thirds are obliterated by a solid black ink blot; bare ink cannot resolve; left unchanged\tpair 125: 73(ж)->7?(?); preserves second digit 3 of жрок\n16\tp133\tL15\t6\t19393\t19593\tconfirmed_ours\t19393\td3 is crisp open-left 3, exact twin of same-group d5 3; lacks left spine and top roof of 5\tpair 219: 23(н)->25(но); preserves exact нр vs broken нор\n'
CANONICAL_TSV_9162 = 'idx\tpage\tline\tcol\tmerged_ours\toranchak\tverdict\taudited_group\tbare_ink_evidence\tplaintext_effect\n1\tp134\tL02\t5\t73875\t73?75\tgenuinely_ambiguous\t73875\td3 is heavily overwritten (overlapping 8 and 0 strokes); left unchanged\tunused early indicator digit (d3 of body group 10); zero effect on 690-digit payload\n2\tp134\tL03\t6\t20439\t20489\tconfirmed_ours\t20439\td4 is open-top looped-bottom 3 (matches agreed 3 in L18g5 d2); lacks closed upper loop present on all agreed p.134 8s\tpair 18: 36(ко)->86(ы); preserves exact курскому vs broken курсыму\n3\tp134\tL05\t5\t31011\t31017\tconfirmed_ours\t31011\td5 is textbook group-final top-flagged 1 (identical to agreed L05g3 05031 two columns left on same line); lacks crossbar/base of barred-Z 7\tpair 68: 12(с)->72(ль); preserves с in реихстегега vs broken реихльтегега\n4\tp134\tL06\t2\t18200\t18100\tgenuinely_ambiguous\t18200\td3 has a thick closed dark upper loop (unlike plain diagonal interior 1 in same-group d1) but terminates sharply downward without the rightward baseline tail of typical 2s; visually ambiguous, left unchanged\tpair 256: 02(ны)->01(и); keeping 18200 preserves ных in амнивотированных vs broken амнивотированих\n5\tp134\tL06\t6\t18401\t18407\tconfirmed_ours\t18401\td5 is textbook group-final top-flagged 1 (matches L05g3 05031 and L05g5 31011); lacks crossbar/base of barred-Z 7\tpair 230: 01(и)->07(л); preserves exact пригодности vs broken пригодностл\n6\tp134\tL07\t5\t56045\t5604?\tgenuinely_ambiguous\t56045\td5 is obliterated by a heavy multi-stroke dark overwrite (5/6/7/8 tangle); left unchanged\tpair 254: 58(ва)->?8(?); preserves ва in амнивотированных\n7\tp134\tL11\t5\t09665\t09605\tconfirmed_ours\t09665\td4 has an open upper-right curved hood rising clearly above its lower loop (matches agreed 6 in L11g4 06529 immediately to its left, distinct from closed-apex 0 in d1 and L12g6)\tpair 171: 69(к)->09(х); preserves exact человеку vs broken человеху\n8\tp134\tL12\t5\t61210\t0?210\tgenuinely_ambiguous\t61210\tboth d1 and d2 are heavily overwritten in dark ink (d1 combines a wide overhanging 6-arch over a closed 0-oval; d2 is a thick retraced stem/loop); left unchanged\tpair 148: 69(к)->09(х) and pair 162: 01(и)->0?(?); keeping 61210 preserves exact заключающие and однои\n9\tp134\tL12\t6\t01401\t0401\tconfirmed_ours\t01401\tfive cleanly separated digits 0-1-4-0-1 at 8x with blank paper separating d2 (1) from the left cup of d3 (4)\t4-digit reading 0401 breaks 690-digit alignment; 01401 preserves exact alignment\n10\tp134\tL13\t6\t37353\t32853\tconfirmed_ours\t37353\td2 carries an explicit horizontal crossbar and wavy bottom bar (unmistakable barred-Z 7); d3 is open-left 3 matching d1 and d5 (the crossbar of d2 merely touches the left waist of d3)\tpair 325: 07(л)->02(ны) and pair 340: 36(ко)->86(ы); preserves exact трансбалта and копп\n11\tp134\tL14\t3\t20161\t20167\tconfirmed_ours\t20161\td5 is textbook group-final top-flagged 1 (matches L05g3 05031); lacks crossbar/base of barred-Z 7\tpair 167: 01(и)->07(л); preserves и in обысячи vs broken обысячл\n12\tp134\tL15\t3\t55220\t5?220\tgenuinely_ambiguous\t55220\td2 is obliterated by a heavy dark multi-stroke overwrite tangle; left unchanged\tpair 213: 05(вы)->0?(?); preserves exact выяснить\n13\tp134\tL15\t4\t48275\t48277\tconfirmed_ours\t48275\td5 is Wierzcholski group-final 5 (pixel twin of agreed L02g5 d5 5 with wavy roof and narrow curved stem, completely distinct from barred-Z 7 in immediately adjacent d4)\tpair 329: 95(ши)->97(то); preserves ши in нашин vs broken натон\n14\tp134\tL17\t2\t85128\t87128\tgenuinely_ambiguous\t85128\td2 is a heavy two-digit overwrite combining 5 and barred-7 strokes with an ink dot above; bare ink cannot decide layer order; left unchanged\tpair 332: 25(но)->27(ос); keeping 85128 preserves но in миноносцемло vs broken миосносцемло\n15\tp135\tL18\t4\t07251\t02251\tconfirmed_ours\t07251\td2 at 8x displays an explicit horizontal crossbar extending right across the stem plus wavy top/bottom bars of barred-Z 7 (matching L21g1, L22g4, L23g2; clearly distinct from unbarred d3 2 next to it)\tpair 152: 76(ю)->26(за); preserves exact заключающие vs broken заключазащие\n16\tp135\tL18\t5\t33881\t?3887\tconfirmed_ours\t33881\td1 is open-top 3 matching immediately adjacent d2 3 (not 0 or 6); d5 is group-final top-flagged 1 matching L18g4 final 1 on same line (not barred-Z 7)\tpair 210: 36(ко)->?6(?) and pair 268: 10(ме)->70(пе); preserves exact списков and имеются\n17\tp135\tL22\t1\t24241\t74241\tconfirmed_ours\t24241\td1 is crisp unbarred 2, exact twin of d3 2 in the same group; lacks crossbar of all p.135 barred-Z 7s\tpair 335: 21(ц)->71(бу); preserves ц in миноносцемло vs broken миноносбуемло\n18\tp135\tL22\t5\t51588\t57588\tconfirmed_ours\t51588\td2 at 12x is a razor-sharp unadorned straight diagonal 1 (matches L21g4 d3 and L23g2 d1 1s; lacks crossbar, wavy top, and wavy bottom bar of all p.135 barred-Z 7s; horizontal bar above is the roof of d1 5, matching d3 5)\tpair 299: 31(со)->37(же); таксо->также is the only #9162 diff improving Russian, but bare ink proves 51588 is a genuine 1921 clerk/telegraph slip (7->1), not a misreading\n'


def parse_groups(tx):
    return [l.strip().split() for l in tx.splitlines() if l.strip() and not l.startswith('#')]


def parse_tsv(tsv_text):
    lines = tsv_text.splitlines()
    hdr = lines[0].split('\t')
    return [dict(zip(hdr, l.split('\t'))) for l in lines[1:] if l.strip()]


def decode_swet(rows, key_json, table, overrides=None):
    order, F = key_json['order'], key_json['frame']
    groups = []
    for li, row in enumerate(rows, 1):
        for gi, grp in enumerate(row, 1):
            if overrides and (li, gi) in overrides:
                grp = overrides[(li, gi)]
            groups.append(grp)
    g = groups[1:]
    for c in F['counters']:
        g.remove(c)
    for x in F['spurious']:
        g.remove(x)
    body = []
    for x in g:
        body += [F['replace'].get(x, x)] if x != '.....' else ['?????'] * F['groups_for_dots']
    for i, x in F['inserted']:
        body.insert(i, x)
    body = body[:-3] + body[-1:]
    s = ''.join(x[:2] + x[3:] if i < 10 else x for i, x in enumerate(body))
    s = s[:len(s) - F['fill']]
    assert len(s) == F['digits'], (len(s), F['digits'])
    arr, p = [''] * len(s), 0
    for col in order:
        for i in range(col, len(s), len(order)):
            arr[i] = s[p]
            p += 1
    r = ''.join(arr)
    pairs = [(r[i:i + 2], table.get(r[i:i + 2], '?')) for i in range(0, len(r), 2)]
    return ''.join(t for _, t in pairs), pairs


def count_words(word_pairs, decoded_text):
    assert ''.join(a for a, _ in word_pairs) == decoded_text, 'word segmentation concat mismatch'
    words = [x for x in word_pairs if x[1] not in ('.', '"')]
    exact = sum(1 for a, b in words if a == b)
    return exact, len(words), len(words) - exact


def extract_tsv_fences(md_text):
    return [m.group(1) + '\n' for m in re.finditer(r'```tsv\n(.*?)\n```', md_text, flags=re.S)]


def main():
    # 1. Verify frozen SWET key table
    key_sha = hashlib.sha256(KEY_TSV.encode('utf-8')).hexdigest()
    assert key_sha == FROZEN_KEY_TSV_SHA256, f'key.tsv sha mismatch: {key_sha}'
    table = dict(l.split('\t')[:2] for l in KEY_TSV.splitlines()[1:])
    assert len(table) == 100

    # 2. Verify audit TSV tables and tallies
    rows_612 = parse_tsv(CANONICAL_TSV_9161)
    rows_616 = parse_tsv(CANONICAL_TSV_9162)
    assert len(rows_612) == 16
    assert len(rows_616) == 18

    def get_tally(rows):
        cats = ('confirmed_ours', 'adopted_oranchak', 'third_reading', 'genuinely_ambiguous')
        return {c: sum(1 for r in rows if r['verdict'] == c) for c in cats}

    t612 = get_tally(rows_612)
    t616 = get_tally(rows_616)
    assert t612 == {'confirmed_ours': 10, 'adopted_oranchak': 1, 'third_reading': 0, 'genuinely_ambiguous': 5}, t612
    assert t616 == {'confirmed_ours': 12, 'adopted_oranchak': 0, 'third_reading': 0, 'genuinely_ambiguous': 6}, t616

    # 3. Verify every audit row matches the merged transcription group at its exact (line, col)
    g612_b = parse_groups(TX612_BEFORE)
    g612_a = parse_groups(TX612_AFTER)
    g616 = parse_groups(TX616)
    assert sum(len(r) for r in g612_b) == 107
    assert sum(len(r) for r in g616) == 148

    overrides_612 = {}
    for r in rows_612:
        li = int(r['line'][1:])
        ci = int(r['col'])
        assert g612_b[li - 1][ci - 1] == r['merged_ours'], r
        assert g612_a[li - 1][ci - 1] == r['audited_group'], r
        if r['verdict'] == 'adopted_oranchak':
            overrides_612[(li, ci)] = r['audited_group']
        else:
            assert r['audited_group'] == r['merged_ours'], r
    assert overrides_612 == {(7, 2): '86368'}

    for r in rows_616:
        li = int(r['line'][1:])
        ci = int(r['col'])
        assert g616[li - 1][ci - 1] == r['merged_ours'], r
        assert r['audited_group'] == r['merged_ours'], r

    # 4. Deterministic SWET decryption before -> after
    dec612_b, pairs612_b = decode_swet(g612_b, K612, table)
    dec612_a, pairs612_a = decode_swet(g612_a, K612, table)
    dec612_ov, _ = decode_swet(g612_b, K612, table, overrides_612)
    assert dec612_b == EXPECTED_DEC612_BEFORE
    assert dec612_a == EXPECTED_DEC612_AFTER == dec612_ov

    # Confirm exact single-dinome transition (#12: 32 ин -> 38 ро)
    changed_pairs = [i for i, (p1, p2) in enumerate(zip(pairs612_b, pairs612_a)) if p1 != p2]
    assert changed_pairs == [12], changed_pairs
    assert pairs612_b[12] == ('32', 'ин') and pairs612_a[12] == ('38', 'ро')

    dec616_b, _ = decode_swet(g616, K616, table)
    assert dec616_b == EXPECTED_DEC616

    # 5. Exact whole-word counts (matching maintainer review counting rule)
    c612_b = count_words(W612_BEFORE, dec612_b)
    c612_a = count_words(W612_AFTER, dec612_a)
    c616 = count_words(W616, dec616_b)
    assert c612_b == (40, 69, 29), c612_b
    assert c612_a == (41, 69, 28), c612_a
    assert c616 == (40, 61, 21), c616

    # 6. In-place sibling-file byte-parity & hygiene assertions (skipped cleanly in empty TEMP)
    here = pathlib.Path(__file__).resolve().parent
    sibling_names = [
        'REPORT_swet_diff_audit.md',
        'ISSUE_DRAFT_swet_diff_audit.md',
        'swet_diff_audit_9161.tsv',
        'swet_diff_audit_9162.tsv',
        'swet_diff_audit_verified.json',
        'LICENSE',
    ]
    present = [n for n in sibling_names if (here / n).exists()]
    if present:
        assert len(present) == len(sibling_names), f'Incomplete packet directory: {present}'
        assert (here / 'swet_diff_audit_9161.tsv').read_bytes() == CANONICAL_TSV_9161.encode('utf-8')
        assert (here / 'swet_diff_audit_9162.tsv').read_bytes() == CANONICAL_TSV_9162.encode('utf-8')

        for md_name in ('REPORT_swet_diff_audit.md', 'ISSUE_DRAFT_swet_diff_audit.md'):
            md_bytes = (here / md_name).read_bytes()
            assert b'\r' not in md_bytes, f'CR found in {md_name}'
            fences = extract_tsv_fences(md_bytes.decode('utf-8'))
            assert len(fences) == 2, f'Expected 2 fenced tsv blocks in {md_name}, got {len(fences)}'
            assert fences[0].encode('utf-8') == CANONICAL_TSV_9161.encode('utf-8'), f'9161 TSV parity fail in {md_name}'
            assert fences[1].encode('utf-8') == CANONICAL_TSV_9162.encode('utf-8'), f'9162 TSV parity fail in {md_name}'

        vjson = json.loads((here / 'swet_diff_audit_verified.json').read_text(encoding='utf-8'))
        assert vjson['frozen_key_tsv_sha256'] == FROZEN_KEY_TSV_SHA256
        assert vjson['targets']['swet1921no612']['tally'] == t612
        assert vjson['targets']['swet1921no616']['tally'] == t616
        assert vjson['targets']['swet1921no612']['decryption_before'] == dec612_b
        assert vjson['targets']['swet1921no612']['decryption_after'] == dec612_a
        assert vjson['targets']['swet1921no616']['decryption_before'] == dec616_b
        assert vjson['targets']['swet1921no612']['words_before']['exact'] == 40
        assert vjson['targets']['swet1921no612']['words_after']['exact'] == 41
        assert vjson['targets']['swet1921no616']['words_before']['exact'] == 40
        assert vjson['targets']['swet1921no616']['words_after']['exact'] == 40
        mode = 'in-place (sibling TSV/MD/JSON byte-parity PASSED)'
    else:
        mode = 'standalone (empty-directory self-contained verification PASSED)'

    print(f'OK [{mode}]')
    print(f'  swet1921no612 (Cat #9161): 16 diffs -> {t612} | words 40/69 (58.0%) -> 41/69 (59.4%) [L07g2: 26368->86368, втоинго->второго]')
    print(f'  swet1921no616 (Cat #9162): 18 diffs -> {t616} | words 40/61 (65.6%) -> 40/61 (65.6%) [0 bare-ink fixes]')


if __name__ == '__main__':
    main()
