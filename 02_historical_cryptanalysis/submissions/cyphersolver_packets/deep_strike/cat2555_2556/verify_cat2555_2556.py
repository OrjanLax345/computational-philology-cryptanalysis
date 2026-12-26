#!/usr/bin/env python3
"""Standalone, read-only zero-DOF verifier for Cat #2555 & Cat #2556.

Archival targets:
  - Cat #2555: ASF MAP XLIII, doc. 10 (cc. 22r-22v), Piero Capponi -> Lorenzo de' Medici, 2 Aug 1486
  - Cat #2556: ASF MAP XLIII, doc. 12 (cc. 26r-27r), Piero Capponi -> Lorenzo de' Medici, 14/16 Aug 1486
External zero-DOF key:
  - Gabbrielli Vol. 1, Key 24 ("Capponius Petrus", 1486, Carteg. de' X di Balia Filze N. 37),
    Yale Dataverse doi:10.60600/YU/XKVOWE (Ilardi reel 58, frame 58-28, CC0).

Runs cleanly both inside the packet directory (verifying sibling key.tsv and
cat2555_2556_verified.json parity) and standalone from %TEMP% with 0 disk writes.
"""

import base64
import csv
import json
import os
import random
import statistics
import sys
import zlib
from collections import Counter

# Active Gabbrielli Key 24 (sheet_58_28) entries ONLY: (token, value, class, count_2555, count_2556)
KEY_DATA = [["7","a","letter",66,65],["50","a","letter",1,0],["30","a","letter",10,5],["w","b","letter",7,12],["cq","c","letter",17,33],["xd","d","letter",3,2],["z","e","letter",56,78],["59","e","letter",1,10],["60","e","letter",5,0],["p","f","letter",4,2],["tri","g","letter",12,15],["So","h","letter",25,41],["4","i","letter",48,35],["13","i","letter",9,18],["9","i","letter",7,3],["uyu","l","letter",20,34],["e-","m","letter",0,4],["uu","n","letter",55,75],["16","o","letter",42,61],["51","o","letter",4,1],["28","o","letter",2,1],["yb","p","letter",2,1],["n","r","letter",26,46],["s","s","letter",33,29],["6~","t","letter",10,20],["96","u","letter",7,16],["90","u","letter",1,6],["pi","x","letter",3,3],["7^a","cc","double",3,6],["y~","ll","double",7,7],["m^a","nn","double",3,2],["10~","ss","double",13,18],["tt","tt","double",2,1],["pp","pr","cluster",11,6],["x6","gl","cluster",1,0],["ss","tr","cluster",12,11],["M","gr","cluster",3,1],["6","dr","cluster",3,0],["h","bl","cluster",2,4],["cr","cr","cluster",5,3],["un","ba","syllable",1,0],["u^o","be","syllable",5,7],["bi5","bi","syllable",2,5],["M+","bo","syllable",0,1],["u^a","bu","syllable",0,3],["x","ca","syllable",11,8],["+","ca","syllable",0,4],["ce","ce","syllable",4,3],["1","ci","syllable",14,12],["co","co","syllable",27,39],["3~","cu","syllable",1,3],["m^o","da","syllable",13,13],["f^o","de","syllable",23,17],["8~","di","syllable",23,21],["xl","do","syllable",13,13],["c^o","du","syllable",1,5],["q","fa","syllable",15,14],["v","fe","syllable",4,0],["m^e","fo","syllable",0,4],["n^o","fu","syllable",2,4],["p~","ga","syllable",3,6],["9x","ge","syllable",1,1],["9^ob","gi","syllable",3,7],["g-","go","syllable",1,5],["y^a","la","syllable",11,19],["y^e","le","syllable",18,15],["y^s","li","syllable",7,22],["y^o","lo","syllable",4,10],["y^n","lu","syllable",2,4],["c^e","ma","syllable",11,13],["o-","me","syllable",14,7],["v~","mi","syllable",11,7],["5^1","mo","syllable",14,6],["M^1","mu","syllable",2,0],["m^1","na","syllable",12,7],["c^w","ne","syllable",20,18],["7^m","ni","syllable",10,6],["8^o","no","syllable",32,47],["5~","nu","syllable",0,3],["3^a","pa","syllable",8,7],["z^m","pe","syllable",18,24],["9^n","pi","syllable",5,8],["i~","po","syllable",4,12],["4~","pu","syllable",6,3],["g^a","qua","syllable",12,13],["g^e","que","syllable",5,11],["g^v","qui","syllable",1,1],["5^o","ra","syllable",14,8],["8^v","re","syllable",34,56],["a","ri","syllable",12,7],["3^m","ro","syllable",5,3],["11~","sa","syllable",10,11],["12~","se","syllable",17,10],["g^s","si","syllable",24,31],["10^a","so","syllable",11,5],["L^o","su","syllable",3,2],["8^w","ta","syllable",23,14],["a^n","te","syllable",33,18],["ob","ti","syllable",18,13],["g^so","to","syllable",21,37],["hb","tu","syllable",3,1],["x^u","va","syllable",8,3],["x^1","ve","syllable",13,12],["x^o","vi","syllable",8,7],["x^v","vo","syllable",11,14],["=.","za","syllable",5,2],["zi","zi","syllable",1,0],["A","PAPA","nomenclator",2,4],["E","RE_FERRANDO","nomenclator",1,3],["H","DUCA","nomenclator",3,6],["Lo","SIGNORIE_VOSTRE","nomenclator",5,5],["R~","non","nomenclator",11,4],["R^o","che","nomenclator",15,5],["R^1","et","nomenclator",14,5]]

# Lines: (line_id, space_separated_tokens, expected_raw_zero_dof_decode, pr1367_touched)
LINES_2555 = [["22r_U01","s 8^w c^e 7^m L^o 7 z^m n g^so y^e y^e tt 59 8^v f^o uyu co uu 3^a 8^v m^o m^1 i~ y^s R^1 4 uu","stamanisuapertoleletteredelconparedanapolietin",False],["22r_U02","3^s c^w 7 uyu H R~ 9^n 30 ce x^v 4 y^a 10~ 9 7 a^n g^e y~ So z 8^v ob co 7 uu R^o M 30 uu f^o o- uu a^n x^o pp 4 z p~ x^v 13","<3^s>neal[DUCA]nonpiacevoilassiatequellhereticoanchegrandementevipriegavoi",True],["22r_U03","y^o a^n tri m^1 a^n R^1 11~ uyu x^o 7 a^n co s ob co g^s v~ 3^a 8^v xd w 9 7 a^n q 8^v z pi 30 v~ m^1 a^n u^o c^w co g^s 5^1 10^a pp 7 y^e pp 30 ob R^o","lotegnateetsalviatecosticosimiparedbiatefareexaminatebenecosimosopralepratiche",True],["22r_U04","So 7 w 4 7 5^1 50 y~ z c^e m^a 9 y^e g^a y^s cr z xl So 7 5^o m^a 16 z p 60 p g^so R^1 z g^e s g^so Z^a 12~ tri x^1 z^m n x^u 7","habiamoallemannilequalicredoharannoefeftoetequesto<Z^a>segvepervaa",False],["22r_U05","v Lo 8^o uu 16 R^o co 11~ a y^e x^u 8^w 8^o 4 1 i~ 10~ 4 7 5^1 q 8^v R^1 7 16 tri 7^m pp 51 i~ g^s g^so g^e s 8^w 8^v v~ 5^o ob 16 c^w f^o A","fe[SIGNORIE_VOSTRE]nonochecosarilevatanoicipossiamofareetaognipropositoquestaremirationede[PAPA]",False],["22r_U06","R^1 R~ So 7 x^1 8^v Z^a v~ z a uu pp 16 x 5^o g^so z uyu f^o g^s f^o a 16 z tri 5^o uu f^o f^o uyu c^e uu m^o 8^v M^a c^w uyu","etnonhavere<Z^a>mierinprocaratoeldesiderioegrandedelmandare<M^a>nel",False],["22r_U07","8^v 7 o- 60 8~ z 1 y^o p x^1 8^v uu 7 8^o 30 7^a 16 uu 1 z uu ob 8~ R^1 Lo y^s 7 B^o g^so c^w y^a y^e tt z 5^o co uu y^a 8~ s ce uu","reameediecilofverenanoacconcientidiet[SIGNORIE_VOSTRE]lia<B^o>tonelaletteraconladiscen",False],["22r_U08","g^s 16 c^w m^1 8^w z^m n y^n 5^1 n a^n f^o uyu 6~ 3^m uu u^o 16 R~ 51 yb s 8^w uu a^n R^o g^a uu x a^n o- 10~ 4 5^1 8~ S 8^o 4","sionenataperlumortedeltronbeononopstantechequancatemessimodi<S>noi",False],["22r_U09","16 R^o B^a z^m n y^e x^u n 1 8~ g^v g^s q 8^w 10~ 4 7 xd 10~ 16 7 8^o 13 cq So z R~ x 3^a 8^v 8^o q 16 c^w x^u y^e 4 8~ 12~ c^w","oche<B^a>perlevarcidiquisifatassiadssoanoichenoncaparenofaonevaleidisene",False],["22r_U10","So 7 x^u 10~ 4 5^1 bi5 10^a tri 8^o z^m q cq ob f^o 9x 8^o x^1 g^s x^v 8^v 4 9^n 96 g^so s g^so M^a co uu y^a 8^o s 6~ 5^o 3^a n a^n f^o y^s","havassimobisognopefactidegenovesivoreipiutosto<M^a>conlanostrapartedeli",False],["22r_U11","16 n g^s 7^m R^1 P^a =. o- g^s tri 8^o 8^v 8~ q z uu =. c^e n =. c^w s cq So 4 z c^o 16 12~ p uu ob g^s 5^o q 16 R~","orsiniet<P^a>zamesignoredifaenzamarzaneschieduosefntisirafaonon",False],["22r_U12","x^v 8^v 13 1 uu g^a uu 8^w 7 uyu ss z s g^a 6 z x 9^n 8^w m^1 a^n z^m m^o g^a y^n uu R^o g^s g^s 7 30 uyu ss 16 R^1 o- 5^o 7 x^1 8^v M^a","voreicinquantaaltresquadrecapitanatepedaqualunchesisiaaltroetmeraavere<M^a>",False],["22r_U13","z 6~ R~ uyu So 7 x^1 8^v a 4 a^n 8^v 4 m^o x^o uu ce 8^v 16 z^m n f^o 8^v c^e z^m n R^o R~ cr z xd 7 cq So z","etnonlhavereriitereidavincereoperderemaperchenoncredache",False],["22r_U14","g^e s a^n co 12~ So 7 w 4 8^o 7 o- 60 10~ z 8^v R^1 z^m n y^a s 1 7 8^v E z 6~ H u^o c^w z 8~ 3^s x ob co uu L^o z","questecosehabinoameessereetperlasciare[RE_FERRANDO]et[DUCA]beneedi<3^s>caticonsue",False],["22r_U15","q s ob 8^o s ss 13 c^w x^o 4 12~ n^o 7 8^v 13 4 8~ x^v 4 g^s 7 a^n 11~ x^o 16 12~ 8~ 8^v a^n 8~ g^s co uyu M 7 xl 3^s 7 x^v s ss 16","fastinostrineviisefuareiidivoisiatesaviosediretedisicolgrado<3^s>avostro",False],["22r_U16","12~ 8~ 8^v a^n 8~ 8^o 4 uyu x a co 3^s 7 4~ h 13 co 11~ uu =. o- cq a^n n x^o =. 3^m f^o y^a x^v s ss 7 a 4~ 8^w ob 16","sediretedinoilcarico<3^s>apublicosanzamectervizarodelavostrariputatio",False],["22r_U17","c^w","ne",False],["22r_F01","y^a 3^a ob z uu ob 7 g^s R^o 11~ z^m a^n R^o z 5^1 uyu","lapatientiasichesapetecheemol",True],["22r_F02","g^so m^1 hb 5^o y^e 4 uu o- R^1 12~ g^a uyu 3~ 8^o R~ M^1 8^w x^u 5^1 xl z 5^o c^w ce 10~ 7 a 16 x^v 4 1 pp 16 x^1 f^o 10~ 13 7 51 tri","tonaturaleinmeetsequalcunononmutavamodoeranecessariovoiciprovedessiaog",True],["22r_F03","7^m 5^1 xl c^e m^o 90 8^o z^m zi 4 uu g^a y^e co 12~ 10^a 8^o 5^1 f^o 5^o 8^w o- uu a^n 4 uu 5^1 xl R^o s 8^w uu xl 1 4 16 R~ cr z xl","nimodomadaunopeziinqualecosesonomoderatamenteinmodochestandociiononcredo",True],["22v_U01","So 7 x^1 8^v So 30 x^1 n z 8^w uu 8^w [?plain_5] 4 p~ 3^a n a^n uu xl v~ y^a s cq 4 z 3^m y^e co 12~ o- x6 4 16 7 x^o 30 a^n z^m n 13 uyu","haverehaveretanta<[?plain_5]>igapartendomilascierolecosemeglioaviateperil",False],["22v_U02","L^o 7^a z 10~ 16 8^v z 96 m^1 co 11~ 60 pi ss z c^e R^o 4 uu hb cq a^n y^e 8~ s 4~ a^n 8^w uu g^so 8~ s z^m 12~ g^a uu g^so","successoreeunacosaextremacheintucteledisputetantodispesequanto",False],["22v_U03","xl tri 7^m 7 uyu ss 7 co 11~ 12~ uu pp z 8^o 4 So 7 w 4 7 5^1 13 uyu g^so n g^so R^1 c^w 60 x 9^ob 16 c^w g^e y~ 4 M 7 LOOP2","dognialtracosasenprenoihabiamoiltortoetneecagionequelligra<LOOP2>",False],["22v_U04","3^a n ob ob g^s 10^a 8^o q cq ob 7 m^1 i~ y^s z^m n y^s 8^o s ss 9 [?invT] R^o m^o m^a 16 28 9^n 7^m 16 c^w cq So z y^a 1 8^w 8^o s ss 7","partitisisonofactianapoliperlinostri<[?invT]>chedannoopinionechelacitanostra",False],["22v_U05","So w 4 y^e M^1 5^o xl 3^m 4~ 8^v m^o 8~ 8^o x^1 4 uu g^a y^e co 12~ g^s 10^a 8^o g- x^1 n m^1 a^n 5^1 f^o s 8^w o- uu a^n R^1 q cq a^n y^e","hbilemuradoropuredadinoveinqualecosesisonogovernatemodestamenteetfactele",False],["22v_U06","8~ s 4~ a^n c^w y~ z x o- 8^v xl x^1 g^s f^o w 16 8^o q 8^v","disputenellecameredovesidebonofare",False],["22v_L01","Lo 10^a 8^o s 8^w g^so x 9^ob 16 c^w g^s co uu xl 9 uyu H R^o R~ So 7 pp z 10^a A R^1 co g^s cr z xl x^o q 5^o a v a 8^v m^o n hb s z^m n cq So z","[SIGNORIE_VOSTRE]sonostatocagionesicondoil[DUCA]chenonhapreso[PAPA]etcosicredovifarariferiredartusperche",False],["22v_L02","Lo 8^o uu v~ 10^a 8^o q cq g^so u^o v f^o y~ z co v~ 10~ 4 16 7^m f^o 8~ z 1 R^1 s 16 uyu m^o g^so 7 10~ 30 4 q uu ob z 6~ 7 7^a 30 8^w g^so z m^o m^1 a","[SIGNORIE_VOSTRE]nonmisonofactobefedellecomissionidediecietsoldatoassaifantietaccatatoedanari",False],["22v_L03","z 6~ 16 h 4 p~ 6~ 28 y^a v~ 7 pp 16 pp 4 z 8^w 7 g^a uyu g^s 96 x^v 16 y^e s 51 LOOP2 c^e 4 16 10^a 8^o co uu a^n uu g^so 7 16 tri 7^m co 11~ z 6~","etobligatolamiaproprietaaqualsiuvooleso<LOOP2>maiosonocontentoaognicosaet",False],["22v_L04","R^o 8~ g^a c^e So 7 x^1 8^v 7 uu cq So z m^o g^so x 96 11~ f^o y~ z X1 8~ un tri 8^o y^o 4~ 8^v cq So z R~ v~ g^s 7 9^n cq So 4 x a cq So 16 co","chediquamahavereanchedatocausadelle<X1>dibagnolopurechenonmisiapichicarichoco",False],["22v_L05","s ob 7 pp z 10~ 16 y^s 4 uu a^n uu f^o uu ob 16 tri 7^m co 11~ 9 uu 6 7 u^o c^w z 6~ c^e pi 4 o- 7 x^v 4 bi5 10^a tri m^1 [?9_or_3_crease] co uu a^n uu 8^w n y^o","stiapressoliintendentiognicosaindrabeneetmaximeavoibisogna<[?9_or_3_crease]>contentarlo",False],["22v_L06","96 16 4 q 1 7 a^n g^a uu g^so Lo s cr 4 yb g^s 7 8~ z 1 z^m n y^a v~ 7 f^o 8~ 12~ 8~ 1 s 8^w 12~ 5^o So 7 w 4 7 5^1 ss 16 x^u g^so 3^a 8^v cq So 4 So 96 [?10_bare]","uoifaciatequanto[SIGNORIE_VOSTRE]scripsiadieciperlamiadedisedicistaserahabiamotrovatoparechihu<[?10_bare]>",False],["22v_L07","v~ 7^m m^o n o- f^o 8^o s ss 9 R^o g^s n^o 9^ob x^u 8^o z 6~ 12~ m^o m^1 a 8^o uu 96 4 z c^w y^e co 12~ 7 uu 6 7 8^o c^e y^e z^m 3^m z^m n x^v s","minidarmedenostrichesifugivanoetsedanarinonuienelecoseandranomaleperopervos",False],["22v_L08","ss 7 v f^o 10^a y~ z 1 8^w a^n","trafedesollecitate",False]]

LINES_2556 = [["26r_L01","c^e z 1 59 96 m^1 uyu ss 7","maecieunaltra",False],["26r_L02","co 11~ 8~ c^e 9^ob 16 8^v s + uu xl y^o E R~ g^s 96 16 y^e m^o 8^v 8^o y^a 7 uu u^a 12~ 8^o a uu 9^ob 96 5^o 8~ 8^o uu y^s","cosadimagiorescandolo[RE_FERRANDO]nonsiuoledarenolaanbusenoringiuradinonli",False],["26r_L03","z 10~ 59 8^v c^e 4 co uu ss 16 M~ 8^o uu y^o 90 96 16 y^e q 8^v R^1 8~ ce cq So z z^m n ss z v~ y^a","esseremaicontro<M~>nonlouuolefareetdicechepertremila",False],["26r_L04","c^o x ob y^a m^a 16 cq So z 11~ 16 4 8^v uu f^o 8^v 8^o y^a 8^o uu g^s 96 90 16 y^e 96 h 4 p~ 8^v c^w z 10~ z 8^v","ducatilannochesaoirenderenolanonsiuuoleubligareneessere",False],["26r_L05","y^e p~ g^so 8~ 8^o uu i~ a^n 8^v 7 uu m^o 8^v xl x^1 90 96 16 y^e m^o y^n 8^o y^a g^so q uyu 9^ob 96 5^o o- uu g^so co uu pp z uu xd","legatodinonpotereandaredoveuuoledalunolatofalgiuramentoconprend",False],["26v_L01","g^s 7 pp 16 m^e n c^e z 6~ z^m n 16 M~ y^o x^v 8^v w 59 x^v uyu 9^ob z 8^v 7 LOOP 96 8^o L^o 16 3^s tri y^s 4 90 16 y^o m^o y^a uyu ss 16 + uu g^so M~","siaproformaetpero<M~>lovorebevolgierea<LOOP>unosuo<3^s>gliiuolodalaltrocanto<M~>",False],["26v_L02","8^o uu So 7 co uyu g^so n g^so z^m n R^o z ss 16 i~ u^o y~ 7 co 11~ So 16 9^ob y^a z^m n 10^a m^1 L^o 30 7 LOOP 16 h 4 p~ n y^o","nonhacoltortopercheetropobellacosahogilapersonasuaa<LOOP>obligarlo",False],["26v_L03","30 LOOP 90 8^o s 8^w g^so pp z x a 16 8~ ss z v~ y~ 7 c^o x ob y^a m^a 16 12~ n^o 10~ 4 y^s u^o 3^m 8^o uu 8~ 8^v 4 co g^s z^m n 9^n 7 ce 8^v","a<LOOP>unostatoprecarioditremilladucatilannosefussiliberonondireicosiperpiacere",False],["26v_L04","7 uyu co uu a^n Lo c^w So 16 3^a n y^a g^so co uyu H~ 4 uyu g^a y^e x^1 g- g^s uu a^n uu f^o co uyu H 4 uu g^e s g^so","alconte[SIGNORIE_VOSTRE]nehoparlatocol<H~>ilqualevegosintendecol[DUCA]inquesto",False],["26v_L05","z 6~ 13 uu 3^s c^w 11~ 7^a 16 n f^o 8^v w 16 8^o M~ n^o 10~ 13 y^s u^o 3^m 7 LOOP i~ a^n n g^s 7 7^a 16 uu 1 a n g^s co uu y^a y^e p~ z 6~","etin<3^s>nesaccorderebono<M~>fussiliberoa<LOOP>potersiacconcirirsiconlalegaet",False],["26v_L06","co uu cq So 13 tri y^s 3^a 8^v 10~ 13 R^1 m^e n 12~ H~ y^a ob 5^o 8^v w z R^o g^s i~ a^n 10~ 4 7 7^a 16 uu 1 7 8^v co uu 51 tri","conchigliparessietforse<H~>latirarebechesipotessiacconciareconog",False],["26v_L07","5~ 8^o z pi ce yb g^so co uu y^s K M~ 8^o uu y^o 96 90 16 y^e q 8^v z 6~ c^o bi5 g^so z^m n g^e s g^so 8^o uu tri y^s","nunoexceptoconli<K><M~>nonlouuolefareetdubitoperquestonongli",False],["26v_L08","g^s 7 x^1 5~ g^so x^v tri y^s 7 M 7 uu 8~ 10~ 4 c^e m^o 7^a 16 uu 1 7 n g^s co uu K co uu o- 8^o 8^o uu So 7 8^v w z q cq g^so","siavenutovogliagrandissimadacconciarsicon<K>conmenononharebefacto",False],["26v_L09","pp 4 c^e 7 uu x c^o bi5 g^so R^o 7 y~ 30 3^s c^w f^o y~ 7 co uu xl cq 8^w q 8^o 16 tri 7^m co 11~ z^m n q n y^o z^m n cq So z f^o uyu","primaancadubitochealla<3^s>nedellacondoctafanoognicosaperfarloperchedel",True],["26v_L10","H z 6~ f^o uyu H~ 8^v s 8^w 8^w uu g^so c^e y^e co uu a^n uu g^so g^a uu g^so g^s 4~ 16 7 uyu bi5 8^o x^1 c^w 3^a n y^e 5^o m^o 3^a n a^n f^o uyu","[DUCA]etdel<H~>restatantomalecontentoquantosipuoalbinoveneparleradapartedel",False],["26v_L11","H z^m n cq So z 4 uyu c^o x So 7 q cq g^so u^a 16 m^1 co uu cq y^n g^s 16 c^w 1 16 z x^u x g^e s g^so 4 e- 9^n 7 s ss 16 y^n 4 9^n tri y^s 7 5^1","[DUCA]percheilducahafactobuonaconclusionecioevacaquestoimpiastroluipigliamo",False],["26v_L12","3^a 8^v 8^v co uu y^n 13 co o- g^e s g^so q cq g^so s So 7 w 4 7 g- x^1 n m^1 8^v g^s cq So z z^m uu 11~ ob x^o g^a uyu cq So z u^a 16","parereconluicomequestofactoshabiagovernaresichepensativiqualchebuo",False],["26v_L13","8^o 5^1 xl 13 uyu o- tri y^s 16 cq 8^v xl 11~ 8^v w 59 x^v uyu 9^ob z n y^o 7 uyu 3^s tri y^s 96 16 y^o z^m n cq So z co s hb 4 8^o uu x^v 5^o c^e 13","nomodoilmegliocredosarebevolgierloal<3^s>gliuoloperchecostuinonvoramai",False],["26v_L14","So 7 x^1 8^v 30 uyu 3~ 8^o 16 h 4 g- 7 xl 10~ 28 z 6~ y^s So 96 16 v~ 7^m g^s a^n uu g- 8^o o- tri y^s 16 z^m n 7 5^1 8^v cq So z z^m n","haverealcunoobligoadossoetlihuominisitengonomeglioperamorecheper",False],["26v_L15","m^e n =. z 6~ Lo x^v 8^v 4 x^o c^e uu a^n c^w 10~ 13 M~ 8~ 12~ n =. m^1 8^o uu 10^a g^e y~ 16 x^o q 8^v a^n co uu g^a uu g^so 7 8^o 13","forzaet[SIGNORIE_VOSTRE]voreivimantenessi<M~>diserzananonsoquellovifareteconquantoanoi",False],["26v_L16","cr z xl 12~ x^o z m^o m^1 a 13 uyu a^n e- i~ 11~ 8^v w z So 16 5^o z^m n R^o So 7 w 4 7 5^1 y^a n o- 9 uu c^e 8^o cq So z R~","credoseviedanariiltemposarebehoraperchehabiamolarmeinmanochenon",False],["26v_L17","g^s 9^n tri y^s 7 8^o i~ 13 co g^s g^so s g^so z 6~ y^a s 8^w 9^ob 16 c^w z 7 pp 16 i~ g^s g^so c^e cr z xl u^o c^w cq So 59 H x^v 8^v w z g^s 8~","sipiglianopoicositostoetlastagioneeapropositomacredobeneche[DUCA]vorebesidi",False],["26v_L18","p z a 10~ 4 8^w uu g^so z^m n i~ a^n n g^s x^u y^e 8^v 8~ g^a uyu R^o 7 B^o g^so m^o 8^o 4 7 uu cq So 16 5^o g^a uu g^so z^m n 8^o uu","ferissitantoperpotersivalerediqualchea<B^o>todanoianchoraquantopernon",False],["26v_L19","13 s 4 8^w 8^v 8~ 5~ 16 x^v A 4~ 8^v z^m uu 11~ a^n y^a u^o c^w c^e 12~ y^a 8~ p z a a^n z u^o c^w 9^n tri y^s 7 8^v g^e s ob 16 h 4 tri So 13","isitaredinuovo[PAPA]purepensatelabenemaseladiferiteebenepigliarequestioblighi",True],["26v_L20","m^o v~ y^a 8^o z 6~ m^o uyu E 1 x^v 8^v w z g^s cq So 4 7 a 10~ 13 8^o y^e g^a y^s 8^w f^o y~ 4 7 B^o ob R^1 Lo cr z xl g^s q 1","damilanoetdal[RE_FERRANDO]civorebesichiarissinolequalitadellia<B^o>tiet[SIGNORIE_VOSTRE]credosifaci",False],["26v_L21","z^m n 8^o 4 z 6~ cq So 4 z f^o 8^v 4 y^e 9x uu a^n 16 n g^s c^w 3^a p~ a^n 7 96 10^a 8~ S z^m n cq So 59 12~ n x^o 8^v","pernoietchiedereilegenteorsinepagateausodi<S>percheservire",False],["26v_L22","M+ 8^o 7 LOOP q 8^v x e- i~ z 6~ 96 bi5 8~ 8^v 7 uyu x i~ 8^o s ss 16 z 6~ 12~ n x^o 8^v w 16 8^o 7 LOOP s bi5 g- ob 8^v A z 6~","bonoa<LOOP>farecampoetubidirealcaponostroetservirebonoa<LOOP>sbigotire[PAPA]et",False],["26v_L23","g^s 3~ 5^o 8^v H cq So z 8^o uu n^o 10~ 4 8^o 5^1 y^e s 8^w ob z^m n 8~ x^1 n g^s 16 7^m z 6~ 7 uyu E cq So 4 z f^o 8^v 4 p~ y^e z","sicurare[DUCA]chenonfussinomolestatiperdiversionietal[RE_FERRANDO]chiedereigalee",False],["26v_L24","59 6~ A z 6~ g^a uu xl y^a co 11~ n^o 10~ 4 7 10~ z 8^w 8^w co g^s m^e n 12~ g^s i~ ss z w 59 x^1 7^m 8^v 7 LOOP g^a uyu cq So z","et[PAPA]etquandolacosafussiassetatacosiforsesipotrebevenirea<LOOP>qualche",False],["26v_L25","co e- i~ g^s ob 16 c^w co uu NU co uu 9^n 96 x^v s ss 16 So 16 8^o 8^v 4~ 8^v Lo 7 tt z uu xl m^o x^v 13 4 uu g^e s g^so","compositionecon<NU>conpiuvostrohonorepure[SIGNORIE_VOSTRE]attendodavoiinquesto",False],["26v_L26","+ 10^a g^e y~ 16 cq So z Lo So 16 7 LOOP q 8^v co uu x^v 13 R~ v~ 3^a 8^v z^m 7^a 7 g^so 7 LOOP 96 s 1 8^v f^o uyu","casoquelloche[SIGNORIE_VOSTRE]hoa<LOOP>fareconvoinonmiparepeccatoa<LOOP>usciredel",False],["27r_L01","f^o xd g^so v~ 16 cq So z 59 8~ z pi g^v 8^v z 6~ 8^o uu 8~ co uu g^s tri y^s 7 8^v","dedtomiocheediexquireetnondiconsigliare",False],["27r_L02","K~ 8~ 7 s co y^s z c^w y^a o- f^o g^s c^e 16 9^n 7^m 16 c^w cq So z uyu M~ 8~ 8^o y^a R^1 s 8^w 7 8^o x^1 f^o 8^v","<K~>diascolienelamedesimaopinionechel<M~>dinolaetstaanovedere",False],["27r_L03","g^e y^s 16 1 z x^1 f^o uyu co uu a^n g^e s g^so A co 1 16 cq So z 4 16 8~ co q uu g^s u^o 7^m x^v y^o M~ z uu 1 10~ z uu s 9 z 10~ 59 8^v 8^o 13","queliocievedelcontequesto[PAPA]cociocheiodicofansibenivolo<M~>encissensiesserenoi",False],["27r_L04","9^n y^s 7 8^v 5^1 g^a uyu cq So z pp 7 ob + co uu O z^m n s 8^w 7^a 30 n y^s m^o uyu B 8^w uu g^so cq So z x^u 8~ x^o 7 z^m 3^m 7 x^1 n","piliaremoqualchepraticacon<O>perstaccarlidal<B>tantochevadiviaperoaver",False],["27r_L05","ob a^n g^a uyu cq So z x^v s ss 16 7 v~ co cq So z g^a uu xl c^w 12~ uu ob 10~ z 8^o co 11~ 7 uyu 3~ m^1 R~ c^w q tri y^s 8^o 6~ m^o","titequalchevostroamicochequandonesentissenocosaalcunanonnefaglinotda",False],["27r_L06","ob 16 c^w z 6~ g^a uu xl So 7 x^1 10~ 13 8^o 10^a s z^m 6~ g^so f^o uyu H 7 co n 8^o uu g^s cq So z g^e s g^so z pi s 9 n 1 g^so z","tioneetquandohavessinosospettodel[DUCA]acornonsichequestoexsircitoe",False],["27r_L07","f^o uyu I R^1 L","del<I>et<L>",False]]

# Compressed top-4000 out-of-sample Italian quadgram log10 probabilities (scaled x10000)
QUAD_FLOOR = -7.4263
QUAD_B64 = (
    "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"
    "bymShUasS3lI3obeV57ah9j/5al9NYMmj5oWnN/C+Z967POi+eddWciLeupHBfNv84Y9Wag39fPM/1LG6Af2KXkY/LPwTp97yA9F"
    "a0Q5oQTdKZClC/lJQxm1cH/O48I2N8cGGa/E8NGFC/XEduDYongj1qIk6b/gD4XndxoxzyVJxoOcX27y5AXnqNySQ3Duys27g/pj"
    "yZt0UrTJ3GMr7s2SpQfhji68u0fy21LIl9aWzzPXBXP+H2USO0fW5j/un5Zy8i91YX3vr/bnirv+l3vS2I/NyS/lXt0Fv7/bR+79"
    "/eU8dJDZfskTTIbv/3w9eK/ZAoxGn0+MbbCz82UXXj37Rj9519jaGa0+7c4yWjryCPqmrDss6Oe+Ky8ymt+1jugzh6oLGJ3r2f96"
    "SJ7p2A/nZDVG8+fri7J6M9n3Gs1734R1oyWrYJ8bTVl3ND3r64v7pMOcGM02WEejxVcn/HeX/GY6y9dXlB6x4DltBQ14+9dGecCO"
    "gn3L9nQ53PqhHm2qmM2hDYF3XDPg+Sn9qEF76Z52eRidJHt3HWjeoY3tB6Pf0hFISy5a8V/q9TP0XKM5Bs5hAK+z6xFtAufE1hG0"
    "+BvHH6ij2aFaQZO3NFivsFMWmnr0I114ZBvyZGtkeyCID8/Gf4zmGkEXMDpSv7bzbnT6rN2+SbeaQJNntrPJhEbru0yW+4rf31xH"
    "jDnuW5U/jWb/uIOM3qtdxehYz5oty0N2CdLPqi8bTVl6wXiivqUZSWtvDOifc762Jj8YTXljxXuT5N4OeylRH2yXjjT3AOSiL8mH"
    "tnFJF9m1rB/JSJNdtH++CveMbQeb26J1tB305/vxrf1gc2I0z5TdAEZTVzJ1fAL96fP78ea6Q275fuwP6XcLaJ417A2jqTvj3H2b"
    "wlnvEaM3ydgtaO63ie2Po+qtRl+aQ/QvXWbkOLlvu45teN6XrkM/2re2yUDrfuQ4T/K3ZsJ/r4fkT3zXJTtMhzbUPY2d4L/XRR64"
    "on+txcr26Zuyh90R3+QnPW0j3+QnvamtfC6ZsOPznXt+5n+51uuMdyWuUa//ylbTYPwpS67G95JXj9h7Rm9VxzSact2i55F7XjRt"
    "IJBvv8WvZvDY74fsFThrRm/VTmI05XyTBEGTh0PPNVpnimtB/mbXBeahUCcdRfPuW0mLJ9ub/3zb5uA9hf9+S0+Bvc7om7zI7kSj"
    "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"
    "GMhp9usYKuyB31+PGx37/wNvIRIE"
)

EXPECTED_MC = {
  "sheet_58_28_class_shuffle": {
    "cat2555_full": {
      "trials": 10000,
      "seed": 14860802,
      "mode": "class_preserving_shuffle",
      "quadgrams": 1895,
      "observed": -5.5798,
      "null_mean": -6.8754,
      "null_sd": 0.0709,
      "null_max": -6.5644,
      "z_score": 18.26,
      "ge_observed": 0,
      "p_empirical_upper": 0.0001
    },
    "cat2556_full": {
      "trials": 10000,
      "seed": 14860802,
      "mode": "class_preserving_shuffle",
      "quadgrams": 1970,
      "observed": -5.4225,
      "null_mean": -6.9248,
      "null_sd": 0.0783,
      "null_max": -6.5362,
      "z_score": 19.19,
      "ge_observed": 0,
      "p_empirical_upper": 0.0001
    },
    "cat2555_new_only": {
      "trials": 10000,
      "seed": 14860802,
      "mode": "class_preserving_shuffle",
      "quadgrams": 1601,
      "observed": -5.5812,
      "null_mean": -6.8741,
      "null_sd": 0.0742,
      "null_max": -6.5828,
      "z_score": 17.42,
      "ge_observed": 0,
      "p_empirical_upper": 0.0001
    },
    "cat2556_new_only": {
      "trials": 10000,
      "seed": 14860802,
      "mode": "class_preserving_shuffle",
      "quadgrams": 1845,
      "observed": -5.4162,
      "null_mean": -6.9272,
      "null_sd": 0.0793,
      "null_max": -6.5366,
      "z_score": 19.05,
      "ge_observed": 0,
      "p_empirical_upper": 0.0001
    },
    "combined_new_only": {
      "trials": 10000,
      "seed": 14860802,
      "mode": "class_preserving_shuffle",
      "quadgrams": 3446,
      "observed": -5.4929,
      "null_mean": -6.9317,
      "null_sd": 0.0718,
      "null_max": -6.6196,
      "z_score": 20.05,
      "ge_observed": 0,
      "p_empirical_upper": 0.0001
    }
  },
  "homograph_collapsed_0dof_combined_new": {
    "trials": 10000,
    "seed": 14860802,
    "mode": "class_preserving_shuffle",
    "quadgrams": 3424,
    "observed": -5.4928,
    "null_mean": -6.9162,
    "null_sd": 0.0725,
    "null_max": -6.5533,
    "z_score": 19.62,
    "ge_observed": 0,
    "p_empirical_upper": 0.0001
  }
}


def load_quadgrams():
    raw = zlib.decompress(base64.b64decode(QUAD_B64)).decode("ascii")
    table = {}
    for line in raw.splitlines():
        k, v = line.split(":")
        table[k] = int(v) / 10000.0
    return table


def decode_zero_dof(toks, kmap, kcls):
    out = []
    for t in toks:
        if t in kmap:
            v = kmap[t]
            if kcls[t] == "nomenclator" and v.isupper():
                out.append(f"[{v}]")
            else:
                out.append(v)
        else:
            out.append(f"<{t}>")
    return "".join(out)


def to_segments(line_list, valid_toks):
    segs = []
    for _, tstr, _, _ in line_list:
        cur = []
        for t in tstr.split():
            if t in valid_toks:
                cur.append(t)
            else:
                if len(cur) >= 2:
                    segs.append(cur)
                cur = []
        if len(cur) >= 2:
            segs.append(cur)
    return segs


def run_class_shuffle(line_list, kmap, cls_map, q_logp, trials=10000, seed=14860802):
    toks_in_slice = sorted({t for _, tstr, _, _ in line_list for t in tstr.split() if t in kmap})
    t2i = {t: i for i, t in enumerate(toks_in_slice)}
    segs_idx = [[t2i[t] for t in s] for s in to_segments(line_list, set(toks_in_slice))]
    base_vals = [kmap[t] for t in toks_in_slice]

    def sc_arr(vals):
        tot = 0.0
        nq = 0
        get = q_logp.get
        fl = QUAD_FLOOR
        for s in segs_idx:
            txt = "".join(vals[idx] for idx in s)
            L = len(txt)
            if L >= 4:
                for i in range(L - 3):
                    tot += get(txt[i:i+4], fl)
                nq += (L - 3)
        return tot / nq, nq

    obs, nq = sc_arr(base_vals)
    groups = {}
    for i, t in enumerate(toks_in_slice):
        groups.setdefault(cls_map[t], []).append(i)
    group_list = [(idxs, [base_vals[i] for i in idxs]) for _, idxs in sorted(groups.items())]
    rng = random.Random(seed)
    shuf = base_vals[:]
    nulls = []
    for _ in range(trials):
        for idxs, gvals in group_list:
            gv = gvals[:]
            rng.shuffle(gv)
            for pos, val in zip(idxs, gv):
                shuf[pos] = val
        sc, _ = sc_arr(shuf)
        nulls.append(sc)
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (obs - mu) / sd if sd > 0 else 0.0
    ge = sum(1 for x in nulls if x >= obs)
    return {
        "quadgrams": nq,
        "observed": round(obs, 4),
        "null_mean": round(mu, 4),
        "null_sd": round(sd, 4),
        "null_max": round(max(nulls), 4),
        "z_score": round(z, 2),
        "ge_observed": ge,
        "p_empirical_upper": round((ge + 1) / (trials + 1), 5),
    }


def check_sibling_files(kmap):
    here = os.path.dirname(os.path.abspath(__file__))
    key_tsv = os.path.join(here, "key.tsv")
    ver_json = os.path.join(here, "cat2555_2556_verified.json")
    if os.path.isfile(key_tsv):
        rows = list(csv.DictReader(open(key_tsv, encoding="utf-8"), delimiter="\t"))
        assert len(rows) == len(KEY_DATA), f"key.tsv row count mismatch: {len(rows)} vs {len(KEY_DATA)}"
        for row, (tok, val, cls, n1, n2) in zip(rows, KEY_DATA):
            assert row["token"] == tok and row["value"] == val and row["class"] == cls
            assert int(row["count_2555"]) == n1 and int(row["count_2556"]) == n2
            assert int(row["count_total"]) == n1 + n2 and int(row["count_total"]) >= 1
        print(f"[PASS] Sibling key.tsv parity verified ({len(rows)} active entries, 0 unused)")
    else:
        print("[INFO] Standalone mode (no sibling key.tsv); running against embedded data")

    if os.path.isfile(ver_json):
        data = json.load(open(ver_json, encoding="utf-8"))
        j2555 = data["documents"]["2555"]["lines"]
        j2556 = data["documents"]["2556"]["lines"]
        assert len(j2555) == len(LINES_2555) and len(j2556) == len(LINES_2556)
        for jr, (lid, tstr, dec, pr) in zip(j2555, LINES_2555):
            assert jr["line_id"] == lid and jr["tokens"] == tstr and jr["raw_zero_dof_decode"] == dec and jr["pr1367_touched"] == pr
        for jr, (lid, tstr, dec, pr) in zip(j2556, LINES_2556):
            assert jr["line_id"] == lid and jr["tokens"] == tstr and jr["raw_zero_dof_decode"] == dec and jr["pr1367_touched"] == pr
        print("[PASS] Sibling cat2555_2556_verified.json line-by-line parity verified (72/72 lines)")


def main():
    print("=== Cat #2555 & Cat #2556 Standalone Zero-DOF Verifier (Gabbrielli Key 24) ===")
    kmap = {tok: val for tok, val, _, _, _ in KEY_DATA}
    kcls = {tok: cls for tok, _, cls, _, _ in KEY_DATA}
    assert len(kmap) == len(KEY_DATA) == 114, "Key table must have 114 unique active sheet_58_28 entries"

    # 1. Exact mechanical replay of all 72 cipher lines
    c2555 = Counter()
    c2556 = Counter()
    for lid, tstr, exp_dec, _ in LINES_2555:
        toks = tstr.split()
        got = decode_zero_dof(toks, kmap, kcls)
        assert got == exp_dec, f"Replay mismatch on {lid}: {got!r} != {exp_dec!r}"
        c2555.update(toks)
    for lid, tstr, exp_dec, _ in LINES_2556:
        toks = tstr.split()
        got = decode_zero_dof(toks, kmap, kcls)
        assert got == exp_dec, f"Replay mismatch on {lid}: {got!r} != {exp_dec!r}"
        c2556.update(toks)

    ctot = c2555 + c2556
    n_2555 = sum(c2555.values())
    n_2556 = sum(c2556.values())
    n_tot = n_2555 + n_2556
    h_2555 = sum(c2555[t] for t in kmap)
    h_2556 = sum(c2556[t] for t in kmap)
    h_tot = h_2555 + h_2556

    # 2. Attestation hygiene (0 zero-occurrence entries; exact >=2x vs 1x split)
    ge2 = 0
    s1 = 0
    for tok, _, _, e1, e2 in KEY_DATA:
        assert c2555[tok] == e1 and c2556[tok] == e2, f"Count mismatch for {tok}"
        nt = e1 + e2
        assert nt >= 1, f"Zero-occurrence entry in key table: {tok}"
        if nt >= 2:
            ge2 += 1
        else:
            s1 += 1
    assert ge2 == 109 and s1 == 5
    print(f"[PASS] Mechanical replay: 72/72 cipher lines (34 in #2555 + 38 in #2556)")
    print(f"[PASS] Zero-DOF sheet_58_28 coverage:")
    print(f"       #2555: {h_2555}/{n_2555} ({100.0*h_2555/n_2555:.2f}%)")
    print(f"       #2556: {h_2556}/{n_2556} ({100.0*h_2556/n_2556:.2f}%)")
    print(f"       Total: {h_tot}/{n_tot} ({100.0*h_tot/n_tot:.2f}%)")
    print(f"[PASS] Key attestation hygiene: 114 active = {ge2} >=2x + {s1} singletons (1x), 0 unused")

    # 3. Sibling file parity (when run in packet directory)
    check_sibling_files(kmap)

    # 4. 10,000-trial Italian quadgram shuffled-key controls (zero-DOF sheet_58_28 only)
    q_logp = load_quadgrams()
    assert len(q_logp) == 4000
    upper_nom = {"A", "E", "H", "C^a", "Lo"}
    scored_key = {
        tok: val.lower().replace("v", "u").replace("j", "i")
        for tok, val, _, _, _ in KEY_DATA if tok not in upper_nom
    }
    scored_cls = {
        tok: ("short_word" if cls == "nomenclator" else cls)
        for tok, _, cls, _, _ in KEY_DATA if tok not in upper_nom
    }
    collapsed_key = dict(scored_key)
    collapsed_key["xd"] = "ca"
    collapsed_key["q"] = "i"

    slices = [
        ("cat2555_full", LINES_2555),
        ("cat2556_full", LINES_2556),
        ("cat2555_new_only", [x for x in LINES_2555 if not x[3]]),
        ("cat2556_new_only", [x for x in LINES_2556 if not x[3]]),
        ("combined_new_only", [x for x in LINES_2555 if not x[3]] + [x for x in LINES_2556 if not x[3]]),
    ]
    print("[INFO] Running 10,000-trial class-preserving Italian quadgram controls (seed=14860802)...")
    for sname, slist in slices:
        res = run_class_shuffle(slist, scored_key, scored_cls, q_logp, trials=10000, seed=14860802)
        exp = EXPECTED_MC["sheet_58_28_class_shuffle"][sname]
        assert res["observed"] == exp["observed"] and res["ge_observed"] == 0 and res["z_score"] > 15.0
        print(
            f"[PASS] {sname:18s} | nq={res['quadgrams']:4d} | obs={res['observed']:.4f} "
            f"vs null={res['null_mean']:.4f}+/-{res['null_sd']:.4f} (max={res['null_max']:.4f}) "
            f"| Z=+{res['z_score']:.2f} | 0/10000 (p<={res['p_empirical_upper']:.5f})"
        )

    res_col = run_class_shuffle(slices[-1][1], collapsed_key, scored_cls, q_logp, trials=10000, seed=14860802)
    exp_col = EXPECTED_MC["homograph_collapsed_0dof_combined_new"]
    assert res_col["observed"] == exp_col["observed"] and res_col["ge_observed"] == 0 and res_col["z_score"] > 15.0
    print(
        f"[PASS] combined_new_0dof  | nq={res_col['quadgrams']:4d} | obs={res_col['observed']:.4f} "
        f"vs null={res_col['null_mean']:.4f}+/-{res_col['null_sd']:.4f} (max={res_col['null_max']:.4f}) "
        f"| Z=+{res_col['z_score']:.2f} | 0/10000 (p<={res_col['p_empirical_upper']:.5f}) [xd->ca, q->i collapsed]"
    )
    print("=== ALL VERIFICATION CHECKS PASSED ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
