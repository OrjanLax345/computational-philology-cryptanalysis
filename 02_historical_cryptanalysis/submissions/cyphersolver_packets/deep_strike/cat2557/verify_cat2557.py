#!/usr/bin/env python3
"""Standalone, read-only verifier for Cat #2557 (ASF MAP XLIII doc. 14, 25 Jun 1486)
and its partially glossed sister letter (ASF MAP XLIII doc. 4, 5 Jul 1486) — "La Ciffera di Cappone".

Runs cleanly BOTH inside the packet directory (verifying exact parity with sibling
key.tsv and cat2557_verified.json) AND standalone from %TEMP% with 0 disk writes
and 100% Python standard library.
"""

import base64
import csv
import hashlib
import json
import os
import random
import statistics
import sys
import zlib
from collections import Counter

# Active Cappone key entries (0 zero-occurrence entries):
# [token, value, class, provenance, count_doc4_gloss_fit, count_doc4_bare_oos, count_cat2557_bare_oos]
KEY_DATA = [["4","a","letter","doc4_gloss_fit",4,39,18],["4c","a","letter","cat2557_cross_folio",0,0,167],["Sloop","a","letter","doc4_gloss_fit",2,0,31],["o","e","letter","doc4_gloss_fit",7,66,196],["b","i","letter","doc4_gloss_fit",8,40,149],["Qo","o","letter","doc4_gloss_fit",2,34,105],["ff","u","letter","doc4_gloss_fit",4,40,125],["++","c","letter","doc4_gloss_fit",3,22,5],["p","f","letter","key24_verbatim",0,0,10],["tri","g","letter","key24_verbatim",0,0,19],["h","h","letter","doc4_gloss_fit",2,29,18],["x","l","letter","doc4_gloss_fit",3,16,38],["&","m","letter","key24_verbatim",1,5,7],["uu","n","letter","key24_verbatim",5,29,156],["yb","p","letter","key24_verbatim",2,1,22],["q","q","letter","doc4_bare_oos",0,8,100],["n","r","letter","key24_verbatim",2,11,66],["s","s","letter","key24_verbatim",1,3,16],["6~","t","letter","key24_verbatim",2,17,57],["Odot","z","letter","cat2557_cross_folio",0,0,3],["HH","ll","double","doc4_bare_oos",0,1,32],["m^a","nn","double","key24_verbatim",0,0,6],["10~","ss","double","key24_verbatim",1,1,14],["tt","tt","double","key24_verbatim",1,0,1],["cr","cr","cluster","key24_verbatim",1,6,2],["x6","gl","cluster","key24_verbatim",0,5,11],["M","gr","cluster","key24_verbatim",0,3,8],["pp","pr","cluster","key24_verbatim",0,3,10],["6","st","cluster","doc4_gloss_fit",2,5,28],["ss","tr","cluster","key24_verbatim",0,2,30],["u^o","be","syllable","key24_verbatim",1,2,0],["u^a","bu","syllable","key24_verbatim",0,0,2],["+","ca","syllable","key24_verbatim",0,11,13],["*","ce","syllable","key24_verbatim",2,4,20],["1","ci","syllable","key24_verbatim",1,3,32],["co","co","syllable","key24_verbatim",0,0,1],["z","co","syllable","doc4_gloss_fit",1,8,39],["3~","cu","syllable","key24_verbatim",0,1,11],["m^o","da","syllable","key24_verbatim",0,0,3],["f","de","syllable","key24_verbatim",0,13,48],["8","di","syllable","key24_verbatim",2,9,65],["do","do","syllable","doc4_bare_oos",0,8,22],["c^o","du","syllable","key24_verbatim",0,0,6],["9","fa","syllable","key24_verbatim",1,13,26],["r","fe","syllable","key24_verbatim",2,2,12],["m^e","fo","syllable","key24_verbatim",0,0,1],["n^o","fu","syllable","key24_verbatim",1,1,1],["g-","go","syllable","key24_verbatim",1,1,16],["K","la","syllable","doc4_bare_oos",0,3,45],["y^a","la","syllable","key24_verbatim",0,1,3],["capF","le","syllable","doc4_bare_oos",0,7,9],["capG","le","syllable","cat2557_cross_folio",0,0,15],["q-","le","syllable","doc4_gloss_fit",1,3,1],["5","lu","syllable","doc4_gloss_fit",1,3,2],["c^e","ma","syllable","key24_verbatim",1,5,17],["o-","me","syllable","key24_verbatim",1,4,28],["v~","mi","syllable","key24_verbatim",1,3,17],["5^1","mo","syllable","key24_verbatim",1,9,16],["m^1","na","syllable","key24_verbatim",0,4,25],["capB","na","syllable","cat2557_cross_folio",0,0,2],["c^w","ne","syllable","key24_verbatim",0,10,28],["7^m","ni","syllable","key24_verbatim",0,0,9],["8^o","no","syllable","key24_verbatim",3,9,59],["5~","nu","syllable","key24_verbatim",0,0,2],["3^a","pa","syllable","key24_verbatim",0,2,8],["z^m","pe","syllable","key24_verbatim",0,6,34],["9^n","pi","syllable","key24_verbatim",0,6,13],["1^a","po","syllable","key24_verbatim",1,5,15],["4~","pu","syllable","key24_verbatim",0,0,2],["g^a","qua","syllable","key24_verbatim",0,6,14],["8^v","re","syllable","key24_verbatim",1,15,56],["a","ri","syllable","key24_verbatim",2,5,35],["3^m","ro","syllable","key24_verbatim",0,7,11],["5^m","sa","syllable","doc4_gloss_fit",1,4,18],["g^s","si","syllable","key24_verbatim",0,9,32],["20~","so","syllable","doc4_gloss_fit",2,1,21],["8^w","ta","syllable","key24_verbatim",1,5,15],["a^n","te","syllable","key24_verbatim",6,15,33],["ob","ti","syllable","key24_verbatim",0,1,40],["n^a","to","syllable","doc4_gloss_fit",2,10,28],["hb","tu","syllable","key24_verbatim",0,0,2],["x^u","va","syllable","key24_verbatim",0,0,2],["x^o","vi","syllable","key24_verbatim",0,0,7],["x^~","xi","syllable","doc4_gloss_fit",1,0,6],["=","za","syllable","key24_verbatim",1,1,1],["zi","zi","syllable","key24_verbatim",0,0,6]]

LINES_DOC4_FIT = [["12r_L01","b Qo ff b 4 ff o ff Qo s cr b yb n^a 5^1 x n^a 4 5 uu g- o 6~ q- x o tt 8^v v~ 20~ 8^o 6 4 a^n b uu a^n n * yb a^n o 6~ u^o uu ++ h o n^o 10~ b 8^o b uu 1 r a Sloop 9 ++ a^n 20~ 8^o","iouiaueuoscriptomoltoalungoetlelettremisonostateintercepteetbenchefussinoinciferiafactesono"],["12r_L02_fit","6 4 a^n 8 * r a Sloop a^n o ff b z 5^m 8 & 1^a n 8^w uu = c^e x^~ o- ++ h o b x","statediceferiateeuicosadimportanzamaximecheil"]]
LINES_DOC4_OOS = [["12r_L02_oos","6~ + ff Qo 9 ff 4 3 Sloop^a 8^v o + uu g^a ++ h o c^e 9 o b x 3 y^a 4 capF 5^m 9^n","tcauofaua<3><Sloop^a>reecanquachemafaeil<3>laalesapi"],["12r_L03","K x ss Qo ++ h o b Qo ff b ++ h b o ff ff Qo & + uu = 5^1 x n^a o- 8^v n^a 8^w uu n^a ++ h o b x o- + b uu a^n g^s r a^n c^w ff Qo c^e 9 z uu a^n","laltrocheiouichieuuomcanzamoltomeretotantocheilmecaintesifeteneuomafaconte"],["12r_L04","uu n^a o x ff o 3^m o a f z g^a g^s b f h Qo ++ 4 & 4 s o x o- + c^e 9 b f + o n^a ++ h o g^a o 6~ o c^w c^e 9 z uu a^n n f x K uu","ntoelueroeridecoquasiidehocamaselmecamafaidecaetochequaetenemafaconterdellan"],["12r_L05","ob o 8 8^o z^m n ++ h o + ff 5^m 5 & b o 6~ c^w n^o + g 8^v o 3~ n o 6~ M 4 8 f x g^s M o 8^w a Qo o h 4 v~ pp o q- 4 n^a ff o c^w g- & b ff 4","tiedinoperchecausalumietnefuca<g>reecuretgradidelsigretarioehamipreleatouenegomiua"],["12r_L06","z^m n ++ h o q ff 4 uu do ff Qo 9 8^v ff 5^1 z 5^m 4 x 8^v capF 9 8 8^v 4 5 b g^a ++ h o pp Qo ff o 8 o 6~ f b z^m n 4 x ss 4 ff b 4 6~ Qo 8^v 3^m","perchequandouofareumocosaalrelefadirealuiquacheprouedietdeiperaltrauiatorero"],["12r_L07","[Post_scripta] h Qo 4 f 9 4 x6 b 4 n^a [auentato] 8 q ff 4 uu n^a ff o s cr b yb n^a o 6~ ff Qo 9 ++ h o b Qo 4 3^m q- q ff o 6 Qo ++ h o ff Qo b","[Post_scripta]hoadefaagliato[auentato]diquantouescriptoetuofacheioarolequestocheuoi"],["12r_L08","a^n cr m^1 a^n 5^1 do ++ h o [procurato] m^1 o 6~ 5^1 do q ff Qo b capF m^1 o 6 4 6~ o o 6~ q ff o 6 Qo v~ 3^a 8^v g^s 4 q ff o Qo capF x6 b 9^n 4 * 8^v b o z^m n","tecrnatemodoche[procurato]naetmodoquoilenaestateetquestomiparesiaqueoleglipiacereieper"],["12r_L09","++ h o 8 * 1^a b capF 9 1 4 a^n b uu 5^1 do ++ h o 8^o uu g^a 5^m 9^n ff o uu q- uu 5 b z^m n ++ h o b x g^s M o 8^w a Qo 8^o uu capF b uu a^n uu f 1 8 o","chedicepoilefaciateinmodochenonquasapiuenlenluipercheilsigretariononleintendecidie"],["12r_L10","cr o do g^s 4 c^w * 10~ 4 a Qo capF 9 1 4 a^n a f x 4 x6 b 4 8^v 4 ff n x + o 6~ h 4 9^n ff b ff 5^1 8^v g^s z ++ h o b Qo 8^o uu cr o f o 6~ ++ h o h 4","credosianecessariolefaciateridelagliareaurlcaethapiuiumoresicocheiononcredeetcheha"],["12r_L11","1^a ff b ff n c^e K b uu 6~ n ff ++ h o b Qo c^w f x 1^a uu 8^w 8^o ff Qo b b uu a^n uu f a^n b x s 20~ 8^o 8 pp Qo ff o f a^n 4 q ff o HH Qo ff b","pouiurmalaintrucheionedelpontanouoiintendeteilssonodiprouedeteaquelloui"],["12r_L12","3^a 8^v 6~ 4 o- 1^a a^n uu do z uu v~ Qo h Qo 8^o 8^v o 6~ ff Qo 6 3^m z 5^1 do m^1 a^n g^s + uu g^s Qo ++ h o c^w h 4 3^m 9^n 4 * 8^v o 6~ 8^o uu cr o","paretamepotendoconmiohonoreetuostrocomodonatesicansiocheneharopiacereetnoncre"],["12r_L13","8 4 a^n ++ h o b Qo 8^o uu ff Qo x6 b 4 u^o c^w 4 x [tampator] ++ h o cr o do ff Qo 9 n x6 b u^o c^w 9^n ff ++ h o h ff Qo 5^1 g^a b uu","diatecheiononuogliabeneal[tampator]checredouofarglibenepiuchehuomoquain"],["12r_L14","q ff o 6 Qo + & 1^a o 6~ z^m 3^m 9 o b c^w z uu 4 5^1 8^v r 3^m n^a 8^w [Raccomandomj_alla_M.V._que_bene_ualeat]","questocampoetperofaeineconamoreferotota[Raccomandomj_alla_M.V._que_bene_ualeat]"]]
LINES_32R = [["32r_L01","[Piero_Vetorij_mi_scriue] revC uu Qo uu 1^a 10~ Qo g^s 8^o c^w g- 8^w 8^v c^e 9 z uu a^n uu n^a [?blot_or_1] z^m n yb o 9 6^a o","[Piero_Vetorij_mi_scriue]<revC>nonpossosinonegotaremafacontento[?blot_or_1]perpefa<6^a>e"],["32r_L02","q n^a o z 4 v~ 1^a o c^w 9 m^o 4 x z uu ss 4 a Qo 8^o uu [?tall_stroke] pp o * f z^m 3^m uu c^o c^o uu ++ 4 m^1 q a 6","qtoecoamipoenefadaalcontrarionon[?tall_stroke]precedeperonduduncanaqrist"],["32r_L03","8 q ff o ++ b z uu yb b revC 4 q 8^v q z m^a o 10~ revC c^w ff Qo g- ss b 8 n^a K 8^o 20~ 8^o q n f uu o 6~ s q","diqueciconpi<revC>aqreqconness<revC>neuogotriditolanosonoqrdenetsq"],["32r_L04","7 b ff b ff 4 c^o uu a^n K Qo o q- 4 [bocharo] g- cr b ff o 8^o uu g^a a^n uu q pp Qo o 6~ * 8 3","<7>iuiuaduntelaoelea[bocharo]gocriuenonquatenqproetcedi<3>"],["32r_L05","7 8 q uu v~ 9 3^a * K zi 1 4 5^1 q 8^v 4 5 6 o 8 6 4 6^a o uu 8 4 5^1 q HH Qo o 8^v 4 o g^s q 6^a Qo","<7>diqnmifapacelaziciamoqrealustedista<6^a>endiamoqlloereaesiq<6^a>o"],["32r_L06","b x z uu ss 4 a Qo o g^s z^m m^1 n^a 1 8 8 4 yb o 7^m 8^v uu 5^1 uu n^a n revC 4 q ff b o 1^a n","ilcontrarioesipenatocididiapenirenmontor<revC>aquiepor"],["32r_L07","8^w c^o uu o 6~ 8^o o- a 20~ 8^o o- 4 o 6~ 8 m^1 q Sloop [contadino] * m^1 a uu M 4 x q ob p 6~","tadunetnomerisonomeaetdinaqa[contadino]cenaringralqtift"],["32r_L08","[letere_rospighno_della_pugna] o 3^a 8^v pp yb a Qo y^a 4c 5^1 ff o s tt q ff b z^m n [Pechorarij]","[letere_rospighno_della_pugna]epareprpriolaamouesttquiper[Pechorarij]"],["32r_L09","z^m + 9^n n^a [?crossed_t] 8^v K 3^a * zi 1 20~ 8^o f uu ss Qo b uu ff b K n^m z^m n yb capG 8 p b 5 x^~ 8^w 4c 8^v 1 20~ 8^o z o- ss b o 8 m^1 9","pecapito[?crossed_t]relapacezicisonodentroinuila<n^m>perpledifiluxitaarecisonocometriedinafa"],["32r_L10","Sloop yb o a z n 8 uu x ss b x6 o b 9^n x6 o 4c b uu 3~ 3^m 9 o 6 g^s x b 8^w K Qo 8^o b 7^m Qo c^w 3 4c o 6~ b do zi 8^o uu f a","apericordinltrigleipigleaincurofaestsilitalaonoinione<3>aetidozinonderi"],["32r_L11","5^1 ff o 8^v b o uu q ff o HH Qo x6 b ff 4c z^m n 4c 7^m 5^1 20~ 6 20~ yb o y^a f b 4c 8 8^v 9^n o 3^m 8^o uu q o 8^o uu 8 ++ *","mouereienquellogliuaperanimosostsopeladeiadirepierononqenondicce"],["32r_L12","revC Qo q 6^a Qo 9^n ff yb o 8^o uu r x^u z uu ss 1^o c^w c^e o ss Qo 9 Qo 9 3^m 4c a 4c~ tri m^1 8^v 4c HH 4c m^1 [?blot] 9 f ob c^w x","<revC>oq<6^a>opiupenonfevacontr<1^o>nemaetrofaofaroari<4c~>gnareallana[?blot]fadetinel"],["32r_L13","a^n & 1^a capF o- a 8^v ff 4c capF g- s 5^m b c^e 8^o uu 4c HH o ff Qo 8^o c^w b uu a^n 20~ K z uu 8 ob c^w 3 4c K q ff q 9","tempolemerireualegossaimanonalleuononeintesolaconditine<3>alaquqfa"],["32r_L14","[Cognito_assaj] o b uu o p o b Qo q ff o 6~ 4c yb 9 6~ b o z^m a n K z^m n s b x^~ n^o 6 Sloop m^a o q z g^s [?blot] f 7^m","[Cognito_assaj]einefeioquetapfatieperirlapersixifustanneqcosi[?blot]deni"],["32r_L15","x^u 1 g^s & pp o c^w HH o 8 g- 4c a^n ob 5^m f m^a Qo q ff x o- uu 8^w a^n b uu 5^1 do yb o ob 4c z^a tri m^1 8 8^v 8 do","vacisimprenelledigoatetisadennoqulmentateinmodopetia<z^a>gnadiredido"],["32r_L16","capG 9 o 4c ff b K a^n o 6~ q ff 4c uu do capG a Sloop 6 o 8^o uu b 7 6 Qo 8^o g^a z v~ uu b 9 4c M b uu 8^v ob 4c v~ [?blot] m^1 b 7","lefaeauilateetquandoleriastenoni<7>stonoquacominifaagrinretiami[?blot]nai<7>"],["32r_L17","8^v & o- 10~ o 8^v 4c = z 1 m^1 q 6 o 3~ 8^v 7 h b o 6~ o- x f h Qo b x y^a v~ capG o 6~ 8^w uu n^a 9^n ff q ff 4c uu n^a","remmessereazacocinaqstecure<7>hietmeldehoillamileettantopiuquanto"],["32r_L18","q q ff ss n o- 8^o a g- z^m b Qo z c^w 10~ Qo 8 6 b uu 5^1 x yb b Qo v~ 20~ 8^o a x b Qo 4c 8 8^v do ob","qqutrrmenorigopeioconessodistinmolpiomisonorilioadiredoti"],["32r_L19","8^o [?blot] o 9 q a^n q ff o 6~ Qo z uu n^a yb q ff b 5^n 4c pp Qo * f 8^v z x a^n & 1^a o 6~ g^s ff Qo b K uu","no[?blot]efaqtequetocontopqui<5^n>aprocederecoltempoetsiuoilan"],["32r_L20","a^n uu f a^n 4c x ss b a uu ob ss ob x^~ 4c a^n b uu o 4c o Qo 8^v o 6~ g^s o uu m^1 a 8^o uu ss b g^s n ss b","tendetealtririntitrtixiateineaeoreetsiennarinontrisirtri"],["32r_L21","Sloop m^a Qo g^a 6 b o Sloop c^w HH o s 4c 7 HH f HH Qo [vsurario] z^m uu 5^m uu do 20~ f 8 pp o g^s uu a^n 4c x","annoquastieanellesa<7>lldello[vsurario]pensandosodedipresinteal"],["32r_L22","q b Qo g- ff Qo o 6~ q ff 4c uu do 8^o uu 1^a ss 4c 4c z uu 1 4c 8^v f ff Qo g- ss b o 6~ f x^o 4c x ss b c^w uu","qiogouoetquandononpotraaconciaredeuogotrietdevialtrinen"],["32r_L23","Sloop + 9 c^w 4c HH o n g^s yb 20~ 8^o c^e uu + g^s a z [?blot] n f 8^v uu 1 8 q ff o HH Qo ob 8 uu g^s q b Qo","acafaneallersipsonomancasirico[?blot]rderencidiquellotidinsiqio"],["32r_L24","9^n ff yb 8 q ff o HH Qo g^s q yb n^a o 6~ z^m 3^m revC 8^o uu K tri ff 4c n f 8^v b z x^~ z^m n f z^m o 6 6 q o 6~ z^m n","piupdiquellosiqptoetpero<revC>nonlaguardereicoxiperdepeeststqetper"],["32r_L25","q 5^v 9 Sloop 8^v K M 7 4c 4c Qo tri 5~ uu Qo q 8^v b Qo tri uu z 5^m 1^a 10~ b Sloop capG c^e 10~ b c^o capG 7 z g^s pp b uu 1 9^n 4c a^n","q<5^v>faarelagr<7>aaognunoqreiogncosapossialemassidule<7>cosiprincipiate"],["32r_L26","o 6~ Sloop b 4c pp Qo o- 10~ o b x [Contadino] 3 * HH 4c b uu 3 q ff o o- 4c 3~ * o 6~ Qo Sloop K ff ff Qo 9 z^m","etaiapromesseil[Contadino]<3>cellain<3>quemeacuceetoalauuofape"],["32r_L27","n c^e 8^o 8 s uu x^~ tri 8^o 8^v 4c g- + 7 Qo o 6~ Qo Sloop z^m n f [Villano] 8 5^m uu n^a 4c tri 8^o capF o 6~ Qo Sloop z^m n","rmanodisnxignoreagoca<7>oetoaperde[Villano]disantoagnoleetoaper"],["32r_L28","9 b g^a 4c co 4c b uu o p a 6 Qo revC Qo 8^o ob ob 4c yb x^o 4c g- z^m 6 4c a g- 1^a g- 8^w 8 [laghrime] o 6~ q 8^v","faiquaacoainefristo<revC>onotitiapviagopestarigopogotadi[laghrime]etqre"]]
LINES_32V = [["32v_L01","g^s z uu do 4c Sloop 8 K o- g^s b x [~~Podesta~~] [Senatore] ff b o c^w z o- o x^o b tri o f 1 ff Qo x 4c","sicondoaadilamesiil[~~Podesta~~][Senatore]uienecomeeviigedeciuola"],["32v_L02","Sloop b x o s capF g^s 8^o uu ff capB c^w 4c do tri 7 5^1 do b uu ff do 10~ o Sloop 8 4c uu a^n [ch] f 4c g- z^m 6 q","aileslesinonunaneadog<7>modoinudosseadiante[ch]deagopestq"],["32v_L03","capG r ss o yb h o o 6~ n^a 8^v HH o g yb h o K q ff b K x^o p o Sloop o- v~ K q uu ob o 3^m c^e 7 ss o","lefetrepheettorelle<g>phelaquilavifeamemilaqntieroma<7>tre"],["32v_L04","r^a K 4c o 6~ s b 4c uu yb h o c^w q 8^v b o o- v~ K o 6~ z uu o- g o 4c 7 b b uu x ff o g- o 6~","<r^a>laaetsianpheneqreiememilaetconme<g>ea<7>iinluegoet"],["32v_L05","b uu 8^w capG 3~ ff Sloop g^s x6 4c 4~ 8^v b x q ff 4c n n^a o- 8^o 9 uu a^n 8 8 b [ch] o x6 b q Sloop K 3^a * 4c g Qo","intalecuuasiglapureilquartomenofantedidii[ch]egliqalapacea<g>o"],["32v_L06","5^1 do o 6~ 8 4c do q^o do K z uu f 5^1 4c do c^w 8 q ff o 6 b o- 4c [Villanj] K ff 4c ob + Sloop p 8^v HH 4c","modoetdiado<q^o>dolacondemoadonediquestimea[Villanj]lauaticaafrella"],["32v_L07","o- 10~ o 8^v q b 4c z 1^a 1 z^m 7 h 4c [ch] 4c 8^w uu a^n K ff Qo x^o 4c uu ff o 8^v q ff o 6 Qo h Qo 8^o 8^v o 6~","messereqiacopocipe<7>ha[ch]atantelauovianuerequestohonoreet"],["32v_L08","[ch] o x^~ q 7 4c z^m n capG c^e 7^m 8 5^m uu n^a 4c uu tri 8^o capF o 6~ ff o g z ff Qo uu capG 5^m uu b HH o 6~","[ch]exiq<7>aperlemanidisantoangnoleetue<g>couonlesanillet"],["32v_L09","g 4c [ch] o 5^m 8 o- uu ob + n^a K tri ff o g 4c o n 4c x o ss Qo 8^o uu z^m uu 5^m o x g^a tri 8^o 8^v ff b n","<g>a[ch]esadimenticatolague<g>aeraletrononpensaelquagnoreuir"],["32v_L10","d uu Qo 1 q 5^1 a 8^v 8 q o- o 6~ 8 g^s a^n K q 1 4c 5^1 4c uu uu 8^v b x ff b 8^o [ch] o * f HH q q q ff q","<d>nociqmorirediqmeetdisitelaqciamoannreiluino[ch]ecedellqqquq"],["32v_L11","c^e q x^o ff m^1 z & 3^a 10~ o c^w 8 q ff o 6 b 1^a ff o a [fideli_et] 4c p o yb n b Qo m^1 ob q uu ob 8 c^e n","maqviunacompassenediquestipoueri[fideli_et]afeprionatiqntidimar"],["32v_L12","Odot Qo 7 Qo [ch] r^a ff o uu g- 8^o b uu m^1 uu Odot b 9^n 4c tri c^w uu do [Scusandosi_ch_no_possono]","zo<7>o[ch]<r^a>uengonoinnanzipiagnendo[Scusandosi_ch_no_possono]"],["32v_L13","z^v o p o Qo 8^v K q o- o 6~ 9 8^o uu 20~ f 3^m z uu ss 4c 8 8 o x c^o n yb h o g^s 4c do q do b Qo^v b o n c^e 6~ b m^1","<z^v>efeorelaqmeetfanonsoderocontradidieldurphesiadoqdoi<Qo^v>iermatina"],["32v_L14","K * uu o b Qo q b 4~ K z & 3^a 1 tri uu 4c [et_a_conciossj_Col] + 9^n 8^w 8^o 4c [presenti] r 4c uu n^a K m^a Qo","laceneioqipulacompacigna[et_a_conciossj_Col]capitanoa[presenti]feantolanno"],["32v_L15","o 6~ n g^s 8 uu n 10~ b o- 4c n^a z^m [?blotted_glyph] b g z^m 6~ Qo 8 x^o n m^1 n do 4c^m * HH 4c b [ch] o f 8 o 1 [Tempe]","etrsidinrssimeatope[?blotted_glyph]i<g>petodivirnardo<4c^m>cellai[ch]ededieci[Tempe]"],["32v_L16","[rato] f b uu 9^n + ff 4c 1 [Et_se_bisognera_mandereno_a_quelle_uettouaglie] ff o b ++ 7 g^o tri 4 8 uu","[rato]deinpicauaci[Et_se_bisognera_mandereno_a_quelle_uettouaglie]ueic<7><g^o>gadin"],["32v_L17","1 c^e uu a^n uu m^1 a capG 4c capG o 20~ 8^o u^a 4c n f 4c HH ss s n ff o f a^n [ch] o p o 6 b q Qo g^s x b 8^v","cimantennarilealeesonobuardealltrsruedete[ch]efestiqosilire"],["32v_L18","8 q ff o 6 b 8 20~ n 8 7^m b uu o p o b Qo f 8^v uu Odot Qo m^o uu uu a^n ff b ff m^1 8 q ff o 6~ o ss o","diquestidisordiniinefeioderenzodannteuiunadiquetetre"],["32v_L19","r g^s Qo 3~ * Qo M 4c & ff o uu g Sloop Qo ff Qo * f 8^v z x a^n uu 1^a o 6~ 8^o uu 8^v g^s o uu q","fesiocuceogramuen<g>aouocederecoltenpoetnonresienq"],["32v_L20","ff o b [?struck_glyph] ff o b 3 b 4c [chome_uolessimo_dire] 4c b uu Sloop tri uu 4c n g^a 8 5^m x ff 4c n g^a 4c Qo r uu","uei[?struck_glyph]uei<3>ia[chome_uolessimo_dire]ainagnarquadisaluarquaaofen"],["32v_L21","5^1 do g^s 3^a * 8^o uu g^s x o [Aghuzzo] a^n uu 4c b x r n 5^1 [uteranno_Coloro] K q o- 1 6~ n b r c^w","modosipacenonsile[Aghuzzo]tenailfermo[uteranno_Coloro]laqmecitrifene"],["32v_L22","4c [intender_il_bisognio] 4c z o- 4c n [?blotted_K] 1 4c HH ff b [di_ualdelsa] 5~ HH 4c a^n uu a^n 8^v 8^o c^w ff b 1 4c z 6~ o","a[intender_il_bisognio]acomear[?blotted_K]ciallui[di_ualdelsa]nullatenterenoneuiciacote"],["32v_L23","8^v 5^1 4c q ff 4c 6~ 3^m Qo 1 uu q ff o v~ x6 4c 4c m^e b pp o 4c n^a [Temperato] zi ff b a 1 o 9 4c 1 c^e uu 8 q","remoaquatroocinquemiglaafoipreato[Temperato]ziuiriciefaacimandiq"],["32v_L24","a^n o- 4c M uu 6 q n f M Qo 10~ b o 6~ K 3~ 4c f q uu ob zi f g^s n ff b n ob [pch_a_ogni_modo]","temeagrnstqrdegrossietlacuadeqntizidesiruirti[pch_a_ogni_modo]"],["32v_L25","z^m n K 3~ 4c o 8^o g M n 5^m ob 9^n ff ob o- v~ K [perhore] [ch] x6 zi 4c ff o 8^v [et_ogni_modo_me]","perlacuaeno<g>grrsatipiutimemila[perhore][ch]glziauere[et_ogni_modo_me]"],["32v_L26","[glauete_a_rendere] 4c n o uu f 8^v [Sicch] z^m n q ff o 6 b 3^a 4c [tanto_sara] ff m^1 1 6~ 4c 8 [pros-]","[glauete_a_rendere]arendere[Sicch]perquestipaa[tanto_sara]unacitadi[pros-]"],["32v_L27","[cuttj] ss o v~ K [oltre] q q f o HH b [ch] [ogni_modo] c^e ff o a^n 4c uu 8^v [ch] b uu g 6~ Qo 5^m 8^v b Qo 8^o 1 n","[cuttj]tremila[oltre]qqdeelli[ch][ogni_modo]maueteanre[ch]in<g>tosareionocir"]]
LINES_33R = [["33r_L01","yb h 4c q ff 4c 6~ 3^m v~ K 1 uu q ff o * uu n^a [Et_aogni_modo_amano_amano] c^w ff capB c^w K x ss 4c","phaquatromilacinquecento[Et_aogni_modo_amano_amano]neunanelaltra"],["33r_L02","c^e f HH o M uu b q n f 20~ r 8^v 8^v a^n q o b + z 6 6 [et_diquelle_uacche_sene_piglera_partito]","madellegrniqrdesoferereteqeicacostst[et_diquelle_uacche_sene_piglera_partito]"],["33r_L03","c^e q ff o HH Qo 8^o uu q 8^v a^n 5^m a Sloop + g- Qo c^w 8 uu 8^v f s 5^m 4c 4c x ss b 8 8^o uu q 8^v ob z^m n f n ff b q ff o","maquellononqretesariacagoonedinredessaaaltridinonqretiperderuique"],["33r_L04","HH Qo 4c ff o a^n q 6~ Qo b uu g^a 8 4c Qo a Sloop Qo ff ff b ff Qo * f n^a uu 8^v 4c ff b 20~ 8 9 6~ Qo [accio]","lloaueteqtoinquadiaoriaouuiuocedetonreauisodifato[accio]"],["33r_L05","[habbiate] u^a Qo m^1 b uu m^o n c^e ob Qo c^w 8 9 6 o capG z o- 8^o o n^a o b x [Buono] h 4c 4c z n uu n^a h 4c ff o","[habbiate]buonaindarmationedifastelecomenoetoeil[Buono]haacorntohaue"],["33r_L06","8^v o ss o uu 8^w v~ K [Prosentij] 20~ 8^o b uu f HH 4c m^1 ff o [et_partimo_diquidj] o * uu 9 Qo 7^m q m^a Qo","reetrentamila[Prosentij]sonoindellanaue[et_partimo_diquidj]ecenfaoniqnno"],["33r_L07","K pp Qo o- 10~ 4c [et_rifare_atutte_ledette] 4c [?cancelled_q] 8^o ff 4c ob 9^n x6 Qo uu Qo o z^m tri 7^m [Aroci?]","lapromessa[et_rifare_atutte_ledette]a[?cancelled_q]nouatipiglonoepegni[Aroci?]"],["33r_L08","[glone] 8 do 8 1 v~ K capF g^s n ff Qo 8^o [Iuillanj_de] [?loop_j_or_sect] 4c q ff 4c K c^w q b n s 4c r v~ K o x q ff 4c capG b n","[glone]didodicimilalesiruono[Iuillanj_de][?loop_j_or_sect]aqualaneqirsafemilaelqualeir"],["33r_L09","s 4c x6 b 4c q ff 4c g^a ff Qo a^n 6~ 4c n^a hb g^s q 3~ * z^m n f a Sloop q ff 4c g^a 9 6~ 4c s ob 8 o uu ob 4c","sagliaquaquauotetatotusiqcuceperderiaquaquafatastidientia"],["33r_L10","[di_martino] z^m n h 4c ff o 8^v ff 7 o HH 4c n^a ob 20~ HH o ff 4c n^a [Il_Cancelliere] ff o uu ob v~ K c^w","[di_martino]perhauereu<7>ellatotisolleuato[Il_Cancelliere]uentimilane"],["33r_L11","+ ff 4c f x6 ff 3 1 [Gloratorj_dello_delre_dispagnia_hanno_chome_Eurgonj_delui_Careio]","cauadeglu<3>ci[Gloratorj_dello_delre_dispagnia_hanno_chome_Eurgonj_delui_Careio]"],["33r_L12","capF 20~ HH o 1 8^w 8^o f HH 4c b uu ff o 6~ 6 20~ a Sloop ob s b 20~ HH o 1 8^w capF 3^m f HH 4c 3~ 10~ 4c 8^w ob x ff m^1 z","lesollecitanodellainuetstsoriatisisollecitalerodellacussatatilunaco"],["33r_L13","5^m ob x 4c x ss 4c h 4c tri ff 6~ b ob 4c b uu g^s ff o r ob b 8^o HH b ss 4c 6~ ++ 8^o b h 4c ob 4c s z^m n","satilaltrahagutitiainsiuefetiinollitratcnoihatiasper"],["33r_L14","r ob h Qo 3~ ff a Sloop 6 1 uu Qo uu Qo uu g^a q 1^a uu 4c [Questa_lra_Scripta_isino_addi_xxiiii]","fetihocuuriastcinononquaqpona[Questa_lra_Scripta_isino_addi_xxiiii]"],["33r_L15","[questa_mattina_siamo_axxvj_et_quello] z 7 Qo g^a o 1^a b f cr b ff Qo 4c 8 o 1 h Qo + 3^m o n m^1 a","[questa_mattina_siamo_axxvj_et_quello]co<7>oquaepoidecriuoadiecihocaroernari"],["33r_L16","g^a b 4c 8^o 4c 9^n ob x6 4c 8^o [pquanto_Sitenda_pche_sidimostrera_Aghuto_et_acompagnato] 8^o a n g^a","quaianoapitiglano[pquanto_Sitenda_pche_sidimostrera_Aghuto_et_acompagnato]norirqua"],["33r_L17","4c 8^o + ff 5^m f 8 20~ n 8 7^m [Eglie_stato_ame_uno] y h o ff b o c^w 4c ff Qo b ob n^a y h o a Sloop","anocausadedisordini[Eglie_stato_ame_uno]<y>heuieneauoitito<y>heria"],["33r_L18","ff [chome_anoj_et_alloro] ff b b x o 8 n^a v~ tri 8^o capF ob 3~ n q a Sloop ff ff b r m^1 z 5^m b a uu 1^a n 8^w uu","u[chome_anoj_et_alloro]uiileditomignoleticurqriauuifenacosairinportan"],["33r_L19","a^n K q ff 4c capG [laquale_conducendo_glio_promesso] q ff 4c uu n^a z^m n ff m^1 f ob 6~ 4c 5^m a Sloop b uu","telaquale[laquale_conducendo_glio_promesso]quantoperunadetitasariain"],["33r_L20","q ff o 6~ 4c hb [mi_parerebbe_buona_spesa] ob 9 6~ Qo o z^m n b uu ss Qo do 6~ Qo 8 g^s a Sloop 6~ Qo","quetatu[mi_parerebbe_buona_spesa]tifatoeperintrodotodisiriato"],["33r_L21","uu 1^a uu ss b o s K","npontriesla"]]

QUAD_FLOOR = -7.4263
QUAD_B64 = (
    "eNpVvVmO8zAWrLmXeq4G0tbcu6ElWUlA00+JQCEveu9NRsQxfR8/aKY4nJn/5z/+2Of//L//z7N6/jz++59pXldS0/73PwkcqPpp"
    "/vufOF836Vn/9z/bvIuGn//+5186CKqHKl2337xn80zH0mW8y/AYMl04Vj+qGtfheXXTPzI5Uten57n1Dpma56PPT+ebNXXNJ3hS"
    "n465fTpA3fOB55GGZ/ff/9zpA0ld/iKd2f406V3ueN+k9iffhde1z/zW6TXx9LbJ7TIe/Nq2qRO59PGg9tnnY9tMqvEufLO2bfN7"
    "3rpnN6Rjvy7yzL7NT3e65/BMb3Zc/Np2aNOZpws61j1zS/A/tEP+2tQQvMswpLs4/ZXuh//B4c26R36zM/CvdI86tcTlFx2rB7SZ"
    "I+V7pkMHaUgtnwDv0j1/8p92usvzmd7lT+3ZPfM3zPsf71IN6Vj60XyXpk2t9HZs3a7Nx1JL4K27Lj/9nAOv65p0zKu/dH2fjl1j"
    "8CR83643G3J/2dULuqFp0AtwrP/hf79E3Q+eMIpyL3A689Emimr5/tHX+a35Lv2zwtfuE6nObx3GX1DqvGj5Q5T+7Xnwrfs695dg"
    "T6irZ37CqmO5lfw+elKPt554rHmkM7djvUWpF6TG5ZlNU6HX8RvaR3qzdWZ7Jsr9TD2rTx0UfZ7XdU2H6y5Sm/t84F/p+6rNI1x3"
    "6fOfTj8liHBPz3sOVYOv5T2H/C7pF+2kLv+VqOuGPvfPoKcPQ25Pte7wk7/oUn9JlK5bj3CQcpulJgui9NbzwucNP/k/THNAKw2P"
    "B9qTvWB45LknTJ73fDSJ/HbqzPxvz4PjYXj0+b8f7EtDmqfSE14vnvms03Xuuhwpt1L60TqG8XBdvA4zX7oLj1V5BMyfY8/0Rcey"
    "i3K/Tm29F/L2RVWfvjYe7BND/ZPnF6d71nn0R/3Noc7zUuouJyl/kfvzOtblXhf8BsK8tNjzmjwe0jFR/iupWdi6zZD/w6EWbPKo"
    "Sj8TvXxoa/6/WZS+Pd1kJLXpWEiNRsrj6NKsP3S5Tyz2bzvOnyOf0OWZNmheStRj9LOtuzzCU/dku/T5G9I0z+v63OsO9ayhz3NW"
    "6ro6M7/LmJqehDFtPaTv20zbKcJqEfm8Po9UpzVnGPLISRM032zI/y/9TLbn0KR32a33DHleGn8974J+nXrWJUrXpV+b37r6+UEP"
    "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"
)


def load_quads():
    raw = json.loads(zlib.decompress(base64.b64decode(QUAD_B64)).decode("utf-8"))
    return {k: v / 10000.0 for k, v in raw.items()}


def decode_line(tok_str, key_map):
    out = []
    mapped = total = 0
    for t in tok_str.split():
        if t.startswith("["):
            out.append(t)
            continue
        total += 1
        if t in key_map:
            mapped += 1
            out.append(key_map[t])
        else:
            out.append("<" + t + ">")
    return "".join(out), mapped, total


def decode_chars(lines, key_map):
    strs = []
    mapped = total = 0
    for _, tok_str, _ in lines:
        chars = []
        for t in tok_str.split():
            if t.startswith("["):
                continue
            total += 1
            if t in key_map:
                mapped += 1
                chars.append(key_map[t].replace("v", "u").replace("j", "i"))
        strs.append("".join(chars))
    return strs, mapped, total


def quad_score(strs, qlog):
    s_tot = 0.0
    n_tot = 0
    for s in strs:
        if len(s) >= 4:
            for i in range(len(s) - 3):
                s_tot += qlog.get(s[i:i + 4], QUAD_FLOOR)
                n_tot += 1
    return (s_tot / n_tot if n_tot else QUAD_FLOOR), n_tot


def eval_control(label, lines, key_map, cls_map, qlog, n_perm=1000, seed=14860625, collapse_homographs=False):
    if collapse_homographs:
        mod = []
        for lid, tok_str, exp in lines:
            nt = []
            for t in tok_str.split():
                if t == "9":
                    nt.append("q")
                elif t == "6":
                    nt.append("6~")
                else:
                    nt.append(t)
            mod.append([lid, " ".join(nt), exp])
        lines_use = mod
        key_use = {k: v for k, v in key_map.items() if k not in ("9", "6")}
    else:
        lines_use = lines
        key_use = key_map

    strs, mapped, total = decode_chars(lines_use, key_use)
    obs, nq = quad_score(strs, qlog)
    obs_toks = sorted({t for _, ts, _ in lines_use for t in ts.split() if t in key_use})
    by_cls = {}
    for t in obs_toks:
        by_cls.setdefault(cls_map[t], []).append(t)

    rng = random.Random(seed)
    nulls = []
    beats = 0
    for _ in range(n_perm):
        pkey = {}
        for c, tlist in by_cls.items():
            vals = [key_use[t] for t in tlist]
            rng.shuffle(vals)
            for t, v in zip(tlist, vals):
                pkey[t] = v
        pstrs, _, _ = decode_chars(lines_use, pkey)
        pq, _ = quad_score(pstrs, qlog)
        nulls.append(pq)
        if pq >= obs:
            beats += 1

    z = (obs - statistics.mean(nulls)) / statistics.stdev(nulls)
    print(f"  {label:46s}: {mapped:4d}/{total:4d} ({100.0*mapped/total:5.1f}%) | qg={obs:.4f} (n={nq:4d}) | null={statistics.mean(nulls):.4f}+/-{statistics.stdev(nulls):.4f} | Z={z:+6.2f} ({beats}/{n_perm})")
    assert beats == 0 and z > 6.0, f"Null control failed for {label}: Z={z}, beats={beats}"
    return z, beats


def main():
    key_full = {r[0]: r[1] for r in KEY_DATA}
    cls_map = {r[0]: r[2] for r in KEY_DATA}
    key_k24_gloss = {r[0]: r[1] for r in KEY_DATA if r[3] in ("key24_verbatim", "doc4_gloss_fit")}
    key_k24_doc4 = {r[0]: r[1] for r in KEY_DATA if r[3] in ("key24_verbatim", "doc4_gloss_fit", "doc4_bare_oos")}

    # 1. Verify case-insensitive uniqueness and exact token counts (0 unused entries)
    lows = [r[0].lower() for r in KEY_DATA]
    assert len(lows) == len(set(lows)), "Case-insensitive duplicate key detected"

    lines_2557 = LINES_32R + LINES_32V + LINES_33R
    cnt_fit = Counter(t for _, ts, _ in LINES_DOC4_FIT for t in ts.split() if not t.startswith("["))
    cnt_d4oos = Counter(t for _, ts, _ in LINES_DOC4_OOS for t in ts.split() if not t.startswith("["))
    cnt_2557 = Counter(t for _, ts, _ in lines_2557 for t in ts.split() if not t.startswith("["))

    ge2 = sing = 0
    for tok, val, cls, prov, ef, eo, e2557 in KEY_DATA:
        assert cnt_fit[tok] == ef, f"fit count mismatch for {tok}: {cnt_fit[tok]} != {ef}"
        assert cnt_d4oos[tok] == eo, f"d4oos count mismatch for {tok}: {cnt_d4oos[tok]} != {eo}"
        assert cnt_2557[tok] == e2557, f"cat2557 count mismatch for {tok}: {cnt_2557[tok]} != {e2557}"
        tot = ef + eo + e2557
        assert tot >= 1, f"Zero-occurrence entry in KEY_DATA: {tok}"
        if tot >= 2:
            ge2 += 1
        else:
            sing += 1
    print(f"[PASS] Key attestation: {len(KEY_DATA)} active = {ge2} attested >=2x + {sing} singletons (1x), 0 unused.")

    # 2. Verify deterministic mechanical decode on every single line
    all_sections = [
        ("doc4_gloss_fit", LINES_DOC4_FIT),
        ("doc4_bare_oos", LINES_DOC4_OOS),
        ("cat2557_c32r", LINES_32R),
        ("cat2557_c32v", LINES_32V),
        ("cat2557_c33r", LINES_33R),
    ]
    for sname, slines in all_sections:
        sm = st = 0
        for lid, ts, exp in slines:
            got, m, t = decode_line(ts, key_full)
            assert got == exp, f"Decode mismatch on {lid}: {got} != {exp}"
            sm += m
            st += t
        print(f"[PASS] {sname:16s}: {len(slines):2d} lines, {sm:4d}/{st:4d} ({100.0*sm/st:5.1f}%) deterministic decode verified.")

    # 3. Check sibling key.tsv and cat2557_verified.json parity when run in-place
    here = os.path.dirname(os.path.abspath(__file__))
    tsv_path = os.path.join(here, "key.tsv")
    json_path = os.path.join(here, "cat2557_verified.json")
    if os.path.isfile(tsv_path):
        tsv_bytes = open(tsv_path, "rb").read()
        tsv_sha256 = hashlib.sha256(tsv_bytes).hexdigest()
        with open(tsv_path, "r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(rows) == len(KEY_DATA), f"key.tsv row count {len(rows)} != {len(KEY_DATA)}"
        for row, kd in zip(rows, KEY_DATA):
            assert row["token"] == kd[0] and row["value"] == kd[1] and row["class"] == kd[2] and row["provenance"] == kd[3]
            assert int(row["count_doc4_gloss_fit"]) == kd[4]
            assert int(row["count_doc4_bare_oos"]) == kd[5]
            assert int(row["count_cat2557_bare_oos"]) == kd[6]
            assert int(row["count_total"]) == kd[4] + kd[5] + kd[6]
        print(f"[PASS] Sibling key.tsv parity verified ({len(rows)} rows, SHA-256 {tsv_sha256[:16]}...).")
    else:
        tsv_sha256 = None
        print("[INFO] Standalone mode (no sibling key.tsv); skipping sibling file parity check.")

    if os.path.isfile(json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            vj = json.load(f)
        assert vj["catalogue_id"] == 2557
        if tsv_sha256 is not None:
            assert vj["key_tsv_sha256"] == tsv_sha256, f"JSON key_tsv_sha256 mismatch: {vj['key_tsv_sha256']} != {tsv_sha256}"
        assert len(vj["key"]) == len(KEY_DATA)
        for sname, slines in all_sections:
            jlines = vj["lines"][sname]
            assert len(jlines) == len(slines), f"JSON line count mismatch in {sname}"
            for jl, (lid, ts, exp) in zip(jlines, slines):
                assert jl["line_id"] == lid and jl["tokens"] == ts and jl["raw_decode"] == exp
        print("[PASS] Sibling cat2557_verified.json parity verified (90 physical lines / 91 split records, with 12r_L02 split into _fit and _oos + 86 keys).")

    # 4. Run out-of-sample Italian quadgram shuffled-key controls (N=1,000)
    qlog = load_quads()
    print("[INFO] Running out-of-sample Italian quadgram class-shuffled controls (N=1,000):")
    eval_control("Doc. 4 bare OOS (Key 24 + Gloss ONLY, 0 DOF)", LINES_DOC4_OOS, key_k24_gloss, cls_map, qlog, n_perm=1000, seed=14860705)
    eval_control("Cat #2557 ALL (Key 24 + Doc. 4 ONLY, 0 DOF)", lines_2557, key_k24_doc4, cls_map, qlog, n_perm=1000, seed=14860625)
    eval_control("Cat #2557 ALL (Full Cappone Key)", lines_2557, key_full, cls_map, qlog, n_perm=1000, seed=14860625)
    eval_control("Cat #2557 ALL (Homograph-collapsed q/9, 6/6~)", lines_2557, key_full, cls_map, qlog, n_perm=1000, seed=14860625, collapse_homographs=True)
    print("ALL CHECKS PASSED (exit 0).")


if __name__ == "__main__":
    main()
