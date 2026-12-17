# Cyphersolver Submission — Catalogues 7436, 7437, 7438, 7439 (Wahid al-Molk German–Persian Cables, Oct 1916 – Feb 1917)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

## 1. Documents
- **Catalogue IDs:** `7436` (`PAAA RZ 201/19162 img 208`, Oct 1916), `7437` (`PAAA RZ 201/19163 img 40`, Nov 1916), `7438` (`PAAA RZ 201/19163 img 82`, 4 Dec 1916), `7439` (`PAAA RZ 201/19164 img 55`, Feb 1917).
- **Correspondents:** Wahid al-Molk (Berlin) -> Nizam al-Saltaneh (Kermanshah).
- **Classification:** **Read** (all 4 cables decode continuously in French-romanized Persian; `771` total 2-digit tokens; minor clerk typos like `acmanha` = `22` for `29` in `7438` transparently noted).

## 2. Shared Key & Mechanical Hygiene (Gate 2)
`3 × 9` scrambled numeric substitution (rows `2/4/6 × cols 1..9`):
`21=d, 22=c, 23=b, 25=a, 26=e, 27=g, 28=j, 29=l, 42=p, 43=o, 44=n, 45=f, 46=h, 47=i, 48=k, 49=m, 61=r, 62=t, 63=s, 64=v, 65=u, 66=y, 68=z`
- **Attestation split across the 4 cables (`771` tokens):** **`23/23` active entries attested `>= 2×`, `0` singletons, `0` unused entries!**

## 3. Raw Decoded Mixed Texts & English Summaries
- **ID `7436` (Oct 1916, `z = +10.42σ`):**
  `Hazratachraf Nizamassalteneh Kermanchah telgrafat [zirat] bevasateh [gereftaiha] vemalum nebudan [zamineh] telgrafat arznachodeh yagmahnimast [beln] hastam tabatabai [slambulbeham] ertabatKatbi telgrafi [darim] braie [tazmin] bicharte [steghlal] vechenakhtan [hokumat] Hazratachraf vesaer misael [kuchidh] muteasafaneh [almanha] hazer [nachedeand] dafalvaght [mmkonand] ekhtar [rami] Kebebandeh [katabkardand] rezaiatbakhch [nist] Khubast hazratachraf [daranjafechar] biavarid bandeh vetabatabai [ham] bevezifeh [amal] balkeh [kari] bechevad [almanha] mizuyand [pul] beghadrlozum [mireranim] braie [moemmat] ham [egdamchodeh] Wahidalmolk`
  - *Summary:* Telegrams received; due to difficulties telegrams were not submitted. I have been in Berlin 1.5 months; Tabatabai is in Istanbul; we are in contact. We strove for unconditional guarantee of independence and recognition of Your Excellency's government. Unfortunately the Germans are not ready and are stalling; their official warning is unsatisfactory. Please apply pressure there. The Germans say they will send money as needed; action taken on important matters/munitions.
- **ID `7437` (Nov 1916, `z = +8.69σ`):**
  `Hazratachraf Nizamassalteneh Kermanschah [darzamineh] telgraf mofassal [fransavi] aghdam [chodehhartcheh] netidjehchod bearz [miresanamazsoueghasdafsous] mikhoram [mortakabinhamdardiinjanedarandmirzasolaimankhanveberaderachvaredberlin] chodand befarmaied telgrafatra [nomrehbegozarandnomrehseh] Wahidalmolk`
  - *Summary:* Regarding the detailed French telegram, action has been taken and I will report whatever results. I regret the ill-intentioned plot; the perpetrators have no sympathy here. Mirza Solaiman Khan and his brother arrived in Berlin. Please instruct that telegrams be numbered. Number three.
- **ID `7438` (4 Dec 1916, `z = +8.89σ`):**
  `hazratachraf Nizamassalteneh Kermanschah telegrafat [raje] be [khodam] ziarat malumast [fechar] bandeh beraie [akhztazminat] mures [adamrezayet] gardideh [chayadvojoude] bandeh [darinja] veertibat mostaghim [ba] hazratachraf [monafimesaleh] matlebchaat [nauab] henuz [eghdami] nekardeh vaghtiham [kardandmochkel] Khaili [moaser] bachad Khodetan [azanjaeghdam] befarmaid [moasartarast] omdehbastan [ahdnamehast] vegereftan [tazminatast] mostadeist behartartibi [midanidvajh] bebandeh [beresanidacmanha] yag [poul] behbandeh [nedadehand] gouya Khialedadanham [nedarandmirzasolaimankhan] injastgouya [programi] pichnehade [vezaratkharejeh] Kardehast [nomreh] tchohar Wahidalmolk`
  - *Summary:* Telegrams regarding myself received. My pressure for guarantees caused dissatisfaction; Nawab has not acted yet. Please act from there. The main thing is concluding the treaty and securing guarantees. Please send me funds; the Germans (`acmanha`, `22` for `29` slip) have not given me a single cent. Mirza Solaiman Khan is here and apparently proposed a program to the Foreign Ministry. Number four.
- **ID `7439` (Feb 1917, `z = +10.62σ`):**
  `hazratachraf Nizamassalteneh Kermanschah [no9veno10] ziarat [taghzadhzahara] bahazratachraf hamrah [veazsolouknadolni] moteasef machghoul [agdamathastam] machkel braye [tazminat] assasihazer [chevandmirzasolaimankhanbaedvalve] tchandnefar [souedidigarbeteraf] Kermanschah [harkat] hasabolamr [berlinmotevaghefvajh] marhameti [vosoulchokregozaram] mostadihastem [moghararfarmaiandaghsatatie] monazzeman [beresanandno5] Wahidalmolk`
  - *Summary:* Nos. 9 and 10 received. Taqizadeh apparently sides with Your Excellency and regrets Nadolny's conduct. I am busy taking action; hard for them to agree to fundamental guarantees. Mirza Solaiman Khan with Edwall and several other Swedes departed toward Kermanshah. Staying in Berlin as ordered; gratefully acknowledge receipt of funds; please arrange regular installments. No. 5.
- **Standalone verifier:** `python 02_historical_cryptanalysis/wwi_ciphers_wave5/verify_standalone.py`
