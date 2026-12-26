"""Standalone read-only verifier for Catalogue 4197 (BAV Urb. lat. 948 / 949).

Independent visual verification and exhaustive 39-table scribal-correction audit
supplementing Joshua Wicoff (Zenodo 10.5281/zenodo.25401238; dataset
Urbino-4197-Table-Orders-v1.0, CC BY 4.0; issues #2755 and #2943).

Attribution: Google Gemini (via Google Antigravity)

Requirements: Python 3.9+, standard library only. Runs cleanly from any
directory (including %TEMP%) with zero external file or network dependencies.
"""

from __future__ import annotations

import hashlib

ALPHA = "ABCDEFGHILMNOPQRSTUXYZ"  # 22-letter Renaissance Latin alphabet
VERSE_1_6 = "OMELIBEEDEUSNOBISHECOTIAFECIT"  # Virgil, Eclogue 1.6 (AE/OE -> E)
WICOFF_PREDICTIONS_SHA256 = "9c515b1c867e35c0e08340e056467692fecd30fa61b65b4f435e3e6923fd4f18"

# All 200 tables from Wicoff Urbino-4197-Table-Orders-v1.0/tables.csv
# Format: (n, folio, heading, edge, body948, body949)
TABLES_200 = [
    (1, '1r', 'ABL', 'A', 'ALGRFQZHSITCNUBMDOXEPY', 'ALGRFQZHSITCNUBMDOXEPY'),
    (2, '1v', 'ACE', 'B', 'BMXFQCGNRYEIPTADHLOSUZ', 'BMXFQCGNRYEIPTADHLOSUZ'),
    (3, '2r', 'ADG', 'C', 'CUIHPBEMQYDLXFNRTZGOSA', 'CUIHPBEMQYDLXFNRTZGOSA'),
    (4, '2v', 'AFM', 'D', 'DNZGSCOAPEQMXFRBHTIULX', 'DNZGSCOAPEQMXFRBHTIULX'),
    (5, '3r', 'AHG', 'E', 'EYIQUCLRDMFNZHPTXBGOSA', 'EYIQUCLRDMFNZHPTXBGOSA'),
    (6, '3v', 'AIM', 'F', 'FQCNZMYOAPBRHTDGSIUELX', 'FQCNZMYOAPBRHTDGSIUELX'),
    (7, '4r', 'AME', 'G', 'GRELPUAFHNSYDIOQTZBCMX', 'GRELPUAFHNSYDIOQTZBCMX'),
    (8, '4v', 'AOF', 'H', 'HXMRUAFIPYDLQTZENSBGOC', 'HXMRUAFIPYDLQTZENSBGOC'),
    (9, '5r', 'AUE', 'I', 'ITEMQSXBDGLPUAFNRYCHOZ', 'ITEMQSXBDGLPUAFNRYCHOZ'),
    (10, '5v', 'BBL', 'L', 'LUPAHQBIRCMXTEOZGSDNYF', 'LUPAHQBIRCMXTEOZGSDNYF'),
    (11, '6r', 'BCI', 'M', 'MUPZFLNXTDOYEQAGRBHSCI', 'MUPZFLNXTDOYEQAGRBHSCI'),
    (12, '6v', 'BEI', 'N', 'NTDLSCIUEXPZFOYQAGMRBH', 'NTDLSCIUEXPZFOYQAGMRBH'),
    (13, '7r', 'BIE', 'O', 'OZIPTALQUYBFHMSDRXCGNY', 'OZIPTALQUYBFHMSDRXCGNY'),
    (14, '7v', 'BII', 'P', 'PTDLUEMXFNQAZSCIOYGRBH', 'PTDLUEMXFNQAZSCIOYGRBH'),
    (15, '8r', 'BOM', 'Q', 'QBNUGXHYIRDAMTFPCZLSEO', 'QBNUGXHYIRDAMTFPCZLSEO'),
    (16, '8v', 'BSH', 'R', 'RPXELOYFMZGSBQUDIUATCH', 'RPXELOYFMZGSBQUDINATCH'),
    (17, '9r', 'BTG', 'S', 'SMXDHLPTBNUCGOYEIQZFRA', 'SMXDHLPTBNUCGOYEIQZFRA'),
    (18, '9v', 'CEH', 'T', 'TRBIAHOCXELUDSYFMPZGNQ', 'TRBIAHOCXELUDSYFMPZGNQ'),
    (19, '10r', 'DEF', 'U', 'UIBPYDGMRXCLQZEHNSAFOT', 'UIBPYDGMRXCLQZEHNSAFOT'),
    (20, '10v', 'DIE', 'X', 'XGRBMYCHNSZDFIOQTAELPU', 'XGRBMYCHNSZDFIOQTAELPU'),
    (21, '11r', 'DIH', 'Y', 'YUBIPSZGXFAHOCLQTDMREN', 'YUBIPSZGXFAHOCLQTDMREN'),
    (22, '11v', 'EEF', 'Z', 'ZNDIRYESAFOTCHMQXBGLPU', 'ZNDIRYESAFOTCHMQXBGLPU'),
    (23, '12r', 'ACF', 'A', 'BGPUFTAOCHMQXELSZDINRY', 'BGPUFTAOCHMQXELSZDINRY'),
    (24, '12v', 'ADH', 'B', 'CLAIHQBZENSXDMRFOTYGPU', 'CLAIHQBZENSXDMRFOTYGPU'),
    (25, '13r', 'AEE', 'C', 'DHOSZCNYGREIMPTXAFLQUB', 'DHOSZCNYGREIMPTXAFLQUB'),
    (26, '13v', 'AHH', 'D', 'ENCIRYLSDBMFOTHQXAGPUZ', 'ENCIRYLSDBMFOTHQXAGPUZ'),
    (27, '14r', 'AMF', 'E', 'FMTNESIPYDGNQUBHORXCLZ', 'FMTNESIPYDGNQUBHORXCLZ'),
    (28, '14v', 'AOG', 'F', 'GOAFZLRXDHPTBIQUXCMSEN', 'GOAFZLRXDHPTBIQUXCMSEN'),
    (29, '15r', 'ASE', 'G', 'HNSYDGRCLPUAFIOQTZBEMX', 'HNSYDGRCLPUAFIOQTZBEMX'),
    (30, '15v', 'AUF', 'H', 'IPYDHXMRUAFLQTZENSBGOC', 'IPYDHXMRUAFLQTZENSBGOC'),
    (31, '16r', 'BBM', 'I', 'LXUPBQCIRDMYGTFOASENZH', 'LXUPBQCIRDMYGTFOASENZH'),
    (32, '16v', 'BCL', 'L', 'MXULPAHNYFTEOZGQBIRCSD', 'MXULPAHNYFTEOZGQBIRCSD'),
    (33, '17r', 'BEL', 'M', 'NYTESDUFXMPAHOZGQBIRCL', 'NYTESDUFXMPAHOZGQBIRCL'),
    (34, '17v', 'BIF', 'N', 'OTCHPUZDIQXAELSGNBRYFM', 'OTCHPUZDIQXAELSGNBRYFM'),
    (35, '18r', 'BIL', 'O', 'PATENUFOXGQBIZSDMYHRCL', 'PATENUFOXGQBIZSDMYHRCL'),
    (36, '18v', 'BSE', 'P', 'QUBFMRXZCGINSYDHOPALTE', 'QUBFMRXZCGINSYDHOPALTE'),
    (37, '19r', 'BSI', 'Q', 'RBXFNYGOQZHSCIUEMATDLP', 'RBXFNYGOQZHSCIUEMATDLP'),
    (38, '19v', 'BTE', 'R', 'SYDHORCMTZBEIMPUAFLQXG', 'SYDHORCMTZBEIMPUAFLQXG'),
    (39, '20r', 'BTH', 'S', 'TCRSQYFMPUDIXELOZGNAHB', 'TCRSQYFMPUDIXELOZGNAHB'),
    (40, '20v', 'CEI', 'T', 'UECMBLRDTYGOSXFNZHPAIQ', 'UECMBLRDTYGOSXFNZHPAIQ'),
    (41, '21r', 'COE', 'U', 'XBGMRUFQYCEHNPSALZDIOT', 'XBGMRUFQYCEHNPSALZDIOT'),
    (42, '21v', 'DEG', 'X', 'YEQDXPAGMOSZFLRBHNTCIU', 'YEQDXPAGMOSZFLRBHNTCIU'),
    (43, '22r', 'DIF', 'Y', 'ZENSDRYMAFIOTBGLPUCHPX', 'ZENSDRYMAFHOTBGLPUCHPX'),
    (44, '22v', 'ABM', 'Z', 'AMLGSFRHTIUZCOYBNXDPEQ', 'AMLGSFRHTIUZCOYBNXDPEQ'),
    (45, '23r', 'AHE', 'A', 'CGINRTYDHOSZEPBFMQXALU', 'CGINRTYDHOSZEPBFMQXALU'),
    (46, '23v', 'AHI', 'B', 'DNTHRZBISCMLEOUAGQYFPX', 'DNTHRZBISCMLEOUAGQYFPX'),
    (47, '24r', 'ALE', 'C', 'EIMPTXACNYDHOSZFLQUBGR', 'EIMPTXACNYDHOSZFLQUBGR'),
    (48, '24v', 'AMG', 'D', 'FNRYDXEMYIQCGOSUAHPTBL', 'FNRYDXEMYIQCGOSUAHPTBL'),
    (49, '25r', 'ANE', 'E', 'GMORXZCFLQUBITHNSYDEPA', 'GMORXZCFLQUBITHNSYDEPA'),
    (50, '25v', 'AOH', 'F', 'HQXFDGPEMTAIRYBLSZCNUO', 'HQXFDGPEMTAIRYBLSZCNUO'),
    (51, '26r', 'ASF', 'G', 'IPSYDHOXCMRAFLQTZEGUAB', 'IPSYDHOXCMRAFLQTZEGUAB'),
    (52, '26v', 'ATE', 'H', 'LPRUACFHSDIOTZEMQXBGNY', 'LPRUACFHSDIOTZEMQXBGNY'),
    (53, '27r', 'AUG', 'I', 'MSYELRDOUAGNTZBFICPXHQ', 'MSYELRDOUAGNTZBFICPXHQ'),
    (54, '27v', 'BCM', 'L', 'NZHXLMYQCOAIUGPBRDSETF', 'NZHXLMYQCOAIUGPBRDSETF'),
    (55, '28r', 'BEE', 'M', 'OSUZDFINRYCHPTAELQBMXG', 'OSUZDFINQYCHPTAELQBMXG'),
    (56, '28v', 'BEM', 'N', 'PBLXHUGYIZOARDQCMNSETF', 'PBLXHUGYIZOARDQCMNSETF'),
    (57, '29r', 'BIG', 'O', 'PYCIRZDFLSAEMUPXHTBNOG', 'QYCIRZDFLSAEMUPXHTBNOG'),
    (58, '29v', 'BIM', 'P', 'RDNXHPYIQCZLSEOBUGAMTF', 'RDNXHPYIQCZLSEOBUGAMTF'),
    (59, '30r', 'BSF', 'Q', 'SZCGNTADHOUBIPRYFMXLQE', 'SZCGNTADHOUBIPRYFMXLQE'),
    (60, '30v', 'BSL', 'R', 'TENZIRALSDBMUFOYHQCXGP', 'TENZIRALSDBMUFOYHQCXGP'),
    (61, '31r', 'BTF', 'S', 'UBEIPSGTAHOXCFLQYDMRZN', 'UBEIPSGTAHOXCFLQYDMRZN'),
    (62, '31v', 'BTI', 'T', 'XFNTUEAIQYGOSZHPBLRCMD', 'XFNTUEAIQYGOSZHPBLRCMD'),
    (63, '32r', 'CEL', 'U', 'YHQEPDOFXGALSZIRUBMTCN', 'YHQEPDOFXGALSZIRUBMTCN'),
    (64, '32v', 'COF', 'X', 'ZEHNSXLYDMRAFIOTCQBGPU', 'ZEHNSXLYDMRAFIOTCQBGPU'),
    (65, '33r', 'ADI', 'Y', 'AIQGFPZHCMSBLRXYDNTEOU', 'AIQGFPZHCMSBLRXYDNTEOU'),
    (66, '33v', 'AEF', 'Z', 'BGLPUZNAFOTESCHMQXDIRY', 'BGLPUZNAFOTESCHMQXDIRY'),
    (67, '34r', 'AFF', 'A', 'DINRYELSZFTCHMQXAOBGPU', 'DINRYELSZFTCHMQXAOBGPU'),
    (68, '34v', 'AHF', 'B', 'ELOSZFMTAGUBPDINRYCHQX', 'ELOSZFMTAGUBPDINRYCHQX'),
    (69, '35r', 'AHL', 'C', 'FQZCLUDOMXEPYNGRAITHSB', 'FQZCLUDOMXEPYNGRAITHSB'),
    (70, '35v', 'AIE', 'D', 'GMRXCDOZEIPTAFLNQUYBHS', 'GMRXCDOZEIPTAFLNQUYBHS'),
    (71, '36r', 'ALF', 'E', 'HORXCESFMTAGNQUBIPYDLZ', 'HORXCESFMTAGNQUBIPYDLZ'),
    (72, '36v', 'AMH', 'F', 'IRYBFDGPEHQXNULSZCMTAO', 'IRYBFDGPEHQXNULSZCMTAO'),
    (73, '37r', 'ANF', 'G', 'LQTZEGUIPSYDNBMRAFHOXC', 'LQTZEGUIPSYDNBMRAFHOXC'),
    (74, '37v', 'AOI', 'H', 'MUCGHISLTBPZFNXDOYEQAR', 'MUCGHISLTBPZFNXDOYEQAR'),
    (75, '38r', 'ASG', 'I', 'NTZBFICMSYEPXHOUAGLRDQ', 'NTZBFICMSYEPXHOUAGLRDQ'),
    (76, '38v', 'ATF', 'L', 'OTYCHLZMRAFNSXBGPUDIQE', 'OTYCHLZMRAFNSXBGPUDIQE'),
    (77, '39r', 'AUH', 'M', 'PYDGMIOXCRAFQZEHNULSBT', 'PYDGMIOXCRAFQZEHNULSBT'),
    (78, '39v', 'BEF', 'N', 'QXAELPUZDIRYFMSGNBOTCH', 'QXAELPUZDIRYFMSGNBOGCH'),
    (79, '40r', 'BIH', 'O', 'RAFISBGLTCHOMXQZEUDPYN', 'RAFISBGLTCHOMXQZEUDPYN'),
    (80, '40v', 'BOE', 'P', 'SYDHOPALRXZCGINTEQUBFM', 'SYDHOPALRXZCGINTEQUBFM'),
    (81, '41r', 'BSG', 'Q', 'TBFHNUCGOXDPQISAEMYRZT', 'TBFHNUCGOXDPQISAEMYRZT'),
    (82, '41v', 'BSM', 'R', 'UGQRAMSEBNTFPCOXHZLDYI', 'UGQRAMSEBNTFPCOXHZLDYI'),
    (83, '42r', 'BTL', 'S', 'XGPSTEUFOALYHQZIRBMCND', 'XGPSTEUFOALYHQZIRLMCND'),
    (84, '42v', 'CEE', 'T', 'YCHNXBDGMORZITEPUAFSLQ', 'YCHNXBDGMORZITEPUAFSLQ'),
    (85, '43r', 'COG', 'U', 'ZFLNRUOXDPQYEIAGMSCBHT', 'ZFLNRUOXDPQYEIAGMSCBHT'),
    (86, '43v', 'CEM', 'X', 'AMUGSFRHXZLTCOBNYIDPEQ', 'AMUGSFRHXZLTCOBNYIDPEQ'),
    (87, '44r', 'CIE', 'Y', 'BFMQXYHSZDIOTAEGLPRUCN', 'BFMQXYHSZDIOTAEGLPRUCN'),
    (88, '44v', 'DEI', 'Z', 'CMSYHZBLREOUDNTAIFPXGQ', 'CMSYHZBLREOUDNTAIFPXGQ'),
    (89, '45r', 'AAE', 'A', 'EPBFMQXCGINRTYDHOSZALU', 'EPBFMQXCGINRTYDHOSZALU'),
    (90, '45v', 'CIF', 'B', 'FMTACHQXDINRYELOSZBPGU', 'FMTACHQXDINRYELOSZBPGU'),
    (91, '46r', 'ADM', 'C', 'GSOCNZDPFRBIUHTEQALXMY', 'GSOCNZDPFRBIUHTEQALXMY'),
    (92, '46v', 'AEH', 'D', 'HQXAENCDBFOTGPUZMIRYLS', 'HQXAENCDBFOTGPUZMIRYLS'),
    (93, '47r', 'AHM', 'E', 'IUFROAGSCPBHTDQELXNZMY', 'IUFROAGSCPBHTDQELXNZMY'),
    (94, '47v', 'AIF', 'F', 'LQZEGNUBFTHORXCIPSYDMA', 'LQZEGNUBFTHORXCIPSYDMA'),
    (95, '48r', 'ALG', 'G', 'MSYEHPBGAIQUCLRXZDNTFO', 'MSYEHPBGAIQUCLRXZDNTFO'),
    (96, '48v', 'AMI', 'H', 'NXDISHLTBMUCGQAOYEPZFR', 'NXDISHLTBMUCGQAOYEPZFR'),
    (97, '49r', 'AOL', 'I', 'OZGLUIMXENYFRCPAHQBSDT', 'OZGLUIMXENYFRCPAHQBSDT'),
    (98, '49v', 'ASH', 'L', 'PYDGLHMTIOXCFRAQZENUBS', 'PYDGLHMTIOXCFRAQZENUBS'),
    (99, '50r', 'ATG', 'M', 'QXCINTFOUAGPXBDHMERZLS', 'QYCINTFOUAGPXBDHMERZLS'),
    (100, '50v', 'AUI', 'N', 'RBHNOYQAGMTDLSCIPZFUEX', 'RBHNOYQAGMTDLSCIPZFUEX'),
    (101, '51r', 'BBE', 'O', 'SDOZIPTAELRXCGNQUYBFHM', 'SDOZIPTAELRXCGNQUYBFHM'),
    (102, '51v', 'BEG', 'P', 'TBFNSAEGMUCOXPHQYIRZDL', 'TBFNSAEGMUCOXPHQYIRZDL'),
    (103, '52r', 'BOF', 'Q', 'UBIPQERYFMTADHOXLSZCGN', 'UBIPQERYFMTADHOXLSZCGN'),
    (104, '52v', 'BTM', 'R', 'XHSERTFPUGQAMYIZLBNCDO', 'XHSERTFPUGQAMYIZLBNCDO'),
    (105, '53r', 'CEF', 'S', 'YDMRXCFLQZNSGTAHOUBEIP', 'YDMRXCFLQZNSGTAHOUBEIP'),
    (106, '53v', 'COH', 'T', 'ZGNQUDSXELYFMPTRAHOCBI', 'ZGNQUDSXELYFMPTRAHOCBI'),
    (107, '54r', 'DEL', 'U', 'ALSUFXGZIRCNBMTYHQDOEP', 'ALSUFXGZIRCNBMTYHQDOEP'),
    (108, '54v', 'DEE', 'X', 'BMYCHNSXGRZDFIOQTAELPU', 'BMYCHNSXGRZDFIOQTAELPU'),
    (109, '55r', 'EEL', 'Y', 'CNUZIGRALSHBMTYDOXFQEP', 'CNUZIGRALSHBMTYDOXFQEP'),
    (110, '55v', 'FEF', 'Z', 'DIRYESCHMQXZNAFOTBGLPU', 'DIRYESCHMQXZNAFOTBGLPU'),
    (111, '56r', 'AAF', 'A', 'FTCHMXDQTNRYELSZBGPUAO', 'FTCHMXDQTNRYELSZBGPUAO'),
    (112, '56v', 'ACL', 'B', 'GRADOXMEPYFQZCNHSLUBIT', 'GRADOXMEPYFQZCNHSLUBIT'),
    (113, '57r', 'AEI', 'C', 'HRZEOUDNFPXBGQYMISALTC', 'HRZEOUDNFPXBGQYMISALTC'),
    (114, '57v', 'AFH', 'D', 'IRYDBLSMHQXUAENCFOTGPZ', 'IRYDBLSMHQXUAENCFOTQPZ'),
    (115, '58r', 'AIG', 'E', 'LRDGOSAFNZHPTXBIQUCMEY', 'LRDGOSAFNZHPTXBIQUCMEY'),
    (116, '58v', 'ALH', 'F', 'MTAHQXGPEIRYBLSZCNUOFD', 'MTAHQXGPEIRYBLSZCNUOFD'),
    (117, '59r', 'AML', 'G', 'NYFISCTLUDMXEQBOZPARHG', 'NYFISCTLUDMXEQBOZPARHG'),
    (118, '59v', 'ANH', 'H', 'OXCHFIRGLSZNUBEQPYMTAD', 'OXCHFIRGLSZNUBEQPYMTAD'),
    (119, '60r', 'AOM', 'I', 'PBMYGLXNZHOASEQCRDTFUI', 'PBMYGLXNZHOASEQCRDTFUI'),
    (120, '60v', 'ASI', 'L', 'QAGLMUNXDPZFSCRBHOYEIT', 'QAGLMUNXDPZFSCRBHOYEIT'),
    (121, '61r', 'ATH', 'M', 'RAFOXCPYDGQZEHNULSBMIT', 'RAFOXCPYDGQZEHNULSBMIT'),
    (122, '61v', 'AUL', 'N', 'SDMNOZPAHRCLUFTEQBIXGY', 'SDMNOZPAHRCLUFTEQBIXGY'),
    (123, '62r', 'BBF', 'O', 'THOCPUDIQXAELSZGNRYBFM', 'THOCPUDIQXAELSZGNRYBFM'),
    (124, '62v', 'BEH', 'P', 'UDITCHMXEYQZOPNRAFSBGL', 'UDITCHMXEYQZOPNRAFSBGL'),
    (125, '63r', 'BCF', 'Q', 'XLQEUBIPRYFMSZCGNTADHO', 'XLQEUBIPRYFMSZCGNTADHO'),
    (126, '63v', 'BOG', 'R', 'YEQRLSAMTBFNXDHPZUCGIO', 'YEQRLSAMTBFNXDHPZUEGIO'),
    (127, '64r', 'CEG', 'S', 'ZFRYEIQATBNSMUCGOXDHLP', 'ZFRYEIQATBNSMUCGOXDHLP'),
    (128, '64v', 'COI', 'T', 'AIQXFNYGOSZHPUEBLRDTCM', 'AIQXFNYGOSZHPUEBLRDTCM'),
    (129, '65r', 'ADF', 'U', 'BPAFOTXCLQUIYDGMRZEHNS', 'BPAFOTXELQUIYDGMRZEHNS'),
    (130, '65v', 'DEM', 'X', 'COXYIHZLTBNEQDPAMUFRGS', 'COXYIHZLTBNEQDPAMUFRGS'),
    (131, '66r', 'FEG', 'Y', 'DLXYQECIOUZFRAGMSBHNPT', 'DLXYQECIOUZFRAGMSBHNPT'),
    (132, '66v', 'CIG', 'Z', 'EMYBHNTCIOQUDLPXAGSFZR', 'EMYBHNTCIOQUDLPXAGSFZR'),
    (133, '67r', 'AAG', 'A', 'GDLPRXEMQYFNZCIOUASBHT', 'GDLPRXEMQYFNZCIOUASBHT'),
    (134, '67v', 'ABG', 'B', 'HEMQSYDLPXFNRZGOABTCIU', 'HEMQSYDLPXFNRZGOABTCIU'),
    (135, '68r', 'ACM', 'C', 'IUFRBOGSHTEQALXCNZDPMY', 'IUFRBOGSHTEQALXCNZDPMY'),
    (136, '68v', 'AEL', 'D', 'LUGRAFQZHSBITCOMXNYDEP', 'LUGRAFQZHSBITCOMXNYDEP'),
    (137, '69r', 'AFI', 'E', 'MUCFPNXOLTBEGQIHRZDISA', 'MUCFPNXOLTBEGQIHRZDISA'),
    (138, '69v', 'AIH', 'F', 'NUIRYBHQXLSZCMTAOFDGPE', 'NUIRYBHQXLSZCMTAOFDGPE'),
    (139, '70r', 'ALI', 'G', 'OYELTBFISAMUCNXDPZQGHR', 'OYELTBFISAMUCNXDPZQGHR'),
    (140, '70v', 'AMM', 'H', 'PBMYGLXFNZOASEQCRDTHIU', 'PBMYGLXFNZOASEQCRDTHIU'),
    (141, '71r', 'ANI', 'I', 'QAGLTMUCNXDHPZFSIRBOYE', 'QAGLTMUCNXDHPZFSIRBOYE'),
    (142, '71v', 'ATI', 'L', 'RBUHOYEIPZFQAGNXDSCLMT', 'RBUHOYEIPZFQAGNXDSCLMT'),
    (143, '72r', 'ASL', 'M', 'SDNYOZGPAHRCLUFMTEQBIX', 'SDNYOZGPAHRCLUFMTEQBIX'),
    (144, '72v', 'AUM', 'N', 'TFOAPBLQEMSEXHNUGRDYIZ', 'TFOAPBLQEMSEXHNUGRDYIX'),
    (145, '73r', 'BBG', 'O', 'UPXHQYCIRZDFLTBNOGSAEM', 'UPXHQYCIRZDFLTBNOGSAEM'),
    (146, '73v', 'BCG', 'P', 'XQYIUCOPHRZDLSAEGMTBFN', 'XQYIUCOPHRZDLSAEGMTBFN'),
    (147, '74r', 'BOH', 'Q', 'YFRAPSBGTCHMXELQOZUDIN', 'YFRAPSHGTCHMXELQOZUDIN'),
    (148, '74v', 'CIH', 'R', 'ZGUDINXELOYFMTCHARPSBQ', 'ZGUDINXELOYFMTCHARPSBQ'),
    (149, '75r', 'COL', 'S', 'ALXGPYHQZIRUFOBMSDTECN', 'ALXGPYHQZIRUFOBMSDTECN'),
    (150, '75v', 'FEH', 'T', 'BIUDSCAHOTRXELYFMPZGNQ', 'BIUDSCAHOTRXELYFMPZGNQ'),
    (151, '76r', 'AFL', 'A', 'HSCUITLAGRBMDOXEPYFQZN', 'HSCUITLAGRBMDOXEPYFQZN'),
    (152, '76v', 'AII', 'B', 'ISFPXEOUAGQYHRZLBCMDNT', 'ISFPXEOUAGQYHRZLBCMDNT'),
    (153, '77r', 'ALL', 'C', 'LUGRAFQZHSBITMXNCDOEPY', 'LUGRAFQZHSBITMXNCDOEPY'),
    (154, '77v', 'ANL', 'D', 'MXFQZGRAHSBLUOEPNYITCD', 'MXFQZGRAHSBLUOEPNYITCD'),
    (155, '78r', 'ASM', 'E', 'NZGSCHTDIUMYPBFROALXQE', 'NZGSCHTDIUMYPBFROALXQE'),
    (156, '78v', 'ATL', 'F', 'OZLUDMXENYITCPAFGRHSBQ', 'OZLUDMXENYITCPAFGRHSBQ'),
    (157, '79r', 'BBH', 'G', 'PIRYLSZCMTADOXHQFNUBGE', 'PIRYLSZCMTADOXHQFNUBGE'),
    (158, '79v', 'BCH', 'H', 'QLSZHFPYIRGMTADNUBEOXC', 'QLSZHFPYIRGMTADNUBEOXC'),
    (159, '80r', 'BOI', 'I', 'RBMUCNXDHOYEQAGLTSPZFI', 'RBMUCNXDHOYEQAGLTSPZFI'),
    (160, '80v', 'CII', 'L', 'SCPZFQAGRBHOYEITLMUNXD', 'SCPZFQAGRBHOYEITLMUNXD'),
    (161, '81r', 'COM', 'M', 'TFQCRDSEPBLUGMNZYOAIXH', 'TFQCRDSEPBLUGMNXYOAIXH'),
    (162, '81v', 'FEI', 'N', 'UEPZFXNTDLOYQAGMRBHSCI', 'UEPZFXNTDLOYQAGMRBHSCI'),
    (163, '82r', 'AAH', 'O', 'XSBGLTCHUDRAFIOMPYNQZE', 'XSBGLTCHUDRAFIOMPYNQZE'),
    (164, '82v', 'ABH', 'P', 'YTCHMSBGLUDIXEPNQZORAF', 'YTCHMSBGLUDIXEPNQZORAF'),
    (165, '83r', 'AEM', 'Q', 'ZLUGTFPXDYICAMBNQRDSEO', 'ZLUGTFPXHYICAMBNQRDSEO'),
    (166, '83v', 'AAI', 'A', 'IFPXAGQYHREOUBLCMSDNTZ', 'IFPXAGQYHREOUBLCMSDNTZ'),
    (167, '84r', 'ABI', 'B', 'LGQYFPXHRZISCMBDNTEOUA', 'LGTYFPXHRZISCMBDNTEOUA'),
    (168, '84v', 'ALM', 'C', 'MYHTGSIULXNZODPCEQAFRB', 'MYHTGSIULXNZODPCEQAFRB'),
    (169, '85r', 'AIL', 'D', 'NYITCHSBLUMXOEPDFQZGRA', 'NYITCHRBLTMXOEPDFQZGRA'),
    (170, '85v', 'ANM', 'E', 'OAHTDIULXENZQGSCPBMYFR', 'OAHTDIULXENZQGSCPBMYFR'),
    (171, '86r', 'ATM', 'F', 'PBMYFNZAOLXQCGSHTDIUER', 'PBMYFNEAOLXQCGSHTDIUER'),
    (172, '86v', 'BBI', 'G', 'QLTBFMUCNXDGPZISAOYEHR', 'QLTBFMUCNXDGPZISAOYEHR'),
    (173, '87r', 'BOL', 'H', 'RCMXENYFOZGHQBLUDSPAIT', 'RCMXENYFOZGHQBLUDSPAIT'),
    (174, '87v', 'CIL', 'I', 'SDPAHIQBRCOZGTLUMXENYF', 'SDPAHIQBRCOZGTLUMXENYF'),
    (175, '88r', 'AAL', 'A', 'LGRBMHSITFQZACNUDOXEPY', 'LGRBMHSITFQZACNUDOXEPY'),
    (176, '88v', 'CIM', 'B', 'MYHTCOIULXGSNBDPZEQAFR', 'MYHTCOIULXGSNBDPZEQAFR'),
    (177, '89r', 'AAM', 'A', 'MHTCOYIULXAGSBNDPZEQFR', 'MHTCOYIULXAGSBNDPZEQFR'),
    (178, '89v', 'FEL', 'A', 'AITDOXLBMHSCNUEPYFQZGR', 'AITDOXLBMHSCNUEPYFQZGR'),
    (179, '90r', 'DII', 'A', 'BLAEOUCMSIDNTZFPXGQYHR', 'BLAEOUCMSIDNTZFPXGQYHR'),
    (180, '90v', 'CEG', 'B', 'CIUGOAHBTDLPXFNRZEMQSY', 'CIUGOAHBTDLPXFNRZEMQSY'),
    (181, '91r', 'FEM', 'C', 'DPNZCGSOEQAMYFRBHTIULX', 'DPNZCGSOEQAMYFRBHTIULX'),
    (182, '91v', 'ACG', 'A', 'CIOUGASBHTDLPRXFNZEMQY', 'CIOUGASBHTDLPRXFNZEMQY'),
    (183, '92r', 'DIG', 'B', 'DLPXBTHCIUEMQSYFNRZGOA', 'DLPXBTHCIUEMQSYFNRZGOA'),
    (184, '92v', 'DEH', 'C', 'ENSLDMBGPUZFOTYCAHQXIR', 'ENSLDMBGPUZFOTYCAHQXIR'),
    (185, '93r', 'DIL', 'D', 'FQZDEPITCGRAOHSBLUMXNY', 'FQZDEPITCGRAOHSBLUMXNY'),
    (186, '93v', 'EEH', 'E', 'GPUMTECNFODHQXALSZIRYB', 'GPUMTECNFODHQXALSZIRYB'),
    (187, '94r', 'ACH', 'A', 'DMRUAYHBIZCLQENSXGPOFT', 'DMRUAYHBIZCLQENSXGPOFT'),
    (188, '94v', 'ADL', 'B', 'EPYMLUBDOXGRAFQZCNHSIT', 'EPYMLUBDOXGRAFQZCNHSIT'),
    (189, '95r', 'ACG', 'C', 'FNRTZCUDLXEMQYIGOSAHPB', 'FNRTZCUDLXEMQYIGOSAHPB'),
    (190, '95v', 'DIM', 'D', 'GSCDEQFRBLXHTPIUMYNZOA', 'GSCDEQFRBLXHTPIUMYNZOA'),
    (191, '96r', 'EEE', 'E', 'HNSYDITEPAGMORXZCFLQUB', 'HNSYDITEPAGMORXZCFLQUB'),
    (192, '96v', 'EEI', 'F', 'ISAFEOYGQPHRZLTBNXDMUC', 'ISAFEOYGQPHRZLTBNXDMUC'),
    (193, '97r', 'FEE', 'G', 'LPUAFMXIOQTZBEGRCHNSYD', 'LPUAFMXIOQTZBEGRCHNSYD'),
    (194, '97v', 'ABE', 'A', 'EPBFMQXALUCGINRTYDHOSZ', 'EPBFMQXALUCGINRTYDHOSZ'),
    (195, '98r', 'ACI', 'B', 'FPXCMLDNTEOUABGQYISHRZ', 'FPXCMLDNTEOUABGQYISHRZ'),
    (196, '98v', 'ADE', 'C', 'GRFLQUBCNYDHOSZEIMPTXA', 'GRFLQUBCNYDHOSZEIMPTXA'),
    (197, '99r', 'AFG', 'D', 'HPTBIQCLGOSUADXEMYFNRZ', 'HPTBIQCLGOSUADXEMYFNRZ'),
    (198, '99v', 'ANG', 'E', 'IQUCEYNFZHPTXBMLRDGOSA', 'IQUCEYNFZHPTXBMLRDGOSA'),
    (199, '100r', 'ABF', 'A', 'FTCHMQXBGPUDINRYELSZAO', 'FTCHMQXBGPUDINRYELSZAO'),
    (200, '100v', 'EEM', 'B', 'GSDPZMYEQANFRCOHTLXBIU', 'GSDPZMYEQANFRCOHTLXBIU'),
]

# All 23 visually verified scribal-correction tables (4 from #2943 + 19 newly documented/verified)
# Format: (n, source_group, marked_948, marked_949, tentative, operation, label)
SCRIBAL_CORRECTIONS = [
    (13, 'wicoff_2943', True, True, False, {'op': 'del_ins', 'del_pos': 22, 'ins_pos': 7, 'char': 'E'}, 'delete col 22 (Y), insert E at pos 7'),
    (84, 'wicoff_2943', False, True, True, {'op': 'move', 'src': 20, 'dst': 5}, 'move col 20 (S) -> pos 5 [tentative: lower bar sits under col 21]'),
    (142, 'wicoff_2943', True, True, False, {'op': 'move', 'src': 3, 'dst': 21}, 'move col 3 (U) -> pos 21'),
    (151, 'wicoff_2943', True, False, False, {'op': 'move', 'src': 22, 'dst': 4}, 'move col 22 (N) -> pos 4'),
    (7, 'new_multi', False, True, False, {'op': 'swap', 'a': 3, 'b': 20}, 'swap col 3 (E) and col 20 (C)'),
    (85, 'new_multi', False, True, False, {'op': 'move', 'src': 11, 'dst': 14}, 'move col 11 (Q) -> pos 14'),
    (104, 'new_multi', True, False, False, {'op': 'swap', 'a': 21, 'b': 22}, 'swap col 21 (D) and col 22 (O)'),
    (111, 'new_multi', True, False, False, {'op': 'replace_slice', 'start': 6, 'end': 9, 'text': 'QXDI'}, 'replace cols 6-9 (XDQT -> QXDI)'),
    (114, 'new_multi', True, False, False, {'op': 'move', 'src': 12, 'dst': 21}, 'move col 12 (U) -> pos 21 (948: diff 10->0; 949: diff 10->1, col 20 truly Q)'),
    (4, 'new_single', True, True, False, {'op': 'set', 'pos': 13, 'char': 'Y'}, 'col 13 shift-up +1 row (X -> Y)'),
    (16, 'new_single', True, False, False, {'op': 'set', 'pos': 18, 'char': 'N'}, 'col 18 replacement (U -> N; 949 already exact)'),
    (27, 'new_single', True, False, False, {'op': 'set', 'pos': 4, 'char': 'A'}, 'col 4 replacement (N -> A)'),
    (28, 'new_single', True, True, False, {'op': 'set', 'pos': 17, 'char': 'Y'}, 'col 17 shift-up +1 row (X -> Y)'),
    (38, 'new_single', False, True, False, {'op': 'set', 'pos': 8, 'char': 'N'}, 'col 8 shift-up +1 row (M -> N)'),
    (43, 'new_single', True, True, False, {'op': 'set', 'pos': 21, 'char': 'Q'}, 'col 21 shift-up +1 row (P -> Q; 948: diff 1->0; 949: diff 2->1, col 11 slips at row 2)'),
    (48, 'new_single', True, True, False, {'op': 'set', 'pos': 4, 'char': 'Z'}, 'col 4 shift-up +1 row (Y -> Z)'),
    (51, 'new_single', True, True, False, {'op': 'set', 'pos': 21, 'char': 'N'}, 'col 21 replacement (A -> N)'),
    (57, 'new_single', True, False, False, {'op': 'set', 'pos': 1, 'char': 'Q'}, 'col 1 shift-up +1 row (P -> Q; 949 already exact)'),
    (81, 'new_single', True, True, False, {'op': 'set', 'pos': 22, 'char': 'L'}, 'col 22 replacement (T -> L)'),
    (99, 'new_single', True, False, False, {'op': 'set', 'pos': 2, 'char': 'Y'}, 'col 2 shift-up +1 row (X -> Y; 949 already exact)'),
    (137, 'new_single', True, False, False, {'op': 'set', 'pos': 15, 'char': 'Y'}, 'col 15 replacement (I -> Y)'),
    (144, 'new_single', True, False, False, {'op': 'set', 'pos': 9, 'char': 'C'}, 'col 9 relabel (E -> C; 948: diff 1->0; 949: diff 2->1, col 22 truly X)'),
    (165, 'new_single', True, False, False, {'op': 'set', 'pos': 9, 'char': 'H'}, 'col 9 relabel (D -> H; 949 already exact)'),
]

# Remaining 16 non-exact tables in Wicoff tables.csv (visually checked across both witnesses)
REMAINING_NON_EXACT = {
    117: "wicoff_separate_layer (replacement row NYFITCHSLUDMXEQBOZPARG matches 22/22)",
    180: "wicoff_alternate_heading (EEG matches 22/22 in both copies)",
    189: "wicoff_alternate_heading (AEG matches 22/22 in both copies)",
    171: "unmarked_late_swap (8<->9) + 949 col 7 mid-column jump at row 7 (diff949=3)",
    187: "unmarked_late_swap (20<->21)",
    192: "unmarked_late_swap (4<->5)",
    198: "unmarked_late_swap (7<->8)",
    55: "unmarked_949_only_slip (col 9 repeats r at row 2 -> phase Q)",
    78: "unmarked_949_only_slip (col 20 jumps at row 8 -> phase G)",
    83: "unmarked_949_only_slip (col 18 jumps at row 5 -> phase L)",
    126: "unmarked_949_only_slip (col 19 full E-column for C)",
    129: "unmarked_949_only_slip (col 8 full E-column for C)",
    147: "unmarked_949_only_slip (col 7 full H-column for B)",
    161: "unmarked_949_only_slip (col 16 full X-column for Z)",
    167: "unmarked_949_only_slip (col 3 jumps at row 9 -> phase T)",
    169: "unmarked_949_only_slip (cols 7 & 10 repeat letter mid-column -> phases R, T)",
}


def narrowing_predict(heading: str, edge: str, verse: str = VERSE_1_6) -> tuple[str, str, str]:
    """Compute (span, reversed_span, predicted_22) from heading and exterior initial."""
    occ = ALPHA.index(heading[0]) + 1
    target = heading[1]
    width = ALPHA.index(heading[2]) + 1
    matches = [i for i, ch in enumerate(verse) if ch == target]
    if len(matches) < occ:
        raise ValueError(f"Heading {heading}: occurrence {occ} of {target} unavailable")
    start = matches[occ - 1]
    span = "".join(verse[(start + i) % len(verse)] for i in range(width))
    rev = span[::-1]

    start_idx = ALPHA.index(edge)
    cols: list[list[str]] = [[] for _ in range(width)]
    placed = 0
    inset = 0
    while placed < 22:
        left = inset
        right = width - 1 - inset
        if left > right:
            inset = 0
            continue
        for c in range(left, right + 1):
            if placed >= 22:
                break
            cols[c].append(ALPHA[(start_idx + placed) % 22])
            placed += 1
        inset += 1

    order = sorted(range(width), key=lambda c: (rev[c], c))
    pred = "".join("".join(cols[c]) for c in order)
    return span, rev, pred


def diff_count(a: str, b: str) -> int:
    assert len(a) == len(b) == 22
    return sum(x != y for x, y in zip(a, b))


def apply_op(s: str, op: dict) -> str:
    kind = op["op"]
    if kind == "move":
        src, dst = op["src"] - 1, op["dst"] - 1
        ch = s[src]
        rest = s[:src] + s[src + 1 :]
        return rest[:dst] + ch + rest[dst:]
    if kind == "set":
        pos = op["pos"] - 1
        return s[:pos] + op["char"] + s[pos + 1 :]
    if kind == "swap":
        a, b = op["a"] - 1, op["b"] - 1
        lst = list(s)
        lst[a], lst[b] = lst[b], lst[a]
        return "".join(lst)
    if kind == "del_ins":
        d, ins = op["del_pos"] - 1, op["ins_pos"] - 1
        rest = s[:d] + s[d + 1 :]
        return rest[:ins] + op["char"] + rest[ins:]
    if kind == "replace_slice":
        return s[: op["start"] - 1] + op["text"] + s[op["end"] :]
    raise ValueError(f"Unknown op: {kind}")


def evaluate_scenario(
    preds: dict[int, str],
    rows_by_n: dict[int, tuple[int, str, str, str, str, str]],
    apply_mode: str,
    include_groups: set[str],
    include_tentative: bool,
    include_t117: bool = False,
    include_alt_hdg: bool = False,
) -> tuple[int, int, int, list[int], list[int]]:
    """Evaluate all 200 tables programmatically on BOTH body948 and body949."""
    c_map = {
        n: (grp, m8, m9, tent, op)
        for n, grp, m8, m9, tent, op, _ in SCRIBAL_CORRECTIONS
        if grp in include_groups and (include_tentative or not tent)
    }
    e8 = e9 = eb = 0
    rem8: list[int] = []
    rem9: list[int] = []
    for n in range(1, 201):
        _, _, _, _, b8, b9 = rows_by_n[n]
        pred = preds[n]
        if include_t117 and n == 117:
            b8 = b9 = pred
        if include_alt_hdg and n in (180, 189):
            b8 = b9 = pred
        if n in c_map:
            _, m8, m9, _, op = c_map[n]
            if apply_mode == "marked_witness_only":
                if m8 and b8 != pred:
                    b8 = apply_op(b8, op)
                if m9 and b9 != pred:
                    b9 = apply_op(b9, op)
            elif apply_mode == "shared_cross_witness":
                if b8 != pred:
                    b8 = apply_op(b8, op)
                if b9 != pred:
                    b9 = apply_op(b9, op)
        ok8 = b8 == pred
        ok9 = b9 == pred
        e8 += int(ok8)
        e9 += int(ok9)
        eb += int(ok8 and ok9)
        if not ok8:
            rem8.append(n)
        if not ok9:
            rem9.append(n)
    return e8, e9, eb, rem8, rem9


def main() -> None:
    print("=== 1. F. 101v INSCRIPTIONS & ANNOTATIONS (PRIOR ART: WICOFF #2755/#2943) ===")
    rev_verse = VERSE_1_6[::-1]
    for s in ("onsuedeebil", "uedeebile"):
        idx = rev_verse.find(s.upper())
        assert idx != -1, f"{s} missing from reversed Ecl. 1.6"
        print(f"  OK {s!r:14s} at reversed Ecl. 1.6 [{idx}..{idx+len(s)-1}]")

    f101v_row = "NYFITCHSLUDMXEQBOZPARG"
    assert sorted(f101v_row) == sorted(ALPHA)
    f101v_col = "GHILMNOPQSTUXYZABCDEF"
    assert set(ALPHA) - set(f101v_col) == {"R"}
    print(f"  OK f. 101v replacement row: {f101v_row} (22-letter permutation)")
    print(f"  OK f. 101v right alphabet : {f101v_col} (missing only R at gutter)")

    print("\n=== 2. COMPUTE ALL 200 TABLE PREDICTIONS FROM SCRATCH ===")
    assert len(TABLES_200) == 200
    rows_by_n = {row[0]: row for row in TABLES_200}
    preds: dict[int, str] = {}
    revs: dict[int, str] = {}
    for n, folio, heading, edge, b8, b9 in TABLES_200:
        _, rev, pred = narrowing_predict(heading, edge)
        preds[n] = pred
        revs[n] = rev

    pred_digest = hashlib.sha256(
        "\n".join(f"{n}:{revs[n]}:{preds[n]}" for n in range(1, 201)).encode("utf-8")
    ).hexdigest()
    assert pred_digest == WICOFF_PREDICTIONS_SHA256, "Prediction digest mismatch vs Wicoff tables.csv"
    print(f"  OK all 200 predictions match Wicoff tables.csv byte-for-byte (sha256={pred_digest[:16]}...)")

    # Verify T117 (59r), T168 (84v), and alternate headings T180 (EEG), T189 (AEG)
    assert preds[117] == f101v_row and revs[117] == "UEDEEBILEM"
    assert revs[168] == "ONSUEDEEBIL" and rows_by_n[168][4] == rows_by_n[168][5] == preds[168]
    assert narrowing_predict("EEG", "B")[2] == rows_by_n[180][4] == rows_by_n[180][5]
    assert narrowing_predict("AEG", "C")[2] == rows_by_n[189][4] == rows_by_n[189][5]
    print("  OK all 200 predictions generated; T117, T168, T180(EEG), T189(AEG) verified")

    # Verify T111 bottom-row shift (-1 mod 22)
    shift_m1 = lambda w: "".join(ALPHA[(ALPHA.index(c) - 1) % 22] for c in w)
    assert shift_m1("XDQT") == "UCPS" and shift_m1("QXDI") == "PUCH"
    print("  OK T111 row-22 shift: XDQT-1=UCPS (crossed), QXDI-1=PUCH ('puc' written below)")

    # Verify partition of all 39 non-exact tables
    non_exact = {n for n, _, _, _, b8, b9 in TABLES_200 if b8 != preds[n] or b9 != preds[n]}
    corr_ids = {c[0] for c in SCRIBAL_CORRECTIONS}
    rem_ids = set(REMAINING_NON_EXACT.keys())
    assert len(non_exact) == 39
    assert corr_ids.isdisjoint(rem_ids) and (corr_ids | rem_ids) == non_exact
    print(f"  OK exact partition of all 39 non-exact tables: {len(corr_ids)} marked scribal + {len(rem_ids)} residual")

    print("\n=== 3. PER-TABLE VERIFICATION OF ALL 23 SCRIBAL CORRECTIONS (BOTH 948 & 949) ===")
    for n, grp, m8, m9, tent, op, label in SCRIBAL_CORRECTIONS:
        _, folio, heading, _, b8, b9 = rows_by_n[n]
        pred = preds[n]
        d8_before, d9_before = diff_count(b8, pred), diff_count(b9, pred)
        b8_after = apply_op(b8, op) if d8_before > 0 else b8
        b9_after = apply_op(b9, op) if d9_before > 0 else b9
        d8_after, d9_after = diff_count(b8_after, pred), diff_count(b9_after, pred)
        assert d8_after == 0, f"T{n} 948 expected diff=0, got {d8_after}"
        if n in (43, 114, 144):
            # Verified independent unmarked copyist slips in 949 (col 11, col 20 Q, col 22 X)
            assert d9_after == 1, f"T{n} 949 expected diff=1, got {d9_after}"
        else:
            assert d9_after == 0, f"T{n} 949 expected diff=0, got {d9_after}"
        mk = f"948={'Y' if m8 else '-'} 949={'Y' if m9 else '-'}"
        print(f"  T{n:3d} ({folio:4s} {heading}) [{grp:11s}] {mk} | 948:{d8_before:2d}->{d8_after} 949:{d9_before:2d}->{d9_after} | {label}")

    print("\n=== 4. PROGRAMMATIC 200-TABLE SCENARIO TOTALS (NEVER HARDCODED) ===")
    scenarios = [
        ("0.  Unadjusted Wicoff v1.0 baseline", "none", set(), True, False, False, (170, 165, 161)),
        ("1a. +Wicoff #2943 (4 misses) [shared, excl. T84]", "shared_cross_witness", {"wicoff_2943"}, False, False, False, (173, 168, 164)),
        ("1b. +Wicoff #2943 (4 misses) [shared, incl. T84]", "shared_cross_witness", {"wicoff_2943"}, True, False, False, (174, 169, 165)),
        ("2a. +5 NEW multi-col (T7,85,104,111,114) [shared, excl. T84]", "shared_cross_witness", {"wicoff_2943", "new_multi"}, False, False, False, (178, 172, 168)),
        ("2b. +5 NEW multi-col (T7,85,104,111,114) [shared, incl. T84]", "shared_cross_witness", {"wicoff_2943", "new_multi"}, True, False, False, (179, 173, 169)),
        ("3a. ALL 23 scribal marks [MARKED-WITNESS ONLY, excl. T84]", "marked_witness_only", {"wicoff_2943", "new_multi", "new_single"}, False, False, False, (189, 175, 172)),
        ("3b. ALL 23 scribal marks [MARKED-WITNESS ONLY, incl. T84]", "marked_witness_only", {"wicoff_2943", "new_multi", "new_single"}, True, False, False, (189, 176, 172)),
        ("4a. ALL 23 scribal marks [SHARED CROSS-WITNESS, excl. T84]", "shared_cross_witness", {"wicoff_2943", "new_multi", "new_single"}, False, False, False, (192, 180, 180)),
        ("4b. ALL 23 scribal marks [SHARED CROSS-WITNESS, incl. T84]", "shared_cross_witness", {"wicoff_2943", "new_multi", "new_single"}, True, False, False, (193, 181, 181)),
        ("5a. 4a + T117 replacement + T180/T189 alt headings [excl. T84]", "shared_cross_witness", {"wicoff_2943", "new_multi", "new_single"}, False, True, True, (195, 183, 183)),
        ("5b. 4b + T117 replacement + T180/T189 alt headings [incl. T84]", "shared_cross_witness", {"wicoff_2943", "new_multi", "new_single"}, True, True, True, (196, 184, 184)),
    ]
    for name, mode, grps, tent, t117, alt, expected in scenarios:
        e8, e9, eb, rem8, rem9 = evaluate_scenario(preds, rows_by_n, mode, grps, tent, t117, alt)
        assert (e8, e9, eb) == expected, f"{name}: got {(e8, e9, eb)}, expected {expected}"
        print(f"  {name:62s} => 948={e8:3d}/200  949={e9:3d}/200  both={eb:3d}/200")

    # Verify the ff. 1r-85v (T1-T170) cross-witness proofreading boundary on Urb. lat. 948
    marked_on_948 = sorted(c[0] for c in SCRIBAL_CORRECTIONS if c[2])
    marked_949_only = sorted(c[0] for c in SCRIBAL_CORRECTIONS if not c[2] and c[3])
    assert len(marked_on_948) == 19 and marked_949_only == [7, 38, 84, 85]
    _, _, _, rem8_full, _ = evaluate_scenario(
        preds, rows_by_n, "shared_cross_witness", {"wicoff_2943", "new_multi", "new_single"}, True, True, True
    )
    assert rem8_full == [171, 187, 192, 198], f"Unexpected 948 residual: {rem8_full}"
    assert all(n > 170 for n in rem8_full)
    print(
        f"\n  OK T1-T170 (ff. 1r-85v) in Urb. lat. 948: 19 marked directly on 948 (+T117 replacement), "
        f"4 shared errors marked on 949 only ({marked_949_only}, incl. tentative T84); "
        f"wholly unmarked 948 residual (excl. T180/T189): {rem8_full}"
    )
    print("\nALL CHECKS PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
